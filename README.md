# Jericho Cheng · Personal Website

A bilingual Hugo site about robotic manipulation, motion planning, and reproducible evaluation. Chinese lives at `/` and English at `/en/`. PaperMod is vendored under `themes/PaperMod` with its MIT license.

## Run locally

Use [Hugo Extended 0.166.0](https://github.com/gohugoio/hugo/releases/tag/v0.166.0) and Python 3. Node 24.22.3 and npm are for browser verification. The static build has no Node dependency.

```bash
hugo version
hugo server --baseURL http://127.0.0.1:1322/ --bind 127.0.0.1 --port 1322 --disableFastRender
```

Open `http://127.0.0.1:1322/` or `http://127.0.0.1:1322/en/`. The version- and checksum-pinned Linux AMD64 installer is `scripts/install-hugo-linux.sh <bin-directory>`. For other platforms use the official release.

## Verify a change

```bash
hugo --minify --printPathWarnings
python3 scripts/check-site.py public
scripts/check-fixtures.sh
npm ci
npx playwright install --with-deps chromium
# Build and serve the exact preview to be enumerated.
hugo --minify --baseURL http://127.0.0.1:1322/ --destination /tmp/website-preview
# In another terminal: python3 -m http.server 1322 --bind 127.0.0.1 --directory /tmp/website-preview
G2_SITE_DIR=/tmp/website-preview npm run test:browser
git diff --check
```

The verifier checks rendered pages, resources, anchors, bilingual metadata, historical routes, RSS/sitemap, search indexes, asset size and blocked output. The browser suite checks responsive, keyboard, language, theme, search, and privacy behavior. Set `G2_SCREENSHOTS=qa-output` to retain screenshots and JSON, `G2_PREVIEW` to override the preview URL, `G2_SITE_DIR` for the matching build directory, or `G2_CHROME` to use an existing Chromium executable. Routes are enumerated from the build, excluding redirects; new pages automatically join all six widths and two themes.

## Content and publishing

- Preserve the article slug and language suffix when editing a post. Draft by default with `hugo new content posts/my-note.zh.md`.
- Put paired project cases in `content/projects/`. Use `hugo new content --kind project projects/my-case.zh.md` and create the matching English file when ready. Document evidence and limits in the front matter before publishing.
- The home introduction and architecture lanes are bilingual data files. Technical claims and local media are documented in [Content evidence](docs/website/CONTENT-EVIDENCE.md).
- PRs run `Website checks`. The existing Pages workflow builds and deploys from `main`; review and merge the PR through the normal repository controls.

[Maintenance and rollback](docs/website/MAINTENANCE.md) · [Baseline](docs/website/BASELINE-AUDIT.md) · [Design](docs/website/DESIGN-SPEC.md) · [QA evidence](docs/website/QA-REPORT.md) · [Skills record](docs/website/SKILLS-REPORT.md).

[Academic Portfolio V2: changes, phase gates and evidence](docs/portfolio-v2/README.md) · [Current QA](docs/portfolio-v2/qa-report.md) · [Before/after screenshots](docs/portfolio-v2/screenshots/README.md).

[Generation 2.1: execution and evidence](docs/portfolio-g2-1/README.md) · [G2.1 maintenance](docs/portfolio-g2-1/maintenance.md) · [G2.1 QA](docs/portfolio-g2-1/qa-report.md).
