---
id: tw-010
translationKey: tw-010
article_type: experiment-report
topics:
- manipulation
slug: object-centric-relative-pose-control
claim_ids:
- TW-010.c01
- TW-010.c02
- G21-OCM-01
evidence_modes:
- offline
- simulation
related_article_ids:
- tw-007
- tw-023
- tw-024
draft: false
title: 从末端控制走向物体相对位姿控制
summary: 控制目标从机器人末端变为托盘相对槽的位姿。一个无接触仿真接管试验展示了同相机消去共同外参、稳定参考和故障拒绝各负责什么。
locale: zh
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- perception-guided-grasping
series:
- contact-and-seating
series_order: 4
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-010
publication_status: approved
author: 程科玮
---
## 为什么让控制器关心托盘相对槽的位置？ {#question}

把末端工具送到固定目标，只能控制工具的位姿。若托盘在夹爪里有偏心，工具与托盘之间的变换并不会由运动命令自动校正。无接触进场的 OCM 仿真把控制问题改写为「托盘相对槽偏到哪里」，再用相机选路与运动守卫限制下一步能做什么。

## 同相机相对变换与它没有解决的事 {#relative-transform}

记 $T^C_S$ 为相机坐标中的槽位姿，$T^C_O$ 为同相机的托盘位姿。所需的相对量是

$$
T^S_O=(T^C_S)^{-1}T^C_O.
$$

若两者都先经过同一个相机到基座变换 $T^B_C$，该共同的左乘项在求相对位姿时消去。这能解释为什么给相机共同的外参偏移时，相对结果仍可能看起来合理，而基座里的绝对槽位姿已经错了。消去的是共同刚体变换。深度尺度、像素配准、相机内参、物体拟合误差和不同时间的观测并不因此消失。

要把相对纠偏发成机器人坐标里的指令，绝对参考仍有作用。历史接管实验在 80 mm 站，要求两个视角都看到同一对托盘和槽，再经过 2 mm 双视角位置一致性才冻结主相机夹具参考。后续每个 0.55 s 窗口重新取样，检查单路夹具相对参考的偏差，位置阈值 1.0 mm，转角阈值 0.25°。这些值是这版仿真协议的配置，不能外推为真实相机或夹具容差。

## 接管要由观测资格驱动 {#handover}

| 状态 | 这版实验的规则 |
| --- | --- |
| 当前相机仍合格 | 保持选路 |
| 当前相机失效，另一视角有合格的同相机位姿和参考检查 | 允许由备用视角生成下一条指令 |
| 双路冲突、双路不可用，或未能在双视角核验后冻结夹具基准 | 阻止下一条进场指令 |
| 到达 20 mm 硬停止线、发生接触，或托盘失去双侧夹持 | 停止进场，由仿真在每个物理步实施检查 |

共 15 个 MuJoCo 动态试次。在三个主相机失效的情景里，备用视角各生成 11 个后续窗口。报告还记录双路失效时停车、双路可见但注入外参偏差时拒绝，以及备用路已偏移时不能接管。这里的轨迹来自仿真 RGB-D，独立真值用于评分及物理守卫。现实中不能默认存在同样的真值通道。

## 能接管进场不等于能进槽 {#limits}

这批 15 个接管试次没有发插入指令。后来的槽口预算审计使用另一组时钟验证记录，在 13 个来源试次中有 8 个到达评估端点，8 个端点都没有正的对准余量，13 个均禁止插入。接管分母对应空气段故障切换，几何审计分母对应特定位置的几何与观测预算。它们的共同工程启示是：一个回路能够跟踪相对物体位姿，仍需通过余量、接触和最终结果的独立检查。

## 来源与复核 {#sources}

本稿依据上述工程记录和离线材料整理，文章写作与数值核对有 Codex 协助。个人设计或操作归属以所引记录可以核实的内容为准。

- [同相机主副机接管、指令条件与结果](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/OCM-VIEW-HANDOVER-VALIDATION.md#L5-L28)
- [补充双相机可用性和一致性合并记录](https://github.com/JCHENG-Robotics/jcheng-simulation/pull/38)
- [时钟回归的结构化汇总](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_ocm_clock_bounds/summary.json)
- [进场端点槽口几何预算](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/OCM-C5-GEOMETRY-BUDGET.md#L21-L33)
