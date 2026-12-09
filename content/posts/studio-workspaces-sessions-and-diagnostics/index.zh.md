---
id: tw-004
translationKey: tw-004
title: JCHENG Studio 的工作区、会话与诊断
summary: 从设备绑定、会话记录与轨迹回放拒绝，看操作台如何保留命令与证据的范围。
locale: zh
article_type: engineering-case
topics:
- systems
slug: studio-workspaces-sessions-and-diagnostics
claim_ids:
- G21-STU-02
- TW-004.c02
- G21-STU-03
- G21-STU-04
- G21-STU-05
- TW-004.c06
- G21-STU-06
- G21-STU-07
- G211-MEDIA-STUDIO-OVERVIEW
evidence_modes:
- implementation
- hardware-execution
- offline
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-002
- tw-003
- tw-019
related_project_ids:
- studio
related_research_anchors:
- execution-boundaries
series:
- execution-evidence
series_order: 3
media_ids:
- studio-overview
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-004
publication_status: approved
author: 程科玮
---
控制台能打开一台机器人的工作区，并不意味着当前后端与该设备相连。即使连接已经建立，“命令发出”“执行已回报”和“设备状态已测量”也回答不同的问题。JCHENG Studio 把这些状态拆开记录，使操作界面可以用于检查结果，同时给真正的执行边界保留明确的权限。

## 一个工作区有三个来源 {#workspace}

| 来源 | 提供的信息 | 不能据此推出 |
| --- | --- | --- |
| 设备注册表 | 设备和能力标识、事实来源 | 当前控制台连接到的设备 |
| Studio 目录 | 展示哪些工作区和功能、显示路由 | 执行权限和运行时安全限制 |
| System 机器人配置 | 部署实例的映射、限制和执行边界 | 工作区应当显示的布局 |

因此，切换页面与切换绑定分开处理。单设备模式下，选择器可以查看另一台设备的资料，但后端绑定仍由配置决定。路由模式则可以切换逻辑控制台，原先和新选中的控制台仍各有自己的状态。源码对应的设计限制包括操作未结束或停机锁存时拒绝切换。工作区中的「未连接」或「计划中」属于应该显式呈现的状态。AR5 的工作区处于计划状态，不能从目录条目推出实机接入。

## 会话如何保存一次操作的上下文 {#session}

动作前后应保存不同的事实。会话记录写入请求，并追加系统的接受、拒绝、回报或未知状态。软件、契约和标定来源随记录保存，让分析者可以找出哪些结果来自相同的版本。计划值、命令值和测量状态也保留区别。这样做能保留失败发生之前的上下文。收到未知结果时，缺失的是对状态的认识，不能简单当作命令从未执行。运行边界仍由 System 网关负责，Studio 的内部 Mock 操作明确标为模拟，旧专用 HTTP 运动路由退役后返回 410。

## 一次历史执行与一次后来的拒绝 {#two-outcomes}

2026-12-01 的 M4 记录只覆盖一次监督操作。在当时的 v0.5.0 契约配置下，一个 joint1 步进命令请求 +0.03 rad、3.0 s。System 网关回报 `COMPLETED`，记录中含总线验证的最终目标。这个结果说明消息和执行回报在该次操作中连通。它没有检验夹爪、轨迹回放、重复性或停止响应时间。

后来的轨迹回放采用已固定的 v0.9.0 模式，遇到了不同的问题。Studio 的构造器带了模式未定义的 `holder` 字段，且缺少该模式要求出现的速度、加速度键。维护者没有把历史上的运行时兼容当作新契约的批准。现有回归测试保留真实命令构造器，允许一次只读契约查询，断言在此路径中没有租约写入或运动调用。两个记录的差别包括命令类型、契约版本以及验证模式。把 M4 的成功用来声称今天可以运行轨迹，会跨越这三条边界。

## 诊断文件无需成为控制输入 {#diagnostics}

KIC 是运动学一致性相关的诊断报告。针对这类文件，Studio 的浏览器组件从用户选中的文件读取 JSON，并检查报告字段和状态的一致性；即便没有已配置的网关也能读取有效报告。格式不对、缺项与报告本身的失败状态需要分开呈现。界面也将物理标定未获验证保留为明确状态，不将导入成功解释为标定完成。已批准的 Studio 总览截图展示的是 Mock 模式下的控制台。KIC 导入流程以组件源码为证，实机单步也有单独的记录。

这次写作查阅了已有源码、单步记录和回归测试，对相关合并 PR 做了来源归属。一次操作是谁授权、谁实际操作，以及哪些实现由 Agent 协助，仍应依据各自记录确认。

## 证据与复核 {#evidence}

- [Device workspace and source-of-truth design](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/DEVICE_WORKSPACES.md#L21-L35)
- [Console binding and switching behavior](https://github.com/JCHENG-Robotics/jcheng-studio/blob/ac14599197c8de4169868ba3d4bdcbffe218f967/docs/DEVICE_WORKSPACES.md#L145-L186)
- [Session schema and evidence store](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/SESSIONS.md#L63-L112)
- [Studio 公开证据页 · PiPER 历史单步 G21-STU-04](https://jerichocheng.github.io/projects/studio/#results)
- [Replay command compatibility decision](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/operations/ST-23-CONTRACT-DECISION.md#L83-L105)
- [Preflight and execute refusal tests](https://github.com/JCHENG-Robotics/jcheng-studio/blob/ac14599197c8de4169868ba3d4bdcbffe218f967/backend/tests/test_piper_replay.py#L1204-L1279)
- [Browser-local KIC report import](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/frontend/src/pages/devices/KicEvidence.tsx#L97-L125)
- [Legacy route retirement](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/engineering/T12-B-LEGACY-MOTION-RETIREMENT.md#L3-L18)
- [Targeted hardening PR #53](https://github.com/JCHENG-Robotics/jcheng-studio/pull/53)
- [KIC diagnostics PR #54](https://github.com/JCHENG-Robotics/jcheng-studio/pull/54)
- [已批准的 Studio 总览 · Mock 模式](https://jerichocheng.github.io/evidence/sources/#studio-overview)

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。


## 证据媒体 {#approved-media}

此截图记录 Mock 界面。

{{< evidence-media "studio-overview" >}}
