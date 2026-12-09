---
id: tw-017
translationKey: tw-017
title: 如何比较纯 VLA、视觉伺服与 Hybrid VLA
summary: 从已有 PiPER 记录出发，设计一项能够区分视觉、控制与策略贡献的对照。
locale: zh
article_type: methods-note
topics:
- learning
slug: evaluating-pure-vla-visual-servoing-and-hybrid-vla
claim_ids:
- TW-017.c01
- G21-RESEARCH-02
- G21-RESEARCH-03
- TW-017.c04
evidence_modes:
- offline
- planned
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-007
- tw-016
- tw-033
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- perception-guided-grasping
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-017
publication_status: approved
author: 程科玮
---
托盘可以被找到、夹起并搬运，最后仍然进不了槽。把全过程压成一个通过或失败，很难看出是观测丢了、策略给错了动作，还是夹具间隙用完了。对照要回答的是哪一段控制补上了缺失的能力，以及它有没有比基线多用信息或权限。

## 先对齐任务，再比较控制方式 {#setup}

固定夹具几何、进场范围、相机配置和物理结果定义。先冻结初始布置和指令变体，再分配控制方式。下表是拟议对照。历史训练划分、留持观察器和入槽评分协议只提供起点，尚无这三条路径的同条件结果。

| 对照臂 | 进入交互区 | 物体近端动作 | 统一的验收 |
| --- | --- | --- | --- |
| 纯 VLA | 策略按动作块提出完整轨迹 | 同一策略使用配置好的动作空间 | 独立测量托盘是否就位 |
| 视觉伺服 | 几何规划进入受限起始区 | 按标定视觉特征或相对位姿做反馈 | 独立测量托盘是否就位 |
| Hybrid | 使用同样的几何进场 | 显式交接后，由学习策略给近端动作 | 独立测量托盘是否就位 |

“纯”只描述谁产生动作计划。每条路径仍通过同一网关，接受相同的租约、可执行性和停止语义。过时图像、无效几何或执行拒绝都可以终止一轮。如果只给混合方案外部目标坐标，就同时改了控制器和输入。应提前写清纯 VLA 能否接收该信息，并在需要时单独加一组输入对齐的对照。

## 在看结果前冻结交接条件 {#method}

为视觉基线定义特征向量 \(s(t)\) 和目标 \(s^*\)，反馈尝试减小 \(e(t)=s(t)-s^*\)。同时固定相机和坐标约定，明确观测必须足够新鲜。只有在相关量可观测时，小的位姿残差才有解释意义。

混合路径的交接应包含受限几何区域、近期的观测和进入失败时的明确结论。比较两个近端控制器时应冻结相同的观测、视觉状态及交接区域。比较全程效果时，按布置、扰动和环境配对，并平衡各控制方式的执行顺序。

记录动作和观测时间、推理及网关延迟、末端是否仍持有原物体、横向和深度对齐、释放及撤退后结果。在分派控制器之前应用统一、预先规定的纳入条件。主要完成率以独立确认的完成次数为分子，以所有已分派试次为分母。失败、观测无效或缺失、弃判、超时和控制器触发的拒绝都保留在分母中。分项报告结果及原因，只在可评分试次上计算的条件性结果另报。如果主要分母删掉已被分派但遭拒绝的试次，结果可能偏向最常排除难例的控制器。延迟按操作阶段计量，报告按采集会话分组的结果，避免把同一路径的多次回放当作独立样本。

## 现有记录支持什么 {#limits}

GloVLA 预印本在其基准和实机平台上研究几何进场加局部策略。视觉伺服论文提供控制问题的表达。它们都不能提供 PiPER 的效果数字。JCHENG 的 SmolVLA 记录有 50 个训练回合和一个留出回合，后续单位审计限制了效果推断。留持比较缺独立正负标签，正式托盘盲评分母仍为零。

第一轮可冻结历史输入，核查准入、延迟测量与记录分类。日后的物理比较需要独立标签、事先商定的样本量和另行获准的受控试验。先比较配对后的失败分布，再解释总体比率。本文的对照臂和指标是一份拟议协议。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源 {#sources}

- [Hybrid factorization evaluation · local research draft](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/reports/20261125-glovla-hybrid-factorization-eval.md#L22-L69)
- [PiPER retention pre-registration](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/reports/20261207-pixel-code-policy.md#L96-L129)
- [Tray acceptance result · round 3](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-piper-tray-acceptance/result.md#L12-L64)
- SmolVLA training record (固定版本见私有证据包)
- [T. T. Nguyen et al. · GloVLA: Let Geometry Move and Local VLA Interact for Robust Object-Centric Manipulation in Unstructured Environments (2026)](https://arxiv.org/abs/2609.06256v1)
- [F. Chaumette and S. Hutchinson · Visual Servo Control, Part I: Basic Approaches (2006)](https://www-cvr.ai.uiuc.edu/ResPages/pdfs/ChaHut06.pdf)


## 证据公开范围 {#evidence-disclosure}

部分历史记录以经审阅的摘要呈现，证据登记保留其确切来源版本。原始定位保存在审阅记录中，公开引文说明可核查的范围。
