# 放行 CL1058：Wayformer WOMD 种子 07 的主账本两段插到种子 06 后续段之前（241 GPU1）；对交付 CL1038 的把关

Tier 2 - 判错的代价：种子 06 的链丢掉余下各段的一次机会，或种子 07 的主账本晚出、卡空着；恢复途径：全程不读标签，每一段都能经统筹的放行件重做 [C34]。
Action: release [C02][C03][C04][C05]

写于 2026-12-13 00:00，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md` 的「Wayformer WOMD」会话 [C01]。
本件替代同目录下不带后缀的、带 r2 的和带 r3 的三份草稿，三份都过门被拒，没有发出 [N01]。
- 第一份：访问块把生成工具列成在 PC 上运行，检查工具见它的源码里写着 241 上的路径而 PC 上没有对应条目。那些路径是工具写进生成脚本里的文字，工具在 PC 上只写它的输出目录。现在把生成工具和核对工具从访问块的 RUN 行里拿掉，仍由声明块按摘要绑定；另补一条 241 上的只读路径 [N01]。
- 第二份：五处标注不全，其中三处是给你的性质没有带性质编号 [N01]。现在补上标签和性质编号，有一句改成引你交付里的原话 [N01]。决定和要求没有变 [N01]。
- 第三份：上面这一条说明自己的措辞被检查工具当成了验收条目，改了措辞，别处没有动 [N01]。

- **转发即可执行。** 不需要负责人签字：负责人的原话是“需要我签字的只有读真值（P9）”[C08]。
- 本件服务的论文句子：Wayformer 在 WOMD 上的登记读数；三颗种子的主账本是它的输入，噪声对照是辅助 [N01]。
- 上线前的两份文件：逐步表 [C06]、证据表 [C07]，都在 `T5\cl1058_gate_cl1038_wfwomd_main_first\` [N01]。
- 检查纪律：`T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C36]。代理的结论要由保存的脚本复算后才进交付 [N01]。
- commit_gate 对你自己未交付草稿的标注类拒绝（缺标签、手写时间）属工程：补标签、重过门、留下被拒的回执即可；MISMATCH 仍然要停 [N01]。

## 0 统筹的错（Reviewer's error）

1. 派单 CL1055 里我写：卡上条件达标，“这一次读数就够它起跑”[C19]。这句话错了。两个等待程序都要连续两次读数达标才起跑，两次相隔 15 秒 [C20][C21]。
   - 对 CL1055 的影响：R-3 的要求不变（空闲显存持续一段时间不低于门槛才再起）。比较的基线改成“现在是连续两次、相隔 15 秒”，这是看到代码之后改的 [N01]。
   - “等待程序不动”的决定不变 [N01]。
2. 派单 CL1038 的访问块把 241 上的 `wf_p7_cl1020` 只列成 READ，正文又要你在一次性目录里演练。你照正文在该目录下的一次性子目录里写了 [C17]。这样做是对的，访问块是我写漏了；本件的访问块已列成 WRITE [N01]。

## 1 把关结果

我没有连 241。表里凡是 241 上的状态，都是你的记录 [N01]。

| 项 | 出处 | 结果 |
|---|---|---|
| 交付字节 | 交付的摘要 [C01] | 相符 |
| 验收计划的摘要记在第一次运行之前 | 记录时刻 21:32:22 [C27]；演练 01 起于 21:32:50 [C28] | 属实 |
| 演练 02、03、04 跑的步骤程序就是现在这份 | 02 运行前清单 [C29]；长时一次的事件里的程序摘要 [C44] | 属实。演练 01 跑的是上一版，它的那一项失败你已说明 [C37] |
| 六条性质 | 02：53 项全过 [C22]；03：8 项全过 [C23]；长时一次停了 3,919 秒 [C25]，链结束后复核 7 项全过 [C24] | 属实。我读了性质检查函数全文，每条都能在性质不成立时失败 [N01] |
| M-6 核对 | 示例包上 9 项全过，含五个单字段违例 [C26] | 属实 |
| 五个步骤脚本里装的是什么 | 我的核对脚本 [C09]：每个脚本里打包的步骤程序等于 `code\cl1038\card_step.py`，打包的配置等于旁边的 STEP 文件，起跑命令里的摘要等于打包的配置 | 20 项全过 [C10] |
| 步骤二带的交接程序与放行件工具 | 同一份输出 [C30][C31] | 等于已读过的字节 |
| 只写主账本一段的放行件工具相对已放行的那一份改了什么 | 我的差异输出 [C39] | 8 处：说明、会话名、去掉零幅闸与正幅各段、文件名与目录名。段参数的写法没有变 [N01] |
| 步骤脚本不删除、不发信号 | 步骤程序全文；脚本里只有 mkdir、tmux、cat、sleep [C10] | 属实 |
| 等待程序在放行文件不在时只等、不退出 | 等待程序全文 [C41] | 属实 |

读下来有三处你的交付没有写到，处置在第 3、4 节 [N01]：
- 种子 07 在步骤二里失败后，步骤三因前一步没有完成而拒绝，种子 06 的链一直停着。要让它接着跑，现有工具生成不出对应的配置 [C32][C33]。
- 种子 07 的第一段同样会遇到 GPU1 上别的用户涨显存；你在交付里只对种子 06 讲了这一点 [C35]。
- 等待程序先查文件在、再读文件，两步之间没有保护 [C41]。改名落在这中间的后果，你在交付里写了 [C47]。你量的是不停改名时的比率 [C42]；只改名一次的概率没有量过。我判断可以接受，记为残余风险 [N01]。

## 2 放行：对“只放行一次”的答复

同意，照下面的规则，种子 07 不用再送审 [C11]。

1. P6 落地之后，在 PC 上用生成工具 [C04] 对落地的清单生成种子 07 的脚本包，再运行核对工具 [C05]。
2. 满足下面四条，才可以发出步骤一、二、三 [N01]：
   - 核对工具末行是 RESULT PASS [C11]；
   - 新生成的步骤一、步骤三与现在这两份逐字节相同 [C02][C03]；
   - 步骤二里打包的步骤程序、交接程序、放行件工具的摘要等于我核对输出里的三个值 [C10][C30][C31]。用保存的脚本比，观测值与期望值并排打印；
   - 241 上的 CPU 预检通过 [C38]。
3. 四条里任何一条不满足：不发任何一步，停下报告 [N01]。
4. 三步照你的办法在预检通过后一起发出 [C38]。种子 06 当时处在哪一段都可以，步骤一自己判断 [N01]。
5. 新生成的各文件摘要随第一次交回报告，不用等我回复 [N01]。
6. 种子 07 的 P6 照已有的放行件办，不在本件范围内 [N01]。

本件不放行的 [N01]：
- `hold_after5` 下的两个脚本。让卡只在我另发文件时做 [N01]。
- 种子 08。种子 07 的交回过了关，我发一份短的补充件放行 08；工具不变的话不要求重新演练。
- 用手挪动任何放行文件。

## 3 运行中的规则

1. **任何一段 stopped 或 FAILED：停下报告，不重跑，不跳过** [C34]。附该段运行台全文和失败前后的卡读数 [N01]。
2. **种子 07 失败后链保持停住**，照你的设计 [C12]。我收到报告后当即定：让种子 06 接着跑，还是重做种子 07 的那一段 [N01]。
3. **请现在准备“失败后放开”这一步** [N01]：
   - 性质 F-1：步骤二以 stopped 结束之后，把挪开的放行文件改回原名，种子 06 的链从下一段接着跑 [C45]。保护的约束：链余下各段各跑一次，放行文件是起跑那一份 [C45]。必须失败的情形：步骤二还在运行或已完成时发出这一步，文件不得被改名 [C45]。
   - 做法由你定；验收计划、演练照 CL1038 的方式，交付后由我放行。演练可以在 241 的一次性目录里用替身做。
   - 它不挡步骤一、二、三的发出。到时还没有放行的话，失败后等我的决定 [N01]。
4. **GPU1 上别的用户**：种子 07 的两段在我放行 CL1055 的再起办法之前，照第 1 条办。再起办法放行后是否适用于种子 07，我在那份放行件里写明 [N01]。
5. 种子 06 的第一段或它的交接若失败，步骤一会一直等 [C43]。你在定时读数里看到就报告；这时卡空着，我当即定是否先跑种子 07 [N01]。

## 4 你提的另外几件事

1. **种子 07、08 的零幅闸与正幅各段（从已封存的账本起）：要，现在做** [C14]。性质 [N01]：
   - Z-1：段的顺序、参数、门槛规则、分配器与种子 06 的后续段相同，只有种子自己的量不同 [C46]。必须失败的情形：任何一个共有参数不同 [C46]。
   - Z-2：它引用的全量动作账本的封存摘要等于步骤二封存的那一份 [C46]。必须失败的情形：账本换成另一颗种子的或未封存的 [C46]。
   - Z-3：同一颗种子的任何一段至多跑一次；我方在卡上至多一个计算进程 [C46]。
   - 验收计划、替身演练、交付，照 CL1038 的方式。不起真实运行，放行另发。
2. **训练侧数组的私有封存：没有程序** [C15]。收到。派单由我写，原定 12-13 20:00 前 [N01]。
3. **WOMD 的顺序对照 O：没有** [C16]。收到。这个缺口由我写进 Wayformer 模块与登记文本，不要你补代码 [N01]。
4. **那次没有排除受保护名称的搜索** [C18]：你已用保存的脚本重做。下一份交付里请写明第一次搜索的命令原文和它遍历的目录，我据此判断要不要记入访问记录 [N01]。

## 5 交回

1. **第一次交回：三步发出后就交** [N01]。内容：
   - 生成包各文件的摘要，核对工具的输出全文；
   - 预检运行台；三步各自的运行台（ssh_log 记录的文件和行范围）；
   - 三步各自的 `events.jsonl` 当时的内容。
2. **第二次交回：种子 07 两段封存、步骤三完成之后** [N01]。内容：
   - 各段开始与结束的时刻，种子 07 两段与种子 06 相邻各段之间的间隔；
   - 两段头里的显存峰值、交接程序算出的门槛、各遍前向的秒数与换算的速度；
   - 段运行期间卡读数里别的用户的最高占用；
   - 种子 06 的链在步骤三之后接着跑的第一条 `segment_start`。
3. 种子 07 训练预计 12-13 13:38 前后结束 [C13]。训练结束后两小时 P6 还没有落地：报告我 [N01]。

## 6 我读了什么，没读什么

- 全文读过：交付；验收计划；`code\cl1038` 下的 `card_step.py`、`make_main_first.py`、`make_main_release.py`；`code\p7g\waiter.py`；`code\cl1038_rehearsal` 下的 `check_m6.py`、`check_props.py`；演练 02、03、04 的运行台，M-6 运行台，长时一次的读数与复核记录，复核脚本；三份运行前清单；示例包里的第一段起跑脚本 [N01]。
- 只读了一部分：`code\handover\handover.py`（等待与处置各行，其余在 CL1028 把关时全文读过，摘要未变）；`code\p7\waiter.py`（等待循环）；演练 01 的运行台（开头与结尾）；五个步骤脚本（打包的内容由我的脚本逐个解开比对，外层各行全读）[N01]。
- 没读：`rehearse_cl1038.py`、`make_rehearsal.py`、`stub.py`、`smi.sh`（演练驱动与替身；我靠的是它们留下的运行台和性质检查函数）；`make_handover_package.py`；`scripts\patch_cl1038_v2.py`；记别的用户读数的两份记录原文 [N01]。
- 没有核的：241 上的一切状态；演练驱动是否如实把运行记录交给了性质检查函数 [N01]。

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1058_gate_cl1038_wfwomd_main_first
READ   | pc  | T5\cl1038_wfwomd_mainline_first
READ   | pc  | T5\cl1055_wfwomd_gpu1_cotenant_oom_rearm
READ   | pc  | T5\cl1028_wfwomd_switch_handover_gate
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN    | 241 | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1038\s07_EXAMPLE\step_1_pause_241.sh
RUN    | 241 | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1038\s07_EXAMPLE\step_3_resume_241.sh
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
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 73fb0ab30c216f1d025804b34d926dad26f71957841383b7a23187623ff441cd
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1038\s07_EXAMPLE\step_1_pause_241.sh | af609a08c790b4ae069ad508e4fa4c30470ab044ea9a2490185637d6eaa8a9ee
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1038\s07_EXAMPLE\step_3_resume_241.sh | 3230c4cb4d019fb053c905d254b372dbba59653607e212851e6ad80ac4caa578
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_first.py | 28a45f7d587cf9869cf67c78ce7b9b78f0d2281ab0eaa08812ee18a503fc7c26
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038_rehearsal\check_m6.py | 6e7309533371494322c2eece032ee8061cf2ff4c8b2222a501c7a4d26f4eea34
C06 | sha | T5\cl1058_gate_cl1038_wfwomd_main_first\WALK_CL1038_S07_MAIN_FIRST_20261213.md | e866517569fe945b69e2d940d200f108ad91dc20cf237662c6a1d8b9ee9f9d2b
C07 | sha | T5\cl1058_gate_cl1038_wfwomd_main_first\EVIDENCE_CL1038_S07_MAIN_FIRST_20261213.md | 1997c9994c2f1df6a723376c1463fef25c4fc48e2d5b4974fe4d949d5525c8dd
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OWNER_RULING_20261212_P6_P7_SIGNATURE.md | 4 | contains "需要我签字的只有读真值（P9）"
C09 | sha | T5\cl1058_gate_cl1038_wfwomd_main_first\verify_steps.py | af76c03c3887b1c836fe70ea65017412d33d60c1b32e8ecb5c0914783311a9f5
C10 | line | T5\cl1058_gate_cl1038_wfwomd_main_first\VERIFY_STEPS_01.txt | 186 | contains "RESULT PASS failed_checks 0"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 82 | contains "step 2 may start only if that says RESULT: PASS"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 25 | contains "If seed 07 fails, the chain of seed 06 stays held"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 76 | contains "12-13 about 13:38"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 110 | contains "they need a release that starts from a sealed ledger"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 114 | contains "没有找到"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 115 | contains "Order control O: 没有"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 121 | contains "I took that as leave to write there"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 122 | contains "did not exclude protected names"
C19 | line | T5\cl1055_wfwomd_gpu1_cotenant_oom_rearm\DISPATCH_CL1055_WFWOMD_GPU1_COTENANT_OOM_REARM.md | 18 | contains "这一次读数就够它起跑"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 140 | contains "if held == 2:"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 190 | contains "if held == 2:"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 62 | contains "RESULT PASS 53/53"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_03_console.txt | 14 | contains "RESULT PASS 8/8"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\RECHECK_LONG_241.txt | 17 | contains "RECHECK PASS 7/7"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LONG_241.txt | 5 | contains "PASS 3919 s"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\M6_2_console.txt | 10 | contains "RESULT PASS 9/9"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1038_M6.txt | 1 | contains "2026-12-12 21:32:22"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_01_console.txt | 4 | contains "2026-12-12 21:32:50"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1038_02.txt | 2 | contains "2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095"
C30 | line | T5\cl1058_gate_cl1038_wfwomd_main_first\VERIFY_STEPS_01.txt | 46 | contains "MEMBER 3431505206ec72a0a2a28b94f8cc382b61aa485b3333e8d0223158ef59766ba2 handover.py"
C31 | line | T5\cl1058_gate_cl1038_wfwomd_main_first\VERIFY_STEPS_01.txt | 47 | contains "MEMBER 3d76d496af28dc76c54338d9e4e97d196029b9c88b2692c0a2584e62ad44170f make_main_release.py"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 191 | contains "a main segment or its hand-over stopped"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 108 | contains "step 2 needs another predecessor in its config"
C34 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 107 | contains "任何一段 stopped 或 FAILED：停下报告，不重跑，不跳过"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 120 | contains "A segment has one attempt"
C36 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 51 | contains "The one failure in 01 was mine"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 96 | contains "I send steps 5 to 7 after step 4 has passed"
C39 | sha | T5\cl1058_gate_cl1038_wfwomd_main_first\OWN_DIFF_RELEASE_TOOL_01.txt | f29f7f599c48bad11bdfccb9e57101f02d8ff3deb7d0eb247f7d4d6c2b7e1244
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 106 | contains "if not path.is_file() or not side.is_file():"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 57 | contains "raises in 6162 of 1109797 readings"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 106 | contains "step 1 waits without end and seed 07 does not start"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LONG_241.txt | 29 | contains "2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095"
C45 | plan | CL1058.F-1
C46 | plan | CL1058.Z-1:Z-3
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 43 | contains "the waiter ends and the chain is lost"
N01 | nocode | 统筹的决定、要求、处置、判断与阅读说明；没有核的事的说明
```
