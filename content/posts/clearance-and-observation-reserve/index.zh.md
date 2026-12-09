---
id: tw-024
translationKey: tw-024
article_type: data-audit
topics:
- manipulation
slug: clearance-and-observation-reserve
claim_ids:
- G21-OCM-01
- TW-024.c02
- TW-024.c03
- TW-024.c04
evidence_modes:
- offline
related_article_ids:
- tw-010
- tw-022
- tw-038
draft: false
title: 0.50 mm 余隙为何容不下现有观测预算
summary: 几何上能放入并不保证可以根据现有观测决定下降。用编译模型的槽口、冻结端点和扰动复查，计算各侧余量如何被观测预算消耗。
locale: zh
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- contact-aware-manipulation
featured: true
series:
- contact-and-seating
series_order: 6
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-024
publication_status: approved
author: 程科玮
---
## 实际要判定的是扣预算后的余量 {#question}

一个 128 × 86 mm 的水平托盘，如果与 129 × 87 mm 的矩形槽口完全同轴且居中，每轴总余隙是 1.00 mm。到任一侧只有 0.50 mm。若观测资格需要为最不利方向预留约 0.73 mm，几何上放得下仍不能让控制器发出下降指令。此处的 0.50 mm 和误差预算均来自编译后的仿真碰撞模型及已保存的验证记录。

## 用四侧而不是中心距离判断 {#projection}

沿槽坐标任一轴 $i$，令 $s_i^-,s_i^+$ 为槽口两侧，$p_i^-,p_i^+$ 为托盘碰撞盒角点投影包围的最小、最大位置。两侧间隙和该轴的保守余量是

$$
c_i^- = p_i^- - s_i^-,\quad c_i^+ = s_i^+ - p_i^+,\quad
m_i=\min(c_i^-,c_i^+)-u_i.
$$

$u_i$ 是该轴的观测预留量。姿态不平时，角点投影会变化；只看托盘中心和槽中心的距离无法发现一角提前接近槽边。只有两轴 $m_i$ 都大于零，才通过这道几何必要条件，接触和运动阶段仍有各自的判定。

| 量 | 模型记录 |
| --- | --- |
| 水平、居中、同轴的单侧名义余隙 | 0.50 mm |
| 现用观测预算范围 | 0.727–0.738 mm |
| 即使居中仍欠缺的余量 | 0.227–0.238 mm |
| 回放端点 X 轴扣预算后余量 | −0.555 至 −0.481 mm |
| 回放端点 Y 轴扣预算后余量 | −0.257 至 −0.237 mm |

在已有的 13 个时钟验证试次中，8 个到达评估站，来自三个模型场景。逐端点投影五个托盘碰撞盒后，8 个均复现无正余量，13 个来源试次均未发出入槽命令。合并的几何审计还把两个轴的开口总尺寸各假想增加 1.00 mm。仅按原预算有 2/8 个冻结端点双轴为正；再计入 0.10° 角度敏感性界，变为 0/8。这是固定历史观测位姿上的几何敏感性，不是加宽真实夹具后的实验结果。

## 单独看候选传感扰动 {#candidate}

传感扰动是审计时仍开放的仿真 PR #45，不能与已合并的 #44 几何审计合并成一个主线结果。它在五条无接触仿真进场路径留下的视图上，复放深度尺度、零偏、配准平移和遮挡等有限扰动。400 次复放中得到 278 次可用估计。两个单独测试的扰动出现了超界。施加 +1 mm 深度零偏时，40 帧有效观测有 5 帧超出先前经验界。将深度相对 RGB 向右移动一像素时，40 帧有效观测有 8 帧超界。超界均发生在 80 mm 站。按原预算，278 次可用估计均未在双轴取得正余量。

## 经验误差界与命令门禁 {#limits}

经验误差界要回答能否覆盖观测。控制门禁要回答扣除预算后能否放行。前者的反例不代表后者已导致插入。重复使用同一批冻结帧还意味着 400 是评估次数，不是独立采集的物理观测。真实夹具制造误差、传感器标定、接触变形和槽沿几何还没有被这个例子测定。

## 来源与复核 {#sources}

本稿依据上述工程记录和离线材料整理，文章写作与数值核对有 Codex 协助。个人设计或操作归属以所引记录可以核实的内容为准。

- [合并的槽口几何审计](https://github.com/JCHENG-Robotics/jcheng-simulation/pull/44)
- [端点余量及敏感性报告](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/OCM-C5-GEOMETRY-BUDGET.md#L7-L33)
- [编译模型和端点结构化汇总](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/evidence/20261208_ocm_c5_geometry/summary.json)
- [开放的传感扰动候选](https://github.com/JCHENG-Robotics/jcheng-simulation/pull/45)
- [冻结帧扰动候选报告](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/3eeb53ab8764abee73ea2a76b31de3d03ca12f87/docs/OCM-C5-SENSOR-BUDGET-VALIDATION.md#L7-L28)


## 图表 {#figure}

![托盘名义单侧余隙与 8 个存档端点的位姿预算。](figures/clearance.png)
