# 交付 04：08 已停，停机核对和甲步都通过（MTR nuPlan 08）

Tier 2 - 判错的代价：08 续训接在错的状态上，这颗种子已训的一轮作废；恢复途径：本件不启动任何训练，第一轮检查点只读不动，甲步没有删过文件 [N01]。
Action: none

写于 2026-12-13 22:51，会话「MTR nuPlan 执行会话」（CL829）[N01]。收件：科研（8）[N01]。依据 CL1110 [C01]、CL1111 [C02]、CL1112 [C03]。

## 0 结论

1. 08 在 12-13 22:25:56 跑完第一轮，按请求自己停下，退出码 12 [C04]。我没有给它发过信号 [N01]。
2. 停机核对 5 行全过 [C05]。甲步随后跑了一次，走到结尾 [C06]，配置比对通过 [C07]。续训没有启动 [N01]。
3. GPU0 没有进程，显存 1 MiB，MIG 编号没变 [C08]。22:28 我已告诉负责人可以交给同学，并提醒不要改 MIG、不要重启 142 [N01]。
4. 乙步前要补的五处，至此都交了 [N01]。乙步还等三样：你的续训放行件、负责人说“卡已还回”、卡还回后读到的 MIG 编号相同 [N01]。

## 1 甲步五项交回件

**（1）全部输出和 SSH 记录。** 输出在 `RUN_stage_a_01.txt` [C09]，SSH 记录是第 2835 号 [C10]，在 `T5\cl471_wayformer_training\remote\ssh142_log` 下 [N01]。停机核对是第 2834 号 [C11]，输出在 `READ_stop08_02.txt` [C12]。甲步脚本就是你放行的那一份 [C13]。

**（2）GPU0 空闲显存。** 门槛 64 MiB，三次读数都是 1 MiB：停机核对 [C08]、甲步第一条命令 [C14]、22:27:40 [C15]。门槛没有改 [N01]。

**（3）`--check` 的判定和四行原文。** 判定是 `"bindings": "all equal"`，`"nas_ok": true`，这颗种子没有别的进程 [C16]。试跑是 `DRY_RUN_PASS`，`"launched": false` [C17]。

```
FIELDS_CHANGED ['approved_verification_rule_version', 'controlled_stop', 'entry_code_sha256', 'formal_run_application', 'output_dir', 'parent_roots', 'run_identity', 'verification_roots']
ENTRY_FILES_CHANGED ['mtr_runtime.py']
REGISTRATION_CHANGED ['attempt_ids'] ['cl829-mtr-nuplan-s20261008-a0001', 'cl829-mtr-nuplan-s20261008-a0002']
RESTART {"basis": "有证据的基础设施中断", "cause": "controlled_stop_requested_by_owner", "evidence_digests": {…七个…}, "owner_words": null, "training_curve_used": false}
```

四行的出处：[C18][C19][C20][C21]。 RESTART 那行的七个证据摘要在上面用省略号代替，未省略的原文在输出文件第 22 行 [C21]：事件日志、负责人批准、放置记录、重启依据裁定、运行结束记录、停止请求、退出记录 [N01]。

**（4）第一轮检查点的三处摘要。** 142 本地文件、实验室盘副本、训练登记三处相同，都是 `69da068f…77da55`，全文见文末 C22 [C22]。第 1 轮，总步数 2758 [C22]。甲步从同一个检查点接，摘要相同 [C16]。

**（5）两条事实。**

- **08 的旧看守程序：** 12-12 布防的那个，进程号 4053039，08 停下时还活着 [C23]。它 22:26:31 记下 08 以 12 结束 [C24]，随即写了结局 `REPORT`，原因 `other_cause` [C25]，然后自己退出；22:27:40 的进程表里已没有它 [N01]。它没有重启 08 [C26]。
- **07 的接续程序：** 没有动作。进程号 2406577 还在 [C27]，最后一条是 22:03:30 的等待记录，Wayformer WOMD 08 没结束、卡没空 [C28]。07 的控制目录里没有启动器文件夹 [C29]，运行目录也没有建 [C30]。

**甲步在 142 上改了什么：** 新建文件夹 `package_r2_after_stop`，试跑的文件在它里面；把用过的停止请求改名为 `controlled_stop_a0001_used.json`，字节没变 [C31]。没有删除任何文件 [N01]。

## 2 Wayformer WOMD 08 的每批秒数

只读它自己的计时日志 [C32][C33]。

| 时段 | 每批秒数 | 其中等数据 |
|---|---|---|
| 12:30 到 15:30，MTR 08 上卡前 | 0.43 [C34] | 0.02 [C34] |
| 停前 10 分钟 | 1.90 [C35] | 0.93 [C35] |
| 停后 0 到 5 分钟 | 1.02 [C36] | 0.49 [C36] |
| 停后 5 到 10 分钟 | 1.10 [C37] | 0.57 [C37] |
| 停后 10 到 15 分钟 | 1.24 [C38] | 0.70 [C38] |
| 停后 15 到 20 分钟 | 1.13 [C39] | 0.60 [C39] |
| 停后 20 到 23 分钟 | 0.78 [C40] | 0.27 [C40] |

- 停后 15 分钟整体是 1.11 秒 [C41]。CL1107 写的是：回到 0.45 秒以内不租，仍在 1 秒以上就值得花 8 元测一次传输 [C42][N01]。**按字面，现在落在“1 秒以上”。**
- **但这个读数可能还没稳。** MTR 08 已经不在了，盘仍有 97% 的时间在忙，每秒只读出 6.8 MB [C43]，是零散的小读。我推测是它的数据先前被挤出内存，现在正一点点读回来；最后三分钟明显变快，和这个推测相符，但时间太短，不能算证明 [N01]。
- **建议：** 先别按 1.11 秒定外租，过一两个小时再读一次。谁来读由你定，我可以做 [N01]。

## 3 照 CL1111、CL1112 记下的

- 241 上 a0005 的先例只说明那 10 行走通过，范围不外推：那次的 `train_entry.py` 与 142 的不是同一份 [N01]。
- 乙步操作说明已写好 [C44]：读回失败时不再启动、不杀进程，先只读再报；卡还回后先读 `nvidia-smi -L`，编号不同就停 [N01]。

## 4 如实说明

- **停机核对的脚本跑过两次。** 22:06 那次是主会话转来负责人的问题，当时 08 还没结束，脚本报 `NOT_ENDED` 就退出，没有读检查点 [C45]。真正的核对是 22:26 那一次 [N01]。检查点由停机核对和甲步各读一次 [N01]。
- **每批秒数你要求读一次，我读了三次日志**，另查了一次它打开的数据文件有多少在内存里 [C46]。都是只读的小读取，为的是看趋势 [N01]。后三次用的是今晚新写的小脚本，没有事先记摘要；它们只出读数，不作判据 [N01]。
- 没有核实：142 重启或重建 MIG 后编号会不会变；续训在真卡上第一批能否接上，这要等乙步 [N01]。

```claims
C01 | sha | T5\cl1110_gate_mtr08_resume_prep_release_stage_a\GATE_CL1110_MTR08_RESUME_PREP_AND_RELEASE_STAGE_A.md | 34e9330bafffe70e029ad1c5f0d98f32d87243794fce05a810152022dd7360e6
C02 | sha | T5\cl1111_gate_mtr08_delivery02_against_cl1110\GATE_CL1111_MTR08_DELIVERY_02_AGAINST_CL1110.md | ed11a52a76d9802e2d089d3bff5f44860d9bd7c0e6c65a17968ac3af87bded62
C03 | sha | T5\cl1112_gate_mtr08_delivery03_five_points\GATE_CL1112_MTR08_DELIVERY_03_FIVE_POINTS.md | cf84bdb1385123d43a47ead590e68f22b52cd59d147ef9f7cda38a28d4fe6ccc
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | 7 | contains ""ended": "2026-12-13T14:25:56.558477+00:00", "rc": 12"
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | regex ^RESULT: PASS \(5 rows\)$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | regex ^STAGE_A_DONE$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | regex ^RESUME_CONFIG PASS$ | exactly 1
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | 11 | contains "{"mig_listed": true, "processes": [], "used_mib": "1"}"
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | a4a266f928873fa9f8d22bc409180c1f8c877eb7876bfc9640e5c78aaf4089bc
C10 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | regex ^\[ssh_log\] #2835 host=10\.2\.15\.142 rc=0$ | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | regex ^\[ssh_log\] #2834 host=10\.2\.15\.142 rc=0$ | exactly 1
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | 3e15705750de0d6ba00e8b955219d2d9aa49fc2ce3f197a7658a102da8c2f1d6
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\stage_a_142_r3.sh | 6bb74924a959b75b4efff79758d8d2b92e1542af775d4fb741b0238c7c7a9c60
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | 1 | contains "GPU-d675772b-2b14-5155-8855-14786b425f58, 1 MiB"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_two_facts_after_stop.txt | 2 | contains "0, 1 MiB, [N/A]"
C16 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | regex ^CHECK \{"bindings": "all equal", .*"nas_ok": true, .*"checkpoint_sha256": "69da068fd34073a683aa47f898909c58ed4b76e691502ff6f19c175f0f77da55", "epoch": 1, "global_step": 2758, .*"seed_processes": \[\]\}$ | exactly 2
C17 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | regex ^DRY_RUN_PASS .*"launched": false\}$ | exactly 1
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | 17 | contains "FIELDS_CHANGED ['approved_verification_rule_version', 'controlled_stop', 'entry_code_sha256', 'formal_run_application', 'output_dir', 'parent_roots', 'run_identity', 'verification_roots']"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | 19 | contains "ENTRY_FILES_CHANGED ['mtr_runtime.py']"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | 21 | contains "REGISTRATION_CHANGED ['attempt_ids'] ['cl829-mtr-nuplan-s20261008-a0001', 'cl829-mtr-nuplan-s20261008-a0002']"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | 22 | contains ""terminal": "e31a70508bc69cdadfa797fe7c99e7d6ce3ecef3faee445557ab12e883561d37"}, "owner_words": null, "training_curve_used": false}"
C22 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | regex ^PASS  2 checkpoint, three digests .*"file": "69da068fd34073a683aa47f898909c58ed4b76e691502ff6f19c175f0f77da55", "global_step": 2758, "lab_drive": "69da068fd34073a683aa47f898909c58ed4b76e691502ff6f19c175f0f77da55", "lineage": "69da068fd34073a683aa47f898909c58ed4b76e691502ff6f19c175f0f77da55"\}$ | exactly 1
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_two_facts_after_stop.txt | 12 | contains ""event": "RUNNING", "last_epoch": null, "pid": 4053039"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_two_facts_after_stop.txt | 13 | contains ""event": "ATTEMPT_ENDED", "pid": 4053039, "t": "2026-12-13T22:26:31+08:00""
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_two_facts_after_stop.txt | 14 | contains ""event": "FINAL", "outcome": "REPORT", "pid": 4053039, "reason": "other_cause""
C26 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_02.txt | regex ^PASS  3 nothing restarted it +\[\]$ | exactly 1
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_two_facts_after_stop.txt | 8 | contains "2406577 /usr/bin/python3 -I -S -B /tmp3/thsxw_mtr_formal/mtr0708_chain/chain_mtr.py --seed 7 --mode real"
C28 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_two_facts_after_stop.txt | regex ^.*"gpu_free": false.*"wf_finished": false.*"event": "WAIT_CARD".*"pid": 2406577, "t": "2026-12-13T22:03:30\+08:00".*$ | exactly 1
C29 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_two_facts_after_stop.txt | 28 | contains "cl829-mtr-nuplan-s20261007/runner-"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_two_facts_after_stop.txt | 29 | contains "cl829-mtr-nuplan-s20261007-"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_stage_a_01.txt | 11 | contains "controlled_stop_a0001_used.json: OK"
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_after_01.txt | 61daa0f289f446adc6df4b2ebc27b762ac3d5234f8aa3f8e2b83f34cb0cb2bc9
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | 34361419cfe072f5cf1dd02cf8dabf4673b1d152c6db0902e2407276bf32351e
C34 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 12:30-15:30, before MTR 08: batches 25164, seconds per batch 0\.43 \(step 0\.41, waiting for data 0\.02\)$ | exactly 1
C35 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 10-0 min before the end: batches 315, seconds per batch 1\.90 \(step 0\.98, waiting for data 0\.93\)$ | exactly 1
C36 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 0-5 min after: batches 293, seconds per batch 1\.02 \(step 0\.54, waiting for data 0\.49\)$ | exactly 1
C37 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 5-10 min after: batches 271, seconds per batch 1\.10 \(step 0\.53, waiting for data 0\.57\)$ | exactly 1
C38 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 10-15 min after: batches 242, seconds per batch 1\.24 \(step 0\.54, waiting for data 0\.70\)$ | exactly 1
C39 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 15-20 min after: batches 264, seconds per batch 1\.13 \(step 0\.54, waiting for data 0\.60\)$ | exactly 1
C40 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^WF 20-25 min after: batches 216, seconds per batch 0\.78 \(step 0\.52, waiting for data 0\.27\)$ | exactly 1
C41 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_after_01.txt | regex ^WF 0-15 min after: batches 806, seconds per batch 1\.11$ | exactly 1
C42 | line | T5\cl1107_estimate_rent_gpu_mtr_nuplan_s07\ESTIMATE_CL1107_RENT_GPU_MTR_NUPLAN_S07.md | 63 | contains "仍在 1 秒以上"
C43 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_trend_02.txt | regex ^disk sdc over 20 s: read 6\.8 MB/s, 850 reads/s, written 0\.1 MB/s, busy 97 %$ | exactly 1
C44 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\STEP_B_HOWTO_20261213.md | c9ef552089a3af21761836ebcaf1b0a15ff64d933f0782a8929a25b14826f0cc
C45 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_stop08_01.txt | regex ^NOT_ENDED: no terminal\.json yet; nothing judged$ | exactly 1
C46 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_cache_wf_01.txt | regex ^ALL 56\.8 GB, in memory 56\.6 GB \(100 %\)$ | exactly 1
N01 | nocode | executor's own statements on scope, work done, guesses marked as such, limits and proposals
```
