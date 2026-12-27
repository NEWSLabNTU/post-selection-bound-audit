# CL1118 丙节 M-1 至 M-5：MTR 三颗正式账本、输入名单都在位，摘要全部对上；08 证书的合并回执要等 12-14 凌晨，顺序对照没有账本

Tier 1 - 若写错，读取线会按错的位置、字段名或摘要接正式输入；恢复途径：本件只读，可重交 [N01]。
Action: none

写于 2026-12-13 22:10，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：派发 CL1118 丙节 [C01]。M-0 已先交 [C02]。
三台各只读一次，241 补读一次 [C03][C04][C05][C06]。下面每个数都由核对脚本从原始输出推出，31 项核对，0 项不同 [C07][C08]。

| 项 | 状态 |
|---|---|
| M-1 三颗正式账本 | 齐 |
| M-2 分片头 | 齐 |
| M-3 08 的两部合并 | 两部的身份和范围已有；**合并回执还没有**，12-14 凌晨补 |
| M-4 输入名单与逐窗历史 | 齐 |
| M-5 顺序对照 | **没有这本账** |

## M-1 三颗正式账本

| 清单号 | 主机 | 根 | 四件摘要对清单 | 分片数 | 总字节 |
|---|---|---|---|---|---|
| L06 | 241 | `/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal` | 四件都同 [C09] | 5,858 | 55,019,428,180 [C10] |
| L07 | 139 | `/var/tmp/thsxw_mtr_womd07_139_20261210/production/formal` | 四件都同 [C11] | 5,858 | 55,019,428,180 [C12] |
| L08 | 139 | `/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal` | 四件都同 [C13] | 5,858 | 55,019,428,180 [C14] |

- 分片在各根的 `w/` 下。每颗 5,858 行，一行一个分片，没有缺的也没有多的 [C10][C12][C14]。
- 三本正式账本、06 和 07 的证书、两处输入名单，窗口顺序都相同 [C15]。
- 整库分片摘要这次没有重算，只点了个数和字节。各根的读回是账本写完后当天做的，读回代码逐片核摘要，不同就停 [C16][N01]。
- 07、08 的实际生产程序在 PC 上各有一份，摘要和账本头里写的相同 [C17][C18]。08 那份放在 `copies/production_s08.py`。

## M-2 真实分片头

三颗取同一窗 `637f20cafde22ff8` [C19]。三颗的字段名、类型、形状都相同 [C20]，账本版本也相同 [C21]，所以给一份：

| 字段 | 类型 | 这一窗的形状 |
|---|---|---|
| side_json | 单字节无符号（numpy 记作竖线加 u1） | (336261) [C22] |
| traj | <f4 | (931, 64, 30, 2) [C23] |
| probs | <f4 | (931, 64) [C24] |
| kept_ids | <i8 | (931, 6) [C25] |
| kept_traj | <f4 | (931, 6, 30, 2) [C26] |
| top1 | <i2 | (931) [C27] |
| a_type | 单字节有符号（numpy 记作竖线加 i1） | (931) [C28] |
| o_slot | <i2 | (931) [C29] |
| i_index | <i4 | (931) [C30] |
| w_center_objects_world | <f4 | (10) [C31] |
| w_map_center | <f4 | (3) [C32] |
| w_track_index_to_predict | <i8 | 标量 [C33] |

- 第一维 931 是这一窗的动作数。各颗的分片摘要、`side_json` 的 18 个键名和值类型，在 `M2_SHARD_HEADERS_20261213.json` [C34]。没有打印或带回任何预测值 [N01]。
- 证书分片的字段和正式的相同，只有 `side_json` 的长度不同 [C35]。
- **噪声分片和正式的不同**，接的时候要分开写：没有 `kept_traj`；N1 有 `try_index`、`theta` [C36]；N1b 的 `theta` 是每行 31 个角 [C37]；N2 有动作键三列，`theta` 每窗一条 [C38]。N1、N1b 只有带候选的窗口，取样的那一段 750 窗里是 429 窗 [C36]。噪声段没有 `HEADER.json`，身份写在段回执里 [N01]。

## M-3 08 的两部合并实例

两部的是**证书**。08 的正式账本是 139 一台一次算完的，不是合成的 [C39][N01]。

| | A 部 | B 部 |
|---|---|---|
| 主机与根 | 139 `/var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate_A` | 133 `/var/tmp/thsxw_mtr_womd08_133_20261212/production/certificate_B` |
| 覆盖 | 窗口 0 到 3644；本次读到 3284 [C40] | 窗口 3645 到 5857，已算完 [C40] |
| 动作 | 共 2,031,875；本次读到 1,827,440 [C41] | 1,118,911 [C41] |
| 状态 | 在算，预计 12-14 01:30 至 01:39 完 [C02] | NAS 副本的四件、分片数、字节与 133 相同 [C42] |

- 两部的头只差检查点路径 [C43]；运行身份只差主机、部名、开始时刻、检查点路径 [C44]。程序两台相同 [C45]。
- A 部算完后，服务器上的脚本会自己拷 B、合并、读回，合并身份写进 `certificate/RUN_IDENTITY.json` 的 `merged_parts` [C46]。合并不产生单独的回执文件。我 12-14 凌晨读一次，补交 [N01]。
- 现在能先看的真实合并例子是 06 的证书：八段首尾相接，动作数加起来等于 3,150,786 [C47]。它的 `MERGE.json` 在 `copies/` 里。格式和 08 的不同 [N01]。

## M-4 输入名单与逐窗历史

| 用途 | 主机 | 实际的根 |
|---|---|---|
| 06 | 241 | `/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209` |
| 07、08 | 139 | `/var/tmp/thsxw_mtr_womd07_139_20261210/full_inputs`（08 用的也是这一份） |

- 两处三件逐件相同，也都和各颗账本里记的输入摘要相同 [C48][C49][C50][C51]。完整摘要在 `M1_M5_FACTS_20261213.tsv` [C52]。
- 逐窗历史件在各根的 `w/` 下，各 5,858 个、11,615,748,084 字节，顺序和摘要同 `SELECTION.json` [C53][C54]。
- 逐件摘要两处都全部重算过，0 个不同。241 用 nice 19 分两次读，139 一次 [C55][C56]。起止时刻在核对输出里。
- 历史与地图的来源是 `0.h5`，摘要取自构建回执；这个文件我没有打开 [C57]。

## M-5 顺序对照账本

**没有。** 生产程序只列三类动作：原生、删除、替换 [C58]。三类之和正好是 3,150,786，没有顺序对照的位置 [C59]。已签文本要每颗都报这一项 [C60]。补一本每颗要 148,468 次前向 [C59]，在一张卡上是几分钟，但要先写一个新程序 [N01]。

## 读取范围

访问块里 241、139 只列了正式账本的根。我另外读了输入名单的根、证书目录、NAS 上的合并协调目录、一段 07 噪声和两份生产程序的摘要；依据是派发写了要实际的根、噪声与证书算本件范围 [C01][N01]。都是我这条线自己的目录，没有标签 [N01]。

## 自行修复清单

1. 241 第一次读设了 100 秒上限，逐件摘要只到第 5,126 件；补读了剩下的 732 件 [C55]。
2. 核对脚本第一版漏填 08 程序模板的两个占位符，报了一项不同 [C61]。按原填写程序补全后相同。两次输出都保留，别的行没有变 [N01]。

没有读标签，没有打分，没有往 241 传输，没有在服务器上写文件，没有动队列 [N01]。

## 要您定的

**顺序对照要不要由我补？** 我建议和 M-0 里的闸 V、闸 R 放在同一份派发里一起定，都排在共用表 80 行之后 [N01]。

```claims
C01 | sha | T5\cl1118_dispatch_womd_label_free_inputs_three_lines\DISPATCH_CL1118_WOMD_LABEL_FREE_INPUTS_THREE_LINES_r2.md | b7b730e84564154f2bc9a4916c22772a2ae7e7cb2ef788cb4800ebc1b8163f5a
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M0_MTR_NOISE_LEDGERS_20261213_r2.md | 606a2b364d8187cff85e3834f7b7d8f88a23d6d2a2304ded10f0753da5756c71
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\ssh241_02_facts.txt | b2c3f1bc698f8a60b97f4b4cfe850989b112324719ed290e91523d240f55a182
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\ssh139_02_facts.txt | 4109df97fed0c08c7a1f00508d56abfe50770150ab921f277064064e16201ce1
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\ssh133_02_facts.txt | 182f48dc5c1eb15fe8debfe4423e214f3ae8c3f2be2adfb2610eb63e0aa753aa
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\ssh241_03_inputs_rest.txt | 6e614c15a364659942740ad925c0da348863411ebe19c25d202807c5f7f69801
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 39bed2ab7f4a0e7b215d062f49474274071a878b2981705307be5fb83accf505
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 52 | contains "TOTAL checks 31, different 0"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 1 | contains "SAME M1 06 on 241: four files in place, 4 of 4 digests equal the delivered list"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 2 | contains "SAME M1 06 shards 5858, bytes 55019428180, ledger rows 5858, actions 3150786, no missing and no extra shard"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 3 | contains "SAME M1 07 on 139: four files in place, 4 of 4 digests equal the delivered list"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 4 | contains "SAME M1 07 shards 5858, bytes 55019428180, ledger rows 5858, actions 3150786, no missing and no extra shard"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 5 | contains "SAME M1 08 on 139: four files in place, 4 of 4 digests equal the delivered list"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 6 | contains "SAME M1 08 shards 5858, bytes 55019428180, ledger rows 5858, actions 3150786, no missing and no extra shard"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 7 | contains "SAME M1 window order of three formal ledgers, two certificates and both input lists"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\deploy_1\tree\cl131_post_seed2_tools\tools\cl131\ledger.py | 117 | contains "raise InvariantFailed('ledger shard SHA mismatch"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 51 | contains "SAME M1 the seed-07 program on the PC has the digest in the header"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 50 | contains "SAME M1 the seed-08 program filled from the template on the PC has the digest in the header"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 11 | contains "M2 06 window 637f20cafde22ff8 shard"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 8 | contains "SAME M2 field names, dtypes and shapes of the same window in the three formal ledgers: 12 fields"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 29 | contains "SAME M2 ledger version of the three seeds mtr-query-ledger-1"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 14 | contains "M2 FIELD side_json"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 15 | contains "M2 FIELD traj <f4 [931, 64, 30, 2]"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 16 | contains "M2 FIELD probs <f4 [931, 64]"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 17 | contains "M2 FIELD kept_ids <i8 [931, 6]"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 18 | contains "M2 FIELD kept_traj <f4 [931, 6, 30, 2]"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 19 | contains "M2 FIELD top1 <i2 [931]"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 20 | contains "M2 FIELD a_type"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 21 | contains "M2 FIELD o_slot <i2 [931]"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 22 | contains "M2 FIELD i_index <i4 [931]"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 23 | contains "M2 FIELD w_center_objects_world <f4 [10]"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 24 | contains "M2 FIELD w_map_center <f4 [3]"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 25 | contains "M2 FIELD w_track_index_to_predict <i8 []"
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M2_SHARD_HEADERS_20261213.json | 6d2233f2ddda01016a41678a041b92bb313d55365579ebb98cda21760d93b53f
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 10 | contains "SAME M2 certificate fields beside side_json equal the formal ones for the same window"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 26 | contains "M2 NOISE n1 rows_of_window 248 windows_in_segment 429"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 27 | contains "try_index <i4 [248]; theta <f8 [248, 31]"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 28 | contains "i_index <i4 [280]; theta <f8 [39]"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | 4 | contains "/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 33 | contains "SAME M3 part A covers 0 to 3284 so far (its end is 3644), part B covers 3645 to 5857, no overlap"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 34 | contains "SAME M3 actions A 1827440 so far of 2031875, B 1118911; windows B 2213"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 35 | contains "SAME M3 part B on the NAS: four files, shard count 2213 and bytes 19541068152 equal those on 133"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 31 | contains "SAME M3 part headers equal in everything but the checkpoint path"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 32 | contains "SAME M3 part run identities equal in everything but host, part, start time and checkpoint path"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 36 | contains "on both hosts and in both run identities"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\s08_r2\womd_production_s08_r2_TEMPLATE.py | 174 | contains "merged_parts"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 37 | contains "SAME M3 seed 06 joined certificate: 8 parts, contiguous 0 to 5858, actions add to 3150786"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 38 | contains "SAME M4 241: INPUT.json a49f2062 and SELECTION.json 630de8a2 equal the build receipt 6aeb1dc8"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 41 | contains "SAME M4 139: INPUT.json a49f2062 and SELECTION.json 630de8a2 equal the build receipt 6aeb1dc8"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 39 | contains "SAME M4 241: both digests equal the run identity and header of seed 06"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 42 | contains "SAME M4 139: both digests equal the run identity and header of seed 07 and 08"
C52 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M1_M5_FACTS_20261213.tsv | f342debe205d38cb7cf39d921c2db3927cacf02496efeeb1ced4103811ead0fa
C53 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 40 | contains "SAME M4 241: 5858 window files, 11615748084 bytes, none missing, none extra, same order and digests as SELECTION.json"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 43 | contains "SAME M4 139: 5858 window files, 11615748084 bytes, none missing, none extra, same order and digests as SELECTION.json"
C55 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 45 | contains "SAME M4 241: all 5858 window files hashed (5126, then 732), 0 differ"
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 46 | contains "SAME M4 139: all 5858 window files hashed, 0 differ"
C57 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 47 | contains "(from BUILD_RECEIPT.json, not opened)"
C58 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\deploy_1\tree\label_free_entry\work\editor.py | 32 | contains "S0, one D(o) per occupied non-target slot, and the full K x L grid of R(o,i)"
C59 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 49 | contains "SAME M5 actions 3150786 = 5858 native + 148468 deletions + 2996460 replacements; an order ledger would need 148468 forwards per seed"
C60 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 265 | contains "WOMD order comparison"
C61 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_01.txt | 52 | contains "TOTAL checks 31, different 1"
N01 | nocode | 执行方对风险、恢复途径、读取范围、安排与建议的说明；没有做的事的说明
```
