# Website verification · 2026-12-08 AWST

## Builds and compatibility

| Check | Result |
| --- | --- |
| Production Hugo Extended 0.166.0 + `scripts/check-site.py` | Passed. 46 HTML documents, 75 emitted files from a fresh build; zero validation errors. Includes internal link and anchor checks, route and language pairs, canonical/hreflang, JSON-LD syntax, indexes, 404, RSS and sitemap. Largest emitted file 47,613 bytes. |
| `scripts/check-fixtures.sh` | Passed. Both legacy series shortcodes rendered. The versioned KaTeX integration and code-copy control were present. Draft, future, and expired fixtures were excluded from production and search. |
| Browser fixture, Chromium | Passed. KaTeX rendered the example, both series components were visible, and the code-copy control wrote the expected C++ to the clipboard. |
| Source diff | Original ROS 2 article and all vendored PaperMod files match the base. No generated site output is committed. |
| Privacy checks | No tracking, comment, or other third-party subresource was requested by the published pages in the browser matrix. KaTeX requests its documented versioned CDN assets only on a math-enabled page. |
| Deployment | Existing Pages settings read as workflow-based, from `main`. Production home returned HTTP 200 during G2 work. The branch and PR use the separate Website checks workflow. |

The vendored RSS and Open Graph templates emit a single `LanguageCode` deprecation warning under the pinned Hugo version. English has its own 404 document; the GitHub Pages root error document is Chinese and includes an English writing link.

## Browser matrix

Playwright 1.62.1, Chromium 159.0.8154.6, Linux, axe-core 4.14.1. The main matrix runs against a locally served minified production build. It completed **166 render checks**, **54 axe scans**, and **five interaction journeys**. axe reported zero violations in the selected WCAG rules in the scanned states. Manual screenshot review and keyboard checks supplement the automated results.

- Tested both language cores, both public cases, ecosystem diagram, research, About, CV, Writing, search, archive, tags, localized 404 documents, and the original ROS 2 article at 375×812, 768×1024, and 1440×900 in light and dark. Both homepages also passed at 320×720 in both themes. Zero document overflow, missing images, or unexpected requests. An unknown path served the custom Chinese error page with HTTP 404 in the Hugo preview.
- Tested Tab, Shift+Tab, Enter, Escape, visible skip link, focus return from the menu, menu-to-project click, correct paired language paths, system/explicit theme and persistence, and reduced-motion settings.
- Tested English and Chinese search, no-match message, ArrowDown/Up and Escape, language fallback to the real Chinese article, its English abstract, table of contents and browser Back. With JavaScript disabled, the diagram, native mobile menu, project index, and case remained accessible.
- Scored source-link discovery by clicking through to the pinned GitHub replay report and observing HTTP 200. URL checks covered public evidence, the historical source, the existing GitHub contact, and the organization repository index. Share endpoints are user-triggered; no share was sent.

| Reader simulation | Interaction path |
| --- | --- |
| Supervisor | Four clicks from home through Research, case, original evidence, and the CV, using browser Back after opening the evidence. |
| Hiring | Two clicks from Projects through the replay case's contribution and validation to the CV contact link. |
| Peer | Four clicks from home through Ecosystem, the benchmark module, the case, and the pinned record. |

Internal first-fold review at 1440 and 375 located the name, robotics focus, and selected-work entrance at a glance. Round 1 found compressed prose rhythm and an overly tall mobile opening. Follow-up revealed a pointer-blocking mobile disclosure with JavaScript disabled and a theme-control layout shift. Round 2 added paragraph rhythm, tightened figure spacing, fixed disclosure painting, and reserved theme-control geometry. The final screenshot review and browser checks used that revised build.

## Lighthouse mobile lab measurements

Lighthouse 13.7.0, Chromium 159.0.8154.6, local static Hugo production build. Three separate loads per page, median values. This is lab evidence.

| Route | Performance | Accessibility | Best practices | SEO | LCP | CLS | Initial network transfer |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `/en/` | 100 | 100 | 100 | 100 | 0.901 s | 0.000 | 47,754 bytes |
| `/en/projects/ros2-pick-place/` | 100 | 100 | 100 | 100 | 0.901 s | 0.000 | 48,800 bytes |

The measured home scripts transferred 1,506 bytes combined. The earlier preview-server run emitted a local noindex signal and reported SEO 69; the static build emitted `index, follow`, and all six final Lighthouse loads scored SEO 100. The separate design-taste perf harness found no asset, request, overflow, or layout-budget failures. Its workstation-load warning limits comparison of its timings. Impeccable surfaced a cream-palette heuristic; warm paper is an intentional palette choice, tested in the visible light and dark states.

## Screenshots and check artifacts

- [English home, desktop, light](screenshots/home-en-desktop-light.png)
- [Chinese home, mobile, dark](screenshots/home-zh-mobile-dark.png)
- [Ecosystem, desktop, light](screenshots/ecosystem-en-desktop-light.png)
- [ROS 2 case, desktop, dark](screenshots/ros2-case-en-desktop-dark.png)
- [Offline replay case, desktop, light](screenshots/replay-case-en-desktop-light.png)

The first remote browser run caught a preview-origin mismatch: Hugo server used `localhost` for absolute URLs and the harness monitored `127.0.0.1`. CI now serves a separate minified production build with the test origin explicitly fixed. The `Website checks` run attaches the full browser screenshot matrix and test JSON. Baseline screenshots and third-party reference screenshots are kept in the local evidence folder. Production deployment after a future merge is a separate verification.

## Ecosystem desktop refinement · 2026-12-08 AWST

The bilingual ecosystem pages use a two-column overview from 1024 CSS px, with the engineering question beside the diagram and the module descriptions together below. The shared page edges grow to a 1,440 px maximum. The standard matrix also checks both languages and themes at the reported 2490×1480 desktop viewport.

A separate Chromium comparison checked 20 viewport and theme combinations from 320 px to 2490 px, including the 1023/1024 px transition. Diagram geometry matched at narrow widths. Before/after full-page screenshots of the Chinese page at 375×812 were pixel-identical in both themes. The displayed prose, diagram labels and module anchor links were preserved in both languages.

## Sitewide desktop layout and homepage portrait · 2026-12-08 AWST

Chromium 159 completed 252 render checks, 62 axe scans and five interaction journeys with zero serious or critical findings. The browser suite checks the desktop content edges across both language routes at 1440 and 2490 CSS px. It also checks that the homepage portrait is visible with alternative text and that the desktop layout stacks on narrow screens. Forty paired 375×812 inner-page captures matched the prior build pixel for pixel across both languages and themes. The homepage intentionally includes the new portrait in the narrow layout.

The portrait is an owner-provided WebP derivative at 480×640, 17,370 bytes with no EXIF metadata. Both homepages use the same local asset. A separate fresh production build audited 46 HTML documents and 1,110 internal references with zero errors.

Three mobile Lighthouse runs against the local static English home returned median scores of 100 for performance, accessibility, best practices and SEO. Median LCP was 0.901 s and CLS was 0. The initial network transfer was 70,065 bytes. The dated screenshots earlier in this report show their corresponding earlier revisions. The latest review build has fresh desktop and mobile screenshots attached to its Website checks run.
