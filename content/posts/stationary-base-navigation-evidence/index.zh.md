---
id: tw-029
translationKey: tw-029
title: 静止底盘能验证导航栈的哪些部分？
summary: 区分静态传感器、实测安装变换、规划器、碰撞监视器及实际运动的验证范围。
locale: zh
article_type: engineering-case
topics:
- systems
slug: stationary-base-navigation-evidence
claim_ids:
- TW-029.c01
- TW-029.c02
- TW-029.c03
- TW-029.c04
evidence_modes:
- hardware-readonly
- implementation
draft: false
layout: writing
TocOpen: true
tags:
- ROS 2
related_article_ids:
- tw-003
- tw-025
related_project_ids: []
related_research_anchors:
- execution-boundaries
date: '2026-12-09'
lastmod: '2026-12-09'
approval_id: tw-029
publication_status: approved
author: 程科玮
---
静止底盘上能收到点云、里程计与地图，意味着多个节点已经连通。规划器能返回一条路径，又增加了一项证据。但是，从这些结果直接推断机器人能够导航，会跳过传感器的安装几何、避障监视器和控制执行。一次 Orin 静态记录很清楚地展示了这个分界。

## 一段静态记录的读法 {#baseline}

| 观察 | 报告中的结果 | 适用范围 |
| --- | --- | --- |
| 激光扫描和 ICP 里程计 | 一段 30 s 静止观测中，两者均为 9.99 Hz | 当时的数据链路和更新频率 |
| ICP 平移离散程度 | 静止时 x、y 标准差分别为 0.46、0.58 mm | 静止输出的变动，不代表移动时的位置误差 |
| 变换 | 应用实测的激光安装几何后，发布的安装变换与配置一致 | 静态坐标关系及加载检查 |
| 规划 | 规划器给出路径并报告 `SUCCEEDED` | 没有启动控制器去执行这条路径 |
| 碰撞监视 | 无外部障碍时仍报告 `STOP` | 当前传感器布置存在自身遮挡 |

最先记录的安装变换还是占位值。团队随后相对于底盘坐标实测扫描中心，更新安装配置和轮廓，再核对发布结果。这个核对能发现配置没有加载或坐标方向写错。它没测底盘运动学参数和臂的外伸范围。单纯把生命周期进入 active 当成几何确认，会遗漏这些问题。

## 为什么规划成功和监视器拒绝可以同时出现 {#self-occlusion}

规划器根据地图构造路径，监视器则检查当前传感器视野。静态报告最初把 STOP 归因于测试挡板，但挡板撤除后仍出现停止信号，因此将诊断修正为传感器被车体自身遮挡。该记录没有重新安装传感器或运动中避障的验证结果。这类静态测试可以在移动前找出持续触发的问题。持续的 STOP 也不足以证明导航成功或给出实测停止距离。

最后关注控制命令能否进入系统。意图映射源码拒绝超出范围或序列不递增的请求，并非把所有输入裁剪成可接受值直接送出。这一审查说明接口使用的收缩策略，仍不证明底盘已接受该意图或控制器已跟踪。实际的里程计漂移、运动中避障和制动，需要另外记录测量方法和相应的运行证据。

## 证据与复核 {#evidence}

- [Stationary Orin baseline](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/589527bba1feabb4a1ff048b6710a3c815aacb7e/evidence/20261203_orin_static/README.md#L27-L41)
- [Machine-readable stationary baseline](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/589527bba1feabb4a1ff048b6710a3c815aacb7e/evidence/20261203_orin_static/baseline.json)
- [Geometry and planner-only observation](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/589527bba1feabb4a1ff048b6710a3c815aacb7e/evidence/20261203_orin_static/README.md#L43-L84)
- [Intent mapper boundary](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/589527bba1feabb4a1ff048b6710a3c815aacb7e/ros2_ws/src/jcheng_mobile_bringup/jcheng_mobile_bringup/intent.py#L138-L200)
- [Intent mapper tests](https://github.com/JCHENG-Robotics/jcheng-mobile/blob/589527bba1feabb4a1ff048b6710a3c815aacb7e/tests/test_intent.py)

Codex 根据所列来源整理证据并撰写本文。原实验、实现与评审的归属以来源记录为准。
