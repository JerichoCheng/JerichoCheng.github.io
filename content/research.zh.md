---
title: 研究方向
description: 连接感知、本体、接触及独立可观测结果的四个研究问题。
layout: dossier
locale: zh
claim_ids:
- OCM-20261209-DEPTH
- PX-02
- G21-DATA-01
- G21-DATA-04
- G21-LEARN-01
- G21-LEARN-02
- G21-KIC-01
- G21-RESEARCH-01
- G21-RESEARCH-02
- G21-RESEARCH-03
- G21-CONTACT-01
- G21-GSH-01
- G21-OCM-01
- G21-REPLAY-PRESERVE
---

我围绕视觉引导操作、数据保真和实际任务结果定义研究问题，开发评估工具、设计对照并分析已有观测。下文链接到各项实验的固定版本。每项拟议方法都说明下一步比较需要哪些测量。

## 感知引导操作与 Hybrid VLA {#perception-guided-grasping}

**动机与问题。** 固定目标位姿无法覆盖物体发生位移后的情况。语义动作选择应在何时交由几何或接触反馈修正？

**假设。** 用 VLA 选择任务阶段，并结合局部闭环修正，可能提高对目标位移的容忍度；目前仍是假设。

**现有证据与结果。** [ROS 2 案例]({{< relref "/projects/ros2-pick-place" >}})记录固定目标的仿真序列。[PiPER X 案例]({{< relref "/projects/piper-x-manipulation" >}})包含受监督的开环托盘操作与一次失败的入座重试。已有离线 SmolVLA 训练记录，当前策略质量评估仍未解决；尚未测得 Hybrid VLA 的优势。

**拟议方法与评估。** 在相同任务、观测、动作限制及相同随机种子的扰动下，比较纯 VLA、传统视觉伺服与 Hybrid VLA。冻结数据划分、计算预算与停止规则。分别记录物理任务结果、物体终点平移误差（mm）、姿态误差（度）、接触失败、干预次数和时延（ms），每项保留试验分母。分别报告仿真组和实物试验组的结果。

**限制与下一门禁。** 参考录制的粗粒度整理标签不提供已确认的托盘插入标签。先定义目标域标签与可观测的成功判据，再预注册配对仿真条件。此处不安排实机比较。

**相关工作。** [Chaumette 与 Hutchinson，*Visual Servo Control, Part I*（2006）](https://doi.org/10.1109/MRA.2006.250573)提供反馈控制术语。[Shukor 等，*SmolVLA*（2025），arXiv:2506.01844v1](https://arxiv.org/abs/2506.01844v1)提供模型家族背景；引用均不代表本地已复现实验结果。

## 数据、本体与可复现回放 {#replay-reproducibility}

**动机与问题。** 状态序列一致仍可能掩盖时间采样或本体映射变化。数据转换及接口迁移之后，哪些属性真正保持？

**假设。** 版本化映射、输入摘要及主动修改的对照记录，可能区分信息保持与检查不敏感。

**现有证据与结果。** [数据审计]({{< relref "/datasets" >}})追踪同一 51 条 episode 家族及过滤后的时间变化。运动学一致性工作区分历史重建与独立物理标定。[原有回放]({{< relref "/projects/offline-replay" >}})保持同一次试验的四个分类结果，尚未测量其对主动修改的敏感性。

**拟议方法与评估。** 将不变对照与单字段变更、无效 schema 配对。分别报告 schema 接受情况、分类差异及时间差异。策略评估中将角误差（rad）与夹爪距离（m）分开，留出独立会话并说明任务覆盖范围。

**限制与下一门禁。** 物理臂身份、臂间外参及独立位姿参照仍未解决。[KIC 报告](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/edc4176776ff4c3157ef58f8489985477b1f7b45/KIC-G1.2-REPORT.md)。下一步先统一本体映射及单位分离的评估，再解释迁移或 Sim-to-Real 质量。

**相关工作。** [Chi 等，*Universal Manipulation Interface*（2024），arXiv:2402.10329v3](https://arxiv.org/abs/2402.10329v3)为连接示范与策略时明确动作表示、时延假设提供背景。

## 规划、执行与可观测结果 {#execution-boundaries}

**动机与问题。** 托盘重试中，指令返回 `COMPLETED`，物体却未入座。什么独立观测能够判定任务完成？

**假设。** 分别记录指令准入、总线状态与任务观测，可能暴露错误完成判定及含糊结果。

**现有证据与结果。** [PiPER 修正记录]({{< relref "/projects/piper-x-manipulation" >}})将物理入座失败与指令完成分开。[Studio]({{< relref "/projects/studio" >}})区分历史单关节动作和当前轨迹 schema 拒绝。[正式托盘盲评记录](https://github.com/JCHENG-Robotics/jcheng-research/blob/c17936ff2d7c9b88557eba94abd541a5ebb84fb0/experiments/20261207-piper-tray-acceptance/result.md)目前没有可评分试验，因而无法估计误报率或召回率。[保持状态研究](https://github.com/JCHENG-Robotics/jcheng-research/blob/c17936ff2d7c9b88557eba94abd541a5ebb84fb0/experiments/20261207-pixel-code-policy/README.md)也缺少独立正负标签及配对的保持状态回放。

**拟议方法与评估。** 在 mock 中固定意图，逐项注入延迟、陈旧或缺失读回，并设置及时读回对照。后续在固定验收定义下独立标注任务观测，分别统计错误完成、超时、拒绝及不可评分结果。

**限制与下一门禁。** 历史观测、合成检查及观测回放不能填充独立物理评估的分母。下一步先定义时钟/来源检查与盲标，再评估任务门禁。

**相关工作。** [Chi 等，*Diffusion Policy*（2023；v5 修订于 2024），arXiv:2303.04137v5](https://arxiv.org/abs/2303.04137v5)提供滚动时域动作生成背景；这里研究的结果核验属于另一个问题。

## 接触感知搬运与入座 {#contact-aware-manipulation}

**动机与问题。** 工具到达目标位姿并不意味着被夹持物体已对齐。抓取偏心、姿态与几何间隙如何影响搬运和入座？

**假设。** 以物体为中心的反馈及实测对齐预算，可能帮助判断插入前应修正还是停止。

**现有证据与结果——仿真 / 离线。** [配对 MuJoCo 研究](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/edc4176776ff4c3157ef58f8489985477b1f7b45/docs/GSH-C5-SEATING-REVIEW.md)在冻结模型条件下检查附加的世界 X 轴姿态反馈项；其定性比较仅适用于该模型。另一份[编译后几何审计](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/edc4176776ff4c3157ef58f8489985477b1f7b45/docs/OCM-C5-GEOMETRY-BUDGET.md)在三个场景的八个终点帧中均未发现正的对齐预算，十三条来源试验中的插入均被阻止。这些是相关的模型观测，不是十三次实机插入。[早期接触模型报告](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/edc4176776ff4c3157ef58f8489985477b1f7b45/docs/DTC-CRM-C2-C5-CONTACT-EVIDENCE.md)第 10 节要求在脚本修正后重跑受影响的历史测量；本页不复用那些数字。

### 深度图偏移与夹具参照 {#fixture-depth}

即使位姿解算通过，深度图与彩色图错开一个像素，也可能让系统高估托盘与槽口之间的余量。我在 MuJoCo 中单独渲染了静态夹具，用三个固定标记的深度作为参照，在解算位姿前检查深度差。

[离线复核报告](https://github.com/JCHENG-Robotics/jcheng-simulation/blob/d050e1e5b023cff7efec913f6e9fb2fcbd78fd41/docs/OCM-C5-FIXTURE-DEPTH-CHECK.md)覆盖 40 帧仿真画面与 13 种输入条件，共 520 组回放。此前有 13 组的余量高估超界，其中 8 组来自深度图右移一个像素，5 组来自深度增加 1 毫米。新检查识别出全部 13 组，40 帧无扰动输入均通过。原有五条仿真路径仍未通过入槽前检查，实物相机标定和实际入槽效果仍待验证。

**拟议方法与评估。** 冻结引擎/模型版本、抓取偏心、摩擦/接触参数与扰动网格。在相同条件下比较以工具和物体为中心的修正，记录物体位姿误差、滑移/接触观测及明确入座结果，区分求解器现象与观测事实。

**限制与下一门禁。** 两项模型研究版本及条件不同，不能合并结果。物理力、摩擦、物体位姿及工装公差均未核验。开展实物比较前，先统一模型几何并建立独立位姿参照。

**相关工作。** [Matthew T. Mason，*Mechanics of Robotic Manipulation*（MIT Press，2001）](https://mitpress.mit.edu/9780262133968/mechanics-of-robotic-manipulation/)提供接触与操作力学的研究背景。

## 按证据门禁推进的路线 {#roadmap}

1. **数据与定义：** 核实映射、时序、目标域标签及独立结果判据。
2. **受控仿真——计划：** 冻结模型/引擎与配对扰动，保留失败和被拒绝的运行。
3. **离线评估——计划：** 单位分离的策略指标、独立留出会话、变更对照与可复现报告。
4. **实机评估（计划）。** 明确工位设置、独立观测和单次试验验收条件。
5. **研究整理——证据之后：** 审查不确定性并准备研究报告。

[公开研究工作区](https://github.com/JCHENG-Robotics/jcheng-research/blob/c17936ff2d7c9b88557eba94abd541a5ebb84fb0/README.md) · [系统与工程案例]({{< relref "/ecosystem" >}})



## 历史回放分析
[MuJoCo videos, outcome definitions and source-based figures / MuJoCo视频、判定口径与源数据图表](/evidence/recorded-replay/)
