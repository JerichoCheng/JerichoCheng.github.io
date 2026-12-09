---
id: tw-011
translationKey: tw-011
title: Designing Auditable Robot Teleoperation Collection
summary: Separate operator input, action intent, dispatched commands and observations
  so an episode can be audited before anyone trains on it.
locale: en
article_type: design-note
topics:
- learning
slug: auditable-robot-teleoperation-collection
claim_ids:
- TW-011.c01
- TW-011.c02
- PX-08
- TW-011.c04
evidence_modes:
- implementation
- simulation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-012
- tw-013
- tw-023
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- perception-guided-grasping
series:
- recorded-data
series_order: 1
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-011
publication_status: approved
author: Jericho Cheng
---
A line that reads “the arm reached this position” might contain a controller request, a clipped action, a command actually sent, or a measured state. A learning pipeline can ingest any of them. The meaning of its supervision changes depending on which one it receives. The capture design needs to preserve those distinctions before writing a training row.

## Preserve the meaning of each stream {#streams}

| Stream | Question it answers | Common misreading |
| --- | --- | --- |
| Input | Which operator sample was accepted? | Treating a normalized device value as a joint angle |
| Action | What did the conditioned and limited action intend? | Treating the adjusted action as the original request |
| Command | What was sent and how did the gateway respond? | Treating gateway acknowledgement as arrival |
| Observation | Is this a bus read, command cache or simulator truth? | Treating the target echo as physical position |
| Event | When did rejection, limiting, stopping or storage failure occur? | Interpreting missing rows after a fault as regular sampling |

The Teleop capture format separates all five streams and defines a tick ID, monotonic timestamp and clock ID, with source time where applicable. A common tick identifies related software events. Physical alignment across a camera and bus needs a clock-domain relationship, an offset estimate, uncertainty and a resampling rule. A historical capture lacking that bridge should say so in its data card and admission logic.

## Seal the provenance before conversion {#provenance}

A manifest and SHA-256 inventory seal a capture for downstream conversion. The manifest records the schema and robot/profile revision, joint order and units, calibration, clocks and the source of any task outcome. Unknown outcomes remain unknown. Environment and action source are separate fields: human input can be used in Mock, simulation or hardware, and replaying an existing run creates no additional physical demonstration. The capture layer carries forward observation truth labels supplied by its upstream source.

Mock can exercise writing, validation and failure handling while leaving the observation file empty. The audited Teleop revision also provides a scripted simulation capture through its ROS demo harness. Hardware capture and integrated media or camera references remained unimplemented in this revision. A separate historical PiPER episode has three camera views published with their recorded presentation timing. Its camera names do not establish physical arm identity, control provenance or independent synchronization. The software capture and the historical views answer different evidence questions.

## Decide how a derived episode can be used {#admission}

Before admitting an episode as demonstration data, determine whether the action was actually sent, which channel produced the state, how well image and state were aligned, and how the task outcome was assigned. Different answers may make the episode suitable as a software fixture, an evaluation record or a demonstration. Bind a derivative to the original capture hash and conversion revision. Keep a row map and reasons for trimming, deduplication or retiming, and verify the authorization and media terms separately for any public use. The useful deliverable is an episode a reader can interpret even when the raw recording cannot be shared.

## Evidence and sources

- [Teleop capture and provenance contract](https://github.com/JCHENG-Robotics/jcheng-teleop/blob/904d11b3bbaa1d65627248314677c26b67cdd473/docs/DATA_COLLECTION.md#L13-L110)
- [Teleop release scope statement](https://github.com/JCHENG-Robotics/jcheng-teleop/blob/904d11b3bbaa1d65627248314677c26b67cdd473/README.md#L14-L31)
- [Published historical PiPER recording scope](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/content/evidence/piper-recordings.en.md#L11-L15)
- Recorded dataset lineage and 14-D identity audit (pinned record in the owner dossier)
- [Published historical PiPER camera episode](https://jerichocheng.github.io/evidence/piper-recordings/)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

- [Approved scope on the existing site](https://jerichocheng.github.io/en/datasets/)
