---
id: tw-015
translationKey: tw-015
title: Kinematic Consistency Across URDF, Gazebo and MuJoCo
summary: 'Three tests that look like kinematic agreement exercise different claims:
  state-to-pose calculation, runtime state readback and native joint coupling.'
locale: en
article_type: experiment-report
topics:
- simulation
slug: kinematic-consistency-urdf-gazebo-mujoco
claim_ids:
- TW-015.c01
- TW-015.c02
- TW-015.c03
evidence_modes:
- simulation
draft: false
layout: writing
TocOpen: true
tags:
- Kinematics
related_article_ids:
- tw-014
- tw-036
- tw-038
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- replay-reproducibility
series:
- kinematic-evidence
series_order: 3
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-015
publication_status: approved
author: Jericho Cheng
---
Two simulation engines can agree on link poses for prescribed joints and still disagree on how the gripper moves under a command. The PiPER X KIC records make that distinction concrete. Use the same ordered joints, name and sign conventions, link frame and reference geometry. Check translation and rotation separately.

## Compare like quantities {#method}

For a link, let \(p_r,R_r\) be its reference position and rotation and \(p_s,R_s\) the simulator pose in the aligned frame. The translational measure is \(\lVert p_r-p_s\rVert_2\). The relative rotation angle is \(\arccos((\operatorname{tr}(R_r^{\mathsf T}R_s)-1)/2)\), with its argument clamped to [−1, 1] for floating point roundoff. Those outputs have metres and radians, respectively. They cannot be reduced to a Euclidean norm across the two units.

The MuJoCo comparison used 334 configurations in a common joint-limit range, for 2,672 link-pose samples. Its reported maxima are 4.74 × 10⁻⁷ m and 8.89 × 10⁻⁷ rad. The reference and MJCF share upstream geometry, so that agreement validates the tested implementation of model geometry. It provides no independent physical dimension measurement.

## Understand the two Gazebo boundaries {#result}

The original G1.2 report found that the ordinary world exposed no useful joint-state setter for arbitrary-state comparison. The separate standalone probe sets physics coordinates in an in-process hook and reads poses back in another step. In its 34 cases, the largest orientation difference was 9.37 × 10⁻⁷ rad and position difference 4.44 × 10⁻⁷ m. The runner explicitly sets the two gripper followers, so it checks readback and state-to-pose agreement even if the engine's mimic relation would not actuate.

A separate run drives only the leader and compares follower positions with the follower values predicted by the **measured leader position**. With Gazebo Sim 8.15.0 and gz-physics 7.8.0, the follower tolerance was 1 × 10⁻⁵ m across seven cases per backend. Bullet Featherstone's peak follower discrepancy was 5.31 × 10⁻¹⁴ m. DART's was 5.00 × 10⁻² m: the leader moved but its followers stayed almost at zero. The tested physics backend therefore matters even with the same converted SDF.

## Bound the inference {#limits}

The conversion, snapshot readback, and leader-only comparisons answer three different questions. None measures force, gripper contact or the tooling pose on a real arm. For a later calibration, require independently observed link or tool coordinates and declared correspondence to the modeled joints. Preserve the earlier blocked path and later test modes separately so their results remain reproducible.

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

## Sources {#sources}

- [Kinematic consistency · G1.2 historical baseline](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/KIC-G1.2-REPORT.md#L82-L100)
- MuJoCo link consistency · machine-readable result (pinned record in the owner dossier)
- [Gazebo physics snapshot verification](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/KIC-GAZEBO-RUNTIME-STATES.md#L1-L35)
- [Gazebo native gripper mimic verification](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/KIC-GAZEBO-NATIVE-MIMIC.md#L1-L39)


## Evidence disclosure {#evidence-disclosure}

Some historical records are represented here by a reviewed summary, with the exact source revision listed in the claim register. The original locator is held with the review records. The cited public materials show the available scope of verification.
