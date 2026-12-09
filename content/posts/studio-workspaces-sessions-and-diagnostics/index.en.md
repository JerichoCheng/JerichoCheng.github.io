---
id: tw-004
translationKey: tw-004
title: 'Building JCHENG Studio: Workspaces, Sessions and Diagnostics'
summary: How device binding, session records and replay refusal preserve the scope
  of commands and evidence in an operator console.
locale: en
article_type: engineering-case
topics:
- systems
slug: studio-workspaces-sessions-and-diagnostics
claim_ids:
- G21-STU-02
- TW-004.c02
- G21-STU-03
- G21-STU-04
- G21-STU-05
- TW-004.c06
- G21-STU-06
- G21-STU-07
- G211-MEDIA-STUDIO-OVERVIEW
evidence_modes:
- implementation
- hardware-execution
- offline
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-002
- tw-003
- tw-019
related_project_ids:
- studio
related_research_anchors:
- execution-boundaries
series:
- execution-evidence
series_order: 3
media_ids:
- studio-overview
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-004
publication_status: approved
author: Jericho Cheng
---
A console can open a robot's workspace while its backend is bound to another device. Even with an active connection, a request sent, a terminal result reported, and a device state measured answer different questions. JCHENG Studio records these facts separately so the console can support inspection while the execution boundary retains clear authority.

## Three sources for one workspace {#workspace}

| Source | What it provides | What still needs checking |
| --- | --- | --- |
| Device registry | Device and capability identifiers and fact provenance | The device currently bound to the console |
| Studio catalogue | Workspaces, surfaces and presentation routes | Execution authority and runtime safety limits |
| System robot profile | Deployed mappings, limits and execution boundary | Workspace presentation |

Changing the view and changing the binding are therefore separate operations. In single-device mode the picker can inspect another device while the configured backend retains its binding. The router can switch logical consoles, each retaining its own state. The design refuses a switch during certain busy states, including active motion or a latched stop. The UI can consequently show an explicit disconnected or planned state. An AR5 catalogue entry describes a planned workspace and does not establish hardware integration.

## How a session preserves the context of an action {#session}

Facts about an action before and after execution belong in different records. A session writes the request and appends the system's acceptance, refusal, reported result or unknown outcome. Software, contract and calibration provenance travel with that history so an analyst can identify which results use the same versions. Planned, commanded and measured values stay distinct. This preserves context when a failure occurs. An unknown outcome describes uncertainty about the state, and cannot simply be interpreted as an action that never ran. The System gateway still owns execution. Studio's internal Mock operations are explicitly simulated, and retired legacy HTTP motion routes return 410.

## One historical execution and a later refusal {#two-outcomes}

The December 1, 2026 M4 record covers one supervised operation. Under the v0.5.0 contract configuration then in use, a joint1 step requested +0.03 rad over 3.0 s. The System gateway reported `COMPLETED` and the record carries bus verification of the final target. This establishes the request and execution reporting path for that operation. It does not evaluate gripper motion, trajectory replay, repeatability, or stop response time.

Later trajectory replay encountered a different issue under the pinned v0.9.0 schema. Studio's builder supplied a `holder` field that the schema did not define and omitted the required velocity and acceleration keys. Historical runtime compatibility did not serve as approval for the newer contract. Existing regression tests retain the real command builder. They allow a read-only contract lookup and assert that the path makes no lease writes or motion calls. The two records differ in command type, contract generation and verification mode. An M4 success cannot support a claim that the later trajectory will execute.

## A diagnostic file need not become a control input {#diagnostics}

KIC reports diagnose kinematic consistency. Studio's browser component reads JSON from an operator-selected file and checks that the report fields agree with the claimed status. The viewer can read a valid report without a configured gateway. It presents invalid format, missing evidence and a reported failure as distinct conditions. It also preserves an explicit status for unverified physical calibration. Importing a document does not certify calibration. The approved Studio overview image shows the console in Mock mode. The importer source documents the KIC workflow, and the single hardware step has its own separate record.

This article used existing source, the single-step record and regression tests. The linked merged PRs document contribution to the software and associated review. Records of who authorised or operated the hardware and which implementation work was agent-assisted require their own attribution.

## Evidence and review {#evidence}

- [Device workspace and source-of-truth design](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/DEVICE_WORKSPACES.md#L21-L35)
- [Console binding and switching behavior](https://github.com/JCHENG-Robotics/jcheng-studio/blob/ac14599197c8de4169868ba3d4bdcbffe218f967/docs/DEVICE_WORKSPACES.md#L145-L186)
- [Session schema and evidence store](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/SESSIONS.md#L63-L112)
- [Published Studio evidence · historical PiPER step G21-STU-04](https://jerichocheng.github.io/en/projects/studio/#results)
- [Replay command compatibility decision](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/operations/ST-23-CONTRACT-DECISION.md#L83-L105)
- [Preflight and execute refusal tests](https://github.com/JCHENG-Robotics/jcheng-studio/blob/ac14599197c8de4169868ba3d4bdcbffe218f967/backend/tests/test_piper_replay.py#L1204-L1279)
- [Browser-local KIC report import](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/frontend/src/pages/devices/KicEvidence.tsx#L97-L125)
- [Legacy route retirement](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/engineering/T12-B-LEGACY-MOTION-RETIREMENT.md#L3-L18)
- [Targeted hardening PR #53](https://github.com/JCHENG-Robotics/jcheng-studio/pull/53)
- [KIC diagnostics PR #54](https://github.com/JCHENG-Robotics/jcheng-studio/pull/54)
- [Approved Studio overview · Mock mode](https://jerichocheng.github.io/en/evidence/sources/#studio-overview)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.


## Evidence media {#approved-media}

This screenshot records a Mock interface.

{{< evidence-media "studio-overview" >}}
