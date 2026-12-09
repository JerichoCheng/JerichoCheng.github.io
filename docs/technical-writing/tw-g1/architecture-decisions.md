# TW-G1 architecture decisions

| Date | Decision | Grounds |
| --- | --- | --- |
| 2026-12-09 | Branch from the verified PR #9 merge. Keep the current G2 visual system and Hugo/PaperMod stack. | The deployed tree already contains the approved evidence components and current flagship hierarchy. Baseline tests exercise the inherited behavior. |
| 2026-12-09 | Preserve the original article route and existing locale behavior through the baseline. | The original page has no paired English article and is reachable through the English Writing fallback. Route probes establish the current behavior for later regression checks. |
| 2026-12-09 | Store owner review material in a separate, owner-only local directory. | Article permissions bind approved content and source versions. The website checkout is the public delivery boundary. |
| 2026-12-09 | Use the existing claim register and version-bound media gate as the source of approved publication metadata. | The current Hugo and Python validators already enforce claim decisions, media hashes, companion files and approved scope. |

## Writing routes and article composition

- Use paired Hugo topic pages at `/topics/<id>/` and `/en/topics/<id>/`. The titles and scopes come from the pages themselves. Legacy tags remain separate. The original article participates in Systems Engineering through its explicit historical route.
- Use Hugo's series taxonomy and an explicit `series_order` with paired term titles. The Writing landing and article navigation show series with at least two available members in the locale. Use native Hugo pagination for the full Writing index.
- Keep full-text search indexes per locale and include the summary, tags and localized topic alongside the plain body. The Writing list and archive expose untranslated Chinese articles in English with an explicit language note. RSS and SEO follow Hugo's actual locale and translation relationships.
- New articles use an explicit `writing` layout so the legacy detail template and original article remain intact. Preserve exact heading anchors for paired drafts, and use native article/source navigation and related entities. Render TeX as static MathML at build time through Hugo's embedded KaTeX. The inherited opt-in KaTeX contract is retained for legacy pages and fixtures.
- Public content has standard Hugo discovery. The full review candidate is generated into a separate local tree with draft rendering and a loopback-only origin, with a review marker and noindex metadata.
