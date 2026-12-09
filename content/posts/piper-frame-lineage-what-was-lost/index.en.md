---
id: tw-013
translationKey: tw-013
title: What Was Lost Between 26,127 and 25,541 Frames?
summary: The PiPER X conversion shed 586 rows from the same recording. The lineage
  audit shows which state values disappeared and how retiming altered the dataset.
locale: en
article_type: data-audit
topics:
- learning
slug: piper-frame-lineage-what-was-lost
claim_ids:
- G21-DATA-01
- G21-DATA-02
- G21-DATA-03
- TW-013.c04
- TW-013.c05
- TW-013.c06
evidence_modes:
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-011
- tw-014
- tw-016
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- replay-reproducibility
featured: true
series:
- recorded-data
series_order: 3
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-013
publication_status: approved
author: Jericho Cheng
---
The PiPER X reference recording still had 51 episodes after conversion. Its row count had fallen from 26,127 to 25,541. An episode total would miss the difference entirely. The offline audit asked three questions that matter to training: what caused a row to be dropped, which recorded state values could still be found, and whether the retained samples kept their original spacing.

## Follow a row through the importer {#lineage}

Each raw row refers to a top camera image, a left-wrist image and a state vector containing six arm joints and one gripper coordinate. The audit aligned each video to the episode using its metadata start time plus the row timestamp, multiplied by the nominal 30 fps and rounded to a decoded frame index. It compared hashes of decoded pixel bytes. A match in **either** view against that view's image in the **last retained row** drops the candidate. A dropped row does not update the reference. Comparing against the last *raw* row instead would change the lineage whenever drops occur in sequence.

The audit checked two layers. It recovered the retained counts and compared the ordered, canonical state sequence to the native data in all 51 episodes using an absolute tolerance of 10⁻⁹. It also checked the first retained top-camera PNG against the corresponding decoded raw image in every episode. Those 51 sampled hashes matched. The audit decoder was OpenCV and the importer used PyAV. The sample verifies the selected pixels, while the all-episode result describes state sequences and counts.

## Count what went missing {#state-and-time}

| Check | Result | Denominator or definition |
| --- | ---: | --- |
| Raw rows | 26,127 | 51 episodes |
| Retained rows | 25,541 | The same 51 episodes |
| Omitted rows | 586 | Raw minus retained |
| Omitted rows with a retained state key | 492 | 586 omitted rows |
| Omitted rows without a retained state key | 94 | 586 omitted rows |
| Shortening of the native timeline | 19.53 s | Sum of duration differences over 51 episodes |

For the membership check, the audit rounds each canonical seven-coordinate tuple to eight decimal places and searches the entire retained corpus. The 94 are rows whose keys are absent; the keys do not have to be distinct from one another. The top view triggered 381 times and the left wrist 242 times. Their sum exceeds 586 because both views can trigger on the same row. Five of the 94 absent-key rows fall between retained states spanning at least five gripper recorder units under the audit's indicator, a clue about the phases affected.

The values can match while time changes. The audit subtracts each native first-to-last timestamp span from the corresponding raw span. The differences total 19.53 seconds, and the episode with the largest reduction loses about 0.93 seconds. A model that treats adjacent native indices as uniformly spaced can see the same pair of values as a faster transition than the original timestamp gap implies. This matters to any action horizon defined in seconds.

## What to preserve in the next conversion {#preservation}

Keep source timestamps, native indices, the old-to-new row map and a reason for each omission. Inspect joint changes, gripper changes and timing in separate units. A norm combining radians with metres is a descriptive feature, with no direct interpretation as a physical error. A useful subsequent comparison would freeze a timing-preserving version alongside the current conversion and evaluate both under the same split. The existing 586/586 benchmark passed its lineage attribution criterion using records exported from this audit. No policy comparison or independent camera-to-bus synchronization or physical calibration was established.

## Evidence and sources

- KIC full historical dataset audit (pinned record in the owner dossier)
- [Evidence summary and per-episode audit](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/evidence/20261208_kic_g12/image_dedup_audit.json)
- [Deduplication audit implementation](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/scripts/kic_image_dedup_audit.py#L111-L225)
- [Registered image-lineage benchmark report](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/evidence/benchmark_20261208_kic_g12/image-lineage.json#L15-L80)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

- [Approved scope on the existing site](https://jerichocheng.github.io/en/datasets/)


![Image deduplication and state accounting across 51 episodes](figures/lineage-en.svg)
