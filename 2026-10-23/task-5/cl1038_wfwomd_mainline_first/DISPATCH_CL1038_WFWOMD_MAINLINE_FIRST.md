# 派发 CL1038：Wayformer WOMD 主线先行——07、08 的主账本两段排在噪声段之前；先备好段间暂停与接续并演练，真正执行另等放行

Tier 1 - 判错的代价：07 训练完之后 241 GPU1 被 06 的噪声段占着，07、08 的主账本晚出，读真值的日期后移；或者暂停的办法把 06 这条链的一次机会耗掉。恢复途径：本件只要准备和替身演练，不碰正在等待的程序、不放任何放行文件，演练可以重做 [N01]。
Action: run [C02]

写于 2026-12-12 21:13，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1028_FIRST_RETURN_SWITCH_HANDOVER_20261212.md` 的「Wayformer WOMD」会话 [C01]。

- **转发即可执行。** 本件授权的是：写脚本、在替身上演练、只读地看状态。不授权：在 241 的真实工作目录里移动或放置任何放行文件，起任何占卡的进程，重跑切换或交接脚本 [N01]。
- **支撑的论文句：** Wayformer 在 WOMD 上的登记读数（W4、W2）；三颗种子的主账本是它的输入 [N01]。
- **依据：** 负责人 12-11 19:27 的原话是先把论文主线做好，再补辅助实验 [C03]。12-12 19:44 他同意曲线另读一次真值 [C04]。所以次序是：三颗的主账本，然后 0.1 m 那一组噪声，大幅度曲线最后 [N01]。
- **放行 CL1028 r2 继续有效**，第二次回报照旧欠着：第一段封存之后交 [C05]。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付；交付附代理工具调用的范围记录 [N01]。
- **检查纪律 v4** 照旧 [C06]。

## 1 我读到的现状

- 06 的后续十二段，次序由放行件生成程序定：全量动作账本、零幅闸，然后十个正幅集合 [C07][C08]。十个集合里前四个是 0.1 m 那一组（N1、N1b 的第 0 号幅度，N2 的两个幅度），后六个是大幅度 [C07]。
- 也就是说，照现在的链，06 的大幅度六段会排在 07 的主账本之前，只要 07 的 P6 那时还没就绪 [N01]。
- 07 的训练你估计 12-13 13:38 结束，08 是 12-14 21:59 [C09][C10]。
- 后续段的等待程序在每一段之前重新等条件（第 206 行）[C11]：放行文件仍是起跑时那一份（第 180 行）[C12]，卡上没有我方进程且空闲显存够（第 99 行）[C13]。放行文件不在时它记为"还没放行"，接着等（第 106 至 107 行）[C14]。段失败才结束，不重跑（第 230 行）[C15]。
- 这给了一个可能的办法：在段与段之间把放行文件挪开，等待程序就停在段界；放回同一份字节，它接着跑。这是我读代码得到的推断，没有运行过。用不用它、怎么用，由你定；你有更稳的办法就用你的 [N01]。

## 2 要满足的性质

期望值由你的验收计划从代码或演练基线的原始输出读出，我不写具体输出 [N02]。

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| M-1 | 某一颗的 P6 落地、CPU 预检通过之后，它的第一段（参照）和第二段（全量动作账本）先于任何一颗还没起跑的零幅闸或正幅段起跑 [C30] | 负责人的次序 [C03] | 07 的主账本两段已可起跑，而 06 的下一个正幅段照常先起 [C30] |
| M-2 | 暂停发生在段与段之间。不向任何进程发信号；正在跑的段跑完并封存；接续之后余下各段各跑一次，放行文件的摘要与起跑时相同 [C30] | 06 这条链只有一次机会 [C15] | 接续时放行文件的摘要变了而链继续跑；或某一段跑了两次 [C30] |
| M-3 | 任何时刻 241 GPU1 上我方至多一个计算进程 [C30] | 显存门槛是按单个进程量的 [C13] | 两条等待程序在同一轮读数里都判定可以起跑 [C30] |
| M-4 | 可以按放行件里写明的段号停在那一段之后（例如停在 0.1 m 那一组之后、大幅度之前）[C30] | 曲线何时跑、在哪张卡，要等第一段测出速度后由我定 [C16] | 写明停在第 5 号段之后，而第 6 号段起跑了 [C30] |
| M-5 | 暂停期间，等待程序不退出、不写失败记录；暂停多久都一样 [C30] | 同 M-2 | 放行文件挪开一小时后等待程序自己结束 [C30] |
| M-6 | 07（以后是 08）的主账本两段，用的程序字节、分配器设置、门槛的算法与 06 相同；种子、检查点、P6 清单是它自己的 [C30] | 三颗可比；06 已过的输入闸和逐位核对不用重做 [C05] | 07 的放行件点了另一份代码清单 [C30] |

- 演练用替身：CPU，不占卡，在一次性的目录里；目录不是任何真实工作目录，也不与真实等待程序的目录同名。替身与真实情形的差别写进报告 [N01]。
- 等待程序与交接程序的已放行字节不改。要改它们才能满足的性质，停下来告诉我是哪一条 [N01]。
- **我否掉的做法：** 让 07 的等待程序与 06 的链同时等卡、谁先读到空闲谁起。那样先后取决于读数的时机，M-1 和 M-3 都没有保证 [N01]。

## 3 要交的

最好在 12-13 10:00 前，最晚 12:00。07 的训练 13:38 前后结束 [C09]，我要在那之前读完并放行 [N01]。

1. 验收计划：每条性质一行，写检查脚本的路径与摘要、期望值及其出处、一个通过情形、一个只改一处的不过情形；计划的摘要在第一次运行之前记下 [C30]。
2. 暂停、接续、07 主账本两段起跑这三件事各自的脚本（一次性步骤，冻结摘要，不运行），和演练的原始输出 [N01]。
3. 07 的 P6 与主账本两段的放行材料草稿，照 06 的做法；哪些步骤要等 07 训练结束才能做，列出来 [N01]。
4. 逐步走一遍真实次序的表：每一步谁在跑、读什么、留下什么状态、在哪里会失败、失败丢什么。06 的链此刻停在哪一段有三种可能（第一段还没起、动作账本在跑、某个正幅段在跑），三种都走 [N01]。
5. 第 4 节三个问题的回答 [N01]。

交付后停下。执行等我的放行件 [N01]。

## 4 三个问题

答不了的写"没有找到"，并写你找过哪些目录 [N01]。

1. **训练侧逐记录数组的私封。** 模块草稿第 141 行把它排在科学冻结之前的第一步：每颗训练 ego 的原生误差与位移逐记录数组私封，只交计数、v₀ 分布和摘要 [C17]。你 12-11 的待办表写的是没有找到派发 [C18]。现在有没有做这件事的程序；在哪台机器、要不要卡、三颗各要多久。没有的话，我在 12-13 20:00 前给你派发 [N01]。
2. **顺序对照 O。** 读取器那条线报告，主账本的三类动作里没有 O 的输出 [C19]。现在有没有单独生产 O 的入口。没有就答没有；在我答复之前不要为它写代码，也不要补零 [N01]。
3. **速度。** 第二次回报里三遍的秒数和速度，另折成每秒行数写一行。我要拿它重算 08 的余量，定噪声怎么分卡 [C16]。

## 5 照旧的规矩

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下。第 1 节哪一条与文件或原始输出矛盾，指出文件与行，那一条先不做，其余照做 [N01]。
- 段里显存不够：停下报告，不重跑 [C05]。
- 交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 你自己的检查脚本、替身、构造程序出错：改成新文件名，写明原因，重跑，各版本都留着 [N01]。
- 我读了：等待程序 `code\p7g\waiter.py` 与交接程序 `code\handover\handover.py` 全文，放行件生成程序里定段序的几行，后续段放行件的示例，你最新的观察记录和 07、08 的预计时刻 [C02][C20][C07][C08][C09]。没读：两段主账本的程序本身（06 放行时读过，字节没变），P6 的发出脚本 [N01]。服务器状态都来自你的记录，我没有连服务器，未核实 [N01]。

SUPERSEDED-OK ssh_log.py 本线服务器的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体
SUPERSEDED-OK waiter.py 这里绑定的是 code\p7g 下已放行的那一份；code\p7、code\p7_r2、code\p7f 下的同名文件是早先各版

```access
READ   | pc  | T5\cl1038_wfwomd_mainline_first
READ   | pc  | T5\cl1028_wfwomd_switch_handover_gate
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md
READ   | pc  | T5\cl1033_mtr06_cert_and_wf08_margin
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\wf
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl308_womd_noise_controls_presealing
READ   | pc  | T5\cl443_wayformer_plan_v0_3
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/womd_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
READ   | 241 | /home/thsxw/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1028_FIRST_RETURN_SWITCH_HANDOVER_20261212.md | 30e4fb195d04cf2e25f67b40433938b920a445ffbf918f74969a2786071db958
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C04 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C05 | sha | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 6786557508614f863abb8ef2e08b111941dd615422565868c72c25f20bbb7b8f
C06 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\make_p7g_release.py | 23 | contains "ORDER = [('N1', 0), ('N1b', 0), ('N2', 0), ('N2', 1), ('N1', 1), ('N1b', 1), ('N1', 2), ('N1b', 2), ('N1', 3), ('N1b', 3)]"
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p7f\EXAMPLE_s06_zero_digests\RELEASE_P7_S06_LATER.json | bec39714c0e1f7f33ae5558302871676041092577daac4106d4134335196fdeb
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ETA_0708.txt | 1 | contains "end about 12-13 13:38"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ETA_0708.txt | 2 | contains "end about 12-14 21:59"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 206 | contains "if n and wait(False) is None:"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 180 | contains "== released['_sha256'])"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 99 | contains "return not ours and free >= rule['min_free_mib'], seen"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 107 | contains "return None, 'no release file with sidecar'"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 230 | contains "a segment failed; it is not run again and later segments are not started"
C16 | sha | T5\cl1033_mtr06_cert_and_wf08_margin\MARGIN_S08_01.txt | a9e14724573d4ab2337bdc442a5cecbdb183417c05301ee9273843095ef4c9dd
C17 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 141 | contains "①每颗训练 ego 原生误差／位移逐记录数组私封，只交计数、v₀ 分布、SHA"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\TODO_SERVER_CL992_TO_1229.md | 31 | contains "yes, uncertain which form (no dispatch located)"
C19 | line | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 16 | contains "所列三类未写 order_traj、order_probs、order_top1"
C20 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 3431505206ec72a0a2a28b94f8cc382b61aa485b3333e8d0223158ef59766ba2
C30 | plan | CL1038.M-1:M-6
N01 | nocode | 统筹的决定、要求、范围、推断与阅读说明
N02 | nonacceptance | 此句说明性质与期望值的分工，不是验收条目
```
