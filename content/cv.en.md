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
- CPU-20261214-TIMING
- STUDIO-20261214-BENCH
- STUDIO-20261213-REVIEW
- DATA-20261210-QC
---

Independent Robotics Systems Developer. Creator and Architect of JCHENG Robotics.

## Independent robotics systems development {#engineering}

**Creator and architect, JCHENG Robotics · 2026.** I established module and interface boundaries across device identity, the operator console, execution and recorded-data evaluation.

- **PiPER X transport and task outcomes.** Integrated cell-frame targets with System’s execution path. Corrected inverse frame mapping and separated motion-stage results from physical seating. The engineering record includes one supervised seating observation and a later unseated retry. [Case]({{< relref "/projects/piper-x-manipulation" >}}).
- **JCHENG Studio.** Designed and built the device console, gateway interface and local workstation service. Tested coordinated PiPER X and DexHand021 S motion on one bench. [Case]({{< relref "/projects/studio" >}}).
- **Recording review and export.** Integrated two-camera review and built repeatable sampling and selective LeRobot export with a digest of the review decision. [Review workflow]({{< relref "/datasets#batch-review" >}}).
- **ROS 2 pick-and-place.** Designed and implemented the original C++ simulation project, integrating the upstream Panda model, MoveIt 2 planning, ROS controllers and Gazebo launch. The documented demo follows four fixed-pose steps. [Case]({{< relref "/projects/ros2-pick-place" >}}).
- **Offline integration and replay.** Documented the scope of the Baseline 1 freeze and implemented the versioned replay check. Four classifications from one recorded trial were preserved under the frozen suite. [Freeze record](https://github.com/JCHENG-Robotics/.github/pull/40) · [Replay case]({{< relref "/projects/offline-replay" >}}).
- **CPU Scheduling Lab.** Built a C11 scheduler simulator, Linux probe and offline viewer. On one laptop, delaying a synthetic vision workload by 1 ms cut control misses from 490 to 46 per 2,400 cycles. [Experiment and analysis]({{< relref "/projects/cpu-scheduling-lab" >}}).

## Education
**University of Western Australia — Bachelor of Science in Computer Science.** Undergraduate study is also recorded in the [September 2026 retrospective]({{< relref path="/posts/ros2-arm-overview" lang="zh" >}}).

## Research interests
Robotic manipulation, motion planning, data and embodiment consistency, and the connection between planned motion and observed outcomes. The [research agenda]({{< relref "/research" >}}) describes the questions and proposed comparisons.

## Tools in context
The original simulation uses C++, ROS 2 Jazzy, MoveIt 2, URDF/Xacro, Gazebo Harmonic and ROS controller integration. The PiPER corrections concern Python coordinate transforms and motion-result handling; Studio changes concern TypeScript/React interfaces, JSON diagnostics and HTTP/WebSocket integration.

## Selected writing
[From learning C++ to simulated industrial-arm grasping]({{< relref path="/posts/ros2-arm-overview" lang="zh" >}}) — September 2026, Chinese original. See [Writing]({{< relref "/posts" >}}) for bilingual case studies and methods notes.

## Contact
[JerichoCheng on GitHub](https://github.com/JerichoCheng).

Content reviewed 15 December 2026.

[Dataset audit]({{< relref "/datasets" >}})
