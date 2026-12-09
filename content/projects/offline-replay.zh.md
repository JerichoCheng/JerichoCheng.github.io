---
id: offline-replay
title: 机器人离线回放核验
description: 在场景经由应用和技能进入回放后，链路能否保留历史试验记录中的分类？
summary: 我设计并集成了版本化离线回放，保留了同一次记录中四个样本的分类。
status: offline-validated
validation_modes:
- offline
role: 项目开发 · 回放设计、集成与验证
featured: true
weight: 20
period: 2026 年 12 月
last_verified: '2026-12-08'
public_evidence:
- title: 查看历史数据回放报告
  url: https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/8955d47a7a33b87ab04e64c27bce193733055aac/evidence/benchmark_20261206_sgc_e2e_r2/report.md
  kind: result
  pinned_ref: 8955d47a7a33b87ab04e64c27bce193733055aac
  scope: 测试套件、回放结果、输入摘要和局限。数据集保存在仓库外，由哈希标识。
- title: 查看已合并的基准 PR
  url: https://github.com/JCHENG-Robotics/jcheng-benchmark/pull/18
  kind: pull-request
  pinned_ref: 8955d47a7a33b87ab04e64c27bce193733055aac
  scope: 可审查的重跑与可复现性改动，PR 作者为 JerichoCheng。
limitations:
- 一条历史试验
- 数据集外置
- 验证未执行机器人运动
related:
- /ecosystem
- /projects/ros2-pick-place
locale: zh
problem: 在场景与技能接口之间保留历史结果分类。
approach: 固定输入记录和套件，再比较输出分类。
result: 一条历史试验的四个样本均保留原分类。
evidence_level: offline replay
---
## 概览

我设计了历史数据验证，检查分类在场景、应用、技能和回放之间传递时是否变化。冻结套件保留了同一次记录中四个样本的分类。该结果覆盖这条离线映射链路。

## 问题与动机
场景结果经过应用与技能接口时，解释可能发生变化。此集成检查关注下游是否保留输入分类。

## 系统与方法
链路通过场景、应用、技能与回放阶段处理托盘/框架代理记录。测试套件先固定阈值，以摘要标识仓库外的 JSONL 数据集。指标为输出分类与输入记录一致的比例。应用消费端使用尚未接受的候选契约，技能回放结果被显式映射到该候选结构。

## 个人贡献

我将记录的结果映射到候选技能消费者接口，接入评测运行器，并固定输入摘要、套件与报告。自动化会话按所记录的配置执行了复跑。[复跑实现和报告](https://github.com/JCHENG-Robotics/jcheng-benchmark/pull/18)。

## 证据与结果
套件 `sgc-offline-e2e-v1` 使用一条历史试验中的四个样本，预设分类匹配阈值为 1.0。

| 模式 | 条件 | 结果与单位 | 样本范围 |
| --- | --- | --- | --- |
| 离线回放 | 托盘/框架代理；历史输入；固定套件 | 分类匹配 4/4 = 1.0，无量纲比例 | 四个样本，一条试验 |

下方资源提供报告、套件版本与数据摘要，原始记录保存在仓库外。

## 失败案例与局限
报告记录生产端修复后的成功重跑，没有量化早期失败率。试剂瓶/支架任务条件未评估，外部输入的采集过程未核验。规模小且来自同一试验的样本，仅支持使用候选适配器的本次集成检查，不能证明已接受的生态契约之间完成验证。

## 下一步
拟逐次改变一个分类或结构字段，并加入无效输入，分别记录被接受的变化、拒绝输入和分类不一致。公开可复现数据集需要授权与采集说明。
