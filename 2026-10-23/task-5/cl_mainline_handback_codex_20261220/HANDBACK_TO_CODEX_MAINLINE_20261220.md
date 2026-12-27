# 交接｜把「主线总表」交还给原 Codex 会话：2026-12-19 12:30 到 12-20 10:41 这段时间里做了什么、结果在哪、定了什么
Tier 1 - 这份交接写错，会让你按错的现状给负责人意见；恢复途径：每一条都给了原件，以原件为准，对不上就以原件纠正本文。
Action: none
写于 2026-12-20 10:44，Claude 对话（负责人让我在你额度用尽期间接手「主线总表」）。收件：Codex 会话「主线总表」。负责人转发本件即表示由你接回 [N01]。
本文是交接，不是指令，也不替负责人做任何裁定。凡写“执行方报告”的，我没有连服务器核过；凡写“我未读”的，就是没读 [N01]。

## 0 先读什么（按这个顺序）
1. 假设与推理台账（Google Doc，文档号 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU）末尾：从“2026-12-19”起标有“主线总表（Claude 接手）”的条目。这段时间的每一次交付、裁定和我的错误都逐条记在那里，比本文细 [N01]。
2. 你自己那 96 轮会话的补录：我接手时台账缺 12-16 到 12-19 的内容，负责人同意由我补。补了什么、依据哪一轮，见补录记录 [C03][C04]。请你核一遍有没有把你的意思写错。
3. 我读你会话时做的笔记，和我当时读过哪些原件 [C01][C02]。
4. 本文第 2 节的各条线现状，再看第 4 节的待办。

## 1 负责人在这段时间的裁定（原话都存了档，以存档为准）
- MTR nuPlan 08：07 结束后改到 142 的 GPU1 从头训，不再用 GPU0 的 MIG；Wayformer nuPlan 留出前向改放 MIG [C05]。负责人确认定这件事时没有看过 08 的训练曲线或评测结果 [C10]。
- Wayformer nuPlan 开发集盲终拟合：主机仍是 241；其中 P_diff 的设备由 241 的 CPU 改为 241 GPU0 [C11]。
- Wayformer nuPlan：241 上旧的 CPU 盲拟合包作废、文件保留；留出侧的套用与标签拼接在 241 做 [C14]。留出输入文件与历史缓存在 241 上构建，只把无标签缓存送 142 做前向；留出构建仍要等 Wayformer 自己的 7b 第 13 项签发 [C15]。
- NDPNet 零幅：同意先做四窗鉴别 [C21]。12-20 00:04 要求先做第二轮问询、不急着起草补充说明（原话在台账）[N01]。12-20 00:44 同意先做读表和 10 个窗的严格鉴别 [C32]。
- 读表指令访问块漏了 07 正式账本目录，负责人准许只读该目录 [C33]。
- AutoBot HP07-a05 联合汇总：同意取回，四个条件 [C37]；随后定“六组都取”，五条 [C38]。
SUPERSEDED-OK OWNER_RULING_HP07_A05_SUMMARY_20261220.txt 两份并用：第二份自己写明与第一份的四条并用，不是替代 [N01]。
- 这段时间负责人对工作方式新说的话，原话在台账里：不确定的不要靠记忆，回去查台账和原件；没发出的派发在原件上改，不另建新件；等待和接续放服务器 tmux，不依赖本机；问询包材料要完整并且中立；数学和科学正确是前提，对论文有用的才是最好的 [N01]。

## 2 各条线现状
### 2.1 MTR nuPlan 08（142）
- 我写了重启准备的派发 [C06]，执行会话交付后我做了走查、证据清单和放行件 [C07][C08][C09]。
- 执行方报告：新号已在 142 上挂好自动接续，等 07 结束后从头训。07 是否已结束、08 是否已起步，我没有收到报告 [N01]。
- 待核：08 起步后的第一条记录应当是从第 1 轮第 0 步开始，这一点要对着它的回报核 [N01]。

### 2.2 Wayformer nuPlan 留出线
- 负责人一度怀疑“盲拟合为什么绑在 241 而不是训练所在的 142”。我查了三轮代码和原件，结论与依据都在台账 12-19 18:50 到 22:04 的条目里；最后负责人定了第 1 节那三条 [C11][C14][C15]。
- 我写了设备更改的准备派发 [C12] 和替身演练的批准件 [C13]。批准件在发出前按负责人要求原地改过三次，旧回执保留在同一目录。
- 执行方报告：演练的等待脚本已挪到 241 的 tmux，HP07-a05 进程全部退出后自动起跑。a05 已于 12-20 10:02 结束（执行方报告），演练结果我还没有收到 [N01]。
- 待办：演练结果回来后要核；B 套的放行、解锁和负责人记录要按新摘要重发；第 13 项材料要按 241 重写（科研（9）原来那份是按 142 写的）；241 上 AutoBot 留出线的已转换场景是否还在，没有核实 [N01]。

### 2.3 NDPNet 在 WOMD 上的零幅判据（这段时间花得最多的一条，是辅助实验）
经过，按时间：
1. 243 复放（我写的指令 [C16]）：两片异常行在同条件重放里自己就散开。
2. 第一轮问询：问询包 [C17]，我事前封存的判断（`T5\cl_mainline_ndpnet_zero_sealed_20261219` 目录）[N01]，两份答复与逐题对照 [C18]。两家一致：原判保留，把“程序等价”与“数值可重复”分开。
3. 四窗鉴别（指令 [C20]）：严格确定性设置下，正式程序与零幅路径各起两个新进程。结果两片四个窗都是“各自可重复且彼此逐字节相同”[C22][C23]。我对着 243 的原始输出核过。
4. 五项读表 [C24][C25]：N1 08 的 12 行、N2 06 的 10 行首选不同，全部是分数并列（差 0 到 2 个最小单位），并列就在正式账本里；N2 06 第 17 片异常窗 3 行前 30 帧超过 1e-4 m、首选没变，与翻转不在同一窗；N2 06 对正式账本 3,150,786 行逐字节相同 0 行；邻居上限与这些现象看不出关系。
5. 第二轮问询：问询包 [C26]，我事前封存的分析和补充说明草稿（`T5\cl_mainline_ndpnet_zero_sealed2_20261220` 目录）[N01]，两份答复 [C27][C28]，逐题对照 [C29]。
6. 12-20 00:44 负责人同意后，我写了读表加 10 窗严格鉴别的指令 [C31]。

按登记原文的现状：N1 06、07 的闸 R 满足；N1 08 因 12 行首选不同不过；N2 06 的闸 V 不过；N2 07、08 的零幅没有跑。原判都不改 [C24]。

我现在的判断（是我的意见，不是裁定，理由在对照记录里 [C29]）：
- 不设任何从已见数据得来的新通过线；补充说明取轻量骨架：原判照记；严格设置下两条路径逐字节相同作为程序等价的条件（全部触发窗加约 100 个事先抽定的窗）；超线或首选变化只作触发；并列按每行自己存的分数做无标签标记；数值底用区间算进读数，只决定措辞；失败就记“读数不可得”。
- N2 07、08 的零幅在补充说明冻结之后才跑。
- 正幅读法子集很贵：合同写它是主账的 3.7264 倍 [C41]，三颗主账历史用时 158.735 作业小时 [C40]，我据此推算约 591 作业小时。我建议把它放到 NDPNet 主读给出 H̄、数值底占比已知之后再定。这一条还没有报给负责人定。
- 对论文最有用的两点：正式账本上的并列普查是 NDPNet 主读可重复性披露要用的数；零幅得分变化有不读标签的上界。
- 我的草稿被两家纠正了两处：我按“已发生的翻转”打标，应改为按行自身分数定义；我把“含与不含打标窗”当通过条件，它改变场景总体，只能作描述 [C29]。

到我交接时的进展：
- 读表小节已到本机 [C34]，**我未读、未核**。执行会话先口头报过表三、表四：第 18 片那 1 行是次序对照行，也是并列翻转；第 17 片三行的 9 份结果铺开不聚团、差随帧平滑增大。这些我都没有对原始输出核过。
- 10 个窗的严格鉴别：执行方报告约 12-20 10:15 开跑，约 11:40 做完。结果未到。
- 我答应过负责人、还没做的：读登记与合同里 H 怎样取最大、迁移比的分子分母、收益并列时取哪个的原文（两份答复都列为缺口）。
- NDPNet 主读（T1）在 12-16 的记录里是环境证据不足、尚未获准 [C40]；之后的状态我没有重查。

### 2.4 AutoBot HP07-a05（241，留出多目标的无标签配对）
- 执行方报告：12-19 15:49 到 12-20 10:02 跑完，三颗各约 315 万条，10:05 对账为 CLOSED_OK；受理、执行、对账由科研（11）一个会话代办（负责人 12-19 已批）。没有评分，没有动 Q6，没有读标签 [N01]。
- 联合汇总里是什么：我读了写出代码和算上界的代码，结论记在台账 12-20 10:38 条。它是六组比较、每组 24 个无标签上界，回答“S_k 减基准这个读数在两个版本之间最多能差多少”；计数、最大差、覆盖只在逐颗私有汇总里，没有批准打开 [C35][C36]。
- 负责人已定六组都取 [C38]。取回的结果文件已在本机 [C39]，**我未读、未核**。
- 待办：核这份结果；含旧组合的两组如果是空的，申请原文要求“报覆盖、保留缺口”[C35]，而覆盖在私有汇总里，届时要先读那部分代码再给负责人意见；正式评分用哪个版本，我没有查，要对着冻结的留出方案原文核清楚再解读上界。

### 2.5 DenseTNT K6 a03（241）
执行方报告：12-20 10:06 发号，10:15 转送关闭，数据准备 981 秒，约 10:26 开始算第一组；按每组 1,113 到 1,285 秒推算 107 组约 33 到 38 小时。首组实测计时我没有收到 [N01]。

### 2.6 一份我不确定来历的文件
`cl_mainline_supp_241_hp07a03_20261219` 目录下有一份给科研（11）的补充指令 [C43]，文件时间在我接手之后，但不在我的工作记录里，格式也像你的。请你自己确认它是不是你写的、发没发出去 [N01]。

## 3 我在这段时间犯的错（免得你沿用）
都记在台账里，这里只列类型 [N01]：
- 没读代码就给建议：Wayformer 盲拟合的主机与设备问题上先后说错八处；HP07 联合汇总那次，我自己写着“没读完写出代码”仍给了“同意取回”，被负责人批评“这是一个科学问题，你怎么能这么马虎”。
- 访问块漏目录两次（06 权重目录、07 正式账本目录），两次都让执行会话停下。
- 没看钟就写时间，三次。
- 把 60 帧口径的数当成登记范围（WOMD 上是前 30 帧）说给负责人。
- 第一轮问询包漏了已知的分数差最大值和聚合公式，使一份答复提出了与记录不符的门限。
- 草稿里的设计错误两处，见 2.3。

## 4 待办，按对论文的重要性排
1. HP07-a05 取回的上界 [C39]：核对并读出含义。这是主线。
2. Wayformer 替身演练结果、MTR 08 起步记录、K6 a03 首组计时：到了就核。都是主线。
3. NDPNet 读表小节 [C34] 与 10 窗严格鉴别的结果：核完再决定补充说明写不写、怎么写。10 个窗里出现任何一个不是“各自可重复且彼此相同”，先报负责人，不往下写。这是辅助。
4. 补充说明若要写：草稿过闸后按负责人的常规送跨家族终审，再交负责人冻结；冻结后才跑 N2 07、08 零幅。
5. 更早提过、负责人没有答复的：台账里几条假设的回写、研究日志和写作备忘的更新 [N01]。

## 5 我用过的工具与做法
- 我不连服务器，服务器状态全部来自执行会话的回报和它落在本机的原始输出。
- 给执行会话的文件都过了 v6 提交门和访问块检查，回执在各自目录；检查纪律用 v4 [C42]。
- 封存件只给摘要、不给路径，答复回来后才公开；两轮的封存件现在都已公开，位置见 2.3；提交门不读带封存字样的路径，所以这两份没有进声明块，摘要在台账里 [N01]。
- 问询是让一个 Claude Code 会话调两家接口做的；接口密钥不写进任何文件、日志或对话。

## 6 文件清单（摘要见声明块，由脚本从原件算出）
- [C01] `T5\cl_mainline_claude_takeover_20261219\NOTES_TAKEOVER_READING_20261219.md`
- [C02] `T5\cl_mainline_claude_takeover_20261219\NOTES_PART2_FILES_READ_20261219.md`
- [C03] `T5\cl_mainline_claude_takeover_20261219\backfill\BACKFILL_RECORD_20261219.md`
- [C04] `T5\cl_mainline_claude_takeover_20261219\backfill\LEDGER_RECORD_F_20261219.md`
- [C05] `T5\cl_mainline_mtr_nuplan08_gpu1_20261219\OWNER_MTR08_GPU1_AND_WF_MIG_20261219.txt`
- [C06] `T5\cl_mainline_mtr_nuplan08_gpu1_20261219\DISPATCH_MTR_NUPLAN08_GPU1_RESTART_PREP_20261219.md`
- [C07] `T5\cl_mainline_mtr_nuplan08_gpu1_release_20261219\RELEASE_MTR08_GPU1_A0002_20261219.md`
- [C08] `T5\cl_mainline_mtr_nuplan08_gpu1_release_20261219\WALK_MTR08_GPU1_A0002_20261219.md`
- [C09] `T5\cl_mainline_mtr_nuplan08_gpu1_release_20261219\EVIDENCE_MTR08_GPU1_A0002_20261219.md`
- [C10] `T5\cl_mainline_mtr_nuplan08_gpu1_release_20261219\OWNER_MTR08_NO_CURVES_20261219.txt`
- [C11] `T5\cl_mainline_wf_nuplan_pdiff_device_20261219\OWNER_WF_BLINDFIT_HOST_AND_PDIFF_DEVICE_20261219.txt`
- [C12] `T5\cl_mainline_wf_nuplan_pdiff_device_20261219\DISPATCH_WF_NUPLAN_BLINDFIT_PDIFF_CUDA_PREP_20261219.md`
- [C13] `T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\APPROVAL_WF_NUPLAN_PDIFF_CUDA_REHEARSAL_20261219.md`
- [C14] `T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_OLD_CPU_PACKAGE_AND_APPLY_HOST_20261219.txt`
- [C15] `T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_HELDOUT_BUILD_HOST_20261219.txt`
- [C16] `T5\cl_mainline_supp_243_replay_20261219\SUPP_KEYAN11_243_NDPNET_REPLAY_20261219.md`
- [C17] `T5\cl_mainline_ndpnet_zero_consult_20261219\PACKET_NDPNET_ZERO_CRITERION_20261219.md`
- [C18] `T5\cl_mainline_ndpnet_zero_consult_20261219\REVIEW_OF_ANSWERS_20261219.md`
- [C20] `T5\cl_mainline_supp_243_fourwin_20261219\SUPP_KEYAN11_243_NDPNET_FOURWIN_20261219.md`
- [C21] `T5\cl_mainline_supp_243_fourwin_20261219\OWNER_FOURWIN_20261219.txt`
- [C22] `T5\cl1329_keyan11\ndp243\fourwin\result\s17\compare.json`
- [C23] `T5\cl1329_keyan11\ndp243\fourwin\result\s18\compare.json`
- [C24] `T5\cl1329_keyan11\ndp243\fourwin\result\tables\tables.json`
- [C25] `T5\cl1329_keyan11\ndp243\fourwin\CAP_JOIN_01.json`
- [C26] `T5\cl_mainline_ndpnet_zero_consult2_20261220\PACKET_R2_NDPNET_ZERO_CRITERION_20261220.md`
- [C27] `T5\cl_mainline_ndpnet_zero_consult2_20261220\response_fable\RESPONSE_FABLE_R2.md`
- [C28] `T5\cl_mainline_ndpnet_zero_consult2_20261220\response_gpt\RESPONSE_GPT_R2.md`
- [C29] `T5\cl_mainline_ndpnet_zero_consult2_20261220\REVIEW_OF_ANSWERS_R2_20261220.md`
- [C31] `T5\cl_mainline_supp_243_tables2_20261220\SUPP_KEYAN11_243_NDPNET_TABLES2_20261220.md`
- [C32] `T5\cl_mainline_supp_243_tables2_20261220\OWNER_TABLES2_20261220.txt`
- [C33] `T5\cl1329_keyan11\OWNER_RULING_TABLES07_20261220.txt`
- [C34] `T5\cl1329_keyan11\TABLES243_SECTION_KEYAN11_20261220.md`
- [C35] `T5\cl1307_keyan10\REQUEST_HP_CL1307.md`
- [C36] `T5\cl1329_keyan11\hp07\a05\FIELDS_HP07_A05_JOINT_SUMMARY_20261220.txt`
- [C37] `T5\cl1329_keyan11\OWNER_RULING_HP07_A05_SUMMARY_20261220.txt`
- [C38] `T5\cl1329_keyan11\OWNER_RULING_HP07_A05_SUMMARY_20261220_02.txt`
- [C39] `T5\cl1329_keyan11\hp07\a05\BOUNDS_HP07_A05_20261220.md`
- [C40] `T5\cl1298_ndp_v_scope\DECISION_CL1298_NDP.md`
- [C41] `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md`
- [C42] `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md`
- [C43] `T5\cl_mainline_supp_241_hp07a03_20261219\SUPP_KEYAN11_241_DENSE_MTR_20261219_r2.md`

```claims
C01 | sha | T5\cl_mainline_claude_takeover_20261219\NOTES_TAKEOVER_READING_20261219.md | c20ef4fb62114c5cacdc1f1cf55a413845ccd54eae7195e004cb7481898c416a
C02 | sha | T5\cl_mainline_claude_takeover_20261219\NOTES_PART2_FILES_READ_20261219.md | 7401b68bfcc46a74ef86d78a01d0da9de3e7f260ee719d0a1334a1dcc37758e2
C03 | sha | T5\cl_mainline_claude_takeover_20261219\backfill\BACKFILL_RECORD_20261219.md | 98d2e01476e961dd60601490c87316e6e52e35bebffa1c2eb35d45c046b3c4ab
C04 | sha | T5\cl_mainline_claude_takeover_20261219\backfill\LEDGER_RECORD_F_20261219.md | 910e48a089c8c87248c8394fd252033e727291d41a0d44cd8043c99cccad776f
C05 | sha | T5\cl_mainline_mtr_nuplan08_gpu1_20261219\OWNER_MTR08_GPU1_AND_WF_MIG_20261219.txt | 059b068f0c46e80494d7c0b30d79ffa45f160f0f09154bb99e06fa10bc174b0c
C06 | sha | T5\cl_mainline_mtr_nuplan08_gpu1_20261219\DISPATCH_MTR_NUPLAN08_GPU1_RESTART_PREP_20261219.md | c50a3c7083d20a23de5ed780c51f93cae845f17ca58b8c8624c78c07d7724df7
C07 | sha | T5\cl_mainline_mtr_nuplan08_gpu1_release_20261219\RELEASE_MTR08_GPU1_A0002_20261219.md | f56e04dcc850b6e21c02235303d4dc2e98941a3e4927192d0fb06fb4bee6075d
C08 | sha | T5\cl_mainline_mtr_nuplan08_gpu1_release_20261219\WALK_MTR08_GPU1_A0002_20261219.md | 353567a4b2d1a5dae6400c73261caca81342c8b26f93b3f672b0ce9fdd1a1d9d
C09 | sha | T5\cl_mainline_mtr_nuplan08_gpu1_release_20261219\EVIDENCE_MTR08_GPU1_A0002_20261219.md | f737d31013b4b1a4aedbe138456eac5e509ad341ca14c94e276096c07d8f4bd4
C10 | sha | T5\cl_mainline_mtr_nuplan08_gpu1_release_20261219\OWNER_MTR08_NO_CURVES_20261219.txt | b6f5fe4fb3c2f0bf18b27aa649e82cde7772d80f278720db97fdc7c0e2c8d6fa
C11 | sha | T5\cl_mainline_wf_nuplan_pdiff_device_20261219\OWNER_WF_BLINDFIT_HOST_AND_PDIFF_DEVICE_20261219.txt | 0ea7fac3d22731ca3dfdbd03e5ba39bce5095a68199f30c4202327dfe1c6b504
C12 | sha | T5\cl_mainline_wf_nuplan_pdiff_device_20261219\DISPATCH_WF_NUPLAN_BLINDFIT_PDIFF_CUDA_PREP_20261219.md | 5f75284c1bf2d323e9f71e22bf768626aefb452a1af5381d1e32f5861f0bd3b2
C13 | sha | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\APPROVAL_WF_NUPLAN_PDIFF_CUDA_REHEARSAL_20261219.md | e4c82227e6d73d0d56110c632431a171a8162e089cbab0a7e7ddae2fd1fdd63b
C14 | sha | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_OLD_CPU_PACKAGE_AND_APPLY_HOST_20261219.txt | f9d58e89bea1493aaa3e8d01ff05fcfc278a32556f41d15fd7daa1261d8d5f14
C15 | sha | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_HELDOUT_BUILD_HOST_20261219.txt | 5eecc9f7043c7e2afc8711fd8278b8ad04453f68a93dc89c6cec05c891eb7d97
C16 | sha | T5\cl_mainline_supp_243_replay_20261219\SUPP_KEYAN11_243_NDPNET_REPLAY_20261219.md | fc069b97c68176096f50ef97962c442af282ebac1363c7163993181bd0485c84
C17 | sha | T5\cl_mainline_ndpnet_zero_consult_20261219\PACKET_NDPNET_ZERO_CRITERION_20261219.md | d3f75bedef788f274f3d1245ae46f8b4fc86516a0ce182161f9da8b0aa64134f
C18 | sha | T5\cl_mainline_ndpnet_zero_consult_20261219\REVIEW_OF_ANSWERS_20261219.md | 1d81d5b5a725f38cfdd1a2a6e7bf45c5751c3a4f1a916a07af8f5712e3a9b2a2
C20 | sha | T5\cl_mainline_supp_243_fourwin_20261219\SUPP_KEYAN11_243_NDPNET_FOURWIN_20261219.md | aab9520c46d3fceb07624e3138f2902d06ea2361b524c59a2e16af691cc357a4
C21 | sha | T5\cl_mainline_supp_243_fourwin_20261219\OWNER_FOURWIN_20261219.txt | ccd9502ef8275f1389aef9bc19dcc7477b45fbac1f6d69697bca9dcfc3281c59
C22 | sha | T5\cl1329_keyan11\ndp243\fourwin\result\s17\compare.json | 1c9577da97fd41bf7dc68e59a468b8b2b76fc2cc2b03123efa3fbf8a36e21da6
C23 | sha | T5\cl1329_keyan11\ndp243\fourwin\result\s18\compare.json | 50e582334477d2b2249e32869aa7c3f4c7916ff0ab0136fd8b3c5e6f02f36ac5
C24 | sha | T5\cl1329_keyan11\ndp243\fourwin\result\tables\tables.json | bd8f351c848351e3ac39d39ab743825c9940f2d2ea89d101caab2c5f5edf1f53
C25 | sha | T5\cl1329_keyan11\ndp243\fourwin\CAP_JOIN_01.json | 90af91ecb983e6671321111a2be975976210cc08e1519dd6922a4cb12f4eab3e
C26 | sha | T5\cl_mainline_ndpnet_zero_consult2_20261220\PACKET_R2_NDPNET_ZERO_CRITERION_20261220.md | e8b26ef22c010c9fb22e954eb52c0e919769a7a4e72c139e83ce1ab8c9e18568
C27 | sha | T5\cl_mainline_ndpnet_zero_consult2_20261220\response_fable\RESPONSE_FABLE_R2.md | 0c99c3e85d88db4abe2193281aeadc1a532788ae3d7d067b38f5453ec3dc87e5
C28 | sha | T5\cl_mainline_ndpnet_zero_consult2_20261220\response_gpt\RESPONSE_GPT_R2.md | 66cc4a5135bf93cc22ef821b24e4065c11be5eee016bb6311cfa6c96f8dbfc7d
C29 | sha | T5\cl_mainline_ndpnet_zero_consult2_20261220\REVIEW_OF_ANSWERS_R2_20261220.md | 2bbd59c4ed7b96ba02467ab4ad1b9564ca9c15b9cb437d99768837ac46cf9caa
C31 | sha | T5\cl_mainline_supp_243_tables2_20261220\SUPP_KEYAN11_243_NDPNET_TABLES2_20261220.md | 6f176f4151c1c73fd412caa3a9f35b8d99bb725877f3301972a34f36d60adb76
C32 | sha | T5\cl_mainline_supp_243_tables2_20261220\OWNER_TABLES2_20261220.txt | 0d383c776ad353ff1928bff09f052f42cf59ae9d6259b5d795bf097c24fe0212
C33 | sha | T5\cl1329_keyan11\OWNER_RULING_TABLES07_20261220.txt | 8a439a22e5f2b2616e60e466a9614157cca2e4283bd0cb6ec240f61fcdb9a4f0
C34 | sha | T5\cl1329_keyan11\TABLES243_SECTION_KEYAN11_20261220.md | d5ce83147ba550af61c7695e8c31edea9ae01b59f3a7e02cf46356155957d275
C35 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C36 | sha | T5\cl1329_keyan11\hp07\a05\FIELDS_HP07_A05_JOINT_SUMMARY_20261220.txt | e76aa49962f996ddae36b17c60fae43ffa8f0a5a86a8da590ba355433803add6
C37 | sha | T5\cl1329_keyan11\OWNER_RULING_HP07_A05_SUMMARY_20261220.txt | b02a88d6d89a4aa6a62357766d2e3be41b47e526823c48c499dac4ec066d4f72
C38 | sha | T5\cl1329_keyan11\OWNER_RULING_HP07_A05_SUMMARY_20261220_02.txt | 9e5f07b72523b1e9b7078db0187de7563f5dd077ec3eb1b7437250c38166833d
C39 | sha | T5\cl1329_keyan11\hp07\a05\BOUNDS_HP07_A05_20261220.md | 9310531b133a128c210310bdaad50faa32a896d65c3417ebb7bbe44b40741b07
C40 | sha | T5\cl1298_ndp_v_scope\DECISION_CL1298_NDP.md | 2bf0634de1a56b0e9b34207205038cd1fc5752441f86bdf2479c35b72bab5012
C41 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C42 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C43 | sha | T5\cl_mainline_supp_241_hp07a03_20261219\SUPP_KEYAN11_241_DENSE_MTR_20261219_r2.md | d318e7b4bb199411e2fdd15b39b1bf84453f92fe2f20d52a0fff66cf3cfcb3b1
N01 | nocode | 交接方的经过说明、执行方报告的转述、未核项与待办，不是对代码或数值的断言
```
