---
id: tw-042
translationKey: tw-042
title: English Translation and Technical Errata for the Historical ROS 2 Article
summary: Full review translation of the original Chinese account. A dated technical
  appendix identifies what the checked-in example confirms and where historical details
  still need owner verification.
locale: en
article_type: retrospective
topics:
- systems
slug: historical-ros2-translation
claim_ids:
- TW-042.c01
- TW-042.c02
- TW-042.c03
- TW-042.c04
evidence_modes:
- implementation
- simulation
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-001
- tw-005
related_project_ids:
- ros2-pick-place
related_research_anchors: []
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-042
publication_status: approved
author: Jericho Cheng
---
*Translator’s note. This is a review translation of the author’s article dated 15 September 2026. The first person below belongs to the historical article. Its abstract describes the author as the sole developer. That credit remains author-reported and awaits the Owner’s confirmation for this translation. The dated appendix records proposed technical clarifications.*

## Abstract {#scope}

This eight-week self-directed project took me from no C++ experience to a simulated industrial-arm pick-and-place demonstration with a Franka Panda in ROS 2 Jazzy and MoveIt2. I focus on three debugging problems. A Gazebo plugin disappeared without a warning, a robot model provoked a crash I attributed to a KDL assertion, and integration errors surfaced one by one after the tutorial’s demo robot changed in my checkout. I also explain the project's limits. Code and demo are linked below.

## 1. Background and goals {#background}

I was an undergraduate in computer science at the University of Western Australia. I had used Python and C before, but had no C++ experience when I started. I set myself eight weeks to learn enough C++ and ROS 2 to put together a simplified simulation of an industrial arm performing a grasp.

I chose industrial arms partly because our student club had access to a Universal Robots collaborative arm in the UR3e/UR5e family, leaving open the prospect of a later deployment. I also wanted a portfolio project showing the work of learning a language and a framework together. The deadline made the boundary clear. I wanted a complete demonstration chain. I chose the available Panda model so that I could spend my time on communication, coordinate transforms and motion planning instead of drawing a new industrial-arm URDF.

## 2. Architecture and decisions {#architecture}

The project ran on WSL2 with Ubuntu 24.04 and ROS 2 Jazzy. It used C++, colcon and ament_cmake, rclcpp and rclcpp_action, tf2, URDF/XACRO, Gazebo Harmonic with the ros_gz_sim ecosystem, and MoveIt2.

I split the initial code into arm_basics for application nodes, arm_description for URDF/XACRO assets without C++ code, and arm_interfaces for a custom action contract. That let descriptions evolve without recompiling application logic and let packages that consumed the contract handle interface changes on their own.

In week seven I built MoveIt2 from source in its own ws_moveit underlay and kept my code in the ros2_ws overlay inside the repository. MoveIt2 builds were large and changed on a different schedule. The underlay made it easier to manage source versions. It also contributed to an integration failure in week eight.

In week six I wrote a simplified simple_arm XACRO to check the ros2_control integration. When I reached MoveIt2, I used the supplied Panda configuration. Tuning a new robot's SRDF, collision bodies and kinematics solver would have taken time away from learning MoveIt2. I could still revisit UR-family models later. The Harmonic choice mostly followed what was installed. The classic gazebo_ros packages were absent, and I encountered several differences between the Classic APIs and the Harmonic ros_gz_sim and gz_ros2_control APIs.

## 3. Three debugging problems {#diagnosis}

### A plugin disappeared before the controller manager started {#gazebo-plugin}

The URDF/XACRO model displayed correctly in RViz2, but after it was spawned into Gazebo, `ros2 control list_controllers` returned an error or nothing. The Gazebo terminal offered no warning. Checking XML grammar, links and joints, the install and the spawn options did not reveal the problem. In the configuration I had written, the plugin appeared directly under robot. The URDF-to-SDF result silently omitted it.

I ran `gz sdf -p <expanded.urdf>` to inspect the expanded SDF and looked for `<plugin>` before the closing `</model>` element. I then reduced the description to a minimal case and added pieces back. The plugin survived when I nested `<plugin>` inside `<gazebo>`. After that change, the arm controller and joint-state broadcaster appeared active and a FollowJointTrajectory goal reached its commanded joint angles in the simulation.

### A missing joint broke the robot description tree {#kinematic-tree}

After a URDF edit, the display launch exited with status −6, SIGABRT. The terminal did not show a ROS-style diagnostic. XML validation and checks of the launch file path were both inconclusive. I eventually traced the failure to the tree built from the robot description. A missing joint left an unconnected link, which created an extra root. The original article attributes the abort to a KDL assertion during tree construction.

Rather than checking tag syntax again, I checked the parent/child relationships. Three intended chain links had only one of their two required connecting joints. Adding the joint restored the tree. I reported reproducing the abort on every attempt before the fix. The published account gives no trial count. After the fix, robot_state_publisher published transforms and the robot description for downstream tools.

### Integration faults appeared one at a time {#integration}

The pick_place_demo node first failed to find a shared library. After that, it timed out waiting for robot_description. Once it could reach MoveIt2, IK and motion planning behaved as if the application were using the wrong robot. I first suspected the launch arguments, my local URDF/SRDF, installed dependencies and target coordinates. The failures were at different layers.

The runtime environment contained the overlay but did not include the source-built underlay, so the dynamic linker could not resolve the MoveGroupInterface library. I checked the library search path with `echo $LD_LIBRARY_PATH`. Sourcing the underlay before the overlay fixed it. Running the Panda simulation stack in a separate terminal before the application fixed the missing description.

The third issue came from the tutorial demo. The historical account says that the checkout I was following selected a Kinova Gen3 with a Robotiq 2F-85 instead of the Panda used earlier. I replaced that launch with the one in moveit_resources_panda_moveit_config. A fourth issue then became visible in the gripper. The recorded YAML specified GripperCommand, while the installed Jazzy parallel action controller expected ParallelGripperCommand. I updated the configuration in the underlay and rebuilt.

The final sequence opened the gripper, moved to a pre-grasp target, closed the gripper, and moved to a second target. The author’s operating account reports that all four stages completed in the simulation and that the target with a 180° rotation had an IK solution on that attempt. A single launch description subsequently started the Panda configuration and the application.

## 4. Limits and next work {#limits}

1. The validation was in simulation. The club arm had not yet been used for physical deployment.
2. Pick targets were hardcoded. Camera calibration, object detection and visual pose estimation were future work.
3. I did not build a Cartesian path workflow or a dedicated obstacle-avoidance scenario. The original article describes the default motion as a shortest kinematic path that would not avoid unexpected obstacles; see the dated technical clarification below.
4. CI had a scaffold, without an established unit-test suite.
5. The sequence was linear and had no automatic retry or rollback. Planning or failed gripper actions could terminate the demo. The dated clarification covers the arm execution-call returns.

## 5. What I took away {#reflection}

The most useful lesson was to identify the failing layer before choosing a check. XML validity, runtime linking and dependency behavior can all fail differently even if the top-level symptom is an unavailable robot. The two early problems offered almost no diagnostics. The last group involved dependencies outside my own code. I learned to move from trying changes to identifying the failed layer and examining the artifact it actually produced.

I also felt the distance between reading framework code and writing an application. In week one I still looked up the distinction between pointers and references. By week eight I could follow the MoveGroupInterface call path to narrow down a configuration problem. The project helped me decide to pursue robotics and intelligent systems. I wanted to find out whether I was interested in using software to make a physical system do useful work, and the next directions I wanted to explore were physical deployment and vision-based grasping.

## Proposed technical clarifications · 9 December 2026 {#corrections}

- **Collision and path planning.** The pinned example calls MoveGroupInterface plan on fixed pose targets, with no explicit Cartesian path or collision-object insertion in that application. MoveIt2 uses a Planning Scene for collision and constraint checks. Covered obstacles, collision models, allowed collisions, planning pipeline and its objective determine the behavior. A default planner alone guarantees neither a globally shortest path nor avoidance of an obstacle absent from its scene.
- **Reported completion.** The final source checks the gripper operations and the two plan calls. It does not check the two arm execute return values before printing completion. The original result is the author’s reported demonstration and does not establish an independently measured object placement or a trial count.
- **Historical attribution.** The fixed Gazebo extension and explicit Panda launch can be checked in the pinned source. The omitted file version, exact KDL abort stack and the earlier upstream checkout have not been independently recovered. The historical README and post also describe the disconnected-tree count differently. Preserve the single-tree diagnosis and mark the exact runtime cause and topology count as awaiting author evidence.
- **Gripper and original media.** Upstream Jazzy docs confirm the parallel action controller and action type. They do not identify the exact YAML bytes loaded by the historical underlay. The code snapshot contains the demo MP4 and GIF. The preview links to the referenced original and does not copy those media files.

Codex assembled the evidence and drafted this article. Credits for experiments, implementation, and prior reviews follow the linked records.

## Sources {#sources}

- [Original Chinese ROS 2 retrospective · 15 September 2026](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/3471efd3841ea2eade393364bd729ff65314b9c1/content/posts/ros2-arm-overview.zh.md)
- [Historical Panda sequence source](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59/ros2_ws/src/arm_moveit_demo/src/pick_place_demo.cpp)
- [Fixed Gazebo control plugin Xacro](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59/ros2_ws/src/arm_description/urdf/simple_arm.xacro#L120-L125)
- [Historical Panda launch source](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59/ros2_ws/src/arm_moveit_demo/launch/pick_place_demo.launch.py)
- [Original repository learning path and reported debugging cases](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59/README.md)
- [MoveIt Planning Scene documentation](https://moveit.picknik.ai/main/doc/examples/planning_scene/planning_scene_tutorial.html)
- [Jazzy gz_ros2_control documentation](https://control.ros.org/jazzy/doc/gz_ros2_control/doc/index.html)
- [Jazzy parallel gripper action controller](https://control.ros.org/jazzy/doc/ros2_controllers/parallel_gripper_controller/doc/userdoc.html)
- [Historical demo video file in the pinned repository](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59/docs/demo.mp4)
