---
id: tw-014
translationKey: tw-014
title: Auditing Units, Signs and Zero Offsets in Robot Logs
summary: Use the PiPER X audit to separate recoverable recorder encodings, ambiguous
  model parameters and physical calibration that requires independent observations.
locale: en
article_type: data-audit
topics:
- simulation
slug: historical-robot-log-unit-sign-zero-audit
claim_ids:
- TW-014.c01
- G21-KIC-01
- TW-014.c03
- G21-DATA-05
evidence_modes:
- implementation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Kinematics
related_article_ids:
- tw-006
- tw-013
- tw-015
- tw-038
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- replay-reproducibility
series:
- kinematic-evidence
series_order: 2
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-014
publication_status: approved
author: Jericho Cheng
---
A field called `joint1.pos` can come from a recorder that writes degrees, radians or a normalized value. Forward kinematics will consume any of those numbers, so numeric output is weak evidence that the interpretation was correct. The PiPER X KIC audit worked in layers: recover the recorder representation, rule out incompatible hypotheses, and keep physical calibration open where the observations cannot identify it.

## Recover what the recorder meant {#hypotheses}

For the 7-D reference collection with a traceable manifest, the recorder's calibration ranges allow normalized values to be interpolated into degrees and then converted to radians. The mapped values can be compared directly with the retained native sequence. In the historical unit ablation, the normalized interpretation passed the relevant checks; reading the raw numbers as degrees or radians failed limit or base-geometry checks. The older 1127-20 collection has no recovered recorder manifest. Its shared feature names and a plausible result support an inferred interpretation, with the stronger verification confined to the session that actually supplied provenance.

| Evidence layer | What it needs | What it can support |
| --- | --- | --- |
| Recorder representation | Version, fields, calibration ranges and paired native states | Numeric mapping for the reference session |
| Model plausibility | Named limit layer and a forward model in declared units | Rejection of candidates inconsistent with that model or convention |
| Physical calibration | Synchronized, independent pose observations and extrinsics | Physical signs, offsets and TCP relative to a real frame |

The local candidate contract expresses one channel as `q_SI = sign × scale × q_raw + offset` and keeps firmware, model and verified physical limits in separate layers. An illustrative J4 adjustment of −5° removed 63 URDF limit violations in the historical diagnostic. Fewer violations can follow from aligning with a particular model without revealing the true mechanical zero. That offset was left out of the candidate contract. Likewise, gripper command, modeled opening, physical jaw gap and force need separate fields.

## Physical bimanual identity needs more than named columns {#identity}

Three historical 14-D recordings have left and right prefixes and plausible per-arm movement under the inferred mapping and sampled limits. One set's right arm was effectively inactive and another was only partially active. The shared row comes from export structure. It cannot independently identify physical arm assignment or clock synchronization. Default simulator bases do not provide real inter-arm extrinsics either. A handover interpretation would need those observations and actual task semantics.

For reuse, retain the provenance and confidence of each parameter. Record the recorder revision, per-joint units and limit source, and the clock domain. Bind offset and TCP estimates to the source and uncertainty of independent pose measurements. The historical reconstruction and synthetic solver tests support offline diagnostics. Independent physical calibration remains unverified.

## Evidence and sources

- [Candidate canonical kinematic contract](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/docs/KIC-CANONICAL-KINEMATIC-CONTRACT.md#L15-L94)
- Current dataset semantic and identity audit (pinned record in the owner dossier)
- [KIC reconstruction and ablation results](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/KIC-G1.2-REPORT.md#L178-L227)
- [Sign, offset and TCP identifiability report](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/KIC-IDENTIFIABILITY-REPORT.md#L7-L90)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

- [Approved scope on the existing site](https://jerichocheng.github.io/en/datasets/)
