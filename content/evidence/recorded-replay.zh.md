---
title: MuJoCo历史回放分析
date: 2026-12-08
claim_ids:
- G211-MEDIA-MUJOCO-EP08-PLACED
- G211-MEDIA-MUJOCO-EP00-NOT-PLACED
- G211-MEDIA-MUJOCO-SUCCESS-FAILURE-REVIEW
- G211-MEDIA-REPLAY-COVERAGE
- G211-MEDIA-JOINT-RMS
- G211-MEDIA-RELEASE-POINTS
- G211-MEDIA-SUCCESS-FAILURE-TRAJECTORIES
description: MuJoCo历史回放：完整视频结果、关节误差、松手位置与模型箱体轨迹。
---

另见 [PiPER X 托盘抓取与入槽仿真](/evidence/tray-replays/)。下文的历史回放使用不同的模型和判据。

此处分析既有 qpos 仿真回放记录。placed 要求最终记录帧同时满足：双指均不接触箱体、箱体中心在模型内边界且倾角小于15度；picked要求双指接触且底面抬升超过3厘米；dropped表示中心Z小于0.30米。标记可重叠。
## 完整历史回放

{{< evidence-media "mujoco-ep08-placed" >}}
{{< evidence-media "mujoco-ep00-not-placed" >}}
{{< evidence-media "mujoco-success-failure-review" >}}
## 回放覆盖与结果

{{< evidence-media "replay-coverage" >}}
## 关节跟踪误差

{{< evidence-media "joint-rms" >}}
## 重建的松手位置

{{< evidence-media "release-points" >}}
## 已记录箱体轨迹

{{< evidence-media "success-failure-trajectories" >}}
## 独立策略评估失败基线
96条评估记录（48个不同home episode，各重复两次），输入既有观测(real_v1)：reached0、picked0、placed0。输入标签不代表物理执行。协议不同，不与示范回放构造因果性能比较。
