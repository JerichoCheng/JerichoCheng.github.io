---
id: tw-019
translationKey: tw-019
title: 怎样构建可复现的机器人离线回放评估
summary: 四条历史记录的分类通过了什么门禁，原始采集与物理结果还需要什么证据。
locale: zh
article_type: engineering-case
topics:
- reproducibility
slug: reproducible-offline-robot-replay-evaluation
claim_ids:
- G21-REPLAY-PRESERVE
- TW-019.c02
- TW-019.c03
evidence_modes:
- implementation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Reproducibility
related_article_ids:
- tw-018
- tw-020
- tw-026
related_project_ids:
- offline-replay
related_research_anchors:
- replay-reproducibility
series:
- recorded-data
series_order: 6
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-019
publication_status: approved
author: 程科玮
---
可复现的回放要先定义一个能被留存工件检查的问题。这次问的是一条历史托盘记录的分类，能否在场景、应用、技能和回放链路中保留下来。期望标签已经存在，评测能对比软件转换前后的标签，却看不到实验台上的托盘是否真的进槽。

## 冻结回放的证据边界 {#setup}

SGC 评测登记为 L4 历史记录套件，使用显式的候选消费适配器。输入的托盘和槽框记录只是代理。试剂转移场景的终点由试管和支架定义，本次记录不含该终点。适配器把回放结果映射到候选消费结构，转换关系因此可审查。其他地方已经接受的 schema 与这版候选适配器的权限仍需分别核对。

复现清单要包含套件及语义版本、输入摘要、适配器版本、标签定义、软件环境和应核对的报告字段。现有报告对输入和套件都固定了 SHA-256。重新计算摘要，可以检查文件是否与可信清单所指的字节一致。原始数据由谁采集、如何采集，要另从采集来源记录中确认。

## 按套件的定义计算 {#method}

对每条允许进入评分的记录 \(i\)，如果回放分类保留且消费端接受映射的结果，则 \(m_i=1\)，否则为零。套件取四个指示变量的平均，预设阈值 \(\bar m\geq1.0\)，即四条都须匹配。报告记录了四条匹配和一项阈值通过。四条样本来自一个试次，这两个数对应不同的分析单位。

| 项目 | 值 | 描述范围 |
| --- | ---: | --- |
| 历史记录样本 | 4 | 穿过链路的输入分类数 |
| 原始试次数 | 1 | 输入的独立性范围 |
| 分类匹配率 | 1.0 | 四条记录上的软件比较 |
| 物理试次成功情况 | 未测 | 需要独立的任务结果观察 |

独立复现要取得授权输入，核对摘要，运行同版本转换，再对比准入集合、逐条分类和报告。改变输入或替换适配器的负向试验应先声明预期，并独立记录。当前报告没有提供可归入这次复跑的新扰动结果。

## 正确理解验收范围 {#limits}

这次通过支持这四条记录在候选链路中保留分类。原始采集质量、实物任务结果、契约接受和安全仍是不同的验证目标。要评估物理终点，应先冻结独立结果标签、对应场景和独立试次集合。多做软件转换用例能提高链路覆盖，但不会增加物理试次数。

原报告标明由自动化 ZCode 会话执行，PR 记录了提交来源。本文分析的是已经存在的证据。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源 {#sources}

- [SGC benchmark · classification preservation](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/evidence/benchmark_20261206_sgc_e2e_r2/report.md#L1-L32)
- [SGC benchmark machine-readable result](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/evidence/benchmark_20261206_sgc_e2e_r2/report.json)
- [Benchmark runner](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/src/jcheng_benchmark/runner.py)
- [Benchmark PR #18 · E2E rerun and reproducibility](https://github.com/JCHENG-Robotics/jcheng-benchmark/pull/18)
