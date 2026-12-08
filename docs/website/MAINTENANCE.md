# Maintenance

## Posts and navigation

Use `content/posts/slug.zh.md` and `content/posts/slug.en.md`. Matching paths create language equivalents. Keep historical dates and slugs. A translated abstract in a Chinese article does not create a translated route. The English index lists its own articles when available and links to Chinese writing otherwise. Tags, archives, per-language RSS, search, edit links, and the article table of contents remain available.

Use `math: true` for articles that need KaTeX. This opts that page into the existing versioned jsDelivr assets. `series-links` accepts a title and inner content. `series-note` accepts a summary, link and link text. Add aliases if an already-published slug moves, and add the old route to the verifier.

## Projects and research

1. Start with the project archetype in both languages. Keep `id` equal to the shared file stem. `status` describes the scoped result. Use `validation_modes` for actual evidence modes and a specific contribution for `role`.
2. Add each source with `title`, `kind`, `scope`, and `pinned_ref`. Use a public HTTPS `url` or a historical site `page`. Validate source visibility while signed out. Include recorded evidence date, sample accounting, unit, conditions, and scope for numerical results. Update `last_verified` after examining the source.
3. Record field-level changes in [Content evidence](CONTENT-EVIDENCE.md). If an agent prepared or ran an experiment, name its role accurately and link to the run evidence. For a proposal, use the Research page and title it as a question or hypothesis. For a dataset or paper, add a public result or publication entry only after the owner has authorized its source and stated its actual status.
4. Set matching draft flags and `featured` in both languages. Home and index source their rows from published project pages. Preview incomplete paired pages with `hugo server -D` locally.
5. Add media with path, alternative text, caption in the page, provenance, rights, and validation mode. Size image assets for their display slot. For an approved video use a poster and user-triggered playback with a text alternative. Keep private captures and raw datasets outside the repository. To add a CV PDF, use the owner-approved file, link it beside the HTML CV, and verify it in both languages.
6. For a public milestone, link to a merged or tagged record and use the verified date. `data/home.yaml` owns bilingual homepage text. `data/ecosystem.yaml` owns lane labels and module anchors. The ecosystem pages explain each node. Keep diagram relationships aligned with the linked architecture.

## Preview, review and rollback

Use the commands in the [README](../../README.md). `scripts/check-fixtures.sh` creates a disposable site with both series shortcodes, syntax highlighting, KaTeX, and draft/future/expired posts. It checks production output without writing those fixtures into source. `G2_EXTERNAL_BROWSER=1` adds the live GitHub evidence click to local browsing. CI tests the target before it could deploy.

Review the rendered diff and the current PR check, confirm new public content and rights, and merge through normal controls. The Pages build takes the configured base URL and deploys only from `main`. For a rollback after a release, open a revert PR for the G2 merge (or its commits in reverse order), review its build, merge normally, and verify the Pages run plus the live homepage and old article URL. The original G2 base was `934407181fe2cbbd40e5d7a844f0231d0d630c24`.

Keep `themes/PaperMod/` intact during content-only changes. `layouts/baseof.html` and the site-level head, search, project, and dossier layouts adapt the theme. Check overrides against upstream template changes on a version upgrade. The vendored RSS and Open Graph templates still emit a Hugo deprecation notice about `LanguageCode`.
