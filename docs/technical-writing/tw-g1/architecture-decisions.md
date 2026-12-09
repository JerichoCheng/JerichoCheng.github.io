# TW-G1 architecture decisions

| Date | Decision | Grounds |
| --- | --- | --- |
| 2026-12-09 | Branch from the verified PR #9 merge. Keep the current G2 visual system and Hugo/PaperMod stack. | The deployed tree already contains the approved evidence components and current flagship hierarchy. Baseline tests exercise the inherited behavior. |
| 2026-12-09 | Preserve the original article route and existing locale behavior through the baseline. | The original page has no paired English article and is reachable through the English Writing fallback. Route probes establish the current behavior for later regression checks. |
| 2026-12-09 | Store owner review material in a separate, owner-only local directory. | Article permissions bind approved content and source versions. The website checkout is the public delivery boundary. |
| 2026-12-09 | Use the existing claim register and version-bound media gate as the source of approved publication metadata. | The current Hugo and Python validators already enforce claim decisions, media hashes, companion files and approved scope. |
