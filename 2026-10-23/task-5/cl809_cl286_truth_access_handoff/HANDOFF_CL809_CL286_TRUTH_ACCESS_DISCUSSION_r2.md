# CL809 交接：AutoBot nuPlan 噪声对照（CL286）正式读真值的讨论材料（给新审查会话“CL286读真值审查”）

Tier 1 - 交接写错的代价是新会话带着过时的状态准备讨论；恢复途径是新会话按第 2 节通读原件，以原件为准。本文件不批准任何运行、任何真值访问。
Action: none
写于 2026-11-30 2026-11-30 21:53，旧主审查会话（skills 发布 `T5\cl635_skills_release_active` [C01]）。收件：负责人新开的审查会话，会话名“CL286读真值审查”（负责人可改名，改了以后以他起的名字为准）。

## 0 为什么要新会话

CL286 原审查会话按 11-23 的交接 [C02] 开出；11-24 至 11-26 由 Codex 统筹，那段时间把合成 N 演练收了尾 [C03][C04]。此后，CL286 没有哪个审查会话在跟。负责人 11-30 21:50 决定：旧主审查会话只做统筹，CL286 读真值的讨论交给新会话 [N01]。

## 1 你的任务

1. 准备一份讨论材料，供负责人和你讨论“AutoBot nuPlan 噪声对照能否开始正式读真值”。负责人的规矩是：nuPlan 正式读真值要在讨论之后单独决定 [N01]。所以在他说可以之前，你不写任何放行、派发或读真值指令。
2. 材料写成一页，按 research-core 第 5 节的四部分写：我的决定与方法、理由、主要风险与什么会改变判断、至多一个备选。另外附核对表（项目｜出处 file:line｜结果）。
3. 材料必须回答下面这些问题：
   - (a) **已经过了什么。** 合成 N 演练 P1–P5 已接受，P6 记为 UNKNOWN 并作为证据限制带入 [C03][C04][C05]。要讲清楚 P6 UNKNOWN 对正式访问意味着什么、靠什么补。
   - (b) **15 次访问的次序与角色**，以及每个角色读什么、写什么 [C06][C07]。
   - (c) **research-core 第 2 节点名的剩余差别**：身份绑定、生产次序、访问串行化、崩溃处置。逐项写出已有证据，或者写明缺什么。
   - (d) **11-25 以后的变化有没有影响 CL286。** 至少核这几件：
     - Wayformer 修订 04 r5 第 34 行：AutoBot 已登记的噪声读数不重算 [C11]。
     - 修订 04 第 41–42、59 行：越界份额两种模型都披露，AutoBot 的数在 Wayformer 读标签前用同一代码绑定 [C11]；补充 07 给出了 AutoBot 的数 [C12]。要确认 CL286 的读数和报告路径有没有为这项披露留位置。
     - CL807 把 CL286 冻结代码移植到 Wayformer。移植只能另存新文件，CL286 冻结字节不得改动；要核实确实没有改动。
     - 噪声登记附录 03 的句子读数只在 0.1 m [C13]。
   - (e) **11-23 的 WALK/EVIDENCE [C08][C09][C10] 哪些行已经过时。** 机器、盘、卡、绑定摘要都要核；过时的写明需要什么增量。
   - (f) **241 上的资源冲突。** 依 CL800 的记录 [C14]，CL739 的植入信号对照真实运行在 241 上；依 CL799 补充 01 [C15]，CL417 正控的训练窗台账也在 241。读真值的运行在哪张卡、和它们怎么排，要给出建议。服务器现状一律只写“执行方读数”，你自己不连服务器。

## 2 要通读的原件（读完再写结论）

- 规格 v0.3 [C06] 与规格补充 01 [C16]；代码冻结记录与修订 01–03 [C17][C18][C19][C20]。
- 11-23 交接 [C02]，以及它点名的 N 启动裁定链 `cl579*`。逐 SHA 用 `T5\cl750_t5_index\out\find_t5.py` 查。
- 合成 N 演练终报（`cl286_noise_controls_execution\N_FINAL_REPORT_20261125\`）、有条件接收 [C03]、P6 补充 [C05]、统筹交接补充 02 [C04]。
- 11-23 的 WALK、EVIDENCE 与 r2c 增量 [C08][C09][C10]。
- 逐抽收益的四项裁定：`cl524_cl286_raw_gains_consultation`、`cl535_cl286_revision09`。负责人 11-23 00:25 的原话是“你要我裁定的全部照办”，先在台账里读原话 [N02]。
- 台账 Google Doc `10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU` 中 CL286 的全部条目，研究日志 `13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk` 第 127–131 节 [N02]。

## 3 不要做的

- 不打开任何真值、封存判定、DEV_TRUTH 访问日志。受保护路径（含 sealed、封存、truth、真值、DEV_TRUTH、confirmation 的路径；以 `_s` 结尾的顶层目录；含 judgement 的顶层目录）都不开 [N02]。
- 不改 CL286 的任何冻结字节。如果发现非改不可，写成待负责人处置的事项，不自己改。
- 不重跑 N 演练；补充 02 [C04] 已写明无需重跑。
- 不对 241 上正在运行的任务发信号，也不改动它们。

## 4 工作方式

每轮先调 `research-core`；读结果和下判断时调 `result-reading-discipline`；准备启动材料时调 `pre-launch-gate`。提交检查用 `T5\cl801_reviewer_tools_v5\commit_gate.py`。回复用中文；路径与 SHA 放在同一个 bash 代码块；写进文件的时刻从紧前一次读钟的输出复制。讨论材料写完放在 `T5\cl809_cl286_truth_access_handoff\` 之后新开的编号目录里，交负责人。

```claims
N01 | nocode | 负责人在本会话中的原话与安排，不是对代码的断言
N02 | nocode | 阅读指引与禁止事项，不是对代码行为的断言
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl576_cl286_handoff\HANDOFF_CL286_N_LAUNCH_2026-11-23_1331.md | bff0ff560bb1031a245a878b1a53135abeaec81fb78c175a220f839d9491bfc3
C03 | sha | T5\GATE_CL286_N_FINAL_R1_CONDITIONAL.md | 689373874a2da66ca888a8219455d5e84316297813cef87f99ed4e3ef6c4f2c2
C04 | sha | T5\HANDOFF_CLAUDE_RESEARCH_HQ_20261125_ADDENDUM_02.md | 87bc0c0bf3f2f29fd088fec6afe72d9bf5c4d77bd027c00041288575e36bc6e1
C05 | sha | T5\cl286_noise_controls_execution\N_FINAL_REPORT_20261125\p6_original_runlog\ADDENDUM_P6_ORIGINAL_RUNLOG_r2.md | 95b48f197d4f9f343a3d3531200e2ee65f6adb19a9d3db3314ae68600ab9487b
C06 | sha | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7
C07 | sha | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | aae02cec87cf3d8ae41a114ba2bbd4e58bd3db9668a6264ef1b95cc04e9b1839
C08 | sha | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | aae02cec87cf3d8ae41a114ba2bbd4e58bd3db9668a6264ef1b95cc04e9b1839
C09 | sha | T5\cl577_cl286_n_prelaunch\EVIDENCE_CL286_N_20261123.md | 697634956530c6b7b97806e46b598ee6ade92f2b041908f08e543a877c5f74b0
C10 | sha | T5\cl577_cl286_n_prelaunch\WALK_EVIDENCE_CL286_N_R2C_DELTA_20261123.md | 60831ee12ee1feac583cda9a4164bec8c5e00f3e53a6cd115342430fee10620b
C11 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C12 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP07_AUTOBOT_BOUNDARY_20261130.md | 3c9453a2b0c11964a3350eee18799b6a470f93789151ba4209dd1b10805fa05f
C13 | sha | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504
C14 | sha | T5\cl800_cl739_real_run_dispatch\RULING_CL800_POLL_AND_START_r2.md | b1577e1e8e3057b7cdfc5fd2ce2ce159cb0bd924a0e761da233572e0e8ab0885
C15 | sha | T5\cl799_cl417_positive_control\SUPPLEMENT_01_CL799_P4_CORRECTION.md | e22056973da81c964d2297eca8d82425d5f54be8c73f898e2fb1013f9abd62a1
C16 | sha | T5\cl286_noise_controls_execution\SUPPLEMENT_01_SPEC_CL286_v0_3.md | 6092513594e001515dc0bb03710d27e150a491e5bee7b6973c0eaf7db34c197b
C17 | sha | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286.md | c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f
C18 | sha | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_01.md | 066ac17e6a83f55517d655ab6bb724f975a3737e37d03c5374c2f1311a053b2d
C19 | sha | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_02.md | 5711e3736cbe2147aa46e6e670109d6908621b516ea49e532d3331efe104b0e3
C20 | sha | T5\cl286_noise_controls_execution\CODE_FREEZE_CL286_AMENDMENT_03.md | a1b4f6f317690f84ae5310a38ba6941259b4c730e8e7fe93c6dc1a6219aa8843
```
