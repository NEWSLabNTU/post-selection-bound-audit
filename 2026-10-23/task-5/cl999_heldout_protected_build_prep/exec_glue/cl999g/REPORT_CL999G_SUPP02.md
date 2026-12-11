# CL999G 补充 02 交回：h5_b1 构建回执的写出代码摘要与绑定值相同；v₀ 与数值 L 复算通过，4817 窗、分档不符 0、轨迹白名单外 0，已封存；开发集正对照四个值已绑定，未运行 [C01][C04][C14][C15][C16][C18][C28]

Tier 1 - 判错的代价是复算读到不该读的东西或封存件与 a1 不一致；恢复途径：复算不读任何标签，对账不符就不封存。本轮没有读任何标签，没有打开留出 H5 或开发集 H5，没有运行 d_01。[N01]
Action: none
写于 2026-12-08 20:36，会话「留出套用连接」。补充 02 [C01]，回执 [C02]；上一份交回 [C03]。交给「留出线7b」，抄送统筹。[N01]

## 0 结论

- **第 1 节。** 开发集 h5_b1 的两份构建回执都记着写入器 651d3030 和驱动 00180434 [C04][C05][C06]，与绑定值相同，不停。回执里四个写出身份字段也逐个与留出受保护构建记下的相同 [C07][C08]。[N01]
- **第 2 节。** 复算退出码 0 [C14]，分档不符 0 窗 [C15]，窗数 4817 [C16]，等于 a1 的覆盖数 [C17]。禁用片段命中全部在白名单内，白名单外 0 [C18][C19][C20]。四项全部满足，新封存件已写出。[N01]
- **第 3 节。** 开发集缓存在 241 上按两个摘要找到唯一一处 [C26]，负责人 18:03 原文已复制到 W/inputs 并核过摘要 [C27]。四个值填进新文件 [C28]，没有运行。[N01]
- **一处要说明的。** 第 1 节第一次核对报“驱动未找到” [C09]，原因在我自己的提取工具，不是回执不同。已改成第二版重跑，见第 1 节。[N01]

## 1 开发集 h5_b1 构建回执的写出代码摘要

- 只读了 `build_receipt.json` 与 `writer_identity.json` 两个文件，只打印 64 位十六进制的代码摘要字段，不打印其他内容。没有读这个目录里的其他文件，也没有读 H5。两个文件的字节摘要在记录里 [C34][C35]。[N01]

| 字段 | 回执里的值 | 绑定值或留出构建的值 | 证据 |
|---|---|---|---|
| `provenance_base_sha256`（写入器 base_dataset_provenance_cl133.py） | 651d3030 | 绑定 651d3030 | [C05] |
| `entry_sha256`（驱动 run_cl133_b1.py） | 00180434 | 绑定 00180434；留出构建同一字段 00180434 | [C06][C07][C08] |
| `writer_sha256`（run_dynamic_autobot_sample.py） | 74afc0e0 | 留出构建同一字段 74afc0e0 | [C36] |
| `cl61_entry_sha256` | e7f999e0 | 留出构建同一字段 e7f999e0 | [C37] |

- **第一次核对（#6506）报“驱动未找到” [C09]。** 原因是我的提取工具第一版 [C10] 只认名字里含 writer、driver、code、script、provenance 或 .py 的键。驱动在回执里的键名是 `entry_sha256`，被漏掉了。留出构建自己的写出身份里，驱动也记在 `entry_sha256` 下 [C08]。[N01]
- 第二版 [C11] 把 entry 列为代码字段。它不再把 provenance_jsonl（数据文件的摘要）当代码。它还逐字段与留出构建比对。通过规则没变：两个绑定摘要都要出现在代码字段里。先在本机用合成 JSON 自测，一致与不一致两种情形都对。然后在同两份回执上重跑（#6507），结果相同 [C04]。第一版与它的记录原样保留。[N01]

## 2 v₀ 与数值 L 的无标签复算

- **核对。** 五个绑定文件在本机逐个核过摘要 [C38][C39][C40][C41][C42]。启动前预检逐行通过 [C12]，包括驱动、代码根 35 个文件、配置、a1 封存清单、禁止探针和 strace。[N01]
- **启动。** 用绑定的 v_01 原样启动 [C13]。运行 30 分 58 秒，241 时钟 19:52:33 开始，20:23:31 写出退出码文件 [C22]。[N01]
- **结束时读取。** 绑定的 v_02 不含 nvidia-smi 与 free。我的常设约束要求每次连 241 都先跑这两条，所以另写了一个外层脚本：先跑这两条，再按字节核对 v_02 的摘要后原样执行 v_02 [C43]。v_02 本身没有改。[N01]
- 中途读了两次，都还在跑（19:53 [C44]、19:58 [C45]），第三次（20:33）已结束。[N01]

| 通过条件 | 结果 | 证据 |
|---|---|---|
| 退出码 0 | 0 | [C14] |
| 分档不符窗数为 0 | 0 | [C15] |
| 窗数等于 a1 覆盖数 4817 | 4817 | [C16][C17] |
| 禁用片段命中白名单外为 0 | label 3 次全在代码根；scenario 2 次全在 scenarionet；白名单外 0；植入件三项都分对 | [C18][C19][C20][C21] |

- **PUBLIC.json 四项**：band_mismatch_windows 0，exit_status 0，manifest_sha256 3b6b5bcd…，windows 4817 [C15][C16]。[N01]
- **清单** `v0L_manifest.json`：sha256 3b6b5bcd（全值见声明 C24），162 字节 [C24][C25]。它与 PUBLIC 里的 manifest_sha256 相同。[N01]
- **私有根全部文件**，共 5 个，runtime 目录是空的 [C23]。下面的摘要都用 sha256sum 算出，没有打开文件内容。这些文件只在 241 上，表里写前 8 位，全值见各行所引声明。[N01]

| 文件 | 字节 | sha256 | 证据 |
|---|---|---|---|
| v0L_manifest.json | 162 | 3b6b5bcd | [C24] |
| v0_L.npz | 318,836 | 48a49cd9 | [C46] |
| evidence.json | 1,884,372 | 81e4899c | [C47] |
| PUBLIC.json | 143 | e65254c1 | [C48] |
| read.trace | 28,246,737 | cf91e01e | [C49] |

- 新封存件的摘要等接标签前那次推送时加时间戳，按补充 02 由你那边做。[N01]

## 3 开发集正对照：只绑定，没有运行

- **DEV_CACHE_DIR。** 在 `/home/thsxw/cl131` 与 `/mnt/evo/thsxw/unitraj_av2_v1/data` 下各找两层内名为 cache_v2 的目录，只算 `HEADER.json` 与 `WINDOWS.jsonl` 的摘要。两个摘要都相符的恰好一处：`/home/thsxw/cl131/formal_s20261007/cache_v2` [C26]，与规格写的公共缓存位置一致 [C32]。[N01]
- **查找范围的说明。** 补充 02 的 access 块里没有列 `/home/thsxw/cl131`，但第 3 节要求我在 241 上按摘要找到这个目录。所以我只对找到的 cache_v2 目录算了这两个文件的摘要，没有读别的文件，也没有读文件内容。[N01]
- **REGISTRATION。** 负责人 18:03 原文按字节复制到 `W/inputs/OWNER_MESSAGE_2026-12-08_1803.txt`，设为只读，摘要 dffb3fe8 相符 [C27]。[N01]
- **新文件** `launch\d_01_dev_control_241_bound.sh` [C28]，由补充 02 绑定的草稿 b3e37fd6 [C29] 只改第 12 至 15 行四个值 [C30][C31][C50][C51]，其余逐字相同。没有运行。cl149 那一条写好、你另发放行后再跑。[N01]

## 4 过程与记录

- 241 上我的连接：#6506、#6507（第 1 节），#6508（预检），#6509（启动），#6510（第 3 节），#6511、#6513、#6515（结束检查），#6516（私有根全部文件摘要）。#6512 与 #6514 不是我的。每次都先跑了 nvidia-smi 与 free -g。[N01]
- 写入只在授权的几处：`W/code_g1`、`W/private_ho7b_v0L_a1`、`W/run_v0L_a1.exit` 由绑定的 v_01 写；`W/inputs` 下的登记副本；`join_build/code_g2`（提取工具两版）与 `join_build/launch_g2`（v_02 副本）。[N01]
- 本机新文件：提取工具两版、生成器两个、241 脚本五个、d_01 绑定版和 9 次连接的记录。摘要见清单 [C33]。交回后停下。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_02_CL999G.md | fabdc9342f4e9bdda0e70f5f3daeb0e891a07f28c98fce9c2a144ea61b4871c2
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_02_CL999G_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\REPORT_CL999G_SUPP01.md | a6d38f962e1ee7f9e5695b97185cba9d2a5e21438f9d80f77eafa0b99fc17d13
C04 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6507_stdout.txt | 34 | contains "RECEIPT CODE DIGESTS SAME"
C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6507_stdout.txt | 31 | contains "bound writer base_dataset_provenance_cl133.py 651d3030: FOUND"
C06 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6507_stdout.txt | 32 | contains "bound driver run_cl133_b1.py 00180434: FOUND"
C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6507_stdout.txt | 28 | contains "identity field entry_sha256: SAME as held-out build"
C08 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\w2_241_walk_console.txt | 261 | contains "entry_sha256": "00180434764001f3ff3276c906fb19a6e44f01db6a77dc25bec3e82a4d7757d0"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6506_stdout.txt | 21 | contains "bound driver run_cl133_b1.py 00180434: NOT FOUND"
C10 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\receipt_code_digests_01.py | 179ed0db594e13b18baec5941e88376ab98233020632a29c7e1fa8710b591627
C11 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\receipt_code_digests_02.py | 830b30f886bd3925195efcb0c9e3eace414ed7bfb65c16c2e28fec8b5f77acda
C12 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6508_stdout.txt | 20 | contains "PRECHECK PASS"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6509_stdout.txt | 8 | contains "start (241 clock): 2026-12-08 19:52:33 +0800"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6515_stdout.txt | 10 | contains "exit code: 0"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6515_stdout.txt | 11 | contains ""band_mismatch_windows":0,"exit_status":0"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6515_stdout.txt | 11 | contains ""windows":4817"
C17 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | regex .expected_rows.:4817 | exactly 1
C18 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6515_stdout.txt | 34 | contains "RESTAGE TRACE PASS"
C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6515_stdout.txt | 28 | contains "restage fragment 'label': total 3, A_code_root 3, B_scenarionet 0, C_environment 0, outside 0"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6515_stdout.txt | 29 | contains "restage fragment 'scenario': total 2, A_code_root 0, B_scenarionet 2, C_environment 0, outside 0"
C21 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6515_stdout.txt | 33 | contains "plants PASS"
C22 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6516_stdout.txt | 19 | contains "exit file mtime: 2026-12-08 20:23:31"
C23 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6516_stdout.txt | 8 | contains "files under private root: 5"
C24 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6516_stdout.txt | 17 | contains "3b6b5bcdb8adfcbd96da1dddc602a8475dbfa0ee8f7d279fb536faa383eb6b59  ./v0L_manifest.json"
C25 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6516_stdout.txt | 12 | contains "162 v0L_manifest.json"
C26 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6510_stdout.txt | 10 | contains "DEV_CACHE_DIR /home/thsxw/cl131/formal_s20261007/cache_v2 UNIQUE"
C27 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6510_stdout.txt | 11 | contains "registration copy dffb3fe8560b894dd9c6ccd89d581bae7a0475cbe0f020da2c8d6fd0e8afac8c MATCH"
C28 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\d_01_dev_control_241_bound.sh | 19f627426d9051cbd5f6393927a8efbd3b76aba84f80c9b586d8567058426464
C29 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_02_CL999G.md | 76 | contains "b3e37fd63ee02a60618ca7b519b183fe32a391a6593708aa56cc72468f3c0ac4"
C30 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\d_01_dev_control_241_bound.sh | 12 | contains "PURPOSE='ho7b_reader_dev_control'"
C31 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\d_01_dev_control_241_bound.sh | 15 | contains "CACHE='/home/thsxw/cl131/formal_s20261007/cache_v2'"
C32 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 15 | contains "the common `formal_s20261007/cache_v2`"
C33 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\SHA256SUMS_CL999G_SUPP02.txt | 2fa4e15489628dfef56e732d82e7711ce33dc7a3ecb7df9039f2ca2c790231b9
C34 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6507_stdout.txt | 9 | contains "8f9f5573cace10bf34080d635d7aef0b6c2356c0eaf355495144ee3bd7c5050b"
C35 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6507_stdout.txt | 10 | contains "029afbe35d50807e328ec22c241ee4a8515d9e133e07da1a1b9e11ae2c79977c"
C36 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6507_stdout.txt | 30 | contains "identity field writer_sha256: SAME as held-out build"
C37 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6507_stdout.txt | 27 | contains "identity field cl61_entry_sha256: SAME as held-out build"
C38 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\restage_v0L.py | be26f604e17482c304ce66d26bdad451fd5258665fd5a95e64cade555e4529ac
C39 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\classify_restage_01.py | 854c8d90bac843c6e8269b7abfa45059ecfe7d02cc8ae7e6506a2a3670412828
C40 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\v_00_precheck_restage_241.sh | 1ab979c81fde911bd66b2557d2a255147f86974815e37a6a9dff336fad90012c
C41 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\v_01_start_restage_241.sh | 7ab94032f0a320418f9db1c4894505efc8d40ebc8bd96ae2da4ced47ecbb953d
C42 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\v_02_end_restage_241.sh | 0a0f3ccaad3d955f0b5d2358c6d27df1b93524675556f9cb04862d21de2521ae
C43 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\g2_02_v02_outer_241.sh | 44 | contains "bash "$L/v_02_end_restage_241.sh" </dev/null"
C44 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6511_stdout.txt | 10 | contains "exit file absent: still running or never started"
C45 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6513_stdout.txt | 10 | contains "exit file absent: still running or never started"
C46 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6516_stdout.txt | 18 | contains "48a49cd9367c36922f5b988bba5fecb614545bbe48b3fb777474bac223dfcee1  ./v0_L.npz"
C47 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6516_stdout.txt | 14 | contains "81e4899cf5c107e5d67730da850c204d5565e60766e1d0bb171011aec10faf1a  ./evidence.json"
C48 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6516_stdout.txt | 15 | contains "e65254c19124374e2c535201d4a3bd9cdc97d81ab7ae5ac9251f303b427cf55f  ./PUBLIC.json"
C49 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6516_stdout.txt | 16 | contains "cf91e01e487e18222d8a5148e11bc3ff107afbef8c3c8db7db1edef918e9c107  ./read.trace"
C50 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\d_01_dev_control_241_bound.sh | 13 | contains "REG='/home/thsxw/cl999_ho7b_decision/inputs/OWNER_MESSAGE_2026-12-08_1803.txt'"
C51 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\launch\d_01_dev_control_241_bound.sh | 14 | contains "REGSHA='dffb3fe8560b894dd9c6ccd89d581bae7a0475cbe0f020da2c8d6fd0e8afac8c'"
N01 | nocode | supplement 02 delivery of CL999G: receipt check, recompute result, dev control binding, process and stop
```
