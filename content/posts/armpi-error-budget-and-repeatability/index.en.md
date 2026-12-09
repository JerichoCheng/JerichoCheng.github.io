---
id: tw-021
translationKey: tw-021
title: Why an ArmPi Error Budget Can Fail Despite Good Repeatability
summary: ArmPi repeatability, execution residual and the gripper placement term measure
  different quantities. The completed task budget can fail even when a session holds
  the cube every time.
locale: en
article_type: data-audit
topics:
- manipulation
slug: armpi-error-budget-and-repeatability
claim_ids:
- TW-021.c01
- TW-021.c02
- TW-021.c03
evidence_modes:
- hardware-task-evaluation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_article_ids:
- tw-035
- tw-038
related_project_ids: []
related_research_anchors:
- contact-aware-manipulation
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-021
publication_status: approved
author: Jericho Cheng
---
If an arm returns to nearly the same pose, how accurately can it place a cube? Repeatability measures the spread of repeated outcomes under a defined setup. An endpoint offset shared by all outcomes can leave the spread small. Backlash measures how the return depends on direction of approach. Neither quantity includes all the error between a sensed target and a cube put back after grasping.

## Derive a budget threshold from the grasp envelope {#method}

The ArmPi report used a 46-grasp grid of tested offsets, two grabs per tested point, perturbing one base axis at a time. Relative to the commanded centre, both grasps passed at every tested offset from −6 to +12 mm on the opening axis. The more restrictive side gives the conservative 6 mm translation threshold used to compare the pipeline budget. Rotation has a separate 2° gate. A different cube or fixture can change the measured grasp envelope.

The report computes \(E_{RSS}=\sqrt{\sum_j e_j^2}\) as an independence-based aggregation and \(E_{sum}=\sum_j |e_j|\) as a conservative combination of the declared bounds. Directional bias or correlation can invalidate the independence interpretation. Treat the reported RSS of mixed bounds and maxima as a budget calculation rather than a sampled standard deviation or an empirical coverage probability.

## Read each result in its own units {#result}

| Quantity | Gate | RSS | Linear bound |
| --- | ---: | ---: | ---: |
| Pipeline translation | 6 mm | 13.325 mm | 24.014 mm |
| Pipeline rotation | 2° | 1.858° | 3.322° |
| Translation including fixture variation | retains separate reporting scope | 19.926 mm | 38.829 mm |

Both translation aggregates exceed the pipeline gate. Rotation passes by RSS and fails by linear aggregation. Gripper placement contributes approximately 74.7% of the squared translation RSS and has a reported component maximum of 11.514 mm. It captures the cube’s measured displacement across handling and release. This term does not isolate contact as the sole cause. Fixture variation is shown separately because these trials re-measured the cube. The exclusion is a property of that pipeline.

![ArmPi pipeline error budget. Translation RSS 13.325 mm and linear sum 24.014 mm against 6 mm. Rotation RSS 1.858° and linear sum 3.322° against 2°.](figures/outcome-en.svg)

## Understand what the grasp session establishes {#limits}

The 20 November record reports 20 holds and returns. Its mean 4.220 mm translation execution residual compares command with forward kinematics from state readbacks. Separately, the empirical radial displacement over the 20 put-backs has a mean of 3.080 mm, an RMS of 4.082 mm and a maximum of 11.514 mm. The empirical mean summarises these corrected put-backs, while the budget combines component bounds. A maximum from one session gives no coverage estimate across setups.

A follow-on diagnostic would keep the target, approach direction and fixture fixed, measure the cube itself before and after release, and estimate the contribution of gripper contact separately from arm repeatability. These conclusions are scoped to the documented ArmPi model, cube, camera and fixture. Hardware values do not transfer to other platforms.

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

## Sources {#sources}

- [ArmPi error budget · completed pipeline and fixture-inclusive figures](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/docs/phase3/ERROR_BUDGET.md#L120-L228)
- ArmPi physical repeatability record (pinned record in the owner dossier)
- [ArmPi grasp execution and gripper placement · 20 November](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/evidence/phase3/onsite_20261120/trial_report.md#L1-L30)
