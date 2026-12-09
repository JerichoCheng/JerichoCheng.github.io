---
id: tw-012
translationKey: tw-012
title: 如何审计商超操作数据的转换质量
summary: 商超采集的批次、回合、帧和转换检查有不同分母。逐项对账才能解释可用性以及数据卡所能支持的结论。
locale: zh
article_type: data-audit
topics:
- learning
slug: retail-manipulation-conversion-audit
claim_ids:
- G211-DATA-RETAIL
- TW-012.c02
- TW-012.c03
- G211-MEDIA-RETAIL-0811-EP001-FRONT
evidence_modes:
- offline
- hardware-readonly
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-011
- tw-013
- tw-031
related_project_ids: []
related_research_anchors:
- replay-reproducibility
series:
- recorded-data
series_order: 2
media_ids:
- retail-0811-ep001-front
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-012
publication_status: approved
author: 程科玮
---
商超采集的数据卡同时列出五个 LeRobot 批次、360 个回合和六份原生质量报告。这些数量可以并存，因为采集批次、任务回合、录制帧和检查报告各自对应不同的记录。审计的第一步是给每个数量找到分母，尤其要在格式转换前后区分“同一个回合的两个版本”和“两次采集”。

## 逐批核对转换谱系 {#accounting}

| 批次 | 回合 | LeRobot 帧数 |
| --- | ---: | ---: |
| 0806 | 59 | 13,129 |
| 0810 | 140 | 22,379 |
| 0811 | 80 | 45,625 |
| 0812 上午 | 80 | 56,281 |
| 0815 | 1 | 308 |
| 合计 | 360 | 137,722 |

原始表示用 LeRobot v3.0，state 和 action 各为 16 维。按 25 fps 计算，137,722 帧对应 5,508.88 秒的名义播放时长；它不一定等于现场经过的墙钟时间。原生表示保留同样的 360 个回合和 137,522 帧，差值恰好是去掉的 200 个启动帧。两个版本的回合数不能相加。即使另一个 PiPER 数据集也包含腕部视频，也不能把这 16 维家族与 7 维或 14 维历史记录合并统计。

帧数也不适合作为回合级分析的权重。例如 0810 的回合最多，帧数最多的却是 0812 上午。选择训练或评估切分时，需要保留批次关联，让长回合是否获得更大权重成为显式决定。公开资料中的 321 与 39 是两种瓶类任务的标签数，给出的是任务构成。每类成功回合数没有在这份数据卡中提供。

## 报告覆盖之外还有什么 {#quality-scope}

六份活跃原生报告每份列出 53 项检查，其中 6 项跳过，并报告无错误、警告和不确定项。这个结果适用于报告纳入的转换质量检查。公开摘要没有提供批次到报告的一一映射或全部跳过理由，因此不能从六份报告推断六个采集批次，也不能将跳过项算作已检查通过。可追溯的下一版可以为每份报告明列对应的输入批次、原生版本、实际运行的检查、跳过原因和数据分母。这样，格式校验和任务评估就能由不同的人分别复查。

现有获准网页提供 8 月 11 日批次某个回合的前视角衍生视频。它完整保留该视角的 512 帧，以 25 fps 播放 20.48 秒。读者可以判断片段展示了什么；单段视频没有验证全体回合的操作成功率或另外两路相机的同步。原始数据未随网站分发。本文使用已披露的批次与质量统计，并链接到该片段原有的获准发布位置。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源与证据

- [Approved retail data card and batch table](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/content/datasets.en.md#L58-L75)
- [Versioned site dataset facts](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/data/datasets.json#L89-L132)
- [Published excerpt evidence and lineage](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/content/evidence/sources.en.md#L233-L246)
- [已获批发布的数据卡与视频](https://jerichocheng.github.io/datasets/)


## 证据媒体 {#approved-media}

这是历史采集的一段获准样例。转换质量与实物成功率分开报告。

{{< evidence-media "retail-0811-ep001-front" >}}
