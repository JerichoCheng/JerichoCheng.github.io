---
id: tw-036
translationKey: tw-036
article_type: engineering-case
topics:
- simulation
slug: debugging-empty-simulation-contact-stream
claim_ids:
- G21-CONTACT-01
- TW-036.c02
- TW-036.c03
evidence_modes:
- simulation
related_article_ids:
- tw-008
- tw-015
draft: false
title: Debugging a Contact Channel with No Data in Simulation
summary: An empty simulation contact stream can mean no collision or a broken observation
  path. A minimal contact probe, object motion, and a bounded engine comparison separate
  the diagnoses.
locale: en
layout: writing
TocOpen: true
tags:
- Kinematics
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- contact-aware-manipulation
series:
- contact-and-seating
series_order: 7
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-036
publication_status: approved
author: Jericho Cheng
---
## Six motion acknowledgements and an empty contact stream {#question}

In a historical Gazebo run, the contact plugin appeared to load and all six actions in the tray sequence returned success. The recorded contact stream was empty. Calling that result “no collision” would conflate two questions: whether the solver generated contacts and whether a plugin, publisher, bridge, and logger captured them. Object position is a different signal. The tray did not lift as intended, but absence of lift cannot establish that the fingers never touched it.

## Test the observation path with known contact {#isolate}

The source reduced the workcell to a minimal example in which a probe body falls onto the ground. It removes the grasp trajectory, fingers, tray offset, and release strategy from the diagnosis. The build showed no observed contact publisher in both scenes, making the observation chain the first place to investigate. Each layer needs a distinct check:

| Layer | Evidence that narrows the diagnosis | Meaning when absent |
| --- | --- | --- |
| Collision solver | Native contact pairs or independent object movement in a deliberately contacting minimal scene | Solver behaviour or observation remains unresolved |
| Plugin and native publication | Native topic, publisher, and event timestamps | The event stream is unavailable |
| Bridge and recording | The same event passes the bridge and subscription and appears in the artifact | Localize only to the last observed stage |
| Task outcome | Tray pose, lift distance, and hold state | The empty contact array cannot classify task failure on its own |

When no publisher is visible, an empty stream represents an unobserved quantity. Once the observation path has been shown to work for the relevant condition, zero events can be interpreted as no contacts captured by that path. The historical report identifies a publication problem in that build. This audit lacks complete native and bridged traces, so it does not generalize the diagnosis to other builds or bridge configurations.

## Check the task through a second signal {#paired}

A later archived comparison used the same grasp-and-lift sequence intent in two engines. The Gazebo run used the joint-6-at-zero branch, separate from the first archived no-contact-stream run. Gazebo again acknowledged six actions with an empty contact event list, and the tray did not rise. In the corresponding MuJoCo record, native contact pairs were visible and the tray rose. That gives three distinct observations: action acknowledgement, contact visibility, and object movement. Switching engines provided an observable contact channel. It did not make MuJoCo the better physical model.

The comparison also used different finger collision surfaces. Gazebo used finger meshes, MuJoCo used box proxies for the pads, and stiffness and friction were unmatched. A stronger comparison would align the collision geometry and controller starting conditions, then separately check native contacts and object movement in each implementation. This disagreement identifies what to measure next without adjudicating which model is correct.

## Scope after the harness review {#limits}

A later review corrected the normal-force extraction, floor-versus-rim classification, Gazebo's initial gripper state, and render alignment. The stored JSON predates that amended harness. This article cites the historical observation-path symptom, stage replies, and object behaviour as a debugging case. Any new conclusion involving the affected forces, clearance probes, or rendered measurements would need evidence from the amended procedure.

## Sources and verification {#sources}

Prepared from the engineering and offline records above, with Codex assistance for writing and numerical cross-checks. Individual design or operation is attributed only where the cited records identify a contributor.

- [Missing contact channel and minimal probe](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/DTC-CRM-C2-C5-CONTACT-EVIDENCE.md#L11-L24)
- [Gazebo replay with matching task intent](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_crm/gazebo_c2c3_joint6zero.json)
- Historical MuJoCo contact record (pinned record in the owner dossier)
- [Engine disagreement register and pending review measurements](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/DTC-CRM-C2-C5-CONTACT-EVIDENCE.md#L221-L260)
- [Corrected harness boundaries](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/DTC-CRM-C2-C5-CONTACT-EVIDENCE.md#L293-L313)
