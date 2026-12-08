# Academic Portfolio V2 · Verification

Verified 2026-12-08 AWST. Base `ffe6fe261306cf1459ff90f0063e3178b91f6343`, branch `feat/academic-portfolio-v2`. This report describes the review candidate, not a production deployment.

| Check | Result | Actual evidence |
| --- | --- | --- |
| Production build | PASS | Hugo Extended 0.166.0, `hugo --minify --printPathWarnings`; no new blocking error. |
| Output and legacy compatibility | PASS | `python3 scripts/check-site.py public`: 46 HTML documents, 1,196 internal references, 76 emitted files, largest 47,677 bytes, zero errors. Covers aliases, anchors, canonical/hreflang, lang, H1, JSON-LD, RSS, sitemap, search index and blocked output. |
| Content regression fixtures | PASS | `scripts/check-fixtures.sh`: 47 HTML / 1,236 references, zero errors; code highlight/copy, optional math, series shortcodes, draft/future/expired exclusion. |
| All-route responsive rendering | PASS | 35 nonredirect routes × 6 widths (320/390/768/1024/1440/2490) × 2 themes = 420 Chromium renders. No broken images, horizontal overflow, JavaScript errors, unexpected third-party subresources or failing local resources. Shared desktop edges align and split layouts do not overlap. |
| All-route screenshots | PASS | 35 routes × required five widths = 175 baseline and 175 final full-page PNGs. All-page desktop/mobile contact sheets, full core pages and individual reviewed screenshots were visually inspected. 32 before/after review JPEGs are committed under screenshots/. |
| Automated accessibility | PASS for tested rules | 70 axe scans (all 35 routes, both themes, 1440px); zero violations of any severity under enabled WCAG 2/2.1/2.2 A/AA tags. This is not a formal WCAG conformance claim. |
| Keyboard and interactions | PASS | Six real-browser journeys: skip link and visible focus; Tab/Shift+Tab/Enter/Escape mobile navigation; reduced motion and system/light/dark persistence; bilingual paths; search empty state and keyboard/results; original article TOC; supervisor/hiring/peer evidence paths; no-JavaScript content/navigation; research jump links and translation reading context. |
| Home first viewport | PASS | English identity and CV/Research/GitHub actions fit 1440×900 and 1024×768; mobile typography is not shrunk to force this. |
| Bilingual content | PASS at reviewed scope | Paired stable IDs, source/model fields, research anchors, dates, metrics and limits reviewed. Language switch retains shared hash or proportional reading position; the original Chinese-only article retains its honest English writing-index fallback. |
| Evidence and attribution | PASS at source-backed scope | Original simulation account, public report, PR author/merge records, pinned architecture/Studio and related literature checked; two independent PI findings corrected. No new experiments performed or findings fabricated. |
| Independent UX/PI reviews | PASS after corrections | Two separate agents reviewed rendered content; two P1 content scopes and two P2 interface issues fixed, then independently rechecked. See independent-review.md. |
| Design detector | PASS for mechanical scan | Impeccable changed-file detector returned []; screenshot and browser review performed separately. |
| Diff/secret/generated-file review | PASS at reviewed scope | `git diff --check`, source and emitted-output checks. No secret, private dataset, unauthorised lab media, new runtime dependency, generated public output or deployment-setting change added. Approved portrait and conceptual labeled schematic preserved. |
| Dedicated lint/typecheck/unit scripts | NOT RUN / not present | package.json defines only test:browser. Production/schema, static audit, regression fixtures and interaction checks are the actual available checks. |
| Real robot/dataset rerun | NOT RUN | Out of website scope; no commands sent to robots, external data not publicly reproducible. |
| Safari/Firefox/screen-reader users | NOT RUN | Current actual browser coverage is Chromium, not a device-lab or assistive-technology study. |
| Production deployment | NOT RUN | A draft PR is the delivery gate. No merge, production publish or workflow dispatch performed. |

## Fixed-environment Lighthouse

Lighthouse 13.7.0, Chromium 159.0.8154.6, mobile 412×823 DPR 1.75, simulated mobile network (150 ms RTT, 1,638.4 Kbps) and 4× CPU slowdown. Three fresh runs each for `/en/` and `/en/projects/offline-replay/`, same local static preview, no production/CDN traffic. Both pages scored 100/100/100 in Performance and 100/100/100 in Accessibility, Best Practices and SEO; every category median is 100. The baseline home single sample was also 100, so no performance gain is claimed. See evidence/lighthouse-runs.json for environment, timestamps, raw report hashes and individual metrics. These laboratory results do not establish real-user Core Web Vitals.

## Failures and practical limits

The first baseline harness run navigated from a local search index to production and failed its origin monitor. Rebuilding with the actual preview baseURL fixed it; the corrected baseline passed. A later validation launch was interrupted after detecting the server/build destination mismatch, then rebuilt at the served directory and rerun from scratch; only the completed revised matrix is counted here.

The existing vendored Hugo `.Language.LanguageCode` deprecation warning remains. No UI runtime dependency was added to avoid it. Direct network link probes were affected by transient TLS/DNS routing failures; source verification and link availability are reported separately below rather than calling transport errors broken destinations.

Remaining owner inputs: current enrollment/degree dates, genuine CV PDF/email/ORCID, research roles, original simulation repeat data, public replay input/capture protocol and authorized media. See content-gaps.md. No P0 or P1 defect remains in the completed review scope. Numeric experiment goals, literature references and proposed comparisons remain an agenda, not new findings.

## Reproduction and evidence locations

README gives the build, fixtures and browser commands. Use a matching local baseURL and G2_PREVIEW. The PR's Website checks workflow repeats production/fixture/browser validation and retains website-browser-evidence. Committed evidence/browser-results.json and capture.json contain route-by-route records; screenshots/README.md maps 32 before/after captures. Full original PNGs, raw Lighthouse reports and independent-review measurements remain in this chat's academic-v2 evidence archive. Documentation media are not emitted into the live site.

## External link availability

All 20 distinct external link destinations in the emitted HTML were probed with redirects. Nineteen returned HTTP 200, and the visual-servo DOI returned HTTP 202 (resolver challenge/accepted response, not a verified rendered publisher landing page). Direct IP overrides had transient TLS failures; repeating with normal routing succeeded. The two arXiv abstracts were also opened through the web tool. The visual-servo publication's DOI/title/abstract were checked against official IEEE and author records during Phase 5; the final DOI HTTP 202 is kept as a practical link-check limitation. See evidence/external-links.json.
