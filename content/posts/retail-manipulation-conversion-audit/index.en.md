---
id: tw-012
translationKey: tw-012
title: Auditing Conversion Quality in a Retail Manipulation Dataset
summary: Retail capture batches, episodes, frames and conversion checks have different
  denominators. Auditing each prevents a clean conversion report from being misread
  as robot performance.
locale: en
article_type: data-audit
topics:
- learning
slug: retail-manipulation-conversion-audit
claim_ids:
- G211-DATA-RETAIL
- TW-012.c02
- TW-012.c03
- G211-MEDIA-RETAIL-0811-EP001-FRONT
evidence_modes:
- offline
- hardware-readonly
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-011
- tw-013
- tw-031
related_project_ids: []
related_research_anchors:
- replay-reproducibility
series:
- recorded-data
series_order: 2
media_ids:
- retail-0811-ep001-front
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-012
publication_status: approved
author: Jericho Cheng
---
The retail data card reports five LeRobot batches, 360 episodes and six native quality reports. All can be correct because each number counts a different object. A batch groups capture; an episode describes one recorded trial unit; a frame belongs to a version of that recording; a quality report describes a set of checks. The audit starts by identifying the denominator for each claim.

## Reconcile the versions by batch {#accounting}

| Batch | Episodes | LeRobot frames |
| --- | ---: | ---: |
| 0806 | 59 | 13,129 |
| 0810 | 140 | 22,379 |
| 0811 | 80 | 45,625 |
| 0812 morning | 80 | 56,281 |
| 0815 | 1 | 308 |
| Total | 360 | 137,722 |

The LeRobot v3.0 representation has 16 coordinates each for state and action. At 25 fps, 137,722 frames correspond to 5,508.88 seconds of nominal presentation time. The native representation has the same 360 episodes and 137,522 frames. The 200-frame difference is documented startup trimming. The two episode counts cannot be added, and this 16-D retail lineage stays separate from the 7-D and 14-D PiPER reference families.

Frame weighting and episode weighting would emphasize different runs. Batch 0810 contains the most episodes, while 0812 morning contains the most frames. Keep batch membership when splitting the corpus, and make the weight given to long episodes explicit. The 321 and 39 bottle-task labels describe the collection mix. The data card does not provide successful outcomes for either class.

## Read the quality reports at their stated scope {#quality-scope}

Each of six active native reports lists 53 checks, of which six were skipped, and the card reports zero errors, warnings or inconclusive checks. That result applies to the conversion checks the reports cover. The summary gives neither a one-to-one mapping from the five batches to these reports nor all skip reasons. A more auditable release would show each report's input and native output versions, applicable checks, skip reasons and sample denominator. A task-performance audit can then use its own outcome rules.

The original authorized site displays a front-camera derivative of one episode from the August 11 batch. It preserves that view's 512 frames at 25 fps, with a presentation duration of 20.48 seconds. The example lets readers see the content of one recording. It does not measure success across the corpus or establish synchronization with the other cameras. The raw collection is not distributed by the website. This account uses the published metadata and links to the reviewed original display.

## Evidence and sources

- [Approved retail data card and batch table](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/content/datasets.en.md#L58-L75)
- [Versioned site dataset facts](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/data/datasets.json#L89-L132)
- [Published excerpt evidence and lineage](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/content/evidence/sources.en.md#L233-L246)
- [Authorized original data card and excerpt](https://jerichocheng.github.io/en/datasets/#retail-hardware-collection)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.


## Evidence media {#approved-media}

This approved excerpt shows one historical recording. Conversion quality and physical success rate are separate outcomes.

{{< evidence-media "retail-0811-ep001-front" >}}
