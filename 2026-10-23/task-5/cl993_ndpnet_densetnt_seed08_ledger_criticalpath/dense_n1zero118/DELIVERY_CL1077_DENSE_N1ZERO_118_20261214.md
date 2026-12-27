# 交付 CL1077：118 上 DenseTNT 三颗零幅 N1 全部跑完，逐片核对都过

Tier 1 - 若写错，闸 R 的零幅那一臂会按错的产物过关；恢复：118 上每片的行和回执都留着，核对可重跑，不读标签。

Action: read-only

时间：2026-12-14 04:26。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1077 [C01]；118 的取回记录 [C02]；CL1076 的预查比对 [C03]。

## 1. 结论

- **36 片全部做完，没有一片重做，没有触到停线。** 作业 12-14 04:18:56 结束，退出码都是 0 [C04][C05]。
- **每颗 2,996,460 行，全部与 118 自己的 S0 逐位相同** [C10][C11][C12]。
- 正对照：`N1:0` 在 06 的 95 个首小时窗上写出 53,723 行，与 12-11 那一批逐位相同 [C06]。
- 这些产物仍是候选，等你按摘要把关 [N01]。

## 2. 每颗合计

| 项 | 06 | 07 | 08 |
|---|---|---|---|
| 窗数 | 5,858 | 5,858 | 5,858 |
| 行数 | 2,996,460 | 2,996,460 | 2,996,460 |
| 与 118 的 S0 逐位相同 | 2,996,460 | 2,996,460 | 2,996,460 |
| 闸 R 不过的行 | 3,348 | 8,742 | 12,958 |
| 这些行所在的窗 | 3 | 7 | 13 |
| 首选不同的行 | 0 | 0 | 0 |
| 对 133 的最大差 | 5.47 m | 3.91 m | 7.23 m |
| 卡时 | 10.64 | 10.73 | 10.51 |
| 出处 | [C10] | [C11] | [C12] |

窗表里 3,247 个窗有圈外车、写了行；另外 2,611 个窗没有圈外车，所以没有 N1 行 [C13]。

## 3. 闸 R 的读数怎么看

- 这是 118 对 133 主账本 S0 的读数，按你的派发不停线，只报 [N01]。
- 不过的窗和行数，与 CL1076 预查推出的完全相同：同一批窗，每窗的行数也相同 [C14][C15][C16]。所以这里没有新的差别，全部来自两台机器的 S0 本来就不同 [N02]。
- 对 118 自己的 S0，差是 0 [C10][C11][C12]。

## 4. 回执、版本、进程表

| 项 | 读数 |
|---|---|
| 回执、作业日志、文件大小、分片清单四处互对 | 36 片都一致 [C17] |
| 产物总量 | 29,752,688,640 字节 [C17] |
| 内置反例（少一行、改一个字节、挪 2e-3 m） | 108 次都按要求失败 [C18] |
| 版本 | 全程同一套：torch 2.11.0+cu128、cuda 12.8、cudnn 91900、numpy 2.2.6 [C19] |
| 卡 | 两张 RTX 4090，驱动 615.71.09 [C20] |
| 进程表 | 36 次开始、36 次结束时卡上都没有计算进程；跑的时候都只有我的一个 [C21] |
| 实际卡时 | 31.88；每片 0.85 到 0.94 小时 [C22] |
| 墙钟 | 06：12-13 12:20 到 22:59；07：12:20 到 23:04；08：22:59 到 12-14 04:18 [C23][C24][C25] |

每片的行数、读数、所用的卡、卡时、文件摘要在 `SHARD_RESULTS_CL1077.tsv` [C30]；每片的核对 JSON 和回执原文在取回记录里 [C02]。

## 5. 程序和摘要

| 文件 | 摘要 |
|---|---|
| 入口 r4 | [C31] |
| 作业脚本 `code\n1zero_job_02.sh`、启动 `scripts\launch118_n1zero_02.sh` | [C32][C33] |
| 分片清单 `shards\SHARDS.json` | [C34] |
| 逐片核对 `code\check_n1zero.py` | [C35] |
| 验收计划 | [C36] |
| 首次运行前记下的摘要，两份 | [C37][C38] |
| 合计和事实的算法 `tools\summarize_n1zero.py`、`tools\facts_n1zero.py` | [C39][C40] |

## 6. 自己修的

1. 12-13 12:12 第一次启动，空跑不过就停了，没有占卡。原因在我自己的检查：它要求 12-11 的行覆盖正对照的全部 95 窗，而其中 42 窗没有圈外车，本来就没有行 [C41][C42]。改成按窗表算出该有行的窗再比；作业和空跑脚本另存为 `_02`，入口和判据没动，12:14 重新启动 [C43][N01]。
2. 逐片核对没有出过错，没有重做过片 [C05]。

## 7. 118 现在

- `/` 可用 37.4 GB，低于你定的 45 GB 提示线，高于 30 GB 停线 [C44]。零幅产物约占 29.8 GB，没有删任何东西 [C17][N01]。
- CL1147 的 A、B、D 在 04:20 自动接上，两张卡的启动核对都通过 [C45][C46]。
- 它跑完后我交原文读数。再下一项是 C-train 全量，**还在等你按摘要批** [N01]。

```access
READ   | pc  | T5\cl1077_release_dense_n1_zero_candidate_118
READ   | pc  | T5\cl1076_gate_ndp_p2_and_dense_r4_s0_precheck
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\*
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\*
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\*
WRITE  | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /home/thsxw/dense_s0pre118_20261213
READ   | 118 | /home/thsxw/cl1147_118_abd
```

```claims
C01 | sha | T5\cl1077_release_dense_n1_zero_candidate_118\DISPATCH_CL1077_DENSE_N1_ZERO_118_r3.md | de7bf2f2da7af65c9b08fd5a368a5053bd84d0cbbe067412d7e37d6eefc553d6
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1077_fetch_01 | 995b34aee9a1b53c263c63b0a4284fe820b2899c7d8b9c02024c6b8c5fb72f7e
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\S0PRE_COMPARE_01.txt | ce637b31ba0b94f9e36171359ad0878b838716c80c20bba4d407da6af9b6ac4e
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1077_fetch_01 | regex ^2026-12-14T04:18:56\+08:00 JOB_END lanes rc 0 0 shards done 36 of 36 free 37453516800 *$ | exactly 1
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^SHARDS 36 each started, ended, checked once; second attempts 0 run or check exits that are not 0 0$ | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1077_fetch_01 | regex ^CHECK .*mode.: .pc., .windows.: 95, .rows.: 53723, .bitwise_equal.: 53723,  | exactly 1
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | regex ^SEED 20261006 shards 12 of 12 windows 5858 rows 2996460 bitwise_equal_118_S0 2996460 gate_R failing_rows 3348 failing_windows 3 top_differs 0 max_m 5\.4738 card_hours 10\.64$ | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | regex ^SEED 20261007 shards 12 of 12 windows 5858 rows 2996460 bitwise_equal_118_S0 2996460 gate_R failing_rows 8742 failing_windows 7 top_differs 0 max_m 3\.9133 card_hours 10\.73$ | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | regex ^SEED 20261008 shards 12 of 12 windows 5858 rows 2996460 bitwise_equal_118_S0 2996460 gate_R failing_rows 12958 failing_windows 13 top_differs 0 max_m 7\.2251 card_hours 10\.51$ | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^WINDOWS 5858 with N1 draws 3247 without \(nobody outside\) 2611 draws 2996460$ | exactly 1
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^GATE_R 20261006 .* rows expected 3348 .* N1 failing windows 3 rows 3348 .* same windows and rows True$ | exactly 1
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^GATE_R 20261007 .* rows expected 8742 .* N1 failing windows 7 rows 8742 .* same windows and rows True$ | exactly 1
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^GATE_R 20261008 .* rows expected 12958 .* N1 failing windows 13 rows 12958 .* same windows and rows True$ | exactly 1
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^RECEIPTS .* 36 of 36; bytes in all 29752688640$ | exactly 1
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex  negatives that failed as required 108 of 108$ | exactly 1
C19 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^VERSIONS different lines 1 .* numpy 2\.2\.6 torch 2\.11\.0\+cu128 cuda 12\.8 cudnn 91900  | exactly 1
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^CARDS .*RTX 4090 driver 615\.71\.09 | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^PROCESS_TABLE starts with an empty card 36 ends with an empty card 36 running: exactly one process 36$ | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^CARD_HOURS shards 31\.88 shortest 0\.851 longest 0\.939$ | exactly 1
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^SPAN 20261006 first start 2026-12-13T12:20:\d\d\+08:00 last end 2026-12-13T22:59:\d\d\+08:00$ | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^SPAN 20261007 first start 2026-12-13T12:20:\d\d\+08:00 last end 2026-12-13T23:04:\d\d\+08:00$ | exactly 1
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^SPAN 20261008 first start 2026-12-13T22:59:\d\d\+08:00 last end 2026-12-14T04:18:\d\d\+08:00$ | exactly 1
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\SHARD_RESULTS_CL1077.tsv | 386be428460a397088ff564990edc8d6cc1313ae3db7f59a70d7544d34eb7c02
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\code\n1zero_job_02.sh | 644801e6ef97bd3a61e6157cff41f719ff9fa66e4b5f9dfead1aa6246712440f
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\scripts\launch118_n1zero_02.sh | 808cc7456e33bface2bbe1e0dc3487a34e0f6058eb4ff2fbdb9738fa87a12b2e
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\shards\SHARDS.json | bd51dc9e67737369abb52b117e4651ea409620d6bc4e89cbee1e36b67ef409ae
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\code\check_n1zero.py | fb3fd819611187fc0ecf43cd77216016a7e8e7fcc58ba55ebbaba6a7b65d7c3f
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\ACCEPTANCE_PLAN_N1ZERO118.md | 8730c5cd72eefc70d8b06fa0a071342b9018fed9739030f1fa8e517608153fd2
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\PLAN_DIGESTS_N1ZERO_01.txt | aa65a1e1327b97ffc6fe0619be7f47d468232072a93ad395c581d188c91e6da7
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\PLAN_DIGESTS_N1ZERO_02.txt | fb8995f98b6300bc2306666ac5c98c8bf4af069ba5efafdc874628ef1b49aafa
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\tools\summarize_n1zero.py | d49840f22c9cbc3377a22eed007f5c3f6c6ea5712e4a7900f65e7771b3bf682d
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\tools\facts_n1zero.py | f5a9949f80335a9c8c4a0affa88a56aef4713f12858c8fd518239680f18ae77b
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1077_fetch_01 | regex ^2026-12-13T12:12:46\+08:00 JOB_STOP dry run exit 1$ | exactly 1
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\PC_ZERO_WINDOWS_01.txt | regex ^12-11 rows: windows 53 in the list but without rows 42 those are exactly the windows without draws True  | exactly 1
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1077_fetch_01 | regex ^2026-12-13T12:14:17\+08:00 DRYRUN_EXIT 0$ | exactly 1
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_progress_0425 | regex ^37378412544$ | exactly 1
C45 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_progress_0425 | regex ^2026-12-14T04:20:05\+08:00 LANE_START gpu[01]  | exactly 2
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_progress_0425 | regex  START_CHECK_OK (?:densetnt)?(?:ndpnet)?$ | exactly 2
N01 | nocode | 本会话这次的动作、自修说明和状态；如实列出
N02 | nocode | 由上面几行实测推出的判断
```

