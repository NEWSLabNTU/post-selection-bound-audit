# 交接：新统筹会话「科研（2）」

级别 1 - 写错的代价是新会话按错误的归属或进度做统筹，或越界读文件；恢复途径是按本文件所列原件和台账重核，本文件不放行任何运行、访问或派发。
Action: none
写于 2026-12-04 11:43，旧主审查会话（统筹）。skills 发布 `T5\cl635_skills_release_active` [C02]，本会话加载的 research-core 副本 [C01]，提交检查 v5 [C03]。T5 = `D:\Codex\2026-10-23\task-5`。

## 0 你是谁，做什么

- 会话名：科研（2）。负责人按这个名字称呼你；它接替旧主审查会话（统筹）[N01]。
- 负责人 12-04 11:35 的话：旧会话上下文太长、压缩多次，新开会话接替；以后的审查都发到新会话 [N01]。
- 职责沿用负责人 11-30 21:50 的安排：只做统筹，具体把关归各线的负责会话 [N03]。
- 统筹的内容：负责人转来各会话的交付时，独立精读、逐条核对、重算、把关，并告诉他怎么回复、发给哪个会话；定期同步台账与日志，检查各线的推进和决策是否正确；跨线的资源冲突和归属问题由你提出 [N01]。
- 你不连服务器，不执行，不替各线写派发；需要派发时由该线的负责会话写 [N02]。
- 回复负责人用中文；论文和 skill 用英文 [N02]。

## 1 第一步之前：一定不能打开的东西

下面的规则从你的第一条命令起就适用。列目录、grep、cat、读取都算“打开” [N02]。

```text
A. 名字里含下列任何一词的文件或文件夹，一律不打开、不列内容、不 grep：
   truth  真值  sealed  封存  DEV_TRUTH  confirmation  judgement
   以及 T5 顶层所有以 _s 结尾的文件夹，和编号后紧跟 s 的文件夹（形如 clNNNs_*）。
   即使只是把这样的路径和别的路径放进同一条 ls 命令，整条命令也会被系统拦下
   （12-04 上午旧会话把 cl809_cl286_truth_access_handoff 放进一条 ls，被拦）。

B. 两个访问日志，不打开：
   T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
   T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md

C. T5 顶层命中 A 的文件夹（2026-12-04 按名字列出，不含其内容）：
   cl147_fix_confirmation
   cl240_placebo_truth_and_round2
   cl376_check_cl286_truth_transport
   cl411_gate_heldout_confirmation_cl286_resolution02
   cl623s_sealed  cl625s_sealed  cl628s_sealed  cl633s_sealed  cl634s_sealed  cl638s_sealed
   cl644_third_model_judgement
   cl655_mtr_determinism_sealed
   cl661_mtr_determinism_sealed_packet_writer
   cl666_mtr_determinism_sealed_r4_writer
   cl688_direction_reading_sealed
   cl701_planted_signal_sealed
   cl712_batch_position_own_judgement
   cl719_planted_zero_seeds_own_judgement
   cl728_planted_signal_sealed_probabilities
   cl752_supp07_judgement_s
   cl758_seal_transfer_s
   cl768_cl417_eval_sealed_s
   cl779s_reviewer_judgement
   cl785s_cl739_final_review_judgement
   cl791s_cl739_diff_confirm_judgement
   cl793s_cl739_confirm2_judgement
   cl799s_cl417_pc_s
   cl802s_permutation_control_judgement
   cl805s_amendment04_review_judgement
   cl809_cl286_truth_access_handoff
   cl813s_cl417_pc_criterion_judgement
   cl814s_cl417_pc_r3_confirm_judgement
   cl816s_cl417_pc_r5_confirm_judgement
   cl819s_rev09_review_judgement
   cl825s_cl286_rev10_confirm_judgement
   cl832_s1_line_own_judgement
   cl834s_cl417_pc_fail_s
   cl835s_cl286_rev11_confirm_judgement
   cl846s_cl286_rev11_release_judgement
   cl851s_cl286_fable_rev12_judgement
   cl866s_cl286_process_prior
   cl866s_s11_private

D. 名字没命中 A、但内容是封存判断的文件夹，同样不打开：
   T5\cl840_cl417_coordinator_view
   T5\cl871_handoff_autobot_womd_access_review\reviewer_prior_01

E. 服务器侧：你不连服务器；服务器现状一律写“执行方读数”。
   不对正在运行的训练发信号或改动；不用 sudo；不碰别人的进程和 nvidia-cuda-mps-server。
   WOMD 评估分片在 WOMD 访问讨论之前不得离开 241，也不放 lab drive。

F. 搜索方式：
   不在 T5 根目录或 cl8* 之类的通配范围做递归 find / grep / ls -R（会超时，也会碰到上面的目录）。
   只在点名的子文件夹里列，并加 timeout；或用 T5 索引 find_t5.py（快照停在 11-28，之后的文件查不到）。

G. 文件夹权限只申请 D:\Codex\2026-10-23\task-5，不申请更大范围。设备端不能删除文件。
   已交付或已发出的文件不改，改正一律出新文件名。
```

读真值、封存、冻结这几类一次性动作的现行约定：WOMD 正式访问、nuPlan 正式真值访问、AutoBot held-out 揭示、各模型 dev 打分，都要与负责人讨论之后单独决定 [N02]。

## 2 负责人的长期规则（你的记忆里有全文，这里只列统筹最常用的）

- 每次他转来交付并要求调用 research-core 时，真的调用 skill；然后按它的路由调用对应 skill [N02]。
- 每个判断标明已核、凭记忆还是推断；能核的当轮就核；每次回复列出读了什么、没读什么 [N02]。
- 先找补救，让步放最后并标明；工程问题等于零进度，只对科学问题做重审查 [N02]。
- 12-01 13:09 新增：不要因为他批评就改建议；只有新数据或新事实才改，并说明是哪条事实变了 [N04]。
- 12-01 13:09 新增：任何多天实验之前，写清每种结果（通过、失败且审计干净、失败且有缺陷）之后的下一步，并确认这条线在论文里的权重 [N04]。
- 台账时间抄自紧邻的上一次读钟；每次把关之后记一条台账；压缩之前更新日志和记忆 [N02]。
- 给他的路径和 SHA 放在同一个 bash 代码块里，不放表格；目标会话用名字或它最近交付文件的完整路径来指 [N02]。
- 不以“我接下来写”结束一轮；设计页把关读全文，不只读差异 [N02]。
- 论文写作备忘按 11-27 的裁定，在他和审查方讨论之前不改 [N03]。
- 说某条线“归谁管”之前，先核当天的交接文件；旧会话在这一点上错了三次（见第 6 节）[N03]。

## 3 会话名册（12-04 按交接文件与台账核对）

- **AutoBot WOMD读真值审查**：AutoBot 在 WOMD 上正式读真值的准备与讨论；交接 [C06]。
- **CL765 M_Y terminal originals handoff(2)**：CL417 暴露检验整条线，含第二对训练与 CL770 入口工程；交接 [C10]。
- **Wayformer 装批修订审查（4）**：MTR 线（CL829 的 WOMD 与 nuPlan 正式训练、CL722）；交接 [C17]。
- **Wayformer 装批修订审查（5）**：Wayformer 训练后的整条顺序（终态原件、CL807 两道门与证书、CL812 dev 打分、首轮策略拟合）；交接 [C20]。负责人 12-04 11:04 说，WOMD 评估访问日志 12-03 的那次改动是它写的 [N04]。
- **NDPNet 与 DenseTNT 数据构建及训练统筹**：这是（4）在 12-02 12:18 的交接里建议的会话名，负责这两个模型在 WOMD 上的数据、训练与分析规格；交接 [C22]。负责人实际用的名字我没有向他确认 [N06]。
- **CL286 真值审查讨论（2）**：CL286 nuPlan 噪声对照正式读真值；交接 [C24]。它在 12-03 15:04 的台账条目里写明本线已授权任务完成、无待办 [N03]。
- **审查CL739**：植入信号对照（CL739、CL800 真实运行）[C26]。
- 已被接替、不再使用的名字：旧主审查会话（统筹）、Wayformer装批修订审查(2)、Wayformer 装批修订审查（3）、CL286读真值审查、CL765 M_Y terminal originals handoff、CL776 审查会话（118 与 lab drive 线，12-01 09:58 收尾）[N03]。
- 旧会话在 12-04 11:19 以前说“NDPNet/DenseTNT 由（4）把关”，与 [C22] 不符，以本节为准 [N06]。

## 4 各线进度（观察时间写在每条里；服务器状态都是执行方读数）

**AutoBot · nuPlan**
- 噪声对照 CL286 修订 12 的正式读数已完成并接纳：0.1 m 时 N1 gain/H 为 5.601%、5.733%、4.915%，N1b 为 8.152%、8.167%、7.111%，六条带上端最大 9.964%，落在登记的 ≤20% 分支；N2 的 R 约 99%；3 m 时 N1 比值均值 1.1653，论文讨论时必须一并报 [C25]。
- 植入信号对照 CL800 真实运行的读数记录已接受 [C26]。负责人 11-28 19:53 定的“Wayformer 和 MTR 首轮策略拟合排在本对照读数之后”，其前提因此已满足 [N03]。
- CL417 暴露检验：训练窗口正对照 FAIL（e(J) 3.447，带 [0.238, 6.451]；e_Y(J) 为负）[C12]。负责人 12-01 14:37 裁定记 FAIL、走审计干净分支进入放行流程；方向只对 e 写，报车辆 jackknife SE；首对 e 的带严格不含 0 时也触发第二对；S3 于 17:40 确认 [C13][N03]。冻结设计 [C11]；Fable 问询材料与回答 [C14][C15]。
- CL417 第二对（20261008）在 241 GPU1 训练：12-04 00:15 的读数是 M_X 第 43 轮、176,725 步 [C16]。按约 1.69 步/秒外推，约 12-05 15:00 训完，这是推断 [N06]。

**AutoBot · WOMD**
- 三颗训练和无标签评估账本已完成，登记补充 04 已冻结，CL308 两波已封存接受，结果表设计 r3 已接受，读取程序 dev33 未冻结；详见 [C06] 第 2 节。
- 新会话首份交付（进度与缺口清单、讨论材料）已于 12-04 11:19 把关：事实成立，作为进度清单接受；讨论材料要出 r2 [C07][C08]。
SUPERSEDED-OK DISCUSSION_AND_DESIGN.md 这里指的是 11:19 已把关的首版；r2 另列在下一条。
- 讨论材料 r2 与 B 派发草稿（给负责人预览、未发）已在 12-04 11:37–11:41 落到同一文件夹，两份的提交回执都是 PASS [C32][C33]。旧会话没有打开正文、没有把关；这是你接手后的第一份待把关交付 [N05]。
- 缺口的核心：执行方 11-23 的 A–F 第 6 版设计没有被绑定和引用 [C09]。它写明两条次序：B（无标签并列暴露计数）不为 0 时先裁定再做整链演练 A；D（访问前被拒是否消耗该颗）若采纳须重建，在 dev33 上做的 A 不能沿用 [C09]。
- 待负责人裁定的五件事：D；F（joint 外部终止后能否重来）；CL176 正最大值并列即停；启动前对受保护路径的存在检查；整链演练的合成真值取法与噪声尺度 [C09]。
- 旧会话 11:19 给负责人的建议是同意进入准备，次序为 B、五项裁定、如采纳 D 则重建、A、GPT 侧终审，正式访问另议；这是推断 [N06]。r2 与 B 草稿的出现说明负责人已把回复转给该会话 [N05]。
- B 派发草稿发出前要给统筹看；现在由你看 [N01]。

**MTR**
- WOMD 线在 241 GPU0 上，负责人给了三颗种子各 40 轮、两周内完成的硬工期 [C31]。
- a0002 退出 1，Killed 的内核原因未证实；a0003 的放行要求首颗完整重训 40 轮 [C18]。退出时刻 12-03 04:56 与放行时刻 05:35 取自旧会话 12-04 10:42 的台账条目 [N03]。执行方第 0 步记录写明：发送被自动审批拦下，在等负责人在执行会话里直接批准，批准到达前不安装、不启动 [C19]。
- 12-04 上午（11:36 之后）我列了放行目录和执行目录，两处都没有 12-03 05:42 之后的文件，即 PC 上没有 a0003 的启动读回 [N05]。主线可能已停一天以上，这是推断 [N06]。
- 我在 12-04 10:42 问过负责人是否已批准 a0003，他没有回答；这是你接手后要先问的第一件事 [N04]。
- nuPlan 线在 142：07、08 的存储方案已定，真实单窗口的无标签评估入口已验收（12-03 台账两条）[N03]。

**Wayformer**
- nuPlan 训练已结束（负责人 12-02 10:16）[N04]。
- CL807 种子 06 的噪声预测在 142 GPU0 上运行：12-04 00:07:38 完成 0/20 份，首份约 22%，执行方外推 12-05 约 05:00 完成 [C21]。
- 之后是 CL788 的 07、08 账本与证书、CL807 后续种子、CL812 dev 打分、首轮策略拟合，由（5）排次序 [C20]。

**NDPNet / DenseTNT · WOMD（118，两张 4090）**
- 分析规格审阅版 r2 已交 [C23]。
- 12-04 10:18 的日志快照：NDPNet 20261006 完成 11/32 轮，约 3.07 小时/轮；DenseTNT 20261006 完成 15/30 轮；两条线的 20261007 各在原卡排队；首颗无标签账本派发已收，推理未启动 [N03]。
- 旧会话 10:42 的看法：NDPNet 三颗串行约 12 天，把两个模型的种子在两张 4090 上均衡排队可提前约 2–3 天，同一模型仍在同一种卡上；这是推断，没有交给负责会话评估 [N06]。

**跨线问题（旧会话 12-04 10:42 同步时提出，都还没有落实）**
- 241 上 MTR WOMD 主线与 CL417 第二对共用内存和磁盘，两边的审查记录都没有计入对方；AutoBot WOMD 的整链演练（约 13 GiB 内存）也要上 241 [N06]。
- CL417 是辅线；12-01 至 12-02 它的 CL770 入口工程走了十余轮，旧会话认为工程投入偏重，建议压到 dev 读取所需的最小范围 [N06]。
- AutoBot WOMD 与（5）可能都要写同一份 WOMD 评估访问日志；任何一方写之前由负责人先对齐次序 [N04]。

## 5 旧会话未了的事（现在归你）

1. 问负责人：a0003 批了没有。没批就请他现在到执行会话里批；批了就请（4）交启动读回 [N04]。
2. 旧会话建议过两条消息，负责人是否已发不明 [N06]：
   - 给（4）：报 a0003 状态；把 evo 迁移、a0002、a0003 补进台账；按两周工期盯吞吐。
   - 给 CL765 M_Y terminal originals handoff(2)：第二对训完为止；MTR 需要磁盘或内存时暂停并从检查点恢复；CL770 只做 dev 读取必需的部分。
3. AutoBot WOMD：把关讨论材料 r2 与 B 派发草稿 [C32][C33]。对照第 4 节的五件事、两条次序、241 占用、各结果区间的下一步逐项核；B 草稿绑定的脚本设计要读原文 [N01]。
4. CL286 的 3 m 比值等结果写进论文写作备忘，要先和负责人讨论 [N03]。
5. research-core 出现两个版本：本会话加载的是 [C01]（12,920 字节）；（4）在 12-04 11:31 留下的修订目录里，修订前的文本是另一份（16,325 字节）[C30]，修订后是 [C29]，差异 [C28]。哪一份已保存到负责人的账号、各会话加载的是否一致，我没有核；请先向负责人问清，再决定要不要统一 [N06]。
6. 结果登记表 CL804：七个会话已交来源清单，Codex 已出登记表与报告 r2；旧主审查会话自己的第 1 步来源清单一直没交，说明在 [C27] [N05]。
7. T5 索引停在 11-28，台账与日志的文本导出停在 11-29；各线“当前管辖文件”页没有做 [N03]。
8. 记忆文件 `/areas/research-lines-status-1128pm.md` 已接近容量上限，下次写之前要先压缩，或另开一个续篇文件 [N05]。
9. 周一组会的周报只写实质的实验和科学结果，不写工程与准备 [N02]。

## 6 旧会话犯过的错（接手后请自己设防）

- 归属说错三次：12-02 把 Wayformer 的事指给（2），12-04 写成（4）管 Wayformer 训练后工作，又说（4）把关 NDPNet/DenseTNT。原因都是没核当天的交接文件 [N03]。
- 12-04 10:42 说 AutoBot WOMD 下一步是评估账本，其实账本 11-20 前已完成；原因是凭记忆说进度 [N03]。
- 12-01 在 CL417 上半小时内改了三次建议，其中一次没有任何新证据，只因为被批评 [N04]。
- 12-01 把推断当成测量交给负责人（把 FAIL 归到某一情形）；两份问询都驳回了 [N03]。
- 交接 CL871 漏绑 A–F 第 6 版设计，新会话因此没读到待裁定事项的原文 [C09]。

## 7 你的第一步

1. 核对本文件旁的 CLAIMS 回执末行为 RESULT: PASS，且记录的摘要等于你收到的字节；否则停下 [N01]。
2. 调用 skill research-core，再按 delivery-gate-procedure 第 0 节恢复状态：先读假设与推理台账，重点是 12-01 至 12-04 各条；再读研究日志最后几节 [N07]。
3. 申请 T5 文件夹权限，读第 3 节列出的六份交接文件 [C06][C10][C17][C20][C22][C24]。
4. 向负责人问第 5 节第 1、2、5 三件事，然后等他转来交付 [N01]。

工具用法（照旧）：草稿放 `/mnt/user-data/outputs/…`，写完等约 8 秒再提交到设备；先过 superseded_check，再过 commit_gate v5；`--expect-sha` 的摘要抄自已经返回的工具结果，不与计算它的命令放在同一批；交出去的摘要是提交检查填时间之后的那个 [C03][C04][N08]。

```claims
C01 | sha | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C03 | sha | T5\cl801_reviewer_tools_v5\commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
C04 | sha | T5\cl836_reviewer_superseded_check\superseded_check.py | b107e9352078368b14716c85c9c39c29202017454b4c89c6394abda1032690ec
C05 | sha | T5\cl750_t5_index\out\find_t5.py | 1f6c6699bd812591ea37f574c0f6c081fb7157c4aa7127d407f7dbebc815fac0
C06 | sha | T5\cl871_handoff_autobot_womd_access_review\HANDOFF_CL871_AUTOBOT_WOMD_ACCESS_REVIEW.md | 3a2807bcc9b6ba21b147ecb0af0fe2b83ea6cda16dc6327ca1330a0829852398
C07 | sha | T5\cl871_handoff_autobot_womd_access_review\PROGRESS_AND_GAPS.md | 787b93faeca2469f5f27adc874502e3b9408cf7ad059de7a4f3a55761d4819ef
C08 | sha | T5\cl871_handoff_autobot_womd_access_review\DISCUSSION_AND_DESIGN.md | c63f73cebdc05c73eb6bc42ca91a9badc728de17a09c113b9d05b74ba4c4567f
C09 | sha | T5\cl436_womd_reader_implementation\s12\src\SECTION_12_ITEMS_A_TO_F_r6.md | c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f
C10 | sha | T5\cl857_cl417_handoff_session_2\HANDOFF_CL857_CL417_SESSION_2.md | 6bb441728a4afd37c4444d9a3e7704812fd92d8ced3ba8ac55913010243bcf42
C11 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C12 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C13 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
C14 | sha | T5\cl839_cl417_owner_question_fable\PACKET_CL839_CL417_SECOND_PAIR_DECISION_r3.md | 7592a4579e4d9a82d3c3bbaf1252e3c60e597c30a1fce9036d920a4da20633a8
C15 | sha | T5\cl839_cl417_owner_question_fable\fable\RESPONSE_CL839.md | 57e697e8da6395531d305fdb3a0da09100b28000ed01bc819caf03e47cccba06
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5553_10.4.42.241\stdout.txt | 7a8aaea51fb1585248f6ff54eac78cdee4968c0c492b8a0060a2c623ef99cc8f
C17 | sha | T5\cl858_handoff_wayformer_review_4\HANDOFF_WAYFORMER_REVIEW_SESSION_4_MTR.md | b0827a12f23e526687d5ec559d21844bb4b80bd239bc529aeb28b73eb435c656
C18 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\RELEASE_CL829_HANDLE_RECOVERY_A0003.md | a74f85ac17644ce3a32c0e5d340b242a5aa6c14bc28d8d04c4873cf52b1df26a
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\memory_recovery_candidate_20261203\STEP0_HANDLE_RELEASE.json | 6e458386883bc74f7228959e58dda2cf599b7324ce7f96dbc6bf444bdb261fd0
C20 | sha | T5\cl858_handoff_wayformer_review_4\wayformer_posttraining\HANDOFF_WAYFORMER_POSTTRAINING.md | 8b2dd3c716ab385b24a8484874de0785fa50eb293b1fc8064975f1ddc6acf009
C21 | sha | T5\cl807_wayformer_noise_production\final_delivery_20261203\STATUS_S06_ONCE_ETA_AND_END_CHAT_WAIT.md | f0db6e2730af81cd575fac624a8334763ee0724191bab5c65e4b54cf907bcbb3
C22 | sha | T5\cl858_handoff_wayformer_review_4\handoff_ndpnet_densetnt\HANDOFF_NDPNET_DENSETNT_WOMD.md | 088bce79ef151f133e73a28b7eb14c8b525fd76cccd53e013d65e5d16d6d8f94
C23 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
C24 | sha | T5\cl853_cl286_handoff_review2\HANDOFF_CL286_REVIEW_SESSION_2.md | 259fa32d23ecba360fa850aeb0ec69a5c9863340385999aa646ff5c2d13fe638
C25 | sha | T5\cl286_noise_controls_execution\amendment04_revision12_prelaunch\result_review_01\GATE_CL286_REV12_RESULTS.md | b52a80243f931f6dc6f37cdd13b1a7b8d149c87a911793995e0d74194f3a235f
C26 | sha | T5\cl800_cl739_real_run_dispatch\READING_CL800_READOUT.md | 0ee9fc5d8fba9f7a839807a90e95e5bb109fed02896368aecd0c194dd83498a2
C27 | sha | T5\cl804_results_register\INSTRUCTION_STEP1_RESULT_SOURCES_r2.md | a25576ba8d24dda8609d989df0f2b44b2d0ca1e1dc3c84be0458bbaceda3a6ea
C28 | sha | T5\cl858_handoff_wayformer_review_4\research_core_revision_20261204\research-core.diff | 29ab9ba72343e324e169ecc18fa625c042934fca9aebf3985577812e56959f79
C29 | sha | T5\cl858_handoff_wayformer_review_4\research_core_revision_20261204\research-core\SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C30 | sha | T5\cl858_handoff_wayformer_review_4\research_core_revision_20261204\SKILL.before.md | 8c06d981ddee91789184976bd93032a68b17aa25eac9045a9ba2a367f7514646
C32 | sha | T5\cl871_handoff_autobot_womd_access_review\DISCUSSION_AND_DESIGN_r2.md | 316c109dd3ffd05847861a5c3d2eb2f2dc621f3124ab01af25695165c497bde5
C33 | sha | T5\cl871_handoff_autobot_womd_access_review\DRAFT_B_LABEL_FREE_TIE_EXPOSURE.md | 6ad4c54d40cb71305a40999d733972debfb77a5095ee4f8b71ccefdf2395424c
C31 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\DECISION_CL829_EVO_AND_TWO_WEEK_BUDGET.md | 88c3d6fda958e02035298179ea7a3d3aa5dc052756dacf738412292263310c8a
N01 | nocode | role, name, scope and first steps of the new coordinating session, set by the owner's message of 2026-12-04 11:35 and by the outgoing coordinating session; no statement about code
N02 | nocode | owner's standing working rules and safety constraints as recorded in his saved preferences and in the hypothesis ledger; no statement about code
N03 | nocode | entries of the hypothesis ledger and research journal (Google Docs) dated 2026-11-27 to 2026-12-04, read on 2026-12-04; dates are given inline
N04 | nocode | owner's statements in this chat on the dates given inline (12-01 13:09, 12-01 14:37, 12-02 10:16, 12-04 10:42, 12-04 11:04)
N05 | nocode | directory listings, file sizes and modification times observed on the PC on 2026-12-04 after 11:36, and the size readout of the memory file
N06 | nocode | the outgoing coordinator's own inference or unverified item, labelled as such in the sentence
N07 | nocode | locations of the ledger and journal Google Docs: 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU and 13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk
N08 | nocode | usage notes for the reviewer tools taken from research-core section 6
```
