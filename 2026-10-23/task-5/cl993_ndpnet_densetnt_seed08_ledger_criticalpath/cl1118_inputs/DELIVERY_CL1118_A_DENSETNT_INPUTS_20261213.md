# 交付 CL1118 甲节：DenseTNT 三颗主账与 WOMD 读取要的无标签件（133，只读）

Tier 0 - 若写错，读取前的绑定会用错摘要；恢复：133 上没有写任何东西，重跑一遍约六分钟。

Action: read-only

时间：2026-12-13 22:10。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1118 r2 的甲节 [C01]；133 上两个授权目录（只读）；本线已存的记录。没有占卡，没有碰标签，没有往 241 传东西，没有连 118 和 142 去做本件的事 [N01]。

## 1. 结论

- **D-1 到 D-5 都有实测值，没有一项与已交付的不符** [C02]。三颗整库摘要今天重算过，与 CL1091 交付的逐颗相同 [C03][C04][C05]。
- **三颗都补做了全表的身份核对。** 每颗 3,299,254 行，逐行比了窗口、SDC、时刻、动作、用到的对象、删去的和换入的对象、模型、种子、权重摘要，不符 0 行 [C06]。CL1094 里“全表逐行核对没有做”这一条，身份列部分可以划掉；坐标和分数仍然没有逐行核 [C07][N02]。
- **K31 特征表：这条线没有。** 133 的两个目录和本机的两个目录里都没有找到 [C08][C09]。历史包是齐的，可以由它重算 [N02]。
- **排传输前请看 D-5：** 133 系统盘只剩 19.8 GB [C10]，08 主账就在这个盘上。抽取件应落在 `/mnt/p5plus`，那里剩 61.2 GB [C11][N02]。

每个值、完整路径、64 位摘要和出处都在 `cl1118_inputs\FACTS_CL1118_r2.tsv`（122 行，脚本写出，可以直接绑定）[C12][C13]。下面只列要点。

## 2. D-1 三颗主账

| 种子 | 位置（133） | 字节数 | 行数 | 整库 SHA-256 | 回执 SHA-256 | 算摘要的时间（12-13） |
|---|---|---|---|---|---|---|
| 06 [C03][C14] | `/mnt/p5plus/…/ledger_densetnt_20261006/` | 28,961,202,176 | 3,299,254 | c28be9c0ce3b… | 431aca2358d1… | 21:59:28–22:00:15 |
| 07 [C04][C15] | `/mnt/p5plus/…/ledger_densetnt_20261007/` | 28,961,202,176 | 3,299,254 | a11df3c004a4… | a3034e32c9c2… | 22:01:14–22:02:03 |
| 08 [C05][C16] | `/var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_20261008/` | 28,961,202,176 | 3,299,254 | bc85b9a33128… | 7184f55a888f… | 22:02:36–22:03:45 |

- 行数这次是走完全表数出来的，不只是抄回执。每颗 5,858 窗：原生 5,858 行，删除 148,468 行，顺序对照 148,468 行，替换 2,996,460 行，与窗口表推出的相同 [C17]。
- 回执原件已拷到 `cl1118_inputs\receipts\`，逐字节与 133 上的相同 [C18]。
- 读取前后，库的字节数、修改时间和目录清单都没有变，没有产生旁文件 [C19][C20]。
- 06、07 的适配器摘要相同，08 的不同。原因在 CL1092 已查清，CL1093 已接受：核对表多一条，不进建库和前向 [C21]。

**读回签收记录：**

| 种子 | 写完以后的读回原始输出 | 统筹的接受 |
|---|---|---|
| 06 | `n0_entry\records\cl1092_readback06_final_01.txt` [C22] | CL1093 第 24 行 [C21] |
| 07 | `n0_entry\records\cl1092_readback07_final_01.txt` [C23] | 同上 |
| 08 | `n0_entry\records\readback08_final_01.txt` [C24]，核对 `CHECK_READBACK_FINAL_02.txt` [C25] | 没有单独一份写“接受 08 读回”的文件；CL1094 第 3 节把它列为终态交付里的记录 [C26] |

这三份都只读回第一个窗口 [C07]。

## 3. D-2 08 实际用的输入根

- 输入根是 `/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1` [C27]，与权重和输出不在同一个盘。
- 依据链：启动记录写明启动脚本和它的摘要 a3ee0ecddba5…，133 上的脚本今天就是这个摘要 [C28]；脚本里的 `--inputs` 指向上面的目录 [C27]。
- 窗口表 `windows.jsonl`：7ebad77db0aa…，3,375,408 字节，5,858 行；与 08 回执里的 `action_table_sha256` 相同 [C29][C30]。

## 4. D-3 历史包

| 项 | 实测 |
|---|---|
| 展开后的目录 | `/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1`，5,860 个文件，2,656,825,634 字节 [C31] |
| 历史件 | 5,858 个，共 2,653,450,001 字节；逐个解压后与窗口表里的摘要比，不同 0 个 [C32][C33] |
| 归档 | 133 上 `native_history_complete_v1.tar`，2,661,324,800 字节，83db559aaeb1… [C34] |
| 本机副本 | `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\native_history_stream_v1.tar`，同字节数、同摘要 [C35] |
| 描述符 | `scenario_descriptor_set.pb`，11,807 字节，3b305b7c8d28…；`entry` 和 `entry_s08` 各一份，相同 [C36][C37] |
| K31 特征表 | 没有 [C08][C09] |

- 归档在本机也有，所以送到读取线不一定要从 133 出 [N02]。
- 本机同目录里的 `native_history_v1.tar` 是较早的不完整件，不要用 [N02]。
- 历史只到原始第 0–20 步，以后的状态和标注字段在建的时候就删掉了 [C38][C39]。
- 查 K31 的办法：按文件名找含 feature 的。133 上 10 个，是 numpy 自带的测试和我做演练时的空目录名；本机 6 个，是代码和一份说明。都不是特征表 [C08][C09]。只查了名字，没有逐个打开文件 [N03]。

## 5. D-4 三份名单

| 名单 | 241 上的文件（12-03 取回） | 条数 | SHA-256 |
|---|---|---|---|
| 初始名单 | `/mnt/evo/thsxw/womd_eval/formal_v1/stage0/windows.jsonl` [C40] | 5,867 | 968ef87069c6… |
| 排除表 | `/mnt/evo/thsxw/womd_eval/formal_v1/EXCLUDED_INPUT_WINDOWS.jsonl` [C41] | 9 | ae4127bfed3b… |
| 缓存名单 | `/mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl` [C42] | 5,858 | cde6c99cc984… |

本机副本在 `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\indexes\` 下，摘要相同 [C40][C41][C42]。

- **三份正好拼得上。** 缓存名单加排除表等于初始名单，没有重复 [C43][C44]；`superset_index` 就是初始名单里从 0 起的行号，三份一致 [C45][C46]。
- 缓存名单和主账的窗口表顺序相同 [C47]。SDC、上下文对象和窗外对象也与初始名单逐窗一致 [C48]。
- **排除原因只有一种：** 预处理时 `common_utils.py` 第 197 行报 `IndexError`，下标越界、轴长为 0 [C49]。规则里说的就是 `find_true_segments` 遇到空掩码的这种异常 [C51]。
- **原因的出处：** 登记第 50 行 [C50] 和评估派发的 A5 条 [C51]。两处都规定只接受这一种异常，逐个记录，上限是排除前窗口数的百分之一。这次是 9 个，上限 58 个 [N02]。
- 九个场景的 ID 和序号在事实表里 [C12]。
- **与原生前全集的绑定到什么程度：** 12-03 建历史包时，从 20 个原始分片里读出 5,867 个场景，个数与初始名单相同 [C52]。5,858 个缓存场景是按 ID 在分片里找到的 [C53]。九个被排除的场景没有按 ID 回原始分片核过 [N03]。

## 6. D-5 空间和路径

| 卷 | 可用字节（12-13 22:06:23） | 放着 |
|---|---|---|
| `/mnt/p5plus` | 61,207,379,968 [C11] | 06、07、历史包 |
| `/` | 19,828,998,144 [C10] | 08 |

- 系统盘从 12-13 13:49 的 136.7 GB [C54] 降到现在的 19.8 GB。MTR 线今天下午预计它自己的段写完以后剩约 19.8 GB，对得上 [C55]。间隔一分钟的两次读数只差 8,192 字节 [C10][C56]，没有看到还在快速下降 [N02]。
- 读取线估的抽取件每颗 9,676,711,982 字节、三颗 29,030,135,946 字节 [C57]。三颗都落在 `/mnt/p5plus` 后还剩约 32.2 GB [C58]。在系统盘上放一颗只剩约 10.2 GB [C59]，不建议 [N02]。
- **直连 133 到 241：** 本线没有记录，也没有试 [N03]。
- **经实验室 NAS 中转：** 有记录，是 MTR 线用过的路：133 写 NAS，241 从同一挂载路径读，12-12 拼合成功 [C60]。
- **133 写 NAS 的实测：** 同一批 12,155,075,807 字节，单线程 17.3 MB/s [C61]，六线程 29.4 MB/s [C62]。CL1091 第 4 节我只写了单线程那一个，这里补全 [N02]。
- 按这两个速度，一颗抽取件约 9.3 或 5.5 分钟，三颗约 28.0 或 16.5 分钟 [N04]。241 从 NAS 读的速度没有记录 [N03]。

## 7. 与读取线清单不同的地方

| 清单写的 [C63] | 实际 |
|---|---|
| 08 输入根待回执 | 与 06、07 同一个 `native_v1` [C27] |
| 整库摘要、写完后的读回待交 | 已有，见第 2 节 |
| 历史包位置待交 | 133 和本机各一份，见第 4 节 |
| 实际排除表待交 | 已有，见第 5 节 |
| K31 特征表待交 | 没有，要由读取线从历史包重算 [N02] |

## 8. 怎么核的

- 验收计划、脚本和核对程序的摘要在 21:59:26 记下 [C64]，第一次读 133 在 21:59:27 [C65]。
- 在真实记录上做了 31 处单字段改动，都只让对应的那一条不过 [C66][C67]。逐行核对的程序先在编造的小库上试过：换一个对象、少一行都能查出 [C68]。
- 原始输出：`n0_entry\records\` 下的 `cl1118_ledger06_01.txt` [C14]、`cl1118_ledger07_01.txt` [C15]、`cl1118_ledger08_01.txt` [C16]、`cl1118_inputs_01.txt` [C34]、`cl1118_space133_01.txt` [C10]。核对输出：`cl1118_inputs\outputs\CHECK_CL1118_01.txt` [C69]。
- 全程 nice 19。读的时候 133 的卡上有一个本账户的进程在跑，占 6.7 GB 左右；我没有碰它 [C70][N01]。

**与派发理由相反的证据：** 没有发现 [N03]。

**自行修复（1 处）：** 事实表第一版把 `df -i` 的剩余 inode 数 111,055,747 当成了系统盘的可用字节，多出一行错的。改了读取办法，重出第二版；第一版 `FACTS_CL1118.tsv` 留着，不要用 [C71][N01]。空间脚本和事实表程序是读完账本以后才写的，不在 21:59 那份摘要清单里 [N01]。

**没有做的：** 没有做传输件，没有往 241 传；没有核坐标和分数；没有去看 NAS 上的归档副本（不在本件访问块里）[N01]。

```access
READ   | pc  | T5\cl1118_dispatch_womd_label_free_inputs_three_lines
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
READ   | pc  | T5\cl1093_gate_cl1092_return_and_sources_digest_133
READ   | pc  | T5\cl1094_gate_cl1093_sources_digest_return
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\*
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 133 | /var/tmp/thsxw_dense08_root_20261211
FORBID | 142 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl1118_dispatch_womd_label_free_inputs_three_lines\DISPATCH_CL1118_WOMD_LABEL_FREE_INPUTS_THREE_LINES_r2.md | b7b730e84564154f2bc9a4916c22772a2ae7e7cb2ef788cb4800ebc1b8163f5a
C02 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^RESULT PASS checks failed 0$ | exactly 1
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS 20261006 b whole-file digest = the one delivered in CL1091  | exactly 1
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS 20261007 b whole-file digest = the one delivered in CL1091  | exactly 1
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS 20261008 b whole-file digest = the one delivered in CL1091  | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS \d+ k rows whose window, SDC, anchor, action, ids, outgoing, incoming, model, seed or weight digest differ . observed 0 . expected 0$ | exactly 3
C07 | line | T5\cl1094_gate_cl1093_sources_digest_return\GATE_CL1094_CL1093_SOURCES_DIGEST_RETURN.md | 42 | contains "没有做的：全表逐行核对（三颗都只读回了第一窗口）"
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^FEATURE_NAMES 10$ | exactly 1
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\MAKE_FACTS_02.txt | 1 | contains "with feature in the name 6 distinct names"
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_space133_01.txt | regex ^/dev/nvme0n1p2 +1967317549056 +1847478730752 +19828998144 +99% /$ | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_space133_01.txt | regex ^/dev/nvme1n1p1 +983349346304 +912123158528 +61207379968 +94% /mnt/p5plus$ | exactly 2
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 5832f19daa313c02c5951832237bfe1c0ef6cc197900dc6b00f38ee4e7f48ed9
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\MAKE_FACTS_02.txt | regex ^FACT_ROWS 122$ | exactly 1
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_ledger06_01.txt | 4d98d2c26b992c81ea223fb9dec19c641bba659b31e31b9d002a9121c89be913
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_ledger07_01.txt | 8c477974063a65b2f3cf5a5ab658e583aac29b5c8c3521bd9b804a38b565312e
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_ledger08_01.txt | 07d31b5288acd71dcdc7de9082f6b004ebcfcecbc6ea5701d597869905aca04f
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS \d+ j rows by action kind .* expected \{.D.: 148468, .O.: 148468, .R.: 2996460, .S0.: 5858\}$ | exactly 3
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^SAVED receipt_\d+\.json 9\d\d \w+ equal to 133 True$ | exactly 3
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS \d+ e bytes and time after = before  | exactly 3
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS \d+ f folder listing after = before .no side file.  | exactly 3
C21 | line | T5\cl1093_gate_cl1092_return_and_sources_digest_133\GATE_CL1093_CL1092_RETURN_AND_SOURCES_DIGEST_133.md | 24 | contains "06、07 的读回记录现在与 08 同级"
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1092_readback06_final_01.txt | 59adb0c16ba9e57f9c83ad3ff3b3648471a15085f6c1d14bdfc9f0566f5ec988
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1092_readback07_final_01.txt | 3b5093e1ef0b0c4a468ceadf66a7211a5229ce19b13c5d517ecb9cd3dc2703a3
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\readback08_final_01.txt | 981f75eefa2f1439e24e2cb0361bc536e13e9b5080c8cf2cf1fdc7c831a82081
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt | 9599d9997bf0fe9a20d03ae884a15962df9cb4656a2d5e6ae125076810154cc8
C26 | line | T5\cl1094_gate_cl1093_sources_digest_return\GATE_CL1094_CL1093_SOURCES_DIGEST_RETURN.md | 39 | contains "08 的在它自己的终态交付里"
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS inputs e 08 input root .* expected ./mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1.$ | exactly 1
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS inputs b 08 launch record names this wrapper and its digest .* observed .*a3ee0ecddba5\w+.* expected  | exactly 1
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS inputs f window table in that root = digest in the 08 receipt = PC copy . observed ..7ebad77db0aa\w+., .3375408..  | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS inputs h window table rows and distinct windows . observed .5858, 5858.  | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_inputs_01.txt | regex ^FOLDER_FILES 5860 FOLDER_BYTES 2656825634 OTHER  | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_inputs_01.txt | regex ^PAYLOADS_CHECKED 5858 DIFFERENT 0 FILES 5858 NOT_IN_TABLE 0$ | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_inputs_01.txt | regex ^PAYLOAD_FILE_BYTES 2653450001$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_inputs_01.txt | regex ^ARCHIVE 2661324800 \S+ \S+ \S+ 83db559aaeb1\w+  /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_history_complete_v1\.tar$ | exactly 1
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS inputs k archive copy on the PC . observed .2661324800, .83db559aaeb1\w+..  | exactly 1
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_inputs_01.txt | regex ^DESCRIPTOR 11807 \S+ \S+ \S+ 3b305b7c8d28\w+  \S+/entry\S*/scenario_descriptor_set\.pb$ | exactly 2
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS inputs m descriptor copies  | exactly 1
C38 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\build_stream.py | 46 | contains "for track in scene.tracks:del track.states[21:]"
C39 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\transfer_streamed.txt | regex .deserialized_scenarios.: 5867, .stored_windows.: 5858, .stored_future_fields.: 0 | exactly 1
C40 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\indexes\stage0\windows.jsonl | 968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac
C41 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\indexes\EXCLUDED_INPUT_WINDOWS.jsonl | ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d
C42 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\indexes\cache\WINDOWS.jsonl | cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS lists c cached plus excluded = first list, as sets of scenes . observed true  | exactly 1
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS lists a rows and distinct scenes: first list, cached, excluded . observed .5867, 5867, 5858, 5858, 9, 9.  | exactly 1
C45 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS lists d position number in the first list = line order from 0 . observed 0  | exactly 1
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS lists e position numbers of cached and excluded rows that differ from the first list . observed 0  | exactly 1
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS lists g window table order = cached order  | exactly 1
C48 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS lists i roster and outside ids in the window table differ from the first list . observed 0  | exactly 1
C49 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS lists j reasons recorded for the excluded rows . observed ...IndexError., .index 0 is out of bounds for axis 0 with size 0., .datasets/common_utils\.py., 197..  | exactly 1
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push14_2026-11-15\womd_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 50 | contains "只接受同一种空掩码异常，其他异常即停"
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push23_2026-11-17\cl250_womd_eval_ledger_forward\PROMPT_CL250_womd_eval_ledger_forward.md | 62 | contains "A5. **预处理失败的窗口**"
C52 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\transfer_streamed.txt | regex .deserialized.: 5867,  | exactly 1
C53 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\build_stream.py | 66 | contains "assert set(found)==set(wanted)"
C54 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1091_receipts133_01.txt | regex ^/dev/nvme0n1p2 +1967317549056 +1730642440192 +136665288704 +93% /$ | exactly 1
C55 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\REPORT_CL1067_RESERVE133_LEDGER_TABLE_20261213.md | 36 | contains "10 段全过，最后剩约 19.8 GB"
C56 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_space133_01.txt | regex ^/dev/nvme0n1p2 +1967317549056 +1847478722560 +19829006336 +99% /$ | exactly 1
C57 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\MAKE_FACTS_02.txt | regex ^EXTRACT per seed 9676711982 three 29030135946$ | exactly 1
C58 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\MAKE_FACTS_02.txt | regex ^LEFT /mnt/p5plus after three extracts 32177244022$ | exactly 1
C59 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\MAKE_FACTS_02.txt | regex ^LEFT / after one extract 10152286162$ | exactly 1
C60 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_join_verify.txt | 8 | contains "JOIN_OK windows 5858 actions 3150786"
C61 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_66_share_job.txt | regex ^NAS_WRITE_TEST windows 429 shards 858 bytes 12155075807 write_s 703\.7 MB_per_s 17\.3  | exactly 1
C62 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_66_share_job.txt | regex ^NAS_WRITE2 windows 429 shards 858 bytes 12155075807 wall_s 413\.5 MB_per_s 29\.4  | exactly 1
C63 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 481acc0d0e313f3024b475727eaae21358622aa96e34302de605383079c0aa56
C64 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\PLAN_DIGESTS_CL1118_01.txt | regex ^2026-12-13T21:59:26\+08:00$ | exactly 1
C65 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_ledger06_01.txt | 1 | contains "PC_START 2026-12-13T21:59:27"
C66 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^CONTROL .* . as required$ | exactly 31
C67 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex NOT AS REQUIRED | exactly 0
C68 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\SELFTEST_01.txt | regex ^STANDIN one .* rows put in 1[34]  | exactly 2
C69 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | 4f2cfe93fc0d084d06d1349203e8ba00439cce4266e91cf5219f0938afeddadc
C70 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_space133_01.txt | regex ^GPU_PROC 646125 +6730 MiB thsxw +Sun Dec 13 21:54:47 2026 python$ | exactly 1
C71 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\tools\make_facts_r2.py | 0ed833fa50e017189791c6ade163f69f5c89ec38a9938d770adc816c4e4b518d
N01 | nocode | 本会话这次的动作：133 上五次只读调用，其余在本机读已存文件；如实列出
N02 | nocode | 由核对结果推出的判断或建议，依据写在同一条里；上限 58 是 5,867 的百分之一向下取整
N03 | nocode | 没有查到、没有量过或没有做过的事，找过的位置写在句中
N04 | nocode | 按 C57、C61、C62 所作的除法
```
