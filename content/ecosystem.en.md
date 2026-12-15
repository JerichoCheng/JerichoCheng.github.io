---
title: JCHENG Robotics
subject: Creator and architect
description: Created and architected by Jericho Cheng, JCHENG Robotics connects operator tooling, controlled execution and recorded-data evaluation.
layout: ecosystem
locale: en
claim_ids: [G21-ECO-01, PX-01, PX-02, PX-08, G21-STU-01, G21-STU-04, G21-STU-05, G21-STU-08, G21-MOB-01, G21-MEDIA-01, G21-DATA-01, STUDIO-20261213-REVIEW, STUDIO-20261214-BENCH, DATA-20261210-QC, OCM-20261209-DEPTH]
media_ids: [armpi-first-grasp]
dataset_ids: [piper-reference]
---
<div class="ecosystem-overview">
<div class="ecosystem-question">

## The engineering question

I created JCHENG Robotics and designed its overall architecture. I defined what each repository owns, how requests and observations cross interfaces, and how a result is traced back to a versioned trial. On the standard gateway path, System controls motion and the console submits requests. The [Baseline 1 freeze](https://github.com/JCHENG-Robotics/.github/pull/40) records the specific offline integration that those interfaces supported.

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

**Recent work.** The [LAN workbench]({{< relref "/projects/studio#capture-review" >}}) connects devices, capture and review. A [separate workstation]({{< relref "/projects/studio#arm-hand" >}}) moved the PiPER X arm and DexHand021 S together on one bench. Integration with the common motion controls remains under review.

</div>

<div class="ecosystem-module">

### System and interface contracts {#system}

**Role and I/O.** Common interface schemas define requests and state. System accepts intent, applies lease and safety checks, and arbitrates execution. The hardware bridge publishes accepted motion and returns read-back.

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

- **Interfaces, devices and execution**. Defines data shapes and device facts, then admits and executes motion under the runtime’s authority. [Interfaces](https://github.com/JCHENG-Robotics/jcheng-interfaces) · [Devices](https://github.com/JCHENG-Robotics/jcheng-devices) · [System](https://github.com/JCHENG-Robotics/jcheng-system)
- **Perception and operator tools**. Produces observations and bounded intent, and provides session and diagnostic context to the operator. [Perception](https://github.com/JCHENG-Robotics/jcheng-perception) · [Studio](https://github.com/JCHENG-Robotics/jcheng-studio) · [Teleop](https://github.com/JCHENG-Robotics/jcheng-teleop) · [Mobile](https://github.com/JCHENG-Robotics/jcheng-mobile)
- **Task and skill integration**. Defines task requirements, composes application steps and binds skills to device capabilities. [Scenarios](https://github.com/JCHENG-Robotics/jcheng-scenarios) · [Applications](https://github.com/JCHENG-Robotics/jcheng-applications) · [Skills](https://github.com/JCHENG-Robotics/jcheng-skills)
- **Models, data and replay**. Develops manipulation methods, builds model and data tools, and evaluates outcomes with recorded inputs. [Manipulation](https://github.com/JCHENG-Robotics/jcheng-manipulation) · [Simulation](https://github.com/JCHENG-Robotics/jcheng-simulation) · [Learning](https://github.com/JCHENG-Robotics/jcheng-learning) · [Benchmark](https://github.com/JCHENG-Robotics/jcheng-benchmark) · [Research](https://github.com/JCHENG-Robotics/jcheng-research)
- **Cross-repository integration**. Tracks compatibility, version boundaries and the recorded coverage of integration checks. [Ops](https://github.com/JCHENG-Robotics/jcheng-ops) · [Organization architecture](https://github.com/JCHENG-Robotics/.github)

## Platform evidence, by scope {#platforms}

Updated **15 December 2026**. Each test applies to the setup described in its linked record.

- **PiPER X · CAN/System gateway · supervised hardware execution.** One historical tray seating observation, a later failed retry and coordinate/outcome corrections. [PiPER X case]({{< relref "/projects/piper-x-manipulation" >}}).
- **Studio and PiPER X.** The 1 December joint step used the System gateway. The 14 December arm and hand test used a separate local workstation. The command schema still restricts trajectory replay through the standard gateway. [Studio case]({{< relref "/projects/studio" >}}).
- **Mobile · Orin/Jazzy · stationary bring-up and planner-only record.** The record does not establish navigation in motion. [Pinned static report](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/b9e9a4941012ea1379f7bdd5f07bd90c101af0c9/evidence/20261203_orin_static/README.md).
- **PiPER teleoperation · bounded intent · mock/simulation.** The example does not establish hardware teleoperation. [Pinned scope](https://github.com/JCHENG-Robotics/jcheng-teleop/blob/904d11b3bbaa1d65627248314677c26b67cdd473/README.md).
- **ArmPi · historical manipulation baseline · frozen platform.** The photograph below records the historical setup and links to its display terms.

## Data and research path {#data-research}

Perception proposes observed poses; device declarations and scenarios describe the setup/task. Teleop and Studio propose operator intent. System remains the runtime authority. Learning consumes recordings, while simulation and Benchmark evaluate bounded configurations. Research organizes hypotheses; Ops records engineering activity. Their repository presence does not establish an end-to-end hardware deployment. [Pinned module responsibilities](https://github.com/JCHENG-Robotics/.github/blob/3761e40c231d8fa9fe2982837aea7842e7ec69d9/profile/README.md#ecosystem-architecture).

The [dataset review tool]({{< relref "/datasets#batch-review" >}}) samples episodes and exports those that pass review. The [depth study]({{< relref "/research#fixture-depth" >}}) tests how sensor errors affect estimated insertion clearance in simulation.

## Selected milestones {#milestones}

Dates below belong to the named record, tag or merge. They do not retroactively validate a newer software combination.

{{< milestones >}}

## Historical platform: ArmPi

{{< evidence-media "armpi-first-grasp" >}}
