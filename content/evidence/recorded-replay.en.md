---
title: Recorded MuJoCo replay analysis
date: 2026-12-08
claim_ids:
- G211-MEDIA-MUJOCO-EP08-PLACED
- G211-MEDIA-MUJOCO-EP00-NOT-PLACED
- G211-MEDIA-MUJOCO-SUCCESS-FAILURE-REVIEW
- G211-MEDIA-REPLAY-COVERAGE
- G211-MEDIA-JOINT-RMS
- G211-MEDIA-RELEASE-POINTS
- G211-MEDIA-SUCCESS-FAILURE-TRAJECTORIES
description: 'Recorded MuJoCo replay: complete video outcomes, joint error, release
  locations and model-box paths.'
---

See also [PiPER X tray and fixture simulations](/en/evidence/tray-replays/). The historical replays below use a different model and criteria.

Analysis of existing recorded qpos simulation playback. Placed requires all conditions at the final recorded frame: neither finger contacts the box, its centre is within model inner bounds, and tilt <15 degrees. Picked requires double-finger contact and bottom lift >3 cm. Dropped means centre Z <0.30 m. These flags are not exclusive.
## Complete recorded episodes

{{< evidence-media "mujoco-ep08-placed" >}}
{{< evidence-media "mujoco-ep00-not-placed" >}}
{{< evidence-media "mujoco-success-failure-review" >}}
## Coverage and outcomes

{{< evidence-media "replay-coverage" >}}
## Joint tracking error

{{< evidence-media "joint-rms" >}}
## Reconstructed release locations

{{< evidence-media "release-points" >}}
## Recorded box trajectories

{{< evidence-media "success-failure-trajectories" >}}
## Separate policy-evaluation baseline
96 evaluation rows (48 distinct home episodes, two repeats each),recorded observation input(real_v1):reached 0, picked 0, placed 0. The input label does not mean physical execution. Different protocol; no causal performance comparison with demonstration replay.
