---
id: tw-031
translationKey: tw-031
title: 跨会话动作预测中常速度基线何时领先
summary: 在 16 维历史遥操作命令上，常速度基线在第八步领先，而在单独进行的 100 步自回归评估中，排名有所不同。
locale: zh
article_type: experiment-report
topics:
- learning
slug: cross-session-action-learning-constant-velocity
claim_ids:
- TW-031.c01
- TW-031.c02
- TW-031.c03
evidence_modes:
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-012
- tw-016
- tw-018
related_project_ids: []
related_research_anchors:
- replay-reproducibility
series:
- recorded-data
series_order: 8
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-031
publication_status: approved
author: 程科玮
---
从最近 10 条遥操作命令预测接下来的动作时，一种简单的方法是只看最后两条命令：沿着最后一步的变化继续推下去。在这项 16 维历史数据试验里，这条常速度基线在跨会话第八步表中领先。它还揭示了评价设计的问题：短段预测、长段自回归和策略执行需要不同的判据。

## 划分会话，再划分窗口 {#split}

试验对历史双臂 16 维命令做离线预测。训练、验证和主测试划分分别有 269、102 和 181 个回合，另留有两个会话做额外检查。输入只有前 10 条动作，既没有图像，也不读取当前帧的命令缓存。归一化参数由训练会话计算，预测窗口不跨回合。同一回合标识下的邻近窗口只留在一个划分中；不同会话名本身还不能证明采集完全独立。结果限定为命令预测，不能解释成物体可能发生的运动。

## 排名为什么随预测时域变化 {#short-horizon}

设最近命令为 `a[t]`、最后差分为 `d = a[t] − a[t−1]`。常速度基线在第 `k` 步输出 `a[t] + k × d`，之后按配置上下界裁剪。零阶保持则一直输出 `a[t]`。报告的比较如下。

| 方案 | 第 1 步 MAE | 第 8 步 MAE |
| --- | ---: | ---: |
| 常速度 | 0.00133 | 0.01774 |
| Residual TCN，8 步 | 0.00347 | 0.02077 |
| Transformer，8 步 | 0.00553 | 0.02432 |
| 零阶保持 | 0.00368 | 0.02890 |

这里的 MAE 是记录坐标上的平均绝对误差。代码把关节与夹爪包含在一个聚合中，本文不把它解释成单一物理角度。常速度和残差 TCN 使用相同的 8 步窗口构造及最多 40,000 个窗口，而部分其他学习模型使用最多 30,000 个窗口。表支持原记录中的排序描述；若要比较全体模型的差异大小，还应对齐每条测试窗口并按独立回合汇总。报告一处把岭回归称为最强单步模型，但同份表中常速度的单步数值更低。这里保留可直接核查的表值，避免把不同阶段或窗口上限下的数字解释成统一的胜负。

## 100 步反馈时，误差会累积 {#rollout}

另一项试验不再每步使用真实历史：将预测的第一步填回上下文，再预测下一步。从最多 30 个测试回合选起点，代码跳过不足长度的回合。到第 100 步，常速度、普通 TCN-C8 和零阶保持的聚合误差约为 0.344、0.314 和 0.280。这里的 TCN 并不是上表里的残差 TCN。常速度的短期领先没有延续到这个长时域诊断；而零阶保持的较低误差也没有证明停住更适合完成任务。预测进入的是自己的命令上下文，期间没有执行器与环境状态反馈。

保留常速度和零阶保持作对照，把关节与夹爪单位拆开，并在相同窗口评估，是下次比较的先决条件。实物任务质量需要自己的闭环指标。这项记录实际支持的是：继续增加学习模型复杂度之前，先解释它在哪种可复查的命令预测条件下胜过了朴素基线。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源与证据

- [Historical action-learning report](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/runs/historical-experience-mining/HXM-20261202/ACTION_LEARNING_REPORT.md#L3-L65)
- [Structured action prediction leaderboard](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/runs/historical-experience-mining/HXM-20261202/data/leaderboard.csv#L1-L15)
- [Evaluator, constant-velocity baseline and rollout implementation](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/runs/historical-experience-mining/HXM-20261202/scripts/phase3_eval.py#L23-L92)
- [Residual TCN offline comparison](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/runs/historical-experience-mining/HXM-20261202/scripts/phase3_residual.py#L95-L117)
- [Structured historical action-learning results](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/runs/historical-experience-mining/HXM-20261202/data/action_learning.json)
- [Historical corpus summary](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/runs/historical-experience-mining/HXM-20261202/data/dataset_quality_report.json)
