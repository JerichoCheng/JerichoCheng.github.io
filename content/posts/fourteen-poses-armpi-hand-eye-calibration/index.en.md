---
id: tw-035
translationKey: tw-035
title: What Fourteen Poses Can Tell Us About ArmPi Hand–Eye Calibration
summary: Board detection alone does not establish an informative hand–eye dataset.
  Pose geometry, field of view, and relative rotation must be examined together.
locale: en
article_type: engineering-case
topics:
- manipulation
slug: fourteen-poses-armpi-hand-eye-calibration
claim_ids:
- TW-035.c01
- TW-035.c02
evidence_modes:
- hardware-readonly
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_article_ids:
- tw-021
- tw-038
related_project_ids: []
related_research_anchors:
- contact-aware-manipulation
series:
- kinematic-evidence
series_order: 4
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-035
publication_status: approved
author: Jericho Cheng
---
A hand–eye solve can converge even when all images show nearly the same camera orientation. To determine how a fixed mount relates the camera to the robot, the data need robot and camera motions that constrain that transform. Repeating similar views improves averaging within those views, while leaving weakly observed degrees of freedom.

## Identify the link whose motion matters {#setup}

In the ArmPi record, the camera is mounted on link 4. Joint 5 moves downstream of the camera mount, so changing that joint cannot supply a new camera viewpoint for this calibration. The initial small-offset sequence contained 15 candidate poses. The selection design uses the 14 validated samples to estimate the board pose in the base frame. The document carries approximately 3 mm and 0.4° uncertainty from this nominal estimate.

Let \({}^B T_L\) be the base-from-link transform and \({}^L T_C\) the link-from-camera mount. Then \({}^B T_C = {}^B T_L {}^L T_C\). For a static board, its estimated pose in base should be consistent across the recorded images. Relative rotational excitation around different axes helps identify the rigid mount. A small residual on poses all near the same viewing geometry can conceal poor conditioning.

## Choose a measurable spread of views {#method}

The candidate selector samples joint coordinates for joints 1–4, with joint 5 fixed. In the model it projects the board corners into the camera, filters for image margin, distance, incidence angle and projected area, and assigns each remaining pose a weighted vector of position, viewing direction, optical roll and projected centre. Starting from the existing seed pose, the selector ranks candidates by the distance to their nearest selected neighbour plus 10⁻⁶ times a quality score. For nearly equal distances, image margin, projected board area, proximity to the midpoint of the distance range and lower incidence angle can affect the choice.

The archived selection evaluated 14,176 configurations, including the exact seed, kept 3,093 after filtering and selected 24 from that pool. The filter required an image margin of at least 25 px, a board distance of 0.18–0.60 m, an incidence angle of at most 60° and a projected board area of at least 2% of the image. The selection report also checks rotational excitation and coplanarity. These checks use an existing mount transform and a nominal board-pose prior. They screen predicted visibility, geometry and provisional joint bounds. The selector performs no collision check and cannot establish operational safety. Field images can violate them if the fixture, camera or calibration inputs differ from the model.

## Keep the two records distinct {#limits}

The 24-pose candidate set was not executed in the selection record. The later documented physical grasps used a different table-down 15-pose calibration. The source shows how to choose poses with more varied constraints. An empirical claim that the new set reduces physical error needs observations from that set, an independent reference and held-out poses.

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

## Sources {#sources}

- [ArmPi calibration pose selection](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/docs/phase2/CALIBRATION_POSES.md#L1-L67)
- [Pose selection output and checks](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/evidence/calibration/20261117/pose_selection/README.md#L20-L49)
- [Pose quality score](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/tools/phase2/calibration_pose_selector.py#L252-L265)
- [Pose selection implementation](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/tools/phase2/calibration_pose_selector.py#L369-L392)
- [ArmPi hand–eye calibration](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/docs/phase2/CALIBRATION.md)
