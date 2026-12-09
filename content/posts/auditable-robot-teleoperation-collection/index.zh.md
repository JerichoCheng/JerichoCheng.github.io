---
id: tw-011
translationKey: tw-011
title: 如何设计可审计的机器人遥操作采集
summary: 把人输入、动作意图、实际下发指令和观测拆开记录，才能审查一条遥操作样本来自哪里、代表什么。
locale: zh
article_type: design-note
topics:
- learning
slug: auditable-robot-teleoperation-collection
claim_ids:
- TW-011.c01
- TW-011.c02
- PX-08
- TW-011.c04
evidence_modes:
- implementation
- simulation
- offline
draft: false
layout: writing
TocOpen: true
tags:
- Robot learning
related_article_ids:
- tw-012
- tw-013
- tw-023
related_project_ids:
- piper-x-manipulation
related_research_anchors:
- perception-guided-grasping
series:
- recorded-data
series_order: 1
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-011
publication_status: approved
author: 程科玮
---
机器人遥操作日志里的一行“手臂到达了这里”，可能是手柄请求、限幅后的动作、确实下发的命令，也可能是一条回读状态。把这些量都塞到一个状态向量中，训练程序照样能读；读者却无从判断这条记录是人的选择、系统约束的结果，还是机器人实际发生的变化。采集方案首先要保存这些区别。

## 让每条时间记录保留它的含义 {#streams}

| 流 | 回答的问题 | 一种典型的误读 |
| --- | --- | --- |
| 输入 | 操作者提交了什么被接收的输入？ | 把设备归一化值当成关节角 |
| 动作 | 条件处理和限幅之后，系统打算做什么？ | 把应用动作当成原始意图 |
| 命令 | 实际下发了什么，网关如何响应？ | 把网关接受当成到位 |
| 观测 | 状态是总线量测、命令缓存还是仿真真值？ | 把回显目标当成实际位置 |
| 事件 | 何时发生拒绝、限幅、停止或存储故障？ | 把中断后缺行当成均匀采样 |

Teleop 的采集格式已经把这五种流拆开，并约定 tick ID、单调时刻和时钟标识；有来源时可再记采样时刻。有了 tick ID 可以对齐逻辑事件，不能据此声称相机和总线在同一时刻采样。面向训练的审计还应给出时钟域、偏移估计、偏移不确定度和重采样规则。遇到时间桥接不存在的历史文件，要让缺失状态进入数据卡和筛选逻辑。

## 在转换前固定来源与边界 {#provenance}

采集包先以清单和文件哈希封存，再由下游转换。清单保留格式版本、机器人配置和关节顺序、量纲、标定版本、时钟与任务结果的来源。结果未知时保持未知。环境和动作来源是两个维度：同样是人类输入，可以出现在 Mock、仿真或硬件环境里；对已经存在的记录进行回放也不会产生新的硬件示范。观测真值标签要沿用上游报告，不能在采集端重写。

Mock 路径可以检查写入、校验与故障处理，其观测文件可以为空。该版 Teleop 也通过 ROS 演示程序实现了脚本化仿真采集。真机采集和集成媒体或相机引用仍未实现。另有一个历史回合发布了三个独立呈现的相机视角；保留元数据名称和录制节奏不等于确认实体臂归属、控制来源或相机间同步。这两类资产分别能支持软件采集机制与展现历史观测，不足以互相填补证据缺口。

## 训练数据的准入问题 {#admission}

转换审核时，先问这份动作是否确实下发、状态来自何种测量、图像和状态对齐证据到哪一层、任务结果由谁判定，再决定是否将回合作为示范、软件夹具或评估样本。为派生数据附上原采集哈希和转换版本；若要去重、填补或重排时间，保存逐行映射和原因。发布时还要另核查授权和图像用途。清单、证据分级和权限记录能让使用者快速定位缺失信息，即使原始数据无法分发。

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。

## 来源与证据

- [Teleop capture and provenance contract](https://github.com/JCHENG-Robotics/jcheng-teleop/blob/904d11b3bbaa1d65627248314677c26b67cdd473/docs/DATA_COLLECTION.md#L13-L110)
- [Teleop release scope statement](https://github.com/JCHENG-Robotics/jcheng-teleop/blob/904d11b3bbaa1d65627248314677c26b67cdd473/README.md#L14-L31)
- [Published historical PiPER recording scope](https://github.com/JerichoCheng/JerichoCheng.github.io/blob/64dec597230346d68dcdb8943b8feb706d72d48e/content/evidence/piper-recordings.en.md#L11-L15)
- Recorded dataset lineage and 14-D identity audit (固定版本见私有证据包)
- [已发布的 PiPER 历史相机记录](https://jerichocheng.github.io/evidence/piper-recordings/)

- [现有网站的获准范围](https://jerichocheng.github.io/datasets/)
