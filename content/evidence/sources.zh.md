---
title: 媒体来源与处理方法
date: 2026-12-08
---

这里列出展示素材对应的证据模式、源文件哈希、处理方法和使用条款。每项素材都标明用于案例的录制片段、图表或软件界面。

## 逐episode关节RMS误差 {#joint-rms}

48条已记录回放，逐关节展示episode RMS的中位数和最大值，单位度。夹爪距离误差另以毫米统计。

模式: `offline_data_analysis`

replay_1123_v2; offline source-result analysis

<details><summary>哈希与处理过程</summary>

- Source SHA256: `31575850faba01d8ce924d5688ec1292eb19a1e104da5eedb1cb6c14c3b8bf55`
- Web SHA256: `576fc7aae0f1fb2eb7b97f48fc2249e560efa03ef4cfd4c9d9b58975bc239ef0`

Offline rendering/encoding only. Resized/compressed derivative; no new experiment.

</details>

## 重建的松手位置 {#release-points}

47个模型坐标系点，依据源关节/夹爪几何重建，不是物理测量。参考内边界属于模型几何；中心在边界内不等于整个物体完全容纳。

模式: `offline_data_analysis`

replay_1123_v2; offline source-result analysis

<details><summary>哈希与处理过程</summary>

- Source SHA256: `31575850faba01d8ce924d5688ec1292eb19a1e104da5eedb1cb6c14c3b8bf55`
- Web SHA256: `76fc45d471219177db7ffc707e6489184ef185b978cbb8804e317c0f71886f92`

Offline rendering/encoding only. Resized/compressed derivative; no new experiment.

</details>

## 回放覆盖与结果 {#replay-coverage}

登记50条，48条完成回放、2条无夹持段。picked42/50、placed36/50、dropped0/50；结果标记可重叠，零掉落不代表安全率。

模式: `offline_data_analysis`

replay_1123_v2; offline source-result analysis

<details><summary>哈希与处理过程</summary>

- Source SHA256: `31575850faba01d8ce924d5688ec1292eb19a1e104da5eedb1cb6c14c3b8bf55`
- Web SHA256: `38dd1d13f369649c11c254ae8879a2e1b619575f9b9d227bedada01b933c6754`

Offline rendering/encoding only. Resized/compressed derivative; no new experiment.

</details>

## 已记录的仿真箱体轨迹 {#success-failure-trajectories}

第8与第0条完整箱体XY/Z记录，不是推断的末端轨迹。展示时间按30fps，原仿真每帧33×1ms步；保留不同片长。

模式: `offline_data_analysis`

replay_1123_v2; offline source-result analysis

<details><summary>哈希与处理过程</summary>

- Source SHA256: `31575850faba01d8ce924d5688ec1292eb19a1e104da5eedb1cb6c14c3b8bf55`
- Web SHA256: `c6e4b7d4443270fb392f4510b8bd43227a27fd383db7290b05360fc28622ec61`

Offline rendering/encoding only. Resized/compressed derivative; no new experiment.

- stored-model-episode-0 SHA256: `ae06d8b4c03bf97ec5ff82ab8304c2d8874620b50bca13cb82612ac0dd576fb6`
- stored-model-episode-8 SHA256: `965f1d900cfaaef6b5bf8d0521b2f91945f8041bb5b963dcfab833266469d7c5`
- 模型轨迹摘要 CSV SHA-256: `4484b32ee500b518f251bac0af191d22244b3a7c0d0934ddc17721e44b329b50`

</details>

## 托盘抬起，目标框位于下方。 {#after_lift}

2026年12月1日首次监督试验的抬升静帧。裁剪保留夹爪、托盘与目标框，移除现场人员及无关桌面细节。仅展示单次观察，不代表重复性或标定精度。

模式: `hardware_observation`

2026-12-01 initial supervised tray trial

<details><summary>哈希与处理过程</summary>

- Source SHA256: `bdcb1c457305ed9325a5e17be0bd2da0d232a6a5706a4f870dcd77a845658314`
- Web SHA256: `2931f651397862fc4d9a3ab27e86149de94f17083cb18565d538239ef3ee35ec`

Task-region crop or existing historical annotation retained; people and unrelated paper details excluded; WebP encoding,metadata stripped.

</details>

## 首次放置后的托盘与张开夹爪。 {#after_place}

同一次首次试验的放置静帧。源会话记录了一次放置与松开；后续失败重试属于独立证据，保留在现有PiPER案例中。

模式: `hardware_observation`

2026-12-01 initial supervised tray trial

<details><summary>哈希与处理过程</summary>

- Source SHA256: `64eb7e12f120b7ed47693441648800e6f32c4513cfe4aad9b88961f3dae15dae`
- Web SHA256: `ef25280613e607edd5f9a6a532d62cd071b638ba29cc855be287f8163f946b78`

Task-region crop or existing historical annotation retained; people and unrelated paper details excluded; WebP encoding,metadata stripped.

</details>

## 放置静帧上的历史投影轮廓。 {#after_place_overlay}

首次放置静帧的既有局部标注。彩色轮廓属于历史图像投影，不是独立测量或装配公差验收。

模式: `hardware_observation`

2026-12-01 initial supervised tray trial

<details><summary>哈希与处理过程</summary>

- Source SHA256: `fbee1833396beba820aea74ca2c59dd39ba3ad2e7f408257665ec2ea0887be26`
- Web SHA256: `8be2595ea231cf48d107192255a4c626a3c209b7e2f104136b71498857bad239`

Task-region crop or existing historical annotation retained; people and unrelated paper details excluded; WebP encoding,metadata stripped.

</details>

## 左腕相机 · 第001条 {#piper-ep001-left_wrist}

标注为PiPER的历史实机录制，第001条episode。相机角色沿用元数据；物理臂身份及控制方式来源尚未核验。多视角候选仅证明索引对齐。

模式: `hardware_observation`

1124-100 / episode001 /785frames /30fps; camera names follow metadata

<details><summary>哈希与处理过程</summary>

- Source SHA256: `f60d9c0cfdc951a0778c383a4eef3f442639aa892f4c3771cbed56b6a2793059`
- Web SHA256: `d3e330875d8a73d50c20bc653a0998fcbd8980c7ab39a472694e703e34abb1d7`

Offline rendering/encoding only. Top-view upper70px background masked; task region retained.; H264/yuv420p/faststart; no audio; metadata stripped; original rate and complete episode retained.

</details>

## 右腕相机 · 第001条 {#piper-ep001-right_wrist}

标注为PiPER的历史实机录制，第001条episode。相机角色沿用元数据；物理臂身份及控制方式来源尚未核验。多视角候选仅证明索引对齐。

模式: `hardware_observation`

1124-100 / episode001 /785frames /30fps; camera names follow metadata

<details><summary>哈希与处理过程</summary>

- Source SHA256: `b0978af9371dabe8fd3860b5e625bc975fc506ea80d38e28561808b15868d04d`
- Web SHA256: `d2823b764892128559172fc34c6966d9df559964d8d5f3bc5e9984d40ab9025c`

Offline rendering/encoding only. Top-view upper70px background masked; task region retained.; H264/yuv420p/faststart; no audio; metadata stripped; original rate and complete episode retained.

</details>

## 顶视角 · 第001条 {#piper-ep001-top}

标注为PiPER的历史实机录制，第001条episode。相机角色沿用元数据；物理臂身份及控制方式来源尚未核验。多视角候选仅证明索引对齐。

模式: `hardware_observation`

1124-100 / episode001 /785frames /30fps; camera names follow metadata

<details><summary>哈希与处理过程</summary>

- Source SHA256: `906ade1d11fc01e4c0816406c7507fc676be073f721f49e7391509450ae26fdc`
- Web SHA256: `1309d2c442b489dd9e45bac65a2487578c51a1eba3748d61192ef2efb244de48`

Offline rendering/encoding only. Top-view upper70px background masked; task region retained.; H264/yuv420p/faststart; no audio; metadata stripped; original rate and complete episode retained.

</details>

## 第0条 · 未placed {#mujoco-ep00-not-placed}

历史示范动作驱动的MuJoCo存储qpos回放。第8/0条保留完整片段并使用同一判据；可选对照中短片结束后保持末帧。placed要求最终记录帧同时满足：箱体中心在模型内沿范围、双指均无接触且倾斜小于15度，不代表整盒完全包含或物理插入。

模式: `simulation_replay`

replay_1123_v2; stored-qpos playback; episodes8/0

<details><summary>哈希与处理过程</summary>

- Source SHA256: `9bb66a4c161d87293c0c6aa79b93f74c04e3a5701713b1ec2b3755f38a106252`
- Web SHA256: `45c0ebda5fb2c6572a4b5c4ce92f11e0114bc7d84ef9a9f66c1c4f42844fe56b`

Offline rendering/encoding only. H264/yuv420p/faststart,noaudio/metadata; fulltwo-viewindependentfilms; optionalcomparisoncropsonevieweach,holdsfinalsuccessframe278frames with ENDlabel; 30fpspresentation vs33msoriginalphysics.

</details>

## 第8条 · placed {#mujoco-ep08-placed}

历史示范动作驱动的MuJoCo存储qpos回放。第8/0条保留完整片段并使用同一判据；可选对照中短片结束后保持末帧。placed要求最终记录帧同时满足：箱体中心在模型内沿范围、双指均无接触且倾斜小于15度，不代表整盒完全包含或物理插入。

模式: `simulation_replay`

replay_1123_v2; stored-qpos playback; episodes8/0

<details><summary>哈希与处理过程</summary>

- Source SHA256: `8dd5bbb55b17d9346781ebe74faf12a5ac91d52cf89a4ee0b510b9f3d9bad497`
- Web SHA256: `4a7b9c7cfa21fed7d4f2d27d78407c88b13c578bfb2d71c0606502f6c835ad68`

Offline rendering/encoding only. H264/yuv420p/faststart,noaudio/metadata; fulltwo-viewindependentfilms; optionalcomparisoncropsonevieweach,holdsfinalsuccessframe278frames with ENDlabel; 30fpspresentation vs33msoriginalphysics.

</details>

## 不同片长的回放对照 {#mujoco-success-failure-review}

历史示范动作驱动的MuJoCo存储qpos回放。第8/0条保留完整片段并使用同一判据；可选对照中短片结束后保持末帧。placed要求最终记录帧同时满足：箱体中心在模型内沿范围、双指均无接触且倾斜小于15度，不代表整盒完全包含或物理插入。

模式: `simulation_replay`

replay_1123_v2; stored-qpos playback; episodes8/0

<details><summary>哈希与处理过程</summary>

- Source SHA256: `feba1d3a8c758f1dc19daeb1c699ad832573b59125d8e211ffecb29e40d337fe`
- Web SHA256: `00661643e5071863482c1ad1f202ffc4d9306db65866707f7665ba872f892f9c`

Offline rendering/encoding only. H264/yuv420p/faststart,noaudio/metadata; fulltwo-viewindependentfilms; optionalcomparisoncropsonevieweach,holdsfinalsuccessframe278frames with ENDlabel; 30fpspresentation vs33msoriginalphysics.

</details>

## 商超采集 · 前视角 {#retail-0811-ep001-front}

2026年8月11日批次的历史实机采集，第001条episode。前视角完整片段，512帧、25fps、20.48秒，保留原时间尺度。展示单一瓶装商品任务的采集过程；数据可用性属于转换质量判断，不代表任务成功率或泛化能力。

模式: `hardware_observation`

2026-08-11 collection /episode001 /512frames /25fps

<details><summary>哈希与处理过程</summary>

- Source SHA256: `b8e755f00e89794e3bccdc88b9d2e5b2d0c4dbd6e1a39637ecf949ea04e99074`
- Web SHA256: `5eaec3708fc94e8946ba30c52a06ab5792dc416da1ccbe2798f3f35f00b92a6f`

Offline rendering/encoding only. Resized/compressed derivative; no new experiment.

</details>

## JCHENG Studio capture界面，保留可见Mock状态。 {#studio-capture}

运行时仍绑定ArmPi模拟时的PiPER档案工作区。采集不可用；遮挡机器、档案与配置细节，保留不可用状态。

模式: `mock_ui`

Existing Playwright Chromium capture; source production build

<details><summary>哈希与处理过程</summary>

- Source SHA256: `bb255d68538716ecf6ebd583ff6b6de2d4230e6d7e2eebdbf8c2ae89ccd52fce`
- Web SHA256: `8306bd9879e6855854cb013c0cacffe6a2347392c754f168c295aab8f115a13d`

Opaque labelled redactions only; no status reconstruction; full interface frame retained, footer added; WebP compression and metadata removal.

</details>

## JCHENG Studio control界面，保留可见Mock状态。 {#studio-control}

Mock反馈且无控制权的关节控制界面。只展示界面结构，不证明机器人运动或现场验收。

模式: `mock_ui`

Existing Playwright Chromium capture; source production build

<details><summary>哈希与处理过程</summary>

- Source SHA256: `e1cfea89713b7c741c4ea20d253476d3e88c3a21861db9b1bb31c92dd1e9185f`
- Web SHA256: `13538e3467ca39b35ab09e4807c28a041d43b3b9015643599ce6e253b25cf12b`

Opaque labelled redactions only; no status reconstruction; full interface frame retained, footer added; WebP compression and metadata removal.

</details>

## JCHENG Studio devices界面，保留可见Mock状态。 {#studio-devices}

合成示例下的设备目录与连接拓扑。遮挡实例标识和端点，保留未知与待核验状态。

模式: `mock_ui`

Existing Playwright Chromium capture; source production build

<details><summary>哈希与处理过程</summary>

- Source SHA256: `e6e018228607d28dde16eb80dbe08569d35005089d2b907ec6e427c6ffcecdb3`
- Web SHA256: `1758b74face5e6f2e7145db074ae551dca9727f5f883d419aef0726af4f7a0c6`

Opaque labelled redactions only; no status reconstruction; full interface frame retained, footer added; WebP compression and metadata removal.

</details>

## JCHENG Studio diagnostics界面，保留可见Mock状态。 {#studio-diagnostics}

Mock模式下的诊断与操作会话界面。遮挡配置细节，保留网关未配置及非执行状态。

模式: `mock_ui`

Existing Playwright Chromium capture; source production build

<details><summary>哈希与处理过程</summary>

- Source SHA256: `0eb2b8e881769cddb4957d6c2757bf7e2c778fdfb3d780c5916160b75332ad37`
- Web SHA256: `0be9b689d0c6fd8b330ead055451f169e84baacdb3e35ad203898f00d6b1f11b`

Opaque labelled redactions only; no status reconstruction; full interface frame retained, footer added; WebP compression and metadata removal.

</details>

## JCHENG Studio overview界面，保留可见Mock状态。 {#studio-overview}

隔离Mock软件运行的总览。遮挡设备标识与相机话题；保留模拟、无控制权及Mock相机标签。

模式: `mock_ui`

Existing Playwright Chromium capture; source production build

<details><summary>哈希与处理过程</summary>

- Source SHA256: `bec8339b3eacae02a3d741117ccb8e47aa29092d9292324050d5075bfae683fe`
- Web SHA256: `682ddb522160041b0adc66ccaaf805a805e005f1f70bb6e3b1287a9fda21be6f`

Opaque labelled redactions only; no status reconstruction; full interface frame retained, footer added; WebP compression and metadata removal.

</details>

## JCHENG Studio trajectory界面，保留可见Mock状态。 {#studio-trajectory}

真实srp.8原生窗口截图：轨迹检查器使用合成示例数据。遮挡标识，保留模拟真值与弧度单位；界面数值不作为研究结果。

模式: `mock_ui`

Existing GTK WebKit capture; srp.8

<details><summary>哈希与处理过程</summary>

- Source SHA256: `7d46ac62c509fdf17b7708970d15a3d60578649970e69974d31acdbc55a4a300`
- Web SHA256: `e1e33cc2f23d5f93fb05df4ea0925d2cc87a33886060baefc2ee2eb5fefb7ef6`

Opaque labelled redactions only; no status reconstruction; full interface frame retained, footer added; WebP compression and metadata removal.

</details>

## 解释与使用范围

既有qpos回放、策略评估与实机执行分别说明。模型坐标系中的松手点是重建坐标。Studio截图展示Mock软件，不作为设备功能验收；图中保留capture-index记录的源身份，不将其当成可公开解析的源码commit。

[Publication terms / 公开使用范围](/media/evidence/RIGHTS.txt)

## 商超元数据谱系 {#retail-collection}

五个LeRobot批次：360条episode、137722帧、25fps。native为同批360条、137522帧，移除200个启动帧。321条Coke/39条Sprite为任务标签分布，不是成功率。

## JCHENG Studio 数据采集工作台，截自隔离 Mock 环境。 {#studio-current-capture}

独立采集工作台显示相机占位画面和批次计划，采集服务未连接。

Mode: `mock_ui`

Chromium on the Studio production build at 5e87868, using an isolated Mock backend, 2026-12-11.

<details><summary>Hashes and processing</summary>

- Source SHA256: `8dc903386a54842f9bcd57389d83a7bf137a2c22a2c6063f04c3e15dc9e795d4`
- Web SHA256: `484b46853bdfa3af866e2fbc4dd06ea3489c146c218e024fd4ddb7471a66e011`

Full 1440 × 960 viewport, encoded as WebP without embedded metadata.

</details>

## JCHENG Studio 关节控制，截自隔离 Mock 环境。 {#studio-current-control}

设备工作区中的关节控制页显示模拟反馈和租约控件。

Mode: `mock_ui`

Chromium on the Studio production build at 5e87868, using an isolated Mock backend, 2026-12-11.

<details><summary>Hashes and processing</summary>

- Source SHA256: `99a9fcbd82d118cec4548627c5da1dd20f7bad28708055061771e37dffa72a8f`
- Web SHA256: `9b0c9a2c380ab5e166b7a4a1cebad80a6493bc21dd0436d3f2c509352b0003b5`

Full 1440 × 960 viewport, encoded as WebP without embedded metadata.

</details>

## JCHENG Studio 设备选择，截自隔离 Mock 环境。 {#studio-current-devices}

设备选择页展示 ArmPi Ultra、PiPER X 和 AR5，以及审核和采集工作台入口。

Mode: `mock_ui`

Chromium on the Studio production build at 5e87868, using an isolated Mock backend, 2026-12-11.

<details><summary>Hashes and processing</summary>

- Source SHA256: `0354992a2a4a0b318448b3bae8e96261fac47e758cf410918753334719427e67`
- Web SHA256: `93511e873c7de43b116109c9067b5f5a37d46e9dc9f864857c361b9f98f00d2c`

Full 1440 × 960 viewport, encoded as WebP without embedded metadata.

</details>

## JCHENG Studio 诊断，截自隔离 Mock 环境。 {#studio-current-diagnostics}

诊断页展示隔离 Mock 运行中的网关和操作会话面板。

Mode: `mock_ui`

Chromium on the Studio production build at 5e87868, using an isolated Mock backend, 2026-12-11.

<details><summary>Hashes and processing</summary>

- Source SHA256: `bab645a622b79c9393f5a4a29e82eabb2a4bf70caf2bbda261ccc6c48411729f`
- Web SHA256: `2d75ef24e40ad9e15197ace152fae3491cdc6ceabe4bfa07284b477aa5cdaf86`

Full 1440 × 960 viewport, encoded as WebP without embedded metadata.

</details>

## JCHENG Studio 设备总览，截自隔离 Mock 环境。 {#studio-current-overview}

新版总览使用深绿色侧栏，并保留可见的 Mock 状态和模拟相机画面。

Mode: `mock_ui`

Chromium on the Studio production build at 5e87868, using an isolated Mock backend, 2026-12-11.

<details><summary>Hashes and processing</summary>

- Source SHA256: `3a387596798396ced0b00c566247e894782bed551bfcf803bb4c9a0e632bae60`
- Web SHA256: `a6d2f12c8cbb3a58cd230cc13d8ea480739037ee4c845977a6c7d114ff66587c`

Full 1440 × 960 viewport, encoded as WebP without embedded metadata.

</details>

## JCHENG Studio 轨迹检查，截自隔离 Mock 环境。 {#studio-current-trajectory}

轨迹检查页展示尚未导入或执行轨迹时的界面。

Mode: `mock_ui`

Chromium on the Studio production build at 5e87868, using an isolated Mock backend, 2026-12-11.

<details><summary>Hashes and processing</summary>

- Source SHA256: `5fe9d06dc397e0776f4f07679e70ece175b258f48c968538e57d7662ea5d524a`
- Web SHA256: `5c88ca6e4cb4d3c2ca61bc616e7f224720c3fd1dec80b7fdeacd0167a7201efc`

Full 1440 × 960 viewport, encoded as WebP without embedded metadata.

</details>

## Studio 完整设备选择界面 {#studio-device-selector-home}

站主提供的完整截图。

## PiPER X 与 DexHand021 S 工作站总览（离线预览） {#studio-piper-dexhand-overview}

在隔离浏览器里渲染 Studio 工作站组件，接口显示未连接。

## PiPER X 与 DexHand021 S 操作页（离线预览） {#studio-piper-dexhand-operate}

在隔离浏览器里渲染 Studio 工作站组件，接口显示未连接。

## 完整流程 · 从抓取到松手 {#tray-cycle}

2026 年 12 月 19 日，MuJoCo 3.17.0 离线仿真。视频为每秒 30 帧的无声回放。

15.6 秒，原速。托盘接触槽底后，三指松开。手撤离时，托盘留在槽内。 仿真给定了起抓位置。搬运后，控制器从同一幅模拟相机画面估计托盘和槽口的相对位置。相机误差、触觉噪声和手指传动偏差都加入了模型。

轨迹 SHA-256

- `4576c0298de65fe0146399d735070b5eae58f4eed35ea3b37d47f055d9dca554`

[返回回放](/evidence/tray-replays/#cycle)

## 摩擦减小时，托盘会滑多少？ {#tray-touch}

2026 年 12 月 19 日，MuJoCo 3.17.0 离线仿真。视频为每秒 30 帧的无声回放。

8.4 秒，0.625 倍速。由左到右，接触摩擦系数 μ 依次为 0.30、0.175、0.08。圆点表示受力的指尖接触位置。 三组使用同一套闭合和抬升指令。以起抬时的手掌为参照，左侧托盘最终相对下移 0.13 毫米，中间下移 3.12 毫米。右侧手指升起，托盘留在桌上。

轨迹 SHA-256

- `75cd00a51b7c554aadbb6db5876d2024b255637f70a8b93bc0a4fb20ce45c214`
- `7da1959ff7ccd39e1513ab9befa29b206ad96bd1065894098a3b5708953353f7`
- `b2f6c608710da6a0a8cc5fc4169c5ce9c8beec4a2661a5a58dbef026c14d1595`

[返回回放](/evidence/tray-replays/#touch)

## 最后几毫米 · 两种对位方法 {#tray-dock}

2026 年 12 月 19 日，MuJoCo 3.17.0 离线仿真。视频为每秒 30 帧的无声回放。

8.4 秒，半速。左侧按基座坐标对位，右侧增加同画面相对校正。两次仿真使用同一组扰动。红点标出槽沿接触。 左侧托盘一角碰到槽沿，手指保持夹持。右侧根据托盘与槽口之间的间隙微调位置，触底后松手。画面同步到松手阶段，完整撤手过程见第一段。

轨迹 SHA-256

- `d8c341dfbc99b3abffce75a220e3e0700d7635d16ed4d50f8146666df8239c8c`
- `bf8e41a1314ddc898db1bf307909c34a4b9d516e5bcfb74e2859d6950db2ab82`

[返回回放](/evidence/tray-replays/#dock)

## 碰到槽沿后，为什么没有松手？ {#tray-rim}

2026 年 12 月 19 日，MuJoCo 3.17.0 离线仿真。视频为每秒 30 帧的无声回放。

8 秒，四分之一速度。红点标出托盘与槽沿受力最大的接触位置。 这次把图像边缘测量的偏差加入仿真。接触载荷触发了停止条件，托盘没有落到底部，控制器也没有发出松手指令。

轨迹 SHA-256

- `f7cc7afc5f9214ab57cee6d581211e30bb3a1eb2e0022d4c9184a99b873cba7d`

[返回回放](/evidence/tray-replays/#rim)

## 双指夹爪 · 抬升与空中对位 {#tray-parallel}

2026 年 12 月 19 日，MuJoCo 3.17.0 离线仿真。视频为每秒 30 帧的无声回放。

约 8.5 秒，原速。双指夹爪在槽口上方调整位置，回放止于悬停。 这一段使用双指平行夹爪和改版指垫。记录覆盖接近、夹持、抬升、横移和空中校正，未执行下放或松手。

轨迹 SHA-256

- `abf8eba2f44669476f9b3f50a509e1a36657158aed24c2993a7ddf0364fa2f26`

[返回回放](/evidence/tray-replays/#parallel)
