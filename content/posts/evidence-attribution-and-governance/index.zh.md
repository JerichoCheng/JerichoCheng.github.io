---
id: tw-020
translationKey: tw-020
title: 多 Agent 研发中的验证、归因和治理
summary: 用事实记录区分运行结束、仓库交付、验证结果和观察可见性，复盘治理试点的门禁缺口。
locale: zh
article_type: design-note
topics:
- reproducibility
slug: evidence-attribution-and-governance
claim_ids:
- TW-020.c01
- TW-020.c02
- TW-020.c03
- TW-020.c04
- TW-020.c05
evidence_modes:
- implementation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Reproducibility
related_article_ids:
- tw-001
- tw-019
related_project_ids:
- offline-replay
related_research_anchors:
- replay-reproducibility
series:
- execution-evidence
series_order: 6
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-020
publication_status: approved
author: 程科玮
---
当 Agent 报告「已完成」时，读者可能想知道它是否退出、改动是否合并、测试是否验证了需求，或者机器人是否实际运行过。一个完成百分比回答不了这些问题。工程活动登记表的目的，是让这些判断各有证据，即使它们在同一项工作里不同步。

## 先区分四个判断 {#axes}

| 判断 | 证据 | 示例 |
| --- | --- | --- |
| 执行尝试的状态 | 开始、更新和结束事件 | 尝试已经结束 |
| 改动在哪里 | 仓库、提交、分支及 PR 观测 | 本地已提交，尚未合并 |
| 需求是否经过验证 | 方法、时间、结果和范围 | 拒绝用例离线通过，实机未测 |
| 观察是否新鲜或可见 | 心跳、远端访问状态、观察时间 | 远端暂不可见，交付未知 |

虽然一个任务可以有多个运行，验证结果仍然链接到实际尝试和证据。自我声明的 Agent 名称区分于认证身份。远端无法访问应保留为未知，不能改写为“未推送”。心跳过期说明记录缺少近期更新，不能单独说明任务失败。由此也不能用 PR 作者的账号推断谁进行了实机操作，或用某个工作树的状态推断未被观察到的运行。

## 只追加事件使错误可追溯 {#event-record}

本地事件有独立标识，以不可变 JSON 文件保存。程序按事件折叠得到活动视图，发现冲突时记录问题，而不是覆盖已经存在的事实。索引和报告可以重建。工作记录与对外发布则分两步处理。共享导出字段由白名单限定，遇到文本泄露线索必须阻止该记录。这样复盘时有完整的本地事实，对外材料也不需要复制操作员环境。登记程序不运行其记录中出现的命令，合并和发布仍归负责的审批路径。

## 治理试点暴露了另一个缺口 {#pilot}

试点报告有八轮独立修复 QA、十一条确认的技术债记录，其中十条获离线验收授权，零条登记为已关闭。这里的三个债务数字不是同一个进度百分比，八轮 QA 也不是八条债务。报告记载早期合并队列在预期审核绑定前完成合并，后续采用 Owner 合并和明确的 commit head 绑定。让 QA 结果和实际合并的变更对应时，应同时记录评审所见的提交、合并结果和合并后的检查。前后分析范围发生变化时，不应把静态扫描计数直接解释为债务增加或减少。

最后一条边界是归因。实现、测试、审核、批准及操作记录是不同角色的证据。可公开文章说明到记录能证实的角色即可，具体人如何参与仍需当事人确认。试点结果涉及离线治理和软件复查，没有给出新的硬件接受结论。

## 证据与复核 {#evidence}

- [Registry model and event storage](https://github.com/JCHENG-Robotics/jcheng-ops/blob/850030d241065a92db7e6db1cf01de6c945ae84c/docs/AGENT_ACTIVITY.md#L11-L62)
- [Redaction and observation rules](https://github.com/JCHENG-Robotics/jcheng-ops/blob/850030d241065a92db7e6db1cf01de6c945ae84c/docs/AGENT_ACTIVITY.md#L64-L126)
- [Event reduction implementation](https://github.com/JCHENG-Robotics/jcheng-ops/blob/850030d241065a92db7e6db1cf01de6c945ae84c/engineering/activity/state.py#L145-L241)
- [Governance pilot evidence counts](https://github.com/JCHENG-Robotics/jcheng-ops/blob/850030d241065a92db7e6db1cf01de6c945ae84c/docs/engineering-ops/pilot01/retrospective/GOVERNANCE-PILOT-01-RETROSPECTIVE.md#L20-L36)
- [Review binding and release lessons](https://github.com/JCHENG-Robotics/jcheng-ops/blob/850030d241065a92db7e6db1cf01de6c945ae84c/docs/engineering-ops/pilot01/retrospective/GOVERNANCE-PILOT-01-RETROSPECTIVE.md#L105-L149)

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。
