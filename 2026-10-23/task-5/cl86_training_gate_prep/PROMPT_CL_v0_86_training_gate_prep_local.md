# 执行任务 CL v0.86：C-2 运行期间的训练前门槛本地准备（只本地；不连服务器；不用 GPU）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.86：训练前门槛本地准备」。用户批准原文另存为批准附言并绑定；本提示与附言冲突处以附言为准。新开本地会话执行；与正在进行的 C-2（阶段 C 执行会话）互不相干，不得读写 `cl83_*` 各目录下的 `evidence\`。

目的：C-2 结束后，训练前还要过四道门（协议 v1.2 第 290 行第 4 条：7a 计数与共同步长登记、候选历史信息审计、训练配置冻结、STAT-INFERENCE）并成文训练集冻结记录。本任务把其中**不依赖 C-2 结果、不需要服务器、不需要用户新裁定**的部分先做成可签的草稿，并把需要用户裁定的事项整理成清单。全部产出状态 DRAFT_NOT_FROZEN；本任务不冻结任何东西，不批准训练。

依据（执行方先核全 SHA，任一不符即停）：
- 门槛盘点与清单：`cl67_training_gate_inventory\INVENTORY.md` 72e66c0c753b0df4cf6c345aa7a71661893f87a368d3e5a309eab56b9a1f58e4；`cl77_training_approval\TRAINING_APPROVAL_PACKAGE_CHECKLIST_v0_77_DRAFT.md` 5c777c15780feecb74db1325f6cf4136f8b839ecfa59d157ebbd1b758bea610f；`cl77_training_approval\INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md` cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6。
- 登记稿与冻结规格：`cl68_training_gates\REGISTRATION_DRAFT_v0_68_1.md` 4f13fa5c359b94b1edb22266d1567b21f54bb783c392d1e07a23603e755bdbcc；`TRAINING_CONFIG_FREEZE_SPEC_v0_68_1_DRAFT.md` 8fec7d4ce44d40dd8468542ce2797f469615cb3136084f6d382f8967f1da2ff1；`ERRATA_BRIDGING_RECORD_v0_68_1_DRAFT.md` 2985a425f520bb313d972512c3a54238ed1ecee347c287ea786e6627f1faa914。
- CL v0.80 / v0.81 本地准备：`cl80_local_prep\CL80_REPORT.md` bbad3f76235f57003a5b6ae843d0761da69cf5fa8e3b6885fb1ce0980613ecfb；`RESOLVED_MODEL_CONFIG_DRAFT.json` 6e5e4a6686df8befa90e9657a7a0df9861dca36f1eefe30344ef1d4b857fdfee；`REPO_LOCK_DRAFT.json` 37a1354365c3430763b1ca5c2943424f108824e4a04a800ae677fa3d6271fcc5；`CHECKPOINT_AND_OUTPUT_RULES_DRAFT.md` a02ad5f3a10030dc956714bce50d491dcb2a5feb62ae29cf0d97a8330a0cd91f；`ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md` 180a388a6b952b9659e48c9788a476a76f0516db508b9ab790d106095c6cff08；`cl78_window_counts.py` affe4af46e2c44640578907a873f76b183d6ae70d964adb17e19ff8a6b739b01；`cl81_local_prep\CL81_REPORT.md` d28b627f9778fc445f46e1fec84dfef5f1bbf8283a7137d186220f60a792b223。
- H5 侧证据：`cl75_driver_v4\SERIAL_RUN_REPORT_v4.md` f283ea1c97807757bdb15de85c80415e7c7860d8fea8e6889fc9dd2be388566c 及其勘误 `ERRATUM_SERIAL_RUN_REPORT_v4_r1.md` ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016；`cl75_driver_v4\HANDOFF.json` 9c20b9ec9fb86a2ade7a9c61d95caa670ce56f8813379220066d82d240d59322；第 6、7 批补证 `cl81_b0_supplement\STAGE_B_REPORT.md` 199acab6d108595b01022ba2096463cf7bbe72cf7d6890c189cf406b3b46a2bd 与 `STAGE_B_ADDENDUM_B0.md` 2ec8fe61ad50a531ff329318cb7dce1d1ce2dd18308fcf4f6baf35ffb8c80f6f；dev：`cl82_dev_v1_evidence\CL82_REPORT.md` 3d4675ab972272ac3e14f8a01e8da6b619fe47d6aec06398ca6dbab7ef5be656、`R2_SUMMARY.json` 8f7e36ecb5fae5651d1bd48fe4ed9e46aecb81929dacdf20ce7815f51fd2c750、`R2_ELIGIBILITY_2915.csv` bcc3950b9e13670b368f5ade3b062855e365ab834e449084883cace53b57c2e0；`cl84_r14_r2\CL84_REPORT.md` 4c3aa0d54e2c6a5197715020d744b6a98a6e91d220e762a17009b5d216537839、`ELIGIBILITY_DISCREPANCY_REGISTER.md` 4a5b1a12c71f90eab28a162c3377014f6d682b1f83860847d1a7c73a755fbc63、`R14_R2_MAPPING_14.json` 5072a08573a1b8dcbb22f35b5698d5ebbf5c47a23dcd99c3274984378fb47484、`SCORING_FRAMES_ASSERTION_2915.json` 1b26eb22d27c14283291c5e8e75aa41398ae5537664589434d0ef0f01a0ddc5f。
- 最新服务器只读观测（账本 status、控制目录、余量）：`cl83_4_c2_tools\evidence\preflight\attempt_01\stdout.jsonl` 40fd17581f75829bfbc6319217e1b187e28fb75721d94f209f77f06cccbdd69c（只读取这一份文件，不进入该目录的其他内容）。
- STAT 合成验证结果：`D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\`（`SUMMARY.md` 0554fb96a95f97c912b2aa6c56fe25d799b3dc8267d2da0897b750b2a2a1357d；`CL69_1_REPORT.md` 150182fde501335980294544f0652b4339a455755a49e3a25e76ffa7d46e7ae9；20 个组合 JSON 以目录内 `SHA256SUMS.txt` 为准）。
- 协议 v1.2 与 STAT 补登记、`pretraining_readiness_2026-10-21\` 下各文件的 SHA 以 `INVENTORY.md` §1 所列为准，使用前逐一核。

## 0. 边界
- 只本地：不 SSH、不连服务器、不用 GPU、不启动云端任务、不安装任何包（本机缺什么只报告）。
- 新目录 `cl86_training_gate_prep\`；本任务只写该目录。既有文件一个不改；读取既有目录中的代码一律 `python -B`，不产生 `__pycache__`。
- 不读写 `cl83_1_c2_tools\`、`cl83_2_c2_tools\`、`cl83_3_c2_tools\`、`cl83_4_c2_tools\` 的 `evidence\`（上面点名的那一个 preflight stdout 文件除外），不读 `cl83_4_stage_c\`。
- 数值规则：每个数值、SHA、状态词都从文件抄录并注明来源文件、SHA 与行号或字段；找不到的写「未找到」，不凭记忆、不从报告转述里推断回执值。报告里的转述只能标为「报告转述，待回执核对」。
- 第 2、3、4、5、1 批（C-2）的一切数据留空，标「待 C-2 回执」。
- 本任务不作任何裁定：A5、D1 资格口径、dev 残留验收、batch size、种子以外的配置偏离等都只整理成待裁定清单。用户此前已作出的裁定，按其原文引用（来源：各批准附言与 CL80 / CL81 报告中引用的用户原话），不扩大。

## 1. 交付物

### P1 训练集冻结记录模板与预填（v0.77 §B）
`freeze\TRAINING_SET_FREEZE_v1_DRAFT.md` 与 `freeze\TRAINING_SET_FREEZE_v1_DRAFT.json`：
- B1：第 1–20 批每批一行：batch_id、token、账本终态、`0.h5` SHA、provenance SHA、tree_state、|S|、|A|、|H|、类 I 计数与明细、int 形式 kalman_difficulty 条数、WRITE / EXPECT / VERIFY 墙钟、来源文件与 SHA。第 6 r2、7、8（CLOSED_RESIDUAL + ACCEPTANCE e85e1ae1…）、9–20 批从本地证据预填；第 2–5、1 批留空。
- B2：第 6、7 批补证结果（B-0 阶段 B：CONSISTENT 两批的 anchors / targets / 容差内差异数）按原文抄录。
- B3：逐批恒等式 |H| − |A| = (|S| − |A|) + (|H| − |S|)（v0.79.1 §1），训练与 dev 分开汇总；Σ|H| 对期望 705,826 按 v0.74 §8.2 的措辞写「期望 / 实际按批登记」，不写成相等。
- B4：dev-v1 绑定：`0.h5` / provenance SHA、tree_state c9257f7b…、账本 CLOSED_RESIDUAL、H = 2,132、T = R = 2,915、T∖H = R∖H = 783（769 FILTER_SILENT + 14 EXCEPTION；14 项 R14-r2 MAPPED 的限制 L1 / L2 按 CL84 原文）、D1 资格口径分歧登记（ELIGIBILITY_DISCREPANCY_REGISTER 原文）、A5 状态「待裁定」。
- B5：读取与预处理绑定（base_dataset c190bd89…、读取配置 c9986209…、checker dee55254…、MetaDrive f4b440f4…、common_utils f26f3866…）。
- B6：定义与边界声明文本草稿（v0.74 §2.1、§2.6、§8.1；B-2 的 14/14、1.461 m），只引用原文。
- B7：余量表：各批 actual / 预占 / 阶段上限；最新账本 status 读数（preflight stdout 第 8 行）与 free_bytes、四闸读数（第 11 行与判据原文），注明观测时刻。
- B8：遗留产物登记：第 6 批 run-1 保留产物（HELD_CLOSED）、旧 1 GiB HELD 973eb53b…（账本中仍为 HELD），只登记现状。
- 每个单元格要么有「值 + 来源」，要么是「待 C-2 回执」「未找到」「待裁定」。

### P2 最终配置草稿第二版
`config\RESOLVED_MODEL_CONFIG_v2_DRAFT.json` 与 `config\CONFIG_DECISIONS_PENDING.md`：
- 从 `RESOLVED_MODEL_CONFIG_DRAFT.json` 出发，每个键改为四栏：`upstream_value`（来源 SHA 与行号）、`category`（上游默认 / 协议要求 / 偏离-待裁定）、`proposed_value`（只填用户已裁定的：固定 epoch 取上游 `max_epochs` 抄录值待入口解析核实、不做 early stopping、每 epoch 存 checkpoint、主检查点 = 最后 epoch、种子 20261006 先行、wandb 等外联关闭、`load_data_workers` 走 worker patch、学习率不随 batch 缩放、`train_batch_size` 上游 128 / 拟采用「待试跑」/ 冻结值空、输出目录 `P/runtime/train_autobot_v1/<seed>/`），`frozen_value` 一律为空。
- `CONFIG_DECISIONS_PENDING.md`：把所有仍为「偏离-待裁定」「待核」「待试跑」的键逐条列出：键名、上游值、候选值与后果、是否阻塞 GPU 试跑；并列出只有实现运行入口后才能得到最终解析值的项。
- 本机环境报告（只读 `python -c "import ..."`，不安装）：本机各 Python 中是否有 torch、lightning / pytorch_lightning、h5py、numpy 及版本；据此写明训练入口的本地实现与测试能否在本机进行，或需要哪种环境。
- 核对 `train.py`（绑定副本 1e1cdb74…）中验证集的使用方式（是否每 epoch 跑验证、验证集从哪个配置键来、缺省时能否不跑），只抄录行号与原文，供 dev 选项使用。

### P3 门槛登记文件（可签版草稿）
- `records\CANDIDATE_HISTORY_AUDIT_RECORD_v1_DRAFT.md`：A1–A5。A1–A4 按 v0.68.1 原文；A5 按用户 10/28 19:00 裁定措辞「保持协议评估总体、缺失属覆盖问题、实现路径待定」，并附 CL82 / CL84 的 dev 覆盖事实（数量、分类、R14-r2 结果与限制、D1 分歧）作为附件，不作裁定。
- `records\ERRATA_BRIDGING_RECORD_v1_DRAFT.md`：由 v0.68.1 草稿改成可签版：等价性结论与适用条件（用户 10/28 19:00 对 #9 的裁定原文）写入正文且正文与附件一致；时间登记按 #10 裁定（批准日留空待用户签署当日填写；s* 文件文内无日期如实保留；dataset_update_20261025 的 10/23 作为带来源的历史记载；不宣称历史时间要求已全部独立证明）；授权链沿用 CL80 核出的路径与 SHA。
- `records\SEVENA_REGISTRATION_v1_DRAFT.md`（C1–C3）与 `sevena\`：定义与枚举单位按 v0.68.1 §C；把 CL80 #21–#23 的裁定落实到工具副本 `sevena\cl78_window_counts_v2.py`（原文件不改）：`eligible` 只表示 S 成员资格；`city` 从已绑定的 split 映射文件取（找到该文件并绑定 SHA；找不到则写明）；`starting_frame` 从生产读取配置 c9986209… 核出并绑定。重跑 CL80 的 4 项本地测试并补 city / starting_frame 两项；给出 `sevena\PROMPT_CL_v0_78_server_scan_DRAFT.md`（只读扫描提示草稿：先扫第 6–20 批与 dev 两个候选总体，第 2–5、1 批在其 expected_set.json 存在后再扫；S 来源按 §C2 取用规则；只读、不经 preprocess；每次 SSH 规则同 CL v0.82），本任务不执行。
- `records\STAT_GATE_RECORD_v1_DRAFT.md`（D1–D3）：D1 训练前三项的完成证据——统计实现与单元检查（VERIFICATION_REPORT 9/9）、合成验证 20 个组合（逐情景 × 效应列出 family_noncoverage_rate / family_false_positive_rate / 覆盖率、G1 与 V1 判定、bootstrap_index_sha256 是否全部等于 9161af3c…、manifest 绑定），只按 `SYNTHETIC_DGP_SPEC.md` 与 v0.69.1 r2 提示登记的 G1 / V1 规则判定，不新增阈值；元数据跨日依赖审计；D2 的时点说明；D3 失败规则。开发侧跨日依赖诊断标「训练后、确认前」。

### P4 报告
`CL86_REPORT.md`：提示与附言绑定；各文件 SHA；每个产出的来源清单；本机环境；待裁定清单汇总（分为「阻塞 GPU 试跑」「阻塞训练集冻结」「阻塞训练」「不阻塞」四类）；未找到项。交付后停。

## 2. 不在本任务内（各自另批）
C-2 结果审查；第 2–5、1 批的冻结记录填写；dev 残留验收与 A5 裁定；训练入口实现；GPU batch size 试跑；配置冻结；服务器 7a 扫描；训练。
