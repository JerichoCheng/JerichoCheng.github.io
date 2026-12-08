# G2.1 verification — 8 December 2026 AWST

Candidate based on `55920d4e8b6690d8d675170e89cbf04451f543ec`; source hashes in evidence/tested-source-manifest.json identify the tested content/assets/templates/scripts. These are fresh local checks, separate from current-head PR CI and production deployment.

| Check | Actual result |
| --- | --- |
| Dependencies/build | Hugo Extended 0.166.0; Node 24.22.3/npm 11.19.1, Python 3.12.3. `npm ci --offline` from the unchanged lockfile; `hugo --minify --printPathWarnings` at production and matching preview URLs. |
| Fresh production output | 52 HTML, 1,462 internal references, 84 files, largest 85,908 B; zero errors. Only the inherited vendored `.Language.LanguageCode` deprecation warning. No deployment workflow changes. |
| Positive fixtures | 53 HTML / 1,502 references / 85 files; zero errors. Original series links/note, code highlight/copy, opt-in math, draft/future/expired exclusion preserved. |
| Negative fixtures | Six malformed inputs rejected at their expected gate: unknown claim, wrong locale, missing image, unapproved indirect claim, incomplete claim record, unapproved milestone claim. Independent privacy retest separately rejects decision-only and permission-only failures for all four consumer kinds (8 cases). |
| All-route rendering | **41 nonredirect routes × 6 widths (320/390/768/1024/1440/2490) × 2 themes = 492** corrected Chromium renders. Routes dynamically enumerated from the matching build, including all six new translated pages. |
| Browser resources | Zero broken images, document overflow, failing local resources, unexpected third-party subresource requests or page JavaScript errors. Lazy figures decoded before full-page captures; long tables scroll inside named regions. |
| Accessibility | **82 axe scans**, all 41 routes in both themes at desktop width, zero violations of any severity for enabled WCAG 2/2.1/2.2 A/AA rules. Not a formal WCAG certification or screen-reader user study. |
| Interaction | **11 journeys**, retaining original six and adding flagship→PiPER evidence/limits, Studio scope/source, dataset license→research, profile→contribution and new content without JS. Skip focus, Tab/Shift+Tab/Enter/Escape, menu, system/theme persistence, shared translation hash/reading position, search, original article and reduced-motion behavior checked. |
| Independent reviews | Fresh PI, UX, privacy agents: four P2 findings fixed and independently rechecked; no remaining P0/P1/P2 in their scope. Phase 10 isolated Impeccable A/B critique also corrected. See review-findings.md. |
| Media/privacy | One 840×1120 ArmPi WebP (85,908 B), verified MIT attribution, pinned source, source/derived hashes and empty EXIF; no face or credential screen. Build-only docs/data absent from public endpoints. No raw recordings, weights, current unlicensed PiPER/Studio media, new private contact or unapproved résumé facts. |
| Diff/dependencies | `git diff --check` and `node --check scripts/browser-qa.mjs` pass. Lockfile/runtime dependency unchanged. No dedicated lint/typecheck/unit script exists; NOT PRESENT rather than claimed run. |
| Other browsers/devices | Firefox/WebKit NOT RUN: only Chromium/ffmpeg engines installed. Viewport emulation is not physical desktop/tablet/phone or assistive-technology testing. |
| Robotics work | NOT RUN: no device access, robot motion, simulation experiment, training, collection or product-repository modification. Existing reports were read, not reproduced. |

## Lighthouse — fresh sequential measurements

Lighthouse 13.7.0 / Chromium 159.0.8154.6; local static preview, mobile 412×823 DPR 1.75, simulated 150 ms RTT/1,638.4 Kbps and 4× CPU slowdown. Three runs per requested route (12), plus three fresh immutable Phase 0 Home controls. Studio is the largest new project HTML. All fifteen individual runs score 100 in all four categories; table metrics are medians. Raw JSON stays outside Git; evidence/lighthouse-runs.json records each timestamp/config/metric/report SHA256.

| Route | Median P / A / BP / SEO | LCP | CLS | TBT | Transferred resources |
| --- | --- | --- | --- | --- | --- |
| /en/ | 100 / 100 / 100 / 100 | 751.5 ms | 0.000 | 0.0 ms | 71,445 B |
| /en/projects/offline-replay/ | 100 / 100 / 100 / 100 | 750.8 ms | 0.000 | 11.1 ms | 59,690 B |
| /en/projects/studio/ | 100 / 100 / 100 / 100 | 900.9 ms | 0.000 | 21.0 ms | 66,981 B |
| /en/datasets/ | 100 / 100 / 100 / 100 | 750.8 ms | 0.000 | 0.0 ms | 61,897 B |
| Phase 0 /en/ | 100 / 100 / 100 / 100 | 750.8 ms | 0.000 | 0.0 ms | 68,998 B |

Home transfer grew by 2,447 B (shared styles) relative to the fresh control; LCP differs by about 0.6 ms, far below a meaningful lab performance claim. No score improvement is claimed. These local measurements are not real-user Core Web Vitals or production/CDN measurements.

## External links

57 unique external destinations in emitted HTML were HEAD-probed. 48 returned a reachable response; 6 had transport failures, one publisher returned 403, one legacy share endpoint returned 405 and LinkedIn share returned 451. No 404/410 was observed. These are classified in evidence/external-links.json, not described as nonexistent destinations. New SmolVLA and MIT Press references were also verified through official arXiv/publisher records via the web tool; visual-servo DOI transport limitation was corroborated by authors' university record/MIT-hosted paper. Legacy social-sharing endpoints are preserved and are not fetched as page subresources. The task does not claim every third-party endpoint works for every visitor.

## Screenshots and limits

The corrected full suite retained 194 real PNG captures plus browser JSON (all routes desktop/wide, core paired new pages mobile/light/dark). Sixteen permitted JPEG derivatives cover before/after Home, Projects, Research, Ecosystem, CV and new case/data pages; see screenshots/README.md and manifest. Desktop/mobile review sheets, core full pages, independently reviewed rail/table/media states were visually inspected. Raw baseline 175 five-width captures and original full QA artifacts remain in the task archive; PR CI retains its own browser artifacts.

An initial expanded journey used the wrong Home link label and timed out after its render matrix; corrected to the actual existing href. A standalone preview process later terminated, causing connection-refused harness attempts; the successful final run served preview and QA in one scoped process. Initial Lighthouse discovery required the explicit CHROME_PATH environment variable. A stricter claim-schema draft rejected null qualitative metric definitions; it now requires the field while allowing null with explicit qualitative scope. Failed attempts are retained outside Git and are not counted as passing runs.

Current education dates, experience, CV PDF/additional contact, PiPER/Studio media, data redistribution and independent research evaluations remain owner/content gaps. Their absence does not become invented achievements. Production status: **NOT DEPLOYED BY THIS TASK**. Current-head CI and PR review status are reported in the delivery record.

## Remote checks

Initial review head `09f5968a73505e26373c695c675704e890fe20da` passed [Website checks run 48079158830](https://github.com/JerichoCheng/JerichoCheng.github.io/actions/runs/48079158830), including production/compatibility, dependency installation, browser matrix and retained artifacts. The final documentation HEAD is checked separately and identified in the PR. No owner reviews or approval were present at delivery preparation.
