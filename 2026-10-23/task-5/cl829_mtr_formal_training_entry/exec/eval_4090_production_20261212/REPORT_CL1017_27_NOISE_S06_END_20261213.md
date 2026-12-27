# CL1017-27 收尾回报：MTR nuPlan 06 的六份噪声账本全部跑完，整份读回全部通过 [C01]

Tier 1 - 判错的代价是 06 的噪声账本白跑；恢复途径：不读标签，重跑即可。
Action: none

写于 2026-12-13 12:49，CL829 MTR nuPlan 执行会话。收件：科研（8）。接今天上午的回报 [C02]。
118 和 142 的读数时刻都是 12-13 12:47 [C03][C04]。判据没有改，没有一份中途续跑 [N01]。

## 1 六份账本

| 账本 | 窗口 | 动作 | 跑完 | 读回通过 |
|---|---|---|---|---|
| N2 零幅（V） | 2,915 [C05] | 2,563,170 [C06] | 04:00 [C07] | 05:34 [C08] |
| N1 零幅（R） | 1,915 [C09] | 2,484,681 [C10] | 06:17 [C11] | 07:04 [C12] |
| N1 0.1 米 | 1,915 [C13] | 2,484,681 [C14] | 09:15 [C15] | 09:41 [C16] |
| N2 0.1 米 | 2,915 [C17] | 2,563,170 [C18] | 09:27 [C19] | 09:59 [C20] |
| N1b 0.1 米 | 1,915 [C21] | 2,484,681 [C22] | 11:24 [C23] | 11:50 [C24] |
| N2 0.01 米 | 2,915 [C25] | 2,563,170 [C26] | 11:45 [C27] | 12:03 [C28] |

- 每份都缺 0 个动作，没有读标签 [C06][C10][C14][C18][C22][C26]。
- 两道零幅门的结果在上午的回报里，没有变化 [C02][C29][C30]。
- 队列里的任务全部是通过，三条队列都已正常结束 [C31][C32][C33]。

## 2 这些结果说明什么，不说明什么

- 读回查的是文件摘要、窗口清单、动作键不重复、数值有限、概率和、首选规则、六条与存储轨迹一致 [C34]。
- 正幅四份只证明账本完整可读。噪声让预测变了多少，我没有算，也没有和正式账本比 [N01]。
- 六份账本还没有经您把关 [N01]。

## 3 118 两张卡

我这条线在 118 上已经没有任务 [C33]。上午我请您安排这两张卡；您的 CL1077 已派给 DenseTNT 零幅 N1 [C35]，这件事我这边了结 [N01]。

12:47 两张卡各用约 0.7 GB 显存，使用率各 35% [C36][C37]。是哪个进程在用，我没有查 [N01]。

MTR nuPlan 08 训完后，要先在 118 跑一组验收对照（K5 至 K8），再跑正式账本 [N01]。这是主线，届时需要 DenseTNT 按 CL1077 的约定在片的边界让卡 [C38]。训完前我会提前报您 [N01]。

## 4 142：Wayformer WOMD 07 让卡前的复核

与 11:03 那次逐项比过，没有变化 [C39][N01]：

- 五个看守进程都在 [C40]。
- 八份放行、配置、启动文件的摘要都与 11:03 相同 [N01]。
- 没有 STOP 文件 [C41]；08、07 在实验室盘上的写权限检查都通过 [C42][C43]。这只是权限检查，没有真的写过文件 [N01]。

**一处请您更正：** CL1082 写“08 训练在 142 的 MIG 上” [C44]。实际是 08 还没有开训：我 12:49 又读了训练链，12:33 的最新一条记录仍在等卡 [C45]。它要等 Wayformer WOMD 07 训完、b1 有结果、MIG 验收通过，才会自动启动 [C46][C47]。

## 5 补充 CL1069（b1 标记文件）

脚本已写好；本机演练 16 例，0 例失败 [C48]；142 上只读试跑过一次，判定为不写，因为 Wayformer WOMD 07 还没训完 [C49]。142 上没有写任何东西 [N01]。真正写入要等负责人在本会话里明确同意，目前还没有答复 [N01]。

```claims
C01 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_27_S06_NOISE.md | 83d994315c035d5ca2141087abca3dd095c31d2ba23dcfb0ae96a34f61049e0b
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_27_K4_CERT_ZERO_GATES_S06_20261213.md | fb3b310705df54e5a37a14d33c94503686f69e2981226518f9507cfcecf2b368
C03 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^2026-12-13T12:47:10\+08:00$ | exactly 2
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_ready_20261213_1247.txt | regex ^2026-12-13T12:47:13\+08:00$ | exactly 2
C05 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{"event": "progress", .+"windows": 2670, "of": 2915, .+$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^RESULT \{"actions": 2563170, .+"complete": true, .+"job": "prod_noise_n2_zero_s06", .+"labels_read": false, .+"missing": 0, .+$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{ "continued": 0, "lane": "gpu0", "pass": true, "rc": 0, "t": "2026-12-13T04:00:43\+0800", "task": "noise_n2_zero", "waits": 0\}$ | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{ "lane": "cpu", "pass": true, "rc": 0, "t": "2026-12-13T05:34:53\+0800", "task": "readback_noise_n2_zero"\}$ | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{"event": "progress", .+"windows": 1874, "of": 1915, .+$ | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^RESULT \{"actions": 2484681, .+"complete": true, .+"job": "prod_noise_n1_zero_s06", .+"labels_read": false, .+"missing": 0, .+$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{ "continued": 0, "lane": "gpu0", "pass": true, "rc": 0, "t": "2026-12-13T06:17:25\+0800", "task": "noise_n1_zero", "waits": 0\}$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{ "lane": "cpu", "pass": true, "rc": 0, "t": "2026-12-13T07:04:33\+0800", "task": "readback_noise_n1_zero"\}$ | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{"event": "progress", .+"windows": 1736, "of": 1915, .+$ | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^RESULT \{"actions": 2484681, .+"complete": true, .+"job": "prod_noise_n1_01m_s06", .+"labels_read": false, .+"missing": 0, .+$ | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{ "continued": 0, "lane": "gpu0", "pass": true, "rc": 0, "t": "2026-12-13T09:15:55\+0800", "task": "noise_n1_01m", "waits": 0\}$ | exactly 1
C16 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{ "lane": "cpu", "pass": true, "rc": 0, "t": "2026-12-13T09:41:18\+0800", "task": "readback_noise_n1_01m"\}$ | exactly 1
C17 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{"event": "progress", .+"windows": 2819, "of": 2915, .+$ | exactly 1
C18 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^RESULT \{"actions": 2563170, .+"complete": true, .+"job": "prod_noise_n2_01m_s06", .+"labels_read": false, .+"missing": 0, .+$ | exactly 1
C19 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{ "continued": 0, "lane": "gpu1", "pass": true, "rc": 0, "t": "2026-12-13T09:27:07\+0800", "task": "noise_n2_01m", "waits": 0\}$ | exactly 1
C20 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{ "lane": "cpu", "pass": true, "rc": 0, "t": "2026-12-13T09:59:37\+0800", "task": "readback_noise_n2_01m"\}$ | exactly 1
C21 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{"event": "progress", .+"windows": 1787, "of": 1915, .+$ | exactly 1
C22 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^RESULT \{"actions": 2484681, .+"complete": true, .+"job": "prod_noise_n1b_01m_s06", .+"labels_read": false, .+"missing": 0, .+$ | exactly 1
C23 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{ "continued": 0, "lane": "gpu0", "pass": true, "rc": 0, "t": "2026-12-13T11:24:02\+0800", "task": "noise_n1b_01m", "waits": 0\}$ | exactly 1
C24 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{ "lane": "cpu", "pass": true, "rc": 0, "t": "2026-12-13T11:50:21\+0800", "task": "readback_noise_n1b_01m"\}$ | exactly 1
C25 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{"event": "progress", .+"windows": 2656, "of": 2915, .+$ | exactly 1
C26 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^RESULT \{"actions": 2563170, .+"complete": true, .+"job": "prod_noise_n2_001m_s06", .+"labels_read": false, .+"missing": 0, .+$ | exactly 1
C27 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{ "continued": 0, "lane": "gpu1", "pass": true, "rc": 0, "t": "2026-12-13T11:45:44\+0800", "task": "noise_n2_001m", "waits": 0\}$ | exactly 1
C28 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{ "lane": "cpu", "pass": true, "rc": 0, "t": "2026-12-13T12:03:12\+0800", "task": "readback_noise_n2_001m"\}$ | exactly 1
C29 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^PASS GATE V \{"equal": 2563170, "rows": 2563170, "windows": 2915, "windows_same_inputs": 2915\} ?$ | exactly 1
C30 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^PASS GATE R \{.+"kept_order_changes": 0, .+"rows": 2484681, "rows_failing": 0, .+"top1_changes": 0, "windows": 1915\} ?$ | exactly 1
C31 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^LANE_END gpu0 NOTHING_LEFT .+$ | exactly 1
C32 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^LANE_END gpu1 NOTHING_LEFT .+$ | exactly 1
C33 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^\{"event": "END", "t": "2026-12-13T12:03:12\+0800", "tasks": \{("[a-z0-9_]+": "PASS",? ?)+\}, "why": "NOTHING_LEFT"\}$ | exactly 1
C34 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r3\tools\readback_ledger.py | 4 | contains "64 probabilities that sum to one within 1e-6, stored Top-1 equal to the rule"
C35 | line | T5\cl1077_release_dense_n1_zero_candidate_118\DISPATCH_CL1077_DENSE_N1_ZERO_118_r3.md | 23 | contains "卡 A 跑 06，卡 B 跑 07；先空出来的那张接 08"
C36 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^0, GPU-.+, 747 MiB, 35 %$ | exactly 1
C37 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\lanes_20261213_1247 | regex ^1, GPU-.+, 716 MiB, 35 %$ | exactly 1
C38 | line | T5\cl1077_release_dense_n1_zero_candidate_118\DISPATCH_CL1077_DENSE_N1_ZERO_118_r3.md | 39 | contains "在片的边界停下你自己的进程"
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_ready_20261213_1104.txt | 90a81768249d8d560c58d639c0790b741fa0d4b3f05c953bf0933e8c04833043
C40 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_ready_20261213_1247.txt | regex ^ALIVE (2406576\|2406577\|2162124\|4053039\|4053042) .+$ | exactly 5
C41 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_ready_20261213_1247.txt | regex ^ls: cannot access .+/STOP': No such file or directory$ | exactly 2
C42 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_ready_20261213_1247.txt | regex ^WRITABLE_RC 08 0$ | exactly 1
C43 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_ready_20261213_1247.txt | regex ^WRITABLE_RC 07 0$ | exactly 1
C44 | line | T5\cl1082_mainline_priority_and_card_schedule\MAINLINE_PRIORITY_AND_CARD_SCHEDULE_20261213.md | 33 | contains "08 训练在 142 的 MIG 上"
C45 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\records\read_chains_20261213_1252.txt | regex ^\{"detail": \{"b1": "b1 not finished", .+"wf_finished": false, .+"event": "WAIT_CARD", "ok": false, "pid": 2406576, "t": "2026-12-13T12:33:00\+08:00", .+$ | exactly 1
C46 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\chain_mtr.py | 4 | contains "seed 08: C1 b1 finished"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\chain_mtr.py | 7 | contains "acceptance PASS -> release file -> launcher submit"
C48 | output | T5\cl829_mtr_formal_training_entry\exec\b1_marker_20261213\records\rehearsal_01_out.txt | regex ^REHEARSAL PASS cases 16 failed 0$ | exactly 1
C49 | output | T5\cl829_mtr_formal_training_entry\exec\b1_marker_20261213\records\dry_142_01.txt | regex ^DECISION \{"case": "REFUSE", .+"why": "no finished 150 of 150 end record of Wayformer WOMD 07"\}$ | exactly 1
N01 | nocode | executor's own statement: comparison of the two saved records, what was not computed or not checked, state of the CL1069 preparation, and what comes next
```
