# 逐步表：Wayformer WOMD“失败后放开”一步，和种子 07、08 从已封存账本起的后续各段（241 GPU1）

Tier 2 - 判错的代价：种子 06 的链丢掉余下各段的一次机会，或一颗种子的噪声各段从错的账本做出来；恢复途径：全程不读标签，任何一段都能经统筹的放行件重做，丢的是卡时 [C01]。
Action: none

写于 2026-12-13 00:54，会话「科研（8）」（统筹）。本表从将要运行的程序读出，不从测试或差异读出 [N01]。服务器状态都来自执行方的记录，我没有连服务器 [N01]。

程序：已放行的步骤程序 `card_step.py` [C02]；放开一步 `let_go.py` [C03]；后续步骤 `later_step.py` [C04]；后续各段的放行件工具 `make_later_release.py` [C05]；已放行的交接程序 `handover.py` [C06]；已放行的后续段等待程序 `code\p7g\waiter.py` [C07]；在 PC 上生成脚本的工具 `make_cl1058.py` [C08]。演练记录：06 [C09]、07 [C10]；真实清单样例上的核对 [C11]；我自己的核对输出 [C12]。

## A 失败后放开（种子 07 的起跑步骤以 stopped 结束之后）

| 步 | 谁在跑、在哪 | 读什么 | 留给下一步的状态 | 这里会怎样失败 | 失败丢什么 | 演练里对应哪一步 |
|---|---|---|---|---|---|---|
| A1 | 执行方读 241 上起跑步骤的 EXIT.json，报告统筹 | 起跑步骤的结束记录、失败段运行台、卡读数 | 无 | 无 | 无 | 不演练，是读数 [N01] |
| A2 | 统筹定：放开种子 06，或重做种子 07 的那一段 | 执行方的报告 | 一条写明决定的消息 | 无 | 卡空着的时间 | 不演练，是决定 [N01] |
| A3 | 执行方发出放开脚本，241 tmux | 脚本自带的步骤程序、放开程序、配置，逐个核摘要 | 新目录 `s07_main_first_failed_let_go_a1` 与其程序包 | 目录已存在、包摘要不符、同名会话已在：不起 [C13] | 无，什么都没动 | 06 的 fa、fb [C14][C15] |
| A4 | 放开程序，先看起跑步骤 | 起跑步骤的 EXIT.json | 无 | 起跑步骤未结束：停 [C16]；已完成：停 [C17] | 无，文件没动 | 06 的 fc [C18]、fd [C19] |
| A5 | 放开程序，看种子 07 的三个程序是否还在 | 第一段等待程序、交接程序、主账本等待程序各自的事件、进程命令行、放行文件 | 无 | 有一个还能占卡：停 [C20] | 无，文件没动；之后可用新的尝试目录再发 | 06 的 fe 两项 [C21][C22] |
| A6 | 放开程序，调用已放行的接续步骤 | 种子 06 链的事件、挪开的放行文件及其旁注 | 放行文件改回原名；`moved_back` 事件 | 链不是因缺放行文件而停、原名处已有文件、挪开的不是起跑那一份：停 [C23][C24] | 无，文件没动 | 06 的 nf4 与 CL1038 的 h 项 [C25] |
| A7 | 种子 06 的等待程序（已在跑，未改） | 放行文件 | 连续两次读数达标后起下一段 [C26] | 卡被别的用户占：一直等 | 卡时 | 06 的 fa、fb：其余各段各一次 [C27][C28] |

父子进程：A3 的脚本在 tmux 里用 exec 起放开程序，没有子进程；它不起任何计算，不看卡 [N01]。

## B 后续各段（种子 SS 为 07 或 08；前一条链：07 是种子 06 的后续链，08 是种子 07 的后续链）

| 步 | 谁在跑、在哪 | 读什么 | 留给下一步的状态 | 这里会怎样失败 | 失败丢什么 | 演练里对应哪一步 |
|---|---|---|---|---|---|---|
| B1 | 执行方，PC | 该种子落地的 P6 清单 | 用 [C08] 生成的后续步骤脚本与配置 | 清单的种子不符：工具断言失败 | 无 | 样例清单上做过 [C11]；真实清单要等 P6 落地 [N01] |
| B2 | 执行方，PC，核对工具 | 上一步的包、种子 06 的放行件工具与交接配置 | 核对输出 | 末行不是 RESULT PASS：不发 | 无 | 11 项全过，含 6 个单项违例 [C11] |
| B3 | 执行方发出后续步骤脚本，241 tmux | 脚本自带的步骤程序、后续步骤、交接程序、放行件工具、站点文件 | 新目录 `sSS_noise_from_ledger` 与其程序包 | 目录或将来的等待程序目录、放行文件、零幅闸与首个正幅目录已存在：不起 [C29] | 无 | 06：第二次起被拒 [C30] |
| B4 | 后续步骤，等三件事 | 该种子起跑步骤的 EXIT、前一条链的 EXIT、P7 目录下我方各程序的事件与进程命令行 | 每次变化记一条 state 事件 | 起跑步骤 stopped：停 [C31]；前一条链失败：停 [C32] | 无，什么都没放 | 06 的 zc5、zc6 [C33][C34]；等另一颗种子主账本两段的情形 [C35] |
| B5 | 后续步骤，核封存 | 起跑步骤 EXIT 里记的两个封存摘要、第一段与账本的 SEAL 和 HEADER、输入闸的封存 | 无 | 账本未封存、封存摘要不是起跑步骤记的那一个、种子不符、账本不是由这份第一段做的、输入闸的代码不符：停 [C36][C37][C38] | 无，什么都没放 | 06 的 zc1 到 zc4 [C39][C40][C41][C42] |
| B6 | 后续步骤，算门槛 | 第一段头里的显存峰值；配置里的上下文与余量 | `threshold` 事件 | 峰值不是正整数：停 | 无 | 门槛规则与种子 06 的交接程序是同一个函数 [C43][C44] |
| B7 | 后续步骤起子进程：放行件工具 | 清单、三个封存摘要、门槛 | 等待程序配置、放行文件及旁注、起跑脚本，写在本步目录下 | 工具摘要不符：停 [C45]；返回码非零：停 | 无，什么都没放 | 07：真实工具在 241 CPU 上跑过 [C10] |
| B8 | 后续步骤起子进程：起跑脚本 | 代码清单、第一段、账本、输入闸的封存摘要 | 等待程序 `waiter_sSS_later` 在 tmux 里；放行文件就位 | 任何一个摘要不符、同名会话已在（精确匹配）、分配器设置没到等待程序：停，不放放行文件 [C46] | 无 | 07：十一段都封存 [C47] |
| B9 | 等待程序（已放行，未改）逐段跑零幅闸与十个正幅集 | 放行文件；卡读数 | 每段封存；事件与每 30 秒一行的卡读数 | 段失败或 stopped | 该段的一次机会；照已有规则停下报告 | 07：真实的噪声程序在 7 个虚构窗口上从真实程序封存的账本跑完 [C47][C48] |

父子进程：B7、B8 是后续步骤的子进程，继承它的环境；后续步骤由脚本用 exec 起在 tmux 里，环境里有 TMPDIR 与 PYTHONDONTWRITEBYTECODE [N01]。等待程序由 B8 的脚本另起一个 tmux 会话，分配器设置写在它自己的起跑命令里，脚本读回核对 [C46]。

等待：B4 没有上限，种子 06 的链跑多久它就等多久；每小时至少记一条 state 事件 [C49]。它等的时候不占卡 [N01]。

共享的资源：GPU1 上有别的用户。等待程序在每段之前自己判卡：我方进程不在且空闲显存不低于门槛，连续两次 [C26]。段运行中别的用户涨显存导致失败，照已有规则停下报告 [C01]。

演练与真实运行不同的地方 [N01]：
- 演练 06 用替身程序，目录与会话名带演练编号；演练 07 用真实的噪声程序，但模型是替身、窗口是 7 个、在 CPU 上。真实的卡上运行没有演练，种子 06 的后续链正在做同一件事 [N01]。
- 种子 08 的起跑步骤还没有放行；B 表里种子 08 的各行在演练里跑过 [C35]，真实运行要等种子 08 的三步放行之后 [N01]。
- 没有演练到的一种时序：后续步骤已判定可以起跑、等待程序还没起来的十几秒里，另一颗种子的三步被发出。两边都会各自起等待程序 [N01]。处置写在放行件里：这段时间里不发任何一步 [N01]。

```claims
C01 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 107 | contains "任何一段 stopped 或 FAILED：停下报告，不重跑，不跳过"
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\let_go.py | 586d8306052df9149037dd0296916354e1c0371af34c2d96962cf5057278b553
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 7f0f82bc8d0041e271db50cb61167f16aeea5828738a5d2242f57c76a8933e0c
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\make_later_release.py | 0c81a4133bc560e6925c3df2d79e24f3af521b66ebc55422f0419c4895ff8cb2
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 3431505206ec72a0a2a28b94f8cc382b61aa485b3333e8d0223158ef59766ba2
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\make_cl1058.py | 7c976939740d3591c7cc1ae37060b0b494b99f5f418a96c8e604bb44d7d6dbdb
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | ea51c118bb0e6f8f088e74762244f2a8e91203fc02637d68f658965b57b23d8a
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_07_console.txt | 63bc12ae3a6162a26a98bd4c98c3f6ff223283c53cf2bbdca15524c297089c79
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_Z_2_console.txt | 12 | contains "RESULT PASS 11/11"
C12 | output | T5\cl1063_gate_cl1058_f1_z_wfwomd\VERIFY_CL1058_01.txt | regex ^RESULT: PASS failed_checks 0\s*$ | exactly 1
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_first.py | 39 | contains "STOP tmux session exists"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 12 | contains "fa_F1"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 19 | contains "fb_F1"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\let_go.py | 26 | contains "the start step has not ended; nothing was moved"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\let_go.py | 27 | contains "not stopped; nothing was moved"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 10 | contains "fc_refused_while_the_start_step_runs                 PASS"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 24 | contains "fd_refused_after_a_completed_start_step              PASS"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\let_go.py | 29 | contains "a program of the seed is still at work; nothing was moved"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 23 | contains "fe_refused_while_a_program_of_seed_07_is_at_work     PASS"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 47 | contains "fe_second_attempt_lets_go                            PASS"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 206 | contains "the chain is not held by a missing release file"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 208 | contains "the file that was moved aside is not the launched release"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 17 | contains "nf4_F1_another_release_in_place                      PASS"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 190 | contains "if held == 2:"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 13 | contains "fa_Z3_each_once_no_overlap                           PASS"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 20 | contains "fb_Z3_each_once_no_overlap                           PASS"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\make_cl1058.py | 43 | contains "refused=[config['later_waiter'], config['later_waiter'] + '.json'"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 9 | contains "za_a_second_start_is_refused                         PASS"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 56 | contains "the step that seals the main ledger did not complete"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 57 | contains "the chain before this one ended with status"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 50 | contains "zc5_main_step_stopped                                PASS"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 51 | contains "zc6_chain_before_failed                              PASS"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 30 | contains "za_seed_07_waited_for_seed_08s_main_segments         PASS"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 46 | contains "the seal is not the one the main step recorded"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 65 | contains "segment 1 or the ledger is of another seed"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 66 | contains "the ledger was not made from this segment 1"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 26 | contains "zc1_ledger_replaced_after_the_main_step              PASS"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 45 | contains "zc2_ledger_of_another_seed                           PASS"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 48 | contains "zc3_ledger_not_sealed                                PASS"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 49 | contains "zc4_ledger_from_another_segment_1                    PASS"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 72 | contains "free = H.threshold(peak, c['context_mib'], c['margin_mib'])"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 105 | contains "free = threshold(peak, c['context_mib'], c['margin_mib'])"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 68 | contains "the release tool differs"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\make_later_release.py | 78 | contains "tmux has-session -t '={session}'"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_07_console.txt | 15 | contains "r_eleven_segments_sealed                             PASS"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_07_console.txt | 18 | contains "RESULT PASS 6/6"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 101 | contains "time.monotonic() - beat > 3600"
N01 | nocode | 统筹的读法、判断与未演练说明
```
