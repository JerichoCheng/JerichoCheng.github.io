---
id: offline-replay
title: Auditing an offline robotics replay
description: Does the scenario-to-skill pipeline preserve a classification from a recorded trial?
summary: A replay gate checks classification preservation while retaining the dataset identity, suite, and validation mode.
status: offline-validated
validation_modes: [offline]
role: Authored the benchmark rerun and reproducibility PR; the linked report credits the automated run.
featured: true
weight: 20
period: December 2026
last_verified: "2026-12-08"
public_evidence:
  - title: Recorded-data report
    url: https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/8955d47a7a33b87ab04e64c27bce193733055aac/evidence/benchmark_20261206_sgc_e2e_r2/report.md
    kind: result
    pinned_ref: 8955d47a7a33b87ab04e64c27bce193733055aac
    scope: The suite, replay result, input digest, and limits. The dataset is identified by hash and stored externally.
  - title: Merged benchmark PR #18
    url: https://github.com/JCHENG-Robotics/jcheng-benchmark/pull/18
    kind: pull-request
    pinned_ref: 8955d47a7a33b87ab04e64c27bce193733055aac
    scope: Reviewable rerun and reproducibility changes attributed to JerichoCheng.
limitations: [One recorded trial, External dataset, No motion in validation]
related: [/ecosystem, /projects/ros2-pick-place]
---
## Question and method

When a scenario is consumed by a task application and a skill replay, each boundary can change how an outcome is interpreted. The suite `sgc-offline-e2e-v1` fixes the threshold before scoring and uses a dataset digest to identify the input recording.

## Contribution

I authored the merged benchmark PR that records the rerun and reproducibility changes. The report identifies its execution as an automated ZCode session. This work is part of the wider ecosystem and shares its scenario and skill interfaces.

## What the report records

| Mode | Conditions | Recorded result |
| --- | --- | --- |
| Offline replay | Four samples from one recorded trial, tray/frame proxy, scenario → application → skill → replay | Four out of four classifications preserved. The pre-registered threshold for this integration check was 1.0. |

## Limits

The classifications refer to the recorded input. The trial does not exercise the vial/rack task conditions, and the report does not establish how the external dataset was captured. The sample count and offline conditions limit the result to one integration check.
