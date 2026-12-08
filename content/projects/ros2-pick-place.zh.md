---
id: ros2-pick-place
title: ROS 2 机械臂抓取与放置
description: 在 Panda 仿真中，能否完整规划并执行一套固定目标位姿的抓取与放置流程？
summary: 用 ROS 2 Jazzy、MoveIt 2 和 C++ 搭建演示，记录机器人模型、控制器和运动规划的联调过程。
status: simulation-validated
validation_modes: [simulation]
role: 原自学项目的独立开发者
featured: true
weight: 10
period: 2026 年 9 月发布复盘
last_verified: "2026-12-08"
figure: pick-place
public_evidence:
  - title: 阅读原始项目复盘
    page: /posts/ros2-arm-overview
    lang: zh
    kind: retrospective
    pinned_ref: "934407181fe2cbbd40e5d7a844f0231d0d630c24"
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
limitations: [固定位姿, 未使用视觉, 仅仿真]
related: [/projects/offline-replay, /ecosystem]
---
## 问题与环境

这个八周自学项目利用现有的 Franka Panda 模型学习 ROS 2 接口、坐标变换和 MoveIt 2。项目运行在 WSL2 下的 Ubuntu 24.04，使用 ROS 2 Jazzy，并在接入控制器时使用了 Gazebo Harmonic。

## 实现与调试

我将应用逻辑、机器人描述和动作接口拆成独立的包，用 C++ 实现抓取序列。原文追踪了三次横跨不同层级的故障：模型转换时丢失的 Gazebo 插件、断开的 URDF 运动学树，以及上游教程切换默认机械臂后引起的联调问题。

## 验证记录

| 模式 | 条件 | 已记录结果 |
| --- | --- | --- |
| 仿真 | Franka Panda、固定目标位姿、MoveIt 2 | 复盘记录了张开夹爪、移动至预抓取位姿、闭合夹爪、移动至放置位姿四步的规划与执行。 |

## 局限

演示使用固定目标位姿和线性动作序列。视觉、自动异常恢复、实机部署和重复性测量超出该案例的证据范围。
