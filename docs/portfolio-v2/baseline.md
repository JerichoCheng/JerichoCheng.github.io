# Phase 0 · Baseline

Base SHA `ffe6fe261306cf1459ff90f0063e3178b91f6343`. Clean checkout on `feat/academic-portfolio-v2`. Public repository JerichoCheng/JerichoCheng.github.io. Hugo Extended 0.166.0, vendored MIT PaperMod tree `f85322acd499631120b9f4381b24a505399b8af5`, Node 24.22.3, Python 3.12.3. No repository-specific AGENTS.md or contribution guide was found. Read the README, prior design/evidence/maintenance documents, current templates and supplied task instructions.

Production deploys from main via the existing GitHub Pages workflow. A PR has a separate unprivileged verification workflow. Public home was previously verified after the latest merge. Work in this branch is for review.

## Reproduction and inventory

`hugo --minify --printPathWarnings` succeeded. Static audit passed 46 HTML files and 1,106 internal references. Hugo emitted the existing vendored LanguageCode deprecation warning. Static preview at port 1330. Baseline Lighthouse 13.7.0 mobile home single load scored 100 in the four categories, recorded as a baseline sample.

Enumerated 35 non-redirect HTML routes including both languages, all terms and the original post. Captured every route at 1440, 1024, 768, 390 and 320 px (175 renders, zero overflow or HTTP errors). Images, layouts, data, content and external links are inventoried in local baseline/inventory.json. Captures are under the chat's academic-v2/baseline/screenshots directory; the desktop and mobile contact sheets were visually reviewed. Redirect HTML is audited by the link checker.

## Priorities

| Priority | Class | Finding |
| --- | --- | --- |
| P0 | Content | Homepage omits dated educational identity, and representative work omits the observed result. |
| P0 | Evidence | Cases need explicit methods, failures, future experiment and evidence appendix. |
| P0 | Research | Agenda needs controls, metrics, next experiment and verified related work. |
| P1 | Layout | Oversized case headings compete with evidence; wide layouts need a consistent reading measure. |
| P1 | Mobile | Three-column ecosystem lane labels are compact; stack the lanes vertically. |
| P1 | Interaction | Language switching loses section context. |
| P2 | Engineering | Existing vendor deprecation remains. No dependency migration needed. |

Skills read and applied are frontend-design (subject-led hierarchy and copy), ui-ux-pro-max (design-system query), and impeccable (adaptation, audit and critique rules). Exact file digests and artifacts are recorded in skills.md. The first baseline browser run followed production canonical URLs from the local search index and failed the origin monitor. The preview was rebuilt with its actual base URL and rerun. That harness setup failure is retained in the local logs.

Phase 0 gate passed. The corrected baseline browser run completed 252 renders, 62 axe scans and five journeys, with zero serious/critical findings.
