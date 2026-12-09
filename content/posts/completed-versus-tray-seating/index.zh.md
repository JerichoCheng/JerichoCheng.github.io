---
id: tw-005
translationKey: tw-005
article_type: engineering-case
topics:
- manipulation
slug: completed-versus-tray-seating
claim_ids:
- PX-01
- PX-02
- TW-005.c03
- PX-04
- G211-MEDIA-AFTER_PLACE
evidence_modes:
- hardware-execution
- implementation
related_article_ids:
- tw-006
- tw-008
- tw-033
draft: false
title: 为什么 COMPLETED 不能证明托盘就位
summary: 一段搬运动作全部返回成功，托盘却仍在槽口外。用同一轮试验的原始回读、操作员更正和代码补丁，拆解命令完成、流程完成与物体就位的区别。
locale: zh
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- execution-boundaries
featured: true
series:
- execution-evidence
series_order: 4
media_ids:
- after_place
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-005
publication_status: approved
author: 程科玮
---
## 连续成功回读留下了什么疑问 {#question}

把托盘放到打印框里，至少要让托盘进入槽内，在夹爪松开后保持就位。2026 年 12 月 1 日的 PiPER X 重试中，悬停、预插入、下探、张开与撤离均返回了 `COMPLETED`。报告开头保留了操作员更正。托盘停在框边，没有进入槽口，也没有对齐。同一份旧记录的较下方仍写着「已就位」。这两种相反表述会让读者得出不同结论，因此文章以更正和最终观察为准，把回读留作运动层证据。

可复用的工程判断有三条。命令回读只覆盖命令负责的动作。外层脚本还必须传播未完成状态。若需要确认托盘就位，流程必须取得能反映托盘和槽实际关系的观察。

## 先把观察对齐到各自的试次 {#record}

同日稍早的一份记录报告了单次有监督抓取、搬运、入框和释放，托盘为 128 × 86 mm。它保留了特定布置下通过的实例，但没有重复试验证据或独立位姿测量。后续重试另有自己的过程，不能用早先实例替代重试结论。

| 重试中的阶段 | 执行反馈 | 物体结果或已知局限 |
| --- | --- | --- |
| 较早抓取后举升 | 举升返回 `UNKNOWN`，外层报告仍是 `completed` 且退出码为 0 | 外层状态没有传递举升结果未确认这一信息 |
| 一次重试抓起后放置 | 运动阶段返回 `COMPLETED` | 托盘在释放后滑出 |
| 再次抓取与第二次放置 | 举升完成，五条放置执行回读均为 `COMPLETED` | 操作员更正确认托盘未进入也未对齐，此后没有再试 |

第二次放置仍使用固定的框位姿。报告记载当时的框测量未能可靠取得，也没有独立的入槽传感器。网关报告这些阶段已完成。没有独立测量能确认工具或托盘到达各自的目标。照片看起来托盘已靠近开口，仍不足以确定是否进入。作为排查线索，夹爪闭合回读可以辅助识别抓持变化，但它和执行器回读都没有直接观测松爪后的托盘状态。

## 两道门禁应由不同证据驱动 {#gates}

原有执行函数把结果字典返回给流程，`UNKNOWN` 也能沿调用链留下一个看似正常的返回值。合并的系统修复在执行结果不是 `COMPLETED` 时返回失败标记，使用假客户端的单元测试检查 `_execute` 对 `UNKNOWN` 返回失败标记，对 `COMPLETED` 保留结果。放置和恢复阶段的调用代码在收到失败标记时提前返回。修复没有在新的实机放置上重新验证。

两层判定分别读取动作回读和物体状态。

- **动作阶段通过**：所有必须执行的命令都返回已完成，并且没有未处理的失败、未知或中止。
- **物体任务通过**：释放并撤离后，能够从独立观察确认托盘在槽内，并达到预先定义的位置与姿态容差。观察缺失或不足时，记录未验证。

这个判定关系是本稿提出的审查方式，现有重试没有实现后一条。若将来要比较不同策略，应在尝试之前定义框内、稳定和对齐的判据，同时记录无法评分的原因。笼统地把所有命令的绿灯合在一起，只会保留命令所认识的世界。

## 结论能覆盖的范围 {#limits}

一份有监督通过记录和一份多次重试的失败记录说明，这个系统可以把状态回读与物体结果分开保存。两份记录的布置、补偿和阶段组合不同，不应合并成成功率。重试没有把框位置误差、托盘偏航和释放后接触效应正交分离，也没有重新测量夹具。这里不能由最终图像倒推唯一的失效机制。

## 来源与复核 {#sources}

本稿依据上述工程记录和离线材料整理，文章写作与数值核对有 Codex 协助。个人设计或操作归属以所引记录可以核实的内容为准。

- 首次有监督抓取与就位记录 (固定版本见私有证据包)
- 托盘重试及操作员更正 (固定版本见私有证据包)
- [第二次放置原始回读](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/deploy/piper-cell/evidence/20261201_tray_retry_pick_place/session_place2.json)
- [举升 UNKNOWN 的原始会话](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/deploy/piper-cell/evidence/20261201_tray_retry_pick_place/session_pick.json)
- [运动回读传播修复及回归测试](https://github.com/JCHENG-Robotics/jcheng-system/pull/88/files)

- [现有网站的获准范围](https://jerichocheng.github.io/projects/piper-x-manipulation/)


## 证据媒体 {#approved-media}

这是较早的单次监督试验静帧，与后续未就位重试分开阅读。

{{< evidence-media "after_place" >}}
