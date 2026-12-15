---
id: studio
title: JCHENG Studio operator console
description: Operating a robot arm and hand in Studio, reviewing two camera feeds and checking device feedback.
summary: I built the Studio workspaces for devices, capture and review and tested coordinated PiPER X and DexHand021 S motion on one bench.
status: in-development
validation_modes:
- offline
- hardware
evidence_modes:
- implementation
- offline
- hardware-readonly
- hardware-execution
role: Creator and developer · operator console and runtime interface
featured: false
weight: 6
period: November–December 2026
last_verified: '2026-12-15'
locale: en
problem: How can an operator compare arm and hand targets with device feedback and camera recordings?
approach: A local arm and hand service and a shared workspace for devices, capture and review.
result: The arm and hand moved together on one bench. A separate read-only check loaded both camera previews.
evidence_level: real-robot execution
claim_ids:
- STUDIO-20261214-BENCH
- STUDIO-20261215-FEEDBACK
- STUDIO-20261213-REVIEW
- G21-STU-01
- G21-STU-02
- G21-STU-03
- G21-STU-04
- G21-STU-05
- G21-STU-06
- G21-STU-07
- G21-STU-08
- STUDIO-20261211-OVERVIEW
- STUDIO-20261211-DEVICES
- STUDIO-20261211-CONTROL
- STUDIO-20261211-CAPTURE
- STUDIO-20261211-TRAJECTORY
- STUDIO-20261211-DIAGNOSTICS
public_evidence:
- title: Scope of the arm and hand bench test
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/7548836d6d36b6685ae9b99ba11daf8d410410bd/README.md#piper-x-and-dexhand-bench-evidence-2026-12-14
  kind: hardware-record
  pinned_ref: 7548836d6d36b6685ae9b99ba11daf8d410410bd
  scope: The 14 December bench record and the status of integration with the system that controls motion authority.
- title: LAN workbench
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/f463704578485779e91a0fb7b041d8070e1ab3ac/docs/LAN_WORKBENCH.md
  kind: implementation
  pinned_ref: f463704578485779e91a0fb7b041d8070e1ab3ac
  scope: Device, capture and remote review interfaces and read-only checks.
- title: Restoring hand feedback
  url: https://github.com/JCHENG-Robotics/jcheng-studio/pull/71
  kind: implementation
  pinned_ref: bd16c7c4c4030cbc6ccfa775bd3718706e3f2e86
  scope: Manual recovery on the bench and offline tests of automatic recovery.
- title: Console source and status
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/README.md
  kind: source
  pinned_ref: 4313f7b35a4f9db631c623b8c38c6319324ca29a
  scope: Workspace, diagnostics, connections and replay as of 8 December.
- title: Operator sessions
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/SESSIONS.md
  kind: method
  pinned_ref: 4313f7b35a4f9db631c623b8c38c6319324ca29a
  scope: Action/result provenance and local record handling.
- title: Historical supervised step
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/evidence/20261201_piper_m4/README.md
  kind: hardware-record
  pinned_ref: 4313f7b35a4f9db631c623b8c38c6319324ca29a
  scope: One joint step in one supervised session, not task evaluation.
- title: Replay admission decision
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/operations/ST-23-CONTRACT-DECISION.md
  kind: limitation
  pinned_ref: 4313f7b35a4f9db631c623b8c38c6319324ca29a
  scope: Current production command shape is refused by the pinned schema.
- title: Console hardening changes
  url: https://github.com/JCHENG-Robotics/jcheng-studio/pull/53
  kind: implementation
  pinned_ref: 217f89cfbbb54d23b614b93d3ae3db3ba5dbe83c
  scope: Schema-before-lease and corresponding implementation/tests.
- title: Local KIC diagnostics changes
  url: https://github.com/JCHENG-Robotics/jcheng-studio/pull/54
  kind: implementation
  pinned_ref: 4313f7b35a4f9db631c623b8c38c6319324ca29a
  scope: Local file viewer, PiPER integration, tests and documentation.
limitations:
- Current trajectory schema mismatch
- Arm and hand motion tested on one bench
- AR5 workspace planned
related:
- /ecosystem
- /projects/piper-x-manipulation
- /research
---
## Overview {#overview}

I designed and built JCHENG Studio, a device-first operator console for workspaces, sessions and robot state. For the standard gateway path, I defined how Studio submits requests to System for execution. Studio combines gateway feedback with local diagnostic records in the active device context.

## Moving PiPER X and DexHand021 S together {#arm-hand}

I built a local workstation service for Studio and separated live joint feedback from the controls for setting targets. Both views share a session so the operator can compare the requested arm and finger positions with their measured values.

In the [14 December bench test](https://github.com/JCHENG-Robotics/jcheng-studio/pull/69), the six-axis arm and hand reached their targets together. Consecutive moves worked without reconnecting. The test covered one bench and did not measure grasp success. The service runs separately. Its integration with the system that governs motion remains under review.

After a hand restart, the angle readings could go silent. I added [recovery logic](https://github.com/JCHENG-Robotics/jcheng-studio/pull/71) that requests feedback again while the device is idle. Manual recovery restored the readings on the bench. The automatic path was tested offline.

## Capture and two-camera review {#capture-review}

I connected the device catalog, capture and review pages in one browser workspace on the lab network. The [13 December read-only check](https://github.com/JCHENG-Robotics/jcheng-studio/pull/66) retrieved status from four capture endpoints and loaded both camera previews for an existing Thor batch. The [offline review workflow]({{< relref "/datasets#batch-review" >}}) covers sampling, review and export.

## Software in view {#software}
{{< evidence-media "studio-current-overview" >}}

## Problem and motivation {#problem}
Operators need to distinguish requested motion, measured state and the context of a recorded session. A device switch or replay should not leave an old command or stale diagnostic looking current. Studio organizes those concerns around a device workspace rather than a collection of unrelated tools.

## System and method {#method}
- **Device workspaces:** a catalog and picker select the active workspace and its state/diagnostic context. An AR5 surface remains planned.
- **Operator sessions:** action requests and responses are stored with software, contract and calibration provenance, then sealed for later inspection.
- **Standard gateway path.** Operator requests pass through System, its lease and command checks, then the hardware bridge and independent read-back.
- **Offline diagnostics:** a selected KIC JSON file is parsed and checked locally. Its reference/model scope and blockers remain visible; the viewer requires physical calibration to remain `NO`.

{{< case-flow "studio" >}}

The local-file branch does not require a device connection. A session log records what the console requested and received; it is distinct from the System record of executed motion.

## My contribution {#contribution}

I built the workspace and session model, integrated state and operator requests with the System gateway, hardened schema checks before lease requests, and implemented the local KIC diagnostic viewer. Mock replay, read-only gateway observation and the historical single-joint step are documented with their separate scopes. [Replay admission](https://github.com/JCHENG-Robotics/jcheng-studio/pull/53) · [Local diagnostics](https://github.com/JCHENG-Robotics/jcheng-studio/pull/54).

## Evidence and results {#results}
{{< evidence-table "Evidence table 1" >}}

| Capability or record | Evidence mode | Observed scope |
| --- | --- | --- |
| Device workspaces and session provenance | Implementation and mock checks | Active-device context, requested/measured values and sealed operator records |
| Historical PiPER step, 1 Dec 2026 | Supervised hardware execution | One joint1 step, +0.03 rad over 3.0 s, bus-confirmed COMPLETED; one session |
| Current trajectory replay admission | Implementation and offline checks | Invalid production command shape is refused before lease writes |
| Local KIC viewer, 8 Dec 2026 | Implementation and browser mock checks | Selected diagnostic JSON without gateway; scope/blockers preserved; no physical calibration claim |

{{< /evidence-table >}}

The historical step used the software and contract versions identified in its report. It is not evidence that today's trajectory builder passes its schema, or that a manipulation task succeeds.

## Workflow screens
{{< evidence-gallery >}}
{{< evidence-media "studio-current-devices" >}}
{{< evidence-media "studio-current-control" >}}
{{< evidence-media "studio-current-capture" >}}
{{< evidence-media "studio-current-trajectory" >}}
{{< evidence-media "studio-current-diagnostics" >}}
{{< /evidence-gallery >}}

## Failure cases and limitations {#limitations}
{{< evidence-table "Evidence table 2" >}}

| Observed issue | Handling and remaining work |
| --- | --- |
| Older one-click replay descriptions no longer match the current command shape | The current pinned schema refuses trajectory replay; ST-23 records unresolved reconciliation choices |
| A replacement diagnostic could be mistaken for the previous report | The local viewer clears prior report state before accepting a new file |
| Legacy motion endpoints could imply a parallel execution path | They were retired with permanent 410 responses; internal mock operations stay explicitly simulated |

{{< /evidence-table >}}

The 1 December joint step and the 14 December arm and hand test used different execution paths. Neither establishes production trajectory replay. The screenshots show the 11 December Mock environment.

## Next steps {#next-steps}
Resolve the command-shape decision against the canonical schema, then rerun the complete adapter/mock path before separately authorized hardware evaluation. Extend diagnostic examples only with approved, sanitized files and explicit model/physical scope.
