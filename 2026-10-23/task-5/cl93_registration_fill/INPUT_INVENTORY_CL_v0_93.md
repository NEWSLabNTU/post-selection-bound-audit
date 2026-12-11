# CL v0.93 输入清单（第一步交付；DRAFT_NOT_FROZEN）

生成时刻：2026-10-31（本机，UTC+08:00）。SHA 与字节数由脚本从文件现场实算，不手抄。

依据：附言第一节第 1–2 条（确切路径＋完整 SHA；前缀或无值的标「本次首次登记」；`cl69*` 改为确切文件）。第 3 条：清单内原件只读，所有原件均不修改，修订版只写 `cl93_registration_fill\`。

到此步为止：只算了 SHA、读了下述用于定位的文件；没有写任何修订稿，没有连接服务器，没有读取 `cl90_c2r_0001_readonly_check\` 与 `cl92_server_env_read\` 的内容。

## A0 任务绑定

| # | 确切路径 | 完整 SHA-256 | 字节 | 期望值来源 | 核对结果 | 角色 |
|---|---|---|---:|---|---|---|
| 1 | `D:\Codex\2026-10-23\task-5\cl93_registration_fill\PROMPT_CL_v0_93_registration_fill_local.md` | `c038a8597cc6945e4b160d0c3552134fa97574f8bcc90f82c07126712cb6b662` | 9,048 | 用户派发消息 | 完整 SHA 相符 | 提示 |
| 2 | `D:\Codex\2026-10-23\task-5\cl93_registration_fill\APPROVAL_NOTE_CL_v0_93.md` | `14bf96518a00a6d0db760fc5d479c35c68e1bdc8f87a65089d412e75c640e306` | 4,892 | 用户派发消息 | 完整 SHA 相符 | 批准附言 |

## A1 登记记录与清单（CL v0.86 交付；config、records、freeze 均在 cl86_training_gate_prep 下）

| # | 确切路径 | 完整 SHA-256 | 字节 | 期望值来源 | 核对结果 | 角色 |
|---|---|---|---:|---|---|---|
| 1 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\CL86_REPORT.md` | `1e580994b6f63526719ddd9dcc8f9f773806aa9d8a831d60ec0c6d9538e8cf88` | 21,136 | 提示所载完整值 | 完整 SHA 相符 | CL86 主报告 |
| 2 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\config\CONFIG_DECISIONS_PENDING.md` | `4920fef8487062a484520056cc523c896072af43502581f2e2a1e0bbd68ad83e` | 14,521 | 提示所载完整值 | 完整 SHA 相符 | 出 v2 |
| 3 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\config\RESOLVED_MODEL_CONFIG_v2_DRAFT.json` | `143ce01561062537051596c8f29287f9192f041fe62efd51a715a2dd70010f29` | 79,359 | 提示所载完整值 | 完整 SHA 相符 | 只读 |
| 4 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\config\TRAIN_PY_VALIDATION_REVIEW.md` | `e1d59f749fac01aebb10d1330b67c97042f48ec02775a2baee5d467fa033bce8` | 13,631 | 提示所载完整值 | 完整 SHA 相符 | 只读 |
| 5 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\freeze\TRAINING_SET_FREEZE_v1_DRAFT.md` | `8fdffb24841c5bac4db8d2507ffd5f8e14b4746125e285c3eda2e3b3c2e55615` | 52,030 | 提示所载完整值 | 完整 SHA 相符 | 只读，不出 v2 |
| 6 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\freeze\TRAINING_SET_FREEZE_v1_DRAFT.json` | `0ccd0303cd662615e30b51a15103b5bae84f42466481e8d2d9b082605ef90a56` | 97,032 | 提示所载完整值 | 完整 SHA 相符 | 只读，不出 v2 |
| 7 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\records\ERRATA_BRIDGING_RECORD_v1_DRAFT.md` | `3854c8e4f95940f858b9316a02d5dd07e8f7c8fe2c78cce29a03409d8be53f89` | 14,295 | 提示所载完整值 | 完整 SHA 相符 | 出 v2 |
| 8 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\records\SEVENA_REGISTRATION_v1_DRAFT.md` | `c94082f108e71d70cdff484418cdb7b120b4cdd952741b5a1f65075af6024f72` | 13,246 | 提示所载完整值 | 完整 SHA 相符 | 出 v2 |
| 9 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\records\CANDIDATE_HISTORY_AUDIT_RECORD_v1_DRAFT.md` | `ba2c8ceb78ab7b3e5977e3b2c3b7cad9bf7b9371e22d707dd02aa35a1218e166` | 13,999 | 提示所载完整值 | 完整 SHA 相符 | 出 v2 |
| 10 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\records\STAT_GATE_RECORD_v1_DRAFT.md` | `f013228ac2b30abbfefec50b4626cd369f58884eea3636cccfbf151cea63c249` | 19,649 | 提示所载完整值 | 完整 SHA 相符 | 出 v2 |

## A2 用户裁定原文与含裁定的批准附言（四份 10/30 下午裁定在 cl86_training_gate_prep 下）

| # | 确切路径 | 完整 SHA-256 | 字节 | 期望值来源 | 核对结果 | 角色 |
|---|---|---|---:|---|---|---|
| 1 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\RULINGS_2026-10-28_1859.md` | `2a9855f766a591de96e3a901a2a3f8865b706f4b8088f210a894ba25dcbc7406` | 11,446 | 提示所载完整值 | 完整 SHA 相符 | 10/28 18:59:18 |
| 2 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\RULINGS_2026-10-30_1357_training_config.md` | `23f4994a9b0f4316d55bdfe56ebad551a40bab6a35ef4579c93b853f91b68d10` | 7,579 | 提示所载完整值 | 完整 SHA 相符 | 10/30 13:57 |
| 3 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md` | `d516e78159d0d75a4ed412b8e44a1f90f27c49e838e44c30ed5bf49a784e16ca` | 7,772 | 提示所载完整值 | 完整 SHA 相符 | 10/30 14:03 |
| 4 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\RULINGS_2026-10-30_1409_shell_lineage_coverage.md` | `c0c765c917187fb5aa491c8cb42c95be72d1d944fda8862446a6202a719260c0` | 5,806 | 提示所载完整值 | 完整 SHA 相符 | 10/30 14:09 |
| 5 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\RULINGS_2026-10-30_1417_closeout.md` | `5d451fe198a3d100c070a1815adb5366381a6a3e9c0ac9857e7598e916fe0a53` | 4,802 | 提示所载完整值 | 完整 SHA 相符 | 10/30 14:17 |
| 6 | `D:\Codex\2026-10-23\task-5\cl89_training_entrypoint\RULINGS_2026-10-30_2314_ledger_direction_review.md` | `d610008aab5d79af2fbb652a10130fb54a1e260fbdc66a6f243fd24e0cac607d` | 5,991 | 提示所载完整值 | 完整 SHA 相符 | 10/30 23:14 |
| 7 | `D:\Codex\2026-10-23\task-5\cl89_training_entrypoint\RULINGS_2026-10-30_2320_cross_root_resume.md` | `43422bb4af2d6896b15523f0d0f8d2cfcb1dc08ca6580e64fa3eee047960ff24` | 2,659 | 提示所载完整值 | 完整 SHA 相符 | 10/30 23:20 |
| 8 | `D:\Codex\2026-10-23\task-5\cl89_training_entrypoint\RULINGS_2026-10-30_2324_verification_records.md` | `e11d734b22123e51a3e70a53eaf9f55d1d52aa60d80cd8d4b0c1d98f1f5b2286` | 1,703 | 提示所载完整值 | 完整 SHA 相符 | 10/30 23:24 |
| 9 | `D:\Codex\2026-10-23\task-5\cl89_training_entrypoint\RULINGS_2026-10-30_2336_effective_record.md` | `95d738e07e9203f1d9f73fbae111ceb2447ee95df7c50108e2d6e4155632ee4d` | 1,328 | 提示所载完整值 | 完整 SHA 相符 | 10/30 23:36 |
| 10 | `D:\Codex\2026-10-23\task-5\cl91_pretraining_plan\RULINGS_2026-10-31_0141_parallel_prep.md` | `c58fd5d260c64b7b8aec8d2bfb824d8ab8c9046511d9ee616c60d88ef762505a` | 4,059 | 提示所载完整值（提示第 5 行） | 完整 SHA 相符 | 10/31 01:41 |
| 11 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\APPROVAL_NOTE_CL_v0_86.md` | `6a9f4199d29215293fd87dfce6f62143c3e5fbd55e205093f9ed1f8009ac2212` | 8,197 | 提示只有前缀 | 本次首次登记（前缀 6a9f4199 相符） | 10/30 09:47 附言 |
| 12 | `D:\Codex\2026-10-23\task-5\cl89_training_entrypoint\APPROVAL_NOTE_CL_v0_89.md` | `6a8b4b26256d5f8ac98b6cb11127978a87576ed8106ebdbf75e6845255b31605` | 7,395 | 提示所载完整值 | 完整 SHA 相符 | CL89 附言 |

## A3 其他点名输入

| # | 确切路径 | 完整 SHA-256 | 字节 | 期望值来源 | 核对结果 | 角色 |
|---|---|---|---:|---|---|---|
| 1 | `D:\Codex\2026-10-23\task-5\cl89_training_entrypoint\REPORT.md` | `8aee559fcee5b01c1e84968e6b9500b2740fcedf13dd13279ff0e61729f4e548` | 19,237 | 提示只有前缀 | 本次首次登记（前缀 8aee559f 相符） | 只读 |
| 2 | `D:\Codex\2026-10-23\task-5\cl89_training_entrypoint\ENTRYPOINT_DEVIATION_REGISTER_v1_DRAFT.md` | `153c3cd77614d2568a9920336b86257906e6945f40b2983f06d3c2795fa79b34` | 8,467 | 提示无值 | 本次首次登记 | 只读 |
| 3 | `D:\Codex\2026-10-23\task-5\cl89_training_entrypoint\RUN_CONFIG_TEMPLATE.json` | `f4d2a4ead001eaf1a6532ede389fb457de902245628e94e9ec367b4db9b7b619` | 15,469 | 提示无值 | 本次首次登记 | 只读，核 37 字段名单，不填值 |
| 4 | `D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools\STAGE_C_RUN_REPORT.md` | `307af6c5513dad9c82f8e4c2d8a03e3fddeed75a862dc6d566d75db24ef96c3e` | 25,865 | 提示所载完整值 | 完整 SHA 相符 | 各批状态的唯一来源 |
| 5 | `D:\Codex\2026-10-23\task-5\cl91_pretraining_plan\DEPENDENCY_TABLE_v1_DRAFT.md` | `98533bd6a62454ea1b050f4df017bf552bc6d716045547f70ca35119f10ab404` | 8,171 | 提示无值 | 本次首次登记 | 待核输入，不是裁定 |

## B `cl69*` 的确切替换（附言第一节第 2 条）

task-5 下没有 `cl69*` 目录。合成验证结果包的实际位置来自 `records\STAT_GATE_RECORD_v1_DRAFT.md` 第 20–21、27 行与 `CL86_REPORT.md` 第 37 行，不靠搜索。提示未给这些文件的期望值；下表的期望值取自已通过 A1 核对的 STAT 记录及根清单。通配读取授权不保留，此目录内本表以外的文件不读。

| # | 确切路径 | 完整 SHA-256 | 字节 | 期望值来源 | 核对结果 | 角色 |
|---|---|---|---:|---|---|---|
| 1 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\CL69_1_REPORT.md` | `150182fde501335980294544f0652b4339a455755a49e3a25e76ffa7d46e7ae9` | 3,229 | STAT 记录第 20 行 | 完整 SHA 相符 | 合成验证报告 |
| 2 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\SUMMARY.md` | `0554fb96a95f97c912b2aa6c56fe25d799b3dc8267d2da0897b750b2a2a1357d` | 2,757 | STAT 记录第 20 行 | 完整 SHA 相符 | 合成验证摘要 |
| 3 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\SHA256SUMS.txt` | `7269232e81eae275a60070a558a9fc89850ee511817b6654193521ad1ece4717` | 7,372 | STAT 记录第 21 行 | 完整 SHA 相符 | 结果包根清单（70 项） |
| 4 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\iid_normal__effect_0.0.json` | `b93397d69fb0d14c018a75164ae2cc11878bcca03789aed973f44cfcf9c8e76b` | 951 | SHA256SUMS 第 16 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 5 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\iid_normal__effect_0.005.json` | `8c31cf124740d6d90dbd451c156ee9b41aebcccdeff7ee708a063e31b08db53e` | 955 | SHA256SUMS 第 17 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 6 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\iid_normal__effect_0.01.json` | `b621810716669f3686dfb66525812ffcda470d59d7017fab2dd1ff60c9cbc05f` | 953 | SHA256SUMS 第 18 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 7 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\iid_normal__effect_0.02.json` | `2d7694b73df4614ea8cd5d73485e933450ff01be1e1f4f02b1e1b4c1d204712e` | 954 | SHA256SUMS 第 19 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 8 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\iid_heavy_tail__effect_0.0.json` | `4e8c5d708d5be95b20420926dcadca76514f76c51d99b1fe7018168526f437a7` | 956 | SHA256SUMS 第 12 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 9 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\iid_heavy_tail__effect_0.005.json` | `5137eea0eeebb7b3087a172478c8cde61729ad415c4f2f79f4d52544c53f6f68` | 957 | SHA256SUMS 第 13 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 10 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\iid_heavy_tail__effect_0.01.json` | `4f819f7538ad9ac86bd166373bd02ea559ddf087828f1c7931107a3a4a962b73` | 951 | SHA256SUMS 第 14 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 11 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\iid_heavy_tail__effect_0.02.json` | `259672164257b2e4c9031303adab234f3a14638d40a14053afc9cdbae97e04b0` | 956 | SHA256SUMS 第 15 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 12 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\skew_shared_j0__effect_0.0.json` | `5c0b5d766d8cc815faf748c4110ab7cb6ff1cbb95c0168d99c25a1618858f5b2` | 957 | SHA256SUMS 第 59 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 13 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\skew_shared_j0__effect_0.005.json` | `08c0f201fc5053b5c694445b9600880be9d1a95dea6e3accdf5037d1d3ad50e7` | 958 | SHA256SUMS 第 60 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 14 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\skew_shared_j0__effect_0.01.json` | `5a9d08496bcb8907c6f7c58bc2f7b79966513ccf92d2ef7d6dc048d79100e816` | 957 | SHA256SUMS 第 61 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 15 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\skew_shared_j0__effect_0.02.json` | `f7ed1e4e78f3f9e1edfc587824be9280f43ddcb9cbd05e127fa0f6ac9739208d` | 956 | SHA256SUMS 第 62 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 16 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\sparse_swap__effect_0.0.json` | `ef49739b56c0d95c86e9a0e47a3ec58ac589c3cb70e110c471711480e7a03c0e` | 955 | SHA256SUMS 第 63 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 17 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\sparse_swap__effect_0.005.json` | `45fac3137741e7a178dda3370a2b257d47597631d6fc6be7932fe6c80b6d1f6f` | 955 | SHA256SUMS 第 64 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 18 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\sparse_swap__effect_0.01.json` | `66b741f4fb1999c92277f82ece52ea4042be1c39972ccf329651b51e48835544` | 954 | SHA256SUMS 第 65 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 19 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\sparse_swap__effect_0.02.json` | `b566014270a0173bc29fe790e206788397ef1d5e2129bc7a631d0d224a671335` | 954 | SHA256SUMS 第 66 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 20 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\vehicle_date_dependence__effect_0.0.json` | `3848ac0e0b1c6bb458579f83a6c3729ea41bcb215f018b7f9e65a3396d48c075` | 961 | SHA256SUMS 第 67 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 21 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\vehicle_date_dependence__effect_0.005.json` | `2b66c294c356940b3ce6d36bff0d9c72c63d00e61e37f9ff292179863a0ff290` | 962 | SHA256SUMS 第 68 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 22 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\vehicle_date_dependence__effect_0.01.json` | `8b54e1fe8fc739cbe3f7d49f7e959a5455e6f7573c92e407e8a37f73df36e1c4` | 965 | SHA256SUMS 第 69 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |
| 23 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\vehicle_date_dependence__effect_0.02.json` | `f6d6f8d2982891478ab5e8b2130079e8558820db6bdc3eb870df7f4e7283851a` | 965 | SHA256SUMS 第 70 行，且见 STAT 记录表 | 完整 SHA 相符 | 运行格结果 |

## C 提议追加：提示未点名，须您确认才纳入

这些文件是 2.1 / 2.5 逐行核对所引用的原件，路径与期望值取自已通过 A1 核对的文件（`STAT_GATE_RECORD`、冻结草稿 §S、`CL86_REPORT`）；其中第 2 项 `STAT_INFERENCE_REGISTRATION_V1.md` 的 SHA 取自 STAT 记录第 13 行，目录由协议目录的文件名列表确认。本步只为算 SHA 读过字节，没有读内容（`SERVER_ENV_READ_PLAN.md` 另看过标题行）。未确认前不读内容；不确认的项，依赖表与绑定表里相关引用标「未核（不在输入清单内）」。

| # | 确切路径 | 完整 SHA-256 | 字节 | 期望值来源 | 核对结果 | 角色 |
|---|---|---|---:|---|---|---|
| 1 | `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` | `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583` | 29,508 | STAT 记录第 12 行 | 完整 SHA 相符 | 第 6、9、16 行的协议依据；第 51、267、290 行 |
| 2 | `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\STAT_INFERENCE_REGISTRATION_V1.md` | `a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca` | 20,516 | STAT 记录第 13 行 | 完整 SHA 相符 | D2 引用位置（第 217 行）；第 9 行依据 |
| 3 | `D:\Codex\2026-10-23\task-5\cl68_training_gates\REGISTRATION_DRAFT_v0_68_1.md` | `4f13fa5c359b94b1edb22266d1567b21f54bb783c392d1e07a23603e755bdbcc` | 12,788 | STAT 记录第 14 行 | 完整 SHA 相符 | A1–A5 原稿、D1–D3 原稿、§7 五项 |
| 4 | `D:\Codex\2026-10-23\task-5\cl68_training_gates\PROMPT_CL_v0_69_1_stat_synthetic_cloud.md` | `e8b4f511023fc2263b11c928e6d1acfcc0d745d259f410938a01e95b929120aa` | 11,549 | STAT 记录第 16 行 | 完整 SHA 相符 | G1 / V1 规则原文 |
| 5 | `D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\SYNTHETIC_DGP_SPEC.md` | `2d0a99ecd7aec1cd5872207d773f6dc5c0e6ba14282fa7164f2d45763d98f0ed` | 2,071 | STAT 记录第 15 行 | 完整 SHA 相符 | D3 失败规则原文；第 9 行依据 |
| 6 | `D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\VERIFICATION_REPORT.md` | `6a8e9685a93a534bcd17b5d65725d4aa70c6aa55a3c58b646dc56530d97e7459` | 1,450 | STAT 记录第 17 行 | 完整 SHA 相符 | 第 25 行（confirmation 开封前冻结依赖方案） |
| 7 | `D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\DEPENDENCY_AUDIT_REPORT.md` | `747f2dd368370456aacbcc995eb85ff198ae35aaa6904cebaf3e910a1e1307e8` | 2,867 | STAT 记录第 19 行 | 完整 SHA 相符 | 第 30–32 行；D2 引文 |
| 8 | `D:\Codex\2026-10-23\task-5\cl77_training_approval\TRAINING_APPROVAL_PACKAGE_CHECKLIST_v0_77_DRAFT.md` | `5c777c15780feecb74db1325f6cf4136f8b839ecfa59d157ebbd1b758bea610f` | 10,629 | 冻结草稿 md 第 274 行 | 完整 SHA 相符 | 依赖表第 17 行（B8 第 29 行）；第 6、16 行归属的候选依据（内容未读，待核） |
| 9 | `D:\Codex\2026-10-23\task-5\cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_APPROVED.md` | `b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005` | 29,847 | 冻结草稿 md 第 271 行 | 完整 SHA 相符 | 依赖表第 1 行（三层规则）；「契约第 15 行」的候选所指（内容未读，待核） |
| 10 | `D:\Codex\2026-10-23\task-5\cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_ADDENDUM_1305.md` | `c9c6e58ef3e5ab482368d1c637d51484be4652232f29a4d4ab309d765b8432a1` | 1,622 | 冻结草稿 md 第 272 行 | 完整 SHA 相符 | 同上，契约补充 |
| 11 | `D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\PROMPT_CL_v0_86_training_gate_prep_local.md` | `d49187f7e17e13c1f703dcac2d9a8cf51f648bb9271311f7fa55cfd0c979dfb9` | 11,973 | CL86_REPORT 第 11 行 | 完整 SHA 相符 | 四份记录引用的「提示第 N 行」 |
| 12 | `D:\Codex\2026-10-23\task-5\cl81_b0_supplement\STAGE_B_ADDENDUM_B0.md` | `2ec8fe61ad50a531ff329318cb7dce1d1ce2dd18308fcf4f6baf35ffb8c80f6f` | 3,925 | 无期望值 | 本次首次登记 | CL86_REPORT 第 139 行所说的四句 |
| 13 | `D:\Codex\2026-10-23\task-5\cl89_training_entrypoint\SERVER_ENV_READ_PLAN.md` | `a1a20c052efb57415fa7cebc2d48325aa20b30103a97acc8e788aba75633f8ef` | 3,655 | 无期望值 | 本次首次登记 | 依赖表第 11 行「计划 §3」的候选所指，待核 |

## D 不在清单内：明确不读

| 路径 | 原因 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl90_c2r_0001_readonly_check\` | 提示 §0：不读不写 |
| `D:\Codex\2026-10-23\task-5\cl92_server_env_read\` | 提示 §0：不读不写 |
| `D:\Codex\2026-10-23\task-5\cl94_ledger_a_entrypoint_rev\` | 附言：CL94 不可派发；本任务无需 |
| `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\` 下 B 表以外的文件 | 附言第一节第 2 条：不保留通配 |

## E 开工前已看到、影响后续的事实（只登记，不裁定）

1. 全部有期望值的项核对结果：不符 0 项。
2. `APPROVAL_NOTE_CL_v0_86.md` 提示只给前缀，按附言标「本次首次登记」。`CL86_REPORT.md` 第 12 行另载其完整值，与实算相同；这是 CL86 自述，不算通过提示所载完整 SHA 的核验。
3. 依赖表 v1 第 1 行（「用户 10/31 00:3x」）与第 2 行（「用户 01:32」）的原话：在 `cl91_pretraining_plan\` 内只见于依赖表 v1 自身；`STAGE_C_RUN_REPORT.md` 中无这两个时刻；其余裁定存档按文件名没有这两个时刻，内容尚未逐份全文核。第 2 行所说的 CL90 修正在禁读目录内。若全文核完仍无，按提示 2.5 改标「审查方推断，无原文」；改标不等于原话不存在。
4. 依赖表 v1 第 4、5、7、8、9、15、16、17 行写「CL86 §3.3 / §3.1 / §3.4」。这些章节在 `CONFIG_DECISIONS_PENDING.md`（§3.1、§3.3 第 75–78 行、§3.4 第 84 行）；`CL86_REPORT.md` 的对应章节是 §6.1、§6.3、§6.4，且第 120 行门 4 不含 0.512 的「保留为未解决」原话（在 `CONFIG_DECISIONS_PENDING.md` 第 78 行）。v2 按附言分别写清。
5. 依赖表 v1 第 16 行的「[推断] 实质上约束评估」与第 9 行的「[推断] 不阻塞训练」，按附言不作归属依据；归属保持待裁定。
6. 提示 2.4 称「CL86 §3.3 第 4 行」，实指 `CONFIG_DECISIONS_PENDING.md` 第 78 行（门 4）。
7. 冲突表候选（第一步不给结论）：依赖表 v1 第 15 行的关闭证据写「同种子开 / 关验证实测」，`CL86_REPORT.md` 第 119、161 行与 `CONFIG_DECISIONS_PENDING.md` 第 42 行（#26）也是此意；用户 10/30 13:57 第 1 条（`RULINGS_2026-10-30_1357_training_config.md` 第 8、10 行）写「撤掉不必要的"开／关验证轨迹等价"要求」。
8. 依赖表 v1 第 11 行的「计划 §3」所指不明：`SERVER_ENV_READ_PLAN.md` §3 的标题是「不读什么」，未必是它。`cl91_pretraining_plan\` 下没有计划文件，此引用可能核不到。
