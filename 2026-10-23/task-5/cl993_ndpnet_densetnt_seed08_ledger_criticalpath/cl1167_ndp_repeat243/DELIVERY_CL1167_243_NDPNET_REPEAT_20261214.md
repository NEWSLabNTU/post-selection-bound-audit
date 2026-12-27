# 交付 CL1167 第 2 节、CL1179 第 4 节：NDPNet 在 243 上的重复前向表，118 对 243 的差，按“碰上限”拆开；附 08 小文件核对

Tier 1 - 若写错，闸 V 的判据会按错的数定；恢复：逐窗文件都在，可重算。

Action: read-only

时间：2026-12-14 16:27。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 批准 CL1167 [C01] 和 CL1179 [C02]；派发 CL1187 [C03]；243 的原始输出 [C10][C11]；两台机器的逐窗比较 [C12]；按上限拆开的三份表 [C13][C14][C15]。

## 1. 结论

1. **243 同一张卡跑两遍，没有一行逐位相同，首选一次没变，没有一窗超过 1e-3 m** [C20][C21][C22]。和 118 上的情形一样 [C16]。
2. **118 对 243 也是这样**，只是超过 1e-5 m 的窗多一些：每颗 161 到 200 窗，同一台两遍之间是 102 到 115 窗 [C20][C21][C22][C23][C24][C25]。四种配对、三颗里，最大的一处是 5.49e-5 m [C26]。
3. **碰不碰上限，两类窗的最大差都只有几个 1e-5 m** [C60][C61][C62][C63][C64]。照 CL1179 写的读法，这不像是取的邻居不同 [C02]。
4. 所以 NDPNet 照字面过不了“逐位相同”的闸 V，两台机器都一样 [N02]。判据由你写单子给负责人签 [C03]。**写单子时请注意：这份表只有 S0 行。** 闸 V 管全部动作，删除和替换的行重复一遍差多大，这里没有量 [N01]。

这些都是 S0 行，六条候选，只比前 30 帧，差指单个坐标的最大绝对差，每颗 5,858 窗 [C12][C54]。没有读标签 [N01]。

## 2. 243 同一张卡两遍

| 颗 | 逐位相同的行 | 首选不同的窗 | 超过 1e-5 m 的窗 | 超过 1e-3 m 的窗 | 最大差 | 出处 |
|---|---|---|---|---|---|---|
| 06 | 0 | 0 | 111 | 0 | 2.29e-5 m | [C20] |
| 07 | 0 | 0 | 102 | 0 | 2.29e-5 m | [C21] |
| 08 | 0 | 0 | 115 | 0 | 2.29e-5 m | [C22] |

## 3. 118 对 243

两台各有两遍，所以每颗有四种配对 [C12]。

| 颗 | 逐位相同的行 | 首选不同的窗 | 超过 1e-5 m 的窗，四种配对 | 超过 1e-3 m 的窗 | 最大差，四种配对里最大的 | 出处 |
|---|---|---|---|---|---|---|
| 06 | 0 | 0 | 183 到 191 | 0 | 3.26e-5 m | [C23] |
| 07 | 0 | 0 | 161 到 181 | 0 | 2.30e-5 m | [C24] |
| 08 | 0 | 0 | 166 到 200 | 0 | 5.49e-5 m | [C25] |

## 4. 243 对它自己的正式账本

第一遍：

| 颗 | 逐位相同的行 | 首选不同的窗 | 超过 1e-5 m 的窗 | 超过 1e-3 m 的窗 | 最大差 | 出处 |
|---|---|---|---|---|---|---|
| 06 | 0 | 0 | 116 | 0 | 1.92e-5 m | [C31] |
| 07 | 0 | 0 | 96 | 0 | 1.53e-5 m | [C32] |
| 08 | 0 | 0 | 93 | 0 | 1.91e-5 m | [C33] |

第二遍：

| 颗 | 逐位相同的行 | 首选不同的窗 | 超过 1e-5 m 的窗 | 超过 1e-3 m 的窗 | 最大差 | 出处 |
|---|---|---|---|---|---|---|
| 06 | 0 | 0 | 115 | 0 | 2.43e-5 m | [C34] |
| 07 | 0 | 0 | 112 | 0 | 2.29e-5 m | [C35] |
| 08 | 0 | 0 | 106 | 0 | 1.81e-5 m | [C36] |

## 5. 按“碰上限”拆开

5,858 窗里有 1,385 窗，地图搜索碰到 300 个邻居的上限 [C13]。

三颗合在一起数 [C60][C61][C62][C63][C64]：

| 比什么 | 碰上限的窗里超过 1e-5 m 的 | 没碰的窗里超过 1e-5 m 的 | 碰上限的最大差 | 没碰的最大差 |
|---|---|---|---|---|
| 118 两遍 | 116（2.8%） | 175（1.3%） | 1.91e-5 m | 2.61e-5 m |
| 243 两遍 | 130（3.1%） | 198（1.5%） | 1.91e-5 m | 2.29e-5 m |
| 118 对 243，各取第一遍 | 206（5.0%） | 329（2.5%） | 2.29e-5 m | 2.99e-5 m |
| 243 第一遍对正式账本 | 127（3.1%） | 178（1.3%） | 1.92e-5 m | 1.91e-5 m |
| 243 第二遍对正式账本 | 120（2.9%） | 213（1.6%） | 1.92e-5 m | 2.43e-5 m |

- **碰上限的窗超过 1e-5 m 的比例更高**，两类的最大差却差不多 [C60][C61][C62][C63][C64]。比例为什么更高，我没有查 [N01]。
- **“累加次序不同”仍是推断。** 我没有测累加本身 [N01]。能说的是：取错邻居时，碰上限的窗会差 1e-4 m 以上，多数超过 1e-3 m [C02]；这里没有一窗到 1e-4 m [C60][C61][C62][C63][C64]，碰上限的窗超过 1e-3 m 的都是 0 [C30][C37][C38]。

## 6. 08 的 S0 小文件

243 零幅 N1 用小文件代替 9 GB 的正式库来读闸 R 的基准。**08 的小文件已在 08 第一片起跑之前核过：** 用它和用正式库，两遍的读数都相同；挪动过的副本按要求报错 [C40][C41]。07 的也一样 [C42][C43]。

## 7. 正在做的和还没有的

- 243 的 06 零幅 N1 第一片已做完并核过：62,434 行，超过 1e-4 m 的是 0，首选全同，60 帧里最大差 4.57e-5 m [C44][C45]。
- NDPNet 同卡 1、2、3 个进程的速度正在 243 上量，出来后随下一份包交 [N01]。
- 118 对 243 的决定表，你定在 12-16 12:00 前 [C03]。第 3 节就是它要用的 S0 数；零幅 N1 的对照要等两台都有 07 的行 [N01]。

没有删文件，没有动别人的进程 [N01]。

## 8. 文件

| 文件 | 出处 |
|---|---|
| 验收计划 | [C50] |
| 两台比较的程序；逐窗比较的程序；按上限拆开的程序；填表的脚本 | [C51][C54][C52][C53] |

```access
READ   | pc  | T5\cl1167_approval_118_ctrain_full_waiter_by_sha
READ   | pc  | T5\cl1179_approval_118_ctrain_ndp_resume_04_by_sha
READ   | pc  | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
READ   | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log
```

```claims
C01 | sha | T5\cl1167_approval_118_ctrain_full_waiter_by_sha\APPROVAL_CL1167_118_CTRAIN_FULL_BY_SHA_AND_243_NDPNET_REPEAT.md | e4970d7774c4dd63b150129a4fa003b2205985428271c97c697d743d891b7455
C02 | sha | T5\cl1179_approval_118_ctrain_ndp_resume_04_by_sha\APPROVAL_CL1179_118_CTRAIN_NDP_RESUME_04_BY_SHA.md | fe23321163ff5a6f047b495e3c6ba7c1eb778650651e7f9830252037cc97f2e9
C03 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_243_01.txt | regex ^243p1_243p2_0[678] all windows 5858 bitwise_equal 0  | exactly 3
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\outputs\verify243_s0_08.txt | 3a402a51c1fd1009a6100b96bfdb2a9c87ebdcd13052bb4980da250265cacb37
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\hosts_118_243.txt | 0982eb5379e9b398e2c926b9340b8283300a0b85114d4c9b0625d2e9821361af
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | regex ^CAP windows 5858 at_cap 1385  | exactly 1
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_243_01.txt | 6cad0451590037e7429e40e309d445d441f2e32ca51cb93c0ebe06b68fabfcdd
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_FORMAL_01.txt | 8f7a942d5324a67bab36aeafcf0db71a7e7dd02dc3090b2275e198c7ae139bb9
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^ROW 243p1_243p2 06 bitwise 0 choice 0 over5 111 over3 0 max 2\.288829136887216e-05 shown 2\.29e-5$ | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^ROW 243p1_243p2 07 bitwise 0 choice 0 over5 102 over3 0 max 2\.2889100364409387e-05 shown 2\.29e-5$ | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^ROW 243p1_243p2 08 bitwise 0 choice 0 over5 115 over3 0 max 2\.2820644517196342e-05 shown 2\.29e-5$ | exactly 1
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^HOSTS 06 pairs 4 bitwise 0 choice 0 over5 183 to 191 over3 0 max 3\.254406328778714e-05 shown 3\.26e-5$ | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^HOSTS 07 pairs 4 bitwise 0 choice 0 over5 161 to 181 over3 0 max 2\.2900308977114037e-05 shown 2\.30e-5$ | exactly 1
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^HOSTS 08 pairs 4 bitwise 0 choice 0 over5 166 to 200 over3 0 max 5\.485931046678161e-05 shown 5\.49e-5$ | exactly 1
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^HOSTS_MAX 5\.485931046678161e-05$ | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_243_01.txt | regex ^\S+ at_cap windows 1385 .* over_1e-3 0  | exactly 6
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | regex ^\S+ at_cap windows 1385 .* over_1e-3 0  | exactly 3
C38 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_FORMAL_01.txt | regex ^\S+ at_cap windows 1385 .* over_1e-3 0  | exactly 6
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^ROW 243p1_formal 06 bitwise 0 choice 0 over5 116 over3 0 max 1\.911474146254477e-05 shown 1\.92e-5$ | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^ROW 243p1_formal 07 bitwise 0 choice 0 over5 96 over3 0 max 1\.5272573136826395e-05 shown 1\.53e-5$ | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^ROW 243p1_formal 08 bitwise 0 choice 0 over5 93 over3 0 max 1\.907279875013046e-05 shown 1\.91e-5$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^ROW 243p2_formal 06 bitwise 0 choice 0 over5 115 over3 0 max 2\.4225946617661975e-05 shown 2\.43e-5$ | exactly 1
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^ROW 243p2_formal 07 bitwise 0 choice 0 over5 112 over3 0 max 2\.2894419089425355e-05 shown 2\.29e-5$ | exactly 1
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^ROW 243p2_formal 08 bitwise 0 choice 0 over5 106 over3 0 max 1\.8065614540319075e-05 shown 1\.81e-5$ | exactly 1
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\outputs\verify243_s0_08.txt | regex ^VERIFY_S0 formal_s0_20261008\.npz same reading .* moved copy: fails as required$ | exactly 2
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\outputs\verify243_s0_08.txt | regex ^VERIFY_EXIT 20261008 p[12] 0$ | exactly 2
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\outputs\verify243_s0_08.txt | regex ^VERIFY_S0 formal_s0_20261007\.npz same reading .* moved copy: fails as required$ | exactly 2
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\outputs\verify243_s0_08.txt | regex ^VERIFY_EXIT 20261007 p[12] 0$ | exactly 2
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | regex ^118p1_118p2_0[678] all windows 5858 bitwise_equal 0 first_choice_differs 0 .* over_1e-3 0  | exactly 3
C44 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8751_10.4.42.243\stdout.txt | regex SHARD_CHECK N1_20261006_s00_\S+ rc=0 CHECK_ZERO .*.rows.: 62434, .*.gate.: ..over_1e3_rows.: 0, .over_1e4_rows.: 0,  | exactly 1
C45 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8751_10.4.42.243\stdout.txt | regex ^: 0, .top_differs_rows.: 0, .failing_windows.: 0, .max_m.: 4\.56329853477655e-05,  | exactly 1
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\ACCEPTANCE_PLAN_CL1167_243.md | a0925b58a0ceda1bbf5b5bfe8b4308ac84fff477e29e726eb4b3896722ab2836
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\tools\compare_hosts.py | e09f2569f776844a5a36e36a52773d8a385cf8a89f55d41a517ca8030a3baaa6
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\code\split_by_cap.py | 884bf136a4ad8263803ee05c4c0dd1243420e8b678f786af14d8a7564bb85bca
C53 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\make_delivery.py | cd0473675e4b9b34c5e771b1130ab562184636c2242468065ba87667238c4092
C54 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\code\per_window.py | 13b620782255ddc77c6f167bac1a9511eff515ed5ef76a1173564de768bfae95
C60 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^CAP 118p1_118p2 at_cap 116 of 4155 percent 2\.79 below 175 of 13419 percent 1\.30 max_at 1\.9073468592978315e-05 max_below 2\.6067482394864783e-05$ | exactly 1
C61 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^CAP 243p1_243p2 at_cap 130 of 4155 percent 3\.13 below 198 of 13419 percent 1\.48 max_at 1\.9073189832852222e-05 max_below 2\.2889100364409387e-05$ | exactly 1
C62 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^CAP 118p1_243p1 at_cap 206 of 4155 percent 4\.96 below 329 of 13419 percent 2\.45 max_at 2\.2887084924150258e-05 max_below 2\.9871296646888368e-05$ | exactly 1
C63 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^CAP 243p1_formal at_cap 127 of 4155 percent 3\.06 below 178 of 13419 percent 1\.33 max_at 1\.911474146254477e-05 max_below 1\.907279875013046e-05$ | exactly 1
C64 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | regex ^CAP 243p2_formal at_cap 120 of 4155 percent 2\.89 below 213 of 13419 percent 1\.59 max_at 1\.9111221945422585e-05 max_below 2\.4225946617661975e-05$ | exactly 1
N01 | nocode | 本会话的设计、动作和没有做的事；如实列出
N02 | nocode | 由上面几行推出的判断
```

