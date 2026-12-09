---
id: offline-replay
title: Auditing an offline robotics replay
description: Does the scenario-to-skill pipeline preserve a classification from a recorded trial?
summary: I designed and integrated a recorded-data check that preserved four classifications from one trial across a versioned offline pipeline.
status: offline-validated
validation_modes:
- offline
role: Project developer · replay design, integration and validation
featured: true
weight: 20
period: December 2026
last_verified: '2026-12-08'
public_evidence:
- title: Recorded-data report
  url: https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/8955d47a7a33b87ab04e64c27bce193733055aac/evidence/benchmark_20261206_sgc_e2e_r2/report.md
  kind: result
  pinned_ref: 8955d47a7a33b87ab04e64c27bce193733055aac
  scope: The suite, replay result, input digest, and limits. The dataset is identified by hash and stored externally.
- title: Merged benchmark PR
  url: https://github.com/JCHENG-Robotics/jcheng-benchmark/pull/18
  kind: pull-request
  pinned_ref: 8955d47a7a33b87ab04e64c27bce193733055aac
  scope: Reviewable rerun and reproducibility changes attributed to JerichoCheng.
limitations:
- One recorded trial
- External dataset
- No motion in validation
related:
- /ecosystem
- /projects/ros2-pick-place
locale: en
problem: Preserve recorded outcome classifications across scenario and skill interfaces.
approach: Pin the recorded input and suite, then compare output classifications.
result: 4/4 classifications preserved, from one recorded trial.
evidence_level: offline replay
---
## Overview

I designed the recorded-data check to find where a classification can change across scenario, application, skill and replay boundaries. The frozen suite preserved four classifications from one trial. This result covers the tested offline mapping.

## Problem and motivation
A scenario outcome can be interpreted differently as it passes through application and skill interfaces. This integration check asks whether the downstream interpretation retains the input classification.

## System and method
The chain consumes a tray/frame proxy record through scenario, application, skill and replay stages. The suite fixes its threshold before scoring and identifies the external JSONL dataset by digest. The metric is the proportion of output classifications matching the recorded input. The application consumer used a candidate, unaccepted contract; the skill replay result was explicitly mapped into that candidate shape.

## My contribution

I mapped the recorded outcome through the candidate skill-consumer shape, wired it into the benchmark and pinned the input digest, suite and report. The rerun was executed by an automated session under the recorded configuration. [Rerun implementation and report](https://github.com/JCHENG-Robotics/jcheng-benchmark/pull/18).

## Evidence and results
Suite `sgc-offline-e2e-v1` used four samples from one recorded trial, with a pre-registered classification-match threshold of 1.0.

| Mode | Conditions | Result and unit | Sample scope |
| --- | --- | --- | --- |
| Offline replay | Tray/frame proxy; historical input; fixed suite | Classification match 4/4 = 1.0, dimensionless ratio | Four samples, one trial |

The report, suite version and data digest can be inspected in Resources. The source recording is stored externally.

## Failure cases and limitations
This report records the successful rerun after a producer fix. It does not quantify the earlier failure rate. Vial/rack task conditions were unassessed and the capture process of the external input was unverified. The small correlated sample supports only this integration check using a candidate adapter, rather than validation between accepted ecosystem contracts.

## Next steps
A proposed sensitivity check would change one classification or schema field at a time, including invalid inputs. Record accepted changes, rejected inputs and classification mismatches separately. A public reproducible dataset requires permission and a documented capture process.
