---
id: tw-038
translationKey: tw-038
title: 为什么拟合很准仍不能辨识机器人的零位
summary: 数值残差很小，仍可能有多组关节符号、零位或工具偏移同样合理。KIC 记录给出了可查的反例。
locale: zh
article_type: experiment-report
topics:
- simulation
slug: kinematic-identifiability-despite-small-fit-error
claim_ids:
- TW-038.c01
- TW-038.c02
- TW-038.c03
- TW-038.c04
evidence_modes:
- offline
- planned
- simulation
draft: false
layout: writing
TocOpen: true
tags:
- Kinematics
related_article_ids:
- tw-014
- tw-015
- tw-035
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- replay-reproducibility
series:
- kinematic-evidence
series_order: 5
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-038
publication_status: approved
author: 程科玮
---
求解器可以返回很小的残差和看似合理的工具位姿，同时存在多组参数给出相同预测。标定要问的是观测方案能否区分这些参数。某姿态处的机器人运动学秩回答另一个问题：附近的关节位移能否张成末端的不同位移方向。

## 一个可以写出的歧义 {#method}

设法兰方向 \(R\) 不变，未知量为工具偏移 \(t\) 和基座偏移 \(b\)。预测位置中依赖这两项的部分是 \(Rt+b\)。工具偏移增加任意 \(\delta\) 时，把基座偏移改成 \(b-R\delta\) 即会抵消。线性块 \([R\;I]\) 有六个平移未知分量却只有秩三。不同观测姿态改变各行的 \(R_i\)，差异足够时可以打破部分或全部抵消。也可以用独立参考约束基座。

固定朝向的例子说明了为什么仅看残差不够。已有合成对照中，更广义的十二参数系统在固定姿态下秩为六。按报告的模型和缩放，充分改变朝向后秩为十二。求解器在这些构造条件下稳定，结论对应的是求解器验证。

## 历史记录排除了什么 {#observations}

历史审计比较了 64 种符号掩码，有 16 种通过固件范围和基座平面检查，另有 26 种单关节零位调整仍合理。在检查范围下可以约束 J2、J3 的符号。模型限位的差异会让一些“修正”看起来有效，例如调零位可以去掉 URDF 限位违规，但这并没有量到实物零位。

同一记录中，关节零位偏差的假设 σ 为 1° 时，TCP 位移 p95 为 20.6 mm。σ 为 0.25° 时是 5.1 mm。这些数字是在历史状态点上施加假设所得的模型响应。计算没有测量实际零位，也没有估计它的概率。最近的两个名义 TCP 候选在平移上差 7.5 mm，单看方向则无法区分。

![假设关节零位偏差的 σ 为 0.25°、0.5°、1° 和 2° 时的模型 TCP 位移。四组 p95 为 5.1、10.3、20.6 和 41.2 mm。](figures/outcome-zh.svg)

| 假设的关节零位偏差 σ（°） | TCP 位移 p95（mm） | TCP 最大位移（mm） |
| ---: | ---: | ---: |
| 0.25 | 5.1 | 9.5 |
| 0.50 | 10.3 | 24.7 |
| 1.00 | 20.6 | 40.6 |
| 2.00 | 41.2 | 89.4 |

## 选择能改变判定的观测 {#limits}

物理辨识协议需要独立的六维位姿、标定坐标系、同步时钟和留出姿态。应主动改变朝向，说明每个约束如何打破已知耦合，并同时检查残差、参数与可观测性。G2 记录仍把独立位姿渠道和留出物理验证列为缺失。目前的历史与合成证据支持定位歧义和改进测量方案，物理标定仍待验证。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源 {#sources}

- [KIC identifiability and uncertainty report](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/KIC-IDENTIFIABILITY-REPORT.md#L6-L123)
- [Synthetic solver validation and held-out effect](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/KIC-G1.2-REPORT.md#L159-L189)
- [G2 readiness evidence](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/KIC-G2-READINESS-UPDATE.md#L20-L58)
