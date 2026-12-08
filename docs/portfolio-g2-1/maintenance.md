# Maintaining G2.1 content

Keep the existing Hugo/PaperMod stack, tokens, paired routes and Home order. No frontend API supplies claims; all content is reviewed at build time.

## Preview and edit

Use the pinned Hugo Extended version installed by `scripts/install-hugo-linux.sh`; install Node dependencies from the existing lockfile with `npm ci`. Run `hugo server --bind 127.0.0.1 --baseURL http://127.0.0.1:1313/`. Edit both language files and inspect desktop and phone widths. For example, change a verified description in `content/projects/studio.en.md` and `.zh.md`, then rebuild with `hugo --minify --printPathWarnings` and run `python3 scripts/check-site.py public`.

## Evidence and content fields

1. Read the owning public report and pin its full SHA. Add a complete claim in `evidence-register.json`: paired claim text, URL/ref/date, mode, denominator/metric definition, contribution, limitation and permission decision. Only PUBLIC/PUBLIC_LIMITED entries may be referenced. Never put secret or unapproved source values in a public Git repository, including draft files.
2. Create paired cases from `archetypes/project.md`; retain existing required fields. Optional `claim_ids`, `evidence_modes`, `media_ids` and `dataset_ids` add traceability; old pages remain compatible. Supported fine modes: planned, implementation, simulation, offline, hardware-readonly, hardware-execution, hardware-task-evaluation, production. A strongest observed mode does not validate every component.
3. Add an original logical flow to `data/case_flows.yaml` with paired labels; insert `{{< case-flow "stable-id" >}}`. Use `evidence-table` with a descriptive localized label for a wide matrix. Preserve existing research anchors and distinguish proposed method from measured result.
4. Dataset metadata lives in `data/datasets.json`; keep versions in one family when they derive from one recording. Supply task semantics, units, temporal/QC limits, splits, licensing and actual access status. Do not add a download button without a licensed, accessible package.
5. Approved media belongs under `static/media/projects/<id>/`. Verify pixels/rights, strip EXIF/GPS, preserve truthful framing, compress, and record source/derived SHA256, dimensions, date, mode, rights, scope and paired alt/caption in `data/media.json`. Include the license. Insert `{{< evidence-media "media-id" >}}`; no raw originals, weights or private media.
6. Update `data/milestones.json` manually after reading the report/tag/merge. Use a stable ID, actual event date/type/status, pinned source and paired title/scope. Keep 6–10 useful milestones; a tag or merge is not hardware acceptance. No automatic frontend GitHub sync.

## Review and release

Run production checker, fixture suite and the complete browser matrix using `G2_SITE_DIR` for the matching preview output; inspect screenshots and fresh Lighthouse reports. Unknown claims, wrong locale and missing/unapproved media fail the Hugo build. Inspect generated search/RSS/metadata and staged diff for private information. Keep owner approvals in `owner-approval-checklist.md` and describe remaining content gaps honestly.

Open a draft PR and check the current HEAD workflow. Merge and production deployment require a separate owner instruction. Use the existing Pages workflow; rollback through a normal revert PR, preserving history and protection. Never fix content by force-pushing main or changing production settings.
