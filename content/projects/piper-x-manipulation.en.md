---
id: piper-x-manipulation
title: PiPER X tray manipulation
description: Connecting cell-frame targets, supervised motion and physical task outcomes.
summary: I built the cell-frame transport and execution path. The tray records show one supervised seating observation and a later unseated retry.
status: in-development
validation_modes:
- hardware
- simulation
- offline
evidence_modes:
- simulation
- hardware-execution
- implementation
role: Creator and developer · transport and execution integration
featured: false
weight: 5
period: December 2026
last_verified: '2026-12-19'
locale: en
problem: Connect commanded motion with the tray’s physical seating outcome.
approach: Correct frame mapping and record motion/task outcomes separately.
result: One supervised seating observation, a failed retry and specific engineering
  corrections.
evidence_level: real-robot execution
claim_ids:
- PX-01
- PX-02
- PX-03
- PX-04
- PX-05
- PX-07
- G211-MEDIA-AFTER_LIFT
- G211-MEDIA-AFTER_PLACE
- G211-MEDIA-AFTER_PLACE_OVERLAY
- TRAY-SIM-DOCK
media_ids:
- after_lift
- after_place
- after_place_overlay
- tray-dock
public_evidence:
- title: Supervised tray record
  url: https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/deploy/piper-cell/evidence/20261201_pick_place/README.md
  kind: hardware-record
  pinned_ref: e5f1fffa5aa7fb85465fc0aadd177f9744ccded5
  scope: One supervised tray session with operator-supplied targets.
- title: Corrected tray retry
  url: https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/deploy/piper-cell/evidence/20261201_tray_retry_pick_place/README.md
  kind: failure-record
  pinned_ref: e5f1fffa5aa7fb85465fc0aadd177f9744ccded5
  scope: Final operator-confirmed failure supersedes the earlier image interpretation.
- title: Transport transform correction
  url: https://github.com/JCHENG-Robotics/jcheng-system/pull/75
  kind: implementation
  pinned_ref: 3a23816a49d8852740d7be1b80fbca63cd69709b
  scope: Actual mapping and regression change, not a new accuracy result.
- title: Outcome propagation correction
  url: https://github.com/JCHENG-Robotics/jcheng-system/pull/88
  kind: implementation
  pinned_ref: 5aff9ce38d62eedb49bcddcedea8d835ad31cc06
  scope: Non-COMPLETED stage handling; offline checks only.
limitations:
- Operator-supplied targets
- Separate sessions, no pooled rate
- No repeatable seating result
related:
- /ecosystem
- /research
---
## Overview {#overview}

I built the PiPER X transport path that converts cell-frame targets and dispatches them through System’s supervised execution interface. I corrected the inverse mapping and made the calling stage propagate a non-completed motion. The result record distinguishes an early supervised seating observation from a later unseated retry.

## Problem and motivation {#problem}
A motion can reach its commanded endpoint while the object remains misaligned. The tray task exposed two different questions: whether the target was expressed in the correct frame, and whether the reported motion outcome matched the physical task.

## System and method {#method}
The setup used a PiPER X, a 128 × 86 mm tray and a printed receiving frame. Targets came from an operator-supplied top-camera pose and known geometry. The historical sequence used open-loop placement, without a final visual correction.

{{< case-flow "piper-x-manipulation" >}}

The transport correction maps cell-frame targets into base coordinates using the inverse of the stored `T_cell_base` transform. A separate change makes a non-`COMPLETED` motion result fail its stage. Physical seating still needs its own observation after the command.

## My contribution {#contribution}

I integrated cell targets with the runtime and separated an accepted command, an executed motion and the tray’s observed position. The inverse-transform correction addresses the direction of the cell-to-base conversion. The stage-result check preserves a failed or interrupted motion in the outer task report. [Transform change](https://github.com/JCHENG-Robotics/jcheng-system/pull/75) · [Stage-result change](https://github.com/JCHENG-Robotics/jcheng-system/pull/88).

## Evidence and results {#results}
The records below are separate sessions and checks; they do not form a pooled success rate.

{{< evidence-table "Evidence table 1" >}}

| Record | Mode and conditions | Observed result | Sample scope |
| --- | --- | --- | --- |
| Initial tray task, 1 Dec 2026 | Supervised hardware; fixed tray/frame; operator-supplied pose | Grasp, transport, seating and release documented qualitatively | One trial |
| Later tray retry, 1 Dec 2026 | Supervised hardware; open-loop placement | Pick/lift completed; final tray not seated or aligned despite `COMPLETED` placement commands | One multi-attempt session; attempt denominator not established |
| Transport correction | Code and offline regression | Reversed target-transform direction corrected | No new hardware accuracy experiment |
| Outcome correction | Code and offline regression | Non-`COMPLETED` motions propagate as stage failures | No new hardware task run |

{{< /evidence-table >}}

An earlier repeated-hover record was subsequently corrected because its planned target transform was reversed. Agreement between bus-readback forward kinematics and an incorrect planned goal is not absolute localization accuracy; the small error figure is not used here.

## Failure cases and limitations {#limitations}
The retry's final image was initially misread. The amended top-level failure status and operator confirmation take precedence over stale seated wording lower in that source. Command completion and task completion therefore remain separate outcomes.

The records do not establish repeatable seating, grasp-force/slip measurements or a unique cause for the physical misalignment. The tray/frame task is distinct from vial-to-rack reagent transfer and does not demonstrate dual-arm handover.

## Next steps {#next-steps}
Before another physical evaluation, independently measure the cell/frame transform, define seating and retained-state criteria, and retain both command and task outcomes for every attempt. A proposed comparison can then test fixed-pose placement against final visual correction under matched perturbations.

## Alignment in MuJoCo {#tray-replay}

This separate DexHand 021S simulation follows the lower corner of the tray. Watch the left fingers after contact with the rim, then compare the descent on the right. The hardware observations above are reported separately.

{{< evidence-media "tray-dock" >}}

[See all five simulations, including slip, rim contact and parallel jaws →](/en/evidence/tray-replays/)

## Historical stills
Initial supervised trial only. These are cropped stills; later failed retries remain described above.
{{< evidence-media "after_lift" >}}
{{< evidence-media "after_place" >}}
{{< evidence-media "after_place_overlay" >}}

[Recorded camera episode / 历史相机片段](/en/evidence/piper-recordings/) · [Recorded simulation replay / 历史仿真回放](/en/evidence/recorded-replay/)
