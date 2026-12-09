---
id: tw-026
translationKey: tw-026
title: Where Scenario, Skill and Task Orchestration Meet
summary: Trace portable task semantics through scenario acceptance, skill outcomes
  and application recovery boundaries.
locale: en
article_type: design-note
topics:
- systems
slug: scenario-skill-and-task-orchestration
claim_ids:
- TW-026.c01
- TW-026.c02
- G21-INTF-01
- TW-026.c04
- TW-026.c05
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
- tw-019
- tw-032
related_project_ids:
- offline-replay
related_research_anchors:
- execution-boundaries
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-026
publication_status: approved
author: Jericho Cheng
---
An event labelled “placement complete” might mean the executor finished an action, or that the object reached its designated region. If the robot or action path changes, there should still be a way to evaluate the task under the same definition. Scenario declarations, skill results and application orchestration therefore need to preserve separate decisions.

## Who owns each decision? {#ownership}

| Boundary | Owns | Passes on |
| --- | --- | --- |
| Scenario | Object task, metric meaning and threshold version | Reviewable success and failure criteria |
| Skill | Definition, inputs, conditions and result evidence | Execution and physical-result classes for this call |
| Application | Plan steps, branches, terminal state and recovery choice | Operation record and evidence references |
| System | Authority, lease, state and execution boundary | Measured state and reported execution results |
| Benchmark | Applying the fixed evaluation to records | Results with data source and method |

A benchmark outcome cannot set the scenario threshold after the fact. When there is no fixed threshold, an observed value cannot serve as a pass decision. Changing a metric calls for a new evaluation version, and interventions, missing evidence and occlusion stay visible. The skill data contract supplies a common representation for invocation, result and evidence without granting execution authority. In the skill-integration classification, completion with an unverified physical postcondition falls short of task success. A mock success does not satisfy a hardware task either.

## Recovery depends on whether the earlier outcome is known {#recovery}

The application runner checks authorisation, contract, state and lease before submitting steps and classifying outcomes. The historical offline OCU D1 used placeholder targets and a scripted gateway to inject different results into the same plan. An execution timeout reached `INDETERMINATE` and stopped later steps for operator resolution. A separate positive control injected a known pre-motion `RATE_LIMITED` refusal. Under the tested policy and conditions a fresh recovery run with a new identifier and fresh preflight was permitted. The failed action itself was not automatically submitted again.

Consider the alternative of retrying after a timeout. A transport failure can leave the application unable to tell whether the preceding action partly executed. Repeating the action may move an object again and invalidate the original scene assumptions. The terminal-state choice is reviewable, but this study only supports mock control flow. It does not establish whether a physical grasp, stop after timeout or placement would succeed.

That gives portability a concrete test. Fix the scenario and thresholds, compare the input, output and outcome categories of alternative skills, and use separate evidence of the resulting object state. Without that observation the physical task stays unverified, even if execution or the mock returned acceptance.

## Evidence and review {#evidence}

- [Scenario evaluation ownership](https://github.com/JCHENG-Robotics/jcheng-scenarios/blob/aa2d2114a082b7ca4e1c9f665a1d7b65614485f5/docs/EVALUATION_MODEL.md#L1-L30)
- [Threshold and failure accounting](https://github.com/JCHENG-Robotics/jcheng-scenarios/blob/aa2d2114a082b7ca4e1c9f665a1d7b65614485f5/docs/EVALUATION_MODEL.md#L63-L84)
- [Accepted skill-consumer data schema](https://github.com/JCHENG-Robotics/jcheng-interfaces/blob/0dc7f730924fd0a92d8033868240e20337dced95/schemas/skill-consumer.v1.schema.json)
- [Skill ownership and consumer result semantics](https://github.com/JCHENG-Robotics/jcheng-skills/blob/8aede8a8d476a71d5bbd8d4eaa47c13ff7fb397a/docs/APPLICATIONS_INTEGRATION.md#L10-L75)
- [TaskRunner preflight and terminal states](https://github.com/JCHENG-Robotics/jcheng-applications/blob/e8604c17cfc584b68e85f7bb81a06b3ae51d171f/src/jcheng_applications/runner.py#L175-L241)
- [Offline OCU D1 failure and recovery report](https://github.com/JCHENG-Robotics/jcheng-applications/blob/e8604c17cfc584b68e85f7bb81a06b3ae51d171f/docs/ocu/D1-OFFLINE-TASK.md#L30-L87)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.
