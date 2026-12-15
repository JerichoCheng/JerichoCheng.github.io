---
title: Research
description: Four research questions connecting perception, embodiment, contact and
  independently observed outcomes.
layout: dossier
locale: en
claim_ids:
- OCM-20261209-DEPTH
- PX-02
- G21-DATA-01
- G21-DATA-04
- G21-LEARN-01
- G21-LEARN-02
- G21-KIC-01
- G21-RESEARCH-01
- G21-RESEARCH-02
- G21-RESEARCH-03
- G21-CONTACT-01
- G21-GSH-01
- G21-OCM-01
- G21-REPLAY-PRESERVE
---

I define research questions around perception-guided manipulation, data fidelity and physical task outcomes. I implement the evaluation tools, design comparisons and analyze the recorded observations. Each study links to its versioned record. Each proposed method states the measurements needed for the next comparison.

## Perception-guided manipulation & Hybrid VLA {#perception-guided-grasping}

**Motivation and question.** Fixed poses leave a gap between a plan and a displaced object. When should semantic action selection yield to geometric or contact feedback?

**Hypothesis.** A VLA selecting task stages, combined with closed-loop local correction, could improve tolerance to target displacement. This remains a hypothesis.

**Evidence and results.** The [ROS 2 case]({{< relref "/projects/ros2-pick-place" >}}) documents a fixed-pose simulated sequence. The [PiPER X case]({{< relref "/projects/piper-x-manipulation" >}}) records supervised open-loop tray work and a failed seating retry. Offline SmolVLA training exists; its current policy-quality evaluation remains unresolved. No Hybrid VLA advantage has been measured.

**Proposed method and evaluation.** Compare pure VLA, conventional visual servoing and Hybrid VLA on the same task, observations, action limits and seeded perturbations. Freeze data/splits, compute budget and stopping rules. Score physical task outcome, terminal object translation (mm), orientation (degrees), contact failure, interventions and latency (ms), each with its trial denominator. Report the model and physical cohorts separately.

**Limitations and next gate.** The reference recording's coarse tidy-task label supplies no confirmed tray-insertion labels. First define target-domain labels and an observable success condition; then preregister paired simulation conditions. No hardware comparison is scheduled here.

**Related work.** [Chaumette & Hutchinson, *Visual Servo Control, Part I* (2006)](https://doi.org/10.1109/MRA.2006.250573) supplies feedback-control vocabulary. [Shukor et al., *SmolVLA* (2025), arXiv:2506.01844v1](https://arxiv.org/abs/2506.01844v1) is the model-family background; neither reference establishes a local replication result.

## Data, embodiment & reproducible replay {#replay-reproducibility}

**Motivation and question.** A matching state sequence can still conceal altered timing or embodiment. Which properties survive a dataset conversion and interface migration?

**Hypothesis.** Versioned mappings, input digests and deliberately changed controls could separate preserved information from an insensitive gate.

**Evidence and results.** The [dataset audit]({{< relref "/datasets" >}}) traces one 51-episode family and timing changes after filtering. Kinematic consistency work distinguishes historical reconstruction from independent physical calibration. The [original replay]({{< relref "/projects/offline-replay" >}}) preserves four classifications from one trial; it does not measure mutation sensitivity.

**Proposed method and evaluation.** Pair unchanged controls with one-field mutations and invalid schemas. Report schema acceptance, classification disagreement and timing differences separately. For policy evaluation, separate angular errors (rad) from gripper distance (m), hold out independent sessions and document task coverage.

**Limitations and next gate.** Physical arm identity, inter-arm extrinsics and independent pose references remain unresolved. [KIC report](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/edc4176776ff4c3157ef58f8489985477b1f7b45/KIC-G1.2-REPORT.md). Next: agree the embodiment map and unit-separated evaluation before interpreting transfer or Sim-to-Real quality.

**Related work.** [Chi et al., *Universal Manipulation Interface* (2024), arXiv:2402.10329v3](https://arxiv.org/abs/2402.10329v3) motivates explicit action representation and latency assumptions when connecting demonstrations to policies.

## Planning, execution & observed outcomes {#execution-boundaries}

**Motivation and question.** A command returned `COMPLETED` in a tray retry that did not seat. Which independent observation should establish task completion?

**Hypothesis.** Separating command admission, bus state and task observation could expose false completion and ambiguous outcomes.

**Evidence and results.** The [PiPER correction]({{< relref "/projects/piper-x-manipulation" >}}) separates failed seating from successful command completion. [Studio]({{< relref "/projects/studio" >}}) distinguishes a historical one-joint step from current trajectory-schema refusal. The [formal blind tray-evaluation record](https://github.com/JCHENG-Robotics/jcheng-research/blob/c17936ff2d7c9b88557eba94abd541a5ebb84fb0/experiments/20261207-piper-tray-acceptance/result.md) has zero scoreable trials; false-positive rate and recall cannot yet be estimated. The [retention study](https://github.com/JCHENG-Robotics/jcheng-research/blob/c17936ff2d7c9b88557eba94abd541a5ebb84fb0/experiments/20261207-pixel-code-policy/README.md) also lacks independent positive/negative labels and a paired retention replay.

**Proposed method and evaluation.** Hold intent fixed and inject delayed, stale or missing read-back in mocks, with timely controls. Later, independently label task observations under a frozen acceptance definition. Count false completion, timeout, rejection and unscoreable outcomes separately.

**Limitations and next gate.** Historical observations, synthetic checks and observation replay cannot fill an independent physical evaluation denominator. Next: define clock/provenance checks and blinded labels before evaluating the task gate.

**Related work.** [Chi et al., *Diffusion Policy* (2023; v5 revised 2024), arXiv:2303.04137v5](https://arxiv.org/abs/2303.04137v5) provides context for receding-horizon action generation; outcome verification is a separate question here.

## Contact-aware transport & seating {#contact-aware-manipulation}

**Motivation and question.** Reaching a tool pose need not align a held object. How do grasp offset, orientation and geometric clearance affect transport and seating?

**Hypothesis.** Object-centric feedback and a measured alignment budget could identify when to correct or stop before insertion.

**Evidence and results — simulation/offline.** A [paired MuJoCo study](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/edc4176776ff4c3157ef58f8489985477b1f7b45/docs/GSH-C5-SEATING-REVIEW.md) examines an added world-X orientation-feedback term under frozen model conditions. Its qualitative comparison is model-specific. A separate [compiled-geometry audit](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/edc4176776ff4c3157ef58f8489985477b1f7b45/docs/OCM-C5-GEOMETRY-BUDGET.md) found no positive alignment budget in eight endpoint frames from three scenes; insertion remained blocked in all thirteen source trials. These are correlated model observations, not thirteen hardware insertion attempts. The [earlier contact-model report](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/edc4176776ff4c3157ef58f8489985477b1f7b45/docs/DTC-CRM-C2-C5-CONTACT-EVIDENCE.md), section 10, requires affected historical measurements to be rerun after script corrections; those numbers are not reused here.

### A fixture reference for depth shifts {#fixture-depth}

A pose estimate can pass its checks while a one-pixel shift between depth and color makes the tray clearance look larger than it is. I rendered a separate static fixture in MuJoCo and used three fixed markers to check depth differences before estimating pose.

The [offline comparison](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/d050e1e5b023cff7efec913f6e9fb2fcbd78fd41/docs/OCM-C5-FIXTURE-DEPTH-CHECK.md) paired 40 simulated frames with 13 input conditions for 520 replays. In 13 cases the earlier estimator had overestimated clearance beyond its error bound. Eight came from a one-pixel shift to the right and five from a 1 mm depth increase. The fixture check caught all 13 and passed all 40 unperturbed frames. All five original simulation paths still stopped before insertion. Physical camera calibration and real insertion remain untested.

**Proposed method and evaluation.** Freeze engine/model versions, grasp offsets, friction/contact parameters and perturbation grids. Compare tool-centric and object-centric corrections with the same conditions. Record object pose error, slip/contact observations and explicit seating outcome; distinguish solver artifacts from observations.

**Limitations and next gate.** The two model studies use different versions and conditions; their outcomes cannot be pooled. Physical force, friction, object pose and fixture tolerance remain unverified. Next: reconcile model geometry and independent pose references before any separately approved physical study.

**Related work.** [Matthew T. Mason, *Mechanics of Robotic Manipulation* (MIT Press, 2001)](https://mitpress.mit.edu/9780262133968/mechanics-of-robotic-manipulation/) is background for reasoning about contact and manipulation mechanics.

## Roadmap by evidence gate {#roadmap}

1. **Data and definitions:** verify mappings, timing, target-domain labels and independent outcome criteria.
2. **Controlled simulation — planned:** freeze model/engine and paired perturbations; retain failures and rejected runs.
3. **Offline evaluation — planned:** unit-separated policy metrics, held-out sessions, mutation controls and reproducible reports.
4. **Hardware evaluation — planned:** specify the setup, independent observations and session-specific criteria.
5. **Research synthesis — after the evidence:** review uncertainty and prepare the research report.

[Public research workspace](https://github.com/JCHENG-Robotics/jcheng-research/blob/c17936ff2d7c9b88557eba94abd541a5ebb84fb0/README.md) · [System and engineering cases]({{< relref "/ecosystem" >}})



## Recorded replay analysis
[MuJoCo videos, outcome definitions and source-based figures / MuJoCo视频、判定口径与源数据图表](/en/evidence/recorded-replay/)
