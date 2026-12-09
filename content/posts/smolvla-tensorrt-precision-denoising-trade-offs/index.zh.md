---
id: tw-030
translationKey: tw-030
title: SmolVLA TensorRT：精度路径和去噪步数的取舍
summary: 区分压缩数值路径与改变策略迭代次数两种加速方式：在同一 Orin 历史实验的两个夹具上，吞吐改善的代价不同。
locale: zh
article_type: experiment-report
topics:
- learning
slug: smolvla-tensorrt-precision-denoising-trade-offs
claim_ids:
- TW-030.c01
- TW-030.c02
- TW-030.c03
- TW-030.c04
evidence_modes:
- offline
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-016
- tw-018
related_project_ids: []
related_research_anchors:
- perception-guided-grasping
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-030
publication_status: approved
author: 程科玮
---
把 SmolVLA 的推理时间缩短，有时是在同一个计算目标下换更快的数值路径，有时是在改变模型计算了什么。一次历史 TensorRT 实验用两个固定输入分别考察这两件事。让十步模型更快和让模型只做五步，得到的行为证据不同。

## 先追踪真正的浮点路径 {#precision-path}

旧图虽然以 FP16 导出，注意力内部仍有显式的 FP32 转换。Q 与 K 在矩阵乘法前被上转，旧 RoPE 也会把参与旋转的整条张量转成 FP32。补丁使图中的 Q、K、logits 和 softmax 张量保持 FP16，移除了显式 FP32 上转，保留 RoPE 的位置正弦、余弦在 FP32，再把它们转换到张量 dtype 做旋转。一次尝试因重建的 K/V 投影仍是 FP32，使 Q 和 K 的精度不一致而失败。投影的参数精度也需要核对。计算图中的张量类型不能证明 TensorRT 内核累加器的内部精度。

## 把每个比较配回自己的参考 {#benchmarks}

| 路径 | 输入 1 p50 | 输入 2 p50 | 相对各自十步 eager 参考的最大绝对输出差 |
| --- | ---: | ---: | --- |
| 旧 FP16，10 步 | 105.61 ms | 105.43 ms | 0.01026 / 0.00511 |
| 新 FP16 注意力，10 步 | 99.41 ms | 99.41 ms | 0.01059 / 0.00303 |
| 新 FP16 注意力，5 步 | 82.93 ms | 82.80 ms | 0.13222 / 0.12175 |

输入 1 的十步参考来自 BF16 eager；输入 2 的详细说明明确写的是旧 FP16，尽管 JSON 字段名仍包含 BF16。不能把两项当成同一种参考下的误差。比较新十步引擎与自己的同图 FP16 eager，两个最大绝对差为 0.00614 和 0.00276。这才是更接近“编译与运行路径引入多少差异”的观察，和步数变化分开解释。

同权重的 eager 实现里，五步与十步最大绝对差达到 0.13651 和 0.11988。多出来的差值大于同图数值差，但它的单位仍是输出坐标，无法说明末端偏离了多少厘米或发生了什么任务结果。记录中的决定是构建五步版本，保留十步为默认。

## 时延实验的边界 {#limits}

报告中的整图 CUDA graph 开关对照约为 99.42 与 99.41 ms，测试入口有所不同。这个记录没有显示值得进一步拆图的收益。它和上面的 p50 都是固定输入下的引擎测量，不包含完整控制回路、设备通讯或任务结果。未来若要评价默认策略是否应变，既要控制输入与参照精度，也要让策略在同一任务协议下外显行为差异。本文只复查已有的数值与时延记录。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源与证据

- Historical TensorRT experiment results (固定版本见私有证据包)
- [FP16 attention patch](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261129-smolvla-trt/scripts/fp16_attn_patch.py#L27-L125)
- [Fixture 2 structured result](https://github.com/JCHENG-Robotics/jcheng-research/blob/d5eb1dcbcddec88d7025740a4416aba23ec9e17a/experiments/20261129-smolvla-trt/data/trt_result_fp16_attn_fixture2.json)
- Fixture reference correction and acceptance table (固定版本见私有证据包)


## 证据公开范围 {#evidence-disclosure}

部分历史记录以经审阅的摘要呈现，证据登记保留其确切来源版本。原始定位保存在审阅记录中，公开引文说明可核查的范围。
