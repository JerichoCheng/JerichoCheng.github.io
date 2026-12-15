---
title: 关于
description: 程科玮，独立机器人系统开发者，JCHENG Robotics 创建者与架构设计者。
layout: dossier
claim_ids:
- G21-CV-01
- PX-03
- PX-04
- G21-STU-08
- G21-ECO-01
- STUDIO-20261214-BENCH
- CPU-20261214-TIMING
---

我是程科玮，独立机器人系统开发者，也是 JCHENG Robotics 的创建者与架构设计者。我把操作工具、规划和评估与执行运行时分开，让这些模块可以独立演进，同时把运动权限集中在系统执行层。

## 从仿真项目到机器人生态 {#engineering-work}

我从一个自学 C++ 项目起步，把 Panda 模型、MoveIt 2 和 ROS 控制集成为 Gazebo 抓取放置流程。创建 JCHENG Robotics 后，我定义了设备与接口的职责边界，开发 Studio 操作台，并把工位坐标系中的目标接入 PiPER X 执行链路。我也建立了分别记录运动返回状态与实际任务结果的验证方法。[工程案例]({{< relref "/projects" >}})列出了具体实现、技术取舍和验证记录。

最近我在一套台架上验证了 [PiPER X 机械臂与 DexHand021 S 灵巧手的联动]({{< relref "/projects/studio#arm-hand" >}})。我也在研究操作系统调度如何影响控制时序。在 [CPU Scheduling Lab]({{< relref "/projects/cpu-scheduling-lab" >}}) 中，我用模拟负载测量了视觉任务与控制循环争用 CPU 时的延迟。

## 教育与研究兴趣 {#education}

我在西澳大学学习计算机科学。[2026 年 9 月项目复盘]({{< relref "/posts/ros2-arm-overview" >}})记录了第一个仿真项目的起点。[研究方向]({{< relref "/research" >}})聚焦视觉引导操作、数据质量以及如何独立观察任务结果。

## 编辑说明 {#editorial-note}

我在开发、编辑和翻译中使用 AI 工具。各案例所引的工程记录说明具体实现、验证范围及个人贡献。

## 简历与联系 {#contact}

[网页简历]({{< relref "/cv" >}})汇总教育经历、项目与写作。可以通过 [GitHub](https://github.com/JerichoCheng) 联系我。
