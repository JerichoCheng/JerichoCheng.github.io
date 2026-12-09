---
id: tw-016
translationKey: tw-016
title: How to Audit a SmolVLA Training Run on Recorded Robot Data
summary: Training completion, fixed-seed reproduction and policy quality are separate
  evidence chains. Here is how to audit each for one SmolVLA run.
locale: en
article_type: experiment-report
topics:
- learning
slug: audit-historical-smolvla-offline-training
claim_ids:
- G21-LEARN-01
- TW-016.c02
- TW-016.c03
- G21-LEARN-02
evidence_modes:
- offline
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-013
- tw-017
- tw-018
- tw-030
related_project_ids: []
related_research_anchors:
- perception-guided-grasping
series:
- recorded-data
series_order: 4
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-016
publication_status: approved
author: Jericho Cheng
---
A SmolVLA run can complete, produce identical weights on a fixed-seed rerun, and still have no qualifying policy-quality verdict. The November 30 PiPER X offline record contains all three evidence threads. They answer different questions about whether the code executed, whether the run is repeatable and whether the policy meets a declared test.

## Account for execution and the split {#training}

The 51 native episodes were split by episode: 50 training episodes with 25,153 frames and one held-out episode with 388. This avoids dividing an episode into training and validation frames. One temporal holdout still does not test transfer across operators, cells or devices. The first two jobs stopped before any optimizer update because Accelerate and Transformers were missing, respectively. The exports could be reused after their identity, split and counts were checked again.

The completing run used eight examples per micro-batch and accumulated eight micro-batches per optimizer update. The budget was 8,000 micro-batches, or 1,000 updates, with effective batch size 64. These counters describe execution, rather than how many independent episodes the model saw. Logged training loss is a diagnostic of optimization under the training objective.

## Read the fixed-seed comparison separately {#reproduction}

| Question | Evidence available here |
| --- | --- |
| Did training complete? | Micro-batch and optimizer counters, terminal status and checkpoint record |
| Could the same setup run again? | One recorded seed-0 rerun, with comparable configuration, splits and model weight hashes |
| Did the policy meet a quality criterion? | A one-episode historical action comparison; v1 declared no threshold and returned inconclusive |

The rerun comparison checks configuration, splits, exports and checkpoint files separately. The model weight hashes match, while the training configuration file includes differing timestamps and output locations. Both run records flag a dirty worktree, so a reproduction requires the recorded implementation and corresponding committed changes, rather than a commit ID alone. This article checks the historical summaries without retraining or loading weights.

## Interpret the holdout at the correct unit {#evaluation}

For each held-out frame the evaluator consumed the saved observation and produced a 50-step action chunk. Teacher forcing supplies the historical observations even when a prediction differs, leaving closed-loop drift unobserved. All 388 indexed samples come from one episode. The historical aggregate also combined six revolute-joint coordinates in radians and a gripper coordinate in metres. Its field label cannot turn that into an angular error. The v1 suite had no preregistered thresholds, and the current benchmark rejects the frozen mixed-unit v2 suite at run time. Its proposed threshold cannot qualify the earlier holdout.

A fresh quality evaluation would freeze an independent holdout, separate joint and gripper units, and state the prediction horizon and outcome before scoring. A later task-level claim would need its own closed-loop criterion. That leaves the existing computation and reproducibility records intact while stating exactly what the policy evidence still lacks.

## Evidence and sources

- [Formal M2 training record](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/evidence/20261130_m2-formal-train/README.md#L46-L145)
- Structured formal run provenance (pinned record in the owner dossier)
- [Fixed-seed rerun comparison](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/evidence/20261130_m2-acceptance/reproducibility.json)
- Held-out recorded benchmark report (pinned record in the owner dossier)
- [Current benchmark unit guard](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/README.md#L19-L23)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

- [Approved scope on the existing site](https://jerichocheng.github.io/en/datasets/)


## Evidence disclosure {#evidence-disclosure}

Some historical records are represented here by a reviewed summary, with the exact source revision listed in the claim register. The original locator is held with the review records. The cited public materials show the available scope of verification.
