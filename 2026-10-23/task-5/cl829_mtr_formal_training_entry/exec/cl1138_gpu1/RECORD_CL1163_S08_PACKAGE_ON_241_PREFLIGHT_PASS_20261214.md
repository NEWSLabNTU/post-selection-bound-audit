# CL1163 执行记录：08 的包和 32 个参考分片已到 241，真机演练和 CPU 预检通过；等待程序按条件 1 还没有挂

Tier 2 - 若写错，241 的卡在 06 之后空等，或没人按时搬段；恢复途径：前向不读标签、可重算，没有占过任何段 [N01]。
Action: none

写于 2026-12-14 02:09，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：批准 CL1163 [C01]。摘要先核过，批准件绑定的 32 处与本机文件全部相符 [C02]。

## 1 已做

| 步 | 结果 |
|---|---|
| 送包到 241 | 23 个文件到位，逐文件摘要相符 [C03] |
| 从 139 取 32 个参考分片 | 11,603 个动作，约 203 MB；本机按 08 正式账本核过 [C04] |
| 分四次送 241 | 32 个都到，241 上解出后再核，相符 [C05] |
| 等待程序在 241 上演练 | 12 例全过 [C06] |
| 建 08 的运行目录 | 通过 [C07] |
| CPU 预检 | 通过：08 的模型由正式程序装到取卡之前为止 [C08][C09] |

四个送件脚本的摘要，照你的要求记在这里：

| 脚本 | SHA-256 |
|---|---|
| `send_2_1.sh` | d5cd2e59e3f5679c61008a7a2e0a9d00c00488880257b3ef81f7caceb06d6f6c [C61] |
| `send_2_2.sh` | bd55741b26a51dea9e998415759729acbc0d5cff55690af7d20415a9e4521741 [C62] |
| `send_2_3.sh` | 661233bb09a881574c748deaddb4e4b6b02da978cbd4f191bbc337b63b9cd37d [C63] |
| `send_2_4.sh` | 9f1bc800cb201240a324b0d8b39dad2a26405c6f37b7571e51e442a48f0daafb [C64] |

预检里替身模型那两窗与正式账本不同，是应有的：它不是真模型，只用来走通程序 [N01]。08 的真模型在 241 上还没有跑过前向 [N01]。

## 2 什么时候挂、谁来搬段（条件 1、2）

**用的是 PC 后台的一个定时程序 `drive_s08.py`** [C10]。它只在到点时调用你批准过的两个程序，自己不改任何输入 [C11]。PC 演练 19 例全过 [C12]。它已在 PC 上运行，12-14 08:40 读第一次 [N01]。

| 时刻 | 它做什么 |
|---|---|
| 06 还没起跑 | 不挂 [C13] |
| 06 在跑 | 算 06 的最晚结束时刻。现在加 8 小时要比它**再晚 1.5 小时以上**才挂 [C14] |
| 06 在 241 上的实测比估计慢 | 按最慢一段的实测重算，挂的时刻随之推后 [C15] |
| 挂上后 | 每 20 分钟读一次；06 跑完后每 5 分钟读一次 [C16][C17] |
| 241 写出 08 核对通过 | 马上运行搬段程序；对方没答，5 分钟后再来 [C18][C19] |
| 核对不过、06 出错、等待程序放弃、连不上 | 停下，叫醒我来报 [C20][C21][C22][C23] |

- 最晚结束先按起跑后 9 小时 07 分算，出自已交的估计 [C24]。按这个数，**起跑后 2 小时 37 分挂**；06 若 06:44 起跑，就是 09:21 [C25][N01]。
- **这件事靠 PC 开着。** PC 断了，等待程序不会挂，段也不会占；恢复后我接着跑 [N01]。若已挂上、核对已过，而 PC 断了 2.5 小时以上，241 会自己退出，没有占段 [N01]。

## 3 NAS（条件 7）

- 送件脚本和起跑脚本已做好，还没有发 [N01]。程序和两张清单的摘要与批准的相同，做脚本时核过 [C26]。
- 06 跑完并核过之后，先只拷第一个目录，由 133 读回；我报字节数和秒数，再拷其余 [N01]。为此从批准的清单里取出第一行，另成一张一行的清单 [C26]。

## 4 顺带报：08 的证书已合并

- 139 上已合并并读回通过：5,858 窗、3,150,786 个动作 [C27]。A 部 3,645 窗，B 部 2,213 窗 [C28]。
- 账本摘要 b8bd6633 开头 [C29]，读回文件摘要 005ccce3 开头 [C30]。完整的身份随顺序账本的交付一起交 [N01]。
- 139 在 01:22 开始算 06 的第一段（0.1 m），再核 08 的等待程序还在等 08 被领走 [C31][C32]。

## 5 过程里的小事

- 发准备脚本前，我在本机数回执用了 `bc`，这台 PC 上没有，命令停在发送之前；改用 `grep` 数，重发一次成功 [N01]。
- 没有占段，没有写 NAS，没有读标签或真值，没有删东西，没有给任何进程发信号 [N01]。80 行正幅噪声没有动过 [N01]。

```claims
C01 | sha | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy\APPROVAL_CL1163_MTR_WOMD_S08_MOVE_241_AND_NAS_COPY_BY_SHA.md | e7f7494a2ad86b227c234359f941cf54be7f73dccce96f1ede956e01eaacf282
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\CHECK_BOUND_CL1163.txt | 33 | contains "BOUND 32 differ 0"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_11_s08_package.txt | 1 | contains "PACKAGE_OK 2026-12-14T01:50:10"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\FETCH_REFS_01.txt | 1 | contains "FETCH_OK shards 32 actions 11603 bytes 202554846"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_12_s08_refs_4.txt | 1 | contains "REFS_OK part 4 shards 32"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\PREPARE_241_S08_FINAL.txt | 14 | contains "REHEARSE_WAIT_S08 ALL_PASS 12 of 12"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\PREPARE_241_S08_FINAL.txt | 29 | contains "PREPARE_TREE_OK reference actions 11603 order rows 148468"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\PREPARE_241_S08_FINAL.txt | 44 | contains "PREFLIGHT_OK seed 20261008"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\PREPARE_241_S08_FINAL.txt | 34 | contains "MODEL_BUILT_ON_CPU seed 20261008 next step would take cuda:0"
C10 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\drive_s08.py | db3056d4f93854048c709b106bef1e2da77bb6eec825a06edef8a28b54838090
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\drive_s08.py | 1 | contains "calls the two approved programs at their moment. It decides nothing else"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_DRIVE_PC_02.txt | 20 | contains "TEST_DRIVE_PC ALL_PASS 19 of 19"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_DRIVE_PC_02.txt | 1 | contains "CASE PASS seed 06 has not started: not armed"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\drive_s08.py | 19 | contains "MARGIN_S = 5_400"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_DRIVE_PC_02.txt | 3 | contains "the latest end is the one of the measured speed"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\drive_s08.py | 59 | contains "300 if end else 1200"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_DRIVE_PC_02.txt | 8 | contains "CASE PASS armed and seed 06 is over: read every 5 min"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_DRIVE_PC_02.txt | 14 | contains "CASE PASS whole path: the reading says passed, move_s08.py is called"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_DRIVE_PC_02.txt | 15 | contains "CASE PASS 139 does not answer five times: move_s08.py ends with 6, is called again and gets through"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_DRIVE_PC_02.txt | 11 | contains "CASE PASS the check of seed 08 did not pass: reported, no move"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_DRIVE_PC_02.txt | 5 | contains "CASE PASS seed 06 ended with rc 4: reported, not armed"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_DRIVE_PC_02.txt | 9 | contains "CASE PASS the waiter at its limit, refused or unconfirmed: reported"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_DRIVE_PC_02.txt | 18 | contains "CASE PASS 241 cannot be reached: four readings ten minutes apart, then reported"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\drive_s08.py | 20 | contains "WORST_S = 32_820"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_DRIVE_PC_02.txt | 2 | contains "no segment measured: armed 2 h 37 min after the start"
C26 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\build_nas.py | c307b2fa8cc8f7a080d7e25cb0288ff73b35541d42a27fdb314c447f6c958d85
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_07_cert08.txt | 16 | contains "READBACK_PASS certificate 5858 3150786"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\CERT08_M3_01.txt | 4 | contains "MERGED_PARTS"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_07_cert08.txt | 9 | contains "SHA LEDGER.jsonl b8bd66330d5c7ef5baa6322dd32e3de45f7bd7b33961bf88fc0e1825ffcd9177"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_07_cert08.txt | 10 | contains "SHA READBACK.json 005ccce3e48b1466210c5e081f9caa979b40e748f0e437d7db3fc0ad0c1d1e83"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_07_cert08.txt | 23 | contains "2026-12-14T01:22:27+08:00 SQ_SEGMENT_START own 06 reg_0p1m seg_0000_0750"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_07_cert08.txt | 25 | contains "EXTRA_WAIT nobody has claimed order__08"
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_refs_01\send_2_1.sh | d5cd2e59e3f5679c61008a7a2e0a9d00c00488880257b3ef81f7caceb06d6f6c
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_refs_01\send_2_2.sh | bd55741b26a51dea9e998415759729acbc0d5cff55690af7d20415a9e4521741
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_refs_01\send_2_3.sh | 661233bb09a881574c748deaddb4e4b6b02da978cbd4f191bbc337b63b9cd37d
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_refs_01\send_2_4.sh | 9f1bc800cb201240a324b0d8b39dad2a26405c6f37b7571e51e442a48f0daafb
N01 | nocode | 执行方的建议、安排、做法说明、请求、没有做的事，以及由表中数得到的推断
```
