---
id: tw-008
translationKey: tw-008
article_type: experiment-report
topics:
- manipulation
slug: grasp-success-versus-insertion
claim_ids:
- G21-CONTACT-01
- TW-008.c02
- TW-008.c03
evidence_modes:
- simulation
related_article_ids:
- tw-005
- tw-009
- tw-022
- tw-036
draft: false
title: Why Grasp Success Does Not Guarantee Insertion
summary: Contact, lift, accurate transport, and insertion require distinct checks.
  Historical MuJoCo records expose the gap between a stable lift and submillimetre
  seating, with review corrections limiting the evidence.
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
series_order: 2
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-008
publication_status: approved
author: Jericho Cheng
---
## What does a lift constrain, and what does insertion add? {#question}

Lifting a tray requires contacts that can support its load. Putting the same tray in a tight pocket also requires a known tray pose relative to the gripper, a known pocket pose on approach, and confirmation that the pocket floor supports the tray after release. A single script can make all of these checks look like one outcome. The historical DTC–CRM MuJoCo record preserved stage-specific evidence, showing where contact ceased to predict the next result.

## Ask one question at each stage {#stages}

| Stage | Test objective | Historical output for this version |
| --- | --- | --- |
| Contact C2 | Do the simulated fingers and tray produce contacts? | Contact registered in all six friction/closure settings |
| Lift C3 | Does the object leave its support and remain held? | Five of the six settings lifted. A low-friction partial-close case registered contact without an effective lift |
| Transport C4 | Does the tray itself arrive near the opening? | Nominal logged transport error of 7.117 mm |
| Insertion C5 | Does the object clear the rim and end up seated? | Rim contact was recorded and the tray did not seat |

The denominator here is model parameter settings. Friction or closure can change contact behaviour, so the cases are not independent physical repetitions at a fixed condition. A recorded contact pair shows where the model's collision geometries interacted. It does not calibrate real gripping force.

## Why a tool correction may leave object error unchanged {#pose}

With $T^B_E$ the tool pose in the base frame and $T^E_O$ the object pose in the tool frame, the base-frame object pose is $T^B_O=T^B_E T^E_O$. A rigid attachment would keep $T^E_O$ constant, so moving the tool would update the object pose predictably. A pinch grip does not establish that condition. The object can move relative to the pads or can start off-centre. Reaching the planned tool pose leaves the second factor uncertain.

In the recorded C5 recovery, the tool target shifted by −3 mm along X. The reported tray residual along that axis changed from +3.416 to +3.421 mm, only 0.005 mm. Testing the rigid-attachment hypothesis would also require the actual tool pose before and after the correction to determine whether the tray moved relative to it. The rim contact and unseated release are useful outcome evidence. They do not uniquely diagnose a contact parameter. A later GSH investigation under a different baseline found early dynamic displacement and pre-grasp eccentricity, another reason to look at when an offset arises before attributing it to continuing slide.

The practical test strategy is to record transport error, lateral and angular projection before descent, rim contact, and floor support as separate conditions. Observing the tray pose in the fixture frame helps distinguish an opportunity to recenter from a condition that warrants stopping.

## Read the numbers with the post-review boundary {#limits}

Section 10 of the source records corrections to the contact-normal force component, differentiation between floor and rim contacts, initial gripper state in the other engine, and alignment of rendering with settled measurements. The JSON was generated earlier. Affected force, clearance-probe, or frame values should not be described as measurements from the amended code. This article uses the historical outputs and their staged failure evidence. It adds no simulation rerun or fixture measurement. Real pad material, gripping force, and contact deformation require independent verification.

## Sources and verification {#sources}

Prepared from the engineering and offline records above, with Codex assistance for writing and numerical cross-checks. Individual design or operation is attributed only where the cited records identify a contributor.

- [Staged contact record and Section 10 corrections](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/DTC-CRM-C2-C5-CONTACT-EVIDENCE.md#L293-L313)
- Historical C2/C3 summary (pinned record in the owner dossier)
- Historical C4/C5 summary (pinned record in the owner dossier)
- [Subsequent GSH dynamics investigation](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/GSH-GRASP-STABILITY.md#L18-L26)


## Evidence disclosure {#evidence-disclosure}

Some historical records are represented here by a reviewed summary, with the exact source revision listed in the claim register. The original locator is held with the review records. The cited public materials show the available scope of verification.
