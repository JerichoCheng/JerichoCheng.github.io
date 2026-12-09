---
id: tw-003
translationKey: tw-003
title: 跨设备契约如何演进
summary: 从旧动作接口、ROS 与 JSON 校验及已批准的技能数据契约追踪兼容性的含义。
locale: zh
article_type: design-note
topics:
- systems
slug: designing-contracts-across-robot-devices
claim_ids:
- TW-003.c01
- TW-003.c02
- TW-003.c03
- G21-INTF-01
- TW-003.c05
evidence_modes:
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-002
- tw-025
- tw-026
related_project_ids:
- studio
related_research_anchors:
- execution-boundaries
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-003
publication_status: approved
author: 程科玮
---
接收方能解码一条消息，只说明字节或字段形状符合预期。它还要知道角度是多少单位、数据代表观测还是请求、谁允许消费者使用它。这些含义无法从一个名为 `position` 的浮点数推断出来。跨设备接口迁移时，应该为每条兼容性结论标明它验证的是结构、语义还是运行边界。

## 一个迁移涉及三种兼容 {#compatibility}

早期兼容性审计把旧 `ArmMove` 归为学习归档，并指出原来的度语义不会原样进入以弧度、米和秒表达的契约。将旧字段名映射到新字段名，仍然遗漏了 `q_rad = q_deg × π / 180` 这样的语义转换。一个通过 JSON 解析的数值可以导致错误的控制目标。因此，转换应与来源单位、转换位置和验收依据共同记录，避免在两个环节重复转换。

| 核对层 | 示例 | 仍需单独核对 |
| --- | --- | --- |
| 形状 | IDL 消息与 JSON 对应定义和字段名称一致 | 单位、极性、缺省值、排序 |
| 语义 | 角度从度改为弧度，状态显式带来源和验证含义 | 运行时权限、状态是否足够新 |
| 运行边界 | 动作需经过系统授权；技能消费者只读入契约数据 | 实际部署组合、硬件验收 |

仓库里的字段一致性测试比较两组集合，一组是消息定义，另一组是每种消息的属性名。这能在一端改名而另一端遗漏时失败。它不检验同一名称对应的值是否有相同的单位或执行后果，需要语义测试单独覆盖。

## 键存在的含义也要固定版本 {#required}

v0.9.0 的轨迹点案例更细。回放决策记录指出，速度和加速度键是必填的，但数组没有非空约束。所以，省略键与显式提供空数组在 Schema 层结论不同。这个例子说明应把持久契约和执行器面对同一状态时的处理放在一起检查。单看一份接受回报不能推断新版本满足所有运行检查。本文保留的是兼容性判断，没有制作能用于运动的请求。

## 一份契约如何被消费 {#pins}

技能消费者的数据契约在 v0.9.0 中获接纳，在相同版本下可核对 invocation、result 和 provenance 的定义。它不签发系统租约，也不说明某台设备已具备执行能力。审计中的仓库固定版本仍然不一，现有已签名的 ArmPi 部署固定值与较新的开发契约也不同。评审接口改动时，记录契约标签和清单哈希、消费者和运行版本、转换规则及拒绝案例。收到结果后还应核查它是回放、模拟还是一次有证据的实机动作。

## 证据与复核 {#evidence}

- [Historical compatibility audit](https://github.com/JCHENG-Robotics/jcheng-interfaces/blob/cb786d3bdc57bd6d6e4f10cd7d36931e8fd93975/docs/COMPATIBILITY.md#L6-L34)
- [ROS IDL and JSON parity test](https://github.com/JCHENG-Robotics/jcheng-interfaces/blob/cb786d3bdc57bd6d6e4f10cd7d36931e8fd93975/tests/test_idl_parity.py#L9-L24)
- [Accepted interfaces version and dated pins](https://github.com/JCHENG-Robotics/.github/blob/9111e27910a632040270ef58234272fad71cd74f/profile/README.md#L35-L52)
- [Accepted skill-consumer data schema](https://github.com/JCHENG-Robotics/jcheng-interfaces/blob/0dc7f730924fd0a92d8033868240e20337dced95/schemas/skill-consumer.v1.schema.json)
- [Trajectory schema compatibility decision](https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/operations/ST-23-CONTRACT-DECISION.md#L23-L34)
- [Manifest and locking policy](https://github.com/JCHENG-Robotics/.github/blob/9111e27910a632040270ef58234272fad71cd74f/docs/compatibility-matrix.md#L73-L80)

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。
