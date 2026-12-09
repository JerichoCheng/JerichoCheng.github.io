---
id: tw-006
translationKey: tw-006
article_type: engineering-case
topics:
- manipulation
slug: inverse-transform-piper-x
claim_ids:
- PX-05
- TW-006.c02
- PX-03
evidence_modes:
- hardware-execution
- implementation
related_article_ids:
- tw-005
- tw-014
- tw-015
draft: false
title: PiPER X 坐标变换方向错误如何被发现
summary: 十次悬停的回读误差很小，计划目标却整体偏离。用带方向的坐标变换和非零平移回归测试，把跟踪误差与目标映射错误拆开。
locale: zh
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- execution-boundaries
series:
- kinematic-evidence
series_order: 1
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-006
publication_status: approved
author: 程科玮
---
## 跟踪得准，目标仍然可能发错 {#question}

同一静态板附近做了十次悬停。总线关节状态经正运动学得到的 TCP 端点，相对计划目标的平均偏差是 0.399 mm。后来核对坐标链发现，目标映射用了相反方向。那十次任务可以跟紧计划，却无法说明机器人到达了研究者想在单元格坐标系里指定的位置。

这里最容易误判的是比较对象。控制器按照计划位置行动，而报告的误差同样以计划位置作参考。两者共用的系统偏差不会表现为较大的跟踪残差。要判断定位，必须另外核对目标来自哪里，以及它经过了什么变换。

## 用输入和输出给变换命名 {#convention}

用左标表示输出坐标系，右标表示输入坐标系。对于同一个物理点，基座坐标到单元格坐标的存储变换可写成

$$
p_{cell}=R_{cell\leftarrow base}p_{base}+t_{cell\leftarrow base}.
$$

规划器收到的是单元格坐标 $p_{cell}$，需要从这个等式求回 $p_{base}$：

$$
p_{base}=R_{cell\leftarrow base}^{\mathsf T}(p_{cell}-t_{cell\leftarrow base}).
$$

对齐轴的直观例子是，若 $R=I$，正向和平移求逆分别为 $p+t$ 与 $p-t$。把两种方向作用在同一输入，输出相差 $2t$。现场记录把这次计划点偏移描述为基座坐标中 $(112,0,-21.16)\ \mathrm{mm}$。这是这套布置下的计划点误移向量。旋转不恒等时，还要同时检查旋转方向和坐标分量。把变量命名成 `cell_from_base`、`base_from_cell` 直接暴露了这两个条件。

## 误差账本并不共用基准 {#error-separation}

设 $p_q$ 为总线关节回读经过同一模型得到的 TCP 位置，$p_{cmd}$ 为计划目标，$p_{want}$ 为把作者真正想要的目标正确转到基座后的坐标，则

$$
p_q-p_{want}=(p_q-p_{cmd})+(p_{cmd}-p_{want}).
$$

第一个差是记录可算的模型内跟踪量，第二个差是目标构造误差。对向量求模以后，两项也不能简单把报告中的不同统计量直接相加。更重要的是，总线 FK 本身仍依赖工具和运动学模型。即使正确映射后第一个差很小，独立视觉或量具仍需要确认实际物理位置。

| 观测 | 能说明的范围 | 未解决的问题 |
| --- | --- | --- |
| 总线 FK 对计划目标均值 0.399 mm，十次 | 同一批命令与回读的跟踪一致性 | 绝对 TCP 或物体定位 |
| 静态板多次检测重合 | 相同布置下的短期重复性 | 外参偏置或实物在工作区中的位姿 |
| 非零平移测试期望固定基座目标 | 输入、输出坐标约定是否被代码遵守 | 真实工具和外参是否标定准确 |

## 如何让方向错误在代码中可见 {#regression}

合并的修复对存储的 `cell_from_base` 求逆，将单元格悬停点扩成齐次坐标再相乘。最有价值的测试细节是布置中包含非零平移。测试现在断言生成目标平移为 `[0.4405, 0, 0.04842]` m，用 `numpy.allclose` 设置 `atol=1e-6`，相对容差保留默认值。若测试只给单位变换，错误实现和正确实现会得到相同输出。测试同时保留单元格外参部分验证、工具未验证的状态，避免把数学方向检查误写成标定验收。

## 来源与复核 {#sources}

本稿依据上述工程记录和离线材料整理，文章写作与数值核对有 Codex 协助。个人设计或操作归属以所引记录可以核实的内容为准。

- 悬停度量定义与更正 (固定版本见私有证据包)
- [传输路径目标变换](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/ros2_ws/src/jcheng_system_core/jcheng_system_core/transport.py#L350-L355)
- [有平移向量的回归用例](https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/tests/test_transport.py#L138-L151)
- [合并的逆变换补丁](https://github.com/JCHENG-Robotics/jcheng-system/pull/75/files)

- [现有网站的获准范围](https://jerichocheng.github.io/projects/piper-x-manipulation/)


## 证据公开范围 {#evidence-disclosure}

部分历史记录以经审阅的摘要呈现，证据登记保留其确切来源版本。原始定位保存在审阅记录中，公开引文说明可核查的范围。
