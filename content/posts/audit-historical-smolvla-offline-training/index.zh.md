---
id: tw-016
translationKey: tw-016
title: 如何审查一次基于历史记录的 SmolVLA 训练
summary: 训练完成、同种子复现和策略质量是三条证据链。以一次 SmolVLA 运行说明如何分别审计。
locale: zh
article_type: experiment-report
topics:
- learning
slug: audit-historical-smolvla-offline-training
claim_ids:
- G21-LEARN-01
- TW-016.c02
- TW-016.c03
- G21-LEARN-02
evidence_modes:
- offline
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-013
- tw-017
- tw-018
- tw-030
related_project_ids: []
related_research_anchors:
- perception-guided-grasping
series:
- recorded-data
series_order: 4
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-016
publication_status: approved
author: 程科玮
---
一次 SmolVLA 训练可以完整产出权重、用固定种子获得同样的权重，并且仍然没有合格的策略质量结论。2026 年 11 月 30 日的 PiPER X 离线记录恰好包含这三条证据链。把它们分开，读者就能判断后续要补的是可执行环境、复现记录，还是任务评价。

## 训练完成意味着哪一段闭环结束了 {#training}

原生数据的 51 个回合按回合划分，50 个训练回合共 25,153 帧，一个留出回合共 388 帧。划分方法避免同一回合被按帧拆给训练与留出，但这个单一时序留出不能检验跨操作者、场地或设备的迁移。前两次作业分别遇到缺少 Accelerate 和 Transformers，在第一次优化器更新前停止。导出文件仍可复用，后续作业重新核对数据身份、划分和导出计数。

第三次运行以每个微批次 8 个样本进行梯度累积，每 8 个微批次更新一次。计数关系为 8,000 ÷ 8 = 1,000 次更新，有效批大小为 64。微批次数衡量执行预算，不代表看到了多少独立回合。末尾记录的训练损失可以用来诊断优化过程；它不是策略在目标环境上的成绩。

## 复现检查读什么 {#reproduction}

| 问题 | 本次能核对的记录 |
| --- | --- |
| 完成了吗？ | 微批次和优化器更新计数、结束状态及检查点记录 |
| 同设置能复跑吗？ | 固定种子的原始运行和一次复跑；配置、划分和模型权重哈希可比 |
| 策略达到质量门槛了吗？ | 早期有记录的单回合误差数据；v1 无事先阈值，无法判定 |

复跑 JSON 分开报告配置、划分、导出和检查点比较。权重文件哈希相同，但记录运行目录和时间戳的训练配置文件不同。两次运行都标了工作区有改动，所以复查需要结合所记录的实现和后续提交，而不是只取一个提交 ID。本文复核已存在的记录，没有重新训练或读取权重。

## 为什么留出误差还不能给策略验收 {#evaluation}

每个留出帧都用历史观测作为输入，得到长度 50 的动作块。历史观测不会随预测动作改变，所以这类 teacher-forced 评价看不到误差在闭环里怎样累积。388 行依然来自同一个回合。还有一个更早发现的口径问题：旧聚合把六个关节的弧度量和夹爪的米量混到同一数值，报告中的单位标签无法把它变成物理角误差。旧 v1 没有事前阈值；后来提出的 v2 也因混合单位被现行门禁拒绝，不能回头给旧留出打分。

如果要重新判定策略质量，先冻结新的独立留出与关节、夹爪分项度量，明定预测步长和结果规则，再考虑针对任务的闭环评价。这样，复现已有训练和验证策略有效性的成本与结论都可分别记录。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源与证据

- [Formal M2 training record](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/evidence/20261130_m2-formal-train/README.md#L46-L145)
- Structured formal run provenance (固定版本见私有证据包)
- [Fixed-seed rerun comparison](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/evidence/20261130_m2-acceptance/reproducibility.json)
- Held-out recorded benchmark report (固定版本见私有证据包)
- [Current benchmark unit guard](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/README.md#L19-L23)

- [现有网站的获准范围](https://jerichocheng.github.io/datasets/)


## 证据公开范围 {#evidence-disclosure}

部分历史记录以经审阅的摘要呈现，证据登记保留其确切来源版本。原始定位保存在审阅记录中，公开引文说明可核查的范围。
