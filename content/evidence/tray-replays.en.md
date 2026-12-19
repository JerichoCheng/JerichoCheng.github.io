---
subject: MuJoCo · PiPER X
title: Tray handling in simulation
description: Follow the tray from first contact to release. Compare a secure grasp, slip and a corner caught on the rim.
layout: dossier
evidence_modes:
- simulation
claim_ids:
- TRAY-SIM-CYCLE
- TRAY-SIM-TOUCH
- TRAY-SIM-DOCK
- TRAY-SIM-RIM
- TRAY-SIM-PARALLEL
media_ids:
- tray-cycle
- tray-touch
- tray-dock
- tray-rim
- tray-parallel
date: 2026-12-19
---

These are **MuJoCo simulations**. The first four films use a DexHand 021S model. The fifth uses parallel jaws. These examples cannot establish a hardware success rate.

## Full sequence · From grasp to release {#cycle}

{{< evidence-media "tray-cycle" >}}

The pickup pose is specified in advance. After transport, the controller estimates the tray and fixture poses in the same simulated camera image. This run includes camera, tactile and finger drive errors.

## How far does the tray slip? {#touch}

{{< evidence-media "tray-touch" >}}

All three hands receive the same commands. From lift onset to the end of the hold, the tray moves down by 0.13 mm relative to the palm on the left and 3.12 mm in the middle. On the right the hand rises without the tray.

## The last few millimetres · Two alignment methods {#dock}

{{< evidence-media "tray-dock" >}}

On the left a corner catches and the hand keeps its grip. On the right the controller checks the gap and adjusts the tray position before release. The comparison ends at release. The first film shows a complete withdrawal.

## Why does the hand keep its grip? {#rim}

{{< evidence-media "tray-rim" >}}

This run adds a displacement estimated from image edges. Rim loading triggers a stop before the tray reaches the bottom. The controller withholds the release command.

## Parallel jaws · Lift and alignment in the air {#parallel}

{{< evidence-media "tray-parallel" >}}

This model uses parallel jaws with modified pads. It approaches, grips, lifts, transports and corrects the tray position in the air. The run ends before lowering or release.

## Reading the films {#method}

The teal tray, light grey rim and partly transparent fingertips make contact easier to see. The model assumes known edge correspondences. Some perturbations come from camera measurements. All frames are rendered.

[PiPER X project and hardware observations](/en/projects/piper-x-manipulation/)
