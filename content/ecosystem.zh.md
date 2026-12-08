---
title: JCHENG Robotics
subject: 旗舰项目
description: 通过清晰的接口契约和统一的执行边界组织机器人操作，使用独立工具评估历史记录。
layout: ecosystem
---
<div class="ecosystem-overview">
<div class="ecosystem-question">

## 工程问题

各模块独立演进之后，能否追溯一次试验使用的配置、执行链路和结果？JCHENG Robotics 将接口定义、执行、操作工具与评估分开。我提交了[最终整理 Baseline 1 冻结记录的 PR](https://github.com/JCHENG-Robotics/.github/pull/40)，记录离线集成基线的覆盖范围。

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

**验证。** 公开快照记录了 mock 验证和真实网关的只读校验，也记录了回放执行受接口契约限制的情况。[固定版本的 Studio 源码与范围](https://github.com/JCHENG-Robotics/jcheng-studio/tree/217f89cfbbb54d23b614b93d3ae3db3ba5dbe83c)。

</div>

<div class="ecosystem-module">

### System 与接口契约 {#system}

**职责与输入输出。** 公共接口定义请求与状态结构。System 接收意图、检查租约和安全条件并仲裁执行。硬件桥接负责发布已接受的运动指令并返回读回状态。这里描述的是上游系统架构。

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

- **接口与执行。** [契约](https://github.com/JCHENG-Robotics/jcheng-interfaces)和 [System](https://github.com/JCHENG-Robotics/jcheng-system)。
- **操作工具。** [Studio](https://github.com/JCHENG-Robotics/jcheng-studio)。
- **历史证据。** [Benchmark](https://github.com/JCHENG-Robotics/jcheng-benchmark)，固定报告见上方案例。
