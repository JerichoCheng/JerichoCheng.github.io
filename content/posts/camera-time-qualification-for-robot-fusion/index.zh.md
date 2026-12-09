---
id: tw-023
translationKey: tw-023
title: 相机时间戳何时足以用于机器人融合
summary: 说明如何区分采集、时钟映射和接收，以及不确定度何时会使图像不能用于融合。
locale: zh
article_type: design-note
topics:
- systems
slug: camera-time-qualification-for-robot-fusion
claim_ids:
- TW-023.c01
- TW-023.c02
- TW-023.c03
evidence_modes:
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-007
- tw-010
- tw-011
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- perception-guided-grasping
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-023
publication_status: approved
author: 程科玮
---
腕部相机图像和关节回读可以同时到达，却发生在不同的时刻。到达时间包含设备、队列与传输延迟。相机随臂运动时，拿一张旧图配当前关节姿态，会让目标坐标偏移，即使两个观测单独都有效。

## 时间戳同时保留时钟域和质量 {#setup}

感知时钟注册表区分已资格化的机器人单调时钟、经标定的外部时钟和只有接收时间的域。融合需要共同时间轴上的数值，还需要知道这个数值为何可信。记录保留原始源时间、机器人时间轴的采集时间、接收时间和不确定度。只有接收时间时保留估计标记。质量由注册域与规则确定，输入样本不能自行提升等级。

## 在锚点附近映射源时钟 {#method}

令 \(t_s\) 为源时间，\(a\) 为锚点，\(b\) 为锚点处机器人时钟相对源时钟的偏移，\(d\) 为以 ppm 表示的速率修正，代码计算

$$
t_r = t_s + b + \operatorname{round}((t_s-a)d\,10^{-6}).
$$

实现以纳秒为时间单位。不确定度等于时钟域注册的基础不确定度、标定残差上界和漂移项绝对值之和。漂移项若含小数则向上取整到纳秒。残差是误差上界。

例如 50 ppm 经过 10 s 累积 0.5 ms，若再有 0.12 ms 的源不确定度和 0.28 ms 的拟合残差，则总界为 0.90 ms。这是演算示例。即使时钟检查通过，观测仍可能因过时、缺标定或质量不足被其他门禁拒绝。位姿精度也需要单独检查。

## 无效时间要给出拒绝结果 {#limits}

文档默认的不确定度限值是 20 ms，允许注册的漂移幅度为 1,000 ppm。它们是设计值。实现对未知时钟、超界或用法错误给出拒绝，避免截断或静默降级。单元测试包含零残差仿射映射仍保持仿射等级，也确认只有接收时间的输入不会被解释为硬件采集时刻。

审计已有融合时，应保存原域、锚点、映射版本、残差、系统时间、判定码及新鲜度预算，说明帧是直接在合格时钟中采集、经映射得到，还是只有接收时刻。本文说明已经实现的规则和已记录的测试。独立时钟同步及任务延迟限值仍要另测。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源 {#sources}

- [Clock domains and time quality](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/docs/TIME_QUALITY.md#L19-L65)
- [Clock registry implementation](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/ros2_ws/src/jcheng_perception_core/jcheng_perception_core/clock_quality.py#L94-L123)
- [Clock qualification tests](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/tests/test_clock_quality.py#L65-L161)
- [Time quality research record](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/reports/20261202-time-quality-and-clock-domains.md#L11-L40)
- [注册时钟不确定度与映射不确定度](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/ros2_ws/src/jcheng_perception_core/jcheng_perception_core/clock_quality.py#L335-L364)
