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
- CPU-20261214-TIMING
- STUDIO-20261214-BENCH
- STUDIO-20261213-REVIEW
- DATA-20261210-QC
---

独立机器人系统开发者，JCHENG Robotics 创建者与架构设计者。

## 独立机器人系统开发经历 {#engineering}

**JCHENG Robotics 创建者与架构设计者 · 2026 年。** 我定义了设备身份、操作台、执行运行时与历史数据评估之间的职责和接口。

- **PiPER X 搬运与任务结果。** 将工位坐标目标接入 System 执行链路，修正逆向坐标变换，并分别判定运动阶段和实物就位结果。记录包含一次受监督的就位观察及一次后续未就位重试。[案例]({{< relref "/projects/piper-x-manipulation" >}})。
- **JCHENG Studio。** 设计并开发设备操作台、网关接口和本地臂手工作站，在一套台架上验证了 PiPER X 与 DexHand021 S 的联动。[案例]({{< relref "/projects/studio" >}})。
- **录制审核与数据导出。** 接入双相机回看，开发可复现的抽样工具，按逐条审核结果导出 LeRobot 数据并保留决定文件摘要。[质检流程]({{< relref "/datasets#batch-review" >}})。
- **ROS 2 抓取与放置。** 设计并实现原 C++ 仿真项目，集成上游 Panda 模型、MoveIt 2 规划、ROS 控制器与 Gazebo 启动流程。已有记录覆盖四步固定位姿演示。[案例]({{< relref "/projects/ros2-pick-place" >}})。
- **离线集成与回放。** 将 Baseline 1 冻结范围写入版本记录并实现版本化回放验证，在冻结套件中保留了同一次记录中四个样本的分类。[冻结记录](https://github.com/JCHENG-Robotics/.github/pull/40) · [回放案例]({{< relref "/projects/offline-replay" >}})。
- **CPU Scheduling Lab。** 用 C11 编写调度模拟器和 Linux 测量程序，开发离线查看器。在单机合成负载下，将视觉任务推迟 1 毫秒后，每 2,400 个控制周期的超时次数从 490 降到 46。[实验与分析]({{< relref "/projects/cpu-scheduling-lab" >}})。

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

内容核对日期为 2026 年 12 月 15 日。

[数据审计]({{< relref "/datasets" >}})
