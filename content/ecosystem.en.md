---
title: JCHENG Robotics
subject: Flagship project
description: A manipulation system with explicit contracts, one execution boundary, and separate tooling for recorded evidence.
layout: ecosystem
locale: en
claim_ids: [G21-ECO-01, PX-01, PX-02, PX-08, G21-STU-01, G21-STU-04, G21-STU-05, G21-STU-08, G21-MOB-01, G21-MEDIA-01, G21-DATA-01]
media_ids: [armpi-first-grasp]
dataset_ids: [piper-reference]
---
<div class="ecosystem-overview">
<div class="ecosystem-question">

## The engineering question

Can each part of a robotics system evolve while a trial still has a traceable configuration, execution path, and result? JCHENG Robotics separates interface definitions, execution, operator tooling, and evaluation. I authored the [PR finalizing the Baseline 1 freeze record](https://github.com/JCHENG-Robotics/.github/pull/40), which documents the scope of the offline integration baseline.

</div>
<div class="ecosystem-architecture">

## Architecture

{{< ecosystem-flow >}}

</div>
</div>

<div class="ecosystem-modules">

<div class="ecosystem-module">

### Studio {#studio}

**Role and I/O.** The operator console reads state and diagnostics from the System gateway and can submit operator intent through that API. It records operator sessions and presents device workspaces.

**Validation.** The public Studio snapshot describes mock validation and a real read-only gateway check. The same snapshot records contract-related restrictions on replay execution. [Pinned Studio source and scope](https://github.com/JCHENG-Robotics/jcheng-studio/tree/217f89cfbbb54d23b614b93d3ae3db3ba5dbe83c).

</div>

<div class="ecosystem-module">

### System and interface contracts {#system}

**Role and I/O.** Common interface schemas define requests and state. System accepts intent, applies lease and safety checks, and arbitrates execution. The hardware bridge publishes accepted motion and returns read-back. This is a description of the upstream architecture.

**Validation.** The freeze record confirms one offline integration baseline. The organization profile documents separate, platform-specific hardware evidence and the limits of those records. [Pinned architecture and evidence](https://github.com/JCHENG-Robotics/.github/blob/3761e40c231d8fa9fe2982837aea7842e7ec69d9/profile/README.md#ecosystem-architecture).

</div>

<div class="ecosystem-module">

### Benchmark {#benchmark}

**Role and I/O.** The harness consumes a declared suite and JSONL recordings. It outputs a report with its data provenance, metrics, thresholds, and scope.

**Validation.** A recorded-data gate checked classification preservation on one trial. [Pinned harness and restrictions](https://github.com/JCHENG-Robotics/jcheng-benchmark/tree/d671a9122fe44fca5ac318cdba86a86c28b1ff33) · [Case and record]({{< relref "/projects/offline-replay" >}}).

</div>

</div>

## Evidence boundaries

Offline integration establishes a recorded combination of modules. Simulation and hardware results apply to the named setup and trial. See the [organization's dated status snapshot](https://github.com/JCHENG-Robotics/.github/blob/3761e40c231d8fa9fe2982837aea7842e7ec69d9/profile/README.md#current-status) for deployment readiness and platform-specific limits.

[Browse JCHENG Robotics source repositories](https://github.com/JCHENG-Robotics).

## An end-to-end replay

A recorded tray/frame proxy supplies classifications to the scenario → application → skill → replay chain. The benchmark compares the resulting classifications against the input under a fixed suite. Its report records four matching samples from one trial. Invalid input units or schema fields are checked at the harness boundary; the result of this particular rerun is documented in the [replay case]({{< relref "/projects/offline-replay" >}}).

This architecture separates command authority from file-based evaluation. A mismatched contract can restrict execution, as the Studio snapshot records. The available evidence supports those interfaces and this one replay result. A controlled comparison of latency, physical task success or safety improvement remains an open experiment.

## Repository guide

- **Interfaces and execution.** [Contracts](https://github.com/JCHENG-Robotics/jcheng-interfaces) and [System](https://github.com/JCHENG-Robotics/jcheng-system).
- **Operator tooling.** [Studio](https://github.com/JCHENG-Robotics/jcheng-studio).
- **Recorded evidence.** [Benchmark](https://github.com/JCHENG-Robotics/jcheng-benchmark) and its pinned report in the case above.

## Platform evidence, by scope {#platforms}

Verified snapshot: **8 December 2026**. Each entry names the strongest relevant record and the remaining task boundary.

- **PiPER X · CAN/System gateway · supervised hardware execution.** One historical tray seating observation, a later failed retry and coordinate/outcome corrections. [PiPER X case]({{< relref "/projects/piper-x-manipulation" >}}).
- **Studio · System HTTP/WebSocket · implementation and one supervised joint step.** Current trajectory replay is refused by its pinned schema before lease writes. [Studio case]({{< relref "/projects/studio" >}}).
- **Mobile · Orin/Jazzy · stationary bring-up and planner-only record.** The record does not establish navigation in motion. [Pinned static report](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/b9e9a4941012ea1379f7bdd5f07bd90c101af0c9/evidence/20261203_orin_static/README.md).
- **PiPER teleoperation · bounded intent · mock/simulation.** The example does not establish hardware teleoperation. [Pinned scope](https://github.com/JCHENG-Robotics/jcheng-teleop/blob/904d11b3bbaa1d65627248314677c26b67cdd473/README.md).
- **ArmPi · historical manipulation baseline · frozen platform.** The licensed photograph below illustrates the historical setup; detailed quantitative baseline claims are not expanded in this update.

## Data and research path {#data-research}

Perception proposes observed poses; device declarations and scenarios describe the setup/task. Teleop and Studio propose operator intent. System remains the runtime authority. Learning consumes recordings, while simulation and Benchmark evaluate bounded configurations. Research organizes hypotheses; Ops records engineering activity. Their repository presence does not establish an end-to-end hardware deployment. [Pinned module responsibilities](https://github.com/JCHENG-Robotics/.github/blob/3761e40c231d8fa9fe2982837aea7842e7ec69d9/profile/README.md#ecosystem-architecture).

The public learning record supports a [metadata-only dataset dossier]({{< relref "/datasets" >}}). It separates original recording, retained frames and offline training. The [research agenda]({{< relref "/research" >}}) connects that evidence to perception, embodiment, contact and outcome verification.

## Selected milestones {#milestones}

Dates below belong to the named record, tag or merge. They do not retroactively validate a newer software combination.

{{< milestones >}}

## Historical platform: ArmPi

{{< evidence-media "armpi-first-grasp" >}}
