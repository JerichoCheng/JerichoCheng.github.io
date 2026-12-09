---
id: tw-018
translationKey: tw-018
title: 为什么混合单位误差会误导策略评估
summary: 用一个排名翻转的计算例子说明弧度和米相加的问题，并追查 PiPER X 历史基准为何会拒绝这类指标。
locale: zh
article_type: engineering-case
topics:
- reproducibility
slug: mixed-unit-robot-policy-error
claim_ids:
- TW-018.c01
- G21-LEARN-02
- TW-018.c03
evidence_modes:
- offline
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- Reproducibility
related_article_ids:
- tw-016
- tw-019
related_project_ids:
- offline-replay
related_research_anchors:
- replay-reproducibility
series:
- recorded-data
series_order: 5
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-018
publication_status: approved
author: 程科玮
---
比较两种策略时，只把夹爪误差从米换算成毫米，排行榜就可能翻转。如果机器人的行为完全没变而排行会变，说明评分在暗中把数字的量纲当成权重。PiPER X 的历史动作误差基准遇到了这个问题，它后来的处理是在运行时拒绝旧指标。

## 用同一组物理误差得到两份榜单 {#counterexample}

下面是示意算例。六个关节的绝对误差取同一个值，再加一个夹爪距离误差，除以 7。

| 策略 | 每个关节 | 夹爪误差 | 夹爪用米时的混合数 | 夹爪用毫米时的混合数 |
| --- | ---: | ---: | ---: | ---: |
| A | 0.01 rad | 10 mm | 0.0100 | 1.4371 |
| B | 0.02 rad | 1 mm | 0.0173 | 0.1600 |

例如 A 的两个结果分别为 `(6 × 0.01 + 0.010) / 7` 和 `(6 × 0.01 + 10) / 7`。A 的关节误差更小，B 的夹爪误差更小，改变书写单位没有改变这个事实。混合值却会先选 A 后选 B。除以维数不能修复量纲错误。

## 复查旧报告和后来加上的门禁 {#guard}

旧 v1 评价在一个已录制的留出回合上以历史观测为输入。其误差聚合字段被标为弧度，但把六个关节坐标和一个夹爪坐标合在一起。v1 没有阈值，历史判定是无法得出结论。旧 v2 为下一份尚未收集的留出样本提出了一个首步动作门槛；其基于槽位容差和杠杆臂假设的推导属于设计声明，不能用来追溯给旧回合打分。

现行基准要求物理量度量提供匹配的 `source_unit`，测试覆盖缺失、匹配与冲突情形。旧 v2 度量被认定为 `legacy_mixed` 时，运行器先报错，再谈不上读取样本打分。这个门禁能发现接口层的不一致；如果上游数值已经混单位，却填了一个看起来正确的标签，还要由生成指标的代码与数据契约发现问题。

当前学习评估器保留旧字段供复查，也能在传入行动列名和单位后按单位分组输出，区分包含填充与排除填充的结果。若没有一份以该显式模式运行并事先定义门槛的新留出结果，旧验收状态仍然不变。

## 先拆指标，再写效用函数 {#replacement}

把关节 MAE 按弧度报告，说明是否跨关节平均，并把夹爪位置误差按米或毫米单列。首步与 50 步动作块也应分别说明。若任务确实需要一个排序分数，可以先声明允许的关节误差尺度与夹爪误差尺度，让每个误差除以自己的尺度后成为无量纲量，再用事先确定的权重求和。单位换算时，分子和自己的尺度同时换算，排序才不会受书写单位影响。这样的效用函数记录了应用偏好；它和物理误差分布、实际任务完成标准各自回答不同问题。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源与证据

- Historical teacher-forced benchmark artifact (固定版本见私有证据包)
- [Benchmark unit audit](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/README.md#L19-L23)
- [Evaluator guard implementation](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/src/jcheng_benchmark/runner.py#L177-L183)
- [Physical-unit consistency tests](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/tests/test_runner.py#L338-L384)
- [Frozen legacy v2 suite and assumptions](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/benchmarks/suites/m2-action-error-v2.yaml#L7-L50)
- [Unit-grouped evaluation implementation](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/src/jcheng_learning/evaluate.py#L176-L254)


## 证据公开范围 {#evidence-disclosure}

部分历史记录以经审阅的摘要呈现，证据登记保留其确切来源版本。原始定位保存在审阅记录中，公开引文说明可核查的范围。
