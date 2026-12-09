---
id: tw-022
translationKey: tw-022
article_type: experiment-report
topics:
- manipulation
slug: world-x-feedback-tray-seating
claim_ids:
- G21-GSH-01
- TW-022.c02
- TW-022.c03
evidence_modes:
- simulation
related_article_ids:
- tw-008
- tw-009
- tw-024
draft: false
title: 增加一个姿态反馈项如何改变模型内托盘就位
summary: 冻结托盘夹持、槽口几何和放置验证后，配对仿真只给就位阶段增加世界 X 轴姿态反馈。对照结果集中改善了一组边界工况，同时暴露出余量仍很小。
locale: zh
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- contact-aware-manipulation
series:
- contact-and-seating
series_order: 5
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-022
publication_status: approved
author: 程科玮
---
## 一个小转动为何影响下降结果？ {#question}

托盘位置到达槽口，离真正就位还有一步。下降中只要一边先贴到槽沿，当前接触就可能让另一边卡住。GSH 的后续仿真把这个问题压缩成一个可比较的改动，在已有的横向和世界 Y 轴姿态反馈上增加世界 X 轴姿态项。对照与处理走同样的搬运和进场，新增项只在无槽沿接触的预插入收敛之后参与就位。

写「增加姿态反馈」容易让人以为在全过程回调所有姿态。这里的反馈范围更窄。它针对以预插入结束时工具姿态为参考的单轴偏离，并通过原有约束下的映射修正运动。这个参考选择让实验能够隔离修改，也没有要求跟随每一时刻的理论全局水平姿态。

## 两组运行怎样对齐 {#protocol}

模型是已冻结的 PiPER X MuJoCo 配置，槽口 129 × 87 mm，深度 4.89 mm。两组沿用同一夹持配置，夹具沿世界 X 轴移动 −0.05 mm，参考另补偿 −0.075 mm。两组均在下降前重新核查搬运动作。第二个观察条件把一次性的 +0.010 mm 偏差加到用于初始化下降参考的 C4 到达观测。这是人为注入的输入条件，没有模拟出整个相机和识别误差模型。

就位判定要求有槽底接触、深度误差在 0.8 mm 内，横向误差在 0.40 mm 内。释放前验证保持 500 ms，释放并撤离后再查一次。除了二元结果，报告还使用横向余量来描述预留空间。

$$
m=0.40\ \mathrm{mm}-\max(e_{before\ release},e_{after\ retreat}).
$$

这里的 $e$ 是报告中各时刻的非负横向误差。正的 $m$ 只表示横向误差尚在指标内，并不替代槽底和深度条件。

## 数据支持局部改善 {#results}

| 配对分组 | 注入偏差 | 原反馈 | 加世界 X 反馈 | 处理后最小横向余量 |
| --- | ---: | ---: | ---: | ---: |
| 抓取 X 为负，靠近易失败的 Y 区间 | 0 mm | 18/24 | 24/24 | 0.01663 mm |
| 抓取 X 为负，靠近易失败的 Y 区间 | +0.010 mm | 14/24 | 24/24 | 0.01282 mm |
| 抓取 X 居中 | 0 mm | 12/12 | 12/12 | 0.15665 mm |
| 抓取 X 居中 | +0.010 mm | 12/12 | 12/12 | 0.15054 mm |
| 抓取 X 为正 | 0 mm | 12/12 | 12/12 | 0.33130 mm |
| 抓取 X 为正 | +0.010 mm | 12/12 | 12/12 | 0.34025 mm |

边缘组的变化告诉我们改善发生在哪里。中间和正侧组原本已经全通过，也有六个配对在加入反馈后余量减小，最大下降为 0.00450 mm。只看通过数会漏掉这个取舍。受扰动的负侧组最低余量为 0.01282 mm，也提醒读者不要把这批全通过解读成宽容度很高。

## 证据用于何种决策 {#limits}

各格是冻结模型情景的表现。两个观察条件复用了设计中的情景，把所有格相加不能得到独立物理试验的可靠性。模型依赖已选几何、接触、夹持和反馈条件；真机的弹性、标定和传感不确定度未在这项比较中验证。主线报告还记录了抽样的集成回放。本文复查的是已保存的结果，没有重跑仿真。

## 来源与复核 {#sources}

本稿依据上述工程记录和离线材料整理，文章写作与数值核对有 Codex 协助。个人设计或操作归属以所引记录可以核实的内容为准。

- [GSH 就位配对比较及模型判定](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/GSH-C5-SEATING-REVIEW.md#L7-L39)
- [负向边缘组留出存档](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_gsh_c5_roll_review/negative-edge.json)
- [中间与正侧组存档](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_gsh_c5_roll_review/central-and-positive.json)
- [合并的就位姿态反馈研究](https://github.com/JCHENG-Robotics/jcheng-simulation/pull/43)
