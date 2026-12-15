---
title: About
description: Jericho Cheng, independent robotics systems developer and creator and architect of JCHENG Robotics.
layout: dossier
claim_ids:
- G21-CV-01
- PX-03
- PX-04
- G21-STU-08
- G21-ECO-01
- STUDIO-20261214-BENCH
- CPU-20261214-TIMING
---

I’m Jericho Cheng, an independent robotics systems developer and the creator and architect of JCHENG Robotics. I designed the ecosystem so that operator tools, planners and evaluation tools can evolve independently while the system runtime retains motion authority.

## From a simulation to a robotics ecosystem {#engineering-work}

I started with a self-directed C++ project that integrated a Panda model, MoveIt 2 and ROS control into a Gazebo pick-and-place sequence. In JCHENG Robotics I went on to design device and interface boundaries, build the Studio operator console, and integrate cell-frame targets with the PiPER X execution path. I also developed evidence workflows that distinguish a returned motion status from the observed task result. [Engineering cases]({{< relref "/projects" >}}) trace each decision to its implementation and validation.

I recently tested [coordinated PiPER X and DexHand021 S motion]({{< relref "/projects/studio#arm-hand" >}}) on a single bench. I also study how operating system scheduling affects control timing. In [CPU Scheduling Lab]({{< relref "/projects/cpu-scheduling-lab" >}}), I measured delays when synthetic vision and control workloads shared a CPU core.

## Education and research interests {#education}

I study Computer Science at the University of Western Australia. My [September 2026 retrospective]({{< relref path="/posts/ros2-arm-overview" lang="zh" >}}) records how the first simulation project began. My [research agenda]({{< relref "/research" >}}) focuses on perception-guided manipulation, reliable data and independently observed outcomes.

## Editorial note {#editorial-note}

I use AI tools in development and for editing and translation. The engineering records linked in each case show the scope of the implementation, validation and individual contributions.

## CV and contact {#contact}

The [HTML CV]({{< relref "/cv" >}}) lists education, projects and writing. Contact me through [GitHub](https://github.com/JerichoCheng).
