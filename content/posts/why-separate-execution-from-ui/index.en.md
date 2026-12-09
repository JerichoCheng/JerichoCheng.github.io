---
id: tw-002
translationKey: tw-002
title: Why Separate Robot Execution from the Operator Interface?
summary: Why intent, authority and execution feedback belong at different boundaries,
  and how a lease generation constrains an action.
locale: en
article_type: design-note
topics:
- systems
slug: why-separate-execution-from-ui
claim_ids:
- G21-STU-01
- TW-002.c02
- TW-002.c03
- TW-002.c04
- TW-002.c05
evidence_modes:
- implementation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-003
- tw-004
- tw-026
related_project_ids:
- studio
related_research_anchors:
- execution-boundaries
series:
- execution-evidence
series_order: 2
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-002
publication_status: approved
author: Jericho Cheng
---
When an operator requests a movement, who can authorise it, and who can attest to the result? If the browser, task runner and actuator driver can each decide independently, stale information or a handover can leave them with incompatible answers. The JCHENG design makes stating intent, authorising it and writing to the device separately reviewable steps.

## Authority and feedback {#flow}

| Engineering question | Owning layer | What to inspect |
| --- | --- | --- |
| What should happen? | Studio or application workflow | Target, session and request record |
| Is this request currently admissible? | System gateway and authority | Contract, lease, current state and motion constraints |
| Does permission still hold during execution? | System executor | Frame-level feedback state, stop latch and lease |
| What outcome was observed? | System events and console display | Separate commanded and measured state, with age and terminal result |

The PiPER executor design checks the measured starting pose when admitting a plan. Reapplying that starting-pose rule at every sample once movement has begun would mistake expected motion for an error. Per-frame enforcement focuses on operating state, feedback, the stop latch and the lease. Later information can therefore revoke execution permission, and reviewing the sequence can show whether the rejection preceded execution or happened while it was underway.

## Why a lease also carries a generation {#lease-generation}

An expiry time alone does not express whether earlier authority should survive a stop followed by a return to an admissible state. The generation adds another predicate. This sketch omits other necessary checks such as holder, scope and measured state.

~~~text
One necessary condition to continue:
  issued lease generation = current safety generation
~~~

A mock regression acquires a lease, then induces a controlled stop and reset. The earlier lease fails the generation check after the stop and remains invalid after reset. A fresh lease belongs to the new generation. A separate regression confirms that renewal preserves the original generation. These are assertions from a mock test. They establish neither a physical emergency stop nor stopping distance or hardware certification.

## Failures at the feedback handoff {#feedback}

The interface can keep displaying the last received value if it shows its age. A degraded session admits no new intent. A connection can fail during submission, after the receiving system has already executed part of a command. The executor treats a submission exception as indeterminate. The runner records that outcome and stops advancing the plan.

Keeping authorisation, submission and observed state separate makes the sequence easier to inspect than a single success label. Source review establishes the software policy and the scope of its regressions. Physical stop behaviour, operator procedure and device-specific feedback still require their own evidence.

## Evidence and review {#evidence}

- [Studio system boundary](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/ARCHITECTURE.md#L16-L50)
- [Presentation and state planes](https://github.com/JCHENG-Robotics/jcheng-studio/blob/ac14599197c8de4169868ba3d4bdcbffe218f967/docs/ARCHITECTURE.md#L132-L166)
- [PiPER execution authority path](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/docs/PIPER-EXECUTOR.md#L31-L54)
- [Generation-binding regression](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/tests/test_generation_leases.py#L130-L169)
- [Renewal generation invariant](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/tests/test_generation_leases.py#L206-L212)
- [TaskRunner preflight and terminal states](https://github.com/JCHENG-Robotics/jcheng-applications/blob/e8604c17cfc584b68e85f7bb81a06b3ae51d171f/src/jcheng_applications/runner.py#L175-L265)
- [How the executor classifies submission exceptions](https://github.com/JCHENG-Robotics/jcheng-applications/blob/e8604c17cfc584b68e85f7bb81a06b3ae51d171f/src/jcheng_applications/core/executor.py#L41-L57)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.
