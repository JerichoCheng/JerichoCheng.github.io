---
id: tw-019
translationKey: tw-019
title: Building Reproducible Offline Robot Replay Evaluations
summary: What can be reproduced from a recorded trial, and what a pass in a four-record
  classification gate leaves open.
locale: en
article_type: engineering-case
topics:
- reproducibility
slug: reproducible-offline-robot-replay-evaluation
claim_ids:
- G21-REPLAY-PRESERVE
- TW-019.c02
- TW-019.c03
evidence_modes:
- implementation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Reproducibility
related_article_ids:
- tw-018
- tw-020
- tw-026
related_project_ids:
- offline-replay
related_research_anchors:
- replay-reproducibility
series:
- recorded-data
series_order: 6
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-019
publication_status: approved
author: Jericho Cheng
---
A reproducible replay starts with a claim narrow enough to check against the saved artifacts. Here the question was whether a recorded tray/frame classification survives a scenario-to-application-to-skill replay pipeline. The expected label already existed. The benchmark could compare the label before and after translation through software; it could not observe a physical tray on the bench.

## Freeze the replay boundary {#setup}

The SGC benchmark declares an L4 recorded-data suite and an explicit candidate consumer adapter. The tray/frame recording serves as a proxy. The reagent-transfer scenario defines its own vial/rack outcome and the recorded test does not supply it. The adapter maps the replay result into the candidate consumer shape, making the conversion visible in the artifact. An accepted schema, where one exists elsewhere, has different authority from this version of the adapter.

A reproduction manifest needs the exact suite and semantic version, input digest, adapter revision, the label definition, the software environment and the expected report fields. The published record pins the input and suite by SHA-256. Recomputing those digests checks that the files match the bytes identified by a trusted manifest. Evidence of who recorded the data and how they recorded it comes from capture provenance.

## Compute the declared result {#method}

For each admitted sample \(i\), the observed quantity is \(m_i=1\) when the replay classification is preserved and the consumer accepts the mapped result; otherwise it is zero. The declared observable is the mean of the four indicators. The pre-registered gate is \(\bar m\geq1.0\); it requires every record to match. The report records four matches and one passing threshold. The sample count is four, while the number of source trials is one. Those are two separate units of analysis.

| Item | Value | What it describes |
| --- | ---: | --- |
| Recorded samples | 4 | Input classifications traversing the pipeline |
| Source trials | 1 | Independence scope of the input |
| Match rate | 1.0 | Software comparison on those four records |
| Physical trial success | Unmeasured | Requires an independent observation of task outcome |

An independent reproduction would obtain authorized input bytes, check the digest and replay the same versioned transform, then compare the admitted records, per-record labels and report. Mutation or alternate-adapter checks would be distinct evidence with predeclared expectations. The benchmark PR and current record do not support assigning a new mutation result to this rerun.

## Read the acceptance scope {#limits}

A pass demonstrates preservation through the candidate chain for those samples. It leaves the original capture quality, physical manipulation success, contract acceptance and safety outside the inference. When the goal changes to outcome validation, freeze an independent outcome label, a relevant scenario, and an independent set of trials. Increasing serialization coverage can improve replay confidence without increasing the number of physical trials.

The owning report names an automated ZCode session; the merged PR identifies the submission. This article is a source-based analysis of the existing result.

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

## Sources {#sources}

- [SGC benchmark · classification preservation](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/evidence/benchmark_20261206_sgc_e2e_r2/report.md#L1-L32)
- [SGC benchmark machine-readable result](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/evidence/benchmark_20261206_sgc_e2e_r2/report.json)
- [Benchmark runner](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/src/jcheng_benchmark/runner.py)
- [Benchmark PR #18 · E2E rerun and reproducibility](https://github.com/JCHENG-Robotics/jcheng-benchmark/pull/18)
