---
id: tw-009
translationKey: tw-009
article_type: experiment-report
topics:
- manipulation
slug: finger-pads-and-dynamic-object-drift
claim_ids:
- TW-009.c01
- TW-009.c02
- TW-009.c03
- TW-009.c04
evidence_modes:
- simulation
related_article_ids:
- tw-008
- tw-022
draft: false
title: Finger Pads, Friction, Eccentricity and Slip
summary: A tray can finish a carry off-centre because of its initial grasp, transient
  motion, or slow creep. Separate measurements in the same model clarify which intervention
  a result can support.
locale: en
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- contact-aware-manipulation
series:
- contact-and-seating
series_order: 3
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-009
publication_status: approved
author: Jericho Cheng
---
## A stable grip can still carry the tray off-centre {#question}

A tray that stays aloft during a static hold shows that the grip supports its load over that interval. It can still finish the carry several millimetres away from the pocket. The fingers may have closed off-centre, the start of the move may have displaced the tray, or the object may have crept during a settled hold. All three look like a transport error at the end. They suggest different interventions.

The GSH simulation analysis began by asking when displacement occurs. In this model, the tray's relative pose changed mainly in the first few hundred milliseconds of an arm move and showed no appreciable continuing creep after settling. That favours testing smoother motion transitions or better grasp centring. A genuine stationary-contact failure would instead give more reason to examine clamping force and pad geometry or material first.

## Record three quantities separately {#signals}

In a common coordinate system, let $e$ be the signed displacement along a direction of interest. The signed residual after the defined hold is

$$
e_{final}=e_{at\ close}+\Delta e_{motion}+\Delta e_{hold}.
$$

This accounts for components along one axis. It does not justify adding the magnitudes of arbitrary pose errors. When orientation changes materially, store the full tray-to-tool transform and the interval for each phase before comparing results. A gripper command and tool-tracking error alone miss motion between the pads and the object.

Given those records, first inspect whether displacement between jaw closure and settling is abrupt. Then inspect a static hold without a new command. If the static interval is stable, compare step and smooth trajectories on the same scenario. A friction or pad-geometry sweep is also useful, with the trajectory, centre of mass, and starting offset held fixed so the intervention is interpretable.

## Reading the paired result {#results}

| H2 variant | Scenarios | Median transport error | At 0.4 mm |
| --- | ---: | ---: | --- |
| B0 original | 16 | 7.3638 mm | 0/16 |
| B8 smooth only | 16 | 1.0757 mm | 0/16 |
| B9 smooth and self-centring candidate | 16 | 2.4392 mm | 0/16 |
| B10 simulator ground-truth reference | 16 | 0.0281 mm | 16/16 |

Subtracting B0 from B8 within each matched scenario and taking the median gives −5.8174 mm in the report. This differs from subtracting the two marginal medians. B8 improved the recorded result substantially without meeting the 0.4 mm level. Across the 16 B8 scenarios, the transport residual and the absolute pre-grasp X offset had a Pearson correlation of 0.9984. That makes centring a candidate hypothesis for further testing. B10 has access to simulator ground truth. It demonstrates a conditional model bound and does not establish that a real system can observe the same information.

## What carries over is the diagnostic order {#limits}

The numbers depend on the collision geometry, closure settings, parameter range, and offline model. Pad geometry changes contact area, friction changes the onset of sliding, and trajectory smoothing changes the inertial excitation. Phase-specific observations are needed to tell which dominates. This GSH block measures end-of-carry error. It does not test insertion or physical grasp reliability. A later pocket-seating study pairs different conditions and cannot be counted as additional repetitions of this comparison.

## Sources and verification {#sources}

Prepared from the engineering and offline records above, with Codex assistance for writing and numerical cross-checks. Individual design or operation is attributed only where the cited records identify a contributor.

- [GSH method and scope](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/GSH-GRASP-STABILITY.md#L18-L44)
- [Structured transport and relative-motion results](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_gsh/F_transport/F_transport.json)
- [H2 matched statistics and residual association](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_gsh/H2_confirmatory_block2/H2_confirmatory.json)


## Figure {#figure}

![GSH transport comparison under the recorded simulator conditions, each variant covers the same 16 conditions.](figures/h2-transport.png)
