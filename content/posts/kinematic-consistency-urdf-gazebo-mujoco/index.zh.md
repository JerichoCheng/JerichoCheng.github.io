---
id: tw-015
translationKey: tw-015
title: URDF、Gazebo 与 MuJoCo 怎样做到运动学可比
summary: 三种看似相同的一致性测试分别验证模型位姿计算、运行时状态回读和从动关节耦合。
locale: zh
article_type: experiment-report
topics:
- simulation
slug: kinematic-consistency-urdf-gazebo-mujoco
claim_ids:
- TW-015.c01
- TW-015.c02
- TW-015.c03
evidence_modes:
- simulation
draft: false
layout: writing
TocOpen: true
tags:
- Kinematics
related_article_ids:
- tw-014
- tw-036
- tw-038
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- replay-reproducibility
series:
- kinematic-evidence
series_order: 3
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-015
publication_status: approved
author: 程科玮
---
给定关节值时，两个引擎算出的连杆位姿可以一致。只控制夹爪主动关节时，它们仍可能表现不同。PiPER X 的 KIC 记录展示了这个区别。比较之前应对齐关节顺序、名称、符号、连杆坐标系和参考几何，平移与旋转分别计量。

## 比较同一种量 {#method}

设 \(p_r,R_r\) 是连杆参考位置与旋转，\(p_s,R_s\) 是对齐到同一坐标系的仿真位姿。平移度量为 \(\lVert p_r-p_s\rVert_2\)。相对旋转角为 \(\arccos((\operatorname{tr}(R_r^{\mathsf T}R_s)-1)/2)\)，浮点舍入时把参数限制在 [−1, 1]。两项分别以米和弧度表示，不能跨单位合为一个欧氏距离。

MuJoCo 比较用了共同关节限位内的 334 个配置，得到 2,672 个连杆观测。最大差值为 4.74 × 10⁻⁷ m 和 8.89 × 10⁻⁷ rad。参考与 MJCF 共用上游几何，所以一致性支持所测试的几何实现，未独立测量实物尺寸。

## 区分 Gazebo 的两种运行时检验 {#result}

原 G1.2 报告发现普通仿真世界没有足够的关节写入接口，无法进行任意状态比较。另一个独立探针在进程内设置物理关节坐标并在下一阶段读取位姿。在 34 个用例里，姿态最大差为 9.37 × 10⁻⁷ rad，位置最大差为 4.44 × 10⁻⁷ m。探针显式写入两个夹爪从动关节，即使引擎没有实际执行 mimic 耦合，也可以检验回读和状态到位姿的一致性。

另一个测试只驱动主动关节，用**实测主动关节位置**计算预期从动值。Gazebo Sim 8.15.0 与 gz-physics 7.8.0 的测试为每个后端检查七个用例，从动关节容差为 1 × 10⁻⁵ m。Bullet Featherstone 的从动峰值差为 5.31 × 10⁻¹⁴ m。DART 的差为 5.00 × 10⁻² m，主动关节移动了，从动关节仍几乎停在零位。同一份转换后 SDF 在特定物理后端上可能得到不同的耦合表现。

## 保留结论边界 {#limits}

模型转换、状态回读和只驱动主动关节的比较分别回答不同问题。它们没有测量真实机械臂的力、夹爪接触或工具位姿。物理标定需要独立观测的连杆或工具坐标，并说明它同模型关节的对应关系。记录应保留早期被阻塞的通路和后来新探针的测试方式，供后续按相同条件复核。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源 {#sources}

- [Kinematic consistency · G1.2 historical baseline](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/KIC-G1.2-REPORT.md#L82-L100)
- MuJoCo link consistency · machine-readable result (固定版本见私有证据包)
- [Gazebo physics snapshot verification](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/KIC-GAZEBO-RUNTIME-STATES.md#L1-L35)
- [Gazebo native gripper mimic verification](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/KIC-GAZEBO-NATIVE-MIMIC.md#L1-L39)


## 证据公开范围 {#evidence-disclosure}

部分历史记录以经审阅的摘要呈现，证据登记保留其确切来源版本。原始定位保存在审阅记录中，公开引文说明可核查的范围。
