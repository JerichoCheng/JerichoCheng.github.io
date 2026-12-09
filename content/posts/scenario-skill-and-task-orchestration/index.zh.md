---
id: tw-026
translationKey: tw-026
title: 任务、技能和执行编排之间的边界
summary: 从场景的判据、技能的结果记录和应用编排的恢复边界解释任务可移植性的条件。
locale: zh
article_type: design-note
topics:
- systems
slug: scenario-skill-and-task-orchestration
claim_ids:
- TW-026.c01
- TW-026.c02
- G21-INTF-01
- TW-026.c04
- TW-026.c05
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
- tw-019
- tw-032
related_project_ids:
- offline-replay
related_research_anchors:
- execution-boundaries
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-026
publication_status: approved
author: 程科玮
---
同样叫「放置完成」的事件，可能表示执行器完成一次动作，也可能表示物体已经落在指定区域。动作路径或机器人改变时，任务的判据应该还能按同一套方法检验。要做到这一点，场景声明、技能结果和应用编排必须分别保存自己的判断。

## 谁拥有哪一项决策 {#ownership}

| 边界 | 所有的事实 | 传给下一层什么 |
| --- | --- | --- |
| Scenario | 物体任务、指标含义和阈值版本 | 可复核的成功要求及失败定义 |
| Skill | 技能定义、输入、前后条件和结果证据 | 本次技能的执行与物理结果类别 |
| Application | 计划步骤、分支、终态和恢复选择 | 操作记录及证据引用 |
| System | 授权、租约、状态和执行边界 | 真正执行后的报告与测量 |
| Benchmark | 用固定评估规则读取记录 | 连同数据来源和方法的评估结果 |

场景声明不能用基准结果回填自身阈值。没有固定阈值时，观察数字也不能直接当成通过判定。指标发生变化需要新评估版本，干预、缺失和遮挡信息也应保留。技能的数据契约提供输入、结果和证据的共同表示，但它没有执行权限。按技能集成文档的分类，动作完成且物理后置条件未核验仍不足以认定任务完成，Mock 成功也不会满足实机任务。

## 恢复路径为何需要区分已知与未知 {#recovery}

应用运行器先核对授权、契约、状态和租约，再为各步分类结果。历史 OCU D1 离线记录用占位目标和脚本化网关，为相同计划注入不同结果。一次执行超时使状态进入 `INDETERMINATE`，后续步骤不会继续，等待操作员处理。单独的正对照施加了已知的执行前 `RATE_LIMITED` 拒绝。在测试策略和相应条件下，系统允许一个有新运行标识、重新检查前置条件的恢复流程。原失败动作没有自动重发。

反例是超时后默认重试原命令。通信失败时，调用者不知道之前的动作是否已经部分进行。重复调用可能改变物体位置，令原场景假设失效。应用的终态选择有据可查，但记录只覆盖 Mock 控制流，不能表达实机能否成功抓取、在超时后停住或到位。

可迁移性因此可以具体验证。先固定同一场景和阈值，再对照不同技能的输入、输出和结果类别，最后用独立证据判断实际物体状态。没有物体状态核验时，应保留未核验结果，即使执行路径或 Mock 已接受。

## 证据与复核 {#evidence}

- [Scenario evaluation ownership](https://github.com/JCHENG-Robotics/jcheng-scenarios/blob/aa2d2114a082b7ca4e1c9f665a1d7b65614485f5/docs/EVALUATION_MODEL.md#L1-L30)
- [Threshold and failure accounting](https://github.com/JCHENG-Robotics/jcheng-scenarios/blob/aa2d2114a082b7ca4e1c9f665a1d7b65614485f5/docs/EVALUATION_MODEL.md#L63-L84)
- [Accepted skill-consumer data schema](https://github.com/JCHENG-Robotics/jcheng-interfaces/blob/0dc7f730924fd0a92d8033868240e20337dced95/schemas/skill-consumer.v1.schema.json)
- [Skill ownership and consumer result semantics](https://github.com/JCHENG-Robotics/jcheng-skills/blob/8aede8a8d476a71d5bbd8d4eaa47c13ff7fb397a/docs/APPLICATIONS_INTEGRATION.md#L10-L75)
- [TaskRunner preflight and terminal states](https://github.com/JCHENG-Robotics/jcheng-applications/blob/e8604c17cfc584b68e85f7bb81a06b3ae51d171f/src/jcheng_applications/runner.py#L175-L241)
- [Offline OCU D1 failure and recovery report](https://github.com/JCHENG-Robotics/jcheng-applications/blob/e8604c17cfc584b68e85f7bb81a06b3ae51d171f/docs/ocu/D1-OFFLINE-TASK.md#L30-L87)

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。
