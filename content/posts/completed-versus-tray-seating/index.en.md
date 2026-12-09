---
id: tw-005
translationKey: tw-005
article_type: engineering-case
topics:
- manipulation
slug: completed-versus-tray-seating
claim_ids:
- PX-01
- PX-02
- TW-005.c03
- PX-04
- G211-MEDIA-AFTER_PLACE
evidence_modes:
- hardware-execution
- implementation
related_article_ids:
- tw-006
- tw-008
- tw-033
draft: false
title: When COMPLETED Does Not Mean the Tray Seated
summary: A placement sequence returned successful motion acknowledgements while the
  tray remained outside the fixture. Its recorded replies, corrected observation,
  and subsequent patch separate motion completion from task success.
locale: en
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- execution-boundaries
featured: true
series:
- execution-evidence
series_order: 4
media_ids:
- after_place
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-005
publication_status: approved
author: Jericho Cheng
---
## A completed sequence with a missing outcome {#question}

Putting a tray into a printed frame requires the tray to enter the pocket and remain there when the jaws release. In the PiPER X retry on 1 December 2026, hover, pre-insertion, descent, opening, and retreat all returned `COMPLETED`. The operator correction retained at the top of the report says the tray did not enter and was not aligned. Lower portions of the same record still describe it as seated. The corrected outcome governs the interpretation, while the replies remain evidence about the motions.

Three engineering decisions follow. A command reply covers the action that produced it. The outer workflow must propagate unfinished motions. A separate observation must show where the tray ended up relative to the fixture.

## Align each observation to its attempt {#record}

An earlier record from the same date documents one supervised grasp, transport, seating, and release of the 128 × 86 mm tray. It is a useful example under a particular setup, with no evidence of repeated trial performance or independent pose accuracy. The later retry is a separate record with a different sequence.

| Stage in the retry | Execution feedback | Object outcome or evidence limit |
| --- | --- | --- |
| Early lift after grasping | Lift returned `UNKNOWN`, while the outer report said `completed` and exited with code 0 | The outer status did not carry the unconfirmed lift outcome |
| Placement after a successful retry pick | Motion stages returned `COMPLETED` | The tray slid out after release |
| Another grasp and second placement | Lift completed and all five placement actions returned `COMPLETED` | The operator corrected the result to no insertion and no alignment. There was no further try |

The second placement relied on a fixed fixture pose. The report says the fixture could not be remeasured reliably in that attempt, and the sequence had no independent seating sensor. The gateway reported completion for those stages. No independent measurement established that the tool or tray reached its target. An image that shows the tray near the opening cannot settle whether it entered the pocket. Jaw travel is a useful cue when diagnosing a grasp, but jaw or actuator feedback does not observe the tray after release.

## Use different evidence at the two gates {#gates}

The original execution function returned a result dictionary to the workflow. Even an `UNKNOWN` motion therefore supplied a seemingly ordinary return value to the caller. The merged System patch returns a failure marker whenever the motion reply differs from `COMPLETED`. A fake-client unit test checks that `_execute` returns a failure marker for `UNKNOWN` and preserves the result for `COMPLETED`. The placement and recovery callers check for the failure marker and return early. The patch was not revalidated on a new physical placement.

The two predicates read motion replies and object state separately.

- **Motion-stage pass**: every required command reports completion and no failure, unknown, or abort goes unhandled.
- **Object-task pass**: after release and retreat, an independent observation confirms that the tray lies in the pocket within a prespecified position and orientation tolerance. Without sufficient observation, the result is unverified.

This is a proposed review rule for future evidence. The recorded retry did not implement the object-task predicate. A future policy comparison would need defined criteria for inside, stable, and aligned before the trial, plus a reason whenever the outcome cannot be scored. Combining all successful command returns preserves only the state those commands can observe.

## Scope of the result {#limits}

One supervised positive record and one failed retry session illustrate why command and object states belong in distinct fields. Differences in setup, intervention, and stage composition prevent treating the records as a success-rate denominator. The retry did not independently vary fixture pose error, tray yaw, and release contact, nor did it remeasure the fixture. The final image therefore cannot identify a unique failure mechanism.

## Sources and verification {#sources}

Prepared from the engineering and offline records above, with Codex assistance for writing and numerical cross-checks. Individual design or operation is attributed only where the cited records identify a contributor.

- Initial supervised tray record (pinned record in the owner dossier)
- Retry and operator correction (pinned record in the owner dossier)
- [Second placement replies](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/deploy/piper-cell/evidence/20261201_tray_retry_pick_place/session_place2.json)
- [Raw failed-lift session](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/deploy/piper-cell/evidence/20261201_tray_retry_pick_place/session_pick.json)
- [Merged outcome propagation fix and regression test](https://github.com/JCHENG-Robotics/jcheng-system/pull/88/files)

- [Approved scope on the existing site](https://jerichocheng.github.io/en/projects/piper-x-manipulation/)


## Evidence media {#approved-media}

This still comes from the earlier supervised trial, separate from the subsequent failed seating retry.

{{< evidence-media "after_place" >}}
