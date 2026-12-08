---
title: Research
description: Questions about grasping, repeatable evaluation, and the boundary between planning and execution.
layout: dossier
---
## From fixed poses to perception-guided grasping

**Question.** How much position and orientation error can a grasp tolerate before the planner or gripper needs another observation?

**Hypothesis to test.** Re-observing near the target could improve recovery when calibration or placement differs from the nominal pose. Whether it does depends on perception noise, the object, and the correction policy.

**Evidence and next step.** The [ROS 2 case]({{< relref "/projects/ros2-pick-place" >}}) documents a fixed-pose simulation. A next comparison would vary pose error in simulation, keep the scene and motion limits fixed, and record planning, contact, and placement separately.

## Replay and reproducibility

**Question.** Which information survives the path from a recorded trial to a downstream skill result?

**Hypothesis to test.** Versioned interfaces and pinned input records make changes in interpretation easier to locate across module boundaries.

**Evidence and next step.** The [offline replay case]({{< relref "/projects/offline-replay" >}}) checks one classification outcome. Future checks could vary the scenario and recording source and include known disagreements to test the sensitivity of the gate.

## Planning and execution boundaries

**Question.** If a plan is accepted, what observation establishes that it was executed as intended?

**Method.** Treat intent, approval, execution, and read-back as distinct steps. The [ecosystem page]({{< relref "/ecosystem" >}}) maps that distinction to the documented architecture. Experiments with physical outcomes would need a named platform, independent observations, and recorded trial conditions.
