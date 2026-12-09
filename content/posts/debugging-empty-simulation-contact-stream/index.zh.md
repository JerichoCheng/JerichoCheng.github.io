---
id: tw-036
translationKey: tw-036
article_type: engineering-case
topics:
- simulation
slug: debugging-empty-simulation-contact-stream
claim_ids:
- G21-CONTACT-01
- TW-036.c02
- TW-036.c03
evidence_modes:
- simulation
related_article_ids:
- tw-008
- tw-015
draft: false
title: 仿真接触话题没有数据时如何查故障
summary: 仿真里的空接触流有两种解释：没有碰撞，或者接触观察链没有工作。用最小接触探针、物体运动和跨引擎对照拆开诊断。
locale: zh
layout: writing
TocOpen: true
tags:
- Kinematics
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- contact-aware-manipulation
series:
- contact-and-seating
series_order: 7
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-036
publication_status: approved
author: 程科玮
---
## 有六个动作回读，接触流却为空 {#question}

历史 Gazebo 模拟中，接触插件显示已加载，托盘流程的六段动作都返回成功，接触流没有采到事件。若因此记「无接触」，报告会把两件事混在一起：碰撞求解器有没有建立接触，以及这些接触有没有经过插件、发布通道和桥接被记录。托盘的位置变化提供了另一条独立信号。它没有按预期升起，但物体没升起来也不自动说明夹指始终没有碰它。

## 用确定会发生的接触检查管线 {#isolate}

原报告把工作场景缩小到一个探针物体落到地面的最小场景。这样的设计不需要抓取轨迹、夹指、托盘偏心或释放策略。该 build 在两个场景都报告没有看到接触发布者，因而值得先核对接触观察链。复核时可以把以下层作为相互独立的观察对象：

| 要检查的层 | 能定位问题的证据 | 缺少证据时的记录 |
| --- | --- | --- |
| 碰撞求解器 | 已知相交或接触的最小场景有原生接触对或独立物体位置变化 | 求解行为或观察路径未知 |
| 插件与原生发布 | 原生 topic、发布者和事件时戳 | 接触流未建立 |
| 桥接和记录 | 同一事件能经过桥接、订阅并写入档案 | 限定在最后一个可证节点 |
| 任务判定 | 托盘位姿、提升量和保持状态 | 不能仅因接触数组为空就判任务失败类型 |

没有发布者时，接触计数应该被解释为「未观测」，而不是把零填入计量。只有先证实给定命题下的仪表路径在工作，才有理由把零事件读成该路径未采到接触。原始报告归因到该 Gazebo 构建的发布环节，但本次复核没有取得两侧完整原生日志，不能把故障泛化到其他构建或所有桥接配置。

## 用第二条信号检验任务结果 {#paired}

原工程后来保存了两个引擎中同一抓起序列的对照。该次 Gazebo 运行采用关节 6 为零的分支，与第一份接触流缺失档案分开。Gazebo 仍有六条成功的动作回读和空接触事件表，托盘没有升起；MuJoCo 的相应记录有原生接触对，托盘上升。动作成功、接触可见和物体提升是三个观测轴。改用 MuJoCo 能补足接触记录途径，但不能证明它的物体运动更真实。

这组对照的夹指也并不相同。Gazebo 用网格做夹指碰撞，MuJoCo 用盒形指垫代理，两侧刚度与摩擦条件没有匹配。应先统一碰撞几何及控制初始条件，再在两套模型分别查原生接触和真实对象运动对照。现在的分歧可以定位未来该测什么，无法判定哪个接触模型正确。

## 审查后的使用边界 {#limits}

后来的评审修正了法向力、槽底与槽沿的分类、Gazebo 初始夹爪状态与渲染对齐。已有 JSON 对应的是旧 harness。本文只使用历史观察链症状、阶段回读和物体行为作为工程案例。受修正影响的接触力、间隙探针和渲染测量若进入新结论，仍需用修订后的流程重新核查。

## 来源与复核 {#sources}

本稿依据上述工程记录和离线材料整理，文章写作与数值核对有 Codex 协助。个人设计或操作归属以所引记录可以核实的内容为准。

- [接触流缺失与最小探针记录](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/DTC-CRM-C2-C5-CONTACT-EVIDENCE.md#L11-L24)
- [同意图 Gazebo 结构化回读](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_crm/gazebo_c2c3_joint6zero.json)
- MuJoCo 历史接触对照 (固定版本见私有证据包)
- [跨引擎分歧登记和需复核的修正](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/DTC-CRM-C2-C5-CONTACT-EVIDENCE.md#L221-L260)
- [评审后的脚本修正范围](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/DTC-CRM-C2-C5-CONTACT-EVIDENCE.md#L293-L313)
