# Phase 00 · Website baseline

Verified on 2026-12-09 AWST. Source is [main at 64dec597230346d68dcdb8943b8feb706d72d48e](https://github.com/JerichoCheng/JerichoCheng.github.io/tree/64dec597230346d68dcdb8943b8feb706d72d48e). The independent local worktree started clean on `codex/technical-writing-g1`. The target had no open PR when checked. The previous website upgrade was idle in the visible Codex chat inventory. Registry entries for other robotics work had stale heartbeats, which do not establish whether work is active. The existing site worktrees remain in place.

| G2 change | Merged PR | Merge SHA |
| --- | --- | --- |
| Academic Portfolio V2 | [#5](https://github.com/JerichoCheng/JerichoCheng.github.io/pull/5) | `873847dd18ecb1c581125ad510090f11fbc017e1` |
| Homepage flagship and Writing priority | [#6](https://github.com/JerichoCheng/JerichoCheng.github.io/pull/6) | `55920d4e8b6690d8d675170e89cbf04451f543ec` |
| Evidence expansion | [#7](https://github.com/JerichoCheng/JerichoCheng.github.io/pull/7) | `e04b7251c08562e65f725a92f3014be3dd952261` |
| Media components and review gates | [#8](https://github.com/JerichoCheng/JerichoCheng.github.io/pull/8) | `e01c1c6189cb004d6ebeba858431504379d1f5bc` |
| Approved media and scientific figures | [#9](https://github.com/JerichoCheng/JerichoCheng.github.io/pull/9) | `64dec597230346d68dcdb8943b8feb706d72d48e` |

The last successful GitHub Pages deployment, ID `8394995767`, points to main at the SHA above. The latest successful `Website checks` was on PR #9 head `c7ed711bf3539203e950d00162c58dc8d1e273e0`. The PR workflow triggers on pull requests, while the Pages workflow runs from main. Deployment success was recorded at 07:53 AWST. Independent live GETs returned HTTP 200 for both Writing indexes, both archive pages, both Writing feeds, both search indexes and the historic article. The live Writing indexes and article matched the local production HTML byte for byte. [Pages run](https://github.com/JerichoCheng/JerichoCheng.github.io/actions/runs/48190856911), [PR checks](https://github.com/JerichoCheng/JerichoCheng.github.io/actions/runs/48190341052).

## Routes and content

| Surface | Baseline |
| --- | --- |
| Navigation | Home via brand, followed by Projects, Research, Ecosystem, Writing, About and CV. Search and language controls are in the header. Home leads with the flagship and Writing after the author introduction. |
| Rendered site | 62 HTML documents including redirects, 2,048 internal references, 138 emitted files. |
| Writing indexes | `/posts/` and `/en/posts/`. One original Chinese article and zero paired article translations. Section listing paginates local posts. The empty English list links to the Chinese article with a language note. |
| Historic article | `/posts/ros2-arm-overview/`, published 2026-09-15, with a TOC, inline code and an English abstract. No fenced code or active math rendering. English control leads to `/en/posts/` and the article declares only its actual Chinese alternate. |
| Utility routes | `/tags/`, `/archives/`, `/search/` and their English equivalents. Archive falls back to the original when a locale has no articles. |
| Writing feeds | `/posts/index.xml` contains one item. `/en/posts/index.xml` contains zero items. |
| Full-text search | `/index.json` has 13 entries including the Chinese article. `/en/index.json` has 12 entries and no article. Local Fuse index includes title, summary and plain body. The search page provides a native Writing link when JavaScript is unavailable. |
| Code and math features | PaperMod highlighting and copy support are configured. The opt-in KaTeX partial uses pinned CDN references and the compatibility fixture exercises the opt-in contract. |
| Approved evidence | 58 claims with `PUBLIC_LIMITED` permission and decision, 24 additional sources, 2 dataset metadata records and 9 milestones. |
| Approved media | 21 primary registry records including ArmPi, with 20 G2.1.1 release items. The media provenance report records three excluded source groups. |

## Source contracts

The product remains Hugo Extended 0.166.0 with vendored PaperMod. Node 24.22.3, npm 11.19.1, Playwright 1.62.1 and axe-core 4.14.1 support verification. Python 3.12.3 runs the source and output gates. The checkout has a default and a project archetype. The root README and workflows give the current conventions. No tracked AGENTS or CONTRIBUTING file applies within this checkout.

The Writing list and utilities are in `layouts/posts/list.html` and `layouts/_partials/g2/writing-tools.html`. The historic article uses Hugo's normal PaperMod single-page resolution. Site locale, output types and the tag/category taxonomy live in `hugo.yaml`, with text under `i18n/`. PaperMod supplies the baseline RSS and search JSON templates.

The G2 claim index reads a single canonical register and validates required fields, HTTPS source links and uniqueness. References are checked for both permission and disclosure decision. Hugo validates media hashes, expected files, permissions and content cross-references. The Python media gate binds the complete approved bundle and validates companion files. The research checker verifies approved aggregate inputs without starting a simulator.

- [Portfolio V2 design and maintenance](../../portfolio-v2/README.md)
- [G2.1 maintenance](../../portfolio-g2-1/maintenance.md), [evidence register](../../portfolio-g2-1/evidence-register.json), [repository audit](../../portfolio-g2-1/repository-audit.md)
- [G2.1.1 publication report](../../portfolio-g2-1-1/publication-report.md), [media provenance](../../portfolio-g2-1-1/media-provenance.json), [scientific inputs](../../portfolio-g2-1-1/research/README.md)

Current rerun results live in [the QA ledger](qa-report.md). The checked source tree contains an inherited Hugo deprecation warning for PaperMod's `.Language.LanguageCode`.

## Baseline visual review

The 390 px Chinese Writing page puts its heading, utility links and the dated article in one column. At 1440 px the dark English Writing page uses the existing wide editorial spread with the introduction and utilities beside the Chinese article link and explicit language note. Both use the established paper and ink palette and serif headings. The existing button labelled “Topics” or “主题” leads to the PaperMod tags surface. Keep that distinction visible when introducing the new dedicated columns.
