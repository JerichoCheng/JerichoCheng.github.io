---
id: ros2-pick-place
title: Pick-and-place with ROS 2
description: Can a fixed-pose grasp and placement sequence run end to end in a Panda simulation?
summary: A C++ demo on ROS 2 Jazzy and MoveIt 2, with a debugging record spanning the robot model, controllers, and planner.
status: simulation-validated
validation_modes: [simulation]
role: Sole developer of the original learning project
featured: true
weight: 10
period: September 2026 retrospective
last_verified: "2026-12-08"
figure: pick-place
public_evidence:
  - title: Original write-up (Chinese, English abstract)
    page: /posts/ros2-arm-overview
    lang: zh
    kind: retrospective
    pinned_ref: "934407181fe2cbbd40e5d7a844f0231d0d630c24"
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
limitations: [Fixed poses, No vision, Simulation only]
related: [/projects/offline-replay, /ecosystem]
---
## Problem and setup

The eight-week learning project used an existing Franka Panda model to study ROS 2 interfaces, coordinate frames, and MoveIt 2. It ran on Ubuntu 24.04 under WSL2 with ROS 2 Jazzy. Gazebo Harmonic was used during controller integration.

## Implementation and debugging

I split application logic, robot description, and action interfaces into packages and implemented the grasp sequence in C++. The retrospective follows three failures across the stack: a Gazebo plugin that vanished during model conversion, a disconnected URDF tree, and a tutorial launch file whose default robot had changed.

## What ran

| Mode | Conditions | Recorded result |
| --- | --- | --- |
| Simulation | Franka Panda, fixed target poses, MoveIt 2 | The gripper-open, pre-grasp, gripper-close, and place steps planned and executed in the documented demo. |

## Limits

The demo uses fixed target poses and a linear sequence. Vision, automatic recovery, physical deployment, and repeatability measurements remain outside this case's evidence.
