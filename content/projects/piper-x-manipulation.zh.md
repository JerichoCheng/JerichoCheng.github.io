---
id: piper-x-manipulation
title: PiPER X 托盘操作与坐标变换
description: 连接 cell 坐标目标、监督运动与实际任务结果。
summary: 我构建了工位坐标目标到受监督执行的搬运链路。托盘记录包含一次就位观察及一次后续未就位重试。
status: in-development
validation_modes:
- hardware
- simulation
- offline
evidence_modes:
- simulation
- hardware-execution
- implementation
role: 项目创建与开发 · 搬运和执行集成
featured: false
weight: 5
period: 2026 年 12 月
last_verified: '2026-12-19'
locale: zh
problem: 连接指定运动与托盘的实际落座结果。
approach: 修正坐标映射，分别记录运动和任务结果。
result: 一次监督入框观察、一次失败复测及具体工程修正。
evidence_level: real-robot execution
claim_ids:
- PX-01
- PX-02
- PX-03
- PX-04
- PX-05
- PX-07
- G211-MEDIA-AFTER_LIFT
- G211-MEDIA-AFTER_PLACE
- G211-MEDIA-AFTER_PLACE_OVERLAY
- TRAY-SIM-DOCK
media_ids:
- after_lift
- after_place
- after_place_overlay
- tray-dock
public_evidence:
- title: 首次监督托盘记录
  url: https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/deploy/piper-cell/evidence/20261201_pick_place/README.md
  kind: hardware-record
  pinned_ref: e5f1fffa5aa7fb85465fc0aadd177f9744ccded5
  scope: 一次使用操作者提供目标的监督托盘会话。
- title: 更正后的托盘复测
  url: https://github.com/JCHENG-Robotics/jcheng-system/blob/e5f1fffa5aa7fb85465fc0aadd177f9744ccded5/deploy/piper-cell/evidence/20261201_tray_retry_pick_place/README.md
  kind: failure-record
  pinned_ref: e5f1fffa5aa7fb85465fc0aadd177f9744ccded5
  scope: 最终经操作者确认的失败结论取代早期图像解释。
- title: 搬运坐标变换修正
  url: https://github.com/JCHENG-Robotics/jcheng-system/pull/75
  kind: implementation
  pinned_ref: 3a23816a49d8852740d7be1b80fbca63cd69709b
  scope: 实际映射与回归改动，不是新的精度结果。
- title: 执行结果传播修正
  url: https://github.com/JCHENG-Robotics/jcheng-system/pull/88
  kind: implementation
  pinned_ref: 5aff9ce38d62eedb49bcddcedea8d835ad31cc06
  scope: 非 COMPLETED 阶段处理，仅离线检查。
limitations:
- 操作者提供目标
- 不同会话不合并成功率
- 尚无重复落座结果
related:
- /ecosystem
- /research
---
## 概览 {#overview}

我构建了 PiPER X 的搬运链路，将工位坐标目标转换后交给 System 的受监督执行接口。我修正了逆变换，并让调用阶段传递未完成的运动结果。实物记录分别保留较早一次就位观察和后续一次未就位重试。

## 问题与动机 {#problem}
运动到达指定终点时，物体仍可能没有对齐。托盘任务因此提出两个不同问题：目标是否表达在正确的坐标系中，以及运动返回值是否对应实际任务结果。

## 系统与方法 {#method}
平台为 PiPER X，操作对象是 128 × 86 mm 托盘与打印接收框。目标来自操作者提供的顶部相机位姿及已知几何。历史流程采用开环放置，没有末端视觉修正。

{{< case-flow "piper-x-manipulation" >}}

搬运修正使用所存 `T_cell_base` 变换的逆矩阵，将 cell 坐标目标映射到 base 坐标。另一项改动令非 `COMPLETED` 运动结果导致该阶段失败。指令完成之后，托盘是否落座仍需独立观察。

## 个人贡献 {#contribution}

我将工位目标接入执行运行时，分别记录命令接纳、运动执行和托盘实测位置。逆变换修正处理工位到机械臂基座的转换方向，阶段结果检查将失败或中断的运动传递到上层任务记录。[坐标变换改动](https://github.com/JCHENG-Robotics/jcheng-system/pull/75) · [阶段结果改动](https://github.com/JCHENG-Robotics/jcheng-system/pull/88)。

## 证据与结果 {#results}
以下记录属于不同会话和检查，不合并为成功率。

{{< evidence-table "证据表 1" >}}

| 记录 | 模式与条件 | 实际结果 | 样本范围 |
| --- | --- | --- | --- |
| 首次托盘任务，2026-12-01 | 监督实机；固定托盘/框架；操作者提供位姿 | 定性记录抓取、搬运、入框与释放 | 一次试验 |
| 后续托盘复测，2026-12-01 | 监督实机；开环放置 | 抓取/抬升完成；放置指令返回 COMPLETED，但最终未入框、未对齐 | 一次多尝试会话；未建立尝试次数分母 |
| 搬运修正 | 代码与离线回归 | 修正反向使用的目标变换 | 没有新的实机精度实验 |
| 结果处理修正 | 代码与离线回归 | 将非 COMPLETED 运动传播为阶段失败 | 没有新的实机任务运行 |

{{< /evidence-table >}}

早期重复悬停记录后来因规划目标变换方向反转而得到修正。总线读回正运动学与错误规划目标的一致性，不能代表绝对定位精度；本页不使用该小误差数值。

## 失败案例与局限 {#limitations}
复测的最终图像最初被误读。来源顶部修订后的失败状态和操作者确认，应优先于下方仍残留的入框表述。因此，指令完成与任务完成分别记录。

这些记录尚未建立可重复落座、夹持力/滑移测量，也未确定物理失准的唯一原因。托盘/框架任务与试剂瓶到支架的转移不同，亦未展示双臂交接。

## 下一步 {#next-steps}
下一次实物评估前，先独立测量 cell/框架变换，定义落座与释放后留持判据，并为每次尝试同时保留指令和任务结果。之后可在相同扰动条件下，比较固定位姿放置与末端视觉修正。

## MuJoCo 仿真对照 {#tray-replay}

这组 DexHand 021S 仿真与上面的实机试验分开记录。请留意左侧托盘底角碰到槽沿时，左右两组手指接下来的动作。

{{< evidence-media "tray-dock" >}}

[查看全部五段仿真，包括指尖滑移、碰边停止和双指夹爪 →](/evidence/tray-replays/)

## 历史静帧
仅对应首次监督试验。以下为局部静帧，后续失败重试保留在上文。
{{< evidence-media "after_lift" >}}
{{< evidence-media "after_place" >}}
{{< evidence-media "after_place_overlay" >}}

[Recorded camera episode / 历史相机片段](/evidence/piper-recordings/) · [Recorded simulation replay / 历史仿真回放](/evidence/recorded-replay/)
