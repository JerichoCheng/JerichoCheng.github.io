# Baseline audit · 2026-12-08 AWST

| Check | Observed |
| --- | --- |
| Repository | Public; clean isolated worktree from `origin/main` at `934407181fe2cbbd40e5d7a844f0231d0d630c24`; two commits; no open G2 PR at start |
| Stack | Hugo Extended 0.166.0 (upstream archive SHA-256 verified); Node 24.22.3; vendored PaperMod, MIT, tree `f85322acd499631120b9f4381b24a505399b8af5`; no declared PaperMod release or Node build dependency |
| Pages | Workflow publishing, source main root, API status built. Last observed deployment run [34980729402](https://github.com/JerichoCheng/JerichoCheng.github.io/actions/runs/34980729402) succeeded. Production HTTP 200 confirmed independently by curl and Chromium. |
| Build | `hugo --minify --printPathWarnings --destination <temporary directory>` and `hugo server --bind 127.0.0.1 --port 1321 --disableFastRender` passed. 30 ZH / 13 EN Hugo pages. Vendored warnings for LanguageDirection, LanguageCode and LanguageName. |
| Browser evidence | 1440×900 and 375×812, light/dark, local and production. Eight screenshots and HTTP observations in the local `baseline/` evidence directory. |

The old archive, About, Projects, search and Chinese post index returned 200 in both environments. The Chinese ROS 2 article returned 200. These paths, the language roots, tags/categories, archive, RSS, sitemap, search JSON, share/edit links, code copying, conditional KaTeX, article table of contents, both series shortcodes and the 404 page are compatibility targets.

The English post index and proposed English ROS 2 article returned 404. Both kinematics and motion-planning deep links in both languages returned 404. No published articles existed at those addresses. The new English writing index points to the existing Chinese body with a visible language label. The Projects pages link to case summaries and the historical source.

The theme referenced five missing icons; `/favicon.ico` returned 404. The baseline enabled Google Analytics and included placeholder giscus configuration and private-contact candidates. G2 uses an original local icon, replaces the placeholder comment template with a conditional integration, and publishes the existing GitHub profile as the contact route.
