import assert from 'node:assert/strict';
import { mkdir, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const base = new URL(process.env.G2_PREVIEW || 'http://127.0.0.1:1322');
const output = process.env.G2_SCREENSHOTS;
const axePath = fileURLToPath(import.meta.resolve('axe-core/axe.min.js'));
const report = { browser: '', layout: [], axe: [], journeys: [], external: [] };
const sections = [
  '', 'about/', 'projects/', 'projects/ros2-pick-place/', 'projects/offline-replay/',
  'research/', 'ecosystem/', 'posts/', 'cv/', 'search/', 'archives/', 'tags/', 'categories/', '404.html'
];
const ecosystemRoutes = ['/ecosystem/', '/en/ecosystem/'];
const routes = [...sections.map(route => '/' + route), ...sections.map(route => '/en/' + route), '/posts/ros2-arm-overview/', '/tags/robotics/', '/tags/c++/', '/tags/moveit2/', '/tags/ros2/', '/tags/机械臂/', '/categories/技术复盘/'];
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

  if (output && (viewport.width === 2490 || viewport.width === 1440 || (viewport.width === 390 && ['/','/en/','/en/ecosystem/','/en/projects/ros2-pick-place/'].includes(route)))) {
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
  const fallback = page.locator('.writing-list a').filter({ hasText: '项目复盘' });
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
