---
id: tw-013
translationKey: tw-013
title: 从 26,127 帧到 25,541 帧丢失了什么
summary: 同一条 PiPER X 采集记录转换后少了 586 帧。逐帧谱系解释了哪些状态仍可找到、哪些消失，以及时间重排改变了什么。
locale: zh
article_type: data-audit
topics:
- learning
slug: piper-frame-lineage-what-was-lost
claim_ids:
- G21-DATA-01
- G21-DATA-02
- G21-DATA-03
- TW-013.c04
- TW-013.c05
- TW-013.c06
evidence_modes:
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-011
- tw-014
- tw-016
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- replay-reproducibility
featured: true
series:
- recorded-data
series_order: 3
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-013
publication_status: approved
author: 程科玮
---
把一条 30 fps 的机器人记录转换成训练数据后，51 个回合一个没少，总行数却从 26,127 降到 25,541。摘要里仍然可以写“51 回合”，但这不足以让人判断转换是否保留了动作。PiPER X 的这次离线审计把图像、状态和时间分开追查，最后回答了三个不同的问题：为什么删行，删掉的状态能否在别处找到，以及转换后训练样本的时间间隔有何变化。

## 先追查哪一条记录被删除 {#lineage}

原始表是同一次采集留下的记录，每行关联顶部和左腕两路图像以及六个关节与一个夹爪状态。审计按回合读取视频，把回合时间戳加到各路视频的起始时间，乘以名义帧率后取整，再对已解码像素做哈希比较。当前行只要有一路图像与**上一条保留记录**中的同路图像相等，就会被省略。只有保留行会更新参照。若用上一条原始行做比较，连续省略时就会得到另一条谱系。

验证也分成两个层次。审计逐回合复现保留行数，把关节与夹爪映射到原生单位，对保留状态序列以绝对容差 10⁻⁹ 核对，51 个回合全部匹配。像素的直接核查只取每个回合第一张保留的顶部图像，共 51 张。审计用 OpenCV 解码，原导入器用 PyAV；这些抽样匹配具体到对应的已解码像素。它们没有验证所有原生图像与源视频的像素都相同。

## 586 条行记录分别损失了什么 {#state-and-time}

| 核对项 | 结果 | 分母或定义 |
| --- | ---: | --- |
| 原始行 | 26,127 | 51 回合 |
| 保留行 | 25,541 | 同一批 51 回合 |
| 省略行 | 586 | 原始减保留 |
| 省略行的状态仍可匹配 | 492 | 586 条省略行 |
| 省略行的状态未在保留集合出现 | 94 | 586 条省略行 |
| 原生时轴缩短 | 19.53 秒 | 51 个回合的时长差之和 |

状态存在性是把规范化后的七维状态保留到小数点后八位，再到全部原生状态键中查找。94 指未找到对应键的**行数**，没有要求这 94 个键彼此不同。顶部视角触发 381 次，左腕触发 242 次。两个数字相加超过 586，因为一行可以同时触发两路规则。按审计的记录量表，94 条未匹配行中有 5 条处在夹爪相邻保留值跨度至少为 5 的区间；这是对可能受影响阶段的提示。

保留的值可以正确，时间仍然会变。对每个回合，审计用“原始首末时间差 − 原生首末时间差”计算压缩量。51 个差值的和为 19.53 秒，最大的回合约 0.93 秒。若下游用重排后的样本索引解释相邻状态，就会把更长的原始间隔看成更短的原生间隔；相邻值未变，按秒计算的速度或动作时域却可能改变。

## 怎样让下次转换可以复查 {#preservation}

同时保留源采样时刻、原生索引、原始行到保留行的映射和省略原因。用可回溯的分项统计比较关节、夹爪和时长，避免把六个弧度量和一个米量相加后解释成物理误差。修正不需要立即改动模型，先把一份带原始间隔的版本和当前版本冻结，再让后续评估对照它们。此次基准的 586/586 只说明现有导出记录通过谱系归因门槛，引用的是同一批数据。它没有验证策略质量、相机与总线的独立同步或机械臂的物理标定。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源与证据

- KIC full historical dataset audit (固定版本见私有证据包)
- [Evidence summary and per-episode audit](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/evidence/20261208_kic_g12/image_dedup_audit.json)
- [Deduplication audit implementation](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/scripts/kic_image_dedup_audit.py#L111-L225)
- [Registered image-lineage benchmark report](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/4c39c7f422de80a726ede59e060c0e7b6b5155e4/evidence/benchmark_20261208_kic_g12/image-lineage.json#L15-L80)

- [现有网站的获准范围](https://jerichocheng.github.io/datasets/)


![51 个回合的图像去重与状态分类](figures/lineage-zh.svg)
