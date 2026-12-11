# CL729 派发：跨家族复审植入信号对照的设计页 r3 与登记补充说明 05 草稿 v0.1（给 Codex）

级别 1 - 写错的代价是复审漏掉设计或条文里的缺口，冻结后要另写补充说明，或者一次要读真实收益约 60 次的诊断读出写不成句子的数；恢复途径是负责人签字前的又一轮复审。本派发不批准任何运行。
Action: read-only
写于 2026-11-28 17:19，审查方（写出设计页 r3 [C01] 的审查会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C03]。收件：交付了 `ANSWER_CL724_CODEX.md` [C04] 与 `REPORT_CL724_CODEX.md` [C05] 的 Codex 会话。写入目标：你新建的 `T5\cl729_planted_signal_design_codex_review\REVIEW_CL729_CODEX.md` 与 `REPORT_CL729_CODEX.md`，以及你在同一目录下新建的 `records\`；别的文件一律不动。可能的花费：你的会话额度。

发送条件：负责人把本派发发给你，即批准你照做。子代理与工作流可以用；代理的结论不直接用，进入复审的每一条由你保存的脚本或你自己打开的原文行复核，报告里附代理的工具调用范围记录（次数、工具、点名路径之外的调用）；代理同样受下面第 3 节与核对纪律 D 的约束。

## 0 这项工作服务于论文的哪句话

论文报告“登记的第一轮策略在开发集上没有兑现收益”。负责人要求旁边有一句灵敏度的话，不能只靠收益空间与带的半宽：同一条管线在真实收益那样的噪声里认得出多大的、由决策时特征决定的信号 [C06]。你此前两次作答过这个对照的设计（标签来源、档位、形式、零档次数）。负责人已同意其设计与“真实运行对零档”的六条读法 [C07][C08]。现在审查方写出了设计页 [C01] 与准备冻结的登记补充说明草稿 [C02]。冻结前要一次 GPT 一侧的复审，就是本派发。

## 1 你要做的事

1. **第 0 步**：核本派发旁的回执；核 [C01] 与 [C02] 的摘要及它们旁边最新的回执 [C09][C10]（两份文件都各有几份旧回执，以带最大序号、结尾 `RESULT: PASS`、记录的摘要等于该文件摘要的那一份为准）；核第 2 节所列每个绑定文件的摘要。任何一项不符就停下。
2. **逐条核事实**：[C01] 与 [C02] 的每一条带标签的陈述，对照它引用的原文行或代码行核对；没有标签而陈述了代码行为、数或登记条文的句子，也找出处核对。核对用你保存的脚本做，输出写进 `records\`。
3. **复审**：回答第 4 节的问题。每条意见标 MUST（不改就会浪费真实收益的读取、让一句读数与登记条文不合、留下一条无法判定或不可能失败的核对、越出负责人的授权）、SHOULD 或 NIT，并给出依据（原文 `file:line`、代码 `file:line` 或推导）。
4. 写 `REVIEW_CL729_CODEX.md`（英文，不超过约 2,000 词，第一行写 `VERDICT: CLEAN` 或 `VERDICT: REVISE`，CLEAN 只在没有 MUST 时用）与 `REPORT_CL729_CODEX.md`（第 0 步结果、打开过的文件清单、核对脚本的路径与摘要、破坏性命令扫描），然后停下。

## 2 绑定的文件（逐个打开不受限；摘要由你的脚本核对）

- 被复审的：设计页 r3 [C01]；补充说明 05 草稿 v0.1 [C02]；同目录的读取记录 [C11] 与机时脚本及其输出 [C12][C13][C14][C15]。
- 负责人的裁定：11-28 11:39 [C06]、15:46 [C07]、16:56 [C08]；11-17 09:31/09:33 [C16]；11-18 21:52 [C17]。
- 设计依据的把关记录：[C18][C19][C20]；你此前的回复与答复 [C21][C04]；零档问询包 r2 [C22] 与 r7 [C23]；Fable 的零档答复 [C24]。
- 登记与冻结记录：策略阶段登记 v1.0 冻结版 [C25]；补充说明 03 [C26]、04 [C27]；第二阶段登记修订冻结版 [C28]；流程代码冻结记录 v1.1 [C29]、v1.2 [C30]。
- 首轮运行与合成测试的报告：REPORT_CL231 [C31]；REPORT_CL162 [C32]；成本输入 [C33]。
- 流程代码 v1.2（本机副本，草稿第 7 节的 v1.3 要在它之上改）：`labels.py` [C34]、`core.py` [C35]、`report.py` [C36]、`features_v1.py` [C37]、`run_pipeline.py` [C38]、`label_variants.py` [C39]，都在 `T5\cl224_policy_label_variants\v1_2\code\cl162\`。

## 3 约束（不可变）

- 只读第 2 节点名的文件；不检索目录，不递归列名；不连服务器；不联网。可以在本机运行只读的核对脚本（读第 2 节的文件，写 `records\`），不运行流程代码本身。
- 不得打开或列出：T5 下名字里带 sealed 或“封存”的任何目录或文件；`T5\cl719_planted_zero_seeds_own_judgement\`；假设与推理台账与研究日志；任何真实标签表、真值文件、确认集与留出集的文件。
- 不改被复审的两份文件的任何字节；不替我们改写条文，意见里可以给建议的替换文字。
- 要防的失误：把“事实属实”当作“必须改”；为与你此前的答复一致而不重新推导；把工程细节（文件布局、随机流的具体算法、摘要格式）当作 MUST（那是执行方的事，一次终审即可）；给出没有推导的数值线；篇幅远超要求。看不懂或拿不准的地方停下问，不要猜。

## 4 复审的问题

1. 草稿是否照实实现了负责人同意的设计与六条读法 [C07][C08][C19][C20]？哪一句越出了授权、哪一项漏了？
2. 草稿与登记 v1.0、补充说明 01–04、11-17 与 11-18 两份裁定，有没有冲突？第 0 节的披露是否照实、是否够？
3. 设计页第 3 节的竞争解释与第 5 节的结果表：有没有一种竞争解释没有能把它分开的观察，有没有两个结果区间其实写的是同一句话，有没有一个区间写不出句子？
4. 草稿里每一条“核对”“逐字节相同”“自动算出”“不显示”：能否指出由哪个文件保存证据、由哪个工具在什么时候判；能否失败？说不清的列出来。
5. 审查方补充（设计页里标明的各条）逐条判断：门取 `ctx_ego_speed_last2` 的上十分之一且不并列第二个门；负对照取 8 个 Δ、符号由 window_id 的哈希定；第 5 节有效条件的写法；重复规则对 P_del 同样适用；保住延续一族上的阶梯核对；从 19 次减到 9 次的 144 小时触发线；P_del 的窗内秩相关取自恒等排列运行。对每一条：成立、改写后成立、还是不成立，理由与至少一个被你否掉的别的做法。
6. 设计页第 6 节保住时间延续的置换定义（按随机键排序后循环取相邻者的行）：它真的保住延续吗？会不会在零档里留下可学的关联而使这一族不成其为参照？若不成立，给出你的定义或说明为何做不到。
7. 置换、大小的线性缩放、V 与 V_ref 的定义、R_swap 在置换下逐位不变：有没有推导或代码层面的错？
8. 你需要而这些文件里都没有的事实。

```claims
C01 | sha | T5\cl727_planted_signal_design_page\DESIGN_PLANTED_SIGNAL_20261128_r3.md | b143c31645dac3359220b3885b76c77d2c420fc644db4b60bd0001847c91a982
C02 | sha | T5\cl727_planted_signal_design_page\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_1.md | b23803b6c232377fcad1e7b485fd0897bf267918cc7469cdc36e65c9a284123a
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl724_planted_zero_seeds_codex_answer_r2\ANSWER_CL724_CODEX.md | f2ab8f8dcb293af4b5246d9fd0eb2594a5afd0ae1f96dfa65af07f9137fe6cbe
C05 | sha | T5\cl724_planted_zero_seeds_codex_answer_r2\REPORT_CL724_CODEX.md | e4ee4dd1ac731180be4a0b37c0c01b6834e823f832b35825087e38ad53e59655
C06 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
C07 | sha | T5\cl718_rulings_1546_and_trial_training_handoff\RULINGS_2026-11-28_1546_three_items.md | 8fb6dea56362edbf1d9783950f2ed2f6d9b27305b5f298f54aab7d5044fd5edf
C08 | sha | T5\cl726_rulings_1656_and_design_page_handoff\RULINGS_2026-11-28_1656_zero_level_reading.md | 593387d81788af5887ab140882956c01fd669d90d416159a9371d88c86c8f521
C09 | sha | T5\cl727_planted_signal_design_page\CLAIMS_DESIGN_PLANTED_SIGNAL_20261128_r3_4.txt | b4586f7d4a416d5632a104a0bc84f1693105d9f80162a80042af531bb587b5be
C10 | sha | T5\cl727_planted_signal_design_page\CLAIMS_POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05_DRAFT_v0_1_2.txt | 0c0f3509ae75be721dec8140003c951259cbfcf1b2468d445686e3c77e6fbb0d
C11 | sha | T5\cl727_planted_signal_design_page\READING_RECORD_CL727.md | 2232836461b51a12bef2a41384e9bfca45b05b12d7e0c82d84c88d171fd579d5
C12 | sha | T5\cl727_planted_signal_design_page\cost_sets_cl727.py | d0deca43a2ddd8bbc408fa1233cd44bf72d6a15de65486cfcb646a04d192d03c
C13 | sha | T5\cl727_planted_signal_design_page\cost_sets_cl727_run1.txt | 38e7b537e84fd07e17fac50b3295cb730e83aae26462f793e9eb2540bf5b1eed
C14 | sha | T5\cl727_planted_signal_design_page\cost_sets_cl727_ladder.py | 715d477d011884c6628d84b92d0a3266ecfb6bb19d86d8435a46bf28207bad34
C15 | sha | T5\cl727_planted_signal_design_page\cost_sets_cl727_run2.txt | c2caa55863a43c2028c35433c54c80b5ee7520cc2a035279a598c605274d6c93
C16 | sha | T5\cl238_post_policy_rulings_and_B\RULINGS_2026-11-17_0931_0933_venue_and_AB.md | 610d12c64a2a8bc136d2ff6da62fcb143b841dd8081453087c8a99d27942c37a
C17 | sha | T5\cl265_womd_addendum04\RULINGS_2026-11-18_2152_endpoints_after_cl290.md | 270ede6a291824db251debd28a9ce030622917c1c840eb35423a59e60956c5d4
C18 | sha | T5\cl709_planted_signal_answers_gate\GATE_CL709_PLANTED_SIGNAL_ANSWERS.md | 2735638075911aff0dbd4c30a1634c10234d9410157d0766ae468f3fcbbc3d28
C19 | sha | T5\cl709_planted_signal_answers_gate\GATE_CL709_CODEX_REPLY.md | e97f04cee191b412242fdd78139bb8582f1689dbd69d51e15480977ac9bc4159
C20 | sha | T5\cl725_zero_level_answers_gate\GATE_CL725_ZERO_LEVEL_ANSWERS.md | 82befe76638e6039a4c12c5283b100a868cc96d343fc1625bb4896b2ee4765f2
C21 | sha | T5\cl702_planted_signal_codex_answer\REPLY_CL709_CODEX.md | f7a4eb0d744f26f8a7e15b2ba3d58c69be09d6c20829d4bbd7da2397a47de94a
C22 | sha | T5\cl720_planted_zero_seeds_consultation\PACKET_ZERO_LEVEL_SEEDS_r2.md | e31dd951def828d88217918f76b4703eda73cb6ad2e77ea053e537da3260efbd
C23 | sha | T5\cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r7.md | 370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329
C24 | sha | T5\cl720_planted_zero_seeds_consultation\fable_response.md | a6e1526262cf7fa5dd3b3c014e385d4f2d364ece20477cf5f1db50f791f168de
C25 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C26 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_03.md | 91b49f3fae24d45244e84081b9c1c92606e8081bc49ca2ad10c1601dd22bb31f
C27 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md | 68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc
C28 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C29 | sha | T5\cl162_policy_pipeline_code\FREEZE_RECORD_v1_1.md | 034288e07da7fab50b8ea2c8dd3da483aae05918a3071b88902da93adbade3b5
C30 | sha | T5\cl224_policy_label_variants\FREEZE_RECORD_v1_2.md | 3d809ffc4090c783d286313cb9997bf626821af1ddd820c1936dc73ce95c0577
C31 | sha | T5\cl231_policy_stage_real_run\REPORT_CL231.md | acd8d4e5eb064f62def7ae2ebcb0c5dbb544f4bb7eb009e3ff684c859934447f
C32 | sha | T5\cl162_policy_pipeline_code\REPORT_CL162.md | 5088459b75eb6c1c3f00d4f5b3afbd10c56b6e6d614c12bd45f5a6b8a537d15f
C33 | sha | T5\cl709_planted_signal_answers_gate\cost_levels_cl709_run1.txt | ac3230e583149128e095c432eb31d97d02cecc554dd8ca8f64bda784eea8da19
C34 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\labels.py | 8aaa2dfda3d182893436c723b9e345fd3f47d3e5b37fcc00920267e2732cae22
C35 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60
C36 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C37 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C38 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 421fc9a43e2658855bbfb7191db5412120a56a1cbde82f604fc672d8b2f22a8e
C39 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\label_variants.py | 6ad40be281fd4e432b5251e2b6edaf05030a57e0e0910e50d3fd3085e9b72d91
```
