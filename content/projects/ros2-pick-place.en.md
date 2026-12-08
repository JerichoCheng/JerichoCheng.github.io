---
id: ros2-pick-place
title: Pick-and-place with ROS 2
description: Can a fixed-pose grasp and placement sequence run end to end in a Panda simulation?
summary: A C++ demo on ROS 2 Jazzy and MoveIt 2, with a debugging record spanning the robot model, controllers,
  and planner.
status: simulation-validated
validation_modes:
- simulation
role: Sole developer of the original learning project
featured: true
weight: 10
period: September 2026 retrospective
last_verified: '2026-12-08'
figure: pick-place
public_evidence:
- title: Original write-up (Chinese, English abstract)
  page: /posts/ros2-arm-overview
  lang: zh
  kind: retrospective
  pinned_ref: 934407181fe2cbbd40e5d7a844f0231d0d630c24
  scope: The original account describes the four-step run and its known limitations.
- title: Historical source tree
  url: https://github.com/JerichoCheng/ros2-industrial-arm-learning/tree/eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59
  kind: code
  pinned_ref: eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59
  scope: Repository snapshot close to the publication date.
media:
- path: /media/pick-place.svg
  source: Original schematic based on the published sequence
  rights: Original website illustration
  mode: simulation
  alt: Articulated arm with a schematic path between pick and place.
limitations:
- Fixed poses
- No vision
- Simulation only
related:
- /projects/offline-replay
- /ecosystem
locale: en
problem: Integrate a robot model, controllers and planner for fixed-pose pick-and-place.
approach: Separate ROS packages and isolate failures across model conversion, runtime and planning configuration.
result: Four-step sequence documented in simulation; repeat count unreported.
evidence_level: simulation
---
## Overview
The published demo records an end-to-end fixed-pose sequence in a Panda simulation. Its status is simulation validated.

## Problem and motivation
The learning goal was to connect a robot description, ROS controllers and a planner in one usable workflow. A valid model file could still fail at conversion or runtime, so debugging required checking the output of each layer.

## System and method
Application logic, robot description and action interfaces live in separate packages. MoveIt 2 is built in an underlay and the project runs in an overlay. Using the upstream Panda description limited model-maintenance work while learning the planning API.

## My contribution
I developed the original self-directed project in C++ and documented the integration failures. The published account identifies me as its sole developer. AI assistance during that original project is not described in the available source.

## Evidence and results
The source describes a gripper-open, pre-grasp, gripper-close and place sequence. It ran on WSL2 / Ubuntu 24.04 with ROS 2 Jazzy and MoveIt 2. Gazebo Harmonic was used during controller integration.

| Evidence | Conditions | Result and unit | Sample scope |
| --- | --- | --- | --- |
| Published simulation retrospective | Franka Panda, fixed poses | Four planned/executed sequence steps; qualitative demonstration | Repeat count and success-rate denominator unreported |

The original account and historical source tree are linked in Resources below.

## Failure cases and limitations
A missing Gazebo wrapper silently removed the controller plugin during conversion. A disconnected URDF topology aborted model loading. An upstream tutorial selected another robot and caused planning/configuration mismatch. The retrospective explains the fixes and unsuccessful debugging attempts.

Fixed poses, a linear sequence and absent recovery limit the demo. Vision, obstacle-specific planning, physical deployment and repeatability measurements are outside this case.

## Next steps
A proposed comparison would perturb target poses in simulation while keeping the scene and constraints fixed. Record planning failure, terminal pose error in millimetres and degrees, and placement outcome separately before testing feedback corrections.
