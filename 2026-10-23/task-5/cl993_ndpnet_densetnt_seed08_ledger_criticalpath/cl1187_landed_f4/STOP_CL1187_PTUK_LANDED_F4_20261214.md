# 停报 CL1187 第 2 节第 2 条：全窗核对在 12 片里停了 2 片；入口 r4 存不下某些落盘位移，请批准换成 r7 重跑

Tier 1 - 若写错，全窗核对要再跑一遍，约 117 核时；恢复：只用处理器，不读标签，都可重跑。

Action: read-only

时间：2026-12-14 15:09。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1187 [C01]；118 上第一轮核对的全部日志 [C10]。

## 1. 请你定两件事

1. **DenseTNT 的正幅臂改用入口 r7** [C02]。它和 r4 只差一处：落盘位移由 float32 改存 float64。差别全文在 [C03]。
2. **全窗核对用 r7 从头再跑，144 片全做** [N01]。起跑脚本 `start118_03.sh` [C04]。

你的派发写了入口 r4 的字节不变，所以我没有自己起 [C05]。**批准以前核对停着，正幅不起。** 主账本照跑，零幅 N2 的包照常备，21:00 前交 [N01]。

## 2. 出了什么事

- 核对 14:07:23 起跑，14:41:53 和 14:46:35 各停一片：c002、c003 [C10]。别的 10 片跑完，全过 [C11]。作业 14:59:31 按设计自己停下 [C12]。
- **停的不是 P、T、U、K 的比较，是 r4 自己的一条断言：** `landed displacement not exact in float32` [C13]，两片都是这一句 [C28]。两片的 P、T、U 都过了 [C14]；K、D 还没比到就停了 [N02]。
- **原因：** 落盘位移 = 平移后的坐标减原坐标。两个 float32 的差，通常仍能用 float32 存准。对象离坐标轴很近时，平移前后的大小差很多，差值就可能要更多的位数，float32 存不下 [N02]。例：一个对象从 −0.08697 挪到 0.01214，差 0.09911，float32 存不准 [C20]。
- **不止这两片。** 0.1 m 子集的四条臂里共有 22 窗会停 [C21]，落在 144 片中的 21 片 [C27]。扫描推出的两个停处，与实际停处是同一窗 [C22]。没有这种窗的 10 片都过了 [C23]。

若没有这次核对，正幅起跑后会在同样的窗停掉 [N02]。

## 3. 影响多大

| 东西 | 影响 |
|---|---|
| 模型看到的输入 | **没有** [N02]。错的只是另存的那份位移记录；存成 float32 最多差 3.73e-9 m [C24] |
| 已跑的零幅（主账本、N1）和要交的零幅 N2 | **没有** [N02]。零幅的位移是 0，存得准 |
| 0.1 m 子集 | 不改就跑不完：6,004,636 条位移记录里有 5,652 条会停 [C24] |
| 0.3、1、3 m 曲线 | 同样会停。十条臂合计 63 窗 [C25] |
| NDPNet 的正幅 | 入口 r5 有同一条断言 [C26]，也要这样改。到交 NDPNet 包时一起给你 [N01]。243 在等的零幅 N1 不受影响 [N02] |

登记文件里没有规定位移用几位存，D 也不是登记项 [N02][C06]。所以这一处改的是记录的格式，不是科学内容 [N02]。

## 4. r7 试过什么

- **全部 5,858 窗、十条臂扫了一遍：** 151 亿个位移值，float64 没有一个存不准 [C25]。
- **真模型跑两窗，r4 和 r7 的 234 行逐位相同，** 41,052 个位移值也相等 [C30]。
- r4 在一个会停的窗上照样停 [C31]。
- **整套核对程序跑 14 窗，其中 6 窗是 r4 会停的：P、T、U、K、D 全过，**合计也对 [C33]。
- 把入口改错一处（dx 加到 y 上），照样报不符并停下 [C34]。

改动之外，断言没有放松：float64 相减必须精确的那一条原样保留 [N01]。

## 5. 重跑要多久，会不会拖慢主账本

- 144 片约 117 核时 [C40]。**我打算用 8 个进程，约 14.6 小时** [C40]。16:00 前批，约 12-15 06:40 完，在正幅起跑之前 [N02]。
- **核对会拖慢主账本。** 我做了一次暂停对照：12 个进程时，主账本每次前向慢 15% 到 26% [C41]。主账本的前向也吃处理器，所以进程少一些，只是把同样的拖慢摊得更长 [N02]。
- 第一轮那 10 片不算数，一起重跑，多花约 8 核时 [N02]。这样走过全部窗的就是真要跑的那个入口 [N01]。

## 6. 存放方案要跟着改的数

存放方案里写的是每颗 61.08 GB、48 片。换成 r7 后 [C42]：
- 每颗约 79.8 GB，三颗约 239 GB；网盘装得下。
- 照 48 片切，最大的单个结果库有 0.96 GiB，离内存库 1 GiB 的上限太近。**我改切 96 片，**上限就不碍事了，让卡也只要等约半小时 [N01]。

## 7. 没选的办法

- **把断言放宽到一个很小的容差。** 差值确实很小，可是以后 D 就不能逐位核了 [N02]。
- **只补跑停掉的片。** 那样 144 片里混着两个入口 [N02]。

没有删文件，没有动别人的进程，没有读标签 [N01]。

## 8. 文件

| 文件 | 出处 |
|---|---|
| 第一轮的作业日志；c003 的报错全文 | [C10][C13] |
| 全窗扫描两次 | [C25][C21] |
| r7 的放置和测试脚本；原始输出 | [C50][C32] |
| 核对程序换入口的差别；首次运行前记下的摘要 | [C51][C52] |
| 数字的算法和结果 | [C53][C40] |

```access
READ   | pc  | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | 118 | /home/thsxw/dense_checks118_20261214
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
```

```claims
C01 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\code\n0_ledger_r7.py | d5cd644b1dd6e7991a25e1657ef054cb2ca824350f4c516637a905c665335420
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\outputs\R7_DIFF.txt | 056b9cb4bec43a16c3540cb97a5c8f8953ef4e2e639df41b8501388799ab32a4
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\scripts\start118_03.sh | 0c785082833dca2fc57dc35cb2bb8bb8f3b811900f0f79c1eabb643e6356bde9
C05 | line | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | 42 | contains "核对内容、反例和入口 r4 的字节不变"
C06 | line | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | 40 | contains "D（落盘位移）不是登记项，照样做，排最后"
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_joblog_01 | regex ^2026-12-14T14:4[16]:[35][35]\+0800 MISMATCH c00[23] kd$ | exactly 2
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_joblog_01 | regex ^KD K PASS D PASS databases 8 | exactly 10
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_joblog_01 | regex ^2026-12-14T14:59:31\+0800 JOB_END rc=3 MISMATCH done 10 of 144$ | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_mismatch_read_01 | regex ^AssertionError: landed displacement not exact in float32$ | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_joblog_01 | regex STEP c\d+ a1 ptu rc=0 PASS | exactly 12
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_landed_scan_01 | regex ^/home/thsxw/dense_checks118_20261214/out/c00[23]_20261214T140723_a1/kd\.log$ | exactly 2
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_landed_scan_01 | regex ^N1_0\.1 .*-0\.08697181940078735., .0\.012143013067543507., .0\.09911483246833086. | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_landed_scan_02 | regex ^subset windows with any 22 arms | exactly 1
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_landed_scan_02 | regex ^shards 144 shards with an affected window 21$ | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_landed_scan_02 | regex ^SHARD c00[23] windows 40 window_setup lines 1[27] stopped last window_setup \w+ next in list (f9cb6193d4e0d369 affected \[.f9cb6193d4e0d369.\])?(dc2cf90f1c5784b6 affected \[.dc2cf90f1c5784b6.\])?$ | exactly 2
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_landed_scan_02 | regex ^SHARD c0\d\d windows \d+ window_setup lines \d+ not stopped .* affected \[\]$ | exactly 10
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\outputs\NUMBERS_STOP_01.txt | regex ^SUBSET values 3797304608 not_exact_f4 52295 records 6004636 records_hit 5652 largest_error_m 3\.73e-09 not_exact_f8 0$ | exactly 1
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\outputs\NUMBERS_STOP_01.txt | regex ^ALL_ARMS 10 values 15137987744 not_exact_f4 2661386 not_exact_f8 0 windows 63 | exactly 1
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py | 113 | contains "'landed displacement not exact in float32'"
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_deploy_03 | regex ^SAME_R4_R7 PASS rows 234 landed rows 66 values 41052 | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_deploy_03 | regex ^r4 on a window where it stops EXIT 1 AssertionError: landed displacement not exact in float32$ | exactly 1
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_deploy_03 | 7540424c69620e2e9fe44aa2a3e46dd7c0fc466f5211963fea634db2e05d0007
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_deploy_03 | regex ^20\S+ JOB_END rc=0 ALL_END done 4 of 4$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_deploy_03 | regex ^20\S+ JOB_END rc=3 MISMATCH done 0 of 1$ | exactly 1
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\outputs\NUMBERS_STOP_01.txt | regex ^CHECKS .*core_hours_all_144 117 hours_with_8 14\.6 | exactly 1
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\outputs\NUMBERS_STOP_01.txt | regex ^SLOW .* slower_percent_from 15 to 26$ | exactly 1
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\outputs\NUMBERS_STOP_01.txt | regex ^STORE .* seed_f8 79\.8 GB .* three_seeds 239 GB largest_single_file 0\.96 GiB | exactly 1
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\scripts\deploy118_03.sh | fcba32dc768d29d9de6dcf8032a18994df89053df287c9cde88ec3e1b6b6a1b7
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\outputs\CHECKS_R7_DIFF.txt | f3445c627d239f4274017eec973beae9f71c944b0f5a9c001d927b6775910171
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\PLAN_DIGESTS_R7_01.txt | ec4d4402021d173f5411312c8ff5ad6fe5250dad8b8b1ed8a714369e3973b05d
C53 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_landed_f4\tools\numbers_stop.py | 7d579b34396a4acbae9190852b6c618e249e2b8021cbce812885ab6ca7b8e822
N01 | nocode | 本会话的动作、设计和打算；如实列出
N02 | nocode | 由上面几行和入口代码推出的判断
```

