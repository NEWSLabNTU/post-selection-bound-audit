# 第一批 V0：v0b01 执行请求 v1（未批准）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_LIMITED_REVIEW / DO_NOT_EXECUTE`。

本请求只固定未来可能执行的 `control-upload → 工程验收并 record-result PASS → batch-extract → 本地工程验收 → record-result → release`。此次本地准备没有连接服务器，没有初始化或修改真实 policy 条目，也没有读取 DB、地图、mini、数值数组、排除文件或另一主线文件。

## 1. 固定对象与角色等价性

- contract / batch / future policy entry / role：`SF-OBS-BOUNDARY-20261026-v1` / `v0b01` / `scaleout_batch_v0b01` / `V0`。
- V0 与 D0 链路等价核对：`V0B01_D0_V0_ROLE_EQUIVALENCE_AUDIT_V1.md`，SHA-256 `5ef6ad2b276449c45a2f027f8fab2d79ee6a1b21b77eea2dde5c74014c773df0`，结论 PASS；未发现 targets、control roles、worker 或正式验收的语义差异。
- plan / canonical batch spec SHA-256：`64b824b36f5a38e659109d35b8e9796d383d2e2b4bfa2a4561223a794410d147` / `b1e25c5c9eb66010d683957e0a7193f565682aa5db3f87e70e0dd19e79084c47`。
- control script / manifest SHA-256：`a21b8149592128e4068627b14149606debc0d794a07f2979f2ae1cdeef3e2a64` / `d1706898825b56e3e9100577db39c1c2c0a8b5174b70ec016ed40ecaf3695923`。
- control script 大小：`996,004 B`，小于 `1,048,576 B`，余量 `52,572 B`；40 个父日志全部容纳，不需要缩减。1 MiB 只是 runner v4 的上传载荷上限，不是资源门槛。
- upload list SHA-256：`bf46c4a5ae4f2f3c72cc94be5168066479c8655fc69053db8f499017e1ede93d`；固定上传文件 120 个。
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`。
- V0 ledger revision 6 SHA-256：`a19669b7cf0664a5e81902d205a4949118f2574683ce21a751314c0f86281821`；133 个条目中 130 个 `NOT_STARTED`，本批取字典序最前 40 个。
- t8c1102b 时钟记录 SHA-256：`58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4`；server offset `-242 s`、round trip `1.093 s`，约在 `2026-11-03 19:52+08:00` 满 24 小时，本批 policy expiry 早于该时刻。
- preparer v5 / verifier v2 / static checker v1 SHA-256：`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c` / `dc9cc4b5aba1f24b1aea073262b3505fe77cb4745d0f70f3871d89fa712555ee` / `07d24146230a2c30b6ae06659c0784e7032e82f629b54e3e3192d03d326a0ce8`。
- gate v10 / runner v4 / driver v13 / worker v13 SHA-256：`be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b` / `a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0`。
- ledger v2 / full-batch acceptance v4 SHA-256：`e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5` / `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`。

## 2. 固定父日志与规划量

父日志来自 V0 revision 6 的 `NOT_STARTED`，按字典序取前 40 个，无重复：

1. `2021.05.13.17.53.42_veh-35`（Las Vegas）
2. `2021.05.13.20.19.39_veh-35`（Las Vegas）
3. `2021.05.13.22.14.41_veh-35`（Las Vegas）
4. `2021.05.13.23.44.53_veh-35`（Las Vegas）
5. `2021.05.28.12.36.49_veh-12`（Las Vegas）
6. `2021.05.28.14.50.57_veh-12`（Las Vegas）
7. `2021.05.28.18.24.37_veh-12`（Las Vegas）
8. `2021.06.01.12.00.24_veh-35`（Las Vegas）
9. `2021.06.01.13.47.32_veh-35`（Las Vegas）
10. `2021.06.01.16.57.36_veh-35`（Las Vegas）
11. `2021.06.01.18.47.18_veh-35`（Las Vegas）
12. `2021.06.02.12.49.42_veh-38`（Las Vegas）
13. `2021.06.02.14.43.48_veh-38`（Las Vegas）
14. `2021.06.02.17.54.55_veh-38`（Las Vegas）
15. `2021.06.02.19.49.00_veh-38`（Las Vegas）
16. `2021.06.04.12.00.53_veh-16`（Las Vegas）
17. `2021.06.04.16.32.45_veh-16`（Las Vegas）
18. `2021.06.10.11.53.36_veh-26`（Las Vegas）
19. `2021.06.10.14.13.54_veh-26`（Las Vegas）
20. `2021.06.10.17.18.58_veh-26`（Las Vegas）
21. `2021.06.10.19.05.09_veh-26`（Las Vegas）
22. `2021.06.12.12.26.36_veh-26`（Las Vegas）
23. `2021.06.12.13.51.28_veh-35`（Las Vegas）
24. `2021.06.12.14.07.16_veh-26`（Las Vegas）
25. `2021.06.12.16.56.47_veh-26`（Las Vegas）
26. `2021.06.12.16.57.06_veh-35`（Las Vegas）
27. `2021.06.12.19.04.44_veh-26`（Las Vegas）
28. `2021.06.12.19.12.40_veh-35`（Las Vegas）
29. `2021.06.15.12.52.19_veh-38`（Las Vegas）
30. `2021.06.15.12.58.55_veh-47`（Las Vegas）
31. `2021.06.15.14.48.10_veh-38`（Las Vegas）
32. `2021.06.15.15.06.36_veh-47`（Las Vegas）
33. `2021.06.15.17.10.27_veh-47`（Las Vegas）
34. `2021.06.15.17.59.36_veh-38`（Las Vegas）
35. `2021.06.17.11.59.07_veh-38`（Las Vegas）
36. `2021.06.17.14.05.18_veh-38`（Las Vegas）
37. `2021.06.17.17.00.28_veh-38`（Las Vegas）
38. `2021.06.29.13.53.51_veh-26`（Las Vegas）
39. `2021.06.29.14.49.56_veh-38`（Las Vegas）
40. `2021.06.29.16.05.06_veh-26`（Las Vegas）

这 40 个恰好都属于 Las Vegas。冻结 `grid_points=39,454`、`valid_anchors_provisional=32,647`、`801` 个 DB 分片、分片总字节 `108,226,666,496 B`。冻结 grid 与 provisional anchors 只是规划字段，不是 extractor grid。

| 城市 | 父日志 | grid | provisional | read 硬上限 B | rchar 硬上限 B | output cap B |
|---|---:|---:|---:|---:|---:|---:|
| Las Vegas | 40 | 39,454 | 32,647 | 215,076,724,736 | 1,059,695,722,496 | 8,974,761,984 |

逐父日志 `shard+map` 合计 `129,177,378,816 B`；按既有六点 D0/V0 的中位比例 `1.35558785353449` 粗估物理读约 `175,111,285,674 B`。缓存和共享负载未覆盖，因此估算不是保证或门槛。

规划活动时间 `8,576 s`；加 40 次 30 秒最小双采样间隔和 40 次 60 秒冷却、且没有额外门禁等待时约 `12,176 s`（约 3 小时 22 分 56 秒）。逐父日志 `timeout+cooldown` 上界合计 `45,600 s`；再计每个父日志最多 1,800 秒门禁等待的完整上界为 `117,600 s`。cutoff 会让未启动父日志保持 `NOT_STARTED`，因此不保证 40 个或任意更小数量全部完成。

## 3. 本地校验结果

- `validate_scaleout_bundle_v2` exit 0，状态 `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`。
- `validate_scaleout_batch_static_v1` exit 0，状态 `PASS_LOCAL_STATIC_CHECK_NOT_AUTHORIZED`。
- 校验器确认 40 个父日志字典序、revision 6、120 个上传文件、全部 ledger state 为 `NOT_STARTED`、每条 worker argv 与真实 driver 一致、`CUDA_VISIBLE_DEVICES=` 恰好一次且为空。
- 最长本机证据路径为 `232` 个字符，小于 240。
- 固定时间得到 cutoff `17:25+08:00`，policy expiry 比 `cutoff+3000 秒` 多 300 秒。

## 4. 时间与最晚结束证明

plan 固定：start `2026-11-03 17:30+08:00`、next-mainline `18:50+08:00`、local basis、expiry `18:20+08:00`。

driver 的真实启动 cutoff 为：

`min(17:30, 18:50 - 2880 s) - 300 s = 17:25:00+08:00`。

单父日志 worker SSH 本机上限为 3,000 秒。最后一个父日志若被启动，必严格早于 17:25，因此严格早于 18:15 返回；这早于 18:20 policy expiry，也早于 18:50 的另一主线时刻。时钟记录在 18:20 前仍未满 24 小时；未来每一步启动前仍须重新读取本机时间并由真实 `validate_plan` 复核。

## 5. 工程验收、deferred 投影、登记与释放顺序

- 四项硬门槛及放行条件不变：`load1 <= 24.0`、`MemAvailable >= 8 GiB`、I/O PSI `some avg60 <= 10.0`、`full avg60 <= 5.0`；真正放行要求连续两次 `some <= 2.0`、`full <= 1.0`。
- control-upload 与每个父日志在首次服务器写入或数据读取前最多等待 1,800 秒；一直不满足则 fail-closed。
- 每个父日志须满足 V0 正式工程验收，尤其必须有 targets，且 `records + formal_exclusions = extractor_grid`；extractor grid 从固定时间线按正式规则重算，不与冻结 `grid_points` 混用。
- 完整批次固定使用 `validate_full_batch_acceptance_v4.py`；验收 preparer 必须从固定 pre-run V0 ledger revision 6 直接投影 deferred 列表，不得从其他角色或旧 plan 继承。
- cutoff 前未启动的父日志保持 `NOT_STARTED`，下一批再跑；runner 非成功退出不得直接登记 batch-extract PASS 或 FAILED，须保留证据并由用户决定部分完成的登记方式。
- 已进入 `RUNNING` 的父日志若门禁或提取失败，则保留失败历史并转为 `FAILED_PRESERVED`，整批立即停止；不得静默重试或跳到下一父日志。
- 任一步失败、断线、超时、身份或 SHA 不符、状态不明均停止，保留证据和 hold；不重试、不清理、不自动重连、不放宽门槛。
- 成功收尾顺序固定为：本地验收 PASS → `record-result` → 确认条目和全部开关重新上锁 → 写 release record 并释放 hold。登记或上锁失败时不得释放 hold。

## 6. 占用、另一主线和 VPN 检查

未来 approval JSON 必须走没有另一主线运行的路径：`other_mainline_server_action_running_user_confirmed=false`，五项共存字段全部为 null。建议 occupancy window id 为 `v0b01-hold`。只有未来用户批准原文才能确认届时另一主线、窗口、VPN、本机唤醒和最短安静期事实；hold 不因时间到期自动释放。

VPN 检查方式与 d0b08 完全一致，固定引用 `D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md`（SHA-256 `def3f8bafa3a742e638dd828045c9726f19bfee16f1d06f89d62b7f268e2d6b0`）：每个动作 open 前对无参数 `rasdial` 单独申请 `require_escalated`；只有成功输出含 `NEWSLAB442` 才继续。失败时不 open、不启动 runner，等待用户手动连好并明确说“继续”后再检查。禁止自动重连、输入凭据、用 SSH/22 端口检查；运行中断线则 fail-closed，不续跑、不补跑、不重试。

本批只做 CPU 提取，不在 GPU 启动进程，不写另一主线部署目录、写域或数据根。不访问 B、mini、`data/h5`、`runtime`、GPU 或另一主线文件。

## 7. 固定 runner 命令（现在不得运行）

Control upload：

    & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'v0b01' 'control-upload'

Batch extract：

    & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'v0b01' 'batch-extract'

未来每个动作必须有单独 approval JSON；VPN 检查和 runner 命令分别提权并各写方法记录。runner 返回或提权被拒后先 close，再读证据。control-upload 工程验收并 `record-result PASS` 后才可进入 batch-extract。

Claude 对本批有限核对 PASS、真实条目另行全锁初始化且用户明确批准前，上述命令不得运行。本请求不授权任何 policy 写入、服务器连接、真实数据读取、GPU、K、A4、训练或其他父日志。
