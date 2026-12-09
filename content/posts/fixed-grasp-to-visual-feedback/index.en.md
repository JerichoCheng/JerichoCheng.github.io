---
id: tw-007
translationKey: tw-007
article_type: engineering-case
topics:
- manipulation
slug: fixed-grasp-to-visual-feedback
claim_ids:
- PX-06
- TW-007.c02
- TW-007.c03
evidence_modes:
- hardware-readonly
- implementation
related_article_ids:
- tw-006
- tw-010
- tw-023
draft: false
title: From Fixed Grasp Poses to Visual Feedback
summary: Top and wrist cameras let a target update with new images, but can also select
  the wrong object or run out of fresh observations. Historical fusion records show
  why observation validity belongs upstream of control.
locale: en
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- perception-guided-grasping
series:
- contact-and-seating
series_order: 1
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-007
publication_status: approved
author: Jericho Cheng
---
## Once a target can move, which observation should move it? {#question}

A fixed grasp specifies a target in robot coordinates. If the object moves, the program still follows the original target. Connecting a camera lets that target change with new images. The system must then check whether the views describe the same object and whether the earlier estimate remains usable when no new observation qualifies.

The PiPER X tray prototype shows both problems. Registered depth did not reliably describe the translucent top. A colour mask and known rectangular geometry can recover a target, subject to assumptions about how the tray sits and what the camera sees. The observation still needs to qualify before it reaches the controller.

## Two paths to a target {#paths}

| Signal | Geometric processing | Characteristic failure |
| --- | --- | --- |
| Top-view colour | Mask the contour, fit a minimum-area rectangle, and project to the cell plane at an assumed height | A leaning tray violates the height assumption, and image-based yaw is coarse |
| Wrist colour and depth | Back-project corner depth and map through a camera pose updated from arm state | Missing corners, jaw occlusion, or extrinsics evaluated at the wrong time can bias the result |
| Fused target | Check that candidates can refer to the same object, then weight observations by task phase, measurement quality, and covariance | Even small covariances do not make observations of two different objects interchangeable |

When fewer than three wrist corners have usable depth, the documented fallback uses a plane homography with enlarged covariance and a lower score. That preserves information while transmitting the loss of quality to the next component. It is different from supplying a plausible fixed position with no indication that the observation degraded. The interface needs measurement origin, conditions, and time as well as a position estimate.

## Even a stationary scene can acquire the wrong object {#observations}

One early read-only pair differed by about 0.25 m. The top camera saw the far tray, while the wrist camera saw a nearby fixture. A cross-view consistency check rejected the pair. Both algorithms found a plausible rectangle in their own view. Weighting the two positions together would have produced a target corresponding to neither object.

A separate static shadow stream logged 51 estimates, including 40 marked measured and 11 marked coasted. In a coasted record, no new fused observation passed qualification and the track continued from its existing state. The first three measured records locked onto another bright object. Using a measurement and measuring the intended object are therefore separate conditions. The log also recorded a valid count with a different meaning from the measured and coasted split. Consecutive records from one stream are not independent detection trials.

## Observation feedback and physical task evidence {#limits}

An auditable observation interface exposes candidate identity, capture time, confidence evidence, and whether the current state is only a prediction. A downstream component can then use that information to accept, wait, or stop. Even with a good target, closing a tool-position loop does not verify that the tray kept its pose after grasping or entered the opening upon release.

The perception document separately describes a supervised two-view control session and closes with a dry-run-only limitation for that repository. Its underlying run data were outside this audit. The implementation and read-only shadow stream support the description of observation behaviour here. They do not establish physical insertion. Wrist depth scale, absolute extrinsic agreement, and alignment between exposure time and joint state all need separate checks.

## Sources and verification {#sources}

Prepared from the engineering and offline records above, with Codex assistance for writing and numerical cross-checks. Individual design or operation is attributed only where the cited records identify a contributor.

- [Servo-target construction and early two-view report](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/docs/SERVO_TARGET.md#L36-L58)
- [Read-only bring-up including erroneous pair](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/docs/SERVO_TARGET.md#L78-L97)
- [Static-tray shadow metrics](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/evidence/servo_shadow_20261202/fused_10hz/metrics.json)
- [Covariance and per-view state in the tracker](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/ros2_ws/src/jcheng_perception_core/jcheng_perception_core/tracking.py)
- [Translucent tray depth limitation](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/README.md#L39-L44)
