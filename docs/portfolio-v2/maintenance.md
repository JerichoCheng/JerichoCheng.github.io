# Maintenance and rollback

This remains the existing static Hugo site. Production deployment settings, vendored theme, runtime dependencies, original article and approved portrait asset are unchanged. Chinese remains `/`, English `/en/`, as established before this task. The brand is Home; direct CV navigation is added while retaining all existing entry points.

## Editing content

- Home: update paired strings and shared research IDs in `data/home.yaml`. Set the agenda date only when actually reviewed. Do not convert a proposed agenda into a completed finding without new evidence.
- Project: create both language suffixes using `archetypes/project.md`; fill locale, problem, approach, contribution/role, scoped result, evidence_level, status, limitations, public_evidence and media provenance before clearing draft. The build checks required fields, allowed evidence levels, paired IDs, matching locale and complete source references. Body follows overview, problem, method, contribution, results, limitations and next steps; Resources/provenance are generated.
- Research: keep matching stable heading IDs in both Markdown files. Declare hypothesis, controls, metrics, current evidence and next experiment. Register a new finding's actual experiment conditions and attribution before changing its research status.
- Ecosystem: edit `data/ecosystem.yaml` with real nodes, links and lane scope statements. Read-only hardware observations, recorded replay and motion execution require distinct wording.
- CV: update from owner-confirmed or citable public records. Do not infer degree dates, appointments, supervisors, papers or email. Add a PDF only when an authoritative, public version exists and matches the HTML.
- Media: keep genuine assets and rights/source metadata. The project schematic is labeled conceptual and is not a photograph of an experiment. No schematic belongs beside the homepage portrait.

Run the commands in README with pinned Hugo/Node. Preview builds must use the same `--baseURL` as the local server, because the search index contains absolute permalinks. Browser verification now covers all 35 nonredirect routes at 320/390/768/1024/1440/2490 px in both themes, plus reading context, keyboard, search, no-JS and role-based navigation. Set G2_SCREENSHOTS to retain the JSON and screenshots; PR CI uploads the existing website-browser-evidence artifact. Compare both languages, test external links, and review screenshots after substantive content/layout changes.

## Publication and rollback

This task prepares a draft PR. A local preview and successful tests are not a production release. The existing main-branch GitHub Pages workflow runs only after an authorized merge (or separately authorized main workflow dispatch). No extra deployment credentials or provider were added.

Baseline: `ffe6fe261306cf1459ff90f0063e3178b91f6343`. If the upgrade is merged and must be rolled back, create a normal branch from main and revert the merge commit with `git revert -m 1 <merge-commit>`; for squash/rebase integration, revert the resulting change commit(s) instead. Review the revert PR and let the unchanged build/deploy workflow deploy the approved revert. Do not reset/force-push main. The prior successful deployment is an additional recovery reference when GitHub Pages offers it; restoration is an owner-controlled action.

Known upkeep: Hugo's existing vendored LanguageCode deprecation; current education/contact confirmation; publicly redistributable replay input; genuine simulation capture or authorized robot media; subsequent experiments with explicit outcomes/denominators. Recheck links and bilingual CV when the underlying research changes. No robot repository modification is needed to maintain this site.
