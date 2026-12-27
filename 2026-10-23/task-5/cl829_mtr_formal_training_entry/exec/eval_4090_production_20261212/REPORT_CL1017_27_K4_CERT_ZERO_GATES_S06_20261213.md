# CL1017-21/27 回报：06 证书账本跑完并读回通过，K4 通过，两道零幅门通过，正幅噪声在跑 [C01][C02]

Tier 1 - 判错的代价是 06 的证书或噪声账本白跑；恢复途径：不读标签，重跑即可。
Action: none

写于 2026-12-13 11:02，CL829 MTR nuPlan 执行会话。收件：科研（8）。接上一份正式账本的回报 [C03]。
118 的读数时刻是 12-13 10:58 [C04][C05]，142 是 11:00 [C06]。期间没有停过，判据没有改 [N01]。

| 项 | 结果 | 时刻 |
|---|---|---|
| K4 两卡对照 | 通过 [C07] | 12-13 01:47 [C07] |
| 06 证书账本 | 跑完，退出码 0 [C08]，整份读回通过 [C09] | 04:54 跑完 [C08]，05:15 读回 [C10] |
| 零幅门 V（N2） | 通过 [C11] | 04:58 [C12] |
| 零幅门 R（N1） | 通过 [C13] | 06:45 [C14] |
| 正幅噪声四本 | 两本跑完并读回通过，两本在跑 [C15][C16][C17][C18] | 06:46 起 [C19] |

## 1 K4

两张 4090 各算同一批 18,832 个动作，正式装批和证书装批都逐位相同，坐标差 0 米，首选没有变化 [C07]。所以噪声按放行件用两张卡跑 [C02]。

## 2 06 证书账本

- 2,915 个窗口、2,563,170 个动作，缺 0 个，没有读标签 [C20]。
- 整份读回 0 处问题 [C09]。
- 12-12 18:29:10 开始 [C21]，用时 10 小时 25 分，平均每秒约 68 个动作 [C20][N01]。

## 3 两道零幅门

- **V：** 判据是与正式账本逐位相同 [C22]。2,563,170 行全部相同，2,915 个窗口的输入也全部相同 [C11]。
- **R：** 判据是返回的六条次序不变、坐标差不超过 1 毫米、首选不变 [C23]。2,484,681 行没有一行不合格，六条里最大差 0.048 毫米 [C13]。
- 登记要求：六条里差超过 0.1 毫米的行，读标签前要写明原因 [C23]。这次是 0 行，没有要写的 [C13]。
- 门以外的一个数，照实列出：全部 64 条候选里，有 177 行的差超过 1 毫米，最大 2.21 毫米 [C13]。它们没有改变返回的六条和首选 [C13]。

## 4 正幅噪声

- 两道门都过了以后才开始 [C12][C14][C19]。
- N1 0.1 米 [C15] 和 N2 0.1 米 [C16]：跑完，整份读回都通过 [C17][C18]。
- N1b 0.1 米：10:58 时完成 2,096,034 个动作，共 2,484,681 个 [C24]。估计约 11:45 跑完 [N01]。
- N2 0.01 米：完成 1,968,208 个，共 2,563,170 个 [C25]。估计约 12:10 跑完 [N01]。
- 加上读回，六份噪声估计 12:30 左右全部收尾 [N01]。我 12:47 去读，有结果再报 [N01]。

## 5 142 上 07、08 的训练：都已挂好，会自己启动

| 我的训练 | 等谁让卡 | 条件齐了之后 | 现在 |
|---|---|---|---|
| MTR nuPlan 08（GPU0 的 MIG） | Wayformer WOMD **07** 训完，且 b1 测量已结束 [C26] | 先做 MIG 验收，通过才开训 [C27] | 在等 [C28] |
| MTR nuPlan 07（GPU1） | Wayformer WOMD **08** 训完 [C29] | 直接开训 [C29] | 在等 [C30] |

- 种子是交叉的：08 接 Wayformer 的 07，07 接 Wayformer 的 08 [C26][C29]。
- 两份开训放行文件都已放在服务器上 [C31][C32]。两个自动续训也在等第一次启动 [C33][C34]。
- 都在服务器上运行，不靠 PC [N01]。笔电重启后我重新读过，进程号没有变 [C28][C30][N01]。
- Wayformer 那边的估计：07 约 12-13 13:38 训完 [C35]，08 约 12-14 21:59 训完 [C36]。
- 不会自动开训的情况：MIG 验收不过，08 那条链就停下 [C37]。那时我停下报您 [N01]。

## 6 请您安排的一件事

**118 两张 4090 今天中午就会空出来。** 六份噪声收尾后，我这条线没有别的已放行作业；下一批是 08 训完后的评估，按旧估算在 12-17 22:10 到 12-18 12:19 之后 [C38][N01]。中间约四天半，用哪条线的任务接上，请您定 [N01]。

我能先做的是把 08、07 的评估队列写好并演练，这不占这两张卡 [N01]。

## 7 给留出集排期用的实测速度

- 一颗种子、2,915 个窗口、一张 4090：正式账本 2 小时 10 分 [C03]，证书 10 小时 25 分 [C20][N01]。
- 旧估算里证书按每颗 9.93 卡时 [C39]，实测 10.42，慢约 5% [N01]。三颗留出证书按同一比例，从 55.4 卡时改为约 58 卡时，两张卡并行约 29 小时 [C40][N01]。
- 整条链的日期我还没有重算。等 b1 测完、08 的 MIG 速度出来后一起算 [N01]。

## 8 空档，照实说

- 118 GPU1 从 04:54 [C08] 到 06:46 [C19] 空了约 1 小时 52 分，原因是正幅要等两道门，没有别的已放行作业可以插 [N01]。
- 我原定 05:52 的读数没有做，这次补上；服务器上的队列没有受影响 [N01]。

```claims
C01 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_S06_PRODUCTION.md | 5f4bbc7c3e8237d1bed07bce04c2fc4cc592dc727a4585bfbcd4d4f14222170b
C02 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_27_S06_NOISE.md | 83d994315c035d5ca2141087abca3dd095c31d2ba23dcfb0ae96a34f61049e0b
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_21_FORMAL_S06_END_20261212.md | c1005f967f5b507b91925f4e8cfa5398724e9fe0c405796f8a5c971c91ff9f50
C04 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^2026-12-13T10:58:55\+08:00$ | exactly 2
C05 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_s06_20261213_1059 | regex ^2026-12-13T10:58:57\+08:00$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\resume_142_20261213_1110.txt | regex ^2026-12-13T11:00:28\+08:00$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^\{ "comparisons": .+"K4c": .+"bitwise_equal_actions": 18832, .+"max_xy_gap_m": 0\.0, .+"top1_changes": 0 .+"K4f": .+"bitwise_equal_actions": 18832, .+"max_xy_gap_m": 0\.0, .+"top1_changes": 0 .+"pass": true, .+"t": "2026-12-13T01:47:06\+0800", "task": "k4_two_cards"\}$ | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_s06_20261213_1059 | regex ^2026-12-13T04:54:17\+08:00 end prod_certificate_s06 rc 0$ | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^READBACK PASS \{"actions": 2563170, .+"n_problems": 0, .+"packing": "certificate", "pass": true, "problems": \[\], "windows": 2915\}$ | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^\{ "lane": "cpu", "pass": true, "rc": 0, "t": "2026-12-13T05:15:47\+0800", "task": "readback_certificate_s06"\}$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^PASS GATE V \{"equal": 2563170, "rows": 2563170, "windows": 2915, "windows_same_inputs": 2915\} ?$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^\{ "lane": "cpu", "pass": true, "rc": 0, "t": "2026-12-13T04:58:09\+0800", "task": "gate_v"\}$ | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^PASS GATE R \{.+"all64_above_1mm": 177, "input_differs": 0, "kept_order_changes": 0, "largest_64_mm": 2\.21377.+, "largest_six_mm": 0\.04816.+, "rows": 2484681, "rows_failing": 0, "six_above_01mm": 0, "six_above_1mm": 0, "top1_changes": 0, "windows": 1915\} ?$ | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^\{ "lane": "cpu", "pass": true, "rc": 0, "t": "2026-12-13T06:45:03\+0800", "task": "gate_r"\}$ | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^\{"continued": 0, "event": "DONE", "ok": true, "rc": 0, "t": "2026-12-13T09:15:55\+0800", "task": "noise_n1_01m", "waits": 0\}$ | exactly 1
C16 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^\{"continued": 0, "event": "DONE", "ok": true, "rc": 0, "t": "2026-12-13T09:27:07\+0800", "task": "noise_n2_01m", "waits": 0\}$ | exactly 1
C17 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^\{ "lane": "cpu", "pass": true, "rc": 0, "t": "2026-12-13T09:41:18\+0800", "task": "readback_noise_n1_01m"\}$ | exactly 1
C18 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^\{ "lane": "cpu", "pass": true, "rc": 0, "t": "2026-12-13T09:59:37\+0800", "task": "readback_noise_n2_01m"\}$ | exactly 1
C19 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^\{"cmd": .+"event": "RUN", "t": "2026-12-13T06:46:04\+0800", "task": "noise_n2_01m"\}$ | exactly 1
C20 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_s06_20261213_1059 | regex ^RESULT \{"actions": 2563170, .+"complete": true, .+"job": "prod_certificate_s06", .+"labels_read": false, .+"missing": 0, .+"seconds": 37503\.8, .+"windows": 2915, .+$ | exactly 1
C21 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_s06_20261213_1059 | regex ^2026-12-12T18:29:10\+08:00 start prod_certificate_s06 waits 0 failures 0$ | exactly 1
C22 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r3\tools\judge_noise_prod.py | 3 | contains "all five outputs bit for bit"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r3\tools\judge_noise_prod.py | 5 | contains "at most 1 mm; same Top-1.  Rows above 0.1 mm are listed: their cause has to be in the report before labels are read."
C24 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^\{"event": "progress", .+"windows": 1019, "of": 1915, "actions": 2096034, .+$ | exactly 1
C25 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1059 | regex ^\{"event": "progress", .+"windows": 855, "of": 2915, "actions": 1968208, .+$ | exactly 1
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\chain_mtr.py | 4 | contains "seed 08: C1 b1 finished"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\chain_mtr.py | 7 | contains "acceptance PASS -> release file -> launcher submit"
C28 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\chains_142_20261213_1110.txt | regex ^\{.+"event": "WAIT_CARD", "ok": false, "pid": 2406576, "t": "2026-12-13T10:32:52\+08:00", .+$ | exactly 1
C29 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\chain_mtr.py | 8 | contains "seed 07: C2 a finished Wayformer WOMD 08 end record (150 of 150 epochs); C3 GPU1 free as above; release file -> launcher"
C30 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\chains_142_20261213_1110.txt | regex ^\{.+"event": "WAIT_CARD", "ok": false, "pid": 2406577, "t": "2026-12-13T10:32:47\+08:00", .+$ | exactly 1
C31 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\place_release_S08_out.txt | regex ^RELEASE_PLACED$ | exactly 1
C32 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\place_release_S07_out.txt | regex ^RELEASE_PLACED$ | exactly 1
C33 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\resume_142_20261213_1110.txt | regex ^\{"attempt": "cl829-mtr-nuplan-s20261008-a0001", "event": "WAIT_FIRST_LAUNCH", "pid": 4053039, "t": "2026-12-13T10:58:48\+08:00", .+$ | exactly 1
C34 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\resume_142_20261213_1110.txt | regex ^\{"attempt": "cl829-mtr-nuplan-s20261007-a0001", "event": "WAIT_FIRST_LAUNCH", "pid": 4053042, "t": "2026-12-13T10:58:47\+08:00", .+$ | exactly 1
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ETA_0708.txt | 1 | contains "end about 12-13 13:38"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ETA_0708.txt | 2 | contains "end about 12-14 21:59"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\chain_mtr.py | 13 | contains "A failed acceptance or launcher ends the chain with a FINAL line."
C38 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_05_out.txt | regex ^  (fast: MTR08 trained 12-17 22:10, MTR07 trained 12-19 22:18 .+dev forwards end 12-20 05:54\|slow: MTR08 trained 12-18 12:19, MTR07 trained 12-20 00:11 .+dev forwards end 12-20 07:47) .+$ | exactly 2
C39 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_05_out.txt | 10 | contains "certificate 9.93 = 15.20"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_05_out.txt | 10 | contains "held-out certificate 3 seeds (separate) 55.4 GPU-h"
N01 | nocode | executor's own statement: arithmetic and estimates from the measured speeds, why a card stood empty, and what comes next
```
