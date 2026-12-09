---
id: tw-001
translationKey: tw-001
title: 从 ROS 2 演示到模块化机器人生态
summary: 从固定目标的 Panda 演示到冻结的离线集成记录，追踪机器人系统的交付边界。
locale: zh
article_type: engineering-case
topics:
- systems
slug: from-ros2-demo-to-robotics-ecosystem
claim_ids:
- TW-001.c01
- TW-001.c02
- TW-001.c03
- G21-ECO-01
- TW-001.c05
- TW-001.c06
evidence_modes:
- implementation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-002
- tw-003
- tw-020
related_project_ids:
- ros2-pick-place
related_research_anchors:
- execution-boundaries
series:
- execution-evidence
series_order: 1
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-001
publication_status: approved
author: 程科玮
---
一个能跑通的 ROS 2 演示怎样变成可独立升级、可复核的系统？核心变化是交付的对象。从前交付的是一个能启动并完成既定动作的工作空间。后来的集成记录还要交代各仓库的版本、接口由谁维护、哪些测试通过，以及这些测试究竟能证明什么。

## 在演示中，“完成”意味着什么 {#demo}

早期的 Panda 工作空间有一个清晰入口。launch 文件包含 MoveIt 的 Panda 演示配置，并延时启动抓放节点。节点开启后台回调执行器，分别创建机械臂和夹爪的 MoveIt 组。机械臂的抓取和放置目标写在源码里，夹爪使用命名姿态。这个结构适合把规划、控制器和状态反馈串成一条易于调试的路径。

源码还暴露了这类演示的边界。两处机械臂规划都检查成功码，但两处机械臂轨迹执行的返回值没有用于后续判断。流程末尾出现完成日志，仍需查明执行是否成功、场景是否发生了预期变化。固定目标也没有装入实时感知或任务状态模型。换硬件时，工作空间能编译、能够跟踪目标、物体任务完成是三个需要分别取证的问题。这里的对照依据历史代码，此次写作没有再次启动演示。

## 哪些东西应该有自己的边界 {#boundaries}

中间的 ArmPi capstone 为另一个工程阶段提供了参照。冻结的 v1.0.0 清单把组件版本、选定文件校验值和各类证据分开记录。它允许后来者从确定的版本出发比较结果，同时保留已记录的硬件局限。随着代码跨仓库拆分，单个版本号已经说不清“这一套能工作”的含义。组织的仓库分类把接口、系统运行时和设备、场景声明分开。设备声明可以说明能力，场景声明可以说明要求，实际执行准入仍在系统运行边界。这样，一个场景或设备配置的改变有自己的审查范围，不能被误读为更改了系统的限制。

离线集成报告体现了这种分法。它既检查版本固定的产物能否连起来，也检查错误输入能否被拒绝。一个设备与场景匹配的例子保留了“有未核验项”，而成功连接产物的基准结果仍可能因证据不足而是 inconclusive。故障被正确区分与执行任务成功应在不同字段记录。

## 同一天的两份报告为何不同 {#acceptance}

| 判断 | 候选记录 | 批准后离线记录 |
| --- | --- | --- |
| 开发入口就绪 | 是 | 是 |
| 离线集成就绪 | 是，部分验证仍使用候选分支 | 是，按批准后固定主线 |
| Baseline 1 完成 | 否，所需批准和合并尚未完成 | 是，范围是离线集成 |
| 实机部署就绪 | 否 | 否 |

最初记录提供了批准前的状态，随后合并的 #40 更正了冻结记录；这个 PR 本身没有修改代码或生成发布。批准后的离线结果覆盖八种 Mock 用例分类，观测基准的结果仍是 inconclusive，Gazebo 运行时也没有在该门禁中验证。后来的 0.3.0-rc.1 清单另外保留候选发布的适用条件：硬件证据限于指定平台和会话，不能当作重复性或部署就绪。ArmPi 的项目版本、跨仓库的离线基线和生态 release candidate 因此分别回答版本、集成与发布准备问题。

后续若要复核一次跨仓库改动，先找到冻结 SHA 和测试所用的契约，再确认报告描述的是同一组合。看到结果为绿时，同时读一遍被拒绝的输入和仍未完成的门禁。这样可以知道这次改变解决了哪一层的问题，也能在升级另一个组件时保留可比较的参照。

## 证据与复核 {#evidence}

- [Historical Panda demonstration node](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59/ros2_ws/src/arm_moveit_demo/src/pick_place_demo.cpp#L13-L101)
- [Panda launch entry point](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/eb08b9b5ad29a2ac44a49fc1d9f6c6ef67f68f59/ros2_ws/src/arm_moveit_demo/launch/pick_place_demo.launch.py#L8-L34)
- [Frozen ArmPi capstone manifest](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/b3411e43ad31c09f396cdd2db0fdfda8f09853dd/release/manifest.json)
- [Ecosystem repository taxonomy](https://github.com/JCHENG-Robotics/.github/blob/9111e27910a632040270ef58234272fad71cd74f/docs/repo-taxonomy.md)
- [Initial Baseline 1 acceptance record](https://github.com/JCHENG-Robotics/.github/blob/9111e27910a632040270ef58234272fad71cd74f/docs/baseline1/41-baseline1-final-acceptance.md#L3-L36)
- [Ratified Baseline 1 acceptance and handover](https://github.com/JCHENG-Robotics/.github/blob/3761e40c231d8fa9fe2982837aea7842e7ec69d9/docs/baseline1/README.md#L1-L38)
- [Baseline 1 final record PR #40](https://github.com/JCHENG-Robotics/.github/pull/40)
- [Acceptance report after ratification](https://github.com/JCHENG-Robotics/.github/blob/9111e27910a632040270ef58234272fad71cd74f/docs/baseline1/ratification/05-acceptance-report.md#L1-L35)
- [Release candidate manifest 0.3.0-rc.1](https://github.com/JCHENG-Robotics/.github/blob/9111e27910a632040270ef58234272fad71cd74f/releases/ecosystem-0.3.0-rc.1.json#L447-L455)

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。
