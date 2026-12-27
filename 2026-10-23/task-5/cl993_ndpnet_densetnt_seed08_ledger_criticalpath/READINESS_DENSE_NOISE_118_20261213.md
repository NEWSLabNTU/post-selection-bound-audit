# 只读回报：DenseTNT 噪声放到 118 的就绪情况

Tier 1 - 若写错，118 两张 4090 会照错的卡时或错的入口排期，最多白跑几十卡时；恢复：本件没有部署，也没有启动任何任务，改正后重排即可 [N01]。
Action: read-only [C01][C02]
Inputs: 科研（8）的四项只读要求（11:13 由主聊天转来）[N01]；12-11 在 118 上的 DenseTNT 零幅实测；冻结合同 r3。下游：科研（8）写 118 噪声放行

写于 2026-12-13 11:22，「NDPNet 和 DenseTNT 训练准备（2）」执行会话。时间为 UTC+08。

## 结论

- 权重和输入三颗都齐，盘放得下一颗种子。**但现在还不能直接放行正式噪声**，原因有三条：
  1. 118 上的入口是 r1，正幅要用 r3；r3 还要改两处才能跑齐三颗（第 1 节）。
  2. 三颗主账本都在 133 上写，闸 V 要求逐位一致。118 对 133 一行也不逐位相同，照现行判据，N2 在 118 上过不了闸 V（第 5 节）。
  3. 第二颗种子开始，118 的盘放不下（第 3 节）。
- 卡时：每颗零幅 20.13、正幅 41.00，合计 61.12；三颗 183.37，两张卡同跑约 91.7 小时 [C40][C41]。

## 1 已部署的入口

12-11 在 118 GPU1 跑 DenseTNT 的那套，在 `/home/thsxw/dense_x118_20261211`：

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `code/n0_ledger.py` | dac5ce251557084fccfc90524eb5e4955852ea41f84622fe2303c285f1bc9a59 | 噪声入口 r1 [C03][C10] |
| `code/x118_job.sh` | ea7c91cc2d959b5893f4b7093e716e3e44ed1cbc7c365ef89f8761f368dcc800 | 12-11 的作业脚本 [C04][C11] |

- 同一天 NDPNet 测工时的那套在 `ndp_hours118_20261211`，入口也是 r1 [C12]。这两个目录里没有 r2、r3 [C13]。
- **r1 不能跑正幅：** 落地位移记录和 64 KB 页是 r2、r3 才加的。r3 在本机，摘要 05657435c8ebc7aab1b301273521e0e5c9fb64d4713d2aaacbb65ea13c674061 [C14][C15]。
- **r3 还差两处，要出 r4：**
  - 训练顺序摘要表里有 06、07，没有 08，所以 08 的权重会被拒绝 [C16][C17]。08 的摘要已有，就是完训回执里的 9e516fca… [C18]。
  - N2 会连 O 一起算 [C19]；合同 r3 写的是不含 O [C20]。去掉 O 每颗省约 1.5 卡时 [C40][C42]。
- P、T、U、K、D 几项检查在 133 的 CPU 上对 r3 跑过，都通过 [C21][C22][C23]。118 的 numpy 是 2.2.6，133 是 1.26.4 [C24][C25]，正幅开跑前要在 118 上再过一遍 [N02]。

## 2 三颗种子的权重和输入

| 种子 | 权重 SHA-256 | 在 118 上的位置（`/home/thsxw/ndpnet_densetnt_dense_linux_20261202/` 下） |
|---|---|---|
| 20261006 | 3483cbf8639b… | `serial_20261006_20261007/formal_20261006/last.pt` [C30] |
| 20261007 | 9835d5fcee32… | `serial_20261006_20261007/formal_20261007/last.pt` [C31] |
| 20261008 | 205d819a7d18… | `formal_20261008_gpu0/formal_20261008/last.pt` [C32] |

- 三份权重都与各自的完训回执一致 [C33][C34][C18]。64 位全文在 `n0_entry\records\noise_ready118_01.txt` 第 167、171、175 行 [C05][C30][C31][C32]。
- 输入三颗共用，在 `/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1`：
  - `windows.jsonl` 5,858 行，摘要 7ebad77d… 与入口绑定的一致 [C35][C36]；
  - 5,858 个场景文件今天逐个解压核对，缺 0，错 0 [C37]。
- **缺的：**
  - 入口 r4（第 1 节）；
  - 闸的比对对象。三颗主账本在 133；118 上有的是 06 的 95 窗对照 [C38][N02]。

## 3 盘

11:16 读到 [C50]：

| 位置 | 可用 |
|---|---|
| `/`（`/home` 同盘） | 115.15 GB [C51] |
| `/mnt/renegade` | 39.21 GB [C52] |
| NAS 挂载 | 18.34 TB；配额没查 [C53][N02] |

- 每颗要写：零幅 20.83 GB，正幅 61.08 GB，合计 81.91 GB [C54]。三条大 δ 曲线另要 118.54 GB [C54]。
- **`/` 放得下一颗，放不下两颗。** 第二颗开始前，要么直接写 NAS，要么把第一颗搬到 NAS 再删本地。后一种要负责人写明主机和路径的原话 [N02]。
- 这时 MTR 06 的噪声账本还在往 118 写 [C55][C56]，放行当天要再读一次 df。

## 4 卡时

用 12-11 在 118 GPU1 的实测计时（95 窗、171,235 次前向，每臂每秒 85.7–86.1 次）[C43][C57]，按 12-08 定下的规则外推到 5,858 窗。同一个脚本先把 133 的旧结果逐字节重算了出来 [C07][C44]。三颗的窗和动作相同，所以每颗的数一样。

| 每颗种子，118 一张 4090 | 卡时 |
|---|---|
| 零幅：闸 R 9.84 + 闸 V 10.29 | **20.13** [C40][C45] |
| 正幅 0.1 m 子集：N1 9.84 + N1b 10.58 + N2 两个 ε 各 10.29 | **41.00** [C40][C45] |
| 合计 | **61.12** [C40] |
| 另：三条大 δ 曲线（正幅，另外排） | 61.26 [C40] |

- 三颗合计 183.37 卡时，两张卡同跑 91.69 小时 [C41]。你手上的 224.3 卡时是 12-07 的旧估计，把主账本也算在内，口径不同 [C46]。
- 这些数不含启动、比对和搬盘。正幅按零幅的速率算；N1b 多出的输入时间取自 CPU 替身 [N02]。
- **可能更慢：** 133 上 06、07 主账本实际用了同一种外推的 2.322 和 3.226 倍，推断是同卡有别人的任务 [C47][C48][N02]。118 若有人同卡，也会这样。
- **可能更快：** 12-11 那次一个进程平均用到 GPU1 的 34.7% [C49]，一张卡同跑几个进程也许能缩短。没有实测过。入口可以按窗口清单分片；它不能续跑，所以分片本来也需要 [C58][C59][N02]。

## 5 要你定的：闸 V 和闸 R 在 118 上对什么比

- **闸 V（N2）：** 登记要求零幅 N2 与主账本逐动作逐位一致 [C60]。12-11 的 95 窗里，118 对 133 逐位相同的是 0 行 [C61]，所以 N2 放 118、对 133 的主账本，必定过不了 [N02]。
- **闸 R（N1、N1b）：** 容差是 1e-3 m 且 Top-1 相同 [C60]，比的是每窗的 S0。95 窗都过，最大差 1.53e-5 m [C62]。但同一批窗里，全部动作有 0.128% 超过 1e-3 m [C63]。S0 若同样比例，5,858 窗里预计约 7.5 窗不过 [C64]，而闸 R 一窗不过就算失败 [N02]。
- **118 自己能重现自己：** 冒烟和正式是两个进程，共有的 2 窗、三臂 802 行全部逐位相同 [C06][C65][C66][C67]。量还小，但没有反例。

两种放法：

| | 甲：按臂拆开 | 乙：整颗放 118 |
|---|---|---|
| 做法 | N1、N1b、闸 R 在 118；N2、闸 V 留在 133 | 先在 118 重写一份该颗主账本，闸 V、闸 R 都对它比 |
| 判据 | 不改 | 要负责人裁定：比对对象从正式账本换成 118 的这份 [N02] |
| 卡时 | 118 每颗 30.26 [C68]；133 每颗 25.45 [C69] | 118 三颗 215.85，两张卡 107.9 小时 [C41] |
| 盘 | 118 每颗 49.59 GB [C70] | 每颗再加 11.24 GB [C54] |
| 风险 | 闸 R 可能有几窗不过；133 要和 MTR 排队 | 噪声读数的基准与主读数不是同一份账本，要披露 |

**我的建议是先花几分钟测闸 R，再选。** 在 118 上把 5,858 窗的 S0 各算一次，同 133 主账本的 S0 比，估计 3.3 分钟一颗 [C71]。三颗都过，用甲；有一窗不过，N1 也只能走乙 [N02]。

## 6 放行前的次序（建议）

1. 在本机出 r4：加 08 的顺序摘要、N2 去掉 O、加一个 S0 单算的臂；附差异。
2. 放行部署，在 118 的 CPU 上过 P、T、U、K、D。
3. S0 全窗预查，三颗共约 10 分钟 [C71]；结果交你选甲或乙。
4. 正式开跑，按窗口分片，从 06 起。

## 7 这次没做的

- 没有部署、启动或停止任何任务，没有写 118，也没有读标签 [C01][C02][N01]。11:16 两张卡上都还是 MTR 06 的噪声任务 [C55][C56]。
- 133 上 DenseTNT 08 账本没有受影响，跑完和读回的交付照常先交。

SUPERSEDED-OK n0_ledger.py the report names r1 because it is the version found on 118; r3 is cited separately

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl428_womd_addendum04_freeze
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\scripts\ready118_01.sh | 10c3e5e85e2b2bbf228c36f472ff137d8e3ef4b0c429adb97720b05fcc700e3e
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\scripts\ready118_02.sh | fbc8b61205b87fcc0127dae7bdc6c405655c9e4eb7c93f7a2511dc5db19c9b5d
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\code\n0_ledger.py | dac5ce251557084fccfc90524eb5e4955852ea41f84622fe2303c285f1bc9a59
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\code\x118_job.sh | ea7c91cc2d959b5893f4b7093e716e3e44ed1cbc7c365ef89f8761f368dcc800
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 2cc5a98c667b27f620335960fff86a9ca5766f84eb6fd39c72f8cc6d6229c5f5
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | 1577b7acf36aaf8682cc5a5c904ba1aa00c93c51d355064e623c0d43948c6a1d
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\hours118.py | e104b6ad2e370dd5246adef194781b782a85839512e5864551baac54aa9ec967
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 113 | contains "dac5ce251557084fccfc90524eb5e4955852ea41f84622fe2303c285f1bc9a59  code/n0_ledger.py"
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | regex ^ea7c91cc2d959b5893f4b7093e716e3e44ed1cbc7c365ef89f8761f368dcc800  code/x118_job\.sh | exactly 1
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 137 | contains "/home/thsxw/ndp_hours118_20261211/code/n0_ledger.py 21686"
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | regex ^/home/thsxw/.*/n0_ | exactly 2
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 05657435c8ebc7aab1b301273521e0e5c9fb64d4713d2aaacbb65ea13c674061
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 39 | contains "r3 supersedes n0_ledger_r2.py (458d3548): each arm's SQLite file is created with PRAGMA page_size=65536"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 154 | contains "expected_order = {20261006:"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 157 | contains "order_sha256=expected_order[args.seed]"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 176 | contains "205d819a7d18e8fcd91ff32821af4c37b4dac5b77dd66573f994086072293d0d", "run": {"seed": 20261008, "order_sha256": "9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 115 | contains "for k, r, o, i in actions(row)]"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 102 | contains "with N2 without O"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\standin_04\run.log | 6 | contains "N0_CHECKS PASS"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\standin_04\run.log | 12 | contains "N0_K PASS"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\standin_04\run.log | 19 | contains "N0_D PASS"
C24 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 179 | contains "PKG numpy 2.2.6"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\fetch133_rows_01.txt | 28 | contains "numpy 1.26.4"
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 167 | contains "3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce 5907303 /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261006/last.pt"
C31 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 171 | contains "9835d5fcee321f277b0b3d1989c724b3bb51f1bb28b5fc961be7edc52178a156 5907239 /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261007/last.pt"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 175 | contains "205d819a7d18e8fcd91ff32821af4c37b4dac5b77dd66573f994086072293d0d 5907239 /home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0/formal_20261008/last.pt"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 168 | contains "formal_20261006.complete.json {"epoch": 30, "exit_code": 0, "bytes": 5907303, "checkpoint_sha256": "3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 172 | contains "formal_20261007.complete.json {"epoch": 30, "exit_code": 0, "bytes": 5907239, "checkpoint_sha256": "9835d5fcee321f277b0b3d1989c724b3bb51f1bb28b5fc961be7edc52178a156"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 177 | contains "WINDOWS_JSONL 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90 rows 5858"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 55 | contains "7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90"
C37 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 178 | contains "PAYLOADS ok 5858 missing 0 bad 0 of 5858"
C38 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | regex ref/ledger06_fh95\.sqlite$ | exactly 1
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 15 | contains "SEED_HOURS 118 without_O zero 20.13 reading_subset 41.00 curves 61.26 zero_plus_subset 61.12"
C41 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 16 | contains "zero_plus_subset 183.37 two_cards_wall_h 91.69 all 367.16 with_own_main 215.85 two_cards_wall_h 107.92"
C42 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 17 | contains "zero_plus_subset 62.62"
C43 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 13 | contains "RATE 118 main_0 85.72 N1_0 85.87 N2_0 86.06"
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 2 | contains "REPRODUCED_133 bitwise 22911c38efef00224f6cb3ce7b80d77b65a2e45affca300b8a9dfb59c25e9e59"
C45 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 14 | contains "N1 9.84 N1b 10.58 N2_with_O 10.79 N2_without_O 10.29 gate_R 9.84 gate_V_with_O 10.79 gate_V_without_O 10.29"
C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\NOTE_DENSETNT_NOISE_TIME_07SOLO_20261207.md | 39 | contains "Three DenseTNT seeds, main ledger plus noise reading subset: 224.3 card-hours"
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md | regex 20\.423 h .* 2\.322  | exactly 1
C48 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md | regex 28\.372 h .* 3\.226  | exactly 1
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\UTIL118_20261213.txt | 2 | contains "GPU1 samples 198 util_mean 34.7"
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 8 | contains "NOW 2026-12-13T11:16:36+08:00 HOST newslab-118-server"
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 51 | contains "115145146368"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 52 | contains "39206768640"
C53 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 54 | contains "18339489632256"
C54 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 23 | contains "STORAGE_GB without_O zero 20.83 reading_subset 61.08 zero_plus_subset 81.91 curves 118.54 own_main 11.24"
C55 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 18 | contains "/home/thsxw/mtr_eval_118_20261212/prod_r1/chain_r3/noise/ledger_4090_r3.py supervise"
C56 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_01.txt | 22 | contains "/home/thsxw/mtr_eval_118_20261212/prod_r1/chain_r3/noise/ledger_4090_r3.py supervise"
C57 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 3 | contains ""forwards": 171235"
C58 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 371 | contains "'--windows'"
C59 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 380 | contains "exist_ok=False"
C60 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "最大绝对差 ≤ 1e-3 m 且 Top-1 相同，模态概率的最大差照报。闸 V 仍是逐位一致"
C61 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\X118_SUMMARY_20261211.txt | 9 | contains "CROSS_ARM N2_0 rows 58756 bitwise_equal 0"
C62 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | 16 | contains "KIND S0 rows 95 over_1e-3_m 0 top_flips 0 max_abs_m 1.5259126485034358e-05"
C63 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | 17 | contains "ALL rows 58756 over_1e-3_m 75 share 0.0012764653822588332"
C64 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 22 | contains "7.48 windows of 5858"
C65 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | 9 | contains "CROSS_PROCESS main_0 windows 2 rows 308 bitwise_equal 308"
C66 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | 11 | contains "CROSS_PROCESS N1_0 windows 2 rows 186 bitwise_equal 186"
C67 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\noise_ready118_02.txt | 12 | contains "CROSS_PROCESS N2_0 windows 2 rows 308 bitwise_equal 308"
C68 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 19 | contains "SPLIT 118 R_side_without_O 30.26"
C69 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 12 | contains "V_side_without_O 25.45"
C70 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 25 | contains "R_side 49.59"
C71 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\noise118_readiness\HOURS118_20261213.txt | 21 | contains "minutes 3.3"
N01 | nocode | 主聊天转来的四项要求与只读范围，本会话照做
N02 | nocode | 本会话的推断、建议或没有实测的说明，正文已写明依据
```
