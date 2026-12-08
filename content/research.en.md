---
title: Research
description: Ongoing research questions, proposed comparisons, and the evidence available so far.
layout: dossier
---

This is an ongoing research agenda. The cases document engineering observations; the hypotheses below await the proposed experiments.

## From fixed poses to perception-guided grasping {#perception-guided-grasping}

**Research question.** How much target-pose error can a grasp tolerate before another observation is useful?

**Motivation.** The existing simulation uses fixed target poses. A controlled perturbation would expose which failures arise before and after planning.

**Hypothesis.** An observation near the target could reduce terminal error under target displacement, depending on perception noise and the correction rule.

**Method.** Propose paired fixed-pose and feedback conditions with the same simulated scene, motion limits and perturbations. Report terminal translation in mm, orientation in degrees, planning failures and placement outcome, each with its trial denominator.

**Current evidence.** The [ROS 2 case]({{< relref "/projects/ros2-pick-place" >}}) documents the fixed-pose sequence. Feedback corrections and repeated-trial statistics remain untested.

**Next experiment.** Pre-register a target perturbation sweep and compare the two conditions on identical seeded scenes. Inspect failures before extending to hardware.

**Related work.** Chaumette and Hutchinson describe image-based and position-based visual servoing, providing vocabulary for the feedback condition. [Visual servo control, Part I (2006)](https://doi.org/10.1109/MRA.2006.250573).

## Replay and reproducibility {#replay-reproducibility}

**Research question.** Which changes in a recorded trial survive or disappear across scenario and skill interfaces?

**Motivation.** Classification preservation can catch an interface regression only if the gate is also sensitive to a meaningful change.

**Hypothesis.** Versioned interfaces and pinned inputs make changes easier to locate, while deliberately altered records reveal insensitive checks.

**Method.** Propose one-field mutations, invalid schemas and unchanged controls on the same input. Record acceptance/rejection and classification mismatches separately with counts and suite versions.

**Current evidence.** The [offline replay case]({{< relref "/projects/offline-replay" >}}) preserves four classifications from one recorded trial. Sensitivity to deliberate changes has not been measured.

**Next experiment.** Pair an unchanged record with a known classification disagreement and test whether the gate distinguishes them. Fix the input digest and candidate interface version.

**Related work.** UMI couples demonstration collection with policy-interface design. It motivates documenting how a recorded signal maps to an action interface here. [Universal Manipulation Interface (2024)](https://arxiv.org/abs/2402.10329v3).

## Planning and execution boundaries {#execution-boundaries}

**Research question.** After accepting a plan, which observation establishes that execution completed as intended?

**Motivation.** The [ecosystem]({{< relref "/ecosystem" >}}) assigns intent, approval, execution and read-back to different boundaries. A complete experiment must observe those transitions.

**Hypothesis.** Separately recording acceptance and independent read-back could expose commands whose reported completion lacks a corresponding observed state.

**Method.** Propose a mock sequence with delayed, missing and stale read-back, paired with timely controls. Measure terminal-outcome classification and false completion counts. Hardware follow-up requires a named platform and independent observation.

**Current evidence.** The linked architecture documents execution authority and recorded-data validation. This portfolio makes no new hardware-completion finding.

**Next experiment.** Hold intent fixed and inject one read-back fault at a time, retaining timeout and rejection outcomes.

**Related work.** Diffusion Policy uses receding-horizon action generation, which provides context for studying the boundary between generated actions and verified execution. [Diffusion Policy (v5)](https://arxiv.org/abs/2303.04137v5).
