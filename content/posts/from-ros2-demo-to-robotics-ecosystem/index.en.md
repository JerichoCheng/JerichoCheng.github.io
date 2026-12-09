---
id: tw-001
translationKey: tw-001
title: From a ROS 2 Demo to a Modular Robotics Ecosystem
summary: Trace the boundary of a robotics deliverable from a fixed-target Panda demo
  to a ratified offline integration baseline.
locale: en
article_type: engineering-case
topics:
- systems
slug: from-ros2-demo-to-robotics-ecosystem
claim_ids:
- TW-001.c01
- TW-001.c02
- TW-001.c03
- G21-ECO-01
- TW-001.c05
- TW-001.c06
evidence_modes:
- implementation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-002
- tw-003
- tw-020
related_project_ids:
- ros2-pick-place
related_research_anchors:
- execution-boundaries
series:
- execution-evidence
series_order: 1
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-001
publication_status: approved
author: Jericho Cheng
---
What changes when a ROS 2 demo becomes a system that other contributors can upgrade and verify independently? The deliverable changes. Early on, it is a workspace that starts and runs a prescribed sequence. Later, it includes the repository revisions, the owners of the interfaces, the tests that ran, and the scope of what those tests establish.

## What completion meant in the demo {#demo}

The early Panda workspace had a clear entry point. A launch file included the Panda MoveIt demo configuration and started the pick-and-place node after a delay. The node ran a background executor for callbacks and constructed separate MoveIt groups for the arm and gripper. The arm's pick and place targets were in the source, and the gripper used named poses. This made planning, controllers and feedback easier to debug along one path.

The code also exposes the limits of that handoff. Both arm plans check the planning result. The return values of the two arm execution calls do not inform later decisions. A completion log at the end of the sequence still leaves open whether execution succeeded and whether the scene changed as intended. Fixed targets also omit live perception and a task-state model. On a different platform, building the workspace, following a target and achieving an object-level result need separate evidence. This reading comes from the historical code. The demo was not rerun for the article.

## What needed its own boundary {#boundaries}

The ArmPi capstone provides a reference point for the next engineering stage. Its frozen v1.0.0 manifest records component versions, checksums for selected files and several kinds of evidence. That gives later work a fixed starting point while preserving the platform limitations. Once the system spans repositories, a single version label cannot identify a working combination. The organisation's taxonomy separates interfaces, the system runtime and device and scenario declarations. A device declaration can describe capabilities and a scenario can describe requirements. The system runtime still decides execution admission. A change to a scenario or device declaration has its own review scope and does not change system limits.

The offline integration reports make the separation concrete. The work checked both the interoperability of pinned artefacts and whether the chain rejects invalid inputs. One device-to-scenario match retained unverified items. A connected chain could still produce an inconclusive observed benchmark. Correctly classifying a failure and accomplishing a physical task belong in different result fields.

## Why two reports from the same day differ {#acceptance}

| Question | Candidate record | Ratified offline record |
| --- | --- | --- |
| Development entry points ready | Yes | Yes |
| Offline integration ready | Yes, with some checks still on a candidate branch | Yes, on the pinned ratified mainline |
| Baseline 1 complete | No, while approvals and merges were pending | Yes, for offline integration |
| Deployment ready | No | No |

The first record describes the candidate before approval. Merged PR #40 corrected the freeze record without changing code or creating a release. Ratified offline acceptance covered eight mock classifications, retained an inconclusive observed benchmark, and did not verify Gazebo runtime in that gate. The later 0.3.0-rc.1 manifest separately records the candidate's scope. Hardware evidence applies to the named platforms and sessions. It does not establish repeatability or deployment readiness. The ArmPi project version, the cross-repository offline baseline and the ecosystem release candidate thus answer different questions about version, integration and readiness.

To review a later cross-repository change, find the frozen revisions and the contract used by the tests before comparing results. When a check is green, inspect the inputs that were deliberately rejected and establish which gates are still open. That identifies the problem a change solved and preserves a reference when a different component is upgraded.

## Evidence and review {#evidence}

- [Historical Panda demonstration node](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59/ros2_ws/src/arm_moveit_demo/src/pick_place_demo.cpp#L13-L101)
- [Panda launch entry point](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59/ros2_ws/src/arm_moveit_demo/launch/pick_place_demo.launch.py#L8-L34)
- [Frozen ArmPi capstone manifest](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/b3411e43ad31c09f396cdd2db0fdfda8f09853dd/release/manifest.json)
- [Ecosystem repository taxonomy](https://github.com/JCHENG-Robotics/.github/blob/9111e27910a632040270ef58234272fad71cd74f/docs/repo-taxonomy.md)
- [Initial Baseline 1 acceptance record](https://github.com/JCHENG-Robotics/.github/blob/9111e27910a632040270ef58234272fad71cd74f/docs/baseline1/41-baseline1-final-acceptance.md#L3-L36)
- [Ratified Baseline 1 acceptance and handover](https://github.com/JCHENG-Robotics/.github/blob/3761e40c231d8fa9fe2982837aea7842e7ec69d9/docs/baseline1/README.md#L1-L38)
- [Baseline 1 final record PR #40](https://github.com/JCHENG-Robotics/.github/pull/40)
- [Acceptance report after ratification](https://github.com/JCHENG-Robotics/.github/blob/9111e27910a632040270ef58234272fad71cd74f/docs/baseline1/ratification/05-acceptance-report.md#L1-L35)
- [Release candidate manifest 0.3.0-rc.1](https://github.com/JCHENG-Robotics/.github/blob/9111e27910a632040270ef58234272fad71cd74f/releases/ecosystem-0.3.0-rc.1.json#L447-L455)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.
