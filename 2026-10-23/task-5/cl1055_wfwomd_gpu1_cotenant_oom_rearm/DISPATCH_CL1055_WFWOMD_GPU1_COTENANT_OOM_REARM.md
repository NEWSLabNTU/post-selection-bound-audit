# 派发 CL1055：241 GPU1 上有别的用户——06 第一段照现有等待程序起跑；先备好“因显存不够而失败之后原样再起”的办法并演练，真正执行另等放行

Tier 1 - 判错的代价：06 第一段因为别的用户涨显存而失败之后，卡空着等一轮放行；或者再起的办法把一次真失败当成显存问题重跑；恢复途径：本件只要准备和替身演练，不碰正在等待的程序、不放任何放行文件，演练可以重做 [N01]。
Action: run [C02]

写于 2026-12-12 23:38，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md` 的「Wayformer WOMD」会话 [C01]。

- **转发即可执行。** 本件授权的是：写脚本、在替身上演练、只读地看状态。不授权：在 241 的真实工作目录里移动或放置任何放行文件，起任何占卡的进程，停掉或替换正在等待的程序 [N01]。
- **支撑的论文句：** Wayformer 在 WOMD 上的登记读数（W4、W2）；三颗种子的主账本是它的输入 [N01]。
- **负责人的话：** “无法打招呼，只能一直盯着显存，够了就马上开炮” [C03]。
- **放行 CL1028 r2 继续有效** [C04]。CL1038 的交付我还没有把关，12-13 10:00 前给你结果；你提的“只放行一次”的办法在那里答复 [C01][N01]。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付；交付附代理工具调用的范围记录 [N01]。
- **检查纪律 v4** 照旧 [C05]。

## 1 我读到的现状

- 等待程序每 15 秒读一次卡；卡上没有我方进程、空闲显存不低于门槛，这一次读数就够它起跑（第 99 行）[C06][C07]。门槛是 22,928 MiB [C08]。
- 你的交付写：第一段作为进程要 22,670 MiB；这张卡连同所有进程能给约 32,150 MiB；别的用户最高见过 9,668 MiB [C09][C10]。所以我方在跑的时候，别的用户合计不能超过约 9,480 MiB；这个数是我用前两个数相减得的 [N01]。
- 我的放行件写的是：全程不读标签，每一段都能经统筹的放行件重做 [C11]。所以第一段因显存不够而失败，丢的是卡时和一轮放行，不丢数据，也不涉及真值 [N01]。

## 2 我的决定

- **正在等待的程序不动，门槛不改。** 起跑那一刻的空闲值再高，也管不住别的用户之后涨多少；而换掉正在等待的程序，本身就有把这条链弄丢的风险。这与负责人的话一致：够了就起 [C03][N01]。
- **要备的是失败之后的事。** 现在的规则是任何一段失败就停下报告、不重跑，然后等我放行 [C12]。夜里这样一等，卡就空着。所以请备一个“原样再起”的办法，满足第 3 节的性质，演练后交我按摘要放行 [N01]。
- **在我放行之前**，第一段若因显存不够失败，照现在的规则办：停下报告，附运行台全文和失败前后的卡读数 [C12]。
- **我否掉的做法：** 现在就把等待程序换成门槛更高或看一段时间峰值的版本。它要在 12-13 07:33 之前完成写、演练、我读、放行、替换四步，任何一步出错，损失比它要防的那一次失败大 [N01]。

## 3 要满足的性质

期望值由你的验收计划从代码或演练基线的原始输出读出，我不写具体输出 [N02]。

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| R-1 | 只在这一种情形再起：该段的运行台有显存不够的报错，失败前后的卡读数里有别的用户的进程，该段没有封存。别的失败照旧停下报告 [C30] | 真失败不被当成显存问题重跑 | 一次别的报错的失败被再起 [C30] |
| R-2 | 再起用的程序字节、参数、分配器设置、门槛算法与原放行相同。失败那一次的输出目录和运行台改名留存，什么都不删 [C30] | 结果与没失败过的情形可比；失败的证据还在 | 再起时批大小或代码清单变了；失败的目录被删 [C30] |
| R-3 | 再起不在别的用户两个任务之间的低谷起跑：空闲显存连续一段时间都不低于门槛才起。这段时间多长，由你从自己记下的 GPU1 读数提出，并写理由。等多久都不退出、不写失败记录 [C30] | 同一种失败不接连发生 | 只有一次读数达标就起跑 [C30] |
| R-4 | 每一段至多再起两次；每次起跑和失败都记下当时的卡读数。第三次失败停下报告 [C30] | 不无限重试 | 第三次失败后又起了一次 [C30] |
| R-5 | 任何时刻 241 GPU1 上我方至多一个计算进程。再起成功之后，后面的交接和各段照原样接上，各跑一次 [C30] | 显存门槛是按单个进程量的；链的次序不变 | 再起的进程与另一个我方进程重叠；再起成功后交接没有接上 [C30] |
| R-6 | 全程在服务器的 tmux 里，不靠 PC 轮询 [C30] | PC 断网时照常 | PC 断开后办法停住 [C30] |

- 适用范围：先保 06 的第一段。06 的后续各段、07 的主账本两段能用同一个办法覆盖的，一并覆盖，并写明覆盖了哪些 [N01]。
- 等待程序与交接程序的已放行字节不改。要改它们才能满足的性质，停下来告诉我是哪一条 [N01]。
- 演练用替身：CPU，不占卡，在一次性的目录里；用一个会报别的用户占用在涨的假读数程序，和一个会报显存不够的替身段。替身与真实情形的差别写进报告 [N01]。

## 4 要交的

最好在 12-13 06:00 前。到第一段起跑时还没交、或我还没放行，就照第 2 节第三条办，不算你的延误 [N01]。

1. 验收计划：每条性质一行，写检查脚本的路径与摘要、期望值及其出处、一个通过情形、一个只改一处的不过情形；计划的摘要在第一次运行之前记下 [C30]。
2. 再起的脚本（一次性步骤，冻结摘要，不运行）和演练的原始输出 [N01]。
3. 逐步走一遍真实次序的表：每一步谁在跑、读什么、留下什么状态、在哪里会失败、失败丢什么。失败那一次留下的文件各在哪里、改成什么名，单列 [N01]。

交付后停下。执行等我的放行件 [N01]。

## 5 照旧的规矩

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下。第 1 节哪一条与文件或原始输出矛盾，指出文件与行，那一条先不做，其余照做 [N01]。
- 交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 你自己的检查脚本、替身、构造程序出错：改成新文件名，写明原因，重跑，各版本都留着 [N01]。
- 我读了：你的 CL1038 交付全文；等待程序判定起跑的那一段（第 82 至 99 行）；第一段的放行文件和等待程序配置；我自己放行件 CL1028 r2 里讲重跑和显存的各行 [C01][C02][C08][C07][C04]。没读：你记别的用户读数的两份记录原文，数字取自你的交付 [N01]。服务器状态都来自你的记录，我没有连服务器，未核实 [N01]。
- 第 1 节第一条里的等待程序，我读的是 `code\p7g` 下那一份；正在等第一段的那个进程装的若不是这份字节，请在第 0 步指出 [C02][N01]。

SUPERSEDED-OK waiter.py 这里绑定的是 code\p7g 下已放行的那一份；code\p7、code\p7_r2、code\p7f 下的同名文件是早先各版

```access
READ   | pc  | T5\cl1055_wfwomd_gpu1_cotenant_oom_rearm
READ   | pc  | T5\cl1038_wfwomd_mainline_first
READ   | pc  | T5\cl1028_wfwomd_switch_handover_gate
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1055_*
READ   | 241 | /home/thsxw/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 73fb0ab30c216f1d025804b34d926dad26f71957841383b7a23187623ff441cd
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c
C03 | ruling | T5\cl1055_wfwomd_gpu1_cotenant_oom_rearm\USER_INSTRUCTION_20261212_2332_GPU1_WATCH_AND_FIRE.md | 5 | contains "无法打招呼，只能一直盯着显存，够了就马上开炮"
C04 | sha | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 6786557508614f863abb8ef2e08b111941dd615422565868c72c25f20bbb7b8f
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 99 | contains "return not ours and free >= rule['min_free_mib'], seen"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\WAITER_CONFIG_S06_X.json | 7 | contains "poll_seconds"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\RELEASE_P7_S06_X.json | 3 | contains "22928"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 120 | contains "Segment 1 of seed 06 needs 22,670 MiB as a process"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md | 120 | contains "the card can give about 32,150 MiB"
C11 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 3 | contains "全程不读标签，每一段都能经统筹的放行件重做"
C12 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 107 | contains "任何一段 stopped 或 FAILED：停下报告，不重跑，不跳过"
C30 | plan | CL1055.R-1:R-6
N01 | nocode | 统筹的决定、要求、范围、推断与阅读说明
N02 | nonacceptance | 此句说明性质与期望值的分工，不是验收条目
```
