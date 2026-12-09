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
