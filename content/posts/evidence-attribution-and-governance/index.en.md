---
id: tw-020
translationKey: tw-020
title: Evidence, Attribution and Governance in Agent-Assisted Robotics
summary: Separate attempt completion, repository delivery, verification and observation,
  then examine the governance pilot's review-binding failure.
locale: en
article_type: design-note
topics:
- reproducibility
slug: evidence-attribution-and-governance
claim_ids:
- TW-020.c01
- TW-020.c02
- TW-020.c03
- TW-020.c04
- TW-020.c05
evidence_modes:
- implementation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Reproducibility
related_article_ids:
- tw-001
- tw-019
related_project_ids:
- offline-replay
related_research_anchors:
- replay-reproducibility
series:
- execution-evidence
series_order: 6
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-020
publication_status: approved
author: Jericho Cheng
---
When an agent says a task is complete, a reader may be asking whether the attempt ended, whether its change merged, whether a test covered the requirement, or whether a robot really moved. A completion percentage cannot answer all four. The activity registry gives each question its own evidence, even when the answers change at different times.

## Four separate decisions {#axes}

| Question | Evidence | Example |
| --- | --- | --- |
| What is the state of the attempt? | Start, update and end events | The attempt has ended |
| Where is the change? | Repository, revision, branch and PR observation | Committed locally, not merged |
| Was the requirement verified? | Method, timestamp, result and scope | An offline refusal case passed; hardware was not tested |
| What can we still observe? | Heartbeat age, remote visibility and observation time | The remote is temporarily unavailable; delivery is unknown |

A task can have several runs without merging their evidence. A declared agent label is distinct from an authenticated identity. An unreachable remote remains unknown; it does not establish that nothing was pushed. A stale heartbeat means there has been no recent update, and cannot by itself classify failure. For the same reason, PR authorship does not establish who operated hardware, and one worktree's status tells us nothing about unobserved runs.

## Append-only records preserve disagreements {#event-record}

A local event has its own ID and lives in an immutable JSON record. The reducer derives the activity view from events and reports conflicts instead of overwriting established facts. The index and reports can be reproduced. Recording the work and publishing it are separate steps. A field whitelist controls shared export, and suspicious free text blocks a record. The team can preserve detailed local evidence without copying the operator's environment to the public ledger. The registry does not execute commands mentioned in its records. Merge and publication still belong to their own approval paths.

## The governance pilot exposed another gap {#pilot}

The retrospective reports eight independent remediation QA rounds and eleven confirmed debt items. Ten items received authorised offline acceptance, and none was marked closed. These counts capture different decisions, and eight rounds do not mean eight debt items. The report describes early queue merges that went through before the intended review binding. Later waves used Owner-only merge and explicit head binding. To tie QA to the merged change, retain the head reviewed, the result of the merge, and the checks on the merged revision. When analysis coverage changes, a difference in static findings also cannot be read directly as a change in debt.

Attribution follows the same principle. Implementation, testing, review, approval and robot operation warrant separate records. A public account can state the role its evidence actually supports and seek confirmation for the rest. The retrospective concerns offline governance and software review. It records no new hardware acceptance.

## Evidence and review {#evidence}

- [Registry model and event storage](https://github.com/JCHENG-Robotics/jcheng-ops/blob/850030d241065a92db7e6db1cf01de6c945ae84c/docs/AGENT_ACTIVITY.md#L11-L62)
- [Redaction and observation rules](https://github.com/JCHENG-Robotics/jcheng-ops/blob/850030d241065a92db7e6db1cf01de6c945ae84c/docs/AGENT_ACTIVITY.md#L64-L126)
- [Event reduction implementation](https://github.com/JCHENG-Robotics/jcheng-ops/blob/850030d241065a92db7e6db1cf01de6c945ae84c/engineering/activity/state.py#L145-L241)
- [Governance pilot evidence counts](https://github.com/JCHENG-Robotics/jcheng-ops/blob/850030d241065a92db7e6db1cf01de6c945ae84c/docs/engineering-ops/pilot01/retrospective/GOVERNANCE-PILOT-01-RETROSPECTIVE.md#L20-L36)
- [Review binding and release lessons](https://github.com/JCHENG-Robotics/jcheng-ops/blob/850030d241065a92db7e6db1cf01de6c945ae84c/docs/engineering-ops/pilot01/retrospective/GOVERNANCE-PILOT-01-RETROSPECTIVE.md#L105-L149)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.
