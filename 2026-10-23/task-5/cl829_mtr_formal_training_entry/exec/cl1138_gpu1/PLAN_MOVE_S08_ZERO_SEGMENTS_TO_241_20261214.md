# 方案：08 的零幅段移到 241 GPU1（只写方案，没有搬任何东西）

Tier 1 - 若写错，241 的卡会多空几个小时，或 08 的零幅段收尾更晚；恢复途径：这些段可重算，不搬也照常算完 [N01]。
Action: none

写于 2026-12-14 00:55，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：批准 CL1149 第 4 节 [C01]。

## 建议

**建议搬，只搬 08 的零幅段，最多八段；段数等 06 跑完时按实测速度定，不事先写死** [N01]。07 的段，以及两颗的顺序账本和孪生，都留在 133、139 [N01]。241 GPU1 若有更急的任务，先给它，这里不搬也行 [N01]。

## 要搬的东西

| 件 | 241 上有没有 | 要做什么 |
|---|---|---|
| 08 的检查点，783,998,621 B | 有，摘要与程序里绑定的相同 [C02][C03] | 不搬 |
| 08 的绑定配置 | 有，在 `evo_nas_s08_a0004`，摘要相同 [C04][C05] | 不搬 |
| 输入分片 5,858 个 | 有，已逐个核过摘要 [C06] | 不搬 |
| 08 正式账本的 32 个参考窗 | 没有 | **要搬，约 203 MB** [C07]，从 139 经 PC 转 [N01] |
| 08 正式账本的整本，约 55 GB | 没有 | 不用搬：V 段核对只用逐窗摘要 [C08] |
| 08 的小工具、正式账本的 `LEDGER.jsonl` 与 `HEADER.json` | 没有 | PC 上都有，随包发 [N01] |

产物每颗 V 加 R 至少 96.3 GB [C09]，先留在 241。汇总只读各段的 `SEG_VERIFIED.json`，所以同一颗的段分在两处也能合计 [C10]。

## 用时

每段 23 至 42 分钟 [C11]。下表是 07、08 全部做完的时刻，用的是已交队列表里的速度：

| 搬几段 | 卡上都没有别人 | 卡上都有别人 | 241 慢，另两台快 |
|---|---|---|---|
| 0 | 12-14 19:05 [C12] | 12-15 02:43 [C12] | 12-14 19:05 [C13] |
| 4 | 12-14 18:19 [C14] | 12-15 01:18 [C14] | 12-14 18:41 [C15] |
| 8 | 12-14 17:33 [C16] | 12-14 23:53 [C16] | **12-14 21:31，比不搬还晚** [C17] |
| 12 | 12-14 16:47 [C18] | 12-15 00:21 [C18] | 没有算 [N01] |

- 搬八段通常早 1.5 至 2.8 小时；但 241 若慢、另两台快，会晚约 2.4 小时 [N01]。段数要到 06 跑完时再定，就是因为这个 [N01]。
- 再多搬，241 自己会成为最后完的那台 [N01]。
- 顺序账本和孪生不搬：08 的主证书是 139 和 133 算的，在 241 上核就两部都是跨机；还要另搬 32 个证书窗 [N01]。

## 怎么做，哪一步要你批

1. **现在可以先备：** 包、08 的运行目录程序、占段小程序，在 PC 上写好并演练，交摘要 [N01]。
2. **要你批：** 读 139 的 `/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal`，只取 32 个分片和它们的账本行；写 241 的 `cl1138_gpu1`；新包的摘要 [N01]。
3. 241 上先做 CPU 预检，再等 06 全部做完 [N01]。
4. 在 241 GPU1 上做 08 的 32 窗零幅核对。不过就停，**一段都不占**，133、139 照现在的队列算，没有损失 [N01]。
5. 核对过了，按 06 的实测速度定段数，在 139 的领取表里占下这几段。用的还是现在的办法：一段一个独占建立的文件 [C19]，所以同一段仍然只有一台算 [N01]。占到了才起跑 [N01]。
6. **最晚时刻：** 133、139 先做两颗的顺序账本和孪生，再做 07 的八段，然后才轮到 08。按最快的估计，08 的第一段在 12-14 17:33 前后被领走 [N01]。在那之前占段都不会撞上；已被领走的段自动跳过 [N01]。

## 不搬的理由（若你选不搬）

07、08 照样在 12-14 19:05 至 12-15 02:43 之间做完 [C12]，不多一个包，也不多一次批准 [N01]。代价是 241 GPU1 在 06 之后空着，除非你另有安排 [N01]。

```claims
C01 | sha | T5\cl1149_approve_mtr_womd_s06_241_gpu1_waiter\APPROVAL_CL1149_MTR_WOMD_S06_241_GPU1_WAITER_AND_LAUNCHER.md | b9edfd40c0a4a2b1a4e3cc91162ca4d257ed40712074c0d4f642381cb63df0ba
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_08_s0708_files.txt | 19 | contains "372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6  /home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261008-a0004"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\curves_s28\zero_n2_s08.py | 33 | contains "372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_08_s0708_files.txt | 53 | contains "b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b  /home/thsxw/mtr_formal_241/evo_nas_s08_a0004"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\curves_s28\zero_n2_s08.py | 32 | contains "b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 30 | contains "INPUTS_OK shards 5858"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_MOVE_02.txt | 2 | contains "REFERENCE_32_WINDOWS 203 MB"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\verify_zero_seg.py | 7 | contains "its SHA-256 equals the one the formal LEDGER.jsonl records"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_MOVE_02.txt | 1 | contains "V and R of one seed at least 96.3 GB"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\sum_zero.py | 1 | contains "from the SEG_VERIFIED.json files of its segments"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_MOVE_02.txt | 11 | contains "SEGMENT_MINUTES 23 to 42"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_MOVE_02.txt | 3 | contains "MOVE  0 segments: 241 -, 133/139 12-14 19:05, all 12-14 19:05 ; others on the cards: 241 -, 133/139 12-15 02:43"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_MOVE_02.txt | 8 | contains "MIXED 0 segments: 241 slow and late: 241 -, 133/139 12-14 19:05, all 12-14 19:05"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_MOVE_02.txt | 4 | contains "MOVE  4 segments: 241 12-14 12:50, 133/139 12-14 18:19, all 12-14 18:19 ; others on the cards: 241 12-14 18:41, 133/139 12-15 01:18, all 12-15 01:18"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_MOVE_02.txt | 9 | contains "MIXED 4 segments: 241 slow and late: 241 12-14 18:41, 133/139 12-14 18:19, all 12-14 18:41"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_MOVE_02.txt | 5 | contains "MOVE  8 segments: 241 12-14 14:22, 133/139 12-14 17:33, all 12-14 17:33 ; others on the cards: 241 12-14 21:31, 133/139 12-14 23:53, all 12-14 23:53"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_MOVE_02.txt | 10 | contains "MIXED 8 segments: 241 slow and late: 241 12-14 21:31, 133/139 12-14 17:33, all 12-14 21:31"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_MOVE_02.txt | 6 | contains "MOVE 12 segments: 241 12-14 15:54, 133/139 12-14 16:47, all 12-14 16:47 ; others on the cards: 241 12-15 00:21, 133/139 12-14 22:28, all 12-15 00:21"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\claim_row.py | 4 | contains "One exclusive lock file per row (created with O_EXCL), so a row has one owner"
N01 | nocode | 执行方的建议、安排、做法说明、请求、没有做的事，以及由表中数相减得到的差
```
