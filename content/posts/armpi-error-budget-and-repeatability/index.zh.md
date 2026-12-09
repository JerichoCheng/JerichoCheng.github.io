---
id: tw-021
translationKey: tw-021
title: ArmPi 的误差预算为何会在重复性良好时失败
summary: 重复性、执行残差与抓取后放置偏差衡量不同问题。一次试验能顺利抓住方块，整条任务的误差预算仍可能失败。
locale: zh
article_type: data-audit
topics:
- manipulation
slug: armpi-error-budget-and-repeatability
claim_ids:
- TW-021.c01
- TW-021.c02
- TW-021.c03
evidence_modes:
- hardware-task-evaluation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_article_ids:
- tw-035
- tw-038
related_project_ids: []
related_research_anchors:
- contact-aware-manipulation
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-021
publication_status: approved
author: 程科玮
---
机械臂每次回到几乎相同的位置，能据此知道方块放得多准吗？重复性测同一设置下多次结果的离散程度。如果每次都带着共同偏差，离散程度可以很小。回差关注从不同方向接近时，返回的位置是否变化。两者都不包含从感知目标到抓取后重新放下方块的全部偏差。

## 用抓取包络确定预算门槛 {#method}

ArmPi 报告记录了 46 次抓取的偏移扫描，每个测试偏移点两次，每次只沿一个基座轴扰动。以指令中心为零点，夹爪开合轴在 −6 至 +12 mm 内各测试点的两次抓取均通过。取更严格的一侧作为保守的 6 mm 平移门槛，用来比较链路预算。旋转另设 2° 门槛。更换方块或夹具可能改变测得的抓取包络。

报告以 \(E_{RSS}=\sqrt{\sum_j e_j^2}\) 作独立项假设下的聚合，另用 \(E_{sum}=\sum_j |e_j|\) 汇总各项界限。方向性偏差或相关误差会削弱独立项解释。这里许多输入是界限和单场最大值，算出的 RSS 用于预算判断，不能当成本组误差的样本标准差或经验覆盖概率。

## 用对应单位读结果 {#result}

| 量 | 门槛 | RSS | 线性和 |
| --- | ---: | ---: | ---: |
| 链路平移 | 6 mm | 13.325 mm | 24.014 mm |
| 链路旋转 | 2° | 1.858° | 3.322° |
| 加入夹具变动的平移 | 单独报告 | 19.926 mm | 38.829 mm |

平移的两种聚合都超限。旋转的 RSS 合格，线性和超限。夹爪放置项的报告最大值是 11.514 mm，占平移 RSS 平方约 74.7%。这个量记录方块在处理与释放后的实测位移，不能从中隔离出接触这一单独原因。试验每轮重新测量方块，夹具变动因此单独列出，这个处理依赖该链路本身。

![ArmPi 链路误差预算。平移 RSS 13.325 mm、线性和 24.014 mm，限值 6 mm。旋转 RSS 1.858°、线性和 3.322°，限值 2°。](figures/outcome-zh.svg)

## 一轮抓取能说明什么 {#limits}

11 月 20 日的记录写明 20 次均抓住并放回。4.220 mm 的平移均值比较命令目标与通过状态回读推算的末端位置。另一个测量量是 20 次放回后的实际径向位移，均值 3.080 mm、均方根 4.082 mm、最大值 11.514 mm。经验均值汇总的是此次采用校正量的放回试次，预算汇总的是各分项界限。单场最大值无法给出跨场景覆盖率。

进一步定位时可固定目标、接近方向和夹具，在释放前后直接测量方块，再把夹爪接触贡献与机械臂重复性分开。以上结果的范围是记录中的 ArmPi、方块、相机和夹具，不迁移为其他平台的性能。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源 {#sources}

- [ArmPi error budget · completed pipeline and fixture-inclusive figures](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/docs/phase3/ERROR_BUDGET.md#L120-L228)
- ArmPi physical repeatability record (固定版本见私有证据包)
- [ArmPi grasp execution and gripper placement · 20 November](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/evidence/phase3/onsite_20261120/trial_report.md#L1-L30)
