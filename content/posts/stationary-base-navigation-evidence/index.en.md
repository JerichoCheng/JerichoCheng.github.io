---
id: tw-029
translationKey: tw-029
title: What Can a Stationary Base Verify About a Navigation Stack?
summary: Separate stationary sensor, mounting-transform, planner, collision-monitor
  and motion evidence.
locale: en
article_type: engineering-case
topics:
- systems
slug: stationary-base-navigation-evidence
claim_ids:
- TW-029.c01
- TW-029.c02
- TW-029.c03
- TW-029.c04
evidence_modes:
- hardware-readonly
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-003
- tw-025
related_project_ids: []
related_research_anchors:
- execution-boundaries
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-029
publication_status: approved
author: Jericho Cheng
---
A stationary base that publishes laser scans, odometry and a map demonstrates that several nodes are connected. A planner returning a path provides another useful observation. A navigation claim would also need mounting geometry, collision monitoring and executed control. A stationary Orin record illustrates where those conclusions diverge.

## Reading one stationary record {#baseline}

| Observation | Reported result | Scope |
| --- | --- | --- |
| Laser scan and ICP odometry | Both 9.99 Hz in one 30 s stationary capture | Data flow and update rate during the capture |
| ICP translation spread | Stationary x/y standard deviations of 0.46 and 0.58 mm | Variation in stationary output, without a moving-position error estimate |
| Transform | After measured mount geometry was applied, the published mounting transform agreed with the configuration | Static frame relation and configuration load |
| Planning | Planner returned a path and `SUCCEEDED` | No controller executed that path |
| Collision monitor | `STOP` persisted without an external obstacle | Self-occlusion under the current sensor mounting |

The first mounting transform was a placeholder. The team then measured the scan centre relative to the chassis, updated mounting configuration and footprint, and checked the published transform. That can detect a configuration load problem or a reversed frame convention. It leaves chassis kinematic dimensions and arm overhang unmeasured. An active lifecycle state alone would miss those questions.

## Why planner success and monitor refusal coexist {#self-occlusion}

The planner constructs a path from a map. The monitor checks conditions in the current sensor view. They answer different questions. The static report initially attributed `STOP` to a test board. The result persisted when the board was absent and the report revised its diagnosis to sensor self-occlusion. The record gives no result from a remount or a moving obstacle test. A stationary test is useful because it can reveal a persistent false trigger before movement. A persistent `STOP` provides neither successful navigation nor a measured stopping distance.

There is also a separate question of how a proposed command enters the runtime. The intent mapper rejects out-of-envelope requests or non-increasing sequence values. It does not make every input acceptable by clipping it. This identifies a software input boundary, with actual intake and tracking still to be verified. Odometry drift, obstacle handling during motion and braking need their own method and execution evidence.

## Evidence and review {#evidence}

- [Stationary Orin baseline](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/589527bba1feabb4a1ff048b6710a3c815aacb7e/evidence/20261203_orin_static/README.md#L27-L41)
- [Machine-readable stationary baseline](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/589527bba1feabb4a1ff048b6710a3c815aacb7e/evidence/20261203_orin_static/baseline.json)
- [Geometry and planner-only observation](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/589527bba1feabb4a1ff048b6710a3c815aacb7e/evidence/20261203_orin_static/README.md#L43-L84)
- [Intent mapper boundary](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/589527bba1feabb4a1ff048b6710a3c815aacb7e/ros2_ws/src/jcheng_mobile_bringup/jcheng_mobile_bringup/intent.py#L138-L200)
- [Intent mapper tests](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/589527bba1feabb4a1ff048b6710a3c815aacb7e/tests/test_intent.py)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.
