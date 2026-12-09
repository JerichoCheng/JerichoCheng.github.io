---
id: tw-007
translationKey: tw-007
article_type: engineering-case
topics:
- manipulation
slug: fixed-grasp-to-visual-feedback
claim_ids:
- PX-06
- TW-007.c02
- TW-007.c03
evidence_modes:
- hardware-readonly
- implementation
related_article_ids:
- tw-006
- tw-010
- tw-023
draft: false
title: 从固定抓取位姿走向视觉反馈
summary: 顶视和腕视能让目标随图像更新，也能跟错对象或失去新观测。早期融合记录说明为什么必须把观测资格放在控制之前。
locale: zh
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- perception-guided-grasping
series:
- contact-and-seating
series_order: 1
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-007
publication_status: approved
author: 程科玮
---
## 位姿可更新之后，哪一条观察值得相信？ {#question}

固定抓取位姿把目标定义在机器人坐标系里。物品移动，程序仍会沿原目标运行。把相机接到这样的程序，第一步是让目标随图像变化。接着，系统需要判断两个视角是否观测了同一个物体，以及没有新图像时是否还可以继续使用上一次的估计。

PiPER X 的托盘原型展示了这两种困难。顶面是半透的，注册深度并不总能给出可靠的托盘表面。颜色掩膜和已知矩形几何可以补足可观测性，但这套解法依赖托盘摆放姿态以及视野。初始观测路径仍然需要资格检查。

## 目标产生的两条路径 {#paths}

| 信号 | 几何处理 | 易错条件 |
| --- | --- | --- |
| 顶视颜色 | 掩膜轮廓，拟合最小面积矩形，以假定高度投到单元格平面 | 托盘倾斜时，高度约束错误；图像矩形的偏航比较粗 |
| 腕视颜色加深度 | 用角点附近注册深度反投影，再用随手臂状态更新的相机位姿变到单元格 | 角点不全、夹爪遮挡和外参时刻不匹配都可能偏移结果 |
| 融合目标 | 检查同物体候选，再根据任务阶段、测量质量和观测协方差赋权 | 两路协方差小仍可能锁住两个不同物体，不能靠加权平均纠正 |

腕视不足三个角点有可用深度时，文档描述了回退到平面单应并扩大协方差、降低分数的行为。这个回退保留了信息，也把质量变化传给下游。它跟凭空填入稳定目标不同。颜色和深度的误差不能都用观测数量表达。程序需要知道候选的来源、估计条件和时间。

## 在静态记录中也会跟错 {#observations}

早期只读验证的一对观测相差约 0.25 m。顶视在看远处托盘，腕视看到了近处夹具。交叉一致性门拒绝了这对值。即使两个算法各自能在画面里找到一个矩形，把这两个位置加权只会产生现场没有的目标。

另一个静态托盘影子流记录了 51 条估计输出，40 条标记为 measured，11 条为 coasted。后者表示当时没有通过资格检查的新融合观测，轨迹仍延用已有状态。最初三条 measured 锁到了另一个亮物。说明「本帧用了测量」和「测到的是目标」需要不同的检验。日志还单独记录了 valid；它和 measured、coasted 的统计用途不同。这 51 条是同一条流的相邻记录，不能用来估算独立检测成功率。

## 观测回路和物体任务的边界 {#limits}

一个可审查的接口至少能表达候选身份、测量时间、置信证据和是否延用预测。下游再依据此信息决定接受、等待或停止。即使视觉目标可靠，末端跟踪也只闭合到给定目标，无法自动证明抓取后托盘姿态保持或释放时进入槽口。

感知文档另有有监督双视角控制会话的文字记录，同时在末尾限制该仓的实机伺服主张。该会话的底层证据未纳入本次核对。这里用实现和只读影子流说明观察链行为，不把会话汇总或影子流当作物理插入验证。腕视深度尺度、外参的绝对一致性以及曝光时间与关节状态的对齐，仍需要分别核验。

## 来源与复核 {#sources}

本稿依据上述工程记录和离线材料整理，文章写作与数值核对有 Codex 协助。个人设计或操作归属以所引记录可以核实的内容为准。

- [感知目标构造与早期双视角报告](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/docs/SERVO_TARGET.md#L36-L58)
- [带候选错误的上机只读核验](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/docs/SERVO_TARGET.md#L78-L97)
- [静态托盘影子流的指标汇总](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/evidence/servo_shadow_20261202/fused_10hz/metrics.json)
- [协方差和视角状态进入跟踪](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/ros2_ws/src/jcheng_perception_core/jcheng_perception_core/tracking.py)
- [半透托盘和深度限制](https://github.com/JCHENG-Robotics/jcheng-perception/blob/d64470b971099464701899d964f20a0d912223ce/README.md#L39-L44)
