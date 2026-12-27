# MTR WOMD 回报（CL1067）：133 上给 DenseTNT 08 的预留已改成 0，队列没有停，余下各段都能过空间门槛；附三份正式账本的路径与摘要表

Tier 1 - 若写错，133 的盘可能被噪声段写满，或登记里点错账本；恢复途径：旧的预留文件都留着，可以换回去；账本没有动过，按表重读即可 [N01]。
Action: none

写于 2026-12-13 15:01，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：把关 CL1067 第 2、3 节 [C01]。

## 1 改了什么

- **条件已满足。** DenseTNT 08 主账本在 12-13 11:54:23 退出码 0 [C02]，结束后的读回核对全过 [C03]。依据是那条线的交付 [C04]；它的目录我没有看。133 上也没有我们的 DenseTNT 账本进程了 [C05]。
- **时刻：** 12-13 14:56:27，133 [C06]。
- **六份文件：** 06、07、08 三个种子目录各一份，三颗的 `reg_0p1m` 组副本各一份。还没建的组（N2 0.01 m）第一次用到时，驱动会从种子目录复制，所以也会读到新值 [C07]。

| | 全文 | 摘要 |
|---|---|---|
| 改前（六份相同） | `{"components": {"dense_08_ledger": 29016860839}}` | 8fa0199dcf5e… [C08] |
| 改后（六份相同） | `{"components": {"dense_08_ledger": 0}}` | 26805bf396cb… [C09] |

- 做法照您的要求：键名保留，先写临时文件再改名换上。旧文件留在原处，名为 `RESERVE.json.before_cl1067`，逐份核过与改前相同 [C09]。队列没有停，没有放暂停文件 [N01]。
- 上机前在 PC 的假目录里试过五种情形，都符合预期：正常、内容不符、已有备份、DenseTNT 进程还在、中途新建组副本。其中三种该拒绝的，文件一个没动 [C10]。
- 没有改的两类：各目录里演练用的预留文件，和已停用的旧 float32 队列的预留文件。余下各段都不读它们 [N01]。

## 2 改后的空间门槛

用门槛程序本身，对 07 的 0.1 m 下一段（窗口 3000 到 3750）试算了一次。它只读、只打印，没有开段：

`"free": 99432869888, "need": 18539354342, "pass": true, "reserve": 0, "reserve_components": {"dense_08_ledger": 0}` [C11]

- 一共试了四段（07 的 0.1 m 两段、07 和 06 的 N2 第一段），都通过 [C12]。
- **队列自己第一次用新值，是在下一段开跑时，约 15:20 到 15:25。** 我 15:25 起去读那一行，贴在今晚的读数里；不对就马上报您 [N01]。
- 目前没有出现过 `SQ_SPACE_LOW` [C13]。

| 预留 | 133 余下的自有段（从 07 的 3750 到 4500 起，共 10 段） |
|---|---|
| 29.0 GB（不改） | 过 6 段，停在 06 的 N2 第一段之前 [C14] |
| 0（现在） | 10 段全过，最后剩约 19.8 GB [C15] |

- 照今天的速度，不改的话约 16:35 就会卡住，比我上午写的 18:00 早 [N01]。
- **DenseTNT 跑完后，133 的空闲没有再被别人写掉。** 11:56 到 14:20 减少的量，与我们自己写的段相抵后约为 0 [C16]。
- 余量不大：在自有段写完之前（约 17:20），别人若再写约 20 GB，门槛还会卡住。那时我只报告，不再往下调数 [N01]。

## 3 133 现在的进度

- **133 上三颗的零幅 32 窗核对都已通过。** 08 在 11:56、07 在 13:55，都是 11,603 个动作逐位相同，两个对照都按要求判出不同 [C17]；06 已在 CL1037 的回报里报过 [N01]。
- 06 和 08 的 0.1 m 已算完 [C18][C19]，07 的 0.1 m 前两段已算完并过了核对，在做第三段 [C20]。
- 总结束时刻仍用您采用的 12-14 20:51 至 21:31。它的前提是 DenseTNT 中午前后结束，实际是 11:54，相符 [C02]。
- 139 这次没有读队列，它的零幅核对和证书进度在今晚的读数里报 [N01]。

## 4 三份正式账本（CL1067 第 3 节要的表）

| 种子 | 主机与目录 | `LEDGER.jsonl` | 回读记录 `READBACK.json` | 回读通过的日志行 |
|---|---|---|---|---|
| 06 | 241 `/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal` | 808d09961d7a… [C21] | 2641fff5b186… [C22] | 上一级目录的 `production.log` 第 65 行 [C23] |
| 07 | 139 `/var/tmp/thsxw_mtr_womd07_139_20261210/production/formal` | 3fb6de34ffcb… [C24] | a4d703562490… [C25] | `/var/tmp/thsxw_mtr_womd07_139_20261210/production.log` 第 64 行 [C26] |
| 08 | 139 `/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal` | 0b0e27f8b08b… [C27] | e12d4d93b8e0… [C28] | `/var/tmp/thsxw_mtr_womd08_139_20261212/trig/s08.log` 第 100 行 [C29] |

- 完整摘要在 `reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv`，登记可以直接引用：c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506 [C30]。表里另有 `HEADER.json`、`RUN_IDENTITY.json`、检查点的摘要和运行标识。
- 每份 5,858 窗、3,150,786 个动作，回读通过，没有读标签 [C31]。`LEDGER.jsonl` 每一行带那个窗口分片的摘要，所以绑定它就绑定了全部分片 [C32]。
- 三份账本的头有 37 项，28 项完全相同。不同的九项都属于种子、检查点、运行标识、运行配置和各自的生产程序 [C33]。窗口名单没有逐项比，比的是输入清单的摘要，三颗相同 [N01]。
- 06、07 的 `LEDGER.jsonl` 摘要与我以前记录里的一致 [C34][C35]。08 以前没有记过摘要，这次是第一次；它的写成时间早于回读时间 [C31]。
- 这次只重算了这四个小文件的摘要，没有重跑全部分片的回读 [N01]。

## 5 没有做的，和接下来

- 没有删除任何文件，没有给任何进程发信号，没有读标签，没有打分，没有看 DenseTNT 的目录 [N01]。
- 139 上 07 的旧 float32 结果照您说的不动。07 的放行我不再追，等登记 [N01]。
- 下次读数：今天 17:45 和 20:30，12-14 08:30。每次都看 `SQ_SPACE_LOW` 和 133 的空闲，有事马上报 [N01]。

```claims
C01 | sha | T5\cl1067_gate_cl1037_report_mtr_womd_reserve133\GATE_CL1067_MTR_WOMD_REPORT_AND_RESERVE133.md | 3db80e42c22cf4609d4903f19406226c25495c8c2cacc7aa6e25c6116c12e609
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | 13 | contains "2026-12-13T11:54:23 正常结束，退出码 0"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | 17 | contains "结束后的读回核对全过"
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | d80531db763207715ff27e40c1e97b2226409d993a59cfb90064ffdd6fef1dac
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_84_reserve_before.txt | regex ^DENSE_OWN 0$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_85_reserve_set.txt | regex ^SET_OK files 6 2026-12-13T14:56:27 | exactly 1
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\noise_reg_driver.sh | 19 | contains "cp "$T/RESERVE.json" "$R/RESERVE.json""
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_85_reserve_set.txt | regex ^BEFORE \S+/RESERVE\.json 8fa0199dcf5e9a6c9605e2696644e2df1a001abcb4c4aa4bed149adc3c59581a \{"components": \{"dense_08_ledger": 29016860839\}\}$ | exactly 6
C09 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_85_reserve_set.txt | regex ^AFTER  \S+/RESERVE\.json 26805bf396cbbe329d9b4224458dae5659df38419c78d52c0b42ca7ae686dca4 \{"components": \{"dense_08_ledger": 0\}\} at 2026-12-13T14:56:27\S+ backup 8fa0199dcf5e9a6c9605e2696644e2df1a001abcb4c4aa4bed149adc3c59581a$ | exactly 6
C10 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\TEST_SET_02.txt | regex ^TEST \w+ PASS$ | exactly 5
C11 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_85_reserve_set.txt | regex ^GATE_NOW seed 07 root reg_0p1m SPACE_GATE .*"free": 99432869888, .*"need": 18539354342, "pass": true, "range": \[3000, 3750\], "reserve": 0, "reserve_components": \{"dense_08_ledger": 0\} | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_85_reserve_set.txt | regex ^GATE_NOW .*"pass": true, .*"reserve": 0,  | exactly 4
C13 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_84_reserve_before.txt | regex ^SPACE_LOW_LINES 0$ | exactly 1
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SPACE_LEFT_01.txt | 7 | contains "LEFT reserve 29.0 GB: 6 of 10 remaining own segments pass, stops before seed 06 N2 0.01 m 5250-5858"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SPACE_LEFT_01.txt | 8 | contains "LEFT reserve 0.0 GB: 10 of 10 remaining own segments pass, all; free at the end 19.8 GB"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SPACE_LEFT_01.txt | 6 | contains "FALL_REST 11:56 to 14:20 in all -0.001 GB"
C17 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_84_reserve_before.txt | regex ^ZERO_N2_COMPLETE \{"actions": 11603, "all_windows_bitwise_equal": true, "argmax_probs_flips_total": 0, "controls_failed_as_required": true.*"windows": 32 | exactly 2
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_84_reserve_before.txt | 22 | contains "2026-12-13T02:19:01+08:00 SQ_ITEM_COMPUTED 06 reg_0p1m"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_84_reserve_before.txt | 44 | contains "2026-12-13T13:54:49+08:00 SQ_ITEM_COMPUTED 08 reg_0p1m"
C20 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_85_reserve_set.txt | regex ^GATE_NOW seed 07 root reg_0p1m .*"segment": "seg_4500_5250".*"segment": "seg_5250_5858" | exactly 2
C21 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_87_ledger06.txt | regex ^FILE LEDGER\.jsonl \d+ .* 808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87$ | exactly 1
C22 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_87_ledger06.txt | regex ^FILE READBACK\.json \d+ .* 2641fff5b186eb0d5a7a8e752de28fdd3b1d154ab8901dc2a2b64edd6a18e5d7$ | exactly 1
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_87_ledger06.txt | 14 | contains "65:READBACK_PASS formal 5858 3150786"
C24 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_86_ledgers.txt | regex ^FILE LEDGER\.jsonl \d+ .* 3fb6de34ffcbdc414f468ba5ae400173bacaae84564c1003ffdc7fd57f01c2a4$ | exactly 1
C25 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_86_ledgers.txt | regex ^FILE READBACK\.json \d+ .* a4d703562490b9822784a349942fc78afb4d67994962988ef359f3211eaa6254$ | exactly 1
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_86_ledgers.txt | 14 | contains "64:READBACK_PASS formal 5858 3150786"
C27 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_86_ledgers.txt | regex ^FILE LEDGER\.jsonl \d+ .* 0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55$ | exactly 1
C28 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_86_ledgers.txt | regex ^FILE READBACK\.json \d+ .* e12d4d93b8e07c1a8271c577c73305d8bfa2185e2c7cfdf51ac39e7549cabcf5$ | exactly 1
C29 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_86_ledgers.txt | 27 | contains "100:READBACK_PASS formal 5858 3150786"
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\LEDGER_HEADERS_COMPARED_01.txt | 5 | contains "TABLE rows 3, per seed 5858 windows and 3150786 actions, LEDGER.jsonl written before READBACK.json, READBACK_PASS in the run log"
C32 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_86_ledgers.txt | regex ^LEDGER_LINES 5858 SHARDS 5858 SHARD_DIGESTS_IN_LEDGER 5858$ | exactly 2
C33 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\LEDGER_HEADERS_COMPARED_01.txt | 1 | contains "HEADER fields 37, equal in the three seeds 28, different: code.production_s07.py code.production_s08.py code.s08_parts.py code.womd_production_s06.py model.checkpoint model.checkpoint_sha256 model.run_config_sha256 model.run_identity model.seed"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_ref_push_stdout.txt | 2 | contains "808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md | 101 | contains "3fb6de34ffcbdc414f468ba5ae400173bacaae84564c1003ffdc7fd57f01c2a4"
N01 | nocode | 执行方对风险、恢复途径、外推与安排的判断；没有做的事的说明；比对与读取的范围
```
