---
id: tw-010
translationKey: tw-010
article_type: experiment-report
topics:
- manipulation
slug: object-centric-relative-pose-control
claim_ids:
- TW-010.c01
- TW-010.c02
- G21-OCM-01
evidence_modes:
- offline
- simulation
related_article_ids:
- tw-007
- tw-023
- tw-024
draft: false
title: From End-Effector Control to Object-Centric Manipulation
summary: A no-contact simulation handover separates common-frame cancellation, a persistent
  fixture reference, and explicit rejection when the controlled quantity becomes tray
  pose relative to the pocket.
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
series_order: 4
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-010
publication_status: approved
author: Jericho Cheng
---
## Why control the tray relative to the pocket? {#question}

Sending the end effector to a fixed target controls only the tool pose. If the tray is off-centre in the jaws, the motion command does not correct the tool-to-tray transform. The OCM no-contact approach simulation instead asks where the tray is relative to the pocket, then uses camera qualification and motion guards to constrain the next command.

## Same-camera relative pose and its limits {#relative-transform}

Let $T^C_S$ be the pocket pose in camera coordinates and $T^C_O$ the tray pose from the same camera. The needed quantity is

$$
T^S_O=(T^C_S)^{-1}T^C_O.
$$

If both estimates are first mapped into the robot base by the same $T^B_C$, that common left factor cancels in the relative pose. A common error in camera extrinsics can therefore leave the relative result plausible even when the absolute pocket pose in the base is biased. The cancellation covers a common rigid transform. It does not remove depth scale, image registration, intrinsics, pose-fit error, or different observation times.

Absolute information still matters when issuing robot-frame commands for relative correction. At the 80 mm station, the recorded experiment required both views to see the tray and pocket and pass a 2 mm cross-view position check before freezing the primary view's fixture reference. Each subsequent 0.55 s command window refreshed observations. Available views were checked against the reference with thresholds of 1.0 mm in position and 0.25° in rotation. Those are settings of this simulation procedure, not real sensor specifications or fixture tolerances.

## Qualify an observation before switching cameras {#handover}

| State | Rule used in this experiment |
| --- | --- |
| The controlling camera still qualifies | Keep the current view |
| The controlling camera fails and another view has a valid same-camera pose and fixture reference | Let the backup view supply the next command |
| Both views fail, they disagree, or no fixture reference was frozen after the two-view check | Block the next approach command |
| The approach reaches the 20 mm hard boundary, contact occurs, or the tray loses two-sided grip | Stop the approach. The simulator checks these guards at each physics step |

There were 15 MuJoCo dynamics trials. In three primary-camera failure scenarios, the backup supplied 11 subsequent windows each. The report also records stops on dual loss, rejection on a deliberately injected disagreement with both views available, and rejection of backup takeover when its reference had shifted. The trajectories use simulated RGB-D; simulator truth supplies independent scoring and physical guards. Physical deployments cannot assume an equivalent truth channel.

## Approach handover does not establish insertion {#limits}

None of the 15 handover runs issued an insertion command. A later pocket audit used a different clock-validation record, with eight assessed endpoints from 13 source runs. The eight showed no positive alignment margin and insertion remained blocked in all 13. These denominators answer different questions. The handover test evaluates failure handling in free space. The geometry audit replays position-dependent clearance and uncertainty. Tracking relative object pose leaves clearance, contact, and the final outcome as separate checks.

## Sources and verification {#sources}

Prepared from the engineering and offline records above, with Codex assistance for writing and numerical cross-checks. Individual design or operation is attributed only where the cited records identify a contributor.

- [Same-camera handover conditions and outcomes](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/OCM-VIEW-HANDOVER-VALIDATION.md#L5-L28)
- [Merged independent RGB-D coverage review](https://github.com/JCHENG-Robotics/jcheng-simulation/pull/38)
- [Structured clock-validation summary](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_ocm_clock_bounds/summary.json)
- [Separate geometry audit of approach endpoints](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/OCM-C5-GEOMETRY-BUDGET.md#L21-L33)
