---
title: CV & contact
description: Education, robotics engineering contributions and research interests
  of Jericho Cheng.
layout: dossier
claim_ids:
- G21-CV-01
- PX-03
- PX-04
- G21-STU-08
- G21-ECO-01
- CV-CPU-01
---
## Education
**University of Western Australia — Bachelor of Science in Computer Science.** Undergraduate study is also recorded in the [September 2026 retrospective]({{< relref path="/posts/ros2-arm-overview" lang="zh" >}}).

## Research interests
Robotic manipulation, motion planning, data and embodiment consistency, and the connection between planned motion and observed outcomes. The [research agenda]({{< relref "/research" >}}) describes the questions and proposed comparisons.

## Selected engineering contributions
- **PiPER X transport and task outcomes.** Submitted the [inverse-transform correction](https://github.com/JCHENG-Robotics/jcheng-system/pull/75) and [stage-failure propagation](https://github.com/JCHENG-Robotics/jcheng-system/pull/88), with regression checks and a corrected tray-task record.
- **JCHENG Studio.** Submitted [replay-admission hardening](https://github.com/JCHENG-Robotics/jcheng-studio/pull/53) and a [local KIC diagnostic viewer](https://github.com/JCHENG-Robotics/jcheng-studio/pull/54), with UI integration, tests and documentation.
- **ROS 2 pick-and-place.** Developed the original self-directed C++ simulation project and documented robot-description, controller and planning failures. [Case study]({{< relref "/projects/ros2-pick-place" >}}).
- **Reproducible integration.** Authored the [PR finalizing the Baseline 1 freeze record](https://github.com/JCHENG-Robotics/.github/pull/40) and the [recorded-data rerun PR](https://github.com/JCHENG-Robotics/jcheng-benchmark/pull/18). The [replay case]({{< relref "/projects/offline-replay" >}}) gives the actual sample and interface conditions.

- **CPU scheduling simulator.** Implemented a C11 discrete-event simulator with interchangeable scheduling policies: priority round robin, round robin, SJF and SRTF. [Pinned C implementation](https://github.com/JerichoCheng/cpu-scheduler-sim/blob/6853e63c3910a16806523caa2b8e61132fbbe864/src/scheduler.c#L65-L137).

## Tools in context
The original simulation uses C++, ROS 2 Jazzy, MoveIt 2, URDF/Xacro, Gazebo Harmonic and ROS controller integration. The PiPER corrections concern Python coordinate transforms and motion-result handling; Studio changes concern TypeScript/React interfaces, JSON diagnostics and HTTP/WebSocket integration.

## Selected writing
[From learning C++ to simulated industrial-arm grasping]({{< relref path="/posts/ros2-arm-overview" lang="zh" >}}) — September 2026, Chinese original. See [Writing]({{< relref "/posts" >}}) for bilingual case studies and methods notes.

## Contact
[JerichoCheng on GitHub](https://github.com/JerichoCheng).

Content reviewed 9 December 2026.

[PiPER X case]({{< relref "/projects/piper-x-manipulation" >}}) · [Studio case]({{< relref "/projects/studio" >}}) · [Dataset audit]({{< relref "/datasets" >}})
