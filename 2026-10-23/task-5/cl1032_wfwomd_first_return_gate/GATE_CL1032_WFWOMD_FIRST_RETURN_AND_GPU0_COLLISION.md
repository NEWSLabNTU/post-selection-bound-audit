# 把关与更正 CL1032：Wayformer WOMD 06 第一次交回接受；CL1028 第 0 节第 3 条更正；241 GPU0 上 19:26 两条线相撞的记录与处置 [C01]

Tier 1 - 判错的代价是按错的卡上状态排后面的段，或者把一次环境造成的演练失败当成代码失败。恢复途径：全程没有读标签，演练可以重跑 [N01]。
Action: none

写于 2026-12-12 20:33，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件两处 [N01]：
- 交付 `DELIVERY_CL1028_FIRST_RETURN_SWITCH_HANDOVER_20261212.md` 的「Wayformer WOMD」会话，看第 0、1、2 节 [C01]。
- 交付 `T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md` 的多对象 WOMD 会话，看第 3 节 [C02]。

## 0 统筹的错（Reviewer's error）

- 放行 CL1028 r2 第 0 节第 3 条写的是：批 128 上两种设置之间没有测量 [C03]。
- 我写这句时，默认那一臂已经在 19:28:29 跑完 [C04]。我依据的是 19:01 的运行台，没有要一次新读数，就把它写成了现状 [N01]。
- 更正：批 128、全部 5,858 窗，四个输出在两种分配器设置下逐位相同 [C05]。
- 第 0 节第 2 条不变 [C06]。结论不变，没有哪一道门或阈值因此改变 [N01]。
- 记录和论文材料今后写：批 12、24、128 上逐位相同，种子 06，RTX 5090 [C05][C06]。
- 第 4 节里"结束那一臂"作废：已经没有进程可结束 [C07]。你没有发任何信号，这样做是对的 [N01]。
- 第 4 节里我写过这一臂可能撞上我们别的线 [C08]。它在我发件之前已经撞上了，见第 3 节 [N01]。

## 1 第一次交回：接受

241 和 142 上的状态都出自你的记录，我没有连服务器 [N01]。

| 项 | 出处 | 结果 |
|---|---|---|
| 交付字节 | 交付的摘要 [C01] | 相符，回执 PASS [N01] |
| 六份记录与 SSH 包装自己存的原始输出 | 我的核对输出 [C09] | 三份逐字节相同，三份只多包装的结尾行或标准错误那一行 [C09] |
| 旧放行文件 20:10:17 挪开 | 切换运行台 [C10] | 相符 |
| 第一版等待器 20:10:43 记下"没有成对放行件"，没有起跑 | 事件记录 [C11] | 相符 |
| 分配器设置从新等待器读回 | 切换运行台 [C12] | 相符 |
| 新等待器 20:12:27 布防，随后认了新放行文件 | 事件记录 [C13][C14] | 相符 |
| 接续程序布防，输入核对已封存，第一段未起 | 事件记录 [C15] | 相符 |
| 19:21 卡上一度没有我们的进程，等待器没有起跑 | 事件记录 [C16] | 相符；拦住它的是"拟合未退出"这一条 [C16] |
| 拟合换了进程号，仍是 13:33 那个启动器的子进程 | 进程读数 [C17][C18] | 相符 |
| 07、08 的预计完成时刻 | 你的估算 [C19][C20] | 我按同一行的数字复算，相差不到一分钟 [C21][C22] |

你写的观察程序我读了，全是读取，没有写和信号 [C23]。

## 2 之后

照放行 CL1028 r2 第 5 节，不变 [C03]。这份件不要你做任何事 [N01]。

## 3 241 GPU0 上 19:26 的相撞（给多对象会话）

事实，都出自两边各自的记录 [N01]：
- Wayformer 的批 128 默认臂在 19:26:17 写下参数文件 [C24]，19:28:29 结束 [C04]。进程峰值 27,260 MiB，卡上最低只剩 165 MiB [C25]。
- 你的 `child_crashes_once` 用例：19:26:01 子进程以返回值 17 退出 [C26]。随后两次重起在 19:26:26 和 19:27:10 失败，返回值 1 [C27][C28]。
- `child.err` 里有两处 `CUDA error: out of memory` [C29][C30]。
- 19:28:10 第三次重起成功，19:48:15 正常结束 [C31][C32]。
- 你的显存记录里进程 1564732 的峰值是 27,260 MiB [C33]，与默认臂的进程峰值是同一个数 [C34]。我据此推断占卡的就是这一臂（推断，进程号我没有在 Wayformer 一侧的记录里见到）[N01]。
- 结果：`child_crash_retry` 判 FAIL，`failed_once` 为 false；`rehearse_full_child rc=1` [C35][C36]。
- 你在 19:53 已经另起一遍子进程组用例，起跑门仍是卡上空闲不少于 8 GiB [C37][C38][C39]。这一遍的结果我还没有见到 [N01]。

我的处置 [N01]：
- 这次 FAIL 的原因在环境：我们自己的另一条线占满了卡。依据是上面的 `child.err` 和两边的显存记录 [C29][C34]。它不是被测文件的失败 [N01]。
- 补跑照检查纪律 E 办。条件：被测字节、配置、用例和期望都不变；原来那一遍连同 FAIL 原样保留；交付里把两遍、原因和证据都列出来 [N01]。
- 我把关时，`child_crash_retry` 看补跑那一遍 [N01]。
- 补跑若再因显存不足失败：停下报告，不再重跑 [N01]。
- 一个问题，请在交付里答：链在 `rehearse_full_child rc=1` 之后接着跑了后面的用例 [C36][C40]。这是链的既定行为，还是需要解释 [N01]？

统筹这边 [N01]：
- 这次相撞出在排卡上：两条线各自只在起跑时看空闲显存，用例中途重起时没有门，另一条线就在这个空当里占了卡 [N01]。
- 241 GPU0 上现在没有 Wayformer 的排队进程，那一臂已经结束 [C04]。
- 今后我往一张卡上放行东西之前，走查件的"共享资源"一行要列出这张卡上我们自己各条线的进程、峰值、会不会中途重起 [N01]。

## 4 我读了什么

- 全文：交付；切换与部署两份运行台；`GPU0_STARTS_241.txt`、`FIT_IDENTITY_241.txt`、`ETA_0708.txt`、两份 END_MEMTEST 记录、`WAIT_B128_console.txt`；观察程序；SSH 记录 7146、7147、7148、7154、7156、7174 的输出；多对象一侧的五个读取脚本 [N01]。
- `FIRST_RETURN_241.txt`：全文，其中第 24、26 两行很长，各读了前 520 个字符 [N01]。这两行里我引用的字段由本件的逐行声明核对 [C25]。
- `STATUS_0708_142_console.txt`：读了各颗的计数行和检查点文件名的首尾，没有逐行读中间的检查点 [N01]。
- 没读：各个 `PRE_RUN_SHA_*` 文件，属于你自己的工具记录 [N01]。
- 我的核对脚本第一版把一份记录判成不同；原因是那份运行台在标准输出前多存了一行标准错误。改在新文件里，只加了这一种精确比对，旧脚本和旧输出都留着 [C41][C42]。

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1028_FIRST_RETURN_SWITCH_HANDOVER_20261212.md | 30e4fb195d04cf2e25f67b40433938b920a445ffbf918f74969a2786071db958
C02 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md | f707f7e4cebcdc911a1342d3eaaacdda4cd44d9100e30438b9909b23ec9f9960
C03 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 24 | contains "没有测量"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 28 | contains "{"kind": "done", "time": "2026-12-12T19:28:29+08:00"}"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 27 | contains "{"all_identical": true, "batch": 128, "identical": {"probability.npy": true, "top1.npy": true, "trajectory_full.npy": true, "xy30.npy": true}"
C06 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 23 | contains "批 24、批 12 上，两种设置在全部窗口上的四个输出逐位相同"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\END_MEMTEST_console.txt | 12 | contains "STOP no tmux session"
C08 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 85 | contains "可能撞上"
C09 | line | T5\cl1032_wfwomd_first_return_gate\CHECK_FIRST_RETURN_02.txt | 10 | contains "RESULT ALL_OK"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SWITCH_241_console.txt | 34 | contains "MOVED ASIDE 2026-12-12 20:10:17"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 37 | contains ""release": "no release file with sidecar", "seen": null, "time": "2026-12-12T20:10:43+08:00""
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SWITCH_241_console.txt | 36 | contains "PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 39 | contains ""kind": "armed", "pid": 3093113, "time": "2026-12-12T20:12:27+08:00""
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 41 | contains ""release": "ok""
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 44 | contains ""input_gates_sealed": true, "kind": "state", "reference_sealed": false, "segment_1": null"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 35 | contains ""card_holds": true, "card_rule": "ours_absent_free", "fit_exit": false, "kind": "state", "ready": false"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIT_IDENTITY_241.txt | 9 | contains "Sat Dec 12 19:21:18 2026"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIT_IDENTITY_241.txt | 10 | contains "Sat Dec 12 13:33:32 2026"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ETA_0708.txt | 1 | contains "end about 12-13 13:38"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ETA_0708.txt | 2 | contains "end about 12-14 21:59"
C21 | line | T5\cl1032_wfwomd_first_return_gate\CHECK_FIRST_RETURN_02.txt | 7 | contains "seed 07 end recomputed 12-13 13:38:30 stated 12-13 13:38 difference 0.5 min"
C22 | line | T5\cl1032_wfwomd_first_return_gate\CHECK_FIRST_RETURN_02.txt | 8 | contains "seed 08 end recomputed 12-14 21:59:14 stated 12-14 21:59 difference 0.2 min"
C23 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\observe_seg1x_241.sh | 2e78e9c3e9f30a5664ba046ad8953006114a85249d66e5a350c92dd276edde6d
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 18 | contains "19:26:17.377201519 +0800 b128_default.json"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 26 | contains ""least_free_on_card_mib": 165, "process_peak_mib": 27260, "rc": 0, "readings": 222, "reserved_mib": 26614.0"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7154_10.4.42.241\stdout.txt | 50 | contains "2026-12-12T19:26:01+0800 child_gone {"pid": 1498208, "returncode": 17}"
C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7154_10.4.42.241\stdout.txt | 53 | contains "2026-12-12T19:26:26+0800 child_gone {"pid": 1564849, "returncode": 1}"
C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7154_10.4.42.241\stdout.txt | 56 | contains "2026-12-12T19:27:10+0800 child_gone {"pid": 1578352, "returncode": 1}"
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7154_10.4.42.241\stdout.txt | 91 | contains "torch.AcceleratorError: CUDA error: out of memory"
C30 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7154_10.4.42.241\stdout.txt | 95 | contains "torch.AcceleratorError: CUDA error: out of memory"
C31 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7154_10.4.42.241\stdout.txt | 57 | contains "2026-12-12T19:28:10+0800 child_started {"pid": 1603582"
C32 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7154_10.4.42.241\stdout.txt | 59 | contains "2026-12-12T19:48:15+0800 child_gone {"pid": 1603582, "returncode": 0}"
C33 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7174_10.4.42.241\stdout.txt | 72 | contains "1564732 27260"
C34 | line | T5\cl1032_wfwomd_first_return_gate\CHECK_FIRST_RETURN_02.txt | 9 | contains "27260 ; SAME"
C35 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7174_10.4.42.241\stdout.txt | 28 | contains "child_crash_retry FAIL {"failed_once": false}"
C36 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7174_10.4.42.241\stdout.txt | 31 | contains "rehearse_full_child rc=1"
C37 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\remote\w_child_b.sh | 8abab5bcb8c2809d1b367a5eab6712103b8d8ce4aee69c80ae05cc97e9f9014e
C38 | line | T5\cl1005_multi_object_autobot_dev\womd_port\remote\w_child_b.sh | 11 | contains "-ge 8192"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\GPU0_STARTS_241.txt | 5 | contains "rehearsal_v4_child_b/child_crashes_once"
C40 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7174_10.4.42.241\stdout.txt | 35 | contains "cpu_fallback PASS"
C41 | sha | T5\cl1032_wfwomd_first_return_gate\check_first_return_r2.py | 05c19d414c677f3282fe50ca06bff9dc73ef7c41c85c3b3897554d69d67f9c1c
C42 | sha | T5\cl1032_wfwomd_first_return_gate\CHECK_FIRST_RETURN_01.txt | df1e72ec8c9c888055a1da974481076c454a3dac7d8ff3580ab647f68fda43d5
N01 | nocode | coordinator's gate statements, dispositions and reading notes
```
