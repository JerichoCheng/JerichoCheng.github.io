# Technical writing editorial standard · 技术写作规范

A reader should be able to find the engineering problem, reconstruct the reasoning, and locate the evidence for the conclusion. Open with a question scoped to a particular system, data family or evaluation. Summarize what the reader can learn in two to four points. Write both languages as full articles with the same claims and limits.

## From source to article

1. **Scope the question.** Assign one stable article ID, one primary topic and a type. Specify who needs the answer and what engineering decision the article explains. Connect related articles with links. An existing project page may supply context and provenance.
2. **Pin the evidence.** For each consequential claim, record the owning repo, full commit, path, line range or structured field, event date, verification date, platform, mode and limits. Where possible, cross-check the source record with the implementation and a report, log or structured artifact. State when the record supports a narrower claim than the public summary.
3. **Define the measurement.** Give units, reference frames, sign and zero convention, numerator, denominator, exclusions and repetitions. Identify the measurement unit of analysis, such as independent trials, historical episodes, repeated replays or frames. Describe the statistic and any dependence among samples. Use explicit unknown values for unavailable measurements.
4. **Explain the mechanism.** Show why the observed behavior followed from the setup or which hypotheses remain plausible. Pick a representation that helps the reader inspect the argument: a small formula with defined symbols, a named state transition, a code excerpt, a comparison table or an annotated recorded trace. Qualify theoretical explanations and proposed experiments in the section where they appear.
5. **State the limits near the conclusion.** Explain unrun conditions, unsuccessful cases and what measurement would distinguish competing explanations. Describe a failure with the expected behavior, observed signal, considered explanations, evidence used to resolve it and scope of the fix.
6. **Trace the contribution.** Give separate, source-supported credits for design, decision, implementation, operation, analysis and review. Name agent assistance where it affected the record. Ask the owner about any proposed first-person account or interpretation lacking a source.
7. **Review before publication.** Keep paired exact-version hashes, claim references and versions, media companions and permission decisions. Each translation receives technical, cross-language, editorial and privacy review. Public admission uses the recorded owner's approval of the specific two-file version and relevant assets.

## Evidence and correction rules

| Situation | Treatment |
| --- | --- |
| Repository test | State what the test observes, its environment and the exact scope of its assertion. |
| Mock UI or mocked component | Name the substituted component and restrict conclusions to exercised software behavior. |
| Simulation or replay | Name the simulation model or input dataset, evaluation protocol and any calibration or identity gaps. Separate stored recorded data, model coordinates and measured physical trajectories. |
| Physical observation or execution | Name the measured signals, conditions and independent outcome criteria. Keep controller status and physical task success as different quantities. |
| Planned comparison | Put the question, protocol, baseline, metrics and stop criteria in a proposal section. Mark the absence of observed results there. |
| Conflicting records | Keep versions, dates, measurement definitions and the authoritative correction. Omit unresolved disputed numbers from the conclusion. |
| Literature | Verify formal title, authors, publication year and DOI, proceedings or arXiv version. Separate a paper's claim, the local evidence and the author's interpretation. |
| Changed published conclusion | Add a dated, bilingual correction with the earlier claim, updated evidence and reader impact. Keep the original publication date. |

Use the [canonical claim register](../../portfolio-g2-1/evidence-register.json) and [media maintenance contract](../../portfolio-g2-1-1/maintenance.md). Store raw or private source locators in the owner dossier. Publication records are limited to approved citations, metadata and derivatives.

## Chinese and English review

Use simple, natural wording in each language. Keep the same conclusions, conditional language, units, counts, definitions, evidence classes, link targets, figure meanings and credits. Match explicit stable IDs for corresponding sections. Align terminology with the [glossary](terminology.md). Record dates in both versions and separate the original event date, draft review date and actual publication date.

Mark each open finding P0–P3. P0 covers disclosure, fabricated evidence or serious attribution/safety errors. P1 covers core claim, unit or denominator errors and blockers to basic accessibility. P2 covers meaningful interpretation, language parity, citation or interaction defects. P3 covers minor presentation. Log the evidence, change, exact version and retest for each finding. Public candidates must resolve P0–P2. Record who or what reviewed it and the scope of the review.

Score each of problem, depth, evidence, method, limitations, attribution/permission, bilingual parity and readability from 0 to 2. Require 14/16 and at least one point in each category. Require full credit for evidence and attribution/permission. Score is an editorial aid and depends on the version under review.
