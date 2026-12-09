---
title: 简历与联系
description: 程科玮的教育、机器人工程贡献与研究兴趣。
layout: dossier
claim_ids:
- G21-CV-01
- PX-03
- PX-04
- G21-STU-08
- G21-ECO-01
- CV-CPU-01
---

独立机器人系统开发者，JCHENG Robotics 创建者与架构设计者。

## 独立机器人系统开发经历 {#engineering}

**JCHENG Robotics 创建者与架构设计者 · 2026 年。** 我定义了设备身份、操作台、执行运行时与历史数据评估之间的职责和接口。

- **PiPER X 搬运与任务结果。** 将工位坐标目标接入 System 执行链路，修正逆向坐标变换，并分别判定运动阶段和实物就位结果。记录包含一次受监督的就位观察及一次后续未就位重试。[案例]({{< relref "/projects/piper-x-manipulation" >}})。
- **JCHENG Studio。** 设计并开发以设备为入口的操作台，集成工作区、会话、状态显示与网关接口。把回放格式校验放在租约申请之前，并实现本地 KIC 诊断查看器。[案例]({{< relref "/projects/studio" >}})。
- **ROS 2 抓取与放置。** 设计并实现原 C++ 仿真项目，集成上游 Panda 模型、MoveIt 2 规划、ROS 控制器与 Gazebo 启动流程。已有记录覆盖四步固定位姿演示。[案例]({{< relref "/projects/ros2-pick-place" >}})。
- **离线集成与回放。** 将 Baseline 1 冻结范围写入版本记录并实现版本化回放验证，在冻结套件中保留了同一次记录中四个样本的分类。[冻结记录](https://github.com/JCHENG-Robotics/.github/pull/40) · [回放案例]({{< relref "/projects/offline-replay" >}})。
- **CPU 调度模拟器。** 使用 C11 编写离散事件模拟器，通过可切换策略接口实现优先级时间片轮转、时间片轮转、SJF 和 SRTF。[固定版本 C 实现](https://github.com/JerichoCheng/cpu-scheduler-sim/blob/6853e63c3910a16806523caa2b8e61132fbbe864/src/scheduler.c#L65-L137)。

## 教育
**西澳大学——理学学士（计算机科学）。** 本科学习经历亦见[2026 年 9 月项目复盘]({{< relref "/posts/ros2-arm-overview" >}})。

## 研究兴趣
机器人操作、运动规划、数据与机体表示的一致性，以及规划动作与实际结果之间的联系。[研究方向]({{< relref "/research" >}})介绍具体问题和拟开展的比较。

## 工具与使用场景
原仿真项目使用 C++、ROS 2 Jazzy、MoveIt 2、URDF/Xacro、Gazebo Harmonic 和 ROS 控制器集成。PiPER 修正涉及 Python 坐标变换及运动结果处理；Studio 改动涉及 TypeScript/React 界面、JSON 诊断和 HTTP/WebSocket 集成。

## 代表写作
[从零 C++ 到跑通工业机械臂仿真抓取]({{< relref "/posts/ros2-arm-overview" >}})——2026 年 9 月中文原文。双语工程案例和方法文章见[技术写作]({{< relref "/posts" >}})。

## 联系
[GitHub · JerichoCheng](https://github.com/JerichoCheng)。

内容核对日期为 2026 年 12 月 9 日。

[数据审计]({{< relref "/datasets" >}})
