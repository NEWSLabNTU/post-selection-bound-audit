# 交接：新审查会话「AutoBot WOMD读真值审查」

级别 1 - 写错的代价是新会话按错误的进度或越界读文件开始工作；恢复途径是按本文件所列原件重核，本文件不放行任何运行、访问或派发。
Action: none
写于 2026-12-04 11:02，旧主审查会话（统筹），skills 发布 `T5\cl635_skills_release_active`，research-core 当前副本 [C01]，提交检查 v5。

## 0 你是谁，做什么

- 会话名：AutoBot WOMD读真值审查。负责人按这个名字称呼你 [N01]。
- 职责：AutoBot 在 WOMD 上的正式读真值（用 WOMD 评估标签打分）的准备、把关和讨论材料 [N01]。
- 现在的边界：负责人 11-27 定过，WOMD 正式读真值要在他和审查方讨论之后单独决定；在那之前，不发新的派发、不做服务器操作、不做正式访问 [N02]。
- 所以你的第一批产出只有两样：进度与缺口清单，以及给负责人的讨论材料。负责人看过并明确同意之前，不写任何派发 [N01]。
- 统筹会话是旧主审查会话。它不再把关本线，只做跨线协调 [N01]。

## 1 第一步之前：一定不能打开的东西

下面的规则从你的第一条命令起就适用。列目录、grep、cat、读取都算“打开” [N01]。

```text
A. 名字里含下列任何一词的文件或文件夹，一律不打开、不列内容、不 grep：
   truth  真值  sealed  封存  DEV_TRUTH  confirmation  judgement
   以及 T5 顶层所有以 _s 结尾的文件夹，和编号后紧跟 s 的文件夹（形如 clNNNs_*，例如 cl866s_*）。

B. 本线最容易误开的两个具体文件（名字已命中 A，单列提醒）：
   T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
   T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
   第一个文件 12-03 11:34（台北）有过改动，统筹会话只看了修改时间，没有打开。
   不要打开它去查是谁写的；向负责人或统筹会话询问。

C. T5 顶层命中 A 的 42 个文件夹（2026-12-04 按名字列出，不含其内容）：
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

E. 服务器侧（你本来就不连服务器，这里写明以防派发越界）：
   241 上 WOMD 评估缓存与场景库里的未来帧字段（评估标签）；
   CL308 两波噪声对照的封存分区；
   241 上的正式访问日志；
   WOMD 评估分片在 WOMD 访问讨论之前不得离开 241。

F. 搜索方式：
   不在 T5 根目录或 cl8* 之类的通配范围做递归 find / grep / ls -R，
   这类命令会碰到上面的目录，系统已经拦下过多次。
   找文件用 T5 索引：T5\cl750_t5_index\out\find_t5.py <SHA 前缀 | CL 编号 | 名字片段>，
   或只在点名的子文件夹里列，并加 timeout。
   若一份你需要的管辖文件名字命中 A，不要打开；记下它在清单里的名字与 SHA，交负责人决定。
```

## 2 进度（截至 2026-12-04 10:56 台北；已核项标出处）

**训练与无标签账本：已完成。**
- AutoBot WOMD 三颗种子 20261006、20261007、20261008 都训完 100/100 轮 [C02][C03]。
- 06、07 的评估账本前向 11-18 完成，运行标识 phase_b_r3；每颗 5,858 个超集窗口、2,505,514 个动作，B1–B3 通过 [C02]。
- 08 的账本前向 11-20 完成，运行标识 phase_b_s3，B0、B1、B3 通过，动作身份表与 06 逐字节相同 [C03]。
- 账本在 241 的 /mnt/evo/thsxw/womd_eval/formal_v1/ 下，账本本身不含标签读取 [C02][C03]。

**科学登记：WOMD 补充说明 04 已冻结。**
- 冻结件是 cl428 下的 WOMD 登记补充说明 04 冻结版，负责人 11-20 19:28 批准冻结确切字节 [C04][N03]。
- 读取器规格 v0.3 及其把关记录在 cl430、cl435 [C05][C06]。
- 投影符号挂钩（S1）的规格修订 01 r3，以及确认性登记 v0.10 候选与冻结记录，在 dev33 包的 governing\projection_sign 下 [C07][C08][C09]。v0.10 是否已由负责人签字冻结，统筹会话没有核，这是你的第一批核对项 [N01]。
- 母登记是 cl156 的策略阶段登记 v1.0 冻结版及补充 01–06 [C10]。

**噪声对照（CL308）：两波都已封存并接受。**
- 第二波最终报告与种子 08 的封存、验收在 11-24 00:22 被接受 [C11]。

**结果表设计（CL436）：已接受。**
- r3 空白表设计把关记录 [C12]；英文方法段与表注 [C13]。

**WOMD 读取程序（CL436，CL298 执行会话实现）：未冻结。**
- 冻结候选 dev33 由 Codex 接续会话在 11-25 写成；该文件自己写明，生产冻结、放行、访问和执行各需单独决定 [C14]。
- 报告 12 的证据与缺口 r2、候选与原件 r2、dev33 第 3 部分状态 [C15][C16][C17]。
- 11-23 统筹会话的判断是 dev33 当时不该冻结，并列了六项待负责人裁定：整链演练许可、两处代码改动、联合步骤的恢复规则、并列规则、运行根位置、12 GiB 守卫 [C18][C19]。
- S1 本地审计 r2 的结论是候选整合 PARTIAL、生产就绪 UNKNOWN [C20]。
- 11-24 的协调交接还记着：正式访问前要核登记量 145 在发布边界上的遮蔽 [C21]。
- 这条线最后的文件是 11-25 的；11-30 以后没有会话负责 [N04]。

**可参照的先例：** nuPlan 噪声对照的正式读真值（CL286 修订 12）在 12-03 完成并被接纳，台账有完整记录。它从发行到正式运行经历了 S2–S13 多轮停步与修复，可以作为本线流程与风险的参照 [N05]。

## 3 你的工作次序

1. **第 0 步。** 核对本文件旁的 CLAIMS 回执末行为 RESULT: PASS，且记录的摘要等于你收到的字节；否则停下 [N01]。
2. **恢复状态。** 先读假设账本（Google Doc 10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU），再读研究日志（13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk）[N06]。重点段落：11-20 的 cl428–cl437 各条；11-21 至 11-23 的 CL436 补充与停步各条；11-24 的 cl641；12-03、12-04 各条 [N06]。再读 Codex 接管期的协调交接 HANDOFF_CLAUDE_RESEARCH_HQ.md 及其 11-24、11-25 各附记 [C21][C22]。
3. **全文阅读管辖文件。** 第 2 节列出的每份文件读全文，并留阅读记录 [N01]。
4. **交出进度与缺口清单。** 对补充说明 04、读取器规格 v0.3 及其修订、S1 修订 r3、结果表设计 r3 里每一条“读真值前必须满足”的要求，逐条写：要求原文出处、当前状态、证据文件、还缺什么 [N01]。WOMD 一次读取会产出哪些登记读数，也从管辖原文逐条列出，不凭记忆 [N01]。
5. **写设计页。** 按 research-core 第 2 节写一页 DESIGN：服务的论文句子、对立解释、正负对照、每个结果区间可写的句子和下一步、你的封存概率、花费 [N01]。封存概率放在单独的文件夹，只把摘要写进设计页 [N01]。
6. **写讨论材料给负责人。** 按 research-core 第 5 节的四部分写：你的决定和方法、理由、主要风险和会让你改主意的证据、至多一个备选 [N01]。要写清：哪些已就绪、哪些没就绪、补齐需要多少工作、等待会损失什么 [N01]。
7. **负责人同意之后**，才进入派发、整链演练、pre-launch-gate 两份文件和 GPT 一侧终审 [N02]。

## 4 两条提醒

- 工程按负责人的规矩处理：执行方在科学约束内自行解决，审查只看科学约束是否守住，不逐轮复审工程细节 [N07]。
- 整链演练要按真实次序、真实进程布局、真实无标签输入配合成真值来走；已有演练按 research-core 第 2 节计入，只核剩余差异 [N08]。

```claims
C01 | sha | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_PHASE_B.md | 2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958
C03 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_SEED3.md | b7226958c4ff6e08f40595b324c80a7ca354df6075c5206e5215149417a40ec8
C04 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C05 | sha | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C06 | sha | T5\cl435_gate_reader_spec_v0_3\GATE_RECORD_SPEC_WOMD_READER_v0_3.md | 9737471fbce3298569f2e2d888ddc5c10e3d225c6f1ced8a001839f91f1cd890
C07 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b
C08 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C09 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf
C10 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C11 | sha | T5\cl641_cl308_wave2_final_gate\GATE_CL308_WAVE2_FINAL_AND_SEED08.md | 10df092afd6ad60fd9ee7bd6d2784a70ac0c76d0d985d9b045d325c3a235ac01
C12 | sha | T5\GATE_CL436_TABLE_DESIGN_R3.md | 2638a75e2eccd7205e7ff556770deee5ee11f91d9744339a3a41a071c91123ac
C13 | sha | T5\cl436_results_table_design\WOMD_METHODS_AND_TABLE_LEGENDS.md | e7973ef67892c8dcd17b8bbdaf11d48fcb4fa24079e6d8d2289542ecce02624e
C14 | sha | T5\cl436_womd_reader_implementation\s12\records\cl298_after_ssh\report12_candidate_and_originals\FREEZE_CANDIDATE_CL436_dev33_CODEX.md | b546c97c6d5de780126fc80d6938ae8c1f7cfc7d215d3775c685d2428f455f57
C15 | sha | T5\cl436_womd_reader_implementation\s12\records\cl298_after_ssh\report12_readback\CL298_REPORT12_EVIDENCE_AND_GAPS_r2.md | 554f6f71493f83b03cb8561bc5b777ff116c06c9a4ace3029c4d38f8536148cc
C16 | sha | T5\cl436_womd_reader_implementation\s12\records\cl298_after_ssh\report12_candidate_and_originals\REPORT12_CANDIDATE_AND_ORIGINALS_r2.md | 1c0f4601831c5bdd8deffe6d0becc2dfbfe9c788d8e814b42cfb2a6abb42ea94
C17 | sha | T5\cl436_womd_reader_implementation\s12\records\cl298_after_ssh\CL298_DEV33_STATUS.md | 372ba992e0a584b2f285bb89cb0db3ea6cbd1beb8832ef82a2f3307a214aa862
C18 | sha | T5\cl547_cl436_attempt_paths\ADVICE_CL436_ATTEMPT_AND_FAILURE_PATHS.md | d084d2005d5f2bc36bf5c376af4481e2c1d445c0842e5d6f64e9b1718549c5e7
C19 | sha | T5\cl549_cl436_s35_r2\RULING_CL436_S35_AND_NEXT_MATERIAL_r2.md | d149216eaf14b2260ef3a031c3b3dbe29697e25db20268d654c7fad2dc390951
C20 | sha | T5\womd_projection_s1_local_audit\WOMD_PROJECTION_S1_LOCAL_AUDIT_r2.md | 84a9aa712e3f86aad4c180ef796438df490a2bf8bf00659ffbb77cd326fbaf91
C21 | sha | T5\HANDOFF_CLAUDE_RESEARCH_HQ.md | ae9f11c9101354c7b16c3a2a22c207a77d91d7c086c9bd0dcf3fd28054e218b4
C22 | sha | T5\HANDOFF_CLAUDE_RESEARCH_HQ_20261125_ADDENDUM_05.md | 4ffe89042681790b646307ef65518975631d6c6f07b793f1c01b61853f1b664e
N01 | nocode | role, scope, reading order and deliverables set by the coordinating session; no statement about code
N02 | nocode | owner's 11-27 rule as recorded in the coordinator's notes and the hypothesis ledger: WOMD formal truth access is decided separately after discussion, with no new dispatches, server operations or formal access before it
N03 | nocode | owner's 11-20 19:28 approval of the frozen bytes, as recorded in the hypothesis ledger entry for cl428
N04 | nocode | file modification times observed on the PC on 2026-12-04 and the 11-30 reassignment of lines recorded in the ledger
N05 | nocode | summary of the CL286 revision-12 ledger entries of 2026-12-01 to 2026-12-03
N06 | nocode | locations of the owner's ledger and journal Google Docs and the date ranges to read
N07 | nocode | owner's standing working rule on engineering versus science, recorded 11-20 17:42
N08 | nocode | research-core section 2 and pre-launch-gate rules on rehearsal order and crediting existing rehearsals
```
