---
id: tw-031
translationKey: tw-031
title: When Constant Velocity Leads in Cross-Session Action Prediction
summary: On historical 16-D teleoperation commands, constant velocity led the horizon-eight
  leaderboard, and the ranking differed in the separate 100-step autoregressive evaluation.
locale: en
article_type: experiment-report
topics:
- learning
slug: cross-session-action-learning-constant-velocity
claim_ids:
- TW-031.c01
- TW-031.c02
- TW-031.c03
evidence_modes:
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-012
- tw-016
- tw-018
related_project_ids: []
related_research_anchors:
- replay-reproducibility
series:
- recorded-data
series_order: 8
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-031
publication_status: approved
author: Jericho Cheng
---
For the next few teleoperation commands, one possible predictor needs only the last two actions: keep moving by their difference. On this historical 16-D corpus, that constant-velocity baseline led the reported cross-session table at horizon eight. A separate 100-step diagnostic changed the ranking. Those results make sense once the evidence is tied to what each evaluation feeds back.

## Split sessions before constructing windows {#split}

The offline experiment predicts 16-dimensional dual-arm command targets. Its primary train, validation and test splits contain 269, 102 and 181 episodes, and the protocol names two additional held-out sessions. Predictors use ten previous actions with no images or same-time command-cache input. Normalization comes from training sessions. The episode store constructs windows inside each episode, keeping neighboring windows with the same episode identity on one side of the split. Session names alone do not establish that every original recording was independent. This setup tests command prediction, with no observation of physical movement or task success.

## Read the short-horizon table at its metric and scope {#short-horizon}

Given the last command `a[t]` and difference `d = a[t] − a[t−1]`, constant velocity forecasts `a[t] + k × d` at step `k`, clipped at configured bounds. Zero-order hold repeats `a[t]`. The recorded comparison is:

| Method | Horizon 1 MAE | Horizon 8 MAE |
| --- | ---: | ---: |
| Constant velocity | 0.00133 | 0.01774 |
| Residual TCN, 8-step chunk | 0.00347 | 0.02077 |
| Transformer, 8-step chunk | 0.00553 | 0.02432 |
| Zero-order hold | 0.00368 | 0.02890 |

These are absolute errors in the recorded coordinates. The code averages all channels, including grippers, so the aggregate is not a clean joint-only angular error. The constant-velocity and residual TCN paths both use the same eight-step window definition and cap of 40,000 windows; some standard learned runs use a 30,000-window cap. The table is evidence for the reported result. A stronger comparison of all models would score a matched list of windows and aggregate uncertainty at the episode level. One sentence in the report calls ridge the strongest one-step model, while the listed constant-velocity h1 is lower. The tabulated values can be inspected directly without assuming that numbers obtained under different caps form a common ranking.

## Feedback accumulates prediction error {#rollout}

Another evaluation feeds each predicted first action back into the context before predicting the next. It chooses starts from up to 30 test episodes and skips episodes too short for the full rollout. By step 100, constant velocity, the non-residual TCN-C8 and zero-order hold have aggregate errors about 0.344, 0.314 and 0.280. The TCN in this rollout differs from the residual TCN in the short-horizon table. Constant velocity's short-horizon lead does not carry into this diagnostic, and holding still has no demonstrated benefit for completing the robot task. The feedback comes from predicted commands, without a plant or measured environmental state.

Keep zero-order hold and constant velocity as controls, separate joint and gripper errors, and score a shared window list before drawing a new model comparison. Physical task quality requires its own closed-loop evidence. This historical run establishes the value of checking a simple baseline under the actual prediction protocol before attributing progress to model complexity.

## Evidence and sources

- [Historical action-learning report](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/runs/historical-experience-mining/HXM-20261202/ACTION_LEARNING_REPORT.md#L3-L65)
- [Structured action prediction leaderboard](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/runs/historical-experience-mining/HXM-20261202/data/leaderboard.csv#L1-L15)
- [Evaluator, constant-velocity baseline and rollout implementation](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/runs/historical-experience-mining/HXM-20261202/scripts/phase3_eval.py#L23-L92)
- [Residual TCN offline comparison](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/runs/historical-experience-mining/HXM-20261202/scripts/phase3_residual.py#L95-L117)
- [Structured historical action-learning results](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/runs/historical-experience-mining/HXM-20261202/data/action_learning.json)
- [Historical corpus summary](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/runs/historical-experience-mining/HXM-20261202/data/dataset_quality_report.json)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.
