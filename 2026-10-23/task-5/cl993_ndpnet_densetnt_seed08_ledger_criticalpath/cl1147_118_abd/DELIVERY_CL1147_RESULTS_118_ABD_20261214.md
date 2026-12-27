# 交付 CL1147 的结果：118 上 A、B、D 全部跑完；NDPNet 重复前向不逐位相同，归第二种情形

Tier 1 - 若写错，闸 V 的判据会按错的读数去请负责人签；恢复：各遍的行和核对结果都留在 118，比对可重跑，不读标签。

Action: read-only

时间：2026-12-14 07:08。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1147 [C01]；批准 CL1161 [C02]；118 的结果记录 [C03]；各遍用时记录 [C04]。

## 1. 结论

- **三项都完成，19 次运行和 3 次比对的退出码都是 0** [C05][C06]。12-14 06:55:53 结束 [C07]。
- **A：三颗都归第二种情形。** 同一张卡上两遍没有一行逐位相同，最大差 2.161e-5 到 2.607e-5 m，超过了 1e-5 m，没有窗超过 1e-3 m，首选没有变 [C10][C11][C12]。所以“逐位一致”对 NDPNet 在 118 上行不通，闸 R 的 1e-3 m 不受影响 [N02]。
- **D：DenseTNT 同卡两个进程最快**，是一个进程的 1.54 倍；三个进程反而比一个慢 [C20][C21]。
- **118 两张卡现在都空着** [C08]。C-train 全量的等待程序在等你按摘要批准，见第 6 节。

## 2. A：NDPNet 原生前向，三颗各两遍

| 项 | 06 | 07 | 08 |
|---|---|---|---|
| 窗数 | 5,858 | 5,858 | 5,858 |
| 逐位相同的行 | 0 | 0 | 0 |
| 首选不同的窗 | 0 | 0 | 0 |
| 超过 1e-5 m 的窗 | 99 | 98 | 94 |
| 超过 1e-3 m 的窗 | 0 | 0 | 0 |
| 坐标最大差 | 2.161e-5 m | 2.289e-5 m | 2.607e-5 m |
| 坐标差的中位数 | 1.68e-6 m | 1.71e-6 m | 1.64e-6 m |
| 坐标差的 99% 分位 | 1.14e-5 m | 1.14e-5 m | 1.14e-5 m |
| 分数最大差 | 9.72e-6 | 5.63e-6 | 5.51e-6 |
| 脚本写的归类 | GAP，1e-5 到 1e-3 m 之间 | 同左 | 同左 |
| **按 CL1161 第 2 节归类** | **第二种，且超过 1e-5 m** | **同左** | **同左** |
| 出处 | [C10] | [C11] | [C12] |

- 归类用的是你在结果出来之前定的规则 [C02]，没有改。
- 照这条规则，下一步是在 243 上照样测一遍，再请负责人签闸 V 对 NDPNet 的判据 [C02]。243 我没有动，要另放行 [N01]。
- 对照：DenseTNT 在 118 上重复前向逐位相同，D 的 6 个进程又各验了一次 [C22]。

## 3. B：NDPNet 95 窗，三个零幅臂，06 一颗

| 比什么 | 行数 | 逐位相同 | 首选不同 | 超过 1e-5 m | 超过 1e-3 m | 最大差 |
|---|---|---|---|---|---|---|
| 零幅 N2 对同一进程里的 main（闸 V 的比法） [C13] | 56,287 | 0 | 0 | 685 | 0 | 1.91e-5 m |
| 零幅 N1 对同一进程里的 S0（闸 R 的比法） [C14] | 53,723 | 0 | 0 | 382 | 0 | 1.91e-5 m |

所以不用换进程，同一进程里再算一次也不逐位相同。开头检查的 2 个窗里，N2 对 main 的最大差是 2.73e-5 m，是这批里最大的一个 [C15]。

## 4. D：DenseTNT 同卡 1、2、3 个进程

每个进程各跑 06 的 95 窗零幅 N1，53,723 次前向。

| 同卡进程数 | 合计每秒前向 | 每个进程 | 相对一个进程 | 卡利用率 | 显存 | 出处 |
|---|---|---|---|---|---|---|
| 1 | 86.1 | 86.1 | 1 | 33.6% | 745 MiB | [C23] |
| **2** | **132.5** | 66.2 | **1.54** | 68.1% | 1,433 MiB | [C20] |
| 3 | 77.2 | 25.7 | 0.90 | 98.2% | 2,120 MiB | [C21] |

- 6 个进程的行都与 12-11 的行逐位相同，所以同卡多进程不改变 DenseTNT 的结果 [C22]。
- 三个进程为什么慢，我没有查。卡上一直只有我自己的进程 [C24]，机器负载最高 4.25，而 118 有 48 个逻辑核，所以看不出是别人占卡或 CPU 不够 [C24][C25]。
- D 跑的时候 GPU1 上在跑 A，读数可能略低于单独跑 [N02]。
- **建议：** 118 上以后的 DenseTNT 长作业，每卡放两个进程，不放三个 [N02]。

## 5. 用时、盘和读写范围

| 项 | 实际 | 起跑前的估计 |
|---|---|---|
| A 六遍 | 70.2 分钟 [C30] | 0.75 小时 |
| B | 85.1 分钟 [C30] | 1.35 小时 |
| D | 59.1 分钟 [C30] | 最多 1.15 小时 |

- A 比估计长，多在每窗准备输入上：每窗约 84 毫秒，前向约 35 毫秒 [C31]。我原来只按前向估。
- 这批写了 1.80 GB [C32]，`/` 还剩 35.7 GB [C33]。
- 开头检查记录的打开文件里，写入目录外的写 0 处，访问块外的读 0 处 [C34]；只读目录里起跑后改动的文件 0 个 [C35]。
- 没有重起过任何一项，没有给任何进程发信号，没有删文件 [N01]。

## 6. 118 接下来

1. **C-train 全量**：CL1148 的挂起脚本还在等你按摘要批准 [C40]。GPU0 和 GPU1 的前一项都已结束，批准后它不用再等 A、B、D，核对完就起跑 [N01]。
2. NDPNet 那一半的估时从 56 分钟改为约 67 分钟 [C36]；交付里写的“慢一倍是 112 分钟”仍盖得住 [C40]。这是按 A 的前向速度重算的估计。
3. DenseTNT 那一半不受影响 [N02]。

```access
READ   | pc  | T5\cl1147_dispatch_118_next_ndpnet_repeat_forward
READ   | pc  | T5\cl1161_approval_118_abd_waiter_by_sha
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\*
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\*
WRITE  | 118 | /home/thsxw/cl1147_118_abd
```

```claims
C01 | sha | T5\cl1147_dispatch_118_next_ndpnet_repeat_forward\DISPATCH_CL1147_118_NEXT_A_B_D.md | 03055663681a2079945a115bc9d9d0744fee99e978cd77b06729fc5e537f6aa2
C02 | sha | T5\cl1161_approval_118_abd_waiter_by_sha\APPROVAL_CL1161_118_ABD_WAITER_BY_SHA.md | 46ff11a02d863db0262d798c8062716543e03b99ac0f5cb88f326e031213e4b8
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_fetch_01 | f57969e20744bb904c57fe6bb7356a2526c440c2c7e2031571c6b84cd32544d4
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_timing_01 | 79af2a85cc6e6096170f8219066adf08d755c9785274fd3e8edc08013e1e83a0
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^RUNS 19 with exit 0 19 . comparisons with exit 0 3$ | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_fetch_01 | regex ^ITEM [ABD] DONE rc=0$ | exactly 6
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_fetch_01 | regex ^2026-12-14T06:55:53\+08:00 ALL_END lanes gpu1 rc=0 gpu0 rc=0 summary rc=0;  | exactly 1
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_fetch_01 | regex ^[01], GPU-\S+, \d\d MiB, 0 %$ | exactly 2
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^A 20261006 rows 5858 bitwise_equal 0 first_choice_differs 0 windows_over_1e-5 99 windows_over_1e-3 0 max_xy_m 2\.16e-05 max_score 9\.72e-06 median_m 1\.68e-06 p99_m 1\.14e-05 script_case GAP  | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^A 20261007 rows 5858 bitwise_equal 0 first_choice_differs 0 windows_over_1e-5 98 windows_over_1e-3 0 max_xy_m 2\.29e-05 max_score 5\.63e-06 median_m 1\.71e-06 p99_m 1\.14e-05 script_case GAP  | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^A 20261008 rows 5858 bitwise_equal 0 first_choice_differs 0 windows_over_1e-5 94 windows_over_1e-3 0 max_xy_m 2\.61e-05 max_score 5\.51e-06 median_m 1\.64e-06 p99_m 1\.14e-05 script_case GAP  | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^B V rows 56287 bitwise_equal 0 first_choice_differs 0 rows_over_1e-5 685 rows_over_1e-3 0 max_xy_m 1\.91e-05$ | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^B R rows 53723 bitwise_equal 0 first_choice_differs 0 rows_over_1e-5 382 rows_over_1e-3 0 max_xy_m 1\.91e-05$ | exactly 1
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_fetch_01 | regex ^a_smoke exit 0 windows 2 V .*max_abs_xy_m.: 2\.7270376222077175e-05,  | exactly 2
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^D 2 processes per_s 132\.47 each 66\.23 ratio 1\.538 util 68\.1 mem_MiB 1433  | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^D 3 processes per_s 77\.21 each 25\.74 ratio 0\.896 util 98\.2 mem_MiB 2120  | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^D [123] processes .* rows equal to 12-11 \[53723\]$ | exactly 3
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^D 1 processes per_s 86\.13 each 86\.13 ratio 1 util 33\.6 mem_MiB 745  | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^D_SAMPLES 3 .* load_max 4\.25 most processes on the card 3$ | exactly 1
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_read118_02.txt | regex  NPROC 1 ALL 48 ENV_OMP 1  | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^WALL minutes A 70\.2 B 85\.1 D 59\.1  | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^A_TIME per window: input preparation ms 83\.9 forward ms 34\.8$ | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_fetch_01 | regex ^BYTES_WRITTEN 1799484783$ | exactly 2
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_fetch_01 | regex ^NOW \S+ FREE 35653750784$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_fetch_01 | regex ^AUDIT [ad]_smoke writes outside \[\] reads outside \[\]  | exactly 4
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_fetch_01 | regex ^FILES_CHANGED_IN_READ_ONLY_FOLDERS_SINCE_START 0 \[\]$ | exactly 2
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^CTRAIN_NDPNET estimate minutes 67  | exactly 1
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_DESIGN_20261214.md | c555f37ed50de8e23d156146958bd10f4e5bbe6d8b558cc7a7564e43ccfd7241
N01 | nocode | 本会话这次的动作和状态；如实列出
N02 | nocode | 由上面几行实测推出的判断、建议和估计
```

