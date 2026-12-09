---
id: tw-025
translationKey: tw-025
title: Keeping Robot Identity Stable Across Software Boundaries
summary: Separate device model, platform role, legacy alias and deployed profile,
  with a failure policy that avoids guessing.
locale: en
article_type: design-note
topics:
- systems
slug: keeping-robot-identity-stable
claim_ids:
- TW-025.c01
- TW-025.c02
- TW-025.c03
- TW-025.c04
evidence_modes:
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-003
- tw-004
- tw-029
related_project_ids:
- studio
related_research_anchors:
- execution-boundaries
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-025
publication_status: approved
author: Jericho Cheng
---
Two records naming the same arm model might describe one bimanual platform, or they might have been incorrectly merged into one instance. Making the names longer does not resolve the ambiguity. JCHENG's device index separates model identity, assembly roles, and runtime configuration so software can first identify what a record claims and then establish whether it knows enough to use it.

## A name does not identify a deployment by itself {#identity}

| Layer | Question it answers | What to retain |
| --- | --- | --- |
| Model | What type of device does this information describe? | Registry ID and source |
| Assembly role | Which part of this platform is it? | Platform and role, or a count for a repeated role |
| Historical alias | How should an older name be looked up? | An explicit mapping and refusal if it cannot resolve |
| Deployment profile | Which mappings and limits apply to this running unit? | System profile revision, verified facts and their sources |

Consider a dual-arm assembly with two units of the same model. The assembly can assign left and right roles while both units retain the model’s registry ID. Before applying a deployment profile, check how each role maps to the physical unit, sensor mount and controller. Verify zero offsets and joint signs separately. This example illustrates the model and deployment boundary without describing an installed unit.

## Why name resolution refuses conflicts {#resolve}

The implementation trims its input and compares case-insensitively. It tries the ecosystem ID, the registered device ID, and then an alias. During loading it checks that registered devices have corresponding identities and reports an alias that shadows a reserved ID. If a historical alias would identify two entries, a load-time error is safer than letting lookup precedence choose one. Unknown names cause an error. Resolution does not guess from a similarly spelled name.

This is also a migration property. Existing interfaces, model names and historical datasets can preserve their labels, while newer records can retain the resolved ID. Reading an old log still does not establish that the correct hardware profile has been found.

## A hash identifies the version; an observation establishes scope {#verification}

Snapshots identify model data through a hash of canonical content. A changed snapshot gives reviewers a precise reason to revisit the version. Matching hashes establish matching data, and do not turn vendor information into a measured limit. Profiles describe their verification level, including missing facts under partial verification. Installed joint limits, workspace and physical orientation need the deployed profile and corresponding checks. A useful review compares the resolved name and snapshot ID first, and then checks the system deployment profile and its verified scope separately.

## Evidence and review {#evidence}

- [Legacy alias collision check](https://github.com/JCHENG-Robotics/jcheng-devices/blob/846f47b1588a25a194addf8fa3511f5cdf76ec4d/src/jcheng_devices/identity.py#L452-L470)
- [Deterministic name resolution](https://github.com/JCHENG-Robotics/jcheng-devices/blob/846f47b1588a25a194addf8fa3511f5cdf76ec4d/src/jcheng_devices/identity.py#L485-L538)
- [Runtime authority and content identity](https://github.com/JCHENG-Robotics/jcheng-devices/blob/846f47b1588a25a194addf8fa3511f5cdf76ec4d/docs/SOURCE_OF_TRUTH.md#L29-L66)
- [Source-of-truth CLI tests](https://github.com/JCHENG-Robotics/jcheng-devices/blob/846f47b1588a25a194addf8fa3511f5cdf76ec4d/tests/test_cli_source_of_truth.py)
- [Claim verification markers](https://github.com/JCHENG-Robotics/jcheng-devices/blob/846f47b1588a25a194addf8fa3511f5cdf76ec4d/docs/PROFILE_SCHEMA.md#L113-L165)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.
