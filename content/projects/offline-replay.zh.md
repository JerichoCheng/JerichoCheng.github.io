---
id: offline-replay
title: 机器人离线回放核验
description: 在场景经由应用和技能进入回放后，链路能否保留历史试验记录中的分类？
summary: 用离线回放检查分类是否保留，并在报告中固定数据集标识、测试套件和验证模式。
status: offline-validated
validation_modes: [offline]
role: 提交基准重跑与可复现性 PR；报告注明由自动化会话执行。
featured: true
weight: 20
period: 2026 年 12 月
last_verified: "2026-12-08"
public_evidence:
  - title: 查看历史数据回放报告
    url: https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/8955d47a7a33b87ab04e64c27bce193733055aac/evidence/benchmark_20261206_sgc_e2e_r2/report.md
    kind: result
    pinned_ref: 8955d47a7a33b87ab04e64c27bce193733055aac
    scope: 测试套件、回放结果、输入摘要和局限。数据集保存在仓库外，由哈希标识。
  - title: 查看已合并的基准 PR #18
    url: https://github.com/JCHENG-Robotics/jcheng-benchmark/pull/18
    kind: pull-request
    pinned_ref: 8955d47a7a33b87ab04e64c27bce193733055aac
    scope: 可审查的重跑与可复现性改动，PR 作者为 JerichoCheng。
limitations: [一条历史试验, 数据集外置, 验证未执行机器人运动]
related: [/ecosystem, /projects/ros2-pick-place]
---
## 问题与方法

场景经过应用与技能进入回放时，每个接口都可能改变对结果的解释。测试套件 `sgc-offline-e2e-v1` 先固定判定阈值，再用数据集摘要标识输入记录。

## 个人贡献

我提交了记录重跑与可复现性改动的基准 PR，现已合并。报告将测试执行者注明为自动化 ZCode 会话。该工作属于更大的生态项目，使用其中的场景和技能接口。

## 验证记录

| 模式 | 条件 | 报告结果 |
| --- | --- | --- |
| 离线回放 | 一条历史试验中的四个样本，托盘与框架代理场景，场景 → 应用 → 技能 → 回放 | 四个样本均保留原分类。该集成检查预设阈值为 1.0。 |

## 局限

分类来自输入记录。此试验没有评估试剂瓶与支架任务的成功条件，报告也没有核验外部数据集的采集过程。样本规模和离线条件将结论限定在这一次集成检查。
