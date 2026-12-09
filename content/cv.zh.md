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
## 教育
**西澳大学——理学学士（计算机科学）。** 本科学习经历亦见[2026 年 9 月项目复盘]({{< relref "/posts/ros2-arm-overview" >}})。

## 研究兴趣
机器人操作、运动规划、数据与机体表示的一致性，以及规划动作与实际结果之间的联系。[研究方向]({{< relref "/research" >}})介绍具体问题和拟开展的比较。

## 代表性工程贡献
- **PiPER X 搬运与任务结果。** 提交了[逆变换修正](https://github.com/JCHENG-Robotics/jcheng-system/pull/75)和[阶段失败传播修正](https://github.com/JCHENG-Robotics/jcheng-system/pull/88)，附回归检查和更正后的托盘任务记录。
- **JCHENG Studio。** 提交了[回放准入加固](https://github.com/JCHENG-Robotics/jcheng-studio/pull/53)和[本地 KIC 诊断查看器](https://github.com/JCHENG-Robotics/jcheng-studio/pull/54)，包含界面接入、测试和文档。
- **ROS 2 抓取与放置。** 完成原自学 C++ 仿真项目，并记录机器人描述、控制器和规划中的故障。[案例]({{< relref "/projects/ros2-pick-place" >}})。
- **可复现集成。** 提交了[最终整理 Baseline 1 冻结记录的 PR](https://github.com/JCHENG-Robotics/.github/pull/40)和[历史数据重跑 PR](https://github.com/JCHENG-Robotics/jcheng-benchmark/pull/18)。[回放案例]({{< relref "/projects/offline-replay" >}})说明样本和接口条件。

- **CPU 调度模拟器。** 使用 C11 编写离散事件模拟器，通过可切换接口实现优先级时间片轮转、时间片轮转、SJF 和 SRTF。[固定版本 C 实现](https://github.com/JerichoCheng/cpu-scheduler-sim/blob/6853e63c3910a16806523caa2b8e61132fbbe864/src/scheduler.c#L65-L137)。

## 工具与使用场景
原仿真项目使用 C++、ROS 2 Jazzy、MoveIt 2、URDF/Xacro、Gazebo Harmonic 和 ROS 控制器集成。PiPER 修正涉及 Python 坐标变换及运动结果处理；Studio 改动涉及 TypeScript/React 界面、JSON 诊断和 HTTP/WebSocket 集成。

## 代表写作
[从零 C++ 到跑通工业机械臂仿真抓取]({{< relref "/posts/ros2-arm-overview" >}})——2026 年 9 月中文原文。双语工程案例和方法文章见[技术写作]({{< relref "/posts" >}})。

## 联系
[GitHub · JerichoCheng](https://github.com/JerichoCheng)。

内容核对日期为 2026 年 12 月 9 日。

[PiPER X 案例]({{< relref "/projects/piper-x-manipulation" >}}) · [Studio 案例]({{< relref "/projects/studio" >}}) · [数据审计]({{< relref "/datasets" >}})
