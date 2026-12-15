---
title: 数据集与学习证据
description: PiPER X 录制谱系、质量检查及离线策略训练的范围。
layout: dossier
locale: zh
dataset_ids:
- piper-reference
claim_ids:
- DATA-20261210-QC
- G21-DATA-01
- G21-DATA-02
- G21-DATA-03
- G21-DATA-04
- G21-DATA-05
- G21-LEARN-01
- G21-LEARN-02
- G21-KIC-01
- G211-MEDIA-RETAIL-0811-EP001-FRONT
- G211-DATA-RETAIL
---

我开发了录制数据的转换与追溯检查，按原始帧核对保留记录、状态映射和训练划分。这里公开 PiPER X 参考元数据、离线训练记录的适用范围，以及另一组商超采集的版本元数据和样例。

## 离线抽样与审核导出 {#batch-review}

我为 `jcheng-dataset` 开发了[批次质检工具](https://github.com/JCHENG-Robotics/jcheng-learning/blob/d1517c0f85bd56b29001bfc4c16b6a0f76c74cd2/docs/DATASET-QC.md)。同一版本的数据和相同的抽样参数会产生相同的样本。审核者逐条记录结果后，导出工具会重新核对源数据与审核决定，只将明确通过的录制写入 LeRobot 数据集。导出清单保存审核决定文件的 SHA-256 摘要，可以据此查回当时使用的版本。

[写入测试](https://github.com/JCHENG-Robotics/jcheng-learning/pull/76)从合成数据中选出一条通过审核的录制，生成 8 行 Parquet 记录。正式训练还要单独核对数据来源和训练集划分。下方的 PiPER X 参考数据有独立的审计记录。

## PiPER X 参考录制 {#piper-reference}

{{< dataset-facts "piper-reference" >}}

## 版本与质量控制 {#lineage}

- **参考版本：** 51 条 episode、26,127 个原始帧。
- **原生派生版本：** 同样的 51 条 episode，保留 25,541 帧。这是同一录制的两种表示，不是 102 条独立 episode。
- **移除：** 586 帧，其中 492 帧状态重复、94 帧状态唯一。51 条 episode 的保留状态序列均能对应；5 个唯一状态丢帧发生于夹爪运动阶段。
- **时间：** 派生版本使录制时间轴累计缩短 19.53 秒。状态序列一致并不代表时间采样保持不变。

图像检查每条 episode 抽查了一张原生顶置相机帧。独立传感器同步、物体/任务标签、逐帧图像质量及物理标定不在该检查范围内。[固定版本的完整数据审计](https://github.com/JCHENG-Robotics/jcheng-learning/blob/2ccb42f803775c0a900a9457588fd85d5cd90836/docs/KIC-FULL-DATASET-AUDIT.md)。

## 本体与迁移范围 {#embodiment}

运动学审计区分历史重建、合成求解器检查与独立物理参照。解释策略迁移前，需要统一关节单位、符号、零位、夹爪映射、物理臂身份及坐标系。另外三份历史 14 维数据属于其他家族：其物理左右臂身份、臂间外参及双臂交接语义仍未核验，并非上方 51 条 episode 的参考录制。[运动学一致性记录](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/edc4176776ff4c3157ef58f8489985477b1f7b45/KIC-G1.2-REPORT.md)。

粗粒度任务标签是商品或桌面整理，不提供已确认的托盘入座或试剂搬运目标域评估。[PiPER X 托盘案例]({{< relref "/projects/piper-x-manipulation" >}}) 属于另一份受监督的实机记录。

## 学习记录实际说明什么 {#learning}

**已记录的离线工作。** SmolVLA 训练使用 50 条 episode / 25,153 帧，留出 1 条 episode / 388 帧。报告记录了 8,000 个 microbatch、梯度累积 8 下的 1,000 次优化更新，以及 seed 0 的可复现重跑。单条留出 episode 无法说明广泛泛化能力。[固定版本训练与审计记录](https://github.com/JCHENG-Robotics/jcheng-learning/blob/2ccb42f803775c0a900a9457588fd85d5cd90836/evidence/20261130_m2-formal-train/README.md)。

**评估缺口。** 后续单位审计使旧的混合单位 M2 v2 套件在运行时被拒绝。其聚合量混合了机械臂角度与夹爪距离，因此本页不引用聚合误差或通过阈值。解释策略质量前，需要重新进行单位分离的留出集评估。[单位审计决定](https://github.com/JCHENG-Robotics/jcheng-benchmark/blob/7c221dcfad3de7ad85fbf4aa4ac555fc2b754989/README.md)。

当前没有受控对照证实学习优势或闭环实机任务成功。纯 VLA、视觉伺服与 Hybrid VLA 的拟议比较见[研究方向]({{< relref "/research#perception-guided-grasping" >}})。

## 复用与引用 {#license}

引用元数据时请使用固定版本的审计报告，核验日期为 2026 年 12 月 8 日。此处可供访问的资料包括元数据与所链接的展示片段。原始录制与模型权重的再分发须另行确认许可条款。

[查看研究问题]({{< relref "/research" >}}) · [系统背景]({{< relref "/ecosystem" >}})


## 商超实机采集
五个批次的历史商超采集。数据版本单独列示，与14维PiPER及51条episode参考数据族分别统计。转换可用性与任务成功、泛化效果分开解释。

{{< dataset-facts "retail-collection" >}}

{{< evidence-table "批次元数据核验" >}}

| 批次 | Episode数 | 帧数 |
| --- | ---: | ---: |
| 0806 | 59 | 13,129 |
| 0810 | 140 | 22,379 |
| 0811 | 80 | 45,625 |
| 0812上午 | 80 | 56,281 |
| 0815 | 1 | 308 |

{{< /evidence-table >}}
{{< evidence-media "retail-0811-ep001-front" >}}
六份有效的 native 质量报告各列出 53 项检查，其中 6 项跳过，错误、警告和无结论项目均为 0。视频为其中一段已有录制的展示片段。