---
id: tw-035
translationKey: tw-035
title: 14 个姿态怎样影响低成本机械臂手眼标定
summary: 棋盘能被识别仍可能缺少有效约束。记录中的姿态选择同时检查视野、位置和旋转激励。
locale: zh
article_type: engineering-case
topics:
- manipulation
slug: fourteen-poses-armpi-hand-eye-calibration
claim_ids:
- TW-035.c01
- TW-035.c02
evidence_modes:
- hardware-readonly
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Robotic manipulation
related_article_ids:
- tw-021
- tw-038
related_project_ids: []
related_research_anchors:
- contact-aware-manipulation
series:
- kinematic-evidence
series_order: 4
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-035
publication_status: approved
author: 程科玮
---
手眼求解可以在相机朝向几乎不变时收敛。要确定固定相机与机械臂之间的刚体变换，数据里的机器人和相机相对运动必须能够约束所求参数。相似画面可以帮助在该观察区域平均噪声，却可能继续留下一些弱约束的自由度。

## 判断哪节连杆能改变相机视角 {#setup}

ArmPi 记录中的相机装在第 4 连杆。第 5 关节在相机安装点下游，转动它不会产生新的标定相机视角。最初的序列包括 15 个小偏移姿态。姿态选择使用其中 14 个已验样本的均值作为基座系棋盘估计，文档给出的名义不确定度约为 3 mm 和 0.4°。

设 \({}^B T_L\) 是从连杆到基座的变换，\({}^L T_C\) 是从相机到连杆的安装变换，有 \({}^B T_C={}^B T_L{}^L T_C\)。棋盘固定时，不同图像算出的基座系棋盘位姿应相互一致。绕不同轴产生的相对旋转有助于辨识安装变换。如果采样都在相近视角，即使拟合残差小，也可能仍然病态。

## 选择能看清棋盘且分布足够开的姿态 {#method}

选择器扫描关节 1–4 并固定关节 5。它在模型里投影棋盘四角，对图像留边、距离、入射角和投影面积设限。剩下的姿态用相机位置、视线方向、图像滚转和投影中心组成加权向量。从已有的种子开始，每一步比较候选到最近已选姿态的特征距离，再加上 10⁻⁶ 倍的质量分。这样在距离接近时，留边、棋盘投影面积、距离是否接近筛选区间中点和较小的入射角都会影响取舍。

记录共评估 14,176 个配置，其中包含精确的种子姿态。筛选后剩下 3,093 个候选，从中选出 24 个。筛选要求留边至少 25 px，棋盘距离 0.18–0.60 m，入射角不超过 60°，投影面积至少占图像的 2%。报告也检查了旋转激励与共面性。计算以已有安装变换和名义棋盘位姿为先验，只筛选模型预测的可见性、几何分布和暂定关节范围。选择器未做碰撞检查，不能作为实际执行的安全依据。夹具、相机或标定输入与模型有偏差时，实际照片仍可能不满足。

## 保持两组记录的边界 {#limits}

记录中的 24 姿态方案没有上机执行。后续实物抓取采用另一套面向桌面的 15 姿态标定。已有材料展示的是如何选出约束更丰富的候选。要声称新集合减少实物误差，还需要该集合的观测、独立参考和留出姿态。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源 {#sources}

- [ArmPi calibration pose selection](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/docs/phase2/CALIBRATION_POSES.md#L1-L67)
- [Pose selection output and checks](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/evidence/calibration/20261117/pose_selection/README.md#L20-L49)
- [视角质量评分](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/tools/phase2/calibration_pose_selector.py#L252-L265)
- [姿态选择实现](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/tools/phase2/calibration_pose_selector.py#L369-L392)
- [ArmPi hand–eye calibration](https://github.com/JCHENG-Robotics/jcheng-manipulation/blob/8bd58f23dea03c689ddf17761d075d7eca70d072/docs/phase2/CALIBRATION.md)
