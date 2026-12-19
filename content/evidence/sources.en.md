---
title: Sources and media methods
date: 2026-12-08
---

This page documents display assets, their evidence modes, source hashes, processing methods and reuse terms. Each entry identifies the recording, chart or software view used in the associated case.

## Per-episode joint RMS error {#joint-rms}

Across 48 recorded replay episodes; median and maximum per joint in degrees. Gripper distance error is a separate measure in millimetres.

Mode: `offline_data_analysis`

replay_1123_v2; offline source-result analysis

<details><summary>Hashes and processing</summary>

- Source SHA256: `31575850faba01d8ce924d5688ec1292eb19a1e104da5eedb1cb6c14c3b8bf55`
- Web SHA256: `576fc7aae0f1fb2eb7b97f48fc2249e560efa03ef4cfd4c9d9b58975bc239ef0`

Offline rendering/encoding only. Resized/compressed derivative; no new experiment.

</details>

## Reconstructed release locations {#release-points}

47 model-frame points reconstructed from source joint/gripper geometry, not physical metrology. Inner reference bounds are model geometry; centre-in-bounds does not establish whole-object containment.

Mode: `offline_data_analysis`

replay_1123_v2; offline source-result analysis

<details><summary>Hashes and processing</summary>

- Source SHA256: `31575850faba01d8ce924d5688ec1292eb19a1e104da5eedb1cb6c14c3b8bf55`
- Web SHA256: `76fc45d471219177db7ffc707e6489184ef185b978cbb8804e317c0f71886f92`

Offline rendering/encoding only. Resized/compressed derivative; no new experiment.

</details>

## Recorded replay coverage and outcomes {#replay-coverage}

50 registered episodes;48 replayed,2 without a grasp segment. Picked42/50,placed36/50,dropped0/50; outcome flags overlap and zero drops is not a safety result.

Mode: `offline_data_analysis`

replay_1123_v2; offline source-result analysis

<details><summary>Hashes and processing</summary>

- Source SHA256: `31575850faba01d8ce924d5688ec1292eb19a1e104da5eedb1cb6c14c3b8bf55`
- Web SHA256: `38dd1d13f369649c11c254ae8879a2e1b619575f9b9d227bedada01b933c6754`

Offline rendering/encoding only. Resized/compressed derivative; no new experiment.

</details>

## Recorded simulated box trajectories {#success-failure-trajectories}

Complete box XY/Z records for episodes 8 and0, not inferred end-effector paths. Presentation time30 fps; source physics used33 × 1 ms steps per frame. Unequal durations remain visible.

Mode: `offline_data_analysis`

replay_1123_v2; offline source-result analysis

<details><summary>Hashes and processing</summary>

- Source SHA256: `31575850faba01d8ce924d5688ec1292eb19a1e104da5eedb1cb6c14c3b8bf55`
- Web SHA256: `c6e4b7d4443270fb392f4510b8bd43227a27fd383db7290b05360fc28622ec61`

Offline rendering/encoding only. Resized/compressed derivative; no new experiment.

- stored-model-episode-0 SHA256: `ae06d8b4c03bf97ec5ff82ab8304c2d8874620b50bca13cb82612ac0dd576fb6`
- stored-model-episode-8 SHA256: `965f1d900cfaaef6b5bf8d0521b2f91945f8041bb5b963dcfab833266469d7c5`
- Model trajectory summary CSV SHA-256: `4484b32ee500b518f251bac0af191d22244b3a7c0d0934ddc17721e44b329b50`

</details>

## Tray held above the receiving frame. {#after_lift}

Historical lift still, initial supervised trial, 1 December 2026. Crop retains gripper,tray and target frame; people and unrelated table details removed. One observation, not repeatability or calibrated accuracy.

Mode: `hardware_observation`

2026-12-01 initial supervised tray trial

<details><summary>Hashes and processing</summary>

- Source SHA256: `bdcb1c457305ed9325a5e17be0bd2da0d232a6a5706a4f870dcd77a845658314`
- Web SHA256: `2931f651397862fc4d9a3ab27e86149de94f17083cb18565d538239ef3ee35ec`

Task-region crop or existing historical annotation retained; people and unrelated paper details excluded; WebP encoding,metadata stripped.

</details>

## Tray and open gripper after the initial placement. {#after_place}

Historical placement still from the same initial trial. The source session records one placement and release; subsequent failed retries are separate evidence in the existing PiPER case.

Mode: `hardware_observation`

2026-12-01 initial supervised tray trial

<details><summary>Hashes and processing</summary>

- Source SHA256: `64eb7e12f120b7ed47693441648800e6f32c4513cfe4aad9b88961f3dae15dae`
- Web SHA256: `ef25280613e607edd5f9a6a532d62cd071b638ba29cc855be287f8163f946b78`

Task-region crop or existing historical annotation retained; people and unrelated paper details excluded; WebP encoding,metadata stripped.

</details>

## Historical projected outlines on the placement still. {#after_place_overlay}

Existing cropped annotation of the initial placement still. Colored outlines are historical image projections, not an independent measurement or a tolerance acceptance test.

Mode: `hardware_observation`

2026-12-01 initial supervised tray trial

<details><summary>Hashes and processing</summary>

- Source SHA256: `fbee1833396beba820aea74ca2c59dd39ba3ad2e7f408257665ec2ea0887be26`
- Web SHA256: `8be2595ea231cf48d107192255a4c626a3c209b7e2f104136b71498857bad239`

Task-region crop or existing historical annotation retained; people and unrelated paper details excluded; WebP encoding,metadata stripped.

</details>

## Left-wrist camera · episode 001 {#piper-ep001-left_wrist}

Historical PiPER-labelled hardware recording, episode 001. Camera roles follow metadata; physical arm identity and control provenance remain unverified. Multi-view candidate is index-aligned only.

Mode: `hardware_observation`

1124-100 / episode001 /785frames /30fps; camera names follow metadata

<details><summary>Hashes and processing</summary>

- Source SHA256: `f60d9c0cfdc951a0778c383a4eef3f442639aa892f4c3771cbed56b6a2793059`
- Web SHA256: `d3e330875d8a73d50c20bc653a0998fcbd8980c7ab39a472694e703e34abb1d7`

Offline rendering/encoding only. Top-view upper70px background masked; task region retained.; H264/yuv420p/faststart; no audio; metadata stripped; original rate and complete episode retained.

</details>

## Right-wrist camera · episode 001 {#piper-ep001-right_wrist}

Historical PiPER-labelled hardware recording, episode 001. Camera roles follow metadata; physical arm identity and control provenance remain unverified. Multi-view candidate is index-aligned only.

Mode: `hardware_observation`

1124-100 / episode001 /785frames /30fps; camera names follow metadata

<details><summary>Hashes and processing</summary>

- Source SHA256: `b0978af9371dabe8fd3860b5e625bc975fc506ea80d38e28561808b15868d04d`
- Web SHA256: `d2823b764892128559172fc34c6966d9df559964d8d5f3bc5e9984d40ab9025c`

Offline rendering/encoding only. Top-view upper70px background masked; task region retained.; H264/yuv420p/faststart; no audio; metadata stripped; original rate and complete episode retained.

</details>

## Top camera · episode 001 {#piper-ep001-top}

Historical PiPER-labelled hardware recording, episode 001. Camera roles follow metadata; physical arm identity and control provenance remain unverified. Multi-view candidate is index-aligned only.

Mode: `hardware_observation`

1124-100 / episode001 /785frames /30fps; camera names follow metadata

<details><summary>Hashes and processing</summary>

- Source SHA256: `906ade1d11fc01e4c0816406c7507fc676be073f721f49e7391509450ae26fdc`
- Web SHA256: `1309d2c442b489dd9e45bac65a2487578c51a1eba3748d61192ef2efb244de48`

Offline rendering/encoding only. Top-view upper70px background masked; task region retained.; H264/yuv420p/faststart; no audio; metadata stripped; original rate and complete episode retained.

</details>

## Episode 0 · not placed {#mujoco-ep00-not-placed}

Historical demonstration-driven MuJoCo stored-qpos playback. Complete episodes 8 and 0 use the same source criteria; shorter film holds its final frame in the optional comparison. At the final recorded frame, placed requires centre in model inner bounds, no finger contact and tilt <15 degrees; not complete-object containment or physical insertion.

Mode: `simulation_replay`

replay_1123_v2; stored-qpos playback; episodes8/0

<details><summary>Hashes and processing</summary>

- Source SHA256: `9bb66a4c161d87293c0c6aa79b93f74c04e3a5701713b1ec2b3755f38a106252`
- Web SHA256: `45c0ebda5fb2c6572a4b5c4ce92f11e0114bc7d84ef9a9f66c1c4f42844fe56b`

Offline rendering/encoding only. H264/yuv420p/faststart,noaudio/metadata; fulltwo-viewindependentfilms; optionalcomparisoncropsonevieweach,holdsfinalsuccessframe278frames with ENDlabel; 30fpspresentation vs33msoriginalphysics.

</details>

## Episode 8 · placed {#mujoco-ep08-placed}

Historical demonstration-driven MuJoCo stored-qpos playback. Complete episodes 8 and 0 use the same source criteria; shorter film holds its final frame in the optional comparison. At the final recorded frame, placed requires centre in model inner bounds, no finger contact and tilt <15 degrees; not complete-object containment or physical insertion.

Mode: `simulation_replay`

replay_1123_v2; stored-qpos playback; episodes8/0

<details><summary>Hashes and processing</summary>

- Source SHA256: `8dd5bbb55b17d9346781ebe74faf12a5ac91d52cf89a4ee0b510b9f3d9bad497`
- Web SHA256: `4a7b9c7cfa21fed7d4f2d27d78407c88b13c578bfb2d71c0606502f6c835ad68`

Offline rendering/encoding only. H264/yuv420p/faststart,noaudio/metadata; fulltwo-viewindependentfilms; optionalcomparisoncropsonevieweach,holdsfinalsuccessframe278frames with ENDlabel; 30fpspresentation vs33msoriginalphysics.

</details>

## Unequal-duration replay comparison {#mujoco-success-failure-review}

Historical demonstration-driven MuJoCo stored-qpos playback. Complete episodes 8 and 0 use the same source criteria; shorter film holds its final frame in the optional comparison. At the final recorded frame, placed requires centre in model inner bounds, no finger contact and tilt <15 degrees; not complete-object containment or physical insertion.

Mode: `simulation_replay`

replay_1123_v2; stored-qpos playback; episodes8/0

<details><summary>Hashes and processing</summary>

- Source SHA256: `feba1d3a8c758f1dc19daeb1c699ad832573b59125d8e211ffecb29e40d337fe`
- Web SHA256: `00661643e5071863482c1ad1f202ffc4d9306db65866707f7665ba872f892f9c`

Offline rendering/encoding only. H264/yuv420p/faststart,noaudio/metadata; fulltwo-viewindependentfilms; optionalcomparisoncropsonevieweach,holdsfinalsuccessframe278frames with ENDlabel; 30fpspresentation vs33msoriginalphysics.

</details>

## Retail collection · front camera {#retail-0811-ep001-front}

Historical hardware collection, 11 August 2026 batch, episode 001. Complete front-camera episode at recorded rate: 512 frames, 25 fps, 20.48 seconds. Collection evidence for one bottle task; batch usability is a conversion-quality assessment, not a success rate or generalization result.

Mode: `hardware_observation`

2026-08-11 collection /episode001 /512frames /25fps

<details><summary>Hashes and processing</summary>

- Source SHA256: `b8e755f00e89794e3bccdc88b9d2e5b2d0c4dbd6e1a39637ecf949ea04e99074`
- Web SHA256: `5eaec3708fc94e8946ba30c52a06ab5792dc416da1ccbe2798f3f35f00b92a6f`

Offline rendering/encoding only. Resized/compressed derivative; no new experiment.

</details>

## JCHENG Studio capture interface with visible Mock state. {#studio-capture}

PiPER archive workspace while the runtime remains bound to ArmPi simulation. Capture is unavailable; machine/profile/configuration details are hidden without removing the unavailable state.

Mode: `mock_ui`

Existing Playwright Chromium capture; source production build

<details><summary>Hashes and processing</summary>

- Source SHA256: `bb255d68538716ecf6ebd583ff6b6de2d4230e6d7e2eebdbf8c2ae89ccd52fce`
- Web SHA256: `8306bd9879e6855854cb013c0cacffe6a2347392c754f168c295aab8f115a13d`

Opaque labelled redactions only; no status reconstruction; full interface frame retained, footer added; WebP compression and metadata removal.

</details>

## JCHENG Studio control interface with visible Mock state. {#studio-control}

Joint-control interface with Mock feedback and no control authority. The screenshot demonstrates interface structure, not robot motion or field acceptance.

Mode: `mock_ui`

Existing Playwright Chromium capture; source production build

<details><summary>Hashes and processing</summary>

- Source SHA256: `e1cfea89713b7c741c4ea20d253476d3e88c3a21861db9b1bb31c92dd1e9185f`
- Web SHA256: `13538e3467ca39b35ab09e4807c28a041d43b3b9015643599ce6e253b25cf12b`

Opaque labelled redactions only; no status reconstruction; full interface frame retained, footer added; WebP compression and metadata removal.

</details>

## JCHENG Studio devices interface with visible Mock state. {#studio-devices}

Device catalog and connection topology with synthetic examples. Instance identifiers and endpoint are hidden; unknown and unverified states remain visible.

Mode: `mock_ui`

Existing Playwright Chromium capture; source production build

<details><summary>Hashes and processing</summary>

- Source SHA256: `e6e018228607d28dde16eb80dbe08569d35005089d2b907ec6e427c6ffcecdb3`
- Web SHA256: `1758b74face5e6f2e7145db074ae551dca9727f5f883d419aef0726af4f7a0c6`

Opaque labelled redactions only; no status reconstruction; full interface frame retained, footer added; WebP compression and metadata removal.

</details>

## JCHENG Studio diagnostics interface with visible Mock state. {#studio-diagnostics}

Diagnostics and operator-session interface in Mock mode. Configuration details are hidden; unavailable gateway and non-execution state are preserved.

Mode: `mock_ui`

Existing Playwright Chromium capture; source production build

<details><summary>Hashes and processing</summary>

- Source SHA256: `0eb2b8e881769cddb4957d6c2757bf7e2c778fdfb3d780c5916160b75332ad37`
- Web SHA256: `0be9b689d0c6fd8b330ead055451f169e84baacdb3e35ad203898f00d6b1f11b`

Opaque labelled redactions only; no status reconstruction; full interface frame retained, footer added; WebP compression and metadata removal.

</details>

## JCHENG Studio overview interface with visible Mock state. {#studio-overview}

Overview of an isolated Mock software runtime. Device identifier and camera topics are hidden; simulation, no control authority and mock camera labels remain visible.

Mode: `mock_ui`

Existing Playwright Chromium capture; source production build

<details><summary>Hashes and processing</summary>

- Source SHA256: `bec8339b3eacae02a3d741117ccb8e47aa29092d9292324050d5075bfae683fe`
- Web SHA256: `682ddb522160041b0adc66ccaaf805a805e005f1f70bb6e3b1287a9fda21be6f`

Opaque labelled redactions only; no status reconstruction; full interface frame retained, footer added; WebP compression and metadata removal.

</details>

## JCHENG Studio trajectory interface with visible Mock state. {#studio-trajectory}

Actual srp.8 native screenshot: trajectory inspector using synthetic example data. Identifier hidden; simulation truth and radian units retained. These UI values are not research results.

Mode: `mock_ui`

Existing GTK WebKit capture; srp.8

<details><summary>Hashes and processing</summary>

- Source SHA256: `7d46ac62c509fdf17b7708970d15a3d60578649970e69974d31acdbc55a4a300`
- Web SHA256: `e1e33cc2f23d5f93fb05df4ea0925d2cc87a33886060baefc2ee2eb5fefb7ef6`

Opaque labelled redactions only; no status reconstruction; full interface frame retained, footer added; WebP compression and metadata removal.

</details>

## Interpretation and reuse

Stored-qpos replay is distinct from a policy evaluation or hardware execution. Model-frame release points are reconstructed coordinates. Studio captures show Mock software,not device acceptance. The capture-index source identity is retained in image footers; it is not presented as a publicly resolvable source commit.

[Publication terms / 公开使用范围](/media/evidence/RIGHTS.txt)

## Retail metadata lineage {#retail-collection}

Five LeRobot batches:360episodes/137722frames/25fps. Native version: same360episodes/137522frames,200startupframes removed.321Coke/39Sprite labels are not a success distribution.

## JCHENG Studio Data capture workbench screenshot from a Mock run. {#studio-current-capture}

The separate capture workbench shows camera placeholders and batch planning with the recorder disconnected.

Mode: `mock_ui`

Chromium on the Studio production build at 5e87868, using an isolated Mock backend, 2026-12-11.

<details><summary>Hashes and processing</summary>

- Source SHA256: `8dc903386a54842f9bcd57389d83a7bf137a2c22a2c6063f04c3e15dc9e795d4`
- Web SHA256: `484b46853bdfa3af866e2fbc4dd06ea3489c146c218e024fd4ddb7471a66e011`

Full 1440 × 960 viewport, encoded as WebP without embedded metadata.

</details>

## JCHENG Studio Joint controls screenshot from a Mock run. {#studio-current-control}

The joint-control panel displays simulated feedback and lease controls in the device workspace.

Mode: `mock_ui`

Chromium on the Studio production build at 5e87868, using an isolated Mock backend, 2026-12-11.

<details><summary>Hashes and processing</summary>

- Source SHA256: `99a9fcbd82d118cec4548627c5da1dd20f7bad28708055061771e37dffa72a8f`
- Web SHA256: `9b0c9a2c380ab5e166b7a4a1cebad80a6493bc21dd0436d3f2c509352b0003b5`

Full 1440 × 960 viewport, encoded as WebP without embedded metadata.

</details>

## JCHENG Studio Device picker screenshot from a Mock run. {#studio-current-devices}

The device picker shows ArmPi Ultra, PiPER X and AR5 alongside the review and capture workbench links.

Mode: `mock_ui`

Chromium on the Studio production build at 5e87868, using an isolated Mock backend, 2026-12-11.

<details><summary>Hashes and processing</summary>

- Source SHA256: `0354992a2a4a0b318448b3bae8e96261fac47e758cf410918753334719427e67`
- Web SHA256: `93511e873c7de43b116109c9067b5f5a37d46e9dc9f864857c361b9f98f00d2c`

Full 1440 × 960 viewport, encoded as WebP without embedded metadata.

</details>

## JCHENG Studio Diagnostics screenshot from a Mock run. {#studio-current-diagnostics}

The diagnostics page displays gateway and session panels in an isolated Mock runtime.

Mode: `mock_ui`

Chromium on the Studio production build at 5e87868, using an isolated Mock backend, 2026-12-11.

<details><summary>Hashes and processing</summary>

- Source SHA256: `bab645a622b79c9393f5a4a29e82eabb2a4bf70caf2bbda261ccc6c48411729f`
- Web SHA256: `2d75ef24e40ad9e15197ace152fae3491cdc6ceabe4bfa07284b477aa5cdaf86`

Full 1440 × 960 viewport, encoded as WebP without embedded metadata.

</details>

## JCHENG Studio Device overview screenshot from a Mock run. {#studio-current-overview}

The updated overview pairs the green navigation rail with visible Mock status and simulated camera feeds.

Mode: `mock_ui`

Chromium on the Studio production build at 5e87868, using an isolated Mock backend, 2026-12-11.

<details><summary>Hashes and processing</summary>

- Source SHA256: `3a387596798396ced0b00c566247e894782bed551bfcf803bb4c9a0e632bae60`
- Web SHA256: `a6d2f12c8cbb3a58cd230cc13d8ea480739037ee4c845977a6c7d114ff66587c`

Full 1440 × 960 viewport, encoded as WebP without embedded metadata.

</details>

## JCHENG Studio Trajectory inspector screenshot from a Mock run. {#studio-current-trajectory}

The trajectory inspector shows the workspace before any trajectory is imported or executed.

Mode: `mock_ui`

Chromium on the Studio production build at 5e87868, using an isolated Mock backend, 2026-12-11.

<details><summary>Hashes and processing</summary>

- Source SHA256: `5fe9d06dc397e0776f4f07679e70ece175b258f48c968538e57d7662ea5d524a`
- Web SHA256: `5c88ca6e4cb4d3c2ca61bc616e7f224720c3fd1dec80b7fdeacd0167a7201efc`

Full 1440 × 960 viewport, encoded as WebP without embedded metadata.

</details>

## Full Studio device selector {#studio-device-selector-home}

Full screenshot supplied by the site owner.

## PiPER X and DexHand021 S workstation overview (offline preview) {#studio-piper-dexhand-overview}

Rendered from the Studio workstation component in an isolated browser with device access unavailable.

## PiPER X and DexHand021 S controls (offline preview) {#studio-piper-dexhand-operate}

Rendered from the Studio workstation component in an isolated browser with device access unavailable.

## Full sequence · From grasp to release {#tray-cycle}

Offline MuJoCo 3.17.0 simulation recorded on 19 December 2026. Silent playback at 30 fps.

15.6 s at real time. The three fingers open after the tray reaches the floor of the fixture. The tray stays in place as the hand retreats. The pickup pose is specified in advance. After transport, the controller estimates the tray and fixture poses in the same simulated camera image. This run includes camera, tactile and finger drive errors.

Trajectory SHA-256

- `4576c0298de65fe0146399d735070b5eae58f4eed35ea3b37d47f055d9dca554`

[Back to replay](/en/evidence/tray-replays/#cycle)

## How far does the tray slip? {#tray-touch}

Offline MuJoCo 3.17.0 simulation recorded on 19 December 2026. Silent playback at 30 fps.

8.4 s at 0.625× speed. From left to right, the contact friction coefficient μ is 0.30, 0.175 and 0.08. Dots mark loaded fingertip contacts. All three hands receive the same commands. From lift onset to the end of the hold, the tray moves down by 0.13 mm relative to the palm on the left and 3.12 mm in the middle. On the right the hand rises without the tray.

Trajectory SHA-256

- `75cd00a51b7c554aadbb6db5876d2024b255637f70a8b93bc0a4fb20ce45c214`
- `7da1959ff7ccd39e1513ab9befa29b206ad96bd1065894098a3b5708953353f7`
- `b2f6c608710da6a0a8cc5fc4169c5ce9c8beec4a2661a5a58dbef026c14d1595`

[Back to replay](/en/evidence/tray-replays/#touch)

## The last few millimetres · Two alignment methods {#tray-dock}

Offline MuJoCo 3.17.0 simulation recorded on 19 December 2026. Silent playback at 30 fps.

8.4 s at half speed. Both runs use the same disturbances. The left uses base-frame alignment. The right adds a correction from the same camera image. Red marks rim contact. On the left a corner catches and the hand keeps its grip. On the right the controller checks the gap and adjusts the tray position before release. The comparison ends at release. The first film shows a complete withdrawal.

Trajectory SHA-256

- `d8c341dfbc99b3abffce75a220e3e0700d7635d16ed4d50f8146666df8239c8c`
- `bf8e41a1314ddc898db1bf307909c34a4b9d516e5bcfb74e2859d6950db2ab82`

[Back to replay](/en/evidence/tray-replays/#dock)

## Why does the hand keep its grip? {#tray-rim}

Offline MuJoCo 3.17.0 simulation recorded on 19 December 2026. Silent playback at 30 fps.

8 s at quarter speed. The red dot marks the strongest loaded contact between the tray and the rim. This run adds a displacement estimated from image edges. Rim loading triggers a stop before the tray reaches the bottom. The controller withholds the release command.

Trajectory SHA-256

- `f7cc7afc5f9214ab57cee6d581211e30bb3a1eb2e0022d4c9184a99b873cba7d`

[Back to replay](/en/evidence/tray-replays/#rim)

## Parallel jaws · Lift and alignment in the air {#tray-parallel}

Offline MuJoCo 3.17.0 simulation recorded on 19 December 2026. Silent playback at 30 fps.

About 8.5 s at real time. The parallel gripper adjusts the tray above the opening. The recording ends in a hover. This model uses parallel jaws with modified pads. It approaches, grips, lifts, transports and corrects the tray position in the air. The run ends before lowering or release.

Trajectory SHA-256

- `abf8eba2f44669476f9b3f50a509e1a36657158aed24c2993a7ddf0364fa2f26`

[Back to replay](/en/evidence/tray-replays/#parallel)
