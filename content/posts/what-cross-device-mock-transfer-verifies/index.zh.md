---
id: tw-032
translationKey: tw-032
title: 多设备 Mock 迁移到底验证了什么？
summary: 用固定任务图、不同模拟设备与布局的对照区分语义迁移、适配器接入和物理效果。
locale: zh
article_type: experiment-report
topics:
- reproducibility
slug: what-cross-device-mock-transfer-verifies
claim_ids:
- TW-032.c01
- TW-032.c02
- TW-032.c03
- TW-032.c04
evidence_modes:
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Reproducibility
related_article_ids:
- tw-020
- tw-026
related_project_ids:
- offline-replay
related_research_anchors:
- execution-boundaries
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-032
publication_status: approved
author: 程科玮
---
如果同一个排序任务在两种机器人配置中都得到 `SUCCEEDED`，它证明的是任务定义可迁移，还是机器人真的能完成操作？跨设备确定性基线专门检查前一个问题。它用 ArmPi Ultra 与 PiPER X 的 Mock 绑定和两种布局，固定语义之后观察控制流是否仍满足同一判据。

## 先冻结成功条件 {#frozen-semantics}

实验让每个可见物体进入所属类别的站点。任务图沿用同一个顺序：回到起点，对每个物体尝试预抓取、抓取、搬运与放置，然后回到起点。接受函数既要求任务运行返回成功，也要求每个物体的放置完成、释放且最后位置落在对应站点。两种绑定有不同关节数和夹爪参数。布局使用缩放过的试验条件，不是场景库中已有的两套运行时环境。

| 检查 | 分母 | 记录结果 |
| --- | ---: | --- |
| 常规 Mock 任务 | 4 个设备与布局组合 × 每组 10 个种子，每个种子运行 1 次，每次 2 个物体 | 40/40 次运行接受 |
| 预先规定的特殊分类 | 4 组 × 7 种情况 | 28/28 与预期状态匹配 |
| 目录符号解析 | 4 组 × 每组 3 个技能、版本、绑定组合 | 12/12 解析 |

特殊分类匹配可以是正确拒绝，不能与 40 项常规接受相加。80 mm 的边界物体在 ArmPi Mock 触发 `CAPABILITY_UNMET`，在 PiPER Mock 获接受。这个对照说明绑定自己的模型声明参与了分类，不是物理夹爪开口的验证。技能目录解析成功也没有让运行器实际调用技能，原报告明确区分了合同核验和执行。

## 一致的 recipe 哈希暴露了什么 {#layout}

同一设备在两种布局下的 recipe 哈希相同。布局进入预检工作空间和接受状态，却没有用于生成运动。也就是说，两个成功结果没有证明根据场景改变路径。复用现有任务运行器仍需要该实验自己的多物体 builder。Mock 网关返回完成，由确定性物体模型更新持有、位置和释放状态；没有相机、碰撞、接触或摩擦的物理过程。

四个基准组报告的成功比例均为 1.0，每组分母为 10 个常规运行。这个数值越过不了另一个门禁：该基准没有登记阈值，所以总体结论为 inconclusive。不能因为四组都是满值，就事后把阈值改写成已验证。该实验支持任务语义与绑定检查的部分迁移。要进一步判断实机适配，应另行检验真实绑定、依赖布局的规划与独立物体验收，不能用这里的 Mock 数字替代。

## 证据与复核 {#evidence}

- [Cross-device deterministic baseline result](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-hexashell-transfer/result.md#L1-L48)
- [Machine-readable cross-device summary](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-hexashell-transfer/data/mve1-summary.json)
- [Independent denominators and benchmark](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-hexashell-transfer/result.md#L79-L130)
- [Reuse gaps and deterministic outcome model](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261207-hexashell-transfer/result.md#L132-L180)
- [TaskRunner preflight and terminal states](https://github.com/JCHENG-Robotics/jcheng-applications/blob/e8604c17cfc584b68e85f7bb81a06b3ae51d171f/src/jcheng_applications/runner.py#L175-L241)

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。
