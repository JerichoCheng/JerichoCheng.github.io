---
id: tw-003
translationKey: tw-003
title: Designing Contracts Across Robot Devices
summary: Trace compatibility through legacy robot actions, ROS and JSON checks, and
  the accepted skill-consumer data contract.
locale: en
article_type: design-note
topics:
- systems
slug: designing-contracts-across-robot-devices
claim_ids:
- TW-003.c01
- TW-003.c02
- TW-003.c03
- G21-INTF-01
- TW-003.c05
evidence_modes:
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-002
- tw-025
- tw-026
related_project_ids:
- studio
related_research_anchors:
- execution-boundaries
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-003
publication_status: approved
author: Jericho Cheng
---
When a consumer decodes a message, it knows its bytes or fields fit an expected shape. It still has to know the angle's unit, whether the value describes a request or an observation, and who is allowed to use it. A float named `position` cannot answer those questions. A migration therefore needs to specify which compatibility claim is structural, semantic or operational.

## Three kinds of compatibility in one migration {#compatibility}

The historical compatibility audit classified the old `ArmMove` interface as an archived learning interface and recorded that its degrees convention did not carry over to a contract expressed in radians, metres and seconds. Renaming a field still omits a conversion such as `q_rad = q_deg × π / 180`. A number can parse successfully and represent the wrong target. Record the original unit, the place where conversion occurs and the acceptance evidence together so two layers do not both convert the same value.

| Level | Example | What still needs checking |
| --- | --- | --- |
| Shape | IDL messages and JSON definitions carry corresponding names and fields | Units, sign, defaults and ordering |
| Meaning | Degrees become radians; state carries explicit source and verification semantics | Authorisation and freshness at runtime |
| Execution boundary | The system admits motion; the skill consumer reads a data contract | Actual deployed combination and hardware acceptance |

The parity test in the repository compares two sets, the message definitions and then the property names for each matching message. It catches a rename that reaches only one side. It cannot establish that identically named fields represent the same physical unit or cause the same execution behaviour. Those cases need semantic tests.

## Key presence is also versioned semantics {#required}

The v0.9.0 trajectory point exposes a finer distinction. The replay decision record says velocity and acceleration keys are required, while the array schema does not demand elements. Omission and explicit emptiness therefore differ at the schema level. This is a case for reviewing the persistent contract alongside the runtime interpretation of the same state. A historical acceptance response cannot tell a reader whether the newer schema satisfies all execution checks. The article documents the distinction without constructing a motion request.

## How a consumer adopts the contract {#pins}

The accepted v0.9.0 skill-consumer schema defines invocation, result and provenance data. It does not issue system leases or establish that a device is ready to execute. Repository pins still differ in the dated inventory, including the signed ArmPi deployment pin and the newer development contract. Review a change with its tag and manifest hash, the consumer and runtime revisions, its conversion rule and its rejection cases. When reading a result, also determine whether it came from replay, a mock, or an evidenced hardware action.

## Evidence and review {#evidence}

- [Historical compatibility audit](https://github.com/JCHENG-Robotics/jcheng-interfaces/blob/cb786d3bdc57bd6d6e4f10cd7d36931e8fd93975/docs/COMPATIBILITY.md#L6-L34)
- [ROS IDL and JSON parity test](https://github.com/JCHENG-Robotics/jcheng-interfaces/blob/cb786d3bdc57bd6d6e4f10cd7d36931e8fd93975/tests/test_idl_parity.py#L9-L24)
- [Accepted interfaces version and dated pins](https://github.com/JCHENG-Robotics/.github/blob/9111e27910a632040270ef58234272fad71cd74f/profile/README.md#L35-L52)
- [Accepted skill-consumer data schema](https://github.com/JCHENG-Robotics/jcheng-interfaces/blob/0dc7f730924fd0a92d8033868240e20337dced95/schemas/skill-consumer.v1.schema.json)
- [Trajectory schema compatibility decision](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/operations/ST-23-CONTRACT-DECISION.md#L23-L34)
- [Manifest and locking policy](https://github.com/JCHENG-Robotics/.github/blob/9111e27910a632040270ef58234272fad71cd74f/docs/compatibility-matrix.md#L73-L80)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.
