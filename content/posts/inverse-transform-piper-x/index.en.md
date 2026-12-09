---
id: tw-006
translationKey: tw-006
article_type: engineering-case
topics:
- manipulation
slug: inverse-transform-piper-x
claim_ids:
- PX-05
- TW-006.c02
- PX-03
evidence_modes:
- hardware-execution
- implementation
related_article_ids:
- tw-005
- tw-014
- tw-015
draft: false
title: Debugging an Inverted Coordinate Transform on PiPER X
summary: Ten hovers showed small tracking discrepancies despite a systematic target
  displacement. Directional frame notation and a nonzero-translation regression disentangle
  tracking from mapping.
locale: en
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- execution-boundaries
series:
- kinematic-evidence
series_order: 1
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-006
publication_status: approved
author: Jericho Cheng
---
## The arm tracked its goal, but the goal was displaced {#question}

Ten hovers were executed around one static board. The mean discrepancy between bus-derived forward kinematics and the planned tool endpoint was 0.399 mm. A later check exposed an inverted transformation in goal construction. The arm could follow the plan closely and still miss the position intended in the cell frame.

That apparent contradiction comes from the reference shared by the controller and the report. Both use the planned target. A systematic bias already present in that target need not produce a large tracking residual. Validating localization requires checking the construction of the goal separately.

## Name each transform by its input and output {#convention}

Use subscripts on each point for the frame in which its coordinates are written. The stored map from base coordinates to the cell frame is

$$
p_{cell}=R_{cell\leftarrow base}p_{base}+t_{cell\leftarrow base}.
$$

The planner receives $p_{cell}$ and needs the inverse map for its base-frame target:

$$
p_{base}=R_{cell\leftarrow base}^{\mathsf T}(p_{cell}-t_{cell\leftarrow base}).
$$

For aligned axes, $R=I$, and the forward and inverse translations are $p+t$ and $p-t$. Applied to the same input, they differ by $2t$. The corrected historical report gives a displacement of $(112,0,-21.16)\ \mathrm{mm}$ for the mis-mapped planned targets, expressed in base coordinates for this fixture. With a nonidentity rotation, both the rotation direction and coordinate components also matter. The names `cell_from_base` and `base_from_cell` make those conditions inspectable at the multiplication.

## Keep tracking and mapping in separate error terms {#error-separation}

Let $p_q$ be the bus-derived FK tool point, $p_{cmd}$ the commanded goal, and $p_{want}$ the correctly transformed intended base-frame point. Then

$$
p_q-p_{want}=(p_q-p_{cmd})+(p_{cmd}-p_{want}).
$$

The record estimates the first term. The transform bug affected the second. Taking a norm does not make different summary statistics of the two vector terms directly additive. More importantly, the bus-derived tool point depends on the tool and kinematic model. An independent camera or metrology instrument would still be needed to estimate the physical endpoint, even after correcting the mapping.

| Observation | Supported scope | Remaining question |
| --- | --- | --- |
| Mean bus-FK discrepancy of 0.399 mm over ten hovers | Tracking consistency relative to the commands in the session | Absolute tool or object localization |
| Repeated detections of one static board | Short-term repeatability in the same setup | Extrinsic bias and physical pose across the workspace |
| Software test with a translated cell origin | Direction of the coordinate map in the implementation | Accuracy of the installed tool and extrinsics |

## Design the regression around a nonzero transform {#regression}

The merged fix inverts the stored `cell_from_base` and applies the inverse to the homogeneous cell hover point. The regression asserts a goal translation of `[0.4405, 0, 0.04842]` m using `numpy.allclose` with `atol=1e-6` and its default relative tolerance. The test contains a nonzero translation. An identity transform would let both directions produce the same output. The fixture still marks the cell transform partially verified and the tool unverified, so the regression checks frame convention without promoting either calibration claim.

## Sources and verification {#sources}

Prepared from the engineering and offline records above, with Codex assistance for writing and numerical cross-checks. Individual design or operation is attributed only where the cited records identify a contributor.

- Hover metric and corrected record (pinned record in the owner dossier)
- [Transport target transformation](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/ros2_ws/src/jcheng_system_core/jcheng_system_core/transport.py#L350-L355)
- [Regression with nonzero translation](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/tests/test_transport.py#L138-L151)
- [Merged inverse-transform patch](https://github.com/JCHENG-Robotics/jcheng-system/pull/75/files)

- [Approved scope on the existing site](https://jerichocheng.github.io/en/projects/piper-x-manipulation/)


## Evidence disclosure {#evidence-disclosure}

Some historical records are represented here by a reviewed summary, with the exact source revision listed in the claim register. The original locator is held with the review records. The cited public materials show the available scope of verification.
