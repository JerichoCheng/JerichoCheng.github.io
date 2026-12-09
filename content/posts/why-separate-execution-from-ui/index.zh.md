---
id: tw-002
translationKey: tw-002
title: 控制执行为何与操作界面解耦
summary: 为什么把意图、授权和执行反馈放在不同边界，以及租约代际怎样约束一次动作。
locale: zh
article_type: design-note
topics:
- systems
slug: why-separate-execution-from-ui
claim_ids:
- G21-STU-01
- TW-002.c02
- TW-002.c03
- TW-002.c04
- TW-002.c05
evidence_modes:
- implementation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-003
- tw-004
- tw-026
related_project_ids:
- studio
related_research_anchors:
- execution-boundaries
series:
- execution-evidence
series_order: 2
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-002
publication_status: approved
author: 程科玮
---
当一个操作员发出移动请求时，谁可以决定执行，谁可以确认已经执行？如果浏览器、应用编排和关节驱动都能分别当作权威，那么在信息过期或控制权交接时，几个组件可能同时给出互不相容的答案。JCHENG 的系统边界将表达意图、判断是否允许和写入设备拆成可分别审查的步骤。

## 权限与数据回路 {#flow}

| 工程问题 | 负责层 | 审查对象 |
| --- | --- | --- |
| 希望做什么？ | Studio 或应用流程 | 目标、会话及请求记录 |
| 当前这项请求是否有效？ | System 网关与授权层 | 契约、租约、当前状态、运动限制 |
| 执行中是否仍获准？ | System 执行器 | 逐帧反馈状态、锁存和租约 |
| 看到了什么结果？ | System 事件和控制台展示 | 命令与实测状态分开，有状态年龄和终态 |

PiPER 执行器设计在计划开始时检查实测起点。运动已经开始以后，再把同一个起点规则套到每个采样帧会把预期的位姿变化看成错误。逐帧路径持续检查的主要是运行状态、反馈、停止锁存和租约。这使运动区间内的新信息仍可撤销准入，也使回放审查能回答拒绝发生在发出运动之前还是执行中。

## 租约为什么还要绑定代际 {#lease-generation}

只记录到期时间难以表达停止以后系统重新进入可接受状态时，之前的权限是否还能使用。代际给这一问题提供了额外的比较条件。以下是概念表达，省略了持有者、作用域和实测状态等其他必要门禁。

~~~text
允许继续的一个必要条件：
  已签发租约的代际 = 当前安全状态的代际
~~~

Mock 回归先取得旧代际的租约，再触发受控停止和重置。停止后旧租约过期于代际检查，重置后也没有恢复有效，重新签发的租约才属于当前代际。另一个回归确认续租不会改写原代际。这里的结果由读到的 Mock 测试表达，不能把代际检查当成实体急停、停止距离或实测硬件保护认证。

## 反馈交接的失败状态 {#feedback}

界面可以显示最后收到的值，但需要标注它的年龄。状态降级时，它不开放新的意图。提交可能在系统已执行部分动作后断开连接。执行器将提交异常判为结果不明，应用运行器记录该终态，并停止推进后续步骤。

是否执行的判断、发送阶段和观测到的状态分别留下记录，比一个全局「成功」标签更容易复盘。源码适合离线检查软件门禁，实体停止效果、操作员流程和特殊设备的反馈能力仍需要各自的证据。

## 证据与复核 {#evidence}

- [Studio system boundary](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/ARCHITECTURE.md#L16-L50)
- [Presentation and state planes](https://github.com/JCHENG-Robotics/jcheng-studio/blob/ac14599197c8de4169868ba3d4bdcbffe218f967/docs/ARCHITECTURE.md#L132-L166)
- [PiPER execution authority path](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/docs/PIPER-EXECUTOR.md#L31-L54)
- [Generation-binding regression](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/tests/test_generation_leases.py#L130-L169)
- [Renewal generation invariant](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/tests/test_generation_leases.py#L206-L212)
- [TaskRunner preflight and terminal states](https://github.com/JCHENG-Robotics/jcheng-applications/blob/e8604c17cfc584b68e85f7bb81a06b3ae51d171f/src/jcheng_applications/runner.py#L175-L265)
- [执行器如何把提交异常标为结果不明](https://github.com/JCHENG-Robotics/jcheng-applications/blob/e8604c17cfc584b68e85f7bb81a06b3ae51d171f/src/jcheng_applications/core/executor.py#L41-L57)

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。
