# 交接：统筹会话「科研（7）」交给「科研（8）」（2026-12-12）[N01]

Tier 1 - 判错的代价是新统筹沿用错的状态、错的排卡或错的假设去把关和排卡；恢复途径：每条都指回原件，未核的标明未核，新会话开场先复盘、再动手 [N01]。
Action: none
写于 2026-12-12 17:51，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [C01]。
新会话名：**科研（8）**。本件旁边存了台账快照，范围是 12-11 15:30 至 12-12 17:39 [C02]。

负责人对本会话的评价是："上下文压缩过了很多次，然后你也犯了很多错误和愚蠢的安排，很多东西你也都没有核对"[N02]。所以本件不只是交接，第 5 节列出开场复盘要回答的问题。科研（8）不要把本件的判断当结论，每一条都要回到原件去核。

## 0 开场顺序（第一轮就做，不要先处理新交付）

1. 真正调用 `research-core` 和 `claude-science:analysis` 两个技能。负责人每轮都会这样要求，不能只说"已加载"[N03]。
2. 读台账 Google Doc `10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU`：
   - 至少读 12-11 15:30 以后的全部条目；本件旁的快照就是这一段 [C02]。
   - 再往前，读负责人 12-11 的裁定：记忆文件 `/areas/research-lines-status-1211.md`，以及裁定快照原件。
3. 再读：
   - 本件；
   - 倒排表 `T5\cl1011_schedule_and_handoff_keyan_7\SCHEDULE_TO_1229_20261211.md` [C03]；
   - 上一份交接 `HANDOFF_CL1011_KEYAN_7.md` [C04]。
4. 开场白给负责人一份**复盘报告**，内容按第 5 节。每条标已核、未核或推断，未核的写出原因。复盘之后，再处理第 3 节的待发件和新交付。
5. 研究日志 Google Doc `13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk` 欠两节，补写时照前面各节的格式：
   - 科研（6）任期（12-07 18:50 至 12-11 15:33）一直没有日志节 [N04]；
   - 科研（7）这一节，由本会话交接前补上；补上与否，以日志里实际有没有为准。

## 1 工作位置与工具

- T5 = `D:\Codex\2026-10-23\task-5`；在设备 shell 里是 `$HOME/mnt/task-5` [N05]。
- 写作备忘：Claude Doc `Af3Saeu6RKAd7zqG6XbQJV`；记忆文件 `/areas/paper-writing-notes.md` [N05]。
- 每份发给执行方的件，提交前依次过：
  - `cl834_reviewer_dispatch_conflict_check/access_block_check.py`（0 拒）；
  - `cl836_reviewer_superseded_check/superseded_check.py`（0 拒）；
  - `cl958_reviewer_tools_v6/r3/gate_all.py <件> --t5 .`，并带上本地稿摘要参数，用法照本会话各次门记录 [N06]。
  交出去的摘要用"填时后"的那个 [C01]。
- 写 claims 时容易被拒的几处：
  - 正则或 contains 里的 `|` 要写成 `\|`；
  - 每个十六进制摘要所在的行都要绑定一条 claim；
  - "必须失败"的句子要挂 `plan` 类 claim；
  - 让执行方运行或写入的件必须有访问块；
  - `RUN` 行的主机要写成脚本实际运行的主机（例如 241），不能写 pc [N06]。
- 本会话的工作目录是 `cl1020_mtr_resume_release`，本件放在 `cl1021_handoff_keyan_8`。下一个空编号是 cl1022 [N07]。

## 2 负责人今天（12-12）的裁定，原话快照

- 11:05：118 GPU1 可以先测一次；预先签字 MTR 08 在 MIG、07 在 GPU1 开训 [C05]。
- 12:21：MTR nuPlan 的评估全部改到 118 的两张 4090；07、08 加服务器端自动续训 [C06]。
- 14:11 和 14:13：139 删除已获批（13:09 在主频道批的）；14:13 是对前一条的更正 [C07][C08]。
  - 删除规矩另见补充 25：服务器上的删除，必须有负责人写明主机和路径的原话 [C09]。
- 15:19，四条：
  - MTR nuPlan 处置采纳；
  - 241 GPU0 先给多对象；241 GPU1 在 12-13 07:00 前布防拟合结束后的下一项；
  - 142 上 lab drive 断线造成的停训，不列为可自动续的停因；
  - 每张卡都要有"当前任务结束前已布防的下一项"[C10]。
- 15:54：241 GPU1 允许共卡（判据是峰值加余量）[C11]。其中"共卡太慢就改回严格等卡空"一条，已被 17:36 取代。
- 17:36：241、133、139 不再为其他用户让步：
  - 只留防爆显存的硬门；
  - 每张卡上的任务无缝衔接；
  - 显存不够下一项时，提前定好对策；
  - 133 上 MTR 给 DenseTNT 08 让卡照旧 [C12]。
- 12-11 19:27（仍然有效）：噪声不拖主线读数，但不删，只后移——"先把论文主线，结论主句给做好，再补充辅助实验"[C13][C14]。

## 3 待发、待定、发没发不确定的件

**未发：**
- 补充 33（多对象 WOMD 第 3 项改用账本的 128 排法，另加两条），**等负责人同意甲**。收件方是交付 `T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md` 的会话 [C15][C16]。

**发没发不确定（科研（8）先问负责人，或看执行方后续交付里有没有引用）：**
- 补充 34（241/133/139 不让步）：甲节给 Wayformer WOMD，乙节给 MTR WOMD [C17]。
- 放行件 32（Wayformer 输入核对、R 门改按前 30 帧、06 后续段串跑）[C18]。
- 上午的几件。台账 12:24 条写"均待转发"，之后执行方是否照做，本会话没有核：
  - 补充 CL1017-19、20、21 [C19][C20][C21]；
  - 放行件 CL1017-20 [C22]；
  - 自动续训放行件 CL1017-21_RESUME_0708 [C23]。

**本会话欠下、还没写的：**
1. 多对象 WOMD 开标签前的 WALK、EVIDENCE，以及交负责人签的标签访问签字单。这是 15:19 第 2 条要求的，要等补充 33 的 v4 交付之后才能写 [C10]。
2. Wayformer WOMD 的构造／伪真值核对。我在放行件 32 第 4 节写了"由我另派给读取线"，还没派 [C18]。
3. 多对象留出集那一次读取的派发（12-11 交接第 3 节第 4 条），本会话没写 [C04]。
4. 241 GPU1 第一段显存对策的第三种情况："开了 `expandable_segments` 也装不下"。要等补充 34 甲节的测量数出来再定 [C17]。
5. 139 跑完全部段之后的下一项。执行方会先报预计结束时间，估计 12-14 22:33 至 12-15 01:10 [C24]。133 前四项之后接曲线段的安排写在补充 34 乙节 [C17]。
6. MTR nuPlan 留出集（含证书）能不能在 12/29 前完成，要用 4090 的实测生产速度重算。12:24 条的推断是快支 12-23、慢支 12-27/28 [N08]。
7. 定时任务：12-13 21:00 提醒负责人，让 MTR 会话读 MTR nuPlan 08 在 MIG 上的首轮速度。这个提醒挂在科研（7）会话里，换会话后可能不会触发 [N09]。

## 4 各线现状（全部是执行方报告或本会话的把关记录，现场都没有在服务器上核）

- **Wayformer WOMD（241 GPU1；训练在 142）**
  - P6 和 CPU 预检已过；P7 第一段挂在第一版等待程序（PID 260014）上，等 nuPlan 拟合退出。门槛已换成 27,536 MiB [C25][C26]。
  - 17:11，另一位用户占 8,824 MiB。执行方推算：拟合退出后空闲约 23,300 MiB，低于峰值，第一段起不来（执行方报告，未核）[N10]。
  - P5X 已完成：3,150,786 个动作，INDEX 64cd34cf… [C26]。这个动作数与 MTR WOMD 核对 T 时 N2 的行数相同 [C24]。
  - 第二批 B 部分已交，彩排 63/63 [C26]。
  - 每颗种子约 3,957 万行前向。按 142 上最慢的彩排速度，一颗约 47 小时 [C26]。
  - WOMD 模块 v0.4 还是草稿，读真值（P9）之前必须冻结并由负责人签字 [C27]。
- **Wayformer nuPlan（policy31，241 GPU1）**
  - 第一轮拟合 13:33 起跑。倒排表估 18–38 小时 [C28][C03]。
  - 之后依次是 D2、暴露普查、盲终拟合（11–21 小时）、7b（12–36 小时）、受保护构建、留出前向 [C03]。
- **MTR nuPlan（118 两张 4090；训练在 142）**
  - 06 正式账本 16:19:23 起跑。16:54 做到 790,804 / 2,563,170 个动作，执行方估计 18:10–18:20 跑完；证书账本估计 12-13 05:00–05:30 跑完 [C29]。
  - 06 的噪声 12 份作业已放行并放置，队列 r3 规定四份正幅都要等 V 和 R 都通过 [C29][C30]。
  - K4 约 12-13 01:30 在 GPU0 上跑，排在 DenseTNT 08 训完之后；K4 不过，噪声只在 GPU1 上跑 [C29]。
  - 07、08 的训练和自动续训在 142 上，当前状态本会话后段没有核 [C22][C23]。
- **MTR WOMD（133、139）**
  - 登记算法版的噪声队列已经挂好，核对 T 全量 0 行不同 [C24]。
  - 08 证书估计 12-13 05:15 至 07:48 让卡 [C24]。
  - 07 的 float32 旧段已作废，挪进作废目录 [C24]。
  - 06 证书的整份验收回执还没见到 [N11]。
- **NDPNet（243）**
  - 噪声等待程序 r36 在 tmux `ndp_noise_cl1017_36`（PID 3887470）里，等 07 验收通过、卡上只剩 08 才起 [C31][N11]。
  - 07 账本当时做到 4,832 / 5,858 窗（执行方报告）[N11]。
- **DenseTNT 08**
  - 在 118 GPU0 上训练，约 12-13 01:30 训完 [C29]。
  - 主账本由服务器端等待程序接到 133 GPU0 [C32]。
  - MTR 在 133 上遇到 DenseTNT 进程就让卡 [C12]。
- **AutoBot WOMD 多对象（241 GPU0）**
  - 停在派发 29 的第 3 项：单动作组合逐窗重现账本，08 有 1 个窗口差 1.171 mm [C33][C16]。
  - 补充 33 等负责人定 [C15]。
  - 开发集阶段的设计缺陷记在台账 12-11 18:16 条：k=1 锚点 K6 带的上端 4.373 已大于 Δ，读出阴性在设计时就不可达 [C02]。

## 5 复盘：开场白要回答的问题（科研（8）先核原件，再写结论）

1. **主线有没有跑偏？**
   - 对每个模型 × 数据集，列出到"论文主句读数"（主线那一次读真值）还差哪些步、各步在哪张卡上、最早何时完成。
   - 与 12/20 收主要实验、12/29 硬截止比较 [N12]。
   - 噪声、大幅度曲线、多对象这些辅助实验，有没有占掉主线要用的卡或人力（违背 12-11 19:27 的原则）[C13]。
2. **每张卡的时间线**：241 GPU0/GPU1、133、139、118 GPU0/GPU1、142 GPU1/MIG、243。逐卡写出：
   - 当前任务及其预计结束时间；
   - 已经布防的下一项；
   - 有没有空档；
   - 17:36 不让步规则有没有落实到等待程序里。
   - 负责人 12-11 23:36 就要过这张表，本会话一直没有出完整版 [N13]。
3. **241 GPU1 超载。** 这张卡上排着：
   - nuPlan 拟合；
   - Wayformer WOMD P7 主线（第一段、第二段）；
   - 盲终拟合、7b、留出前向；
   - Wayformer WOMD 噪声（每颗约 3,027 万行正幅，含零幅核对共约 3,957 万行）[C26][C03]。
   要回答：怎么分卡。零幅 V 门能核出跨卡差异，可以作为把噪声挪到别的 5090 上的依据（推断，要核那道门的代码）[N14]。
4. **MTR nuPlan 留出集与 12/29。** 用 118 的实测生产速度重算，带建议给负责人 [N08]。
5. **Wayformer WOMD 能否在 12/29 前完成主线读取。** 要看四件事：
   - 08 何时训完：倒排表估 12-14 至 12-15，未计甲方占卡 [C03]；
   - P7 能否起跑；
   - 模块 v0.4 冻结与签字；
   - 读取器何时就绪 [C27]。
6. **NDPNet、DenseTNT 的主线读取链**：合同、读取器是否就绪。倒排表写的是"不确定"[C03]。
7. **核对本会话的错**（第 6 节）有没有留下没收拾的后果：
   - 发出去的件里有没有自相矛盾；
   - 有没有未核的前提被执行方当成事实在用。

## 6 本会话（科研（7））今天犯的错

以下按台账和本会话记录整理，科研（8）应再核原件 [C02]。

- **11:00：** 答复 18 允许 GPU1 与 MIG 合用于评估，答复前没读 CL824 r2。11:12 又把一条预防性条文当成"不能合用"的证据，被负责人纠正：没测过就不能下结论 [C02]。
- **14:07–14:12：** 只在 T5 里找批准记录，没查主频道，把 139 已获批的删除写成"未获批"；14:14 更正 [C02][C08]。
- **15:52：** 派发 30 的访问块漏了 142、241 路径与 CL807、CL308、模块草稿，执行方因此停下 [C02]。
- **16:17–16:41，Wayformer P7 放行件来回改：**
  - 没读完执行方的补充 01，就建议"用第一版、不用 r2"；
  - 随后发了 R2，可执行方已经放置了 R1 的文件；
  - 最后补充 30c 又改回第一版，R2 作废 [C02][C34]。
- **NDPNet 噪声：**
  - 补充 34 写了"推算晚于 12/27 就停"，这会在刚起步时就停下，后由补充 36 改正 [C35]；
  - 补充 33 没算噪声总工时 [C02]。
- **补充 28** 漏了 N2 的 0.01 m [C02]。
- **MTR nuPlan 噪声：** 我审第二版队列时，没发现 N2 正幅不等 R 门；是执行方在放置前自己查出来的 [C30]。
- **放行件 31** 没写清 R 门比哪几帧，执行方按 CL807 的做法比了全部 60 步，比模块第 142 行注册的前 30 帧要严；在 32 才改正 [C18]。
- **派发 29** 没有预见到批排法对重现检查的影响，也没有核查第 4 节第二项检查会不会在开标签之后才因同样的原因停下 [C16][C15]。
- **241 GPU1 门槛：** 28,000 MiB 的余量是判断，不是实测；也没有预先考虑别的用户占用会变化、要不要让步，直到负责人 17:36 定下规则 [C12]。
- **白天的卡位空档：** 139 空了约 10 小时、133 空了约 5 小时；MTR WOMD 08 训完后，241 GPU1 没有布防下一项。负责人 13:10 和 13:18 批评过（记忆文件里有记录）[N13]。
- **审查工具：** 多次因为标注问题被拒（漏访问块、摘要没绑定、`|` 没转义）。这些不影响内容，但耗时 [N06]。

## 7 本会话没核、没读的（科研（8）需要时先读）

- 142 现场：WF07（MIG）和 WF08（GPU1）的训练进度，MTR 07/08 何时开训，b1 测量（MIG 与 GPU1 的评估输出比对）[N15]。
- 241 GPU1 拟合的进度与预计结束时间；另一位用户当前的占用 [N10]。
- DenseTNT 08 的训练和账本状态；118 GPU0 在 K4 之后的排队，见补充 31 [C36]。
- 第 3 节列的件实际发没发。
- MTR WOMD 06 证书的最终验收回执 [N11]。
- Wayformer 的 p7f 代码：只读了等待程序和 `action_ledger.py` 相对上一版的 diff。`noise_wf.py`、输入核对、`make_p7f_release.py` 都没读全文 [C26]。
- 多对象 v3 代码只看了 `w_chain3.sh` 的等待段 [C16]。

```claims
C01 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C02 | sha | T5\cl1021_handoff_keyan_8\LEDGER_SNAPSHOT_20261211_1530_20261212_1739.txt | 221d8adb676c851158f5b82e05188f2d63f5a9e6d4dc8428f13e05fd3268da72
C03 | sha | T5\cl1011_schedule_and_handoff_keyan_7\SCHEDULE_TO_1229_20261211.md | 05f5bf6976ab6d5581420e4e38cce96609fd1b077eadb9f87ec4f2326c00f1c7
C04 | sha | T5\cl1011_schedule_and_handoff_keyan_7\HANDOFF_CL1011_KEYAN_7.md | 0c25d3cc10dfb332311537eafbdd773e89b74e14eefaa246e4de71842d650754
C05 | sha | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261212_1105_118_AND_PRESIGN.md | c15474d5ea9820387b2f6a1f0b760741f7b4830c3df236e0358fc49bd30b8b22
C06 | sha | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261212_1221_4090_RESUME.md | cfc9106efffc8cd4974c55032233720d6712549abecde3a90514f011bdd7939d
C07 | sha | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261212_1411_139_DELETE.md | f36712bae4fcec6355a611514dad0eb821423d75f21278bafa7f3a5aacb923fc
C08 | sha | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261212_1413_139_DELETE_CORRECTION.md | b9854025189ee7ebcb35f871be7b359de0dc3d2fc795de6f46d2d2a47ee6a940
C09 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_25_SERVER_DELETE_RULE.md | 9998a9f460b47f5cfc41ca4eb952062c3d807a6a52b35948ca4b326e9ab3b731
C10 | sha | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1519_FOUR_RULINGS.md | 9b57ce669b70334530f57b514ef20571859b0c14804b86ebe3912200a64404eb
C11 | sha | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1554_241GPU1_SHARE.md | 5ad5c0aff51db8a367800a9683d6073c86a612dad4cbd6b529129c74b3f94851
C12 | sha | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1736_NO_YIELD.md | 262baa8857be0343f06cf13d66acee9aab60af51c72e9fa3e42a3893d508bab5
C13 | sha | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 3c191ecec23015117863cb4b0025518af932492e164668ba0cad8f3aaee7e000
C14 | sha | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4
C15 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_33_MULTIOBJ_WOMD_CHECK_LAYOUT.md | d014b0df629f3f0621752ed437bd9cf6d0f047546dfba16358ba693e4e6f609c
C16 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\STOP_CL1020_29_01.md | f707f7e4cebcdc911a1342d3eaaacdda4cd44d9100e30438b9909b23ec9f9960
C17 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 03b967d1d27a7965a156cc7bfa2d781cfea853840c69b936c4d3b985c6464765
C18 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1020_32_WFWOMD_INPUT_GATES_AND_CHAIN.md | f35e0d665d4f11ecc598ffd8be44cccec1d6b81c2c63683b1c797f6810f7812d
C19 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_19_MTR_NUPLAN_EVAL_CARD_AND_CHAINS.md | 3d9dd5b77378871a11792e3cb6a1da3221e93300dd71c3430c70c7442505ddc6
C20 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md | fd62a9275a51a24be21ee714b0f857b22c3767ba89187ee5490a538955325608
C21 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | aa6112f5b565a8c8ab63d6ec0cdf54217ead4e07ca3742673ca9a53d6e98c2f4
C22 | sha | T5\cl1017_ndp08_243_and_118_reuse\RELEASE_CL1017_20_MTR0708_TRAINING.md | e1e65425563191422ebbb74e9b18704f74666a16b22f9e47abac8047c7040d5c
C23 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_RESUME_0708.md | a8afdb2cd09913188a2551205d59c8391f06ce91b5b78b83c1adfdb51622ac3c
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP35_NOISE_REG_RECORD_20261212.md | 6a44d46f957fef25eb02f0ed3fdc309331681e6f4ddd1a43cba45e70aebca898
C25 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1020_31_WFWOMD_P5X_P7_THRESHOLD.md | be2e58df1ad1d8d3c83f06c96a2e1a13cea3461d5073266462154e413edc45f7
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md | bf3b461465514b2c86ff31cff807c782c78377483d2d716b5e390b16c0e4acdb
C27 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e
C28 | sha | T5\cl1019_wf31_fit_release\RELEASE_CL1019_WF31_FIT.md | 1c72b81becf1f97bd61b895df44f904ecb52125d08e7f5f60790926d208df267
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_27_NOISE_RELEASE_PLACED_20261212.md | 8a01753976fa1e2d847eb7376d3d37eec344c19ca82ecc1bbf741b7d0c542456
C30 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_27_S06_NOISE.md | 83d994315c035d5ca2141087abca3dd095c31d2ba23dcfb0ae96a34f61049e0b
C31 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_36_NDP_NOISE.md | cd0b8fd53c66ffecc7afac47fb2acc99124afc7bd6e55eb876f169874fad8f12
C32 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_16_DENSE08_SERVER_WAITER.md | c3acc5d4c45eafa614fe903a85f6ba3c2b70fbd36ddca1ce10c751735642bc36
C33 | sha | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_29_AUTOBOT_WOMD_MULTI_OBJECT.md | 0f1d2bbe085856b65e01a57750c13d737bd4744c94f98781e4715b4f72dc0e52
C34 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_30C_WFWOMD_KEEP_V1_WAITER.md | 30c305ced629716a029dbcb19ecceba8564383e0f17325d5697edce613b9579f
C35 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_36_NDP_NOISE_FORECAST_NO_STOP.md | bd98ab0ef9b850aedcd3eab606ea5cc14ae64c958d5755021887c8e00f9c939f
C36 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_31_118GPU0_AFTER_K4.md | 7744d4580ddcfd6c58a6d45f1d01dd6d12c182cf9b5acd606721956960ee5fde
N01 | nocode | handoff prose by the outgoing coordinator; every status sentence points to a bound file or is marked unverified
N02 | nocode | owner's words in this conversation at 2026-12-12 17:44, quoted verbatim; not saved as a separate T5 snapshot
N03 | nocode | owner's standing per-turn request in this conversation and in saved preferences
N04 | nocode | the journal read at 17:4x ends at section 172 (科研（5）); no section for 科研（6）
N05 | nocode | locations as used throughout this session
N06 | nocode | tool behaviour observed in this session's refused gate runs
N07 | nocode | listing of T5 on 2026-12-12 showed cl1020 as the highest cl10xx folder before this one
N08 | nocode | ledger 12-12 12:24 entry states the inference; production timing on 118 was not yet used for a recompute
N09 | nocode | reminder scheduled inside the 科研（7） session (ledger 12-11 16:02 entry)
N10 | nocode | executor's 17:11 message relayed by the owner; not in a file opened by this session
N11 | nocode | executor messages relayed by the owner at 16:38 and 16:57; not verified on the server
N12 | nocode | owner 12-11 12:05 deadlines as recorded in memory file /areas/research-lines-status-1211.md
N13 | nocode | owner criticisms 12-11 23:36 and 12-12 13:10/13:18 as recorded in memory file /areas/research-lines-status-1211.md
N14 | nocode | coordinator inference; the zero-amplitude V gate code of the Wayformer p7f package was not read in full
N15 | nocode | not checked in the later part of this session
```
