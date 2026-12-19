import assert from 'node:assert/strict';
import { mkdir, writeFile, readdir, readFile } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const base = new URL(process.env.G2_PREVIEW || 'http://127.0.0.1:1322');
const output = process.env.G2_SCREENSHOTS;
const axePath = fileURLToPath(import.meta.resolve('axe-core/axe.min.js'));
const report = { browser: '', layout: [], axe: [], journeys: [], external: [] };
// Enumerate the matching build, so added pages cannot silently escape the matrix.
const siteDir = process.env.G2_SITE_DIR || 'public';
async function enumerateRoutes(directory, relative = '') {
  const found = [];
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const name = relative + entry.name;
    if (entry.isDirectory()) found.push(...await enumerateRoutes(join(directory, entry.name), name + '/'));
    else if (entry.name.endsWith('.html')) {
      const html = await readFile(join(directory, entry.name), 'utf8');
      if (/http-equiv=["']?refresh/i.test(html)) continue;
      found.push('/' + name.replace(/index\.html$/, ''));
    }
  }
  return found.sort();
}
const routes = await enumerateRoutes(siteDir);
for (const route of ['/', '/en/', '/projects/piper-x-manipulation/', '/en/projects/studio/', '/datasets/', '/research/', '/posts/ros2-arm-overview/']) {
  assert.ok(routes.includes(route), `Required historical route missing: ${route}`);
}
report.routes = routes;
const ecosystemRoutes = ['/ecosystem/', '/en/ecosystem/'];
const viewports = [
  { width: 390, height: 844 }, { width: 320, height: 720 },
  { width: 768, height: 1024 }, { width: 1024, height: 768 }, { width: 1440, height: 900 }
];
const serious = [];
const failures = [];
const brokenRequests = [];

if (output) await mkdir(output, { recursive: true });
const browser = await chromium.launch({
  ...(process.env.G2_CHROME ? { executablePath: process.env.G2_CHROME } : {})
});
report.browser = browser.version();

async function visit(page, route) {
  const response = await page.goto(new URL(route, base).href, { waitUntil: 'load' });
  assert.equal(response.status(), 200, route);
  assert.equal(await page.locator('main h1').count(), 1, route);
}

function observe(page) {
  const onError = error => failures.push(`${page.url()}: ${error.message}`);
  const onResponse = response => {
    if (response.url().startsWith(base.origin + '/') && response.status() >= 400 &&
        response.request().resourceType() !== 'document') {
      brokenRequests.push(`${response.status()} ${response.url()}`);
    }
  };
  const onRequest = request => {
    if (request.isNavigationRequest() || request.url().startsWith(base.origin + '/')) return;
    brokenRequests.push(`unexpected third-party subresource ${request.url()}`);
  };
  page.on('pageerror', onError);
  page.on('response', onResponse);
  page.on('request', onRequest);
  return () => {
    page.off('pageerror', onError);
    page.off('response', onResponse);
    page.off('request', onRequest);
  };
}

async function inspect(page, route, viewport, colorScheme, runAxe) {
  await visit(page, route);
  // A closed disclosure cannot be scrolled into view by its lazy image.
  const studio = page.locator('details.home-screen');
  if (await studio.count()) {
    await studio.locator('summary').click();
    await studio.locator('img').waitFor({ state: 'visible' });
  }
  // Load every lazy figure before checking images and taking a full-page capture.
  for (const image of await page.locator('img[loading="lazy"]').all()) {
    await image.scrollIntoViewIfNeeded();
    await image.evaluate(img => img.decode());
  }
  if (await studio.count()) await studio.locator('summary').click();
  await page.evaluate(() => scrollTo(0, 0));
  const result = await page.evaluate(() => ({
    width: document.documentElement.scrollWidth,
    heading: document.querySelector('h1').innerText,
    lang: document.documentElement.lang,
    brokenImages: [...document.images].filter(img => !img.complete || !img.naturalWidth).map(img => img.src)
  }));

  assert.equal(result.lang, route.startsWith('/en/') ? 'en-US' : 'zh-CN', route);
  assert.ok(result.width <= viewport.width, `${route} overflows at ${viewport.width}: ${result.width}`);
  assert.deepEqual(result.brokenImages, [], route);
  const portrait = page.locator('.hero-portrait');
  if (route === '/' || route === '/en/') {
    assert.equal(await portrait.count(), 1, route);
    assert.ok(await portrait.isVisible(), route);
    assert.ok(await portrait.getAttribute('alt'), route);
    assert.equal(await page.locator('.home-hero .drawing-sheet').count(), 0, route);
    assert.equal(await page.locator('.home-section').first().getAttribute('aria-labelledby'), 'flagship-title', route);
    assert.equal(await page.locator('#selected-work, .home-section .project-row').count(), 0, route);
    assert.equal(await page.locator('.home-feature .home-writing').count(), 1, route);
  } else {
    assert.equal(await portrait.count(), 0, route);
  }
  if (viewport.width >= 1024) {
    const alignment = await page.evaluate(() => {
      const main = document.querySelector('main');
      const bar = document.querySelector('.site-bar').getBoundingClientRect();
      const bounds = main.getBoundingClientRect();
      const style = getComputedStyle(main);
      return [
        Math.abs(bounds.left + parseFloat(style.paddingLeft) - bar.left),
        Math.abs(bounds.right - parseFloat(style.paddingRight) - bar.right)
      ];
    });
    assert.ok(alignment.every(gap => gap < 1), `${route}: desktop content and header edges should align`);
  }
  const spreadHeading = page.locator('.desktop-spread > .spread-heading');
  if (await spreadHeading.count()) {
    const [heading, body] = await Promise.all([
      spreadHeading.boundingBox(), page.locator('.desktop-spread > .spread-body').boundingBox()
    ]);
    if (viewport.width >= 1024) {
      assert.ok(heading.x + heading.width < body.x, `${route}: desktop sections overlap`);
    } else {
      assert.ok(heading.y + heading.height <= body.y, `${route}: narrow sections should stack`);
    }
  }
  if (ecosystemRoutes.includes(route)) {
    const question = await page.locator('.ecosystem-question').boundingBox();
    const architecture = await page.locator('.ecosystem-architecture').boundingBox();
    if (viewport.width >= 1024) {
      const diagram = await page.locator('.ecosystem-architecture .flow-sheet').boundingBox();
      assert.equal(question.y, architecture.y, `${route}: desktop sections should share a row`);
      assert.ok(question.x + question.width < architecture.x, `${route}: desktop sections overlap`);
    } else {
      assert.equal(question.x, architecture.x, `${route}: narrow sections should share an edge`);
      assert.ok(question.y + question.height <= architecture.y, `${route}: narrow sections should stack`);
    }
  }
  report.layout.push({ route, viewport, colorScheme, ...result });

  if (runAxe) {
    await page.addScriptTag({ path: axePath });
    const violations = await page.evaluate(async () => {
      const { violations } = await window.axe.run({ runOnly: {
        type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']
      } });
      return violations.map(({ id, impact, nodes }) => ({ id, impact, targets: nodes.map(node => node.target) }));
    });
    report.axe.push({ route, colorScheme, violations });
    serious.push(...violations.filter(v => ['serious', 'critical'].includes(v.impact)).map(v => ({ route, colorScheme, ...v })));
  }

  if (output && (viewport.width === 2490 || viewport.width === 1440 || (viewport.width === 390 && ['/','/en/','/ecosystem/','/en/ecosystem/','/projects/piper-x-manipulation/','/en/projects/piper-x-manipulation/','/projects/studio/','/en/projects/studio/','/datasets/','/en/datasets/','/research/','/en/research/','/cv/','/en/cv/','/en/projects/ros2-pick-place/'].includes(route)))) {
    const name = route === '/' ? 'home-zh' : route === '/en/' ? 'home-en' : route.slice(1).replace(/[^\p{L}\p{N}+-]+/gu, '-').replace(/-$/, '');
    await page.screenshot({ path: join(output, `${name}-${viewport.width}-${colorScheme}.png`), fullPage: true, animations: 'disabled' });
  }
}

async function checkKeyboardAndTheme() {
  const page = await browser.newPage({ viewport: viewports[0], colorScheme: 'dark', reducedMotion: 'reduce' });
  observe(page);
  await visit(page, '/en/');
  assert.equal(await page.locator('html').getAttribute('data-theme'), 'auto');
  assert.equal(await page.locator('html').evaluate(el => getComputedStyle(el).colorScheme), 'dark');
  await page.keyboard.press('Tab');
  assert.equal(await page.locator(':focus').textContent(), 'Skip to content');
  assert.notEqual(await page.locator(':focus').evaluate(el => getComputedStyle(el).outlineStyle), 'none');
  await page.keyboard.press('Enter');
  assert.equal(await page.locator(':focus').getAttribute('id'), 'main-content');
  const summary = page.locator('#mobile-navigation summary');
  await summary.focus();
  await page.keyboard.press('Enter');
  await page.waitForFunction(() => document.querySelector('#mobile-navigation summary').getAttribute('aria-expanded') === 'true');
  await page.keyboard.press('Tab');
  assert.equal(await page.locator(':focus').textContent(), 'Projects');
  await page.keyboard.press('Shift+Tab');
  assert.equal(await page.locator(':focus').textContent(), 'Menu');
  await page.keyboard.press('Tab');
  await page.keyboard.press('Escape');
  await page.waitForFunction(() => document.querySelector('#mobile-navigation summary').getAttribute('aria-expanded') === 'false');
  assert.equal(await page.locator(':focus').textContent(), 'Menu');
  assert.equal(await page.locator('#mobile-navigation').evaluate(el => getComputedStyle(el, '::details-content').transitionDuration), '0s');

  await page.locator('#color-theme').selectOption('light');
  await page.locator('a.language-link').click();
  assert.equal(new URL(page.url()).pathname, '/');
  assert.equal(await page.locator('html').getAttribute('data-theme'), 'light');
  await page.locator('#color-theme').selectOption('dark');
  await page.reload();
  assert.equal(await page.locator('html').getAttribute('data-theme'), 'dark');
  await page.locator('#color-theme').selectOption('auto');
  await page.emulateMedia({ colorScheme: 'light' });
  assert.equal(await page.locator('html').evaluate(el => getComputedStyle(el).colorScheme), 'light');
  await page.locator('#mobile-navigation summary').click();
  await page.locator('#mobile-navigation').getByRole('link', { name: '项目', exact: true }).click();
  assert.equal(new URL(page.url()).pathname, '/projects/');
  await page.locator('a.language-link').click();
  assert.equal(new URL(page.url()).pathname, '/en/projects/');
  report.journeys.push({ task: 'Mobile keyboard and theme', checks: 'Tab, Shift+Tab, Enter, Escape, visible skip focus, reduced motion, translation, theme persistence and system changes' });
  await page.close();
}

async function checkSearchAndJourneys() {
  const page = await browser.newPage({ viewport: viewports.at(-1) });
  const finishSiteObservation = observe(page);
  await visit(page, '/en/');
  await page.getByRole('link', { name: 'Search', exact: true }).click();
  const input = page.locator('#searchInput');
  await input.fill('zzqxbpvr');
  await page.getByText('No matching results.', { exact: true }).waitFor();
  await input.fill('Pick-and-place');
  await page.locator('#searchResults a').first().waitFor();
  await input.press('ArrowDown');
  assert.ok(await page.locator('#searchResults a:focus').count());
  await page.keyboard.press('ArrowUp');
  assert.equal(await page.locator(':focus').getAttribute('id'), 'searchInput');
  await page.keyboard.press('Escape');
  assert.equal(await input.inputValue(), '');
  await visit(page, '/search/');
  await input.fill('工业机械臂');
  await page.locator('#searchResults').getByRole('link', { name: /项目复盘/ }).click();
  assert.equal(new URL(page.url()).pathname, '/posts/ros2-arm-overview/');
  await page.getByRole('link', { name: 'EN Writing', exact: true }).click();
  assert.equal(new URL(page.url()).pathname, '/en/posts/');
  const fallback = page.locator('.writing-list a[href="/posts/ros2-arm-overview/"]').first();
  const visitedWritingPages = new Set();
  while (await fallback.count() === 0) {
    const current = page.url();
    assert.ok(!visitedWritingPages.has(current), 'Writing pagination cycles before the historical entry');
    visitedWritingPages.add(current);
    const next = page.locator('.writing-page .pagination a[rel="next"]');
    assert.equal(await next.count(), 1, 'The original article is absent from the English Writing archive');
    await Promise.all([page.waitForURL(url => url.href !== current), next.click()]);
  }
  assert.equal(await fallback.getAttribute('hreflang'), 'zh');
  await fallback.click();
  assert.equal(new URL(page.url()).pathname, '/posts/ros2-arm-overview/');
  await page.getByText('Abstract', { exact: true }).waitFor();
  const contents = page.locator('details.toc');
  assert.equal(await contents.evaluate(element => element.open), true);
  await contents.locator('summary').click();
  assert.equal(await contents.evaluate(element => element.open), false);
  await contents.locator('summary').click();
  await page.locator('details.toc').getByRole('link', { name: /项目背景/ }).click();
  assert.ok(new URL(page.url()).hash);
  await page.goBack();

  await visit(page, '/en/');
  await page.getByRole('navigation', { name: 'Main navigation' }).getByRole('link', { name: 'Research' }).click();
  await page.getByRole('link', { name: 'ROS 2 case' }).click();
  await page.getByRole('link', { name: /Original write-up/ }).click();
  await page.goBack();
  await page.getByRole('link', { name: 'CV & contact', exact: true }).last().click();
  assert.equal(new URL(page.url()).pathname, '/en/cv/');
  report.journeys.push({ task: 'Supervisor', clicks: 4, path: 'Home → Research → ROS 2 case → original evidence → browser back → CV' });

  await visit(page, '/en/projects/');
  await page.getByRole('link', { name: /Auditing an offline robotics replay/ }).click();
  await page.getByText('Classification match 4/4 = 1.0', { exact: false }).waitFor();
  await page.getByRole('link', { name: 'CV & contact', exact: true }).last().click();
  const contact = await page.getByRole('link', { name: 'JerichoCheng on GitHub' }).getAttribute('href');
  assert.equal(contact, 'https://github.com/JerichoCheng');
  report.journeys.push({ task: 'Hiring', clicks: 2, path: 'Projects → replay case role and result → CV contact link' });

  await visit(page, '/en/');
  await page.getByRole('link', { name: 'Explore the ecosystem' }).click();
  await page.locator('.flow-sheet').getByRole('link', { name: 'Benchmark', exact: true }).click();
  assert.equal(new URL(page.url()).hash, '#benchmark');
  await page.getByRole('link', { name: 'Case and record' }).click();
  await page.getByRole('heading', { name: 'Failure cases and limitations' }).waitFor();
  const evidence = page.getByRole('link', { name: 'Recorded-data report' });
  const href = await evidence.getAttribute('href');
  assert.ok(href.includes('8955d47a7a33b87ab04e64c27bce193733055aac'));
  if (process.env.G2_EXTERNAL_BROWSER === '1') {
    finishSiteObservation();
    const response = page.waitForResponse(res => res.url() === href && res.request().isNavigationRequest(), { timeout: 18000 });
    await evidence.click();
    const status = (await response).status();
    report.external.push({ href, status });
    assert.equal(status, 200);
  }
  report.journeys.push({ task: 'Peer', clicks: process.env.G2_EXTERNAL_BROWSER === '1' ? 4 : 3, path: 'Home → ecosystem → benchmark node → replay case → pinned record link' });
  await page.close();
}

async function checkReadingContext() {
  const page = await browser.newPage({ viewport: viewports[0] });
  observe(page);
  await visit(page, '/research/');
  const jump = page.locator('.dossier-contents a[href="#replay-reproducibility"]');
  assert.ok(await jump.isVisible(), 'Research jump links remain visible on mobile');
  await jump.click();
  await page.locator('.language-link').click();
  await page.waitForLoadState('load');
  assert.equal(new URL(page.url()).pathname, '/en/research/');
  assert.equal(new URL(page.url()).hash, '#replay-reproducibility');
  assert.ok(Math.abs((await page.locator('#replay-reproducibility').boundingBox()).y) < 50);
  await visit(page, '/projects/offline-replay/');
  await page.evaluate(() => scrollTo(0, (document.documentElement.scrollHeight - innerHeight) * .6));
  const before = await page.evaluate(() => scrollY / (document.documentElement.scrollHeight - innerHeight));
  await page.locator('.language-link').evaluate(link => link.click());
  await page.waitForURL('**/en/projects/offline-replay/');
  await page.waitForLoadState('load');
  const after = await page.evaluate(() => scrollY / (document.documentElement.scrollHeight - innerHeight));
  assert.ok(Math.abs(before - after) < .08, 'Translation preserves proportional reading position');
  await page.setViewportSize({ width: 1024, height: 768 });
  await visit(page, '/en/');
  const actions = await page.locator('.home-hero .action-group').boundingBox();
  assert.ok(actions.y + actions.height < 768, 'Desktop identity and actions fit first viewport');
  report.journeys.push({ task: 'Reading context', checks: 'Mobile research jumps, shared translation anchor, proportional reading position and 1024px first viewport' });
  await page.close();
}

async function checkExpandedEvidence() {
  const page = await browser.newPage({ viewport: viewports[0] });
  observe(page);
  for (const prefix of ['/', '/en/']) {
    const targets = ['projects/studio/#arm-hand', 'projects/cpu-scheduling-lab/', 'datasets/#batch-review', 'research/#fixture-depth'];
    for (const target of targets) {
      await visit(page, prefix);
      await page.locator(`main a[href="${prefix}${target}"]`).click();
      const url = new URL(page.url());
      assert.equal(url.pathname + url.hash, prefix + target);
      if (url.hash) await page.locator(url.hash).waitFor();
      else assert.match(await page.locator('.evidence-table').innerText(), /490 \/ 2,400/);
    }
  }
  report.journeys.push({ task: 'Recent work', checks: 'Both homepages link to the bench test, Linux timing results, review workflow and fixture depth study' });
  await visit(page, '/en/');
  await page.locator('.home-feature a[href="/en/ecosystem/"]').first().click();
  assert.equal(new URL(page.url()).pathname, '/en/ecosystem/');
  await page.getByRole('link', { name: 'PiPER X case', exact: true }).click();
  assert.equal(new URL(page.url()).pathname, '/en/projects/piper-x-manipulation/');
  await page.locator('.case-contents a[href="#limitations"]').click();
  await page.locator('#limitations').waitFor();
  const source = page.locator('.case-evidence a[href^="https://github.com/"]').first();
  assert.match(await source.getAttribute('href'), /\/blob\/[0-9a-f]{40}\//);
  const region = page.locator('.evidence-table').first();
  await region.focus();
  await page.keyboard.press('ArrowRight');
  await page.waitForTimeout(150);
  assert.ok(await region.evaluate(el => el.scrollLeft > 0), 'Focused evidence table scrolls by keyboard');
  await page.locator('.language-link').click();
  await page.waitForLoadState('load');
  assert.equal(new URL(page.url()).hash, '#limitations');
  report.journeys.push({ task: 'Flagship to PiPER evidence', checks: 'Home → Ecosystem → PiPER → limits/source; shared translation anchor; named table keyboard scroll' });
  await visit(page, '/en/ecosystem/');
  await page.getByRole('link', { name: 'Studio case', exact: true }).click();
  assert.equal(new URL(page.url()).pathname, '/en/projects/studio/');
  assert.ok(await page.locator('.case-evidence a[href*="ST-23-CONTRACT-DECISION"]').count());
  report.journeys.push({ task: 'Studio case', checks: 'Flagship → Studio → pinned replay admission and historical step records' });
  await visit(page, '/en/datasets/');
  await page.locator('.dossier-contents a[href="#license"]').click();
  assert.match(await page.locator('.post-content').innerText(), /metadata only|metadata snapshot/);
  assert.equal(await page.locator('a[download]').count(), 0);
  await page.getByRole('link', { name: 'Explore the research questions', exact: true }).click();
  assert.equal(new URL(page.url()).pathname, '/en/research/');
  assert.match(await page.locator('.post-content').innerText(), /Hypothesis/);
  assert.ok(await page.locator('.post-content a[href*="GSH-C5-SEATING-REVIEW"]').count());
  report.journeys.push({ task: 'Datasets and research', checks: 'Scope/license, absent unapproved download, proposed evaluation versus pinned model findings' });
  await visit(page, '/cv/');
  await page.locator('a[href="/projects/studio/"]').click();
  assert.equal(new URL(page.url()).pathname, '/projects/studio/');
  report.journeys.push({ task: 'Profile to contribution', checks: 'Chinese HTML CV → detailed Studio contribution' });
  await page.close();
  const plain = await browser.newPage({ javaScriptEnabled: false, viewport: viewports[0] });
  for (const route of ['/en/datasets/','/projects/studio/','/en/projects/piper-x-manipulation/','/research/']) {
    await visit(plain, route);
    assert.ok(await plain.locator('main a[href^="https://"]').count(), route);
  }
  await plain.close();
  report.journeys.push({ task: 'New content without JavaScript', checks: 'Dataset, both cases and research retain content and evidence links' });
}

try {
  for (const viewport of viewports) {
    for (const colorScheme of ['light', 'dark']) {
      const page = await browser.newPage({ viewport, colorScheme });
      observe(page);
      for (const route of routes) await inspect(page, route, viewport, colorScheme, viewport.width === 1440);
      if (viewport.width === 1440) {
        const wide = { width: 2490, height: 1480 };
        await page.setViewportSize(wide);
        for (const route of routes) await inspect(page, route, wide, colorScheme, false);
      }
      await page.close();
    }
  }
  await checkKeyboardAndTheme();
  await checkSearchAndJourneys();
  await checkReadingContext();
  await checkExpandedEvidence();
  const page = await browser.newPage({ javaScriptEnabled: false, viewport: viewports[0] });
  await visit(page, '/en/ecosystem/');
  await page.locator('#mobile-navigation summary').click();
  await page.locator('#mobile-navigation').getByRole('link', { name: 'Projects' }).click();
  await page.getByRole('link', { name: /Pick-and-place with ROS 2/ }).click();
  await page.getByRole('heading', { name: 'Evidence and results' }).waitFor();
  await page.close();
  report.journeys.push({ task: 'JavaScript disabled', checks: 'Architecture, native disclosure, project and case content' });
  assert.deepEqual(failures, []);
  assert.deepEqual(brokenRequests, []);
  assert.deepEqual(serious, []);
  console.log(`Chromium ${report.browser}: ${report.layout.length} render checks, ${report.axe.length} axe scans, ${report.journeys.length} interaction journeys, 0 serious/critical findings.`);
} catch (error) {
  report.failure = error.message;
  throw error;
} finally {
  report.errors = { page: failures, requests: brokenRequests, serious };
  if (output) await writeFile(join(output, 'browser-results.json'), JSON.stringify(report, null, 2));
  await browser.close();
}
