---
id: tw-009
translationKey: tw-009
article_type: experiment-report
topics:
- manipulation
slug: finger-pads-and-dynamic-object-drift
claim_ids:
- TW-009.c01
- TW-009.c02
- TW-009.c03
- TW-009.c04
evidence_modes:
- simulation
related_article_ids:
- tw-008
- tw-022
draft: false
title: 指垫、摩擦、偏心与动态滑移
summary: 搬运结束的托盘偏差可能来自起抓偏心、早期动态位移或静态缓慢滑动。把同一模型中这些量分别记录，才知道该改指垫、轨迹还是观测。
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
series_order: 3
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-009
publication_status: approved
author: 程科玮
---
## 稳稳夹住，为什么还是偏了？ {#question}

托盘在静止时不掉落，说明夹持在那段时间能够支撑负载。搬运结束时，它还可能偏离槽口几毫米。这个结果有几种不同解释：夹指闭合时就没有对中，运动启动时产生短暂相对位移，或夹爪停稳之后物体仍在慢慢滑动。三种机制看上去都是「搬偏了」，但应采取的措施不同。

GSH 的仿真分析先看位移何时发生。该模型下，托盘相对位姿主要在手臂动作最初几百毫秒改变，停稳后没有继续明显爬移。对此有效的工程干预是降低起动和转换时的激励，或调整起抓对中。若真正失效发生在静止接触，则才有更强理由先验证夹持力、垫面几何和接触材料。

## 分别记录三个量 {#signals}

在同一坐标系对齐后，取沿主要误差方向的有符号分量 $e$。在定义的保持段结束后，有符号残差为

$$
e_{final}=e_{at\ close}+\Delta e_{motion}+\Delta e_{hold}.
$$

这是一种沿所选坐标轴的位移分账，不适用于把几种误差的模长直接相加。对于明显改变姿态的轨迹，应保存完整的托盘相对工具变换和时间区间，再比较阶段数值。仅记录夹爪指令和末端跟踪误差，会漏掉发生在指垫和物体之间的运动。

拿到记录后，先看闭合到停稳前的位移是否突发，再比较一段无新指令的静态保持。如果保持阶段基本稳定，可在同一情景下对照阶跃和光滑轨迹。摩擦或指垫几何也可以做参数扫查，但需要保持轨迹、质心和起始偏心一致，才能把差异归因到被改动的因素。

## 配对比较怎样解读 {#results}

| H2 对照 | 情景数 | 搬运误差中位数 | 0.4 mm 档 |
| --- | ---: | ---: | --- |
| B0 原轨迹 | 16 | 7.3638 mm | 0/16 |
| B8 只改为光滑轨迹 | 16 | 1.0757 mm | 0/16 |
| B9 光滑轨迹与自对中候选 | 16 | 2.4392 mm | 0/16 |
| B10 仿真真值参照 | 16 | 0.0281 mm | 16/16 |

同一情景下先求 B8 和 B0 的误差差，再求中位数，报告值为 −5.8174 mm。这个量不是直接相减两组边际中位数。B8 在这批情景改善不少，仍没有满足 0.4 mm 档。在 B8 的 16 个情景中，搬运残差与抓取前 X 轴偏心绝对值的 Pearson 相关系数为 0.9984，所以对中成为值得独立检验的假设。B10 借用仿真真值，只说明如果能直接获得相应信息，模型内的误差可能更小。它没有证明同样的信息可从真实相机取得。

## 可迁移的是诊断顺序 {#limits}

这些数值依赖碰撞几何、闭合设定、参数范围和离线模型。指垫表面改变有效接触区域，摩擦改变临界滑动条件，平滑轨迹改变惯性激励。哪项主导要看不同阶段的可测信号。这个 GSH 块衡量的是搬运末端偏差，不是插入成功或真实设备上的静态可靠性。后来有槽口的就位研究采用独立配对条件，不能把那组结果附加到这里作为重复试验。

## 来源与复核 {#sources}

本稿依据上述工程记录和离线材料整理，文章写作与数值核对有 Codex 协助。个人设计或操作归属以所引记录可以核实的内容为准。

- [GSH 方法与结论范围](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/GSH-GRASP-STABILITY.md#L18-L44)
- [搬运阶段和相对位移的结构化记录](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_gsh/F_transport/F_transport.json)
- [H2 配对统计与残差](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_gsh/H2_confirmatory_block2/H2_confirmatory.json)


## 图表 {#figure}

![同模型运输的 GSH 对照，图中两臂每种策略均覆盖同一批 16 个条件。](figures/h2-transport.png)
