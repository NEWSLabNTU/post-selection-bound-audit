# 第二批 V0：v0b02 执行请求 v1（未批准）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_LIMITED_REVIEW / DO_NOT_EXECUTE`。

本请求只固定未来可能执行的 `control-upload → 工程验收并 record-result PASS → batch-extract → 本地工程验收 → record-result → release`。本地准备没有连接服务器，没有初始化或修改真实 policy 条目，也没有读取 DB、地图、mini、数值数组、排除文件、WK 状态或另一主线文件。

## 1. 固定对象

- contract / batch / future policy entry / role：`SF-OBS-BOUNDARY-20261026-v1` / `v0b02` / `scaleout_batch_v0b02` / `V0`。
- plan / canonical spec SHA-256：`c1cf63701d1bab585befe27d144848df8f8af02d2847d47e65d6016db38dfb9d` / `5a369bfd46ada54cd996e8bfd1b47a1b2ea683a5e09147b0037e4272588117cc`。
- control script / manifest / upload list SHA-256：`996bb9f4f174b0a824ed07855f1e437504ef2eaa2d4d9166e3d7e6c0cef6fc6d` / `d80515728d20c3c07a8ee38133bc256135f8b87049327362ce405013ed560b9a` / `7ceda2b6b8a84383f520dce4eb1da0665844062157f24ba5310d2e78216feffc`。
- control script 大小 `246,393 B`，小于 runner v4 的 `1,048,576 B` 上传上限；10 个父日志全部容纳。
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`。
- V0 ledger revision 66 SHA-256：`8169adf659a4b2ed34e426c30b0827bb8deabad6f07932cdb09017d92a743345`。
- 新时钟记录：`CLOCK_GENERIC_V1/scaleout_clock_remeasure_wk1103b/CLOCK_MEASURE_ATTEMPT1/clock_measurement.json`，SHA-256 `31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056`；offset `-243 s`、round trip `0.75 s`，真实 driver v13 的 `validate_clock_measurement` 已 PASS。
- preparer v5 / verifier v2 / static checker v1 SHA-256：`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c` / `dc9cc4b5aba1f24b1aea073262b3505fe77cb4745d0f70f3871d89fa712555ee` / `07d24146230a2c30b6ae06659c0784e7032e82f629b54e3e3192d03d326a0ce8`。
- gate v10 / runner v4 / driver v13 / worker v13 SHA-256：`be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b` / `a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0`。
- ledger v2 / full-batch acceptance v4 SHA-256：`e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5` / `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`。

## 2. 固定范围与规划量

本批是 v0b01 之后 revision 66 中剩余的 10 个 `NOT_STARTED` V0，按字典序排列，均为 Las Vegas：

1. `2021.06.15.14.48.10_veh-38`
2. `2021.06.15.15.06.36_veh-47`
3. `2021.06.15.17.10.27_veh-47`
4. `2021.06.15.17.59.36_veh-38`
5. `2021.06.17.11.59.07_veh-38`
6. `2021.06.17.14.05.18_veh-38`
7. `2021.06.17.17.00.28_veh-38`
8. `2021.06.29.13.53.51_veh-26`
9. `2021.06.29.14.49.56_veh-38`
10. `2021.06.29.16.05.06_veh-26`

合计：冻结 `grid_points=9,235`、`valid_anchors_provisional=6,835`、`186` 个 DB 分片、分片总字节 `21,879,267,328 B`。冻结 grid 与 provisional anchors 只是规划字段，不是 extractor grid。

- `shard+map` 合计 `27,116,945,408 B`；按既有 D0/V0 中位比例 `1.35558785353449` 粗估物理读约 `36,759,401,820 B`。
- 物理读硬上限合计 `48,591,781,888 B`；rchar 硬上限合计 `235,915,902,976 B`；输出 cap 合计 `2,103,443,456 B`。
- 规划活动时间 `1,812 s`；加 10 次 30 秒最小双采样间隔和 10 次 60 秒冷却、且没有额外门禁等待时约 `2,712 s`（45 分 12 秒）。完整逐父日志上界合计 `29,400 s`，但 cutoff 会阻止届时尚未启动的父日志。
- 上述读盘量、耗时均为规划值，缓存、共享负载和门禁等待未被可靠预测，不是保证或门槛。

## 3. 本地校验

- `validate_scaleout_bundle_v2` exit 0，状态 `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`；结果 SHA-256 `0c121fbf79318cac9fd9b9707679b46bb5b5295c5ac94fbf4300380a3e77a443`。
- `validate_scaleout_batch_static_v1` exit 0，状态 `PASS_LOCAL_STATIC_CHECK_NOT_AUTHORIZED`；结果 SHA-256 `bb4cf79e98e99c5c5f5408377af282b38cb8ef809fd69d129a3c392498e2407c`。
- 10 个父日志无重复且字典序排列；每条都为 V0、ledger state 为 `NOT_STARTED`；worker argv 与真实 driver 比较通过，`CUDA_VISIBLE_DEVICES=` 恰好一次且值为空。
- 最长本机证据路径 `232` 字符，小于 240。

## 4. 时间窗口

当前 plan 固定：start deadline `2026-11-03 19:50+08:00`、next-mainline `22:00+08:00`、local basis、policy expiry `20:35+08:00`。

driver cutoff：`min(19:50, 22:00 - 2,880 s) - 300 s = 19:45:00+08:00`。最后一个父日志若被启动，必严格早于 19:45；单父日志本机 SSH 上限 3,000 秒，因此必严格早于 20:35 返回，且不晚于 policy expiry。未在 cutoff 前启动的父日志保留 `NOT_STARTED`，不算失败。

本计划使用用户所称的 19:41 档；若 19:41 前未完成复审并取得新的执行批准，本 bundle 不再执行。按用户决定应整体顺延为 start `20:20`、cutoff `20:15`、expiry `21:05`，重新生成和复审，不得在现有文件上临时改时间。

## 5. WK 共存、占用和接触边界

未来 approval 必须使用 `running=true`，固定绑定：

- job：`WK`；
- 决定：`POST_20261103_WK_COEXISTENCE/WK_COEXISTENCE_DECISION_V2.json`，SHA-256 `b66107563a3516a8dab4e485502af6255d605d49f9782394a78182db07745a58`；
- 用户决定原文须与该 JSON 逐字一致；
- 另一主线回复 SHA-256：`37d21c65add7bbe1d8ab9f1441a5d0042c0c69b14ff52474bb79039343f1378d`。

occupancy window 继续使用 `wk1103b-clock-hold`，目前未释放。用户已决定批次运行期间不批准 WK 状态读取。SkillFormer 仅做 CPU 提取，不在 GPU 启动进程，不写 WK 的部署目录、写域或账本，不读 `data/h5/train-s02-batch-0007-autobot-full`，并须报告每次服务器动作的服务器时钟起止时间。

不访问 B、mini、其他父日志、数值数组或 WK/另一主线文件；不运行 loader、K、A4 或训练。

## 6. 门禁、验收和停止规则

- 四项硬门槛和连续放行条件不变；每个动作首次写/读前最多等待 1,800 秒。
- VPN 检查沿用 d0b08：每个动作 open 前，只对无参数 `rasdial` 单独申请提权；只有输出含 `NEWSLAB442` 才继续。不得自行重连、输入凭据或用 SSH/22 端口检查。
- 顺序固定为 control-upload → 工程验收并 record-result PASS → batch-extract → `validate_full_batch_acceptance_v4` → record-result → 确认全锁 → release。
- deferred 必须从 pre-run revision 66 ledger 投影。V0 必须有 targets，并满足 `records + formal_exclusions = extractor_grid`；不得用冻结 grid 代替 extractor grid。
- 任一步失败、断线、超时、身份/SHA 不符或状态不明均停止并保留 hold；不重试、不清理、不自动重连、不放宽门槛。

## 7. 固定 runner 命令（现在不得运行）

Control upload：

    & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'v0b02' 'control-upload'

Batch extract：

    & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'v0b02' 'batch-extract'

Claude 有限核对 PASS、真实条目另行全锁 init 且用户明确批准前不得运行。本请求不授权 policy 写入、服务器连接、真实数据读取、GPU 或其他动作。
