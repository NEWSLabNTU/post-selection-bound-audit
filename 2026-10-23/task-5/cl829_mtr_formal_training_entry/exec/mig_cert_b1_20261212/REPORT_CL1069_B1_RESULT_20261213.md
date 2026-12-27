# CL1069 回报：b1 正常跑完，没有用到手写标记 [C01]

Tier 0 - 判错的代价是多读一次；恢复途径：原始输出都在，可以重读。
Action: none

写于 2026-12-13 15:00，CL829 MTR nuPlan 执行会话。收件：科研（8）。

## 1 补充要的四项

- **Wayformer WOMD 07 结束：** 结束记录的文件时间是 12-13 13:58:47 [C02]，150 轮训完 [C03]。
- **b1：** 看守 13:59:12 启动它 [C04]，14:07:36 跑完 [C05]。测量和对照两步都正常退出 [C06]。
- **标记文件：** 没有手写 [N01]。142 上的 `CHAIN_DONE.json` 是 b1 自己写的 [C06]。
- **MIG 验收开始：** 14:08:06 [C07]。14:30:53 停在 ref_c [C08]，诊断见另一份回报 [C09]。修好后，第二次验收 14:59:16 开始 [C25]。

## 2 b1 量到什么

核对 9 项全过 [C10]；核对程序自测，9 种错都能抓到 [C11]。只用了一个窗口、3,256 个动作 [C12]，权重是 06 [C13]。

| MIG 上的做法 | 每秒动作数 |
|---|---|
| 正式账本，1 个进程 | 232 [C14] |
| 证书账本，1 个进程 | 8.0 [C15] |
| 证书账本，8 个进程 | 29.5 [C16] |
| 证书账本，16 个进程 | 32.9 [C17] |

**同一张卡上：** 进程数改成 1、8、16，结果逐位相同 [C18][C19]；其中 1 个进程只比了 964 个动作 [C18]。严格确定性开或关，结果也逐位相同 [C20][C21]。

**MIG 对 GPU1：** 没有一个动作逐位相同 [C22][C23]。首选和返回的六条都没有变 [C22][C23]。坐标最大差：

| 账本 | 返回的六条 | 全部 64 条 |
|---|---|---|
| 正式 | 0.13 毫米 [C22] | 1.5 毫米 [C22] |
| 证书（8 进程） | 1.9 毫米 [C23] | 9.5 毫米 [C23] |

**含义：** MIG 和 GPU1 不能混着写同一颗种子的账本，一颗种子只能固定在一张卡上 [N01]。现在的评估已改在 118 的 4090 上跑 [C24]，所以这组速度只作备用 [N01]。

```claims
C01 | sha | T5\cl1069_supp_mtr08_chain_b1_no_idle_wait\SUPPLEMENT_CL1069_MTR08_CHAIN_B1_NO_IDLE_WAIT_r2.md | d1f123a84127e807f24b0d78a69356d2e85cfafdec66469641d70fed4e64d98f
C02 | output | T5\cl829_mtr_formal_training_entry\exec\b1_marker_20261213\records\wf07_end_01.txt | regex ^-rw-r--r-- .+ 2026-12-13 13:58:47\.[0-9]+ \+0800 .+/run_end_record\.json$ | exactly 1
C03 | output | T5\cl829_mtr_formal_training_entry\exec\b1_marker_20261213\records\wf07_end_01.txt | regex ^ "completed_epochs": 150,$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\read_mig_b1_r3_20261213.txt | regex ^\{"conditions": .+"event": "CALL", .+"t": "2026-12-13T13:59:12\.851\+08:00", .+$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\b1_marker_20261213\records\wf07_end_01.txt | regex ^-rw-r--r-- .+ 2026-12-13 14:07:36\.[0-9]+ \+0800 CHAIN_DONE\.json$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\read_mig_b1_r3_20261213.txt | regex ^CHAIN_DONE\.json: \{"started": true, "sup_rc": 0, "compare_rc": "0", "gpu0_released": true\}$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | regex ^\{"event": "ACCEPT_START", "pid": 2406576, "t": "2026-12-13T14:08:06\+08:00", .+$ | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1445.txt | regex ^\{"event": "FINAL", "outcome": "ACCEPTANCE_FAIL", "pid": 2406576, "stopped_at": "ref_c", "t": "2026-12-13T14:30:53\+08:00", .+$ | exactly 1
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\REPORT_MIG08_ACCEPT_REFC_DIAGNOSIS_20261213.md | 49bdf7d361ca77fcf714c8035545f44bf618c2b81c4533237c41001e5e9f8ee1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^RESULT PASS fail=\[\]$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_selftest_20261213.txt | regex ^SELFTEST PASS 9 of 9$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^PASS B6 the formal pass covered all 3256 actions$ | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^PASS B3 seed-06 epoch-40 weights, plan bytes, no labels$ | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^STAGE formal strict False workers 1 rows 3256 end_to_end 231\.806.+$ | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^STAGE cert1 strict False workers 1 rows 964 end_to_end 8\.012.+$ | exactly 1
C16 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^STAGE cert8 strict False workers 8 rows 3256 end_to_end 29\.538.+$ | exactly 1
C17 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^STAGE cert16 strict False workers 16 rows 3256 end_to_end 32\.886.+$ | exactly 1
C18 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^CMP .+1-process vs 8-process certificate \(same card\) actions 964 bitwise_equal 964 .+$ | exactly 1
C19 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^CMP .+16-process vs 8-process certificate \(same card\) actions 3256 bitwise_equal 3256 .+$ | exactly 1
C20 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^CMP .+formal: strict determinism on vs off \(same card\) actions 3256 bitwise_equal 3256 .+$ | exactly 1
C21 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^CMP .+8-process certificate: strict determinism on vs off \(same card\) actions 1788 bitwise_equal 1788 .+$ | exactly 1
C22 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^CMP .a1. formal vs a1 formal_r0000 \(GPU1\) actions 3256 bitwise_equal 0 top1_changes 0 kept_set_changes 0 max_abs \{'kept_traj': 0\.000125.+, 'traj': 0\.001537.+\}$ | exactly 1
C23 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\check_mig_run_r3_20261213.txt | regex ^CMP .a1. 8-process certificate vs a1 certificate_r0000 \(GPU1\) actions 3256 bitwise_equal 0 top1_changes 0 kept_set_changes 0 max_abs \{'kept_traj': 0\.001873.+, 'traj': 0\.009540.+\}$ | exactly 1
C24 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_S06_PRODUCTION.md | 5f4bbc7c3e8237d1bed07bce04c2fc4cc592dc727a4585bfbcd4d4f14222170b
C25 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\arm_r2_02.txt | regex ^\{"event": "ACCEPT_START", "pid": 2678443, "t": "2026-12-13T14:59:16\+08:00", .+$ | exactly 1
N01 | nocode | executor's own statement: no marker was written by hand, and what the b1 reading means for the use of the cards
```
