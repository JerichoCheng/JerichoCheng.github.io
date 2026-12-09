---
id: tw-018
translationKey: tw-018
title: Why Mixed-Unit Errors Can Mislead Policy Evaluation
summary: A calculable ranking reversal shows why radians and metres need a declared
  cost model. The PiPER X benchmark adds an executable guard against the historical
  mixed-unit score.
locale: en
article_type: engineering-case
topics:
- reproducibility
slug: mixed-unit-robot-policy-error
claim_ids:
- TW-018.c01
- G21-LEARN-02
- TW-018.c03
evidence_modes:
- offline
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- Reproducibility
related_article_ids:
- tw-016
- tw-019
related_project_ids:
- offline-replay
related_research_anchors:
- replay-reproducibility
series:
- recorded-data
series_order: 5
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-018
publication_status: approved
author: Jericho Cheng
---
Turning metres into millimetres should not change which robot moved more accurately. Yet an action-error average can reverse a policy ranking after that change alone. The mistake is to add six angular errors and one distance error as bare numbers. The historical PiPER X benchmark encountered this issue and the current evaluator enforces a guard against its frozen legacy metric.

## A ranking that depends on the display unit {#counterexample}

Consider this illustrative calculation. Each of six revolute joints has the stated absolute error. A plain mean adds those six numbers to the gripper error and divides by seven.

| Policy | Each joint | Gripper error | Mixed number with metres | Mixed number with millimetres |
| --- | ---: | ---: | ---: | ---: |
| A | 0.01 rad | 10 mm | 0.0100 | 1.4371 |
| B | 0.02 rad | 1 mm | 0.0173 | 0.1600 |

A's two numbers come from `(6 × 0.01 + 0.010) / 7` and `(6 × 0.01 + 10) / 7`. A has the smaller joint error; B has the smaller gripper error. Re-expressing the same physical distance changes neither fact. The mixed score nevertheless chooses A in one column and B in the other. Dividing by the number of coordinates does not resolve the units.

## Why the old benchmark cannot qualify a policy {#guard}

The recorded v1 teacher-forced evaluation used observations from one held-out episode. It labelled the aggregated error in radians while including both the six joints and a gripper coordinate. The suite had no declared thresholds and its verdict was inconclusive. Frozen v2 proposed a first-step threshold for a future holdout, derived from declared slot geometry and a lever-arm assumption. Its own description limits it to that future capture. The design calculation is not a measurement and cannot retroactively grade the old episode.

The benchmark now requires a matching `source_unit` where a metric declares a physical unit. Its tests distinguish missing, matching and conflicting units. For the frozen legacy v2 metrics, the runner raises when it encounters `legacy_mixed` before it scores any samples. This guard catches an interface inconsistency; it cannot recognize upstream arithmetic that mixed units and then attached a plausible label.

The current learning evaluator retains the legacy fields for traceability, and can report unit groups when action names and units are supplied. It separates padded from valid-window variants. That capability does not amend the earlier acceptance status without a new held-out result using the explicit schema and a declared threshold.

## Measure components before choosing a utility {#replacement}

Report joint MAE in radians with its aggregation defined and report gripper distance in metres or millimetres separately. State how the first step and the full action chunk were evaluated. If a single decision score is needed, divide each error by its declared permissible scale and combine those dimensionless ratios using preregistered weights. A unit conversion then changes numerator and denominator together. Such a score encodes application preferences. The component errors and a physical task-outcome criterion still have their own roles.

## Evidence and sources

- Historical teacher-forced benchmark artifact (pinned record in the owner dossier)
- [Benchmark unit audit](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/README.md#L19-L23)
- [Evaluator guard implementation](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/src/jcheng_benchmark/runner.py#L177-L183)
- [Physical-unit consistency tests](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/tests/test_runner.py#L338-L384)
- [Frozen legacy v2 suite and assumptions](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/benchmarks/suites/m2-action-error-v2.yaml#L7-L50)
- [Unit-grouped evaluation implementation](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/src/jcheng_learning/evaluate.py#L176-L254)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.


## Evidence disclosure {#evidence-disclosure}

Some historical records are represented here by a reviewed summary, with the exact source revision listed in the claim register. The original locator is held with the review records. The cited public materials show the available scope of verification.
