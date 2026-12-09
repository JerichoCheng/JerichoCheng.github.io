---
id: tw-032
translationKey: tw-032
title: What Cross-Device Mock Transfer Actually Verifies
summary: Use a frozen task graph and contrasting mock bindings to separate semantic
  transfer, adapter integration and physical performance.
locale: en
article_type: experiment-report
topics:
- reproducibility
slug: what-cross-device-mock-transfer-verifies
claim_ids:
- TW-032.c01
- TW-032.c02
- TW-032.c03
- TW-032.c04
evidence_modes:
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Reproducibility
related_article_ids:
- tw-020
- tw-026
related_project_ids:
- offline-replay
related_research_anchors:
- execution-boundaries
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-032
publication_status: approved
author: Jericho Cheng
---
If the same sorting task returns `SUCCEEDED` under two robot configurations, did the task definition transfer, or did both robots actually perform the manipulation? The deterministic cross-device baseline addresses the former question. It fixes task semantics and checks what the control flow produces with ArmPi Ultra and PiPER X mock bindings across two layouts.

## Freeze the acceptance rule first {#frozen-semantics}

Every visible object goes to the station assigned to its class. The task graph starts at home, issues pre-grasp, grasp, transfer and place for each object, then returns home. Acceptance requires a successful run, completion of the place step, release, and a final position in the matching station for every object. Joint counts and gripper parameters differ between the bindings. The two layouts are scaled experiment fixtures and do not constitute two deployed scenario environments.

| Check | Denominator | Reported result |
| --- | ---: | --- |
| Normal mock tasks | Four device-and-layout groups × 10 seeds, one run per seed and 2 objects per run | 40/40 runs accepted |
| Predefined special classifications | Four groups × seven conditions | 28/28 matched the expected status |
| Catalogue references | Four groups × three skill/version/binding combinations | 12/12 resolved |

Agreement in the special cases can mean a correct refusal, so it cannot be added to the normal acceptances. For the 80 mm capability-boundary object the ArmPi mock returned `CAPABILITY_UNMET` while the PiPER mock accepted it. The contrast shows that each binding's declared model capability entered classification. It does not verify the aperture of either physical gripper. Resolving a catalogue entry also did not invoke a skill during execution. The report kept contract checking separate from the run.

## What identical recipe hashes reveal {#layout}

The recipe hash is identical across the two layouts for each device. Layout geometry informed the preflight workspace check and acceptance state but did not generate motion. Success on both layouts consequently gives no evidence that the path adapts to station geometry. The reuse of the existing task runner still required the experiment's own multi-object builder. In the mock, a completing gateway leads a deterministic object model to update holding, position and release; there is no camera, collision, contact or friction simulation.

The grouped benchmark gave 1.0 for each group of ten normal runs. It lacked a registered threshold, so the overall result was inconclusive. Four full fractions do not justify retrofitting a passing threshold. The experiment partly supports transfer of task semantics and binding checks. Evaluating hardware transfer would need separately evidenced real bindings, layout-aware planning and independent object acceptance.

## Evidence and review {#evidence}

- [Cross-device deterministic baseline result](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-hexashell-transfer/result.md#L1-L48)
- [Machine-readable cross-device summary](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-hexashell-transfer/data/mve1-summary.json)
- [Independent denominators and benchmark](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-hexashell-transfer/result.md#L79-L130)
- [Reuse gaps and deterministic outcome model](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-hexashell-transfer/result.md#L132-L180)
- [TaskRunner preflight and terminal states](https://github.com/JCHENG-Robotics/jcheng-applications/blob/e8604c17cfc584b68e85f7bb81a06b3ae51d171f/src/jcheng_applications/runner.py#L175-L241)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.
