# 剩余 41 个 D0：d0b09 执行请求 v1（未批准）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_LIMITED_REVIEW / DO_NOT_EXECUTE`。

本请求只固定未来可能执行的 `control-upload → 工程验收并 record-result PASS → batch-extract → 本地工程验收 → record-result → release`。此次本地准备没有连接服务器，没有初始化或修改真实 policy 条目，也没有读取 DB、地图、mini、数值数组、排除文件或另一主线文件。

## 1. 固定对象

- contract / batch / future policy entry / role：`SF-OBS-BOUNDARY-20261026-v1` / `d0b09` / `scaleout_batch_d0b09` / `D0`。
- plan SHA-256：`e8b027f376da00b091bd2ac81a059e2f0ac6e44e854a1b03708311ca7a5ba898`。
- canonical batch spec SHA-256：`61106e4bf96a5dedb265bc773ce83a7727a6dd1004559b9b8315026d53dc59ab`。
- control script / manifest SHA-256：`9c6f32fe30d910bbc45bb6dd91f261fe89ddacf320751fd856b9033c71ed390b` / `03f0780e0ff4158d1dc9f0a2f35f00acf699da98005ab23978763db6a1ee968f`。
- control script 大小：`807,188 B`，小于 `1,048,576 B`；41 个父日志全部容纳，不需要缩减。`1 MiB` 只是 runner v4 的上传载荷上限，不是资源门槛。
- upload list SHA-256：`564489bbbe813abe4a8bef511ab4d016dc079ff7ad40a5ef1cf92f07a4cef5e8`。
- batch_sources_v3 SHA-256：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`。
- D0 ledger revision 264 SHA-256：`4224a3351c146d8d0ff5b6daddbc8ba501dc90a493c38876233b2f659473310f`。
- revision 264 有 42 个 `NOT_STARTED`；历史首个 D0 `2021.05.14.00.01.18_veh-30` 明确排除，其余 41 个全部进入本批。
- t8c1102b 时钟记录 SHA-256：`58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4`；测量时刻约为 `2026-11-02 19:52:00.583204+08:00`，server offset `-242 s`、round trip `1.093 s`，driver 公式值 `-274 >= -300`。记录约在 `2026-11-03 19:52+08:00` 满 24 小时，本批的 policy expiry 早于该时刻。
- preparer v5 / bundle verifier v2 / static checker v1 SHA-256：`dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c` / `dc9cc4b5aba1f24b1aea073262b3505fe77cb4745d0f70f3871d89fa712555ee` / `07d24146230a2c30b6ae06659c0784e7032e82f629b54e3e3192d03d326a0ce8`。
- gate v10 / runner v4 / driver v13 / worker v13 SHA-256：`be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b` / `a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d` / `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9` / `0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0`。
- ledger v2 / full-batch acceptance v4 SHA-256：`e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5` / `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`。
- d0b08 Claude 证据核对的 non-blocking 已吸收：验收 preparer 的 deferred 列表必须直接从本批 **pre-run ledger revision 264** 投影，不得从旧基准 plan 继承；批次收尾必须先 `record-result`，确认 policy 全锁后才释放 hold。

## 2. 固定父日志与规划量

父日志来自 revision 264 的全部 `NOT_STARTED`，排除历史首个 D0 后按字典序排列，无重复：

1. `2021.09.28.08.53.05_veh-53`（Singapore）
2. `2021.09.28.13.06.14_veh-28`（Boston）
3. `2021.09.28.17.23.06_veh-28`（Boston）
4. `2021.09.30.13.04.47_veh-28`（Boston）
5. `2021.09.30.13.08.26_veh-44`（Pittsburgh）
6. `2021.09.30.13.38.22_veh-28`（Boston）
7. `2021.09.30.13.54.09_veh-44`（Pittsburgh）
8. `2021.09.30.14.12.46_veh-28`（Boston）
9. `2021.09.30.14.47.42_veh-28`（Boston）
10. `2021.09.30.15.05.51_veh-44`（Pittsburgh）
11. `2021.09.30.17.20.14_veh-44`（Pittsburgh）
12. `2021.09.30.18.01.05_veh-44`（Pittsburgh）
13. `2021.09.30.18.30.00_veh-28`（Boston）
14. `2021.09.30.19.04.00_veh-28`（Boston）
15. `2021.09.30.19.11.40_veh-44`（Pittsburgh）
16. `2021.09.30.19.58.06_veh-44`（Pittsburgh）
17. `2021.10.01.12.54.53_veh-44`（Pittsburgh）
18. `2021.10.01.14.16.29_veh-44`（Pittsburgh）
19. `2021.10.01.14.49.24_veh-44`（Pittsburgh）
20. `2021.10.01.16.53.37_veh-44`（Pittsburgh）
21. `2021.10.01.17.28.18_veh-44`（Pittsburgh）
22. `2021.10.01.18.57.27_veh-44`（Pittsburgh）
23. `2021.10.05.07.31.14_veh-53`（Singapore）
24. `2021.10.05.08.05.31_veh-53`（Singapore）
25. `2021.10.05.08.44.14_veh-53`（Singapore）
26. `2021.10.08.02.06.16_veh-50`（Singapore）
27. `2021.10.08.02.40.29_veh-50`（Singapore）
28. `2021.10.08.03.22.59_veh-50`（Singapore）
29. `2021.10.08.03.56.25_veh-50`（Singapore）
30. `2021.10.08.05.41.56_veh-50`（Singapore）
31. `2021.10.08.06.38.01_veh-50`（Singapore）
32. `2021.10.08.07.31.13_veh-50`（Singapore）
33. `2021.10.08.08.24.52_veh-50`（Singapore）
34. `2021.10.08.08.58.44_veh-50`（Singapore）
35. `2021.10.12.13.17.59_veh-28`（Boston）
36. `2021.10.12.13.49.33_veh-28`（Boston）
37. `2021.10.12.14.34.49_veh-28`（Boston）
38. `2021.10.12.17.43.00_veh-28`（Boston）
39. `2021.10.12.18.48.46_veh-28`（Boston）
40. `2021.10.12.19.20.46_veh-28`（Boston）
41. `2021.10.12.19.52.52_veh-28`（Boston）

城市分布为 Boston 15、Pittsburgh 13、Singapore 13。冻结 `grid_points=15,140`、`valid_anchors_provisional=12,039`、257 个 DB 分片、分片总字节 `10,222,764,032 B`。冻结 grid 与 provisional anchors 只是规划字段，不是 extractor grid。

| 城市 | 父日志 | grid | provisional | read 硬上限 B | rchar 硬上限 B | output cap B |
|---|---:|---:|---:|---:|---:|---:|
| Boston | 15 | 4,844 | 3,438 | 40,466,391,040 | 105,166,962,688 | 1,128,267,776 |
| Pittsburgh | 13 | 5,291 | 4,437 | 33,748,480,000 | 100,290,248,704 | 1,225,785,344 |
| Singapore | 13 | 5,005 | 4,164 | 34,422,403,072 | 99,198,484,480 | 1,159,725,056 |
| 合计 | 41 | 15,140 | 12,039 | 108,637,274,112 | 304,655,695,872 | 3,513,778,176 |

逐父日志 `shard+map` 合计 `20,590,444,544 B`；按既有六点 D0/V0 的中位比例 `1.35558785353449` 粗估物理读约 `27,912,156,523 B`。缓存和共享负载未覆盖，因此估算不是保证或门槛。

规划活动时间 `3,436 s`；加 41 次 30 秒最小双采样间隔和 41 次 60 秒冷却、且没有额外门禁等待时约 `7,126 s`（1 小时 58 分 46 秒）。逐父日志 `timeout+cooldown` 上界合计 `46,740 s`；再计每个父日志最多 1,800 秒门禁等待的完整上界为 `120,540 s`。cutoff 会让未启动父日志保持 `NOT_STARTED`，因此不保证 41 个或任意更小数量全部完成。

## 3. 本地校验结果

- `validate_scaleout_bundle_v2` exit 0，状态 `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`。
- `validate_scaleout_batch_static_v1` exit 0，状态 `PASS_LOCAL_STATIC_CHECK_NOT_AUTHORIZED`。
- 校验器确认 41 个父日志字典序、revision 264、123 个上传文件、全部 ledger state 为 `NOT_STARTED`、每条 worker argv 与真实 driver 一致、`CUDA_VISIBLE_DEVICES=` 恰好一次且为空、历史父日志缺席。
- 最长本机证据路径为 232 个字符，小于 240。
- 固定时间得到 cutoff `13:55+08:00`，policy expiry 比 `cutoff+3000 秒` 多 300 秒。

## 4. 时间与最晚结束证明

plan 固定：

- `mainline_time_clock_basis=local`；
- `true_start_deadline=2026-11-03T14:00:00+08:00`；
- `true_next_mainline_action=2026-11-03T18:50:00+08:00`；
- `policy_expires_at=2026-11-03T14:50:00+08:00`。

driver 的真实启动 cutoff 为：

`min(14:00, 18:50 - 2880 s) - 300 s = 13:55:00+08:00`。

单父日志 worker SSH 本机上限为 3,000 秒。最后一个父日志若被启动，必严格早于 13:55，因此严格早于 14:45 返回；这早于 14:50 policy expiry，也早于 18:50 的另一主线时刻。时钟记录在 14:50 前仍未满 24 小时；未来每一步启动前仍须重新读取本机时间并由真实 `validate_plan` 复核。

## 5. 工程验收、deferred 投影、登记与释放顺序

- 四项硬门槛及放行条件不变：`load1 <= 24.0`、`MemAvailable >= 8 GiB`、I/O PSI `some avg60 <= 10.0`、`full avg60 <= 5.0`；真正放行要求连续两次 `some <= 2.0`、`full <= 1.0`。
- control-upload 与每个父日志在首次服务器写入或数据读取前最多等待 1,800 秒；一直不满足则 fail-closed。
- 每个父日志须满足 D0 正式工程验收，尤其 `records + formal_exclusions = extractor_grid`；extractor grid 从固定时间线按正式规则重算，不与冻结 `grid_points` 混用。
- 完整批次固定使用 `validate_full_batch_acceptance_v4.py`。
- **验收 preparer 必须从固定 pre-run ledger revision 264 直接投影 deferred 列表。** 不得从 d0b08、d0b05 或其他旧基准 plan 继承 deferred 状态。若 41 个均完成，pre-run 投影中批次外的 deferred 应只保留历史首个 D0；部分完成时按真实账本转换和既有 PARTIAL 路径处理，不伪造完成。
- cutoff 前未启动的父日志保持 `NOT_STARTED`，下一批再跑；runner 非成功退出且不得直接登记 batch-extract PASS 或 FAILED，须保留证据并由用户决定部分完成的登记方式。
- 已进入 `RUNNING` 的父日志若门禁或提取失败，则保留失败历史并转为 `FAILED_PRESERVED`，整批立即停止；不得静默重试或跳到下一父日志。
- 任一步失败、断线、超时、身份或 SHA 不符、状态不明均停止，保留证据和 hold；不重试、不清理、不自动重连、不放宽门槛。
- **收尾顺序固定为：本地验收 PASS → `record-result` → 确认条目和全部开关重新上锁 → 写 release record 并释放 hold。** `record-result` 或重新上锁失败时不得释放 hold。

## 6. 占用、另一主线和 VPN 检查

未来 approval JSON 必须走没有另一主线运行的路径：

- `other_mainline_server_action_running_user_confirmed=false`；
- `coexistence_decision_path=null`；
- `coexistence_decision_sha256=null`；
- `coexistence_other_mainline_job_name=null`；
- `coexistence_user_decision_verbatim=null`；
- `coexistence_other_mainline_reply_sha256=null`。

建议 occupancy window id 为 `d0b09-hold`。只有未来用户批准原文才能确认届时另一主线、窗口、VPN、本机唤醒和最短安静期事实；hold 不因时间到期自动释放，异常或状态未知时继续保留，等待用户决定。

VPN 检查方式与 d0b08 完全一致，固定引用 `D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md`（SHA-256 `def3f8bafa3a742e638dd828045c9726f19bfee16f1d06f89d62b7f268e2d6b0`）：

1. 在打开对应 gate **之前**，单独对精确命令 `rasdial`（不带任何参数，只列出当前连接）申请 `sandbox_permissions=require_escalated`，并写独立 VPN 检查方法记录。
2. 只有命令成功且完整输出包含字符串 `NEWSLAB442` 时，VPN 检查才通过；然后才允许 open 对应 gate。
3. 输出不含 `NEWSLAB442` 或命令报错时，不 open、不启动 runner；立即报告用户，等待用户手动连好 VPN 并明确说“继续”后，才重新做一次该检查。
4. 不得执行 `rasdial NEWSLAB442`，不得输入任何凭据，不得用 SSH 或连接 22 端口检查 VPN。
5. VPN 检查通过并成功 open 后，固定 runner 命令仍需另一次、独立的 `require_escalated` 请求及 runner 执行方式记录；本地 gate 的 init/open/close/record-result 不提权。
6. runner 运行期间若 VPN 断线，fail-closed：hold 保留，不续跑、不补跑、不重跑。

本批只做 CPU 提取，不在 GPU 启动进程，不写另一主线部署目录、写域或数据根；每次 VPN 检查和服务器动作的起止时间均须记录。不访问 B、mini、`data/h5`、`runtime`、GPU 或另一主线文件。

## 7. 固定 runner 命令（现在不得运行）

Control upload：

    & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b09' 'control-upload'

Batch extract：

    & 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b09' 'batch-extract'

未来每个动作必须有单独 approval JSON；VPN `rasdial` 检查和固定 runner 命令分别申请 `require_escalated`，各写方法记录。runner 返回或提权被拒后先 close，再读证据。control-upload 工程验收并 `record-result PASS` 后才可进入 batch-extract 的 VPN 检查与 open。

Claude 对本批有限核对 PASS、真实条目另行全锁初始化且用户明确批准前，上述命令不得运行。本请求不授权任何 policy 写入、服务器连接、真实数据读取、GPU、K、A4、训练或其他父日志。
