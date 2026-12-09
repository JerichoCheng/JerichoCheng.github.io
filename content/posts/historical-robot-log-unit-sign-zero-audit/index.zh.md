---
id: tw-014
translationKey: tw-014
title: 追查历史机器人日志的单位、符号与零位
summary: 利用 PiPER X 历史日志区分可复原的记录编码、仍然含糊的参数，以及只有独立观测才能确认的物理标定。
locale: zh
article_type: data-audit
topics:
- simulation
slug: historical-robot-log-unit-sign-zero-audit
claim_ids:
- TW-014.c01
- G21-KIC-01
- TW-014.c03
- G21-DATA-05
evidence_modes:
- implementation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Kinematics
related_article_ids:
- tw-006
- tw-013
- tw-015
- tw-038
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- replay-reproducibility
series:
- kinematic-evidence
series_order: 2
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-014
publication_status: approved
author: 程科玮
---
当记录中的关节列叫 `joint1.pos`，最危险的做法是直接把它喂给正运动学。列名给了通道身份，却没告诉我们记录器用了度、弧度还是归一化尺度。KIC 的 PiPER X 历史审计展示了一条可复查的路线：先恢复记录器语义，再用限位排除候选，最后保留仍无法从现有观测中识别的参数。

## 从可验证的映射开始 {#hypotheses}

对保留采集清单的 7 维参考回合，记录器给出电机关节的标定区间。对某次会话，归一化原值可先按区间插值到度，再转弧度，与原生序列对齐。KIC 的历史单位消融发现，按归一化值解释的候选能通过这类审计，把原值直接当度或弧度的候选会在限位或基座几何检查中失败。较早的 1127-20 记录没有采集清单；它可借用同类记录器得出有根据的推断，不能凭同一组列名继承参考会话的验证等级。

| 核对层 | 可用依据 | 可以支持 |
| --- | --- | --- |
| 记录编码 | 采集版本、字段、标定范围、原生序列 | 该参考会话的数值转换与对应关系 |
| 模型合理性 | 采用明确单位的限位层和正运动学 | 排除与指定模型或约定冲突的候选 |
| 物理标定 | 同步、独立测得的姿态与外参 | 约束相对于真实坐标系的符号、零偏和 TCP |

候选契约把每个通道的关系写作 `q_SI = sign × scale × q_raw + offset`，并分别记录固件、模型和物理限位。J4 减 5° 在旧审计里会消去 63 条 URDF 限位违规，但这仅表明改过的值更符合那套模型限制。如果实际零位、URDF 上限或坐标定义有一个不准，违规减少也可能由别的因素解释。后来这项偏移没有进入候选契约。夹爪也需要类似处理：归一化命令、模型开度、物理指尖间距与力应有各自字段。

## 双臂记录还缺哪一层身份信息 {#identity}

三套 14 维历史记录有左右前缀，逐臂转换后在被抽查的固件限位下表现合理。其中一套右臂基本不活动，另一套右臂只在部分记录中活动。两组七维数据写进同一行是导出结构，无法独立确认物理左右身份或硬件同步。采用模型默认基座做出的两腕相对位姿，也不提供真实臂间外参。只有将单位、顺序、坐标系、时间和采集身份落实到同一可审阅记录上，才适合推断双臂交接。

对于下一次审计，最值得保存的不是一个“校准通过”的布尔值，而是每个参数的来历和级别。给轨迹附上记录器版本、每关节量纲、限位来源及时间域；给偏移和 TCP 的估计附上独立位姿观测的来源和不确定度。现有 KIC 历史重建与合成求解器试验支持离线检查，仍缺独立观测，物理标定未获验证。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源与证据

- [Candidate canonical kinematic contract](https://github.com/JCHENG-Robotics/jcheng-learning/blob/9af4af2b640e8db07491e9affaa6d3af2d397466/docs/KIC-CANONICAL-KINEMATIC-CONTRACT.md#L15-L94)
- Current dataset semantic and identity audit (固定版本见私有证据包)
- [KIC reconstruction and ablation results](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/KIC-G1.2-REPORT.md#L178-L227)
- [Sign, offset and TCP identifiability report](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/4086ebc098e6b3e7b157d8bd23fb25153563833c/docs/KIC-IDENTIFIABILITY-REPORT.md#L7-L90)

- [现有网站的获准范围](https://jerichocheng.github.io/datasets/)
