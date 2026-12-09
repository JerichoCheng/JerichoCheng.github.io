---
id: tw-025
translationKey: tw-025
title: 机器人设备身份如何避免串接错误
summary: 区分设备型号、平台角色、旧别名与实际部署配置，解释系统如何拒绝猜测。
locale: zh
article_type: design-note
topics:
- systems
slug: keeping-robot-identity-stable
claim_ids:
- TW-025.c01
- TW-025.c02
- TW-025.c03
- TW-025.c04
evidence_modes:
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-003
- tw-004
- tw-029
related_project_ids:
- studio
related_research_anchors:
- execution-boundaries
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-025
publication_status: approved
author: 程科玮
---
日志中出现同一个机械臂型号两次时，两条记录可能来自一个双臂平台，也可能被错误地合并到一个实例。把设备名称写得更长不能解决这个问题。JCHENG 的设备索引把型号、组合角色和运行时配置分开，让软件可以先识别宣称的对象，再判断是否知道足够多的事实来使用它。

## 一个名字不足以指向一台部署设备 {#identity}

| 层 | 回答的问题 | 记录中需要保留 |
| --- | --- | --- |
| 型号 | 资料描述哪种设备？ | 注册表 ID 与资料来源 |
| 组合角色 | 这个组件在平台中是哪一部分？ | 平台和角色，或可重复角色的计数 |
| 历史别名 | 旧记录里的名字应如何查询？ | 明确映射以及未能解析时的拒绝 |
| 部署配置 | 这一台运行实例受什么映射和限制约束？ | 系统配置版本、已验证事实及来源 |

以双臂组合为例，两台同型号设备可以承担左臂和右臂两个角色，同时沿用同一个型号登记 ID。应用部署配置前，要核对角色如何对应实体设备、传感器安装和控制器，再分别验证零位与关节符号。这个例子说明型号登记与部署绑定的区别，未描述任何一台实际装机。

## 名称解析为什么要拒绝冲突 {#resolve}

实现先去掉输入周围空白并统一大小写，然后依次查生态 ID、注册表 ID 和别名。加载期检查每个注册的设备有对应身份，发现别名遮蔽保留 ID 就报告问题。一个同时指向两个身份的旧名称应当在加载时成为错误；运行时的优先顺序不能替管理员选择设备。解析找不到匹配时抛出错误，不根据部分字符串匹配临近设备。

这一点解决的是迁移兼容。已有接口、设备型号或历史数据可以保留原来的名称，新的记录再保存解析后的标识。一个日志仍可读取，并不表示根据它已经找到了正确的实机配置。

## 哈希能说明版本，证据能说明适用范围 {#verification}

快照以规范化内容哈希追踪型号资料，有助于区分同名配置在不同时间的内容。快照改变可以触发明确的版本复核。哈希相同只说明被比较的内容一致，不会把厂商资料变成实测。配置要求声明核验级别；一个部分核验的配置也要说明哪些字段仍未知。设备是否达到安装后的关节限位、工作空间或实际方向，需要运行时配置和对应测试。审阅时可以做两个独立核对：比较记录中的解析结果和快照标识，再确认系统部署配置及其已验证范围。

## 证据与复核 {#evidence}

- [旧别名冲突检查](https://github.com/JCHENG-Robotics/jcheng-devices/blob/846f47b1588a25a194addf8fa3511f5cdf76ec4d/src/jcheng_devices/identity.py#L452-L470)
- [Deterministic name resolution](https://github.com/JCHENG-Robotics/jcheng-devices/blob/846f47b1588a25a194addf8fa3511f5cdf76ec4d/src/jcheng_devices/identity.py#L485-L538)
- [Runtime authority and content identity](https://github.com/JCHENG-Robotics/jcheng-devices/blob/846f47b1588a25a194addf8fa3511f5cdf76ec4d/docs/SOURCE_OF_TRUTH.md#L29-L66)
- [Source-of-truth CLI tests](https://github.com/JCHENG-Robotics/jcheng-devices/blob/846f47b1588a25a194addf8fa3511f5cdf76ec4d/tests/test_cli_source_of_truth.py)
- [Claim verification markers](https://github.com/JCHENG-Robotics/jcheng-devices/blob/846f47b1588a25a194addf8fa3511f5cdf76ec4d/docs/PROFILE_SCHEMA.md#L113-L165)

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。
