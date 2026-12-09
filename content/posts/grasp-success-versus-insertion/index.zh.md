---
id: tw-008
translationKey: tw-008
article_type: experiment-report
topics:
- manipulation
slug: grasp-success-versus-insertion
claim_ids:
- G21-CONTACT-01
- TW-008.c02
- TW-008.c03
evidence_modes:
- simulation
related_article_ids:
- tw-005
- tw-009
- tw-022
- tw-036
draft: false
title: 抓住托盘为何仍可能插不进去
summary: 接触、抓起、准确搬运和入槽是四种验证问题。历史 MuJoCo 记录揭示稳定提升和精密就位之间的毫米级缺口，并注明后来复核的证据边界。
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
series_order: 2
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-008
publication_status: approved
author: 程科玮
---
## 抓起和插入在约束什么？ {#question}

抓起托盘要求夹爪施加足以支撑负载的接触；把它放入紧公差的槽还要求携带时知道托盘相对夹爪的位姿，进场时知道槽口位姿，释放后确认托盘由槽底支撑。把动作串在一个脚本里会掩盖这些不同的验证对象。DTC–CRM 历史 MuJoCo 工程记录逐阶段保存了这些证据，可以看出何时「有接触」仍然不足。

## 每一阶段各自问一个问题 {#stages}

| 阶段 | 判断对象 | 该版本的历史输出 |
| --- | --- | --- |
| 接触 C2 | 夹指与托盘模型是否出现接触对 | 六组摩擦与闭合设定均检测到接触 |
| 提升 C3 | 物体是否离开支撑面并保持 | 六组设定有五组抓起；另一个低摩擦、部分闭合案例有接触却没有有效提升 |
| 搬运 C4 | 托盘本身是否移到槽口附近 | 名义搬运记录的位置误差 7.117 mm |
| 入槽 C5 | 物体是否避开槽沿并最终入槽 | 历史记录见槽沿接触，结果为未就位 |

这组数据的分母是模型里的参数设定。不同的摩擦或闭合指令可以改变接触行为，因此这些行也不能当成同一条件下独立重复的实机抓取。接触对说明碰撞几何与模型确实相遇，无法给出指垫实际夹紧力。

## 为什么移动末端未必修复物体误差 {#pose}

设 $T^B_E$ 是工具相对基座的位姿，$T^E_O$ 是托盘相对工具的位姿。托盘在基座中的位姿为 $T^B_O = T^B_E T^E_O$。若托盘是刚性连接，$T^E_O$ 在移动中不变，调整末端能直接更新托盘目标。在双指夹持中，托盘可能在指垫上偏移，也可能在起抓时已处在偏心位置。就算末端到达计划位姿，乘积的第二项还是未知量。

存档的 C5 纠正记录把工具目标沿 X 方向改了 −3 mm。托盘在该轴的有符号残差从 +3.416 mm 变为 +3.421 mm，只变化了 0.005 mm。要检验托盘是否相对工具移动，还需比对纠正前后的工具实际位姿。槽沿接触和释放后未就位是可用的结果记录，不能据此确定任何一种接触参数是唯一原因。后来 GSH 在另一个基线与对照下，找到了搬运早期的动态位移和起抓偏心，这也说明笼统把偏差归为持续滑移不利于诊断。

从项目设计上，搬运误差、下降前的横向与角度投影、槽沿接触和槽底支撑应分开测量。只有测到托盘本身在槽坐标系的位置与姿态，才可能判断下一步该重新对中、停止，还是已有足够余量继续验证。

## 评审之后如何读数值 {#limits}

报告第十节说明，后来修正了接触力法向分量、槽底和槽沿区分、另一引擎夹爪的初始状态，以及渲染与测量阶段的对齐。现有 JSON 来自更早运行，不能把受影响的力、余隙探针或画面数值认作当前代码重测结果。本稿引用的是仍可定位的旧记录和阶段上的失败现象，没有重新运行模型或测量夹具。实际指垫材质、夹持力与接触变形仍需独立验证。

## 来源与复核 {#sources}

本稿依据上述工程记录和离线材料整理，文章写作与数值核对有 Codex 协助。个人设计或操作归属以所引记录可以核实的内容为准。

- [接触、抓取、搬运、插入分段证据与第十节更正](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/DTC-CRM-C2-C5-CONTACT-EVIDENCE.md#L293-L313)
- 历史 C2/C3 汇总 (固定版本见私有证据包)
- 历史 C4/C5 汇总 (固定版本见私有证据包)
- [GSH 后续动态诊断](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/GSH-GRASP-STABILITY.md#L18-L26)


## 证据公开范围 {#evidence-disclosure}

部分历史记录以经审阅的摘要呈现，证据登记保留其确切来源版本。原始定位保存在审阅记录中，公开引文说明可核查的范围。
