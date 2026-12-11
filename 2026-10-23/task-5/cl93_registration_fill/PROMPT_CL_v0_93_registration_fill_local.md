# 执行任务 CL v0.93：训练前登记记录的本地补齐——把已保存裁定逐项绑定到登记记录（仅本地）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.93：登记补齐本地任务」。用户批准原文另存为批准附言并绑定；冲突时附言优先。建议新开本地会话执行；**不连接服务器**。

依据：用户 2026-10-31 01:41 裁定（`cl91_pretraining_plan\RULINGS_2026-10-31_0141_parallel_prep.md`，c58fd5d260c64b7b8aec8d2bfb824d8ab8c9046511d9ee616c60d88ef762505a）：「现在可起草小型本地登记补齐提示，与 CL90 文件互不重叠。只把已保存裁定逐项绑定到登记记录，列完整来源 SHA 和冲突表；不得把历史未决事项补写成当时已批准，不改冻结原件，也不替你裁定那 37 个字段。」以及「依赖表要同时交付：每个未闭合项列『阻塞哪一步、依据、关闭证据、谁来裁定』。」

目的：CL v0.86 交付的登记记录（DRAFT_NOT_FROZEN）里有多处「用户原文待核」，当时是因为执行机器上没有用户 10/28 19:00 的裁定原文；此后用户已把该原文与 10/30 的多份裁定逐字存档。本任务只做一件事：**逐项找到原文、绑定来源、改写状态**，并把审查方起草的依赖表 v1 逐条核成 v2。

## 0. 边界

- 新文件只建在 `D:\Codex\2026-10-23\task-5\cl93_registration_fill\`。所有登记记录的修订版以新文件名另存（`…_v2_DRAFT.md`），CL v0.86 原件与 `freeze\` 下冻结草稿**原样不动**；`cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_APPROVED.md`（b1022060…）等任何已批准文件不读不改以外的事不做。
- 不读、不写 `cl90_c2r_0001_readonly_check\` 与 `cl92_server_env_read\`；第 0001 批状态只引用 `cl88_1_c2r_tools\STAGE_C_RUN_REPORT.md`（307af6c5…）。
- 不裁定任何事项：`CONFIG_DECISIONS_PENDING.md` §1 的 29 键与 `RUN_CONFIG_TEMPLATE.json` 的 37 个待定字段，本任务只允许把状态从「待核（原文未找到）」改为「原文已核（来源 …）」或保持「待核」，**不填 `proposed_value`、不改「待裁定 / 待试跑」为任何已定值**。
- 不补写历史：一条裁定的生效日期 = 它所在裁定文件记录的实际日期；10/30 才定的规则（例如「每个完成的 epoch 都保存」）不得写成 10/28 已裁定；A5「保留协议人群、缺失记为覆盖问题、路径待定」只能照用户原文登记，不得写成 B1 已批准。
- 与 CL v0.86 附言（`cl86_training_gate_prep\APPROVAL_NOTE_CL_v0_86.md`，6a9f4199…）一致：一切仍为 DRAFT_NOT_FROZEN；「可签版」只供审阅。

## 1. 依据文件（先核全 SHA，任一不符即停）

**登记记录与清单（CL v0.86 交付）**
- `cl86_training_gate_prep\CL86_REPORT.md` 1e580994b6f63526719ddd9dcc8f9f773806aa9d8a831d60ec0c6d9538e8cf88（待核项见第 24、139–140、152–155、167–168 行）
- `config\CONFIG_DECISIONS_PENDING.md` 4920fef8487062a484520056cc523c896072af43502581f2e2a1e0bbd68ad83e；`config\RESOLVED_MODEL_CONFIG_v2_DRAFT.json` 143ce01561062537051596c8f29287f9192f041fe62efd51a715a2dd70010f29；`config\TRAIN_PY_VALIDATION_REVIEW.md` e1d59f749fac01aebb10d1330b67c97042f48ec02775a2baee5d467fa033bce8
- `freeze\TRAINING_SET_FREEZE_v1_DRAFT.md` 8fdffb24841c5bac4db8d2507ffd5f8e14b4746125e285c3eda2e3b3c2e55615；`.json` 0ccd0303cd662615e30b51a15103b5bae84f42466481e8d2d9b082605ef90a56
- `records\ERRATA_BRIDGING_RECORD_v1_DRAFT.md` 3854c8e4f95940f858b9316a02d5dd07e8f7c8fe2c78cce29a03409d8be53f89；`records\SEVENA_REGISTRATION_v1_DRAFT.md` c94082f108e71d70cdff484418cdb7b120b4cdd952741b5a1f65075af6024f72；`records\CANDIDATE_HISTORY_AUDIT_RECORD_v1_DRAFT.md` ba2c8ceb78ab7b3e5977e3b2c3b7cad9bf7b9371e22d707dd02aa35a1218e166；`records\STAT_GATE_RECORD_v1_DRAFT.md` f013228ac2b30abbfefec50b4626cd369f58884eea3636cccfbf151cea63c249

**用户裁定原文（逐字存档；只引用，不改）**
- 10/28 18:59:18：`cl86_training_gate_prep\RULINGS_2026-10-28_1859.md` 2a9855f766a591de96e3a901a2a3f8865b706f4b8088f210a894ba25dcbc7406
- 10/30 13:57：`RULINGS_2026-10-30_1357_training_config.md` 23f4994a9b0f4316d55bdfe56ebad551a40bab6a35ef4579c93b853f91b68d10；14:03：`RULINGS_2026-10-30_1403_entrypoint_rules.md` d516e78159d0d75a4ed412b8e44a1f90f27c49e838e44c30ed5bf49a784e16ca；14:09：`RULINGS_2026-10-30_1409_shell_lineage_coverage.md` c0c765c917187fb5aa491c8cb42c95be72d1d944fda8862446a6202a719260c0；14:17：`RULINGS_2026-10-30_1417_closeout.md` 5d451fe198a3d100c070a1815adb5366381a6a3e9c0ac9857e7598e916fe0a53
- 10/30 23:14 / 23:20 / 23:24 / 23:36：`cl89_training_entrypoint\RULINGS_2026-10-30_2314_ledger_direction_review.md` d610008aab5d79af2fbb652a10130fb54a1e260fbdc66a6f243fd24e0cac607d；`_2320_cross_root_resume.md` 43422bb4af2d6896b15523f0d0f8d2cfcb1dc08ca6580e64fa3eee047960ff24；`_2324_verification_records.md` e11d734b22123e51a3e70a53eaf9f55d1d52aa60d80cd8d4b0c1d98f1f5b2286；`_2336_effective_record.md` 95d738e07e9203f1d9f73fbae111ceb2447ee95df7c50108e2d6e4155632ee4d
- 10/31 01:41：`cl91_pretraining_plan\RULINGS_2026-10-31_0141_parallel_prep.md` c58fd5d2…
- 批准附言中含裁定的：`cl86_training_gate_prep\APPROVAL_NOTE_CL_v0_86.md` 6a9f4199…（SHA 由执行方实算登记）；`cl89_training_entrypoint\APPROVAL_NOTE_CL_v0_89.md` 6a8b4b26256d5f8ac98b6cb11127978a87576ed8106ebdbf75e6845255b31605

**其他输入**
- `cl89_training_entrypoint\REPORT.md` 8aee559f…、`ENTRYPOINT_DEVIATION_REGISTER_v1_DRAFT.md`、`RUN_CONFIG_TEMPLATE.json`（SHA 实算登记；只读，用于核对「37 个待定字段」的名单，不填值）
- `cl88_1_c2r_tools\STAGE_C_RUN_REPORT.md` 307af6c5513dad9c82f8e4c2d8a03e3fddeed75a862dc6d566d75db24ef96c3e（各批提交状态；冻结草稿的第 2–5 批可填的只有回执中已有的 token / 记录数，产物 SHA 仍待服务器读取）
- 审查方起草的依赖表 v1：`cl91_pretraining_plan\DEPENDENCY_TABLE_v1_DRAFT.md`（SHA 由执行方实算登记；**它是待核输入，不是裁定**）

## 2. 做什么

**2.1 原文绑定表（主交付）**：对 CL86 报告与 `CONFIG_DECISIONS_PENDING.md` 中每一处「待核」「原文未找到」「原文待核」，建一行：待核项 / 所在文件与行号 / 在哪份裁定文件的哪几行找到原文（引用 ≤ 2 句，逐字）/ 新状态（原文已核 | 仍待核 | 原文存在但与登记文本冲突）/ 该裁定的实际日期。至少覆盖：A5 措辞；CL80 #9 等价性条件；#10 时间登记；#21–#23；种子顺序（20261006 先行）；`max_epochs` 取上游 100 为「转录的上游值」；每 epoch 保存 / monitor=None / 不按 mtime 自动恢复（10/30 13:57，不是 10/28）；「读取时不重排」指 agent / 槽位顺序（10/30 13:57 追溯到 10/26 21:33）；第 8 批 S 来源 = ACCEPT_EXPECT `expected_set.json`（10/30 13:57）；D2 引用位置（STAT 补充登记第 217 行）；D1 评分帧 21–50 全有效（10/30 09:47，附言）；`max_data_num ≥ |H|`（10/30 13:57）。

**2.2 冲突表**：登记文本与用户原文不一致、或两份裁定之间措辞不一致的，逐条列出：两边原文、差异点、**不给结论**，标「待用户裁定」。

**2.3 记录修订版**：四份 `records\…_v1_DRAFT.md` 与 `config\CONFIG_DECISIONS_PENDING.md` 各出 `_v2_DRAFT`：只改状态栏与来源栏、追加「来源」小节；每份附逐行变更清单（旧文 → 新文）。冻结草稿 `freeze\` 不出 v2（第 2–5、1 批的产物 SHA 本任务无法取得；只在报告中列「可由回执填入的字段」与「须服务器读取的字段」）。

**2.4 STAT 门的分层登记**（用户 01:41 第 4 点）：在 `STAT_GATE_RECORD_v2_DRAFT.md` 中把已完成与未完成分开，并把每项标为「约束训练批准」或「约束 confirmation 推断」或「待用户定归属」：
- 已完成、可复用、**不重跑**：CL v0.69.1 r2 合成验证（20/20；G1 0.0305；V1 0.023 / 0.034 / 0.0375；`vehicle_date_dependence` 0.512 只报告）——来源文件与 SHA 由执行方从 `cl69*` 目录实算登记。
- 未完成：D1–D3 分段解释的批准与签字；20 个运行格结果按 G1 / V1 规则的登记审阅；真实数据依赖（0.512）的处理与「确认阶段前仍需处理依赖」——后两项按 CL86 §3.3 第 4 行原话保留为未解决。

**2.5 依赖表 v2**：以 v1 为底，逐行核「依据」栏引用的文件与行号是否存在、原话是否如此；核不到的改标「审查方推断，无原文」；补上本任务新绑定的来源；**不改「谁来裁定」栏的归属，不删行**。新增行只限本任务发现的、v1 漏列的未闭合项。

## 3. 交付后停

`cl93_registration_fill\REPORT.md`（含原文绑定表、冲突表、变更清单索引）、五份 `_v2_DRAFT`、`DEPENDENCY_TABLE_v2_DRAFT.md`、`DELIVERY_MANIFEST.sha256`（输入与输出全部 SHA）。不连接服务器；不改任何原件；不裁定；不填 37 个字段。
