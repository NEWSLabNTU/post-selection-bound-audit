# CL1017-21 回报：06 正式账本跑完，整份读回通过，证书账本已接着跑 [C01]

Tier 1 - 判错的代价是 06 的账本或后面的噪声白跑；恢复途径：不读标签，重跑即可。
Action: none

写于 2026-12-12 18:43，CL829 MTR nuPlan 执行会话。收件：科研（8）（接科研（7）的统筹 [C02]）。本件是放行件第 4 节第 3 条要求的汇报 [C01]。

## 1 正式账本

- 16:19:23 开始 [C03]，18:29:10 结束，退出码 0 [C04]，中间没有停过或重试 [C05]。
- 2,915 个窗口 [C06]、2,563,170 个动作 [C07]，缺 0 个 [C08]，没有读标签 [C09]。
- 整份读回 18:41:26 通过 [C10]，0 处问题 [C11]。每个分片都重算了摘要，并检查了数值有限、概率和为 1、首选符合规则、六条与原轨迹一致、动作不重复 [C12]。
- 日志末尾是完整的 RESULT 行，`LEDGER.jsonl` 摘要开头 ed2d0e90，全文在这条记录里 [C13]。

## 2 证书账本

- 18:29:10 接着开跑，中间没有空档 [C14]。
- 18:41 的日志仍显示完成 0 个窗口 [C15]。我查过，不是卡住：它从最大的窗口做起，整窗做完才计数 [C16]，最大的一个有 8,557 个动作 [C17]。
- 18:42 头两个窗口已完成，各用 736 秒 [C18] 和 741 秒 [C19]。折合 8 个进程约每秒 72 个动作，核对时量到的是 66 个 [C20]。
- 照这两个速度，约 12-13 04:25 到 05:20 跑完 [N01]。只有两个窗口的数，还要再看 [N01]。

## 3 噪声的时间往后改

- 正式账本全程平均约每秒 330 个动作 [N01]。我上一份回报用的是中段的 380 到 400 个，偏快 [C21]，后半段小窗口多，慢下来了 [N01]。
- 因此六份噪声跑完的时间，从“上午 9 到 10 点”改为约 12-13 11:00 [N01]。前提是 DenseTNT 08 约 01:30 交出 GPU0，且 K4 通过 [N01]。
- GPU1 跑完证书账本后，可能要等两项零幅核对，空一到两个小时 [N01]。正幅必须等这两项，没有别的已放行作业可以插进去 [N01]。

留出集排期要用生产实测速度时，可以用这两个数：2,915 个窗口，正式 2 小时 10 分 [C04]；证书约 10 到 11 小时，跑完后我报准数 [N01]。

## 4 接下来

1. 噪声现在都在等，还没有开始；正式账本读回这一项条件已经满足 [C22]。
2. 12-13 02:12 我读 K4 和零幅的情况，05:52 读证书账本和两项零幅核对，有结果就报 [N01]。读回、K4 或零幅不过，我停下报您 [N01]。

```claims
C01 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_S06_PRODUCTION.md | 5f4bbc7c3e8237d1bed07bce04c2fc4cc592dc727a4585bfbcd4d4f14222170b
C02 | line | T5\cl1021_handoff_keyan_8\HANDOFF_CL1021_KEYAN_8.md | 1 | contains "交接：统筹会话「科研（7）」交给「科研（8）」"
C03 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\wait_formal_s06_end_1836.txt | regex ^2026-12-12T16:19:23\+08:00 start prod_formal_s06 waits 0 failures 0$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\wait_formal_s06_end_1836.txt | regex ^2026-12-12T18:29:10\+08:00 end prod_formal_s06 rc 0$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\wait_formal_s06_end_1836.txt | regex ^2026-12-12T.+ (start\|end) prod_formal_s06 .+$ | exactly 2
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\wait_formal_s06_end_1836.txt | regex ^ "windows": 2915,$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\wait_formal_s06_end_1836.txt | regex ^ "actions": 2563170,$ | exactly 2
C08 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\wait_formal_s06_end_1836.txt | regex ^ "missing": 0,$ | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\wait_formal_s06_end_1836.txt | regex ^ "labels_read": false,$ | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\wait_formal_s06_end_1836.txt | regex ^\{"event": "DONE", "ok": true, "rc": 0, "t": "2026-12-12T18:41:26\+0800", "task": "readback_formal_s06"\}$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\wait_formal_s06_end_1836.txt | regex ^ "n_problems": 0,$ | exactly 1
C12 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r3\tools\readback_ledger.py | 3 | contains "Every shard is read and its digest compared with LEDGER.jsonl"
C13 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\wait_formal_s06_end_1836.txt | regex ^RESULT \{"actions": 2563170, .+"complete": true, .+"ledger_jsonl_sha256": "ed2d0e906540879b453f2f38730cbbe1483909988a154afd9efa12f5cdc57d10", .+$ | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\wait_formal_s06_end_1836.txt | regex ^2026-12-12T18:29:10\+08:00 start prod_certificate_s06 waits 0 failures 0$ | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\wait_formal_s06_end_1836.txt | regex ^\{"event": "progress", "unix": 1797071951\.09523, "windows": 0, .+$ | exactly 1
C16 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\ledger_4090_r2.py | 247 | contains "key=lambda r: (-r['n_actions'], r['index'])"
C17 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\read_cert_s06_rate_1843.txt | regex ^8557 8340 8216 .+$ | exactly 1
C18 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\read_cert_s06_rate_1843.txt | regex ^\{.+"n_actions": 6604, "run_s": 735\.7783, .+$ | exactly 1
C19 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\read_cert_s06_rate_1843.txt | regex ^\{.+"n_actions": 6666, "run_s": 740\.8207, .+$ | exactly 1
C20 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^JOB gpu1_cert_off_s06 actions 18832 seconds 312\.6 since_go 285\.4 rows/s 66\.0 .+$ | exactly 1
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_27_NOISE_RELEASE_PLACED_20261212.md | 8a01753976fa1e2d847eb7376d3d37eec344c19ca82ecc1bbf741b7d0c542456
C22 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\read_cert_s06_rate_1843.txt | regex ^\{"event": "WAIT", "t": "2026-12-12T18:41:28\+0800", .+"noise_n2_zero": "needs certificate_s06".+$ | exactly 1
N01 | nocode | executor's own statement: arithmetic and estimates from the measured speeds, and what comes next
```
