---
id: ros2-pick-place
title: ROS 2 机械臂抓取与放置
description: 在 Panda 仿真中，能否完整规划并执行一套固定目标位姿的抓取与放置流程？
summary: 我开发了 C++ 仿真项目，将上游 Panda 模型、ROS 2 控制器与 MoveIt 2 规划集成为四步固定位姿流程。
status: simulation-validated
validation_modes:
- simulation
role: 项目创建与独立开发 · ROS 2 仿真
featured: true
weight: 10
period: 2026 年 9 月发布复盘
last_verified: '2026-12-08'
figure: pick-place
public_evidence:
- title: 阅读原始项目复盘
  page: /posts/ros2-arm-overview
  lang: zh
  kind: retrospective
  pinned_ref: 934407181fe2cbbd40e5d7a844f0231d0d630c24
  scope: 原文记录四步仿真流程、排查过程和项目局限。
- title: 查看历史源码快照
  url: https://github.com/JerichoCheng/ros2-industrial-arm-learning/tree/eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59
  kind: code
  pinned_ref: eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59
  scope: 复盘发布日期附近的仓库快照。
media:
- path: /media/pick-place.svg
  source: 根据原文四步流程绘制的原创示意图
  rights: 站点原创插图
  mode: simulation
  alt: 关节机械臂与抓取点和放置点之间的示意路径
limitations:
- 固定位姿
- 未使用视觉
- 仅仿真
related:
- /projects/offline-replay
- /ecosystem
locale: zh
problem: 联调机器人模型、控制器和规划器，完成固定位姿抓取。
approach: 拆分 ROS 包，逐层定位模型转换、运行时和规划配置故障。
result: 记录了四步仿真序列；重复试验次数未报告。
evidence_level: simulation
---
## 概览

我创建了一个 C++ 抓取放置仿真项目，用来理解机器人描述、控制器和运动规划怎样协同。我复用上游 Panda 模型，在 ROS 2、MoveIt 2 和 Gazebo 上集成固定位姿流程。

## 问题与动机
自学目标是将机器人描述、ROS 控制器与规划器连接成可运行流程。合法的模型文件仍可能在转换或运行时失败，因此调试需要逐层检查实际输出。

## 系统与方法
应用逻辑、机器人描述和动作接口拆为独立包。MoveIt 2 在 underlay 中编译，项目运行在 overlay。使用上游 Panda 描述减少了模型维护工作，让学习集中在规划 API。

## 个人贡献

我实现了应用节点，拆分机器人描述与接口包，并集成启动流程、控制器和 MoveIt 2 规划。我逐层排查机器人描述转换、控制器可用性及规划配置。项目使用上游 Panda 模型和规划库。

## 证据与结果
原文描述了张开夹爪、预抓取、闭合夹爪和放置序列。环境为 WSL2 / Ubuntu 24.04、ROS 2 Jazzy 和 MoveIt 2，控制器集成阶段使用 Gazebo Harmonic。

| 证据 | 条件 | 结果与单位 | 样本范围 |
| --- | --- | --- | --- |
| 公开仿真复盘 | Franka Panda、固定目标位姿 | 四个步骤完成规划与执行，属于定性演示 | 未报告重复次数和成功率分母 |

原始复盘与历史源码快照列在下方资源中。

## 失败案例与局限
缺少 Gazebo 包装标签使控制器插件在转换时消失；断开的 URDF 拓扑使模型加载崩溃；上游教程切换机器人引起规划配置不匹配。原文包含修复方法和无效排查尝试。

固定位姿、线性序列与缺少恢复机制限制了演示。视觉、面向障碍物的规划、实机部署和重复性测量超出该案例范围。

## 下一步
拟在仿真中扰动目标位姿，同时固定场景与约束。分别记录规划失败、终端位姿误差（毫米与度）和放置结果，再比较反馈修正。
