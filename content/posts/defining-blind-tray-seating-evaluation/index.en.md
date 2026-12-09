---
id: tw-033
translationKey: tw-033
title: How to Define a Blind Tray-Seating Evaluation
summary: A two-axis seating outcome needs independent observations, explicit attrition
  and a blind label before it can support a performance figure.
locale: en
article_type: methods-note
topics:
- reproducibility
slug: defining-blind-tray-seating-evaluation
claim_ids:
- G21-RESEARCH-03
- TW-033.c02
- TW-033.c03
evidence_modes:
- offline
- planned
draft: false
layout: writing
TocOpen: true
tags:
- Reproducibility
related_article_ids:
- tw-005
- tw-017
- tw-024
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- execution-boundaries
series:
- execution-evidence
series_order: 5
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-033
publication_status: approved
author: Jericho Cheng
---
After the robot opens the gripper and retreats, was the tray seated? A stage called “seat” is only a command until an independent observer measures the outcome. A side image may show depth yet still miss lateral error. A score therefore needs a predeclared predicate and enough evidence to check both parts.

## Define the measurement boundary {#method}

For the protocol in the tray-scoring report, obtain the lateral and vertical/depth observations after release and link them to the relevant session and command. The trial carries a declared stratum, calibration ID/hash, frame timestamps and clock domain. The independent label uses a second view or measurement with its own provenance and must be assigned blind to the predicted category and overlay.

| Condition, in order | Reportable decision |
| --- | --- |
| Evidence fails a mandatory admissibility check | Unknown predicate result, with the evidence issue recorded |
| Either qualified axis exceeds tolerance | Not seated |
| Both axes have qualified measurements within tolerance | Seated |
| Neither measured axis fails and one or both axes are unassessed | Unknown |

The first condition takes priority regardless of the affected channel. Missing or incomparable clock information, excessive observation age, a hash mismatch or conflicting frozen input can block ordinary scoring. An import rejection or an observation classified as invalid is tracked separately in the trial ledger. Tests and pilot records exercise those paths. Count trials by their assigned partition, using trial identifiers instead of image-file counts.

## What the recorded checks demonstrate {#observations}

Two historical regression negatives had acceptable vertical values and lateral failures reported as −7.0 and −6.5 mm. The full check classified both as not seated. The skill-only predicate would have counted both as seated. These are diagnostic negatives used to check the gate. They do not estimate an operational false-positive rate.

The pilot batch reused two historical real cases for the import path. One was rejected at import and one was imported with an invalid observation. Both remain accounted for as invalid pilot observations. Constructed checks exercise synthetic branches and development frames separately, including missing lateral data. A historical case appearing in both regression and formal input is quarantined from formal counting.

## Report formal performance only when the denominator exists {#limits}

The formal blind partition had zero scoreable trials. For independently labelled negatives, false-positive rate is \(FP/(FP+TN)\). For independently labelled seated cases, recall is \(TP/(TP+FN)\). In the current formal partition both denominators are zero. A performance table should explicitly say “not evaluable” and separately report how many attempts were collected, rejected, invalid, or scored.

A prospective trial set needs the frozen threshold, complete raw observations under authorization, blind labels and an independently recorded outcome before its false-positive and recall estimates become interpretable. The historical finding and the candidate scorer have useful diagnostic roles in advance of that physical evidence.

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

## Sources {#sources}

- [Tray acceptance result · round 3](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-piper-tray-acceptance/result.md#L12-L64)
- [Tray acceptance · partition outcomes](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-piper-tray-acceptance/result.md#L89-L151)
- [Two-axis predicate and mandatory evidence admissibility](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-piper-tray-acceptance/contract-candidate.md#L114-L137)
