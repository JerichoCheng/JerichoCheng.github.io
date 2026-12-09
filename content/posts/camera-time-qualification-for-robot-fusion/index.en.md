---
id: tw-023
translationKey: tw-023
title: When Are Camera Timestamps Good Enough for Robot Fusion?
summary: A timestamp policy for perception fusion, with a worked drift example and
  a precise boundary between capture, mapping and receipt.
locale: en
article_type: design-note
topics:
- systems
slug: camera-time-qualification-for-robot-fusion
claim_ids:
- TW-023.c01
- TW-023.c02
- TW-023.c03
evidence_modes:
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-007
- tw-010
- tw-011
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- perception-guided-grasping
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-023
publication_status: approved
author: Jericho Cheng
---
A wrist image and joint readback can arrive together even when they describe different moments. Arrival timestamps include device, queue and transport delay. In a moving camera setup, associating an old image with a fresh arm pose can move a target estimate even if both measurements are individually valid.

## Keep the clock and quality with the timestamp {#setup}

The perception clock registry distinguishes the robot's qualified monotonic domain, a calibrated external domain and a receipt-only domain. Pose fusion needs the timestamp on its common timebase and the reason it is considered trustworthy. The raw source stamp is retained alongside capture time in robot time, receipt time and uncertainty. A receipt estimate remains marked as such. Quality is assigned by registered domain and policy. Data alone cannot promote a sensor's status.

## Map the source clock around an anchor {#method}

For source timestamp \(t_s\), anchor \(a\), offset \(b\) at the anchor and rate correction \(d\) ppm, the code computes

$$
t_r = t_s + b + \operatorname{round}((t_s-a)d\,10^{-6}).
$$

The implementation uses nanoseconds for times. It adds the clock domain’s registered base uncertainty, the calibration residual bound and the magnitude of the drift contribution. The drift contribution is rounded up to the next whole nanosecond when fractional. The residual is an error bound, distinct from a standard deviation.

As a worked example, 50 ppm over 10 s contributes 0.5 ms. A 0.12 ms source uncertainty and a 0.28 ms fit residual would give a 0.90 ms bound. The values in this example are chosen for arithmetic. The flow can still reject that observation for age, missing calibration or insufficient quality for the operation. Passing the clock check alone does not check pose accuracy.

## Fail explicitly on invalid time {#limits}

The documented registry defaults allow up to 20 ms uncertainty and a configured drift magnitude up to 1,000 ppm. These are policy values. The actual tools reject unknown domains, exceeded bounds and invalid usage instead of clamping or silently downgrading. The unit tests include a zero-residual affine map that stays affine and receipt-only behavior that does not supply a hardware capture stamp.

When auditing an existing fusion run, retain the original domain, anchor, mapping revision, residual, system-time sample, decision code and age budget. Then distinguish whether the run used a qualified capture timestamp, a mapping, or only receipts. This describes implemented policy and recorded tests. Independent synchronization and task-specific latency limits need their own measurements.

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

## Sources {#sources}

- [Clock domains and time quality](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/docs/TIME_QUALITY.md#L19-L65)
- [Clock registry implementation](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/ros2_ws/src/jcheng_perception_core/jcheng_perception_core/clock_quality.py#L94-L123)
- [Clock qualification tests](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/tests/test_clock_quality.py#L65-L161)
- [Time quality research record](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/reports/20261202-time-quality-and-clock-domains.md#L11-L40)
- [Registered clock uncertainty and mapping uncertainty](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/ros2_ws/src/jcheng_perception_core/jcheng_perception_core/clock_quality.py#L335-L364)
