---
title: JCHENG Robotics
subject: 创建者与架构设计者
description: 程科玮创建并负责总体架构的机器人系统生态，连接操作工具、受控执行和历史数据评估。
layout: ecosystem
locale: zh
claim_ids: [G21-ECO-01, PX-01, PX-02, PX-08, G21-STU-01, G21-STU-04, G21-STU-05, G21-STU-08, G21-MOB-01, G21-MEDIA-01, G21-DATA-01, STUDIO-20261213-REVIEW, STUDIO-20261214-BENCH, DATA-20261210-QC, OCM-20261209-DEPTH]
media_ids: [armpi-first-grasp]
dataset_ids: [piper-reference]
---
<div class="ecosystem-overview">
<div class="ecosystem-question">

## 工程问题

我创建了 JCHENG Robotics 并负责总体架构。我定义各仓库的职责、请求和观测的流向，以及试验结果如何追溯到固定版本。在标准网关路径中，我把运动权限集中在 System，操作台、工具和评估通过各自的接口接入。[Baseline 1 冻结记录](https://github.com/JCHENG-Robotics/.github/pull/40)列出了这些接口完成的具体离线集成。

</div>
<div class="ecosystem-architecture">

## 系统架构

{{< ecosystem-flow >}}

</div>
</div>

<div class="ecosystem-modules">

<div class="ecosystem-module">

### Studio {#studio}

**职责与输入输出。** 操作工具通过 System 网关读取状态和诊断信息，也可经该接口提交操作员意图。Studio 记录操作会话，并提供按设备划分的工作区。

**近期进展。** [局域网工作台]({{< relref "/projects/studio#capture-review" >}})把设备、采集和审核连接起来。独立部署的[臂手工作站]({{< relref "/projects/studio#arm-hand" >}})在一套台架上完成了 PiPER X 与 DexHand021 S 联动，仍在核对如何接入统一的运动权限管理。

</div>

<div class="ecosystem-module">

### System 与接口契约 {#system}

**职责与输入输出。** 公共接口定义请求与状态结构。System 接收意图、检查租约和安全条件并仲裁执行。硬件桥接负责发布已接受的运动指令并返回读回状态。

**验证。** 冻结记录确认了一个离线集成基线。组织主页另列出了适用特定平台的实机观测及各自局限。[固定版本的架构与证据](https://github.com/JCHENG-Robotics/.github/blob/3761e40c231d8fa9fe2982837aea7842e7ec69d9/profile/README.md#ecosystem-architecture)。

</div>

<div class="ecosystem-module">

### Benchmark {#benchmark}

**职责与输入输出。** 基准工具读取已声明的测试套件和 JSONL 历史记录，输出含数据来源、指标、阈值与适用范围的报告。

**验证。** 一次历史试验的离线回放检查了分类保留情况。[固定版本的基准工具与限制](https://github.com/JCHENG-Robotics/jcheng-benchmark/tree/d671a9122fe44fca5ac318cdba86a86c28b1ff33) · [案例与记录]({{< relref "/projects/offline-replay" >}})。

</div>

</div>

## 证据边界

离线集成记录的是给定的模块组合。仿真和实机结果仅适用于各自的设置与试验。部署状态与平台限制可参见[组织状态快照](https://github.com/JCHENG-Robotics/.github/blob/3761e40c231d8fa9fe2982837aea7842e7ec69d9/profile/README.md#current-status)。

[浏览 JCHENG Robotics 源码仓库](https://github.com/JCHENG-Robotics)。

## 端到端回放案例

托盘/框架代理历史记录向场景 → 应用 → 技能 → 回放链路提供分类。基准工具按固定套件比较输出分类与输入，报告记录一条试验中四个样本一致。无效单位或结构字段由工具入口检查。此次重跑结果见[回放案例]({{< relref "/projects/offline-replay" >}})。

架构将指令权限与基于文件的评估分开。Studio 快照记录了接口契约不匹配可能限制执行。现有证据支持这些接口与此次回放结果。延迟、实物任务成功或安全性改善的受控对比仍待实验。

## 仓库导航

- **接口、设备与执行**。定义数据结构和设备事实，由运行时检查授权并执行运动。 [Interfaces](https://github.com/JCHENG-Robotics/jcheng-interfaces) · [Devices](https://github.com/JCHENG-Robotics/jcheng-devices) · [System](https://github.com/JCHENG-Robotics/jcheng-system)
- **感知与操作工具**。产生观测与受约束的意图，并为操作人员提供会话和诊断上下文。 [Perception](https://github.com/JCHENG-Robotics/jcheng-perception) · [Studio](https://github.com/JCHENG-Robotics/jcheng-studio) · [Teleop](https://github.com/JCHENG-Robotics/jcheng-teleop) · [Mobile](https://github.com/JCHENG-Robotics/jcheng-mobile)
- **任务与技能集成**。定义任务要求、编排应用步骤，并将技能绑定到设备能力。 [Scenarios](https://github.com/JCHENG-Robotics/jcheng-scenarios) · [Applications](https://github.com/JCHENG-Robotics/jcheng-applications) · [Skills](https://github.com/JCHENG-Robotics/jcheng-skills)
- **模型、数据与回放**。开发操作方法和模型与数据工具，并使用历史输入评估结果。 [Manipulation](https://github.com/JCHENG-Robotics/jcheng-manipulation) · [Simulation](https://github.com/JCHENG-Robotics/jcheng-simulation) · [Learning](https://github.com/JCHENG-Robotics/jcheng-learning) · [Benchmark](https://github.com/JCHENG-Robotics/jcheng-benchmark) · [Research](https://github.com/JCHENG-Robotics/jcheng-research)
- **跨仓集成**。维护兼容关系、版本边界和集成检查覆盖记录。 [Ops](https://github.com/JCHENG-Robotics/jcheng-ops) · [组织架构](https://github.com/JCHENG-Robotics/.github)

## 按范围阅读平台证据 {#platforms}

本次更新于 **2026 年 12 月 15 日**，各平台的验证范围以链接中的测试记录为准。

- **PiPER X · CAN/System 网关 · 受监督的实机执行。** 一次历史托盘入座观测、后续失败重试及坐标/结果修正。[PiPER X 案例]({{< relref "/projects/piper-x-manipulation" >}})。
- **Studio 与 PiPER X。** 12 月 1 日通过 System 网关执行了单关节动作。12 月 14 日的臂手联动使用独立的本地工作站。标准网关路径的轨迹回放仍受命令格式限制。[Studio 案例]({{< relref "/projects/studio" >}})。
- **移动平台 · Orin/Jazzy · 静止启动与仅规划记录。** 该记录不建立运动中导航能力。[固定版本静态报告](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/b9e9a4941012ea1379f7bdd5f07bd90c101af0c9/evidence/20261203_orin_static/README.md)。
- **PiPER 遥操作 · 受限意图 · mock / 仿真。** 现有示例不建立实机遥操作能力。[固定版本范围](https://github.com/JCHENG-Robotics/jcheng-teleop/blob/904d11b3bbaa1d65627248314677c26b67cdd473/README.md)。
- **ArmPi · 历史操作基线 · 已冻结平台。** 下方照片展示历史设备并链接其使用条款。

## 数据与研究路径 {#data-research}

感知提出观测位姿，设备声明和场景描述装置/任务；Teleop 与 Studio 提出操作意图，System 保有运行时权限。Learning 消费录制，Simulation 与 Benchmark 在特定配置下评估，Research 组织假设，Ops 记录工程活动。仓库存在不等于端到端实机部署。[固定版本模块职责](https://github.com/JCHENG-Robotics/.github/blob/3761e40c231d8fa9fe2982837aea7842e7ec69d9/profile/README.md#ecosystem-architecture)。

[数据质检工具]({{< relref "/datasets#batch-review" >}})先抽样，再按逐条审核结果导出录制。[深度图复核]({{< relref "/research#fixture-depth" >}})用仿真画面检查传感偏差对入槽余量估计的影响。

## 关键进展 {#milestones}

日期属于所列报告、标签或合并记录，不追溯核验更新的软件组合。

{{< milestones >}}

## 历史平台：ArmPi

{{< evidence-media "armpi-first-grasp" >}}
