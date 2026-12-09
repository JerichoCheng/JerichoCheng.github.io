---
id: tw-038
translationKey: tw-038
title: Why a Good Fit Still Cannot Identify Robot Zero Offsets
summary: A small numerical residual can leave several joint sign, zero, or tool offsets
  equally plausible. The KIC records give concrete tests for that ambiguity.
locale: en
article_type: experiment-report
topics:
- simulation
slug: kinematic-identifiability-despite-small-fit-error
claim_ids:
- TW-038.c01
- TW-038.c02
- TW-038.c03
- TW-038.c04
evidence_modes:
- offline
- planned
- simulation
draft: false
layout: writing
TocOpen: true
tags:
- Kinematics
related_article_ids:
- tw-014
- tw-015
- tw-035
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- replay-reproducibility
series:
- kinematic-evidence
series_order: 5
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-038
publication_status: approved
author: Jericho Cheng
---
A solver can return a low residual and a plausible tool pose while several different parameter choices produce the same predictions. Calibration asks whether the observation procedure can distinguish those parameter values. The kinematic rank of the robot at a pose answers a different question: whether a joint displacement can span an end-effector displacement near that pose.

## A visible ambiguity {#method}

For a fixed flange orientation \(R\), consider two unknown translations: a tool offset \(t\) and a base offset \(b\). The part of the modeled position that depends on them is \(Rt+b\). For any change \(\delta\) to the tool offset, changing the base offset to \(b-R\delta\) cancels it exactly. The linear block \([R\;I]\) has rank three for six unknown translation components. Varying the observed orientations changes \(R_i\) across rows, breaking some or all of that cancellation. A separate reference can also constrain the base.

This fixed-orientation example explains why a solver's residual is insufficient. In the recorded synthetic comparison, the broader twelve-parameter fixed-pose system had rank six. A full-orientation synthetic design recovered rank twelve under its stated model and scaling. Solver stability on those constructed trials verifies the solver around those conditions.

## What historical records can rule out {#observations}

The historical kinematic audit compared 64 sign masks. Sixteen met the firmware-envelope and base-plane checks, and 26 additional single-joint zero-offset variations remained plausible. J2 and J3 signs were constrained under the tested ranges. Model limit differences made some apparent fixes indistinguishable from compensating for the narrower limit file; for example, removing a URDF violation by changing an offset did not measure the physical zero.

The same record reports 20.6 mm p95 tool-centre displacement at a declared joint zero-offset σ of 1°, and 5.1 mm at σ of 0.25°. Those are modeled responses to a perturbation assumption over historical points. Nothing in the computation measures the physical offset or estimates its probability. The closest two nominal TCP candidates differ by 7.5 mm in translation, while orientation alone cannot select between them.

![Modeled TCP displacement for declared joint zero-offset σ values of 0.25°, 0.5°, 1° and 2°. The four p95 values are 5.1, 10.3, 20.6 and 41.2 mm.](figures/outcome-en.svg)

| Declared joint zero-offset σ (°) | TCP p95 (mm) | TCP maximum (mm) |
| ---: | ---: | ---: |
| 0.25 | 5.1 | 9.5 |
| 0.50 | 10.3 | 24.7 |
| 1.00 | 20.6 | 40.6 |
| 2.00 | 41.2 | 89.4 |

## Require observations that can change the decision {#limits}

A physical identification protocol needs independently observed six-dimensional poses, calibrated frames, synchronized timestamps and held-out poses. Vary orientation deliberately and record why each constraint breaks a known coupling. Pair estimator residuals with parameter and observability diagnostics. The G2 evidence record lists the independent pose channel and held-out physical validation as missing. Current historical and synthetic records support the diagnosis of ambiguity and design of a better measurement, while physical calibration remains unresolved.

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

## Sources {#sources}

- [KIC identifiability and uncertainty report](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/KIC-IDENTIFIABILITY-REPORT.md#L6-L123)
- [Synthetic solver validation and held-out effect](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/KIC-G1.2-REPORT.md#L159-L189)
- [G2 readiness evidence](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/KIC-G2-READINESS-UPDATE.md#L20-L58)
