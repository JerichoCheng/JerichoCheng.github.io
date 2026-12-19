---
subject: MuJoCo · PiPER X
title: 托盘抓放仿真
description: 从指尖接触到托盘落座，对照抓稳、打滑和卡在槽沿的情况。
layout: dossier
evidence_modes:
- simulation
claim_ids:
- TRAY-SIM-CYCLE
- TRAY-SIM-TOUCH
- TRAY-SIM-DOCK
- TRAY-SIM-RIM
- TRAY-SIM-PARALLEL
media_ids:
- tray-cycle
- tray-touch
- tray-dock
- tray-rim
- tray-parallel
date: 2026-12-19
---

这五段都是 **MuJoCo 仿真**。前四段使用 DexHand 021S 三指手模型，最后一段使用双指夹爪。它们展示单次动作和对照，无法据此推算实机成功率。

## 完整流程 · 从抓取到松手 {#cycle}

{{< evidence-media "tray-cycle" >}}

仿真给定了起抓位置。搬运后，控制器从同一幅模拟相机画面估计托盘和槽口的相对位置。相机误差、触觉噪声和手指传动偏差都加入了模型。

## 摩擦减小时，托盘会滑多少？ {#touch}

{{< evidence-media "tray-touch" >}}

三组使用同一套闭合和抬升指令。以起抬时的手掌为参照，左侧托盘最终相对下移 0.13 毫米，中间下移 3.12 毫米。右侧手指升起，托盘留在桌上。

## 最后几毫米 · 两种对位方法 {#dock}

{{< evidence-media "tray-dock" >}}

左侧托盘一角碰到槽沿，手指保持夹持。右侧根据托盘与槽口之间的间隙微调位置，触底后松手。画面同步到松手阶段，完整撤手过程见第一段。

## 碰到槽沿后，为什么没有松手？ {#rim}

{{< evidence-media "tray-rim" >}}

这次把图像边缘测量的偏差加入仿真。接触载荷触发了停止条件，托盘没有落到底部，控制器也没有发出松手指令。

## 双指夹爪 · 抬升与空中对位 {#parallel}

{{< evidence-media "tray-parallel" >}}

这一段使用双指平行夹爪和改版指垫。记录覆盖接近、夹持、抬升、横移和空中校正，未执行下放或松手。

## 如何读这些画面 {#method}

青色托盘和浅灰色槽沿经过着色，部分手指半透明，方便观察接触。仿真使用已知的边缘对应关系，部分扰动取自相机记录。画面没有使用实验室实拍视频。

[查看 PiPER X 项目与实机记录](/projects/piper-x-manipulation/)
