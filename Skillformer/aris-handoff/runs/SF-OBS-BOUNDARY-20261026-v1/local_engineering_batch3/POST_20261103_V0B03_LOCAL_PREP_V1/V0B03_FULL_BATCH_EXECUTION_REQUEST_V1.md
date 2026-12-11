# 第三批 V0：v0b03 执行请求 v1（未批准）

状态：`LOCAL_PREPARED / VALIDATORS_PASS / PENDING_CLAUDE_LIMITED_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED / DO_NOT_EXECUTE`。

本请求只固定未来可能执行的 `control-upload → 工程验收并 record-result PASS → batch-extract → 本地工程验收`。此次本地准备没有连接服务器，没有初始化或修改真实 policy 条目，也没有读取 DB、地图、mini、数值数组、排除文件、GPU 或另一主线文件。

## 1. 固定对象

- contract / batch / future policy entry / role：`SF-OBS-BOUNDARY-20261026-v1` / `v0b03` / `scaleout_batch_v0b03` / `V0`。
- V0 ledger revision 76 SHA-256：`d8ac7be5fdde85a87eee7fbee9b84a5cabe6ca6359379e3c6a91bad7cd6342db`。
- plan / control script / manifest SHA-256：`acf9de30139e05bf579ffccadf26c1efca6e284917177e05bc0c2ea43b87316c` / `5dded35b563595aa186f263cfd3f1539369fe5e4e9eba18029ed6e772259528f` / `0da71a0755ea4a52743ed880cccb8092ef79e2c0b5cf5a6abc78b8bb5c0d39a5`。
- control script `220,267 B < 1 MiB`；上传文件 30 个。
- batch_sources v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`。
- clock `wk1103b` 记录 SHA-256：`31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056`；server offset `-243 s`。
- preparer v5 / verifier v2 / static checker v1 SHA-256：`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c` / `dc9cc4b5aba1f24b1aea073262b3505fe77cb4745d0f70f3871d89fa712555ee` / `07d24146230a2c30b6ae06659c0784e7032e82f629b54e3e3192d03d326a0ce8`。
- gate v10 / runner v4 / driver v13 / worker v13 SHA-256：`be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b` / `a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0`。
- ledger v2 / full-batch acceptance v4 SHA-256：`e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5` / `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`。

## 2. 固定父日志和规划量

从 revision 76 的 `NOT_STARTED` 中按字典序取前 10 个：

1. `2021.06.17.14.05.18_veh-38`
2. `2021.06.17.17.00.28_veh-38`
3. `2021.06.29.13.53.51_veh-26`
4. `2021.06.29.14.49.56_veh-38`
5. `2021.06.29.16.05.06_veh-26`
6. `2021.06.29.16.25.03_veh-38`
7. `2021.06.29.19.37.20_veh-26`
8. `2021.06.29.20.11.27_veh-38`
9. `2021.06.29.21.58.01_veh-26`
10. `2021.06.29.21.59.21_veh-38`

这 10 个均属于 Las Vegas。冻结规划量：`grid_points=8,685`、`valid_anchors_provisional=6,670`、116 个 DB 分片；冻结 grid 与 provisional anchors 不是 extractor grid。读盘硬上限合计 `48,151,048,192 B`，rchar 硬上限合计 `226,892,627,968 B`，输出 cap 合计 `1,979,711,488 B`。按既有六点 D0/V0 中位比例粗估物理读约 `36,161,948,575 B`，只作规划，不是门槛或保证。

无额外门禁等待时，活动估算加最小采样与冷却约 `2,671 s`（44 分 31 秒）。逐父日志 timeout+冷却上界合计 `11,400 s`；再加每个父日志最多 1,800 秒门禁等待的完整上界为 `29,400 s`，但 cutoff 会让未启动后缀保持 `NOT_STARTED`。

## 3. 时间约束

- true start deadline：`2026-11-03T21:05:00+08:00`
- next mainline action：`2026-11-03T22:00:00+08:00`
- clock basis：`local`
- policy expiry：`2026-11-03T21:50:00+08:00`

driver 的真实启动 cutoff：

`min(21:05, 22:00 - 2880 s) - 300 s = 21:00:00+08:00`。

最后一个父日志若被启动，必严格早于 21:00；单 worker 本机上限 3,000 秒，因此严格早于 21:50 返回，且不晚于 policy expiry，也早于 22:00。每个动作 open 前仍必须重新检查本机时间和时钟记录的 24 小时有效期。

## 4. WK 共存、占用和 VPN

未来 approval JSON 必须使用：

- `other_mainline_server_action_running_user_confirmed=true`
- `coexistence_decision_path` 指向 `POST_20261103_WK_COEXISTENCE/WK_COEXISTENCE_DECISION_V2.json`
- decision SHA-256：`b66107563a3516a8dab4e485502af6255d605d49f9782394a78182db07745a58`
- job：`WK`
- user decision verbatim：与决定 JSON 逐字一致
- other-mainline reply SHA-256：`37d21c65add7bbe1d8ab9f1441a5d0042c0c69b14ff52474bb79039343f1378d`

建议 occupancy window id：`v0b03-wk-coexist-hold`。只有未来用户批准才能确认届时 WK 状态、下一动作、安静期、VPN 和本机唤醒；hold 不因时间到自动释放。

VPN 检查沿用 `D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md`（SHA-256 `def3f8bafa3a742e638dd828045c9726f19bfee16f1d06f89d62b7f268e2d6b0`）：每个动作 open 前，只对无参数 `rasdial` 单独申请提权；输出含 `NEWSLAB442` 才继续。失败时不 open、不启动 runner，等待用户手动连接并明确“继续”后再检查。禁止自动重连、输入凭据、用 SSH/22 端口检查；运行中断线则 fail-closed，不续跑、不补跑、不重试。

## 5. 验收、部分完成和停止规则

- 四项硬门槛与连续放行条件不变；每个动作最多等待 1,800 秒。
- 每个已启动父日志必须通过 V0 工程验收：有 targets，且 `records + formal_exclusions = extractor_grid`；不得把冻结 `grid_points` 当 extractor grid。
- deferred 必须从固定 pre-run ledger revision 76 投影。
- cutoff 前未启动的后缀保持 `NOT_STARTED`。若出现正常 cutoff 部分完成，先运行 acceptance v4 并保留证据，在 tracker 中按 v0b01/v0b02 口径报告已启动与未启动集合；当前未复审的部分登记器不得使用，真实 policy 的 batch-extract 结果须等待用户另行决定。
- 已进入 `RUNNING` 的父日志若失败，转为 `FAILED_PRESERVED`，整批立即停止。
- 任一步失败、断线、超时、身份/SHA 不符或状态不明均停止；不重试、不清理、不自动重连、不放宽门槛。
- 完整成功时顺序：本地验收 PASS → `record-result` → 确认条目及所有开关全锁 → release record → 释放 hold。登记或上锁失败时不得释放。

本批只做 CPU 提取，不在 GPU 启动进程，不写 WK 的部署目录、写域或账本，不读 `data/h5/train-s02-batch-0007-autobot-full`，不访问 B、mini、`runtime` 或其他父日志。

## 6. 固定 runner 命令（现在不得运行）

Control upload：

    & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'v0b03' 'control-upload'

Batch extract：

    & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'v0b03' 'batch-extract'

每个动作必须有单独 approval JSON；VPN 检查和 runner 分别提权并写方法记录；runner 返回或提权被拒后先 close 再读证据。Claude 有限核对 PASS、真实条目另行全锁初始化且用户明确批准前，任何命令均不得运行。
