---
id: studio
title: JCHENG Studio 设备操作台
description: 设备工作区、操作会话与本地诊断资料。
summary: 我设计并开发了 Studio 的设备工作区、操作会话和网关接口。Mock 流程与本地诊断各有验证记录。
status: in-development
validation_modes:
- offline
- hardware
evidence_modes:
- implementation
- hardware-execution
role: 项目创建与开发 · 操作台和运行时接口
featured: false
weight: 6
period: 2026 年 11–12 月
last_verified: '2026-12-08'
locale: zh
problem: 保持设备状态、操作行为与诊断上下文一致。
approach: 设备工作区、操作记录与经 System 检查的意图。
result: 工作区、会话和本地诊断工具，另有一次历史监督单步记录。
evidence_level: real-robot execution
claim_ids:
- G21-STU-01
- G21-STU-02
- G21-STU-03
- G21-STU-04
- G21-STU-05
- G21-STU-06
- G21-STU-07
- G21-STU-08
- STUDIO-20261211-OVERVIEW
- STUDIO-20261211-DEVICES
- STUDIO-20261211-CONTROL
- STUDIO-20261211-CAPTURE
- STUDIO-20261211-TRAJECTORY
- STUDIO-20261211-DIAGNOSTICS
public_evidence:
- title: 操作台源码与状态
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/README.md
  kind: source
  pinned_ref: 4313f7b35a4f9db631c623b8c38c6319324ca29a
  scope: 当前工作区、诊断、连接与回放范围。
- title: 操作会话
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/SESSIONS.md
  kind: method
  pinned_ref: 4313f7b35a4f9db631c623b8c38c6319324ca29a
  scope: 操作/结果来源及本地记录处理。
- title: 历史监督单步记录
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/evidence/20261201_piper_m4/README.md
  kind: hardware-record
  pinned_ref: 4313f7b35a4f9db631c623b8c38c6319324ca29a
  scope: 一次监督会话中的单关节动作，不是任务评估。
- title: 回放准入决策
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/docs/operations/ST-23-CONTRACT-DECISION.md
  kind: limitation
  pinned_ref: 4313f7b35a4f9db631c623b8c38c6319324ca29a
  scope: 当前生产命令结构被固定 schema 拒绝。
- title: 操作台加固改动
  url: https://github.com/JCHENG-Robotics/jcheng-studio/pull/53
  kind: implementation
  pinned_ref: 217f89cfbbb54d23b614b93d3ae3db3ba5dbe83c
  scope: 租约前的 schema 检查及对应实现/测试。
- title: 本地 KIC 诊断改动
  url: https://github.com/JCHENG-Robotics/jcheng-studio/pull/54
  kind: implementation
  pinned_ref: 4313f7b35a4f9db631c623b8c38c6319324ca29a
  scope: 本地文件查看器、PiPER 接入、测试与文档。
limitations:
- 当前轨迹 schema 不匹配
- 历史单关节会话
- AR5 工作区为计划
related:
- /ecosystem
- /projects/piper-x-manipulation
- /research
---
## 概览 {#overview}

我设计并开发了 JCHENG Studio，把设备工作区、操作会话与机器人状态集中到以设备为入口的操作台。我定义了操作请求与 System 执行权限之间的接口，统一呈现当前设备的网关回读及本地诊断记录。

## 软件界面 {#software}
{{< evidence-media "studio-current-overview" >}}

## 问题与动机 {#problem}
操作者需要分清运动请求、测量状态和会话上下文。切换设备或回放时，旧指令与过期诊断不应看起来仍然有效。Studio 围绕设备工作区组织这些信息，而非堆叠互不相连的工具。

## 系统与方法 {#method}
- **设备工作区：** 通过目录与选择器切换当前设备及状态/诊断上下文。AR5 界面仍为计划。
- **操作会话：** 随操作请求与响应保存软件、契约、标定来源，并封存供后续查看。
- **网关意图：** 浏览器/后端请求经过 System 的租约和指令检查，再进入硬件桥接与独立读回。
- **离线诊断：** 在本地解析并检查所选 KIC JSON，保留参考模型范围和 blocker；查看器要求物理标定状态保持 `NO`。

{{< case-flow "studio" >}}

本地文件分支不需要设备连接。会话日志记录操作台请求及收到的响应，与 System 的运动执行记录分开。

## 个人贡献 {#contribution}

我实现了工作区与会话模型，将状态与操作请求接入 System 网关，把回放格式校验放在租约请求前，并开发了本地 KIC 诊断查看器。Mock 回放、网关只读观察与历史单关节点动各自有对应的记录和验证范围。[回放准入](https://github.com/JCHENG-Robotics/jcheng-studio/pull/53) · [本地诊断](https://github.com/JCHENG-Robotics/jcheng-studio/pull/54)。

## 证据与结果 {#results}
{{< evidence-table "证据表 1" >}}

| 能力或记录 | 证据模式 | 实际范围 |
| --- | --- | --- |
| 设备工作区与会话来源 | 实现及 mock 检查 | 当前设备上下文、请求值/测量值与封存操作记录 |
| PiPER 历史单步，2026-12-01 | 监督实机执行 | joint1 增加 0.03 rad、持续 3.0 s，总线确认 COMPLETED；一次会话 |
| 当前轨迹回放准入 | 实现及离线检查 | 生产命令结构无效时，在租约写入前拒绝 |
| 本地 KIC 查看器，2026-12-08 | 实现及浏览器 mock 检查 | 无网关的诊断 JSON 查看；保留范围/blocker；不声明物理标定 |

{{< /evidence-table >}}

历史单步使用其报告指定的软件和契约版本，不能证明当前轨迹构造器通过 schema，也不能证明操作任务成功。

## 工作流界面
{{< evidence-gallery >}}
{{< evidence-media "studio-current-devices" >}}
{{< evidence-media "studio-current-control" >}}
{{< evidence-media "studio-current-capture" >}}
{{< evidence-media "studio-current-trajectory" >}}
{{< evidence-media "studio-current-diagnostics" >}}
{{< /evidence-gallery >}}

## 失败案例与局限 {#limitations}
{{< evidence-table "证据表 2" >}}

| 已观察问题 | 处理与剩余工作 |
| --- | --- |
| 早期一键回放说明与当前命令结构不一致 | 当前固定 schema 拒绝轨迹回放；ST-23 记录尚待协调的选项 |
| 替换文件时可能把旧诊断误当作新报告 | 本地查看器在接受新文件前清除上一份报告状态 |
| 旧运动接口可能形成并行执行路径的印象 | 已固定返回 410；内部 mock 操作继续明确标为仿真 |

{{< /evidence-table >}}

本页不声明当前生产回放已可用。历史单步未测试停止时延、夹爪行为、任务成功或重复运行。已有公开源码标签。本页的Mock截图与历史验证分别说明；不提供获批二进制下载。

## 下一步 {#next-steps}
按标准 schema 解决命令结构决策，再重跑完整适配/mock 链路，随后才能进入另行授权的实机评估。诊断示例只使用获准且脱敏的文件，并明确模型与实物范围。
