---
title: Datasets & learning evidence
description: PiPER X recording lineage, quality checks and the scope of offline policy
  training.
layout: dossier
locale: en
dataset_ids:
- piper-reference
claim_ids:
- DATA-20261210-QC
- G21-DATA-01
- G21-DATA-02
- G21-DATA-03
- G21-DATA-04
- G21-DATA-05
- G21-LEARN-01
- G21-LEARN-02
- G21-KIC-01
- G211-MEDIA-RETAIL-0811-EP001-FRONT
- G211-DATA-RETAIL
---

I built the recording conversion and traceability checks that follow source frames through retention, state mapping and the training split. This page presents the PiPER X reference metadata, recorded offline training scope and a separate retail sample with its versioned metadata.

## Offline sampling and selective export {#batch-review}

I built a [batch review tool](https://github.com/JCHENG-Robotics/jcheng-learning/blob/d1517c0f85bd56b29001bfc4c16b6a0f76c74cd2/docs/DATASET-QC.md) for `jcheng-dataset`. The same dataset version and sampling parameters produce the same sample. After a reviewer records a verdict for each episode, the exporter rechecks the source and the decision, then writes only passing episodes to LeRobot. The export manifest stores a SHA-256 digest identifying the decision file used.

The [writer test](https://github.com/JCHENG-Robotics/jcheng-learning/pull/76) selected one passing synthetic episode and produced eight Parquet rows. Training still requires separate checks on data provenance and splits. The PiPER X reference recording below has its own audit.

## PiPER X reference recording {#piper-reference}

{{< dataset-facts "piper-reference" >}}

## Versions and quality control {#lineage}

- **Reference:** 51 episodes, 26,127 raw frames.
- **Native derivative:** the same 51 episodes, 25,541 retained frames. These are two representations of one recording, not 102 independent episodes.
- **Removed:** 586 frames — 492 with duplicate states and 94 with unique states. Retained state sequences match across all 51 episodes; five unique-state drops occur during gripper motion.
- **Timing:** the derivative compresses the recorded timeline by 19.53 seconds in total. State-sequence agreement alone does not preserve temporal sampling.

The image check inspected one native top-camera frame per episode. Independent sensor synchronization, object/task labels, per-frame image quality and physical calibration remain outside that check. [Pinned full-dataset audit](https://github.com/JCHENG-Robotics/jcheng-learning/blob/2ccb42f803775c0a900a9457588fd85d5cd90836/docs/KIC-FULL-DATASET-AUDIT.md).

## Embodiment and transfer scope {#embodiment}

The kinematic audit separates historical reconstruction and synthetic solver checks from an independent physical reference. Joint units, signs, zero offsets, gripper mapping, physical arm identity and coordinate frames must agree before a policy result can transfer. The three other historical 14-D datasets are separate families: their physical left/right identity, inter-arm extrinsics and dual-arm handover semantics remain unverified. They are not the 51-episode reference above. [Kinematic consistency record](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/edc4176776ff4c3157ef58f8489985477b1f7b45/KIC-G1.2-REPORT.md).

The recording's coarse task label describes merchandise or table tidying. It supplies no confirmed target-domain tray-seating or reagent-handling evaluation. The [PiPER X tray case]({{< relref "/projects/piper-x-manipulation" >}}) is a separate supervised hardware record.

## What the learning record establishes {#learning}

**Recorded offline work.** SmolVLA training used 50 episodes / 25,153 frames for training and one episode / 388 frames for holdout. The report records 8,000 microbatches, 1,000 optimizer updates with accumulation 8, and a seed-0 reproducibility rerun. A one-episode holdout does not establish broad generalization. [Pinned training and audit record](https://github.com/JCHENG-Robotics/jcheng-learning/blob/2ccb42f803775c0a900a9457588fd85d5cd90836/evidence/20261130_m2-formal-train/README.md).

**Evaluation gap.** A later unit audit refuses the legacy mixed-unit M2 v2 suite at runtime. Its aggregate combines arm angles and gripper distance; this page therefore quotes no aggregate error or passing threshold. A fresh, unit-separated holdout evaluation is needed before interpreting policy quality. [Unit-audit decision](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/7c221dcfad3de7ad85fbf4aa4ac555fc2b754989/README.md).

No controlled comparison establishes a learning advantage or closed-loop hardware task success. The proposed pure VLA, visual-servo and Hybrid VLA comparison is described in [Research]({{< relref "/research#perception-guided-grasping" >}}).

## Reuse and citation {#license}

Cite the pinned audit report for the metadata snapshot verified on 8 December 2026. The public reuse material here consists of metadata and the linked display excerpt. Redistribution terms for raw recordings or model checkpoints need to be established separately.

[Explore the research questions]({{< relref "/research" >}}) · [System context]({{< relref "/ecosystem" >}})


## Retail hardware collection
Historical retail collection in five batches. Versions remain separate from the 14-D PiPER and 51-episode reference families. Conversion usability is distinct from task success or generalization.

{{< dataset-facts "retail-collection" >}}

{{< evidence-table "Verified batch metadata" >}}

| Batch | Episodes | Frames |
| --- | ---: | ---: |
| 0806 | 59 | 13,129 |
| 0810 | 140 | 22,379 |
| 0811 | 80 | 45,625 |
| 0812 morning | 80 | 56,281 |
| 0815 | 1 | 308 |

{{< /evidence-table >}}
{{< evidence-media "retail-0811-ep001-front" >}}
Each of the six active native quality reports lists 53 checks, with six skipped and zero errors, warnings or inconclusive checks. The clip is one documented recording excerpt.