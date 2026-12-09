# TW-G1 validation

## Phase 00 · 2026-12-09 AWST

All results below use `64dec597230346d68dcdb8943b8feb706d72d48e`. Static checks ran from 09:46:33 to 09:46:37. The cached Hugo archive matched the installer's pinned checksum and its extracted binary matched the binary used.

| Check | Command | Result |
| --- | --- | --- |
| Production build | `hugo --minify --printPathWarnings --destination <production>` | Exit 0. Inherited vendored RSS deprecation warning. |
| Emitted site | `python3 scripts/check-site.py <production>` | Exit 0. 62 HTML documents, 2,048 internal references, 138 files. Largest file 1,883,313 bytes. |
| Approved media | `python3 scripts/check-media.py` | Exit 0. 21 records, zero errors. |
| Scientific inputs | `python3 scripts/check-research-data.py` | Exit 0. 33 checks of stored data. |
| Compatibility fixtures | `scripts/check-fixtures.sh` | Exit 0. Positive build and six rejection cases. |
| Media fixtures | `python3 scripts/check-media-fixtures.py <fixture>` | Exit 0. Positive build, 24 records including three synthetic variants, 19 rejection cases. |
| Main merge whitespace | `git diff --check HEAD^ HEAD` | Exit 0. |
| Lockfile install | `npm ci` | Exit 0. Playwright 1.62.1 and axe-core 4.14.1. |
| Browser provisioning | `npx playwright install chromium` | First attempt failed. Chrome for Testing download returned TLS connection resets and a transfer timeout. |
| Browser matrix | `G2_SITE_DIR=<preview> G2_SCREENSHOTS=<evidence> G2_CHROME=<local-Chrome> npm run test:browser` | Exit 0. Chrome 159.0.8154.6, 49 routes × six widths × two themes = 588 renders, 98 axe scans, 11 interaction journeys. No reported axe violations, broken local assets, unexpected third-party requests or page errors. |
| Native synthetic media | `G2_MEDIA_PREVIEW=<fixture-preview> node scripts/media-browser-qa.mjs` | Exit 0. Two route/playback cases and two no-JavaScript checks. |
| Native approved media | `G2_MEDIA_PREVIEW=<approved-preview> G2_MEDIA_ROUTES=<six existing routes> node scripts/media-browser-qa.mjs` | Exit 0. Six routes, 14 playback cases, six no-JavaScript checks and zero video requests before interaction. |
| Writing captures | Playwright full-page screenshots at 390 × 844 and 1440 × 900 | 12 captures of both Writing indexes and the historical article in both schemes. No measured overflow. |
| Figure regeneration | `python3 scripts/rebuild-evidence-figures.py --out <local-output>` | Exit 0. Four SVG and PNG pairs regenerated from the previously approved stored inputs, with input and output hashes retained locally. |
| Lighthouse | Lighthouse 13.7.0, local mobile simulation, three fresh samples each on five routes | Exit 0. All 15 samples scored 100 in all four categories, with CLS 0. |

The initial default-browser invocation could not launch after provisioning failed. The existing `G2_CHROME` override selected a previously installed, standalone Chrome 159.0.8154.6, matching the browser generation used for the earlier G2 laboratory measurements. Playwright, axe and the tested site source remained pinned to this checkout. The separate screenshot attempt initially passed a URL object where Playwright expected a string. It was corrected and all 12 captures reran.

The browser matrix covered 320, 390, 768, 1024, 1440 and 2490 px. The 98 axe scans at 1440 px covered the WCAG 2.0/2.1 A and AA tags plus 2.2 AA. This is automated testing for the selected rules and viewport. Firefox, WebKit, physical devices and assistive-technology users were outside this baseline run.

## Local mobile performance

Measured 09:59–10:02 AWST with Lighthouse 13.7.0 and Chrome 159.0.8154.6. Fresh simulated mobile samples against loopback production builds. The scores are performance, accessibility, best practices and SEO in that order. The range reports the minimum and maximum among three completed samples per route.

| Route | Median scores | LCP median | LCP range | CLS median | Transferred bytes median |
| --- | --- | --- | --- | --- | --- |
| `/` | 100 / 100 / 100 / 100 | 1,502 ms | 1,501–1,502 ms | 0 | 162,992 |
| `/posts/` | 100 / 100 / 100 / 100 | 751 ms | 751–752 ms | 0 | 53,346 |
| `/en/posts/` | 100 / 100 / 100 / 100 | 751 ms | 751–794 ms | 0 | 53,488 |
| `/posts/ros2-arm-overview/` | 100 / 100 / 100 / 100 | 1,051 ms | 1,051–1,051 ms | 0 | 96,635 |
| `/evidence/recorded-replay/` | 100 / 100 / 100 / 100 | 1,651 ms | 1,651–1,651 ms | 0 | 356,331 |

Individual browser and performance reports and screenshot evidence are retained in local storage. The live HTTP probes and Pages observations are independent of the local performance results.

## Phase 10 · Final local builds

Hugo Extended 0.166.0, Playwright 1.62.1 and axe-core 4.14.1. The layout, content and browser checks used the UTF-8 sources and versioned assets on the isolated branch. The production build preserves the inherited vendored RSS deprecation notice.

| Check | Command or scope | Result |
| --- | --- | --- |
| Production build | `hugo --minify --printPathWarnings` and `python3 scripts/check-site.py <production>` | Exit 0. 76 HTML documents, 2,548 internal references, 156 files and zero output errors. |
| Private build | Isolated development source with `--buildDrafts`, loopback base URL and the same site checker | Exit 0. 182 HTML documents, 7,191 internal references, 292 files and zero output errors. All 72 candidate pages were checked for canonical/alternate metadata, anchors, figure descriptions, feed, sitemap and full-text search. Zero candidate routes in production. |
| Claim and media authority | `python3 scripts/check-writing.py`, `python3 scripts/check-media.py`, `python3 scripts/check-research-data.py` | Exit 0. Three post sources and 14 directory sources, zero new public pairs, 21 approved media records, 33 research checks. |
| Positive and negative fixtures | `scripts/check-fixtures.sh`, `python3 scripts/check-media-fixtures.py`, `python3 -B scripts/check-writing-fixtures.py` | Exit 0. Compatibility and media checks preserved. Writing exercised bilingual approvals, 12-pair pagination, SEO, 45 writing permission and leakage negatives, and changed media claims and companions. |
| Public browser matrix | Existing `scripts/browser-qa.mjs` on Chromium 159.0.8154.6 | 63 nonredirect routes × six widths × two themes = 756 renders, 126 axe scans, 11 interactions. Zero axe, page or resource errors. |
| Private browser matrix | Same assertions with local-only screenshots and logs | 159 nonredirect routes × six widths × two themes = 1,908 renders, 318 axe scans, 11 interactions. Zero axe, page or resource errors. |
| Writing paths | Chromium 159.0.8154.6, Firefox 153.0 and WebKit 26.5 | Eight Chromium and seven cases per additional engine. Tested topic-to-source reading, locale anchor parity, series, pagination, search, figure, MathML, keyboard scrolling, theme, video presence and navigation without JavaScript. Chromium also verified clipboard content. |
| Media playback | Existing media harness on Chromium | 14 existing approved video cases, two synthetic cases, two authorized derivative cases in the private article preview. Checked native playback/pause/seek, captions, and no pre-interaction MP4 fetch. Five contextual assets matched declared pixels and tested location fields were absent. The reused video had no audio track. |
| Offline figure regeneration | Matplotlib and SVG producers on copied frozen inputs | Twelve private rendering variants across five article topics reproduced byte-for-byte. No new robot or simulation runs. |
| Article source links | HTTPS redirect-following GET of distinct final body destinations, separate from line-anchor audit | 144 checked final destinations, all HTTP 200. |
| Visual QA | Six-width matrix, 48 representative light/dark viewport captures and word-boundary checks | Fixed a desktop heading that split an English word within the narrow directory column. All 96 heading checks passed after adjustment. |
| Final route guard | Synthetic fixture rerun and file-by-file output comparison | Added rejection of alternate canonical destinations and unexpected routes, raw embed sources and sparse series. Both public and private builds matched the last browser-tested bytes. |

The matrix uses 320, 390, 768, 1024, 1440 and 2490 px and the same automated axe rule set as Phase 00. The test run retained the compatibility fixtures and resolved local browser provisioning and test timing issues. WebKit used a test-local copy of the missing Linux libraries. Browser results cover emulated widths and automated accessibility checks. Physical devices and assistive-technology users were outside scope.

Production output adds 102,164 bytes versus the similarly configured Phase 00 webroot. Uncompressed JSON search indexes changed from 74,952 to 76,004 bytes for Chinese and from 75,335 to 76,335 bytes for English. The private 36-pair review site has 214,884-byte and 229,093-byte search indexes. The existing largest asset remains 1,883,313 bytes.


## Mobile Lighthouse performance

Lighthouse 13.7.0 and Chrome 159.0.8154.6. Three fresh simulated mobile runs on each of nine loopback routes after the browser matrices completed. An earlier overlapping sample set was excluded and its logs retained. Score columns are performance, accessibility, best practices and raw SEO. Each byte value is the median reported transfer.

| Route | Median scores | LCP median | LCP range | CLS median | Transferred bytes |
| --- | --- | --- | --- | --- | --- |
| Home | 100 / 100 / 100 / 100 | 1501 ms | 1426–1502 ms | 0 | 164,908 |
| Writing | 100 / 100 / 100 / 100 | 751 ms | 751–751 ms | 0 | 56,255 |
| Topic index | 100 / 100 / 100 / 100 | 751 ms | 751–751 ms | 0 | 57,457 |
| Historical ROS 2 article | 100 / 100 / 100 / 100 | 1051 ms | 1051–1051 ms | 0 | 98,551 |
| Existing approved media page | 100 / 100 / 100 / 100 | 1651 ms | 1599–1652 ms | 0 | 358,247 |
| Private candidate with code | 100 / 100 / 100 / 66 | 751 ms | 751–751 ms | 0 | 63,113 |
| Private candidate with approved video | 100 / 100 / 100 / 66 | 751 ms | 751–751 ms | 0 | 104,860 |
| Private candidate with formulas | 100 / 100 / 100 / 66 | 751 ms | 751–751 ms | 0 | 64,554 |
| Longest private candidate | 100 / 100 / 100 / 66 | 901 ms | 901–901 ms | 0 | 70,890 |

All 27 samples had CLS zero and no third-party requests. The private review build deliberately sets `noindex, nofollow`. Its raw SEO score is 66 and the other weighted SEO checks scored 100 when the crawlability item was excluded. The public pages scored 100 on SEO including crawlability. These measurements use simulated mobile conditions on loopback.
