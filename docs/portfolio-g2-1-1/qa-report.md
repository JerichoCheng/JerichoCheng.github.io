# G2.1.1 verification

> PR #8 implementation snapshot. The owner-authorized media release and its current verification are documented in [publication-report.md](publication-report.md).

The public branch contains component/validation/test changes and inherited approved production content. New research media and their result values remain in a separate private review package.

| Check | Actual result |
|---|---|
| Production Hugo + source/publication audit | PASS; 52 HTML, 1462 internal references, 84 files, 0 errors |
| Existing compatibility fixtures | PASS; series/code/copy/opt-in math and draft/future/expired exclusion; 6 negative gates |
| New media fixtures | PASS; 4 positive records(video/chart/screenshot plus inherited photo), 18 negative rejections |
| Public Chromium regression | PASS; 41 actual routes ×6 widths ×2 themes =492 renders; 82 axe scans; 11 interaction journeys; 0 serious/critical findings |
| Private Chromium regression | PASS; 47 actual routes ×6 widths ×2 themes =564 renders; 94 axe scans; 11 interaction journeys; 0 serious/critical findings |
| Post-review affected pages | PASS; 4 routes ×6 widths ×2 themes =48 renders; 8 axe scans; 11 interaction journeys; 0 serious/critical findings |
| Synthetic native media | PASS; EN/ZH keyboard play/pause, seek, poster, VTT cues and no-JavaScript text; 0 pre-interactionMP4 requests |
| Private actual media | PASS; 7 integrated films across EN/ZH =14 playback/seek/caption tests; 6 no-JavaScript routes; 0 pre-interactionMP4 requests |
| Offline media inspection |8 derived films fully decoded and probed; source timing and unequal-duration hold explicit; metadata/audio checks recorded privately |
| Scientific numeric checks |26 independent standard-library checks passed; PI independently checked source aggregations and both stored trajectories |
| Lighthouse |62 actual reports:48 initial repeated measurements, 11 final/repaired-page measurements, 3 finalStudio measurements |
| Privacy/code review |Two P1 publication bypasses repaired; independent scoped recheck passed; candidate derivative byte matches in public worktree:0 |

Widths:320/390/768/1024/1440/2490; light and dark. The route matrix enumerates the actual built HTML and checks required historical routes; it does not assert an old fixed route count. Chromium 159.0.8154.6 was used locally. Firefox/WebKit and physical-device testing: **NOT RUN**.

The five public Lighthouse routes(home, PiPER, Studio, Datasets, Research) each had 3 initial runs. Their medians were 100 in performance/accessibility/best-practices/SEO. A final smoke measurement on all five again scored 100 in all four categories. Public page transfer increased only by the shared component CSS; individual route medians and LCP/CLS/TBT/bytes are in `evidence/public-lighthouse-summary.json`.

The private candidate routes also had repeated measurements. Final repaired replay and Studio measurements scored 100 performance/accessibility/best-practices, withCLS0. Private preview SEO66–69 is expected from deliberate noindex and private-review links. Noindex remains enabled. These local mobile-throttled scores are measurements, not field performance or laboratory robot validation. Lighthouse 13.7.0 used its mobile simulated-throttling defaults; exact settings and raw reports are retained privately. The first measurement wrapper ended with 143 after all 48 JSONreports and its summary were written; completeness and every report were separately checked, then final reruns exited 0.

One replay heading-order issue initially scored 99 accessibility; its context-neutral media title was fixed and 3 reruns scored 100. Independent UI review also repaired distinct replay identities, source-table disclosure, descriptive visible full-size links and small-crop caption width. Final manual checks verified keyboard full-size navigation, source-table disclosure and 672 px caption measure around the 180 px crop. Screenshots were decoded before final capture; initial capture races are not used as proof.

Impeccable source detector returned[]for the two requested targets. Four URL detector attempts failed browser launch in the isolated environment and are **failed scans**, not clean findings. Independent Playwright inspections and the real regression matrix provided rendered evidence. A Studio capture-index commit could not be resolved publicly; it remains a private provenance gap, not a new public source claim.

CI runs the source gate before Hugo. Its browser artifact contains only inherited public pages and self-authored synthetic fixtures. The local private preview, raw logs, source inventory and actual candidates are never CI inputs/artifacts. The code was reviewed independently; agent review is not human PI endorsement.

Screenshots in `screenshots/` are actual browser captures:before/after inherited homepage at 390/1440 and the synthetic component fixture. The homepage remains visually consistent because new research media are not yet approved. Before/after candidate case captures and the full private test output are delivered privately.
