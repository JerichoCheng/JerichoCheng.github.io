---
id: tw-017
translationKey: tw-017
title: Evaluating Pure VLA, Visual Servoing and Hybrid VLA
summary: An evaluation design for locating the added value of a learned controller,
  grounded in the PiPER evidence and its missing labels.
locale: en
article_type: methods-note
topics:
- learning
slug: evaluating-pure-vla-visual-servoing-and-hybrid-vla
claim_ids:
- TW-017.c01
- G21-RESEARCH-02
- G21-RESEARCH-03
- TW-017.c04
evidence_modes:
- offline
- planned
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-007
- tw-016
- tw-033
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- perception-guided-grasping
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-017
publication_status: approved
author: Jericho Cheng
---
A tray can be reached, lifted and transported while the final insertion still fails. An end-to-end pass rate would condense those very different events into a single bit. An informative comparison asks which controller supplied the missing capability, and whether it did so with the same information and authority as its competitors.

## Match the task before comparing controllers {#setup}

Use one fixture geometry, approach envelope, camera configuration and physical outcome definition. Freeze the same start layouts and instruction variants before assigning a controller. The three paths below are a proposed comparison. The historical training split, observer implementation and tray-scoring protocol establish starting points. The three-controller result remains unmeasured.

| Arm | Transit to interaction region | Local action near the object | Common final verification |
| --- | --- | --- | --- |
| Pure VLA | Policy proposes the full trajectory in action chunks | Same policy in the configured action space | Independent seating measurement |
| Visual servo | Geometric plan to a bounded start region | Feedback on calibrated visual features or relative pose | Independent seating measurement |
| Hybrid | Same geometric transit | Learned local action after an explicit handoff | Independent seating measurement |

“Pure” refers to the producer of the action plan. The gateway still applies the same lease, feasibility and stop semantics in every arm. A stale image, invalid geometry and actuator refusal can end a trial in any condition. Giving hybrid the external target reference while hiding it from the comparator would change two things at once. Document whether the pure policy can consume that information and report a separate input-matched contrast if a practical comparison requires different inputs.

## Define the handoff before looking at results {#method}

For the visual baseline, define a feature vector \(s(t)\) and target \(s^*\). A controller attempts to reduce \(e(t)=s(t)-s^*\). Specify the camera/frame convention and require that the observation be fresh. A low pose residual or a narrow world-model error is meaningful only where the estimate is observable.

The hybrid handoff uses a bounded geometric region, recent observation and a named outcome when the entry conditions fail. Freeze exactly the same visual state, observations and handoff region when comparing the two local controllers. When investigating end-to-end benefit, pair trials by layout, perturbation and environmental condition and keep the sequence of controller order balanced.

Record action versus observation timestamps, inference and gateway delay, whether the gripper retains the object, lateral/depth alignment, release and post-retreat outcome. Apply the same prespecified eligibility rules before assigning controllers. For the primary completion rate, divide independently confirmed completions by all assigned trials. Failed attempts, invalid or missing observations, abstentions, timeouts and controller-triggered rejections stay in that denominator. Report counts by outcome and reason, and show any result conditional on scoreable trials separately. Excluding rejected runs from the primary denominator can favour the controller that declines the most difficult cases. Use per-operation time for latency and report between-session grouping to avoid treating repeated paths as independent evidence.

## What the record supports today {#limits}

The external GloVLA preprint tests geometric transit followed by local learned action on its own benchmark and physical platform. The visual servo tutorial supplies a control formulation. Neither source supplies a PiPER result. The JCHENG SmolVLA record includes 50 training episodes and one holdout, and the later unit audit constrains what can be inferred from it. The retention protocol lacks independently labelled positive and negative material. The formal tray scorer has zero scoreable blind trials.

A clear first comparison can freeze the recorded inputs and check admission, latency instrumentation, and classification on those records. A later physical comparison needs independently collected labels, declared sample sizes and a separately authorized controlled setup. Compare the paired failure distribution before asking which overall rate is largest. This article's metrics and arms are a proposed protocol.

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

## Sources {#sources}

- [Hybrid factorization evaluation · local research draft](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/reports/20261125-glovla-hybrid-factorization-eval.md#L22-L69)
- [PiPER retention pre-registration](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/reports/20261207-pixel-code-policy.md#L96-L129)
- [Tray acceptance result · round 3](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-piper-tray-acceptance/result.md#L12-L64)
- SmolVLA training record (pinned record in the owner dossier)
- [T. T. Nguyen et al. · GloVLA: Let Geometry Move and Local VLA Interact for Robust Object-Centric Manipulation in Unstructured Environments (2026)](https://arxiv.org/abs/2609.06256v1)
- [F. Chaumette and S. Hutchinson · Visual Servo Control, Part I: Basic Approaches (2006)](https://www-cvr.ai.uiuc.edu/ResPages/pdfs/ChaHut06.pdf)


## Evidence disclosure {#evidence-disclosure}

Some historical records are represented here by a reviewed summary, with the exact source revision listed in the claim register. The original locator is held with the review records. The cited public materials show the available scope of verification.
