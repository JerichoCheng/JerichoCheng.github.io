---
id: tw-027
translationKey: tw-027
title: 记录回放与仿真策略评估为什么不能合并
summary: 50 条登记回放与 96 行策略评价描述不同的运行方式和分母。用现有 MuJoCo 记录说明哪些对比成立。
locale: zh
article_type: data-audit
topics:
- simulation
slug: recorded-replay-versus-policy-evaluation
claim_ids:
- G211-MEDIA-REPLAY-COVERAGE
- G211-MEDIA-JOINT-RMS
- G211-MEDIA-SUCCESS-FAILURE-TRAJECTORIES
- TW-027.c04
evidence_modes:
- simulation
draft: false
layout: writing
TocOpen: true
tags:
- Kinematics
related_article_ids:
- tw-015
- tw-019
related_project_ids:
- offline-replay
related_research_anchors:
- replay-reproducibility
series:
- recorded-data
series_order: 7
media_ids:
- replay-coverage
- success-failure-trajectories
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-027
publication_status: approved
author: 程科玮
---
一份 MuJoCo 报告列出 50 条登记回放、36 条被标为放置；同一证据页面另记了一份策略基线，96 行中对应结果全为零。二者放到同一张总成绩表会失真。前者读入已有的关节位置轨迹，观察模型在这些输入下如何运动；后者用录制观测作策略输入，评价另一种执行协议。

## 按问题选择正确的分母 {#denominators}

| 问题 | 分母 | 可读结论 |
| --- | --- | --- |
| 登记记录有什么结局？ | 50 条登记，48 条实际回放，2 条缺抓取段 | picked 42/50，placed 36/50，dropped 0/50 |
| 回放的关节跟随误差 | 48 条回放 | 每关节角 RMS 用度，夹爪距离 RMS 用毫米 |
| 重建的释放位置 | 47 个释放点 | 模型坐标下的统计 |
| 策略基线在该输入条件下如何表现？ | 48 个不同的 home 回合各重复两次，共 96 行 | reached、picked、placed 各为 0；96 行并非 96 个独立回合 |

这些标记可以重叠，不能相加成一个总成功率。picked 要求两指接触且箱底抬升超过 3 cm；placed 在记录末帧要求两指均未接触、箱体中心在模型内边界内、倾角小于 15°。同一记录可以同时满足 picked 和 placed。dropped 依据箱体中心高度低于 0.30 m；零次触发只说明在这个条件和定义下没有触发。

## 两条轨迹能说明什么 {#trajectories}

证据页把回合 8 与回合 0 的箱体路径完整保留下来，画的是模型内箱体中心 XYZ。图中的时间是 30 fps 的呈现时标；原物理步进每帧使用 33 个 1 ms 步。不同回合的时长也保留。这些图有助于解释末帧判定以及回放过程中的位移。它们不是实机测得的箱体或末端路径，也不宜用来估计接触安全性。

## 如果要比较策略，需要重新对齐条件 {#protocol}

把已知轨迹交给模拟器，得到的是模型回放证据。让策略处理观测并生成动作，回答的是另一个问题。即使输入标签带有 `real_v1`，策略的执行也不会因此变成物理实机试验。

要检验方法差异，先固定初始状态、观测历史、执行环境、评价规则和停止条件，再对同样的回合做成对比较。样本以场景或独立回合为单位，重复运行在其内部分析。当前两份记录保留其原有证据价值：一份解释回放中的轨迹与标记，另一份给出单独策略基线在其实际条件下的观测结果。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源与证据

- [Published replay and separate policy baseline](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/content/evidence/recorded-replay.en.md#L16-L35)
- [Approved visualization inputs and interpretation](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/docs/portfolio-g2-1-1/research/README.md#L3-L22)
- [Sanitized replay summary](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/docs/portfolio-g2-1-1/research/replay-summary.json)
- [Two stored model-frame box trajectories](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/docs/portfolio-g2-1-1/research/replay-trajectories.csv)
- [既有获准发布的 MuJoCo 回放与图表](https://jerichocheng.github.io/evidence/recorded-replay/)


## 证据媒体 {#approved-media}

这些图使用已经公开的历史模型回放结果，不来自策略评估的 96 行记录。

{{< evidence-media "replay-coverage" >}}

{{< evidence-media "success-failure-trajectories" >}}
