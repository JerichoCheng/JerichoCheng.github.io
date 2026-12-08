# Media evidence maintenance

This change extends the existing Hugo/PaperMod evidence system. The owner-authorized release adds the reviewed derivatives to production content. Further research candidates require their own publication decision before entering this repository.

## Add a reviewed asset

1. Verify source ownership, institution/participant permissions where applicable, source identity, session, mode, timing, metric definition and sample denominator. Keep raw data and private source locators outside Git.
2. Derive a web rendition offline. Preserve the original time scale and complete outcome. Record all crops, masks, held frames and transformations. Keep hardware observation, teleoperation, stored simulation replay, policy evaluation, Mock UI and offline analysis distinct.
3. Obtain approval for the exact file bundle and both language captions, including adaptation and public hosting. A readable directory or authenticated machine account supplies no publication permission.
4. Add the approved rendition and companion files under `static/media/`. Add its record to the existing `data/media.json`; do not create a parallel public manifest.
5. Run the source validator, production build, output audit, negative fixtures and browser checks. Review the rendered scientific meaning and privacy boundaries. Submit a draft PR.

New records use `permission_status: PUBLIC_APPROVED` and one mode from the validator's documented enum. Required common fields retain the existing `media_id`, `path`, dimensions, source URL/hash, rights, license, date, processing, approved scope and EN/ZH alt/caption/source label. Every record requires at least one claim reference. Empty, unknown and unapproved indirect references are rejected by the source gate and the existing approved-claim register.

Videos add a poster, EN/ZH VTT tracks, a transcript and descriptive control labels. Charts add SVG, PNG fallback and a localized table (`caption`, `headers`, `rows`). Screenshots/charts have a visible full-size action with a subject-specific accessible name. For bilingual internal sources, set `source_page` and `source_anchor`; the shortcode resolves the page through the current language and preview origin. Optional `native_size` preserves small historical crops at their original size without shrinking the caption column. `evidence-gallery` groups supporting figures responsively.

Every new record includes `file_sha256` for the main asset, license and all companions. `approval` includes `reference`, `date`, `scope`, `asset_sha256` and `bundle_sha256`. The bundle digest is SHA256 of UTF-8 JSON of the entire record except `approval` and `permission_status`, sorted by key, compact separators, Unicode preserved. `scripts/check-media.py` exposes `bundle_digest()` to calculate it. A calculated digest is a version identifier; it does not grant permission. Record the actual approval reference before using the approved state.

The inherited ArmPi record is frozen to its exact reviewed bundle. Other inherited static media have fixed hashes. To change an inherited rendition, obtain a new review and update the explicit baseline in the same reviewable PR; do not reuse the old approval implicitly.

## Verify

```sh
python3 scripts/check-media.py
hugo --minify --printPathWarnings
python3 scripts/check-site.py public
scripts/check-fixtures.sh
python3 scripts/check-media-fixtures.py
npm run test:browser
```

The output checker accepts an optional second argument for a local preview origin. Production defaults to the real site origin.

For local native-video verification, preserve the temporary fixture build and run the range-aware loopback server:

```sh
python3 scripts/check-media-fixtures.py /tmp/website-media-fixture
node scripts/serve-preview.mjs /tmp/website-media-fixture/public 1343
# In a second terminal:
node scripts/media-browser-qa.mjs
```

The server binds only `127.0.0.1`, supports byte ranges and serves only the specified built webroot. It is a development tool. Stop it with Ctrl-C. `G2_CHROME` selects an existing Chromium executable. `G2_MEDIA_PREVIEW`, `G2_MEDIA_ROUTES` (JSON array) and `G2_MEDIA_REPORT` configure local testing. CI uses synthetic patterns only.

## Budgets and regression boundaries

Main video: at most 8 MiB; poster: 200 KiB; screenshot: 300 KiB; chart SVG: 150 KiB. Other assets retain the 1 MiB output limit. Keep videos `controls`, `playsinline`, `preload="none"`, with no autoplay. Use local assets, captions, full-size links and text/data alternatives; do not add tracking or third-party hosting as an incidental change.

The source validator rejects unregistered static files except code files with JS/CSS extensions. Code remains subject to diff/privacy review. Approval is bound to the file hashes and caption/metadata bundle. Production and PR checks run the source validator before Hugo; do not replace this sequence with a build-only check.

Private review builds and their screenshots, source indexes, raw logs and approval records remain outside the repository and CI. Never point an artifact upload or local server at their parent staging directory. Only a separately prepared derivative webroot may be served locally.

## Rollback

Revert the feature commit through a normal reviewable PR. Existing content, routes, portrait, search, theme, CV and historical articles are preserved. No Pages setting, production deployment authority or robot repository is changed by this work.

## Scientific figure inputs

The owner-authorized, sanitized aggregates and stored model coordinates are in `research/`. `python3 scripts/check-research-data.py` verifies counts, denominators, terminal conditions, angular statistics, release statistics and complete source-frame/presentation-clock sequences without a simulator. `python3 scripts/rebuild-evidence-figures.py --out /tmp/replay-figures` reproduces the four figures with NumPy/Matplotlib. Neither command accesses a device or runs physics.
