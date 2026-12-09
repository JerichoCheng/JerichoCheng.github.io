---
id: tw-027
translationKey: tw-027
title: Why Recorded Replay and Simulated Policy Evaluation Cannot Be Pooled
summary: Fifty registered replays and 96 policy-evaluation rows have different protocols
  and denominators. The MuJoCo record shows how to compare their scope without pooling
  them.
locale: en
article_type: data-audit
topics:
- simulation
slug: recorded-replay-versus-policy-evaluation
claim_ids:
- G211-MEDIA-REPLAY-COVERAGE
- G211-MEDIA-JOINT-RMS
- G211-MEDIA-SUCCESS-FAILURE-TRAJECTORIES
- TW-027.c04
evidence_modes:
- simulation
draft: false
layout: writing
TocOpen: true
tags:
- Kinematics
related_article_ids:
- tw-015
- tw-019
related_project_ids:
- offline-replay
related_research_anchors:
- replay-reproducibility
series:
- recorded-data
series_order: 7
media_ids:
- replay-coverage
- success-failure-trajectories
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-027
publication_status: approved
author: Jericho Cheng
---
The MuJoCo evidence page reports 36 placed outcomes among 50 registered demonstrations. A separate policy baseline on the same page reports zero placed outcomes in 96 evaluation rows. Pooling them would erase how the runs were produced. The first uses stored joint-position trajectories and observes the model's response. The second evaluates a policy under a different execution protocol, using recorded observations as inputs.

## Match the question to its denominator {#denominators}

| Question | Denominator | Reported observation |
| --- | --- | --- |
| What happened in the registered demonstrations? | 50 registered, 48 replayed, two without a grasp segment | Picked 42/50, placed 36/50, dropped 0/50 |
| How closely did joints track in replay? | 48 replayed episodes | Per-joint RMS in degrees, gripper distance RMS separately in millimetres |
| What are the reconstructed release locations? | 47 release points | Statistics in the model coordinate frame |
| What did the policy baseline do with those inputs? | 48 distinct home episodes, run twice each, for 96 rows | Reached, picked and placed are each zero; the repeats are not independent episodes |

The replay flags overlap. Picked requires both fingers to contact the box and its bottom to lift by more than 3 cm. Placed requires no contact from either finger, the box centre inside the model's inner bounds, and less than 15° tilt at the final recorded frame. The same record can satisfy both. Dropped means its centre falls below 0.30 m in Z. Zero occurrences under that predicate do not establish safety.

## Read the tracks as model observations {#trajectories}

The two complete example runs retain model-frame XYZ positions of the box for episodes 8 and 0. The presentation clock is 30 fps and the source physics advanced 33 steps of one millisecond for each frame. The run lengths remain unequal. These traces let a reader relate displacement to the terminal test. They are not measured box or end-effector paths on physical hardware.

## What a policy comparison would require {#protocol}

Submitting a stored trajectory to simulation asks what the model does given that trajectory. Having a policy generate the action from observations changes the intervention. The `real_v1` input label describes the origin of observations, rather than where policy execution occurred.

A comparative experiment would freeze initial states, observation history, environment, scoring rules and termination, and compare methods on matched episodes. Report independent scenes or episodes separately from within-episode repeats. The existing artifacts retain their distinct uses: one makes replay trajectories and flags inspectable, the other records a separate policy baseline under its stated input condition.

## Evidence and sources

- [Published replay and separate policy baseline](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/content/evidence/recorded-replay.en.md#L16-L35)
- [Approved visualization inputs and interpretation](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/docs/portfolio-g2-1-1/research/README.md#L3-L22)
- [Sanitized replay summary](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/docs/portfolio-g2-1-1/research/replay-summary.json)
- [Two stored model-frame box trajectories](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/docs/portfolio-g2-1-1/research/replay-trajectories.csv)
- [Original authorized MuJoCo replay evidence and figures](https://jerichocheng.github.io/en/evidence/recorded-replay/)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.


## Evidence media {#approved-media}

These figures use the published model replay records, separate from the 96-row policy evaluation.

{{< evidence-media "replay-coverage" >}}

{{< evidence-media "success-failure-trajectories" >}}
