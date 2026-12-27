# 证据清单 CL1189：零幅程序换成 v3 以后，闸 R 记数要用到的东西

Tier 2 - 判错的代价：算完才发现分不清 Top-1 是在哪一批变的，要重核；恢复途径：分片都留着，可重算，不读标签 [N01]。
Action: none

写于 2026-12-14 14:15，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

CL1182 证据清单的各行照旧 [C01]。下面是多出来的和改了的：

| 谁要用 | 证据 | 谁写、什么条件下 | 只在何时拿得到 | 谁来比 | 状态 |
|---|---|---|---|---|---|
| 登记的 R：Top-1 不同即失败 [C02] | 每窗的 Top-1 是否相同、满批和末批各变几行 | 核验程序从存下的分片重算，写 `R_WINDOWS.jsonl` [C03] | 段核验时；分片留着就能重算 | 汇总程序；我 | 由运行保留 |
| 记数只用一个口径 | 每窗的“过”：Top-1 相同且不超过 1e-3 m | 核验程序 [C04] | 同上 | 汇总程序 [C05] | 由运行保留 |
| 超过 1e-4 m 要查明原因 [C02] | 满批对 S0 的最大差，逐窗 | 核验程序 [C06] | 同上 | 我，逐段 | 由运行保留 |
| 前两名差多少 | S0 前两名的概率差 | 两个程序都写 [C07] | 同上 | 我，写方案时 | 由运行保留 |
| 末批恰好 128 行的 2 窗 [C09] | 末批行数、两种差 | 同一个文件 | 同上 | 我，逐段 | 由运行保留 |

**不能拿来记数的一份：** 运行时的检查行。它跨了几版程序，第 760 窗是旧版写的，最大差 0.991 mm、Top-1 相同，却标了“不过” [C08]。记数只用核验程序写的那一份 [N01]。

没有“拿不到”的行 [N01]。

```claims
C01 | sha | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\EVIDENCE_CL1182_MTR_WOMD_ZERO_R2_AND_ROWS_241.md | 20425fd91e8784e63534aae2186d900ea6fd70ecaf957d65c65e8d975e128319
C02 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "超过 1e-4 m 须在冻结前查明原因并写进报告。Top-1 不同即失败，即使轨迹都在容差内"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | 216 | contains "R_WINDOWS.jsonl"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | 143 | contains "r["top1_differs"] == 0 and r["max_six_m"] <= 1e-3"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\sum_zero_r2.py | 27 | contains "over = [x for x in rows if not x["pass"]]"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | 141 | contains "full_batches_max_six_m"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\zero_share.py | 95 | contains "s0_gap_first_second"
C08 | output | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\CHECK_CL1189_01.txt | regex differs from the registered criterion: .*760, 0\.0009913444519042969, 0, False | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | regex "n1_last_batches": 3245, .*"windows_with_n1": 3247 | exactly 1
N01 | nocode | 统筹的判断、范围与未读未核事项
```
