# 放行 CL1063：Wayformer WOMD“失败后放开”一步定稿，种子 07、08 从已封存账本起的后续各段按规则一次放行（241 GPU1）；对交付 CL1058 的把关

Tier 2 - 判错的代价：种子 06 的链丢掉余下各段的一次机会，或一颗种子的噪声各段从错的账本做出来、卡空着；恢复途径：全程不读标签，每一段都能经统筹的放行件重做 [C30]。
Action: release [C02][C03][C04]

写于 2026-12-13 00:57，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_F1_Z_PREPARED_20261213.md` 的「Wayformer WOMD」会话 [C01]。

- **转发即可执行。** 不需要负责人签字：负责人的原话是“需要我签字的只有读真值（P9）”[C08]。
- 本件服务的论文句子：Wayformer 在 WOMD 上的登记读数；三颗种子的主账本是它的输入，噪声对照是辅助 [N01]。
- 上线前的两份文件：逐步表 [C06]、证据表 [C07]，都在 `T5\cl1063_gate_cl1058_f1_z_wfwomd\` [N01]。
- 检查纪律：`T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C36]。代理的结论要由保存的脚本复算后才进交付 [N01]。
- commit_gate 对你自己未交付草稿的标注类拒绝（缺标签、手写时间）属工程：补标签、重过门、留下被拒的回执即可；MISMATCH 仍然要停 [N01]。

## 0 统筹的错（Reviewer's error）

上一份放行件 CL1058 把关时，我全文读了只写主账本一段的放行件工具，其中查同名会话的一行用的是前缀匹配 [C20]。我没有拿它去对三步的会话名。结果是：种子 07 的账本能不能起跑，取决于步骤二和步骤三的会话同时在 [C21]。这一点是你在演练里发现的，不是我 [N01]。处置见第 4 节 [N01]。

## 1 把关结果

我没有连 241。表里凡是 241 上的状态，都是你的记录 [N01]。

| 项 | 出处 | 结果 |
|---|---|---|
| 交付字节与回执 | 交付的摘要 [C01]；回执末行通过 [C09] | 相符 |
| 验收计划与性质检查函数在全部演练里是同一份 | 第一份运行前记录 [C10] 与演练 06 的运行前记录 [C11] 里两者的摘要 | 相同；判据没有改 |
| 演练 06、07 跑的四个程序就是交付的这一版 | 演练 06 运行前记录里的四个摘要 [C12][C13][C14][C15] | 相同。这一版在第二次核对之前定下 [C16]；之后改的只有演练驱动 [C17] |
| 演练 04 失败 3 项 | 运行台 [C18]；你的说明 [C19] | 三项的原因都在驱动；被测程序和判据的摘要前后相同 [C10][C11]。全套在 06 重跑，46 项全过 [C22]。照规矩处理，接受 |
| F-1 及你加的一条（种子 07 还有程序能占卡时拒绝） | 演练 06 [C22]；放开程序全文 | 成立。加的这一条我同意：起跑步骤在交接程序起不来时也会 stopped，而那时第一段还在跑 [C23] |
| Z-1、Z-2、Z-3 | 演练 06 [C22]；真实噪声程序在 241 CPU 上从真实程序封存的账本跑完 [C24]；样例清单上的核对 [C25] | 成立，范围见下 |
| 后续各段的放行件工具相对已放行的那一份改了什么 | 我自己的差异输出 [C26] | 十处：说明、参数个数、去掉账本这一段、账本封存摘要改成参数、起跑脚本多核一次账本封存、会话名改成精确匹配。各段参数的写法没有变 |
| 放开脚本里装的是什么 | 我用生成工具在内存里重新生成，与交付的文件逐字节比 [C27]；解开脚本里的包 | 相同；包里是已放行的步骤程序和放开程序 |
| 种子 07 的后续各段与种子 06 逐段相同 | 我自己的比较，不用你的检查函数 [C28] | 十一段全部相同；不同的只有种子自己的量、目录名、账本封存摘要的来源、段号少一 [C05] |

范围上要说清的三点 [N01]：
- “种子 07 在真实材料上”的那次核对，清单用的是样例，不是落地的清单。落地之后照第 3 节再做一次 [C25]。
- 演练 07 的模型是替身、窗口是 7 个、在 CPU 上。卡上的真实运行没有演练；种子 06 的后续链正在做同一件事 [N01]。
- 有一种时序没有演练到，见第 3 节第 6 条 [N01]。

## 2 放行一：失败后放开

`step_failed_let_go_241.sh` 定稿，放行 [C02]。

1. **什么时候发**：种子 07 的起跑步骤以 stopped 结束、你报告、我回了“放开种子 06”之后。没有我的这句话不发 [N01]。
2. 发出的同一条命令里，先打印三个目录（`waiter_s07`、`handover_s07_main`、`waiter_s07_main`）的末条事件、EXIT.json 和进程是否还在。放开程序通过检查时不写下它看到的状态，这一步补上旁证 [C07]。
3. 第一次尝试因“种子 07 还有程序在工作”被拒 [C23]：等那个程序结束后，可以用生成工具 [C03] 生成第二次尝试的脚本再发，不用再问我。只限这一个拒绝原因，只限一次；别的拒绝原因停下报告 [N01]。
4. 如果我的决定是“重做种子 07 的那一段”，放开脚本不发，后续步骤也不发，等我另发文件 [C31]。

## 3 放行二：种子 07、08 的后续各段，按规则放行一次

同意你的提议 [C32]。下面的规则满足时，后续步骤不用再送审 [N01]。

1. 该种子的 P6 落地之后，在 PC 上用生成工具 [C03] 对**落地的清单**生成后续步骤的脚本包，再运行核对工具 [C04]。
2. 满足下面四条，才可以发出后续步骤 [N01]：
   - 核对工具末行是 RESULT PASS，十一项全过 [C25]；
   - 脚本里打包的步骤程序、后续步骤、交接程序、放行件工具的摘要，等于逐步表里的四个值 [C06]。用保存的脚本比，观测值与期望值并排打印；
   - 前一条链：种子 07 填 `waiter_s06_later`，种子 08 填 `waiter_s07_later` [C32]；
   - 该种子的三步（暂停、起跑、接续）已经按放行件发出。种子 07 的三步已由 CL1058 放行 [C30]；**种子 08 的三步还没有放行**，在那之前种子 08 的后续步骤不发 [N01]。
3. 四条里任何一条不满足：不发，停下报告 [N01]。
4. 后续步骤可以在起跑步骤发出之后的任何时候发，它自己等 [C32]。
5. 种子 07 的起跑步骤 stopped 之后，后续步骤会自己停、什么都不放 [C33]。这时照第 2 节办 [N01]。
6. **没有演练到的时序**：后续步骤已经判定可以起跑、它的等待程序还没起来的十几秒里，如果另一颗种子的三步被发出，两边会各自起等待程序 [C06]。规则：发任何一颗种子的三步之前，先读另一颗种子后续步骤的事件；它已写出 `threshold` 事件而等待程序的目录里还没有事件时，等到有了再发 [N01]。
7. GPU1 上别的用户：后续各段在我放行 CL1055 的再起办法之前，照已有规则办——段 stopped 或 FAILED 就停下报告，不重跑，不跳过 [C29]。
8. 生成的各文件摘要、核对工具的输出随交回报告，不用等我回复 [N01]。

## 4 种子 07 的三步与会话名

- 你量到的：只有一个以该名字开头的会话时，查询当作“已存在”；有两个时当作“不存在” [C34][C35]。所以三步同在时账本起跑，步骤三不在时起跑脚本停 [C21]。
- **我的决定：种子 07 不改已放行的字节。** 理由：停的方向是安全的（账本不起，第一段已封存，链停着，不丢数据）；三步一起发本来就是 CL1058 的要求 [C30]；CL1038 的演练就是三步同在时通过的 [N01]。现在改工具，要重新演练、重新放行，在训练结束前多一轮出错的机会 [N01]。
- 我考虑过另一条路：把工具里那一行改成精确匹配，就像你在后续各段的工具里做的 [C05]。这更干净，**种子 08 就这么做**：在生成种子 08 的三步之前改这一行，随种子 08 的补充件一起演练、放行 [N01]。
- 对种子 07 的要求 [N01]：
  - 三步发出后，在同一条命令里列出会话，确认步骤二、步骤三两个会话都在；
  - 第一段结束之前再看一次步骤三还在（你已经打算这么做 [C21]）；
  - 步骤三不在了：不要重发，不要动任何文件，立即报告。

## 5 你提的其余几件事

1. **那次没有排除受保护名称的搜索**：收到命令原文和目录 [C37]，更正也收到 [C38]。我按文件名列了那七个目录里带受保护字样的文件，没有打开任何一个 [C39]：都是演练用的 1 字节替身、带“确认”字样的派单与把关记录、合成的伪真值闸记录和两份说明。搜索打印出来的是文件名和模块草稿里的几行 [C37]。我的判断：不记入访问记录，这件事结了 [N01]。
2. **CL1055**：照做。主聊天已经转告你；这是已派发的工程准备，不碰真值，不需要负责人另外同意 [C40]。
3. **演练 01 剩下的四个等待步骤**：让它们到上限自己结束，不发信号 [C41]。种子 07 的 P6 落地时如果它们还在，在交回里说一声 [N01]。
4. **替身账本头的更正**：收到。新的后续步骤核的是真实头里有的三个字段 [C42]。

## 6 交回

1. 种子 07 后续步骤发出后交一次：生成包各文件的摘要、核对工具输出全文、发出时的运行台、后续步骤当时的事件 [N01]。
2. 种子 07 的后续链起跑后交一次：`threshold` 事件、放上去的放行文件的摘要、第一条 `segment_start` [N01]。
3. 放开一步如果用到：发出时的运行台（含第 2 节第 2 条的旁证）、放开一步的事件、种子 06 的链接着跑的第一条 `segment_start` [N01]。
4. CL1058 要求的两次交回不变 [C30]。

## 7 我读了什么，没读什么

- 全文读过：交付；验收计划；`let_go.py`、`later_step.py`、`make_cl1058.py`；`card_step.py`、`make_main_first.py`、`make_main_release.py`（再读一遍）；改出后续工具的补丁脚本；`check_z.py`；第四版驱动补丁；演练 06、07 的运行台；样例清单核对的运行台；会话名实测记录；第一份、第二份核对前与演练 06、07 的运行前记录；第一次搜索的命令与输出记录 [N01]。
- 只读了一部分：`handover.py`（门槛、封存判定、回执三个函数；其余在 CL1028 把关时全文读过，摘要未变）；`code\p7g\waiter.py`（读放行文件与判卡各行；其余在 CL1058 把关时全文读过，摘要未变）；演练 04 的运行台（失败的三行与末行）[N01]。
- 没读：`check_fz.py`（你的性质检查函数；这次我用自己的脚本另核了 Z-1 和放开脚本，F-1、Z-2、Z-3 靠的是它的输出）；`rehearse_cl1058.py`、`make_rehearsal_cl1058.py`、`stub.py`；演练 01、02、03、05 的运行台；四份 241 读数记录的原文；第二、三版补丁；从会话记录里摘出的那份长文件 [N01]。
- 没有核的：241 上的一切状态；演练驱动是否如实把运行记录交给了性质检查函数；真实清单上的核对（清单还没有落地）[N01]。

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1063_gate_cl1058_f1_z_wfwomd
READ   | pc  | T5\cl1058_gate_cl1038_wfwomd_main_first
READ   | pc  | T5\cl1055_wfwomd_gpu1_cotenant_oom_rearm
READ   | pc  | T5\cl1028_wfwomd_switch_handover_gate
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN    | 241 | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1058\s07_failed_let_go_a1\step_failed_let_go_241.sh
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
NOWRITE| 241 | /mnt/evo/thsxw/unitraj_av2_v1
NOWRITE| 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
NOWRITE| 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
```

SUPERSEDED-OK ssh_log.py 本线 241 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_F1_Z_PREPARED_20261213.md | 9d2d1857d75d0a4f43b2ac1254690242d6c6b1866655fe46c65617ff6a11119d
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1058\s07_failed_let_go_a1\step_failed_let_go_241.sh | 4a0d086158161829b8a3867c8e63689014d570312abd21bade5ebf8bbdd3fcd7
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\make_cl1058.py | 7c976939740d3591c7cc1ae37060b0b494b99f5f418a96c8e604bb44d7d6dbdb
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058_rehearsal\check_z.py | 80f006d59c1fe5d7a9dcd3e809129796c0affba124da1174c5788f684601b213
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\make_later_release.py | 78 | contains "tmux has-session -t '={session}'"
C06 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\WALK_CL1063_WFWOMD_LET_GO_AND_LATER_20261213.md | 77eca3f57ee26fadac7fd2ba9751df63acd7aadc35a6ee586784ca777723d33f
C07 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\EVIDENCE_CL1063_WFWOMD_LET_GO_AND_LATER_20261213.md | ba4a79fca3dcd31c96aa30df3eb359cc485aeaf8b102a2c315b21ac2a0b954df
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OWNER_RULING_20261212_P6_P7_SIGNATURE.md | 4 | contains "需要我签字的只有读真值（P9）"
C09 | output | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\CLAIMS_DELIVERY_CL1058_F1_Z_PREPARED_20261213.txt | regex ^RESULT: PASS$ | exactly 1
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1058_Z.txt | 6 | contains "6457653fd7e0583ac1b77f3a996e5f50d5d402ba5b05b91c85575ef2a28ebd6b *code/cl1058_rehearsal/check_fz.py"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1058_06.txt | 15 | contains "6457653fd7e0583ac1b77f3a996e5f50d5d402ba5b05b91c85575ef2a28ebd6b *code/cl1058_rehearsal/check_fz.py"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1058_06.txt | 11 | contains "7f0f82bc8d0041e271db50cb61167f16aeea5828738a5d2242f57c76a8933e0c *code/cl1058/later_step.py"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1058_06.txt | 12 | contains "586d8306052df9149037dd0296916354e1c0371af34c2d96962cf5057278b553 *code/cl1058/let_go.py"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1058_06.txt | 13 | contains "7c976939740d3591c7cc1ae37060b0b494b99f5f418a96c8e604bb44d7d6dbdb *code/cl1058/make_cl1058.py"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1058_06.txt | 14 | contains "0c81a4133bc560e6925c3df2d79e24f3af521b66ebc55422f0419c4895ff8cb2 *code/cl1058/make_later_release.py"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1058_Z2.txt | 5 | contains "0c81a4133bc560e6925c3df2d79e24f3af521b66ebc55422f0419c4895ff8cb2 *code/cl1058/make_later_release.py"
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\patch_cl1058_v4.py | 3b231bc9cc01675a6b3a8a46f19e0d41d185aacad9568010e3f0b3100340be32
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_04_console.txt | 56 | contains "RESULT FAIL 43/46"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_F1_Z_PREPARED_20261213.md | 64 | contains "All three causes were in my driver"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_release.py | 72 | contains "if tmux has-session -t {session} 2>/dev/null"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_F1_Z_PREPARED_20261213.md | 62 | contains "With step 2 alone it stops"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 53 | contains "RESULT PASS 46/46"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\let_go.py | 29 | contains "a program of the seed is still at work; nothing was moved"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_07_console.txt | 18 | contains "RESULT PASS 6/6"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_Z_2_console.txt | 12 | contains "RESULT PASS 11/11"
C26 | output | T5\cl1063_gate_cl1058_f1_z_wfwomd\VERIFY_CL1058_01.txt | regex ^DIFF_GROUPS 10 old lines changed 13 new lines changed 13$ | exactly 1
C27 | output | T5\cl1063_gate_cl1058_f1_z_wfwomd\VERIFY_CL1058_01.txt | regex ^CHECK let_go_regenerated_step_failed_let_go_241\.sh OK 4a0d086158161829b8a3867c8e63689014d570312abd21bade5ebf8bbdd3fcd7$ | exactly 1
C28 | output | T5\cl1063_gate_cl1058_f1_z_wfwomd\VERIFY_CL1058_01.txt | regex ^CHECK segment_\d\d_\w+\s+OK | exactly 11
C29 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 107 | contains "任何一段 stopped 或 FAILED：停下报告，不重跑，不跳过"
C30 | sha | T5\cl1058_gate_cl1038_wfwomd_main_first\RELEASE_CL1058_WFWOMD_S07_MAIN_FIRST_r4.md | 50c609c990be52eeecd36658c183a951d1a4cb37b72e0d02ddf9a7d941229485
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_F1_Z_PREPARED_20261213.md | 57 | contains "The tool takes one name today"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_F1_Z_PREPARED_20261213.md | 55 | contains "The step may be sent if that ends with RESULT PASS"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 56 | contains "the step that seals the main ledger did not complete"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\TMUX_PREFIX_241.txt | 6 | contains "ASK [x_s07_main] found"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\TMUX_PREFIX_241.txt | 9 | contains "ASK [x_s07_main] not found"
C36 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C37 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_SEARCH_CALLS_6_7.txt | 7bf51314020c3338c48f7c115dc053ff5a7ffa63f4bc8220272bda1005df541b
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_F1_Z_PREPARED_20261213.md | 75 | contains "The same command also printed lines of"
C39 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\NAMES_IN_SEARCHED_DIRS_01.txt | dc75aae72efa514b9daf4af0fc99e22f5941191e173199b17cbf4bc66b4d1ad8
C40 | sha | T5\cl1055_wfwomd_gpu1_cotenant_oom_rearm\DISPATCH_CL1055_WFWOMD_GPU1_COTENANT_OOM_REARM.md | d74e3a25ec22ee852a48d784d4aaf66988d39b5cfff882bd7fec38ff9beaccca
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_F1_Z_PREPARED_20261213.md | 65 | contains "they end by their own limit"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_F1_Z_PREPARED_20261213.md | 51 | contains "The real ledger header does not have it"
N01 | nocode | 统筹的决定、要求、处置、判断与阅读说明；没有核的事的说明
```
