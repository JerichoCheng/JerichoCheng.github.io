---
id: tw-024
translationKey: tw-024
article_type: data-audit
topics:
- manipulation
slug: clearance-and-observation-reserve
claim_ids:
- G21-OCM-01
- TW-024.c02
- TW-024.c03
- TW-024.c04
evidence_modes:
- offline
related_article_ids:
- tw-010
- tw-022
- tw-038
draft: false
title: Why a 0.50 mm Clearance Cannot Absorb the Observation Reserve
summary: A tray that geometrically fits can still fail an observation-bounded precheck.
  Compiled slot dimensions, frozen endpoints, and a separate perturbation review show
  how the reserve consumes lateral clearance.
locale: en
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- contact-aware-manipulation
featured: true
series:
- contact-and-seating
series_order: 6
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-024
publication_status: approved
author: Jericho Cheng
---
## The decision depends on clearance left after the reserve {#question}

A level 128 × 86 mm tray centred and aligned with a rectangular 129 × 87 mm opening has 1.00 mm of total clearance per axis. Only 0.50 mm remains on each side. If observation qualification requires about 0.73 mm of reserve in the adverse direction, the tray can fit geometrically while the controller still lacks a basis to command descent. Both the nominal clearance and the observation reserve below come from the compiled collision model and frozen validation record.

## Compute all four sides rather than a centre distance {#projection}

On either slot axis $i$, let $s_i^-,s_i^+$ be the two opening edges and let $p_i^-,p_i^+$ be the minimum and maximum projections of the tray collision-box corners. The side clearances and conservative axis margin are

$$
c_i^- = p_i^- - s_i^-,\quad c_i^+ = s_i^+ - p_i^+,\quad
m_i=\min(c_i^-,c_i^+)-u_i.
$$

Here $u_i$ is the observation reserve on that axis. Tilt changes corner projections. Centre displacement alone cannot tell whether a corner is near one side. Both axes must have $m_i>0$ to pass this necessary geometric condition. Contact and progression still have their own checks.

| Quantity | Model record |
| --- | --- |
| Nominal per-side clearance, level and centred | 0.50 mm |
| Original observation reserve range | 0.727–0.738 mm |
| Reserve deficit even at the centred pose | 0.227–0.238 mm |
| X margin after reserve on replayed endpoints | −0.555 to −0.481 mm |
| Y margin after reserve on replayed endpoints | −0.257 to −0.237 mm |

Eight of 13 saved clock-validation trials reached the assessment station, across three simulator scenes. Projecting the five tray collision boxes reproduced nonpositive margins at all eight endpoints. None of the 13 source trials issued an insertion command. The merged geometry audit also hypothetically widened the slot by 1.00 mm in total on each axis. Under the original reserve, 2/8 frozen endpoints became positive on both axes; adding the 0.10° angular sensitivity bound brought that to 0/8. This is geometric sensitivity at recorded observation poses. It does not predict the result of widening a physical fixture.

## Keep candidate sensor perturbations separate {#candidate}

The perturbation study was in open Simulation PR #45 at audit time, distinct from the merged geometry audit in #44. It replays limited depth-scale, bias, registration-shift, and occlusion changes on views saved from five simulated no-contact approach paths. There were 278 usable estimates among 400 replay evaluations. Two perturbations exceeded the prior empirical bound in separate tests. A +1 mm depth bias exceeded it in 5 of 40 usable frames. A one-pixel shift of depth to the right relative to RGB exceeded it in 8 of 40. All exceedances occurred at the 80 mm station. Under the original reserve, none of the 278 usable estimates had positive margins on both axes.

## Empirical bounds and command admission {#limits}

Coverage of an empirical observation bound and admission through the command gate are different questions. Counterexamples to the former did not trigger insertion under the latter. Reusing the frozen images means 400 is an evaluation count, not a count of independently acquired physical observations. None of this establishes the true fixture tolerance, sensor calibration, contact deformation, or rim geometry.

## Sources and verification {#sources}

Prepared from the engineering and offline records above, with Codex assistance for writing and numerical cross-checks. Individual design or operation is attributed only where the cited records identify a contributor.

- [Merged pocket geometry audit](https://github.com/JCHENG-Robotics/jcheng-simulation/pull/44)
- [Endpoint margin and sensitivity report](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/OCM-C5-GEOMETRY-BUDGET.md#L7-L33)
- [Compiled model and structured endpoint results](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_ocm_c5_geometry/summary.json)
- [Open sensor perturbation candidate](https://github.com/JCHENG-Robotics/jcheng-simulation/pull/45)
- [Frozen-frame perturbation candidate report](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/3eeb53ab8764abee73ea2a76b31de3d03ca12f87/docs/OCM-C5-SENSOR-BUDGET-VALIDATION.md#L7-L28)


## Figure {#figure}

![Nominal tray half-clearance and the observation reserve for eight archived approach endpoints.](figures/clearance.png)
