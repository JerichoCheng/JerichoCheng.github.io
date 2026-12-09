---
id: tw-033
translationKey: tw-033
title: 如何定义一项可盲评的托盘入槽试验
summary: 用双轴门禁、来源准入和独立盲标，说明为什么零个可评分试次没有性能结论。
locale: zh
article_type: methods-note
topics:
- reproducibility
slug: defining-blind-tray-seating-evaluation
claim_ids:
- G21-RESEARCH-03
- TW-033.c02
- TW-033.c03
evidence_modes:
- offline
- planned
draft: false
layout: writing
TocOpen: true
tags:
- Reproducibility
related_article_ids:
- tw-005
- tw-017
- tw-024
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- execution-boundaries
series:
- execution-evidence
series_order: 5
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-033
publication_status: approved
author: 程科玮
---
夹爪打开并撤退后，托盘有没有就位？名为“就位”的动作阶段只说明发出了命令，物理结果需要独立测量。侧视图可能看得到深度，却漏掉横向错位。评分之前应先规定判据，并准备可以查验两个方向的证据。

## 把观测边界写进试验定义 {#method}

托盘评分记录要求在释放后取得横向与垂直或深度观测，并关联具体会话和命令。每个试次带有预先分层、标定 ID 或摘要、图像时间戳与时钟域。参考标签来自第二视角或独立测量，有自己的来源。标注者不能先看到预测类别和叠加图。

| 按顺序判定的条件 | 可以报告的判定 |
| --- | --- |
| 证据未通过强制准入检查 | 就位判据返回未知，并记录证据问题 |
| 任一轴有合格测量且超出容差 | 未就位 |
| 双轴都有合格测量且均在容差内 | 已就位 |
| 已测的轴均未超限，且一轴或两轴未评估 | 未知 |

无论受影响的是哪个通道，第一项都优先判定。缺少时钟信息、时钟不可比、观测超时、摘要不匹配或冻结输入相互矛盾，都可能阻止常规评分。导入遭拒或观测被判无效时，在试次记录中另记状态。测试与先导案例覆盖这些分支。按分区和试次标识统计，图像文件数不能代替试次数。

## 已有检查说明了什么 {#observations}

两个历史回归负例的垂直项通过，横向偏差分别为 −7.0 和 −6.5 mm。完整检查把两例都判为未就位。如果只看技能谓词，两例都会被判为已就位。这两个负例用于查门禁逻辑，不能估计现场试验的假阳性率。

先导批重用两个真实的历史病例检查导入流程。一例导入被拒，一例导入后为无效观测，两例都仍计入先导无效观测。合成输入和开发帧分开，用于检查缺少横向信息等判定分支。同一历史试次同时进入回归与正式名单时，应隔离并排除在正式分母之外。

## 有分母才报告正式性能 {#limits}

正式盲评分区有零个可评分试次。对独立标为未就位的试次，假阳性率为 \(FP/(FP+TN)\)。对独立标为已就位的试次，召回率为 \(TP/(TP+FN)\)。此处分母均为零，所以正式结果应标成“不可评估”，另外报告采集、拒绝、无效及已评分的数量。

日后的正式比较需要冻结阈值、授权采集完整观测、盲标以及独立物理结果。历史记录和这版评分器可以先用于诊断，不能替代正式分区中还缺的观测。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源 {#sources}

- [Tray acceptance result · round 3](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-piper-tray-acceptance/result.md#L12-L64)
- [Tray acceptance · partition outcomes](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-piper-tray-acceptance/result.md#L89-L151)
- [双轴判据与强制证据准入](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-piper-tray-acceptance/contract-candidate.md#L114-L137)
