---
id: studio
title: JCHENG Studio 设备操作台
description: 通过 Studio 操作机械臂与灵巧手，回看双相机录制，并核对设备反馈。
summary: 我开发了 Studio 的设备工作区、采集与审核工具，并在一套台架上验证了 PiPER X 与 DexHand021 S 的联动。
status: in-development
validation_modes:
- offline
- hardware
evidence_modes:
- implementation
- offline
- hardware-readonly
- hardware-execution
role: 项目创建与开发 · 操作台和运行时接口
featured: false
weight: 6
period: 2026 年 11–12 月
last_verified: '2026-12-15'
locale: zh
problem: 如何把机械臂和灵巧手的目标、实际反馈与相机录制对应起来？
approach: 独立的臂手工作站，以及整合设备、采集与审核的局域网工作台。
result: 在一套台架上验证了臂手联动。另一次只读检查加载了两路相机录像。
evidence_level: real-robot execution
claim_ids:
- STUDIO-20261214-BENCH
- STUDIO-20261215-FEEDBACK
- STUDIO-20261213-REVIEW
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
- title: 臂手台架验证范围
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/7548836d6d36b6685ae9b99ba11daf8d410410bd/README.md#piper-x-and-dexhand-bench-evidence-2026-12-14
  kind: hardware-record
  pinned_ref: 7548836d6d36b6685ae9b99ba11daf8d410410bd
  scope: 2026 年 12 月 14 日的单台架记录及与系统运动权限的集成状态。
- title: 局域网工作台
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/f463704578485779e91a0fb7b041d8070e1ab3ac/docs/LAN_WORKBENCH.md
  kind: implementation
  pinned_ref: f463704578485779e91a0fb7b041d8070e1ab3ac
  scope: 设备、采集和跨主机审核的接口及只读检查方法。
- title: 手部反馈恢复
  url: https://github.com/JCHENG-Robotics/jcheng-studio/pull/71
  kind: implementation
  pinned_ref: bd16c7c4c4030cbc6ccfa775bd3718706e3f2e86
  scope: 手动恢复反馈的现场观测与自动恢复逻辑的离线测试。
- title: 操作台源码与状态
  url: https://github.com/JCHENG-Robotics/jcheng-studio/blob/4313f7b35a4f9db631c623b8c38c6319324ca29a/README.md
  kind: source
  pinned_ref: 4313f7b35a4f9db631c623b8c38c6319324ca29a
  scope: 12 月 8 日版本的工作区、诊断、连接与回放范围。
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
- 臂手联动仅在一套台架验证
- AR5 工作区为计划
related:
- /ecosystem
- /projects/piper-x-manipulation
- /research
---
## 概览 {#overview}

我设计并开发了 JCHENG Studio，把设备工作区、操作会话与机器人状态集中到以设备为入口的操作台。在标准网关路径中，我定义了操作请求与 System 执行权限之间的接口，统一呈现当前设备的网关回读及本地诊断记录。

## PiPER X 与 DexHand021 S 联动 {#arm-hand}

我为 Studio 开发了本地臂手工作站，把只读的关节反馈与目标设置分到两个页面。切换页面时保留同一个会话，操作者可以对照机械臂和手指的目标位置与实际读数。

[12 月 14 日的台架测试](https://github.com/JCHENG-Robotics/jcheng-studio/pull/69)记录了六轴机械臂与灵巧手联动到达目标，连续执行动作时无需重连。测试只覆盖这一套台架，尚未测量抓取成功率。工作站服务独立部署，接入系统统一运动权限的工作仍在进行。

手部重启后，操作台有时收不到新的角度读数。我加入了[反馈恢复逻辑](https://github.com/JCHENG-Robotics/jcheng-studio/pull/71)，在设备静止且反馈中断时重新请求数据。现场记录确认手动操作恢复了读数，自动恢复逻辑通过了离线测试。

## 采集与双相机回看 {#capture-review}

我在局域网工作台中连接了设备目录、采集和审核页面。12 月 13 日的[只读检查](https://github.com/JCHENG-Robotics/jcheng-studio/pull/66)读取了四个采集端的状态，并在浏览器里打开 Thor 已有批次的两路相机预览。录制如何抽样、复核与导出，见[离线质检流程]({{< relref "/datasets#batch-review" >}})。

## 软件界面 {#software}
{{< evidence-media "studio-current-overview" >}}

## 问题与动机 {#problem}
操作者需要分清运动请求、测量状态和会话上下文。切换设备或回放时，旧指令与过期诊断不应看起来仍然有效。Studio 围绕设备工作区组织这些信息，而非堆叠互不相连的工具。

## 系统与方法 {#method}
- **设备工作区：** 通过目录与选择器切换当前设备及状态/诊断上下文。AR5 界面仍为计划。
- **操作会话：** 随操作请求与响应保存软件、契约、标定来源，并封存供后续查看。
- **标准网关路径。** 操作请求经过 System 的租约和指令检查，再进入硬件桥接与独立读回。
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

12 月 1 日的单关节动作与 12 月 14 日的臂手联动使用了不同的执行路径。两者都没有验证生产环境的轨迹回放。页面截图来自 12 月 11 日的 Mock 环境。

## 下一步 {#next-steps}
按标准 schema 解决命令结构决策，再重跑完整适配/mock 链路，随后才能进入另行授权的实机评估。诊断示例只使用获准且脱敏的文件，并明确模型与实物范围。
