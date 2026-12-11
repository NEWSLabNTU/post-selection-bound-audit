# CL977 交付：冻结部署、替身演练与真实绑定预检（补充 01）

Tier 2 - 交付已运行的单次替身与绑定预检，误判会影响后续签署和卡上显存估算，可由公开回执、原始采样和绑定文件复核。
Action: none

| 系统 | 真实绑定 SHA-256 |
|---|---|
| 20261006 | `531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41` [C01] |
| 20261007 | `491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0` [C02] |
| 20261008 | `1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca` [C03] |

- **W1 回执 SUCCESS**，退出码 0，`receipt_utc = 2026-12-05T20:35:03Z`（台北 2026-12-06 04:35:03），落在首槽。回执 H5 字段为 null。[C04][C06]
- **GPU 0 worker 显存峰值 768 MiB**，首次见于 `2026-12-05T17:54:01.631Z`（台北 01:54:01.631）。GPU 0 总显存 32,607 MiB。峰值首次出现在拟合阶段，等待发布阶段也持续达到同一峰值。[C05]
- **等槽阶段 768 MiB**。成功路径在发布前调用 `sleep_until`。CSV 末段的 `do_select` 从台北 01:54:18.191 持续到最后样本 04:35:02.346，连续 6,399 笔全为 768 MiB。这个起点是按等待通道推定的首个采样点，精确进入等待的时刻未直接观测。[C05][C15]
- **MPS**：起跑与收尾两次 `pgrep` 和 `nvidia-smi pmon` 均未见 MPS server，两次均无对应卡可报。检查只读，结论限于这两次观察。[C07][C09]

## 验收

| 项 | 实测与单项负例 |
|---|---|
| P1 | 241 的 `code_v5` 通过部署清单 48/48 项和可执行清单 38 项摘要核对。首轮选中的清单首项是空文件，无法翻转字节。续接时复核原部署，改用非空的 `cl449/codefiles.py`，该文件的单字节变动副本被拒绝。冻结包及已部署文件未改，W1 只启动一次。[C07][C13][C16] |
| P2 | 系统 20261006，用冻结入口及 A 族种子 1，参数为 10,800 / 1,800 / 28,800 秒。用 worker argv 记录的启动基准 `1796492103` 核对，回执在首槽，绑定摘要与绑定字节一致。回执绑定摘要改一位后拒绝。[C04][C06][C07] |
| P3 | 与 CL965 R1 同系统的暂存原字节副本比较，先核该副本与 R1 公开回执摘要一致。全部 70 个数组 dtype、shape 和原字节一致。交接物摘要不同，元数据仅 `identity.binding_sha256` 不同。数组副本中改一个数后拒绝。只临时读了 W1 替身交接物并恢复本轮权限，R1 封存目录无需动。[C06][C07][C14] |
| P4 | `sample_w1.py` 只保留 GPU 0 上 PID 2941135 的占用。7,166 笔样本，使用 CSV 的单调时钟计算 7,165 个相邻间隔，最大值 1.575184 秒，中位数 1.507017 秒，无间隔超过 2 秒。734 笔无 GPU 记录，均保留 `NO_RECORD`。CPU VmHWM 峰值 2,232,984 KiB。无 GPU 的采样器 PID 负例返回 `NO_RECORD`。[C05][C06][C17] |
| P5 | 冻结生成器三次退出均为 0，三份 `real_binding_ok` 均为真。回传文件 SHA-256 与 241 生成输出逐份一致。将一份副本的解锁摘要换为另一系统的摘要后拒绝。[C01][C02][C03][C08] |
| P6 | 三份解锁所指登记的摘要一致，均与规格第 112 行相符。dev H5 仅取 `os.stat`，大小 23,043,800,111 字节，修改时刻为 `2026-11-11T09:35:19.377216+00:00`。缓存头 H5 摘要字段等于 `realbind` 固定值。登记期望摘要改一位后拒绝。[C08][C18] |

## 补充 01：W1 分段与同卡记录

- 从 worker 显存首次大于 0（台北 01:53:28.468）到首槽发布（04:35:03），以末段连续的 `do_select` 及冻结 worker 在发布前调用 `sleep_until` 的顺序划分。首个连续等待样本为 01:54:18.191。它之前有 33 笔正显存样本，其中 11 笔达到 768 MiB，首次在 01:54:01.631。末段直至最后样本共有 6,399 笔，均为 768 MiB。分界来自采样推定，精确进入等待的时刻未直接观测。[C04][C05][C15]
- 本会话收到补充时，W1 已发布回执且采样已结束。按补充规定不重跑。未开始记录同卡其他计算进程的逐次 PID、用户、显存，因此三项统计均缺：其他计算进程总显存的最小值、最大值及任意 3 小时窗口内最大上涨量。整卡已用量包含其他类别的占用，无法据此还原所需逐进程序列。P4b 和重复 PID 负例均未执行，已写入验收计划补页。[C05][C22][C24]
- WALK 增补 01 将 W5 改为启动前检查 GPU 0 剩余显存、MPS 与同卡计算进程。其余量取同卡最大上涨量与 worker 峰值 10% 的较大者。可计算的后者是 76.8 MiB；前者缺测，因此无法从 W1 得出完整余量与 W5 数值门槛。更新版未签署放行单已同步条件 3。原 WALK 与先前交付保持原样。[C05][C23][C25][C26]

## 前提与交付

| 前提 | 核对结果 |
|---|---|
| 派发与执行边界 | CL977 和负责人消息授权 W0–W2。SSH 仅到 241，经派发指定包装器，调用先读 `nvidia-smi` 及 `free -g`。采样与替身启动沿用派发所列优先级。[C07][C10][C11][C17][C19] |
| 验收计划 | `ACCEPTANCE_PLAN_CL977.md` 摘要在首次运行前记录于 `PLAN_SHA256.txt`。P1 针对空文件的修正和续接脚本在 W1 启动前另存补记。[C12][C13][C20] |
| 读取范围 | 只读两份替身交接物字节。dev H5 未打开、读取或哈希，未调用 `check_split`、构造真实读取器或启动真实拟合。规范根及远端放行文件未写，访问日志未追加。[C06][C08][C10][C14][C18] |
| 交付文件 | 本目录保存三份绑定、原始采样 CSV、公开回执、收取与预检输出、核对和采样脚本。更新版已填放行单仍未签署，W5 按增补 01 采用剩余显存门槛，余量尚待统筹核定。当前环境未找到 Claude Science 连接。[C01][C02][C03][C04][C05][C06][C08][C11][C21][C23][C25][N01] |

```claims
C01 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41
C02 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261007.json | 491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0
C03 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261008.json | 1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca
C04 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\w1_receipt.json | 8aa332e5005340d7680c9fc55685c5193ccab745d3e8b12b72aabb619cacbbee
C05 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\w1_gpu_samples.csv | 578328c90e8918fb3711af8d7fb7dbc955f2ed70bcf6e26ad2109bf442f7458f
C06 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\w1_collection_output.txt | c2c5b2648eb99df68e7ff327843e11ba3c1305ed61869ae7e69b14082e224209
C07 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\w0_w1_launch.txt | dfaa68000475e86b5d7432ae22164f6fbc5f0c98ef5db95dd5dc4a5d2a99f135
C08 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\w2_precheck_output.txt | be33cd389eabcbc2d0713149334e317ed9ef34198d8d6c3264e7883cf3a0b319
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6030_10.4.42.241\stdout.txt | eef7d221a4f9d774285d05debb4d04a71704bf7401dfe4d7979c4e5a72da9939
C10 | sha | T5\cl977_heldout7b_blindfit_w0_w2\DISPATCH_CL977_BLINDFIT_W0_W2.md | 6e6f8f1584fc4caa7e880a58abf0f1e8d7b1ed31b6e71cb7bfc1cb620a54c85f
C11 | sha | T5\cl977_heldout7b_blindfit_w0_w2\OWNER_MESSAGE_2026-12-06_0121.txt | 0990d58fc547c2abbcd1748adfee8d257e86693b68338ca034085df7ae1f5c8a
C12 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\ACCEPTANCE_PLAN_CL977.md | f19842172503959da7ddac3e00e67b0d175f0c88c6a6dc2981d55d1644af59c3
C13 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\ACCEPTANCE_PLAN_CL977_ADDENDUM.md | 045b5916cb367204b75caec48bf7d3e9e81c5c2949f8d53b8a7eadbfb8608822
C14 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\verify_w1.py | 8a0315ee20849e43465ba8b1307f8873043bd53c5c6228007840b3c499209d6c
C15 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 343 | contains "sleep_until(slot_time(slots, k))"
C16 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\w0_initial.txt | 868242a3bbe6ed690f94f5cd9adc38a78ad7abec2fb034aaa2ed833e0fa2ec73
C17 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\sample_w1.py | 52d6d3e18dcae7b1988d30cd3472617a2e5a45c484fa072fe4be9f8218762761
C18 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\precheck_w2.py | e2ef951112c2d7bc135d2dd51b246720e9134773b36d17c188b7014cd546dd93
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C20 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\PLAN_SHA256.txt | 65bda151d1ca754f10cbf7ab16d1cc82008a90346b58276bb35043e48d3c363e
C21 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\RELEASE_SHEET_CL977_BLINDFIT_REAL_UNSIGNED.md | 0565aa9e507ebdc1132e51a0b1b418a032044b0f844ecfc9bd5e33cbfad6e07e
C22 | sha | T5\cl977_heldout7b_blindfit_w0_w2\SUPPLEMENT_01_CL977_W1_SAMECARD.md | 58f25d984dff941259755776a4c11b9059d648deb3e327a22d5ebe424830b838
C23 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206_ADDENDUM_01_W5.md | 8a64384e666da334af25f1b6ec874fdddb39746d36881712fb5ff4ea68ac8774
C24 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\ACCEPTANCE_PLAN_CL977_P4B.md | 0a5417014ea072c8b262838250f7b027ca1192725b41554ed2232ee31c339f01
C25 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\RELEASE_SHEET_CL977_BLINDFIT_REAL_UNSIGNED_2.md | 7366e084c9922561e2952fe6d75237fa6d2c10b5c9ece4ef04aa1d50cf424660
C26 | sha | T5\cl974_keyan3_rulings_blindfit_w5_w12\RULINGS_2026-12-06_0117_blindfit_w5_w12.md | b242783ae59bcade4a590e39a94a0f0231048130fca3698673f0e665ff9496b5
N01 | nocode | 工作区交付与会话状态
```
