---
id: tw-030
translationKey: tw-030
title: 'SmolVLA in TensorRT: Precision and Denoising Trade-offs'
summary: 'Two accelerations on the same historical Orin fixtures have different costs:
  changing numeric precision is distinct from changing the number of denoising steps.'
locale: en
article_type: experiment-report
topics:
- learning
slug: smolvla-tensorrt-precision-denoising-trade-offs
claim_ids:
- TW-030.c01
- TW-030.c02
- TW-030.c03
- TW-030.c04
evidence_modes:
- offline
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-016
- tw-018
related_project_ids: []
related_research_anchors:
- perception-guided-grasping
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-030
publication_status: approved
author: Jericho Cheng
---
Reducing SmolVLA inference latency can mean executing the same numerical intent faster or asking the model to perform less computation. An archived TensorRT experiment on two fixed Orin inputs tested both. Moving ten-step attention to a different precision path and replacing ten denoising steps with five need different equivalence checks.

## Trace the arithmetic before changing its dtype {#precision-path}

The previous graph was exported as FP16, yet the attention path explicitly promoted Q and K before the matrix product. The previous rotary path also promoted the tensor being rotated. The patched graph carries Q, K, logits and softmax tensors in FP16 without explicit FP32 promotion and computes the position sine and cosine in FP32 before casting them to the tensor dtype for rotation. One attempt failed because reconstructed K/V projections still held FP32 parameters, producing incompatible inputs to the QK product. Inspecting the live parameter dtypes matters in addition to setting an export flag. The graph does not establish the precision used internally by a TensorRT kernel accumulator.

## Match each number to its reference {#benchmarks}

| Path | Fixture 1 p50 | Fixture 2 p50 | Maximum absolute output difference vs each fixture's ten-step eager reference |
| --- | ---: | ---: | --- |
| Previous FP16, 10 steps | 105.61 ms | 105.43 ms | 0.01026 / 0.00511 |
| FP16 attention, 10 steps | 99.41 ms | 99.41 ms | 0.01059 / 0.00303 |
| FP16 attention, 5 steps | 82.93 ms | 82.80 ms | 0.13222 / 0.12175 |

Fixture 1 uses a BF16 ten-step eager reference. Fixture 2 uses the old FP16 eager reference according to the detailed provenance note, even though the structured field name still mentions BF16. Read each difference under its own reference. With the same patched FP16 graph in eager mode, the new ten-step engine differs by a maximum of 0.00614 and 0.00276 on the two inputs. That is a closer test of the numerical effect of compilation and execution.

Comparing the same weights in eager mode with five versus ten steps changed output coordinates by maxima of 0.13651 and 0.11988. The larger numerical effect does not by itself imply any distance error or task outcome. The recorded decision was to build the five-step engine while leaving ten steps as the default.

## Keep engine timing separate from task timing {#limits}

The recorded whole-graph graph/no-graph medians are close to 99.42 and 99.41 ms and were obtained through different harness paths. This comparison showed no clear timing benefit motivating graph splitting. The medians describe inference on fixed inputs, with no end-to-end camera, device-communication or task outcome measurement. A decision to change the default policy would need controlled numerical references as well as a matched evaluation that observes how the policy acts. This article audits existing numerical and timing records only.

## Evidence and sources

- Historical TensorRT experiment results (pinned record in the owner dossier)
- [FP16 attention patch](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261129-smolvla-trt/scripts/fp16_attn_patch.py#L27-L125)
- [Fixture 2 structured result](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261129-smolvla-trt/data/trt_result_fp16_attn_fixture2.json)
- Fixture reference correction and acceptance table (pinned record in the owner dossier)

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.


## Evidence disclosure {#evidence-disclosure}

Some historical records are represented here by a reviewed summary, with the exact source revision listed in the claim register. The original locator is held with the review records. The cited public materials show the available scope of verification.
