# 证据清单 CL1182：零幅续跑和搬来的 8 行，以后还要用到的东西

Tier 2 - 判错的代价：段或行算完才发现缺一样核对它的记录，要重算；恢复途径：不读标签，可重做 [N01]。
Action: none

写于 2026-12-14 13:13，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

| 谁要用 | 证据 | 谁写、什么条件下 | 只在何时拿得到 | 谁来比 | 状态 |
|---|---|---|---|---|---|
| 登记的闸 R：6 个模态最大差、Top-1 [C01] | 每窗一行 | 核验程序从存下的分片重算，段核完时写 `R_WINDOWS.jsonl` [C02] | 段核验时；分片留着就能重算 | 汇总程序，按种子、按主机 [C03] | 由运行保留 |
| 登记的闸 V：逐位相同 [C04] | 重建的正式分片摘要 | 核验程序每窗比一次，不同即不过 [C05] | 同上 | 核验程序 | 由运行保留 |
| 超过 1e-4 m 要查明原因 [C01] | 末批行数；满批对 S0 的最大差 | 核验程序每窗写 [C06] | 同上 | 我，三颗种子齐了以后 | 由运行保留 |
| 哪台机、哪张卡算的 | 每次启动的回执 | 零幅新程序写主机名和卡 [C07]；旧程序的回执没有主机名，核验程序计数 [C08] | 启动时 | 我 | 续跑那一段的第一份回执没有主机名，照现状收 [N01] |
| 那 8 行归谁 | 认领文件原文 | 占行程序写 [C09] | 占行时；之后不改 | 执行方对 80 行做一次齐全且不重的核对 | 由运行保留 |
| 那 8 行是在核过的卡上算的 | 每行开算前的本卡核对回执 | `pos_queue.py` 每行写一份新名 [C10] | 每行开算前 | 我，收货时 | 由运行保留 |
| 让位有没有发生 | 排队日志里的让位行 | `pos_queue.py` [C11] | 运行时，接在 `rows.log` | 执行方 | 由运行保留 |

没有“拿不到”的行 [N01]。

```claims
C01 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "6 个模态全部 60 帧 x、y 的最大绝对差 ≤ 1e-3 m，Top-1 相同"
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\verify_zero_seg.py | 215 | contains "R_WINDOWS.jsonl"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\sum_zero_r2.py | 48 | contains "ZERO_HOST"
C04 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\verify_zero_seg.py | 197 | contains "is not bitwise equal to the formal ledger"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\verify_zero_seg.py | 141 | contains "full_batches_max_six_m"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\zero_share.py | 244 | contains "host=platform.node()"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\verify_zero_seg.py | 221 | contains "start_receipts_without_host"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\reserve_06.py | 50 | contains "f.write"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\pos_queue.py | 118 | contains "HOST_CHECK_"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\pos_queue.py | 37 | contains "PQ_YIELD"
N01 | nocode | 统筹的判断、范围与未读未核事项
```
