---
id: cpu-scheduling-lab
locale: zh
title: CPU Scheduling Lab
description: 视觉任务与 200 Hz 控制循环同时启动时，如何减少控制超时，又不拖慢视觉处理？
summary: 我用 C11 实现了调度模拟器和 Linux 测量程序，在同一台笔记本上比较三种配置，并用离线查看器追踪单个周期的延迟。
role: 项目创建与开发 · 调度模拟、Linux 测量和轨迹分析
problem: 视觉任务和控制循环共用一个核心时，能否减少控制超时？
approach: 在 Linux 上测量三种配置，再用六种调度策略回放相同的工作负载。
result: 视觉任务推迟 1 毫秒后，每 2,400 个控制周期的超时次数从 490 降到 46。
period: 2026 年 12 月
status: offline-validated
validation_modes: [offline, simulation]
evidence_modes: [implementation, offline, simulation]
evidence_level: offline replay
featured: false
weight: 12
last_verified: '2026-12-15'
claim_ids: [CPU-20261214-TIMING]
public_evidence:
- title: 实验结果与复现步骤
  url: https://github.com/JerichoCheng/cpu-scheduling-lab/blob/09e2d8760bc716c7abc07d3cb21a4aedb391533a/README.md
  kind: result
  pinned_ref: 09e2d8760bc716c7abc07d3cb21a4aedb391533a
  scope: 三种配置的 Linux 实测汇总和离线报告生成方法。
- title: 实验设计与时间戳定义
  url: https://github.com/JerichoCheng/cpu-scheduling-lab/blob/09e2d8760bc716c7abc07d3cb21a4aedb391533a/docs/experiment.md
  kind: method
  pinned_ref: 09e2d8760bc716c7abc07d3cb21a4aedb391533a
  scope: 线程负载、测量方法、单周期追踪和模型假设。
- title: 原始样本清单
  url: https://github.com/JerichoCheng/cpu-scheduling-lab/blob/09e2d8760bc716c7abc07d3cb21a4aedb391533a/docs/sample/linux/manifest.json
  kind: data
  pinned_ref: 09e2d8760bc716c7abc07d3cb21a4aedb391533a
  scope: 采集配置、各组执行顺序和样本校验值。
limitations:
- 一台 Linux 笔记本上的合成负载
related: [/projects/offline-replay, /cv]
---
## 实验设计 {#method}

我写了三个 Linux 线程，分别模拟控制、视觉和录制。控制线程每 5 毫秒启动一次，必须在计划启动后的 1 毫秒内完成。视觉线程每 20 毫秒运行一次，录制线程每 10 毫秒计算并写入文件。

我在两个物理核心上比较三种配置。第一种让控制与视觉共用一核。第二种保持分配不变，把视觉任务的计划启动时间和截止时间都推迟 1 毫秒。第三种让控制独占一核，视觉和录制共享另一核。三种配置的运行顺序共有六种排列，每种排列测一组，每次运行两秒。

## 同一台笔记本上的结果 {#results}

下表统计 Linux 实测中超过截止时间才完成的任务。每列的分母是该类任务在六组中的总次数。

{{< evidence-table "三种配置下各线程的超时次数" >}}

| 配置 | 控制 | 视觉 | 录制 |
| --- | ---: | ---: | ---: |
| 控制与视觉共用一核 | 490 / 2,400 | 7 / 600 | 3 / 1,200 |
| 视觉推迟 1 毫秒 | 46 / 2,400 | 6 / 600 | 2 / 1,200 |
| 控制独占一核 | 20 / 2,400 | 600 / 600 | 52 / 1,200 |

{{< /evidence-table >}}

共用一核时，490 次超时的控制任务中，有 469 次的计划启动时间与视觉任务重合。把两者错开后，六组里的控制超时次数都下降了，视觉吞吐量仍为每秒 50 个任务。

让控制线程独占一核后，控制超时次数进一步降到 20，但视觉任务全部超时。视觉平均需要一个核心的 66%，录制需要 35%，两者之和已经超过一个核心的容量，还没算文件写入开销。

## 追踪一个超时周期 {#trace}

我用 C11 写了测量程序和离散事件模拟器，并开发了离线查看器。第四组共用一核时，第 336 号控制任务从计划启动到完成耗时 10.509 毫秒。其中 10.200 毫秒发生在应用记录第一个时间戳之前，任务本身只消耗了 0.301 毫秒的线程 CPU 时间。

在[项目源码](https://github.com/JerichoCheng/cpu-scheduling-lab/blob/09e2d8760bc716c7abc07d3cb21a4aedb391533a/README.md)中运行 `make demo`，打开 `results/demo/index.html`，选择第 4 组和 **Worst cycle**，即可查看这条记录。查看器还能用六种调度策略回放同一组任务。

## 局限 {#limitations}

这里的数字来自一台笔记本上的合成负载。应用时间戳无法单独区分定时器唤醒延迟和运行队列等待。回放模型简化了文件 I/O 等待和线程内部的执行顺序，实机机器人上的控制时延需要单独测量。
