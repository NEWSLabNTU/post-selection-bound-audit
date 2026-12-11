# CL v0.86 报告：训练前门槛本地准备（只本地）

状态：**DRAFT_NOT_FROZEN**（本报告及其列出的全部产出）。本任务不冻结任何东西，不批准训练。"可签版"只表示供审阅，不表示门已通过。交付后停。时间为本机时间（UTC+08:00），另注明者除外。

缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`OUT` = `T5\cl86_training_gate_prep`，`NL` = `D:\Codex\NewsLab RTX5090\数据集`，`PR` = `NL\pretraining_readiness_2026-10-21`。

## 0. 提示与附言的绑定

| 文件 | 角色 | SHA-256（开工时与交付前各实算一次，一致） | 字节 |
|---|---|---|---|
| `OUT\PROMPT_CL_v0_86_training_gate_prep_local.md` | 提示 | `d49187f7e17e13c1f703dcac2d9a8cf51f648bb9271311f7fa55cfd0c979dfb9` | 11,973 |
| `OUT\APPROVAL_NOTE_CL_v0_86.md` | 批准附言（与提示冲突处以附言为准） | `6a9f4199d29215293fd87dfce6f62143c3e5fbd55e205093f9ed1f8009ac2212` | 8,197 |

- 附言第 3 行绑定的提示 SHA 与上表相同。
- 批准行：「批准 CL v0.86：训练前门槛本地准备」（用户派发消息；附言第 11 行）。
- 只读参考：`DEV_EVALUATION_OPTIONS_REVIEWER_MEMO.md`（`e7c3f7d323afbd617d1f810f052b22c79bf8647b5c9c0561bfbc76851ae8e86c`，与附言第 5 行所引 e7c3f7d3… 相符）与 `_v2.md`（`e962e516cc36b272d40d4324c303f78dd8733b5451f83b4b42988544b4898dda`）。上述四个文件都未改动。
- 执行过程：2026-10-30 开工。中途应用户要求暂停一次，恢复前复核过：提示、附言与已有产出的 SHA 不变。

## 1. 附言要求的落实对照（附言第 5 行："交付时列明提示、附言与实际产出的对应关系"）

| 要求 | 出处 | 落实 | 产出 |
|---|---|---|---|
| 全部交付 DRAFT_NOT_FROZEN；"可签版"只表示供审阅 | 附言第 14 行；附注 (1) | 每个产出首部标 DRAFT_NOT_FROZEN；每份可签版记录都写明"可签版只表示供审阅，不表示门已通过"；批准勾选项一律未勾、批准日期留空 | 全部 |
| 已有裁定必须找到原文；只在报告中转述、核不到原文的留「待核」，不填成已批准 | 附言第 14 行；附注 (1) | 本机找到的用户原文只在各批准附言中。`proposed_value` / "已裁定"只填有原文的两项方向：附言第 21、23 行的"固定 epoch / 最后 epoch 为主检查点 / dev 最优只作密封补充"与"A1 实现方向"。提示第 40 行所列其余候选一律「待核」。A5 的 10/28 19:00 措辞、#9、#10、CL80 #21–#23 的原文本机未找到，一律「待核」 | P2、P3 |
| `cl83_*` 证据只读提示点名的那份 preflight stdout；账本与余量是当时快照；C-2 五批留空 | 附言第 15 行；附注 (2) | 只读 `T5\cl83_4_c2_tools\evidence\preflight\attempt_01\stdout.jsonl`（`40fd1758…`），未进入该目录的其他内容，未读 `T5\cl83_4_stage_c\`。B7 写明观测时刻（服务器时钟 2026-10-30 08:10:54–08:38:44 CST）与"C-2 运行中已在变化，以 C-2 结束后的读数为准"。第 2–5、1 批一切数据留空，标「待 C-2 回执」 | P1 |
| 环境探测用 `python -B`，优先读包元数据，不初始化 CUDA、不访问 GPU、不安装 | 附言第 16 行；附注 (3) | `tools\env_probe.py` 只用 `importlib.metadata`，三个解释器都未 import torch / lightning / h5py | P2 |
| `train.py` 审查覆盖回调、调度器、checkpoint 的 monitor，不只看 validation loader | 附言第 16 行；附注 (3) | 逐项抄行号与原文：验证 loader 的构建与可缺省性、`ModelCheckpoint(monitor='val/brier_fde')`、MultiStepLR、无 EarlyStopping、WandbLogger、自动恢复；另登记验证与训练随机流的耦合 | `config\TRAIN_PY_VALIDATION_REVIEW.md` |
| STAT 登记纳入中断与复用沿革；写"20 个预定运行格、5 类 DGP"；共享随机数与平移等变性；保留 0.512 与确认前依赖问题 | 附言第 17 行；附注 (4) | 三次尝试（initial 8 格、retry1 3 格、retry2 9 格）逐项登记，不写成串行一次完成；每类 DGP 的 4 格非覆盖率与 MCSE 相同，计作 5 次覆盖检查；0.512 与"确认阶段前仍需处理依赖"保留为未解决 | `records\STAT_GATE_RECORD_v1_DRAFT.md` |
| P2："训练不依赖 dev"只写为实现方向；不写"配置冻结后即可训练"；B1 与训练是否并行留空；"阻塞训练"类含四道门各自的依赖 | 附注第二节 | 照做；四道门依赖表在 `CONFIG_DECISIONS_PENDING.md` §3.3 | P2 |
| P3 审计附件只登记数量、分类与来源；783 项用收窄措辞；B1 只作实施方向 | 附注第三节 | 照做 | `records\CANDIDATE_HISTORY_AUDIT_RECORD_v1_DRAFT.md` 附件 A |
| D1 以协议第 51 行为规范，any 判据保留原件并登记差异；v0.85 保留、范围 783；本机复算不替代独立确认 | 附注第四节 | P3 审计记录 A5 与附件 A.5、A.6，P1 B4 均按此写 | P1、P3 |
| 第 2–5、1 批留空 | 提示 §0 第 21 行 | 全部单元格「待 C-2 回执」 | P1 |

## 2. 依据核对

- 提示第 8–13 行列出的 26 个 task-5 文件：全 SHA 实算，**全部一致**。另外核对一致的有：
  - `NL\stat_synthetic_v0_69_1\SUMMARY.md`（`0554fb96…`）、`CL69_1_REPORT.md`（`150182fd…`）；
  - 该目录 `SHA256SUMS.txt` 所列 70 项（含 20 个运行格 JSON），逐项实算 0 不符。
- 协议 V1.2（`9e69eb48…`）与 STAT 补登记（`a7cbd822…`）：与 INVENTORY §1 一致。
- `PR` 下用到的文件与 INVENTORY 所列 SHA 一致：`SYNTHETIC_DGP_SPEC.md`、`VERIFICATION_REPORT.md`、`DEPENDENCY_AUDIT_REPORT.md`、`dependency_audit.json`、`READINESS_STATUS.md`、`synthetic_iid_null_formal.json`、`MANIFEST.json`、`SHA256SUMS.txt`、`code\stat_inference.py` / `test_stat_inference.py` / `synthetic_validation.py` / `dependency_audit.py` / `seven_a_tools.py`、`SEVENA_INPUT_CONTRACT.md`、`TRAINING_CONFIG_DRAFT.md`、`PROTOCOL_ERRATUM_STRIDE_V1_DRAFT.md`，以及模板 `window_manifest_template.csv`（`f4f7f0f5…`）。
- 提示未列、为填写各产出而读取的文件：路径与 SHA 写在各产出的来源表中，主要有：
  - P1 `freeze\…md` §S 的 28 个来源别名；
  - P2 `RESOLVED_MODEL_CONFIG_v2_DRAFT.json` 的 `sources`；
  - P3 各记录的 §0。
- 衔接记录授权链的 13 个文件已重新实算，与 CL80 核出值一致。

## 3. 边界的落实

| 边界 | 落实 |
|---|---|
| 不 SSH、不连服务器、不用 GPU、不初始化 CUDA、不启动云端任务、不安装包 | 均未做 |
| 只写 `OUT` | 项目目录中只新建 §4 所列文件，未改任何既有文件。会话临时目录（scratchpad，不属项目）中放过：环境探测脚本初稿、只读快照、表格中间文件、测试临时目录（测后已清空） |
| 读取既有目录的代码一律 `python -B`，不产生 `__pycache__` | 测试与构建脚本均以 `-B`（多数加 `-I`）运行。测试读取的 9 个只读根目录：开工基线、测试后、交付前三次快照，449 个文件的 SHA / 大小 / mtime 全部相同；没有新增 `__pycache__`；两个原有的 `__pycache__`（`PR\code\`、2026-10-07 场景目录下 `code\`）不变。`OUT` 内无 `__pycache__` |
| `cl83_*` 证据目录 | 只读点名的 preflight stdout，未读 `cl83_4_stage_c\` |
| 非 `cl83_*` 的证据文件（如实列出） | (1) `T5\cl75_driver_v4\stage_c\evidence\receipt_reads\progress.jsonl.server`（`074964ee…`，SERIAL_RUN_REPORT_v4 第 161 行登记的 progress 本地副本），用于第 9–20 批的 \|H\|、墙钟与 int 形式计数；(2) `T5\cl80_local_prep\evidence\test_p5_window_counts.out.json`，只用于逐项比对回归输出。其他证据目录未读：B-0 阶段 B、B-3、CL82、CL84 的 `evidence\` |

## 4. 交付文件、SHA 与来源

| 文件 | SHA-256 | 字节 | 内容与来源 |
|---|---|---:|---|
| `freeze\TRAINING_SET_FREEZE_v1_DRAFT.md` | `8fdffb24841c5bac4db8d2507ffd5f8e14b4746125e285c3eda2e3b3c2e55615` | 52,030 | P1 B1–B8，由构建脚本生成；单元格写"值〔来源 位置；标注〕"；来源别名与 SHA 见文末 §S |
| `freeze\TRAINING_SET_FREEZE_v1_DRAFT.json` | `0ccd0303cd662615e30b51a15103b5bae84f42466481e8d2d9b082605ef90a56` | 97,032 | 同上，逐单元格 `value / source / locator / label` |
| `tools\build_p1_freeze.py` | `fbeb6caf5406b646bdbd47b00f3c16cadbd306a51b3f5fd24510ceafd25743f3` | 48,677 | P1 生成器：先核 28 个来源的全 SHA，报告行须含预期文字才取值 |
| `config\RESOLVED_MODEL_CONFIG_v2_DRAFT.json` | `143ce01561062537051596c8f29287f9192f041fe62efd51a715a2dd70010f29` | 79,359 | P2 四栏配置草稿：56 个配置键（其中 `remove_outliers`、`load_data_workers` 上游 YAML 无此键）+ 13 个运行期项；由 CL80 `RESOLVED_MODEL_CONFIG_DRAFT.json`（`6e5e4a66…`）派生，逐行复核上游行文本 |
| `tools\build_p2_config.py` | `6f379a42044e8da4fbab11c1cf6c4c43277b29c3c9dfecc7991aafb35371ffce` | 18,449 | P2 生成器 |
| `config\CONFIG_DECISIONS_PENDING.md` | `4920fef8487062a484520056cc523c896072af43502581f2e2a1e0bbd68ad83e` | 14,521 | P2：29 项逐键清单、入口实现后才得的项、四类归并（含四道门依赖） |
| `config\TRAIN_PY_VALIDATION_REVIEW.md` | `e1d59f749fac01aebb10d1330b67c97042f48ec02775a2baee5d467fa033bce8` | 13,631 | P2：`train.py`（`1e1cdb74…`）及相关源码的行号与原文 |
| `config\LOCAL_ENV_REPORT.md` | `b1cc1fdd3b3f23b1056896cff575cba704033f0045a3010f50cbd8cb185c223c` | 3,682 | P2：本机环境 |
| `config\evidence\env_probe.out.txt` | `1e2c63cea655d7275a4f95976bcdd7c667482c828ad4473b8c61802327dbaf6c` | 2,864 | 三个解释器的探测原始输出 |
| `tools\env_probe.py` | `d450c3a85054074d129ee36198ba61b2c7d757b2157bf26f3c152d7d7632d595` | 1,180 | 探测脚本（只读元数据） |
| `records\CANDIDATE_HISTORY_AUDIT_RECORD_v1_DRAFT.md` | `ba2c8ceb78ab7b3e5977e3b2c3b7cad9bf7b9371e22d707dd02aa35a1218e166` | 13,999 | P3：A1–A4 按 v0.68.1 原文；A5 + 附件 A |
| `records\ERRATA_BRIDGING_RECORD_v1_DRAFT.md` | `3854c8e4f95940f858b9316a02d5dd07e8f7c8fe2c78cce29a03409d8be53f89` | 14,295 | P3：正文四段、条件—核对对照、时间登记、授权链、附件 |
| `records\SEVENA_REGISTRATION_v1_DRAFT.md` | `c94082f108e71d70cdff484418cdb7b120b4cdd952741b5a1f65075af6024f72` | 13,246 | P3：C1–C3、S 来源现状、#21–#23 落实与测试 |
| `records\STAT_GATE_RECORD_v1_DRAFT.md` | `f013228ac2b30abbfefec50b4626cd369f58884eea3636cccfbf151cea63c249` | 19,649 | P3：D1–D3；20 个运行格表由结果 JSON 生成 |
| `sevena\cl78_window_counts_v2.py` | `c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9` | 20,573 | 7a 工具副本 v2（原 `affe4af4…` 未改） |
| `sevena\tests\test_cl78_window_counts_v2.py` | `9c1d8e9fe013e1d3b1196d8366e08e8f630c53b8d148d03bc998ea878e5f5ee9` | 15,394 | CL80 原 4 项（只读导入）+ city + starting_frame |
| `sevena\evidence\test_cl78_window_counts_v2.out.json` | `f45baeb9520c6a2303a366bf397daeb690ac5ee8fbed56df8ce733547a85b004` | 4,773 | 6/6 PASS（stderr 空） |
| `sevena\evidence\test_cl78_window_counts_v2.stderr.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 | 空 |
| `sevena\evidence\regression_cl80_test_p5_v1_unchanged.out.json` | `b54919c89578e84cf25cb5cddb2a78c6050c8c798f6a8097b6c515fbee47d069` | 1,992 | CL80 测试文件原样跑 v1：4/4 PASS，与 CL80 证据逐字节相同 |
| `sevena\evidence\regression_cl80_test_p5_v1_unchanged.stderr.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 0 | 空 |
| `sevena\PROMPT_CL_v0_78_server_scan_DRAFT.md` | `79358d91b67b4d738c7eea50877063a41d10ae4738d3e30ee407215774506c4f` | 8,137 | 只读扫描提示草稿，本任务不执行 |

本机测试环境：Python 3.9.13（`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`），numpy 2.0.2；输出以 `PYTHONIOENCODING=utf-8` 保存。

## 5. 本机环境（详见 `config\LOCAL_ENV_REPORT.md`）

| 解释器 | torch | Lightning | h5py | hydra / omegaconf | numpy |
|---|---|---|---|---|---|
| Python 3.9.13 | 2.8.0+cpu | 无 | 无 | 无 / 无 | 2.0.2 |
| miniconda 3.12.7 | 无 | 无 | 无 | 无 / 无 | 无 |
| miniconda `Wayformer` 3.9.25 | 1.12.1 | pytorch-lightning 2.1.4 | 无 | 无 / 无 | 2.0.2 |

- 训练入口的代码可在本机编写。
- 真实 H5 读取、原生入口的 Hydra 配置加载、与服务器同版本的 Lightning 训练循环都**不能**在本机闭合测试。
- 需要与服务器 `unitraj_cu128`（Python 3.10.22；numpy 2.2.6、h5py 3.16.0 见 CL82 报告第 128–129 行）同版本的环境。服务器上的 torch / Lightning / Hydra 版本本任务未找到。

## 6. 待裁定清单汇总（四类；本任务不裁定）

### 6.1 阻塞 GPU 试跑
- 训练入口实现：H5 读取分支（`use_cache` / `cache_path` / `max_data_num` / DDP）、`debug=False` 后的 logger 替换（关闭 wandb 为待核候选）、单卡策略 / 采样器、输出目录与写域、`remove_outliers=False` 显式写入、Trainer `precision`、`MultiStepLR(verbose=True)` 的版本兼容（`CONFIG_DECISIONS_PENDING.md` §1 标"是"的各项）。
- A1 方向下入口是否构建验证集（方向已有用户原文，实现方式待定）。
- 试跑用哪些训练批的 H5（第 2–5、1 批待 C-2 回执）。
- 与服务器训练解释器同版本的环境；GPU 外壳 V 测试；试跑本身的单独授权与 `nvidia-smi` 无他人占用确认。

### 6.2 阻塞训练集冻结
- 第 2–5、1 批的全部数据（待 C-2 回执），包括 B1、B3、B7 各行与提交后 df。
- 第 9–20 批 `0.h5` / provenance SHA（本地未找到）与第 6 r2、7、8 批报告转述值的回执核对。
- 第 8 批类 I 逐字段明细（ACCEPT_RESIDUAL_REPORT）。
- dev 部分（B4）：A5 实施、B1 补写及其三项证明、dev-v1 残留验收、v0.85 对 783 项的确认。
- B5"读取时不重排"的含义：源码第 528 行按种子打乱样本顺序，规则指样本顺序还是 agent 排序，待核。
- 冻结记录本身的用户批准。

### 6.3 阻塞训练（协议第 290 行：四道门任一未通过不得训练）

| 门 | 依赖 |
|---|---|
| 1 7a 计数与共同步长登记 | 衔接记录 v1 批准（#9 等价性结论与 #10 时间登记的用户原文待核）；7a 登记 v1 批准（#21–#23 原文待核；第 8 批 S 来源待裁定；契约第 15 行 `eligible` 语义待裁定）；服务器只读扫描（另批）及汇总；第 2–5、1 批 `expected_set.json`；C3 派生计数 |
| 2 候选历史信息审计 | 审计记录 v1 批准（A5 的 10/28 原文待核） |
| 3 训练配置 | 冻结规格 v0.68.1 §7 五项签署；`CONFIG_DECISIONS_PENDING.md` 全部待核 / 待裁定 / 待试跑项；入口实现与偏离登记；最终解析值核对；checkpoint / 恢复规则及实现证据；参照与评分器（含 D1 全帧判据与差异测试）；A1 成立证据（训练轨迹独立于验证循环——随机流耦合待实测；事后评估同模型状态 / 评分器 / 名单 / 确定性条件）；batch size 试跑；CONFIG_LOCK_AUDIT |
| 4 STAT-INFERENCE | STAT 门记录 v1 的 D1–D3 批准（D2 引用位置待核） |

门外的训练前项：
- 训练集冻结记录批准；
- 训练输出进入空间账本；
- GPU 外壳；
- 训练放行本身另批。

**是否阻塞训练待裁定**：B1 实施（补写、方案证明）、dev-v1 残留验收、v0.85 确认外壳与正式训练是否并行（附言第 23 行"等四门的依赖表和配置审查后另定"）。本报告不预设。

### 6.4 不阻塞（只列，最终归类由用户定）
- 遗留产物处置：第 6 批 run-1（CL62 `809f58f1…` CLOSED_RESIDUAL）与旧 1 GiB HELD `973eb53b…`（v0.77 第 29 行"不阻塞训练"）。
- 配置侧：`load_num_workers`、`starting_frame`（读 H5 分支不用）、`learning_rate` 缩放规则、`eval_batch_size`、`load_data_workers`、Adam 缺省参数、early stopping 候选的原文核对。这些在试跑与训练前仍须定值，但不先于其他项阻塞。
- 开发侧跨日依赖诊断：训练后、确认前（D2，待批准）。

## 7. 未找到项

| # | 项 | 影响 |
|---|---|---|
| 1 | 用户 2026-10-28 19:00 裁定原文（研究日志 §47.14）：A5 措辞、CL80 #9（等价性）、#10（时间登记）、#21–#23（7a 三点）。本机只在 `cl81_b0_supplement\STAGE_B_ADDENDUM_B0.md` §5 见到该次裁定中关于 v0.76.2 阶段 A 的四句 | 相关栏全部「待核」 |
| 2 | 提示第 40 行所列配置候选的用户原文：每 epoch 存 checkpoint、种子 20261006 先行、关闭 wandb 等外联、`load_data_workers` 走 worker patch、学习率不随 batch 缩放、输出目录、不做 early stopping、`max_epochs` 取上游 100 | `proposed_value` 未填，标「待核」 |
| 3 | 第 9–20 批 `0.h5` / provenance SHA（本地非证据文件中无此字段） | B1 标「未找到」 |
| 4 | 第 9–20 批 `expected_set.json` 的 SHA | 7a 扫描前从回执核出 |
| 5 | 第 8 批类 I 的逐字段明细（只在 `cl75_driver_v4\stage_b3\evidence\` 的 ACCEPT_RESIDUAL_REPORT，本任务未读） | 待回执核对 |
| 6 | 服务器训练环境的 torch / Lightning / Hydra 版本 | Lightning / torch 行为只有本机版本旁证 |
| 7 | B7 的"写前峰值"读数 | 标「未找到」 |
| 8 | s* 决定记录、v0.28 执行批准、v0.61 合同草案、阶段 1 报告的文内日期（沿用 CL80 结论） | 时间登记如实保留 |
| 9 | v0.68.1 D2"用户据此登记"所指的用户原文 | D2 待批准 |
| 10 | 任何本机 Python 中的 h5py、hydra-core、omegaconf | 真实 H5 与原生入口不能在本机测试 |

## 8. 无法落实的条件（阻点；未现场放宽，附言第 5 行）

1. **P3 衔接记录**：提示要求把"用户 10/28 19:00 对 #9 的裁定原文"写入正文。原文未找到，结论栏留空、标「待核」。条件—核对对照写入正文，与附件一致：正文不主张等价已成立，"各候选筛选后再独立去重"字面不成立的核对结果照登。
2. **P3 衔接记录**：时间登记"按 #10 裁定"。原文未找到，只按提示第 47 行列出的四个要素落实，并标明原文待核。
3. **P3 审计记录**：A5"按用户 10/28 19:00 裁定措辞"。原文未找到，正文沿用 v0.68.1 已登记文字（第 43–52 行），与提示所述三点逐一对应，并标明原文待核。
4. **P3 7a**：#21–#23 的裁定原文未找到。工具副本按提示实现，记录中标「原文待核」，并写明"实现不等于裁定已核实"。
5. **P1 B1**：第 9–20 批 `0.h5` / provenance SHA 无本地来源，未从报告转述推断。
6. **P2**：提示第 40 行所列候选中，除"固定 epoch / 主检查点 = 最后 epoch / A1 方向"外，都没有用户原文，未填为拟采用值。

## 9. 观察（只登记，不推断）

- **验证与训练随机流**：本机 torch 2.8.0 与 1.12.1 的 DataLoader 每次创建迭代器都从全局 torch 生成器取种；本机 Lightning 2.1.4 缺省做 2 步 sanity check。开 / 关逐 epoch 验证可能改变训练期 dropout 的随机流。"训练轨迹独立于验证循环"须入口实现后实测（`TRAIN_PY_VALIDATION_REVIEW.md` §3）。
- **样本顺序**：绑定 `base_dataset.py` 的 `get_data_list`（第 520–535 行）在第 528 行以全局 numpy 随机流打乱样本列表；训练 DataLoader 未传 `shuffle`。
- **D2 引用**：v0.68.1 D2 引用"协议第 217 行"，但协议 V1.2 第 217 行是 `R_switch` 定义；相关原文在补登记第 217 行。
- **第 8 批 S 来源**：规则写"取各批产物 `expected_set.json`"，第 8 批（v3 写出）的 S 只在 B-3 验收控制目录（`28c539f0…`）。
- **第 8 批 ACCEPTANCE**：HANDOFF 的 `acceptance_record_sha256` `e85e1ae1…` 是服务器 `ACCEPTANCE_<token>.json`（STAGE_B3 第 262 行）。本机 `cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl` 第 1 行（行 SHA `cec636e7…`）是同一验收的本机登记，序列化不同。两者逐字段的对应，本任务未与 stage_b3 证据中的副本比对。
- **加总**：已预填 15 批的 Σ|H| = 547,387、Σ|A| = 547,384、Σ|S| = 547,387，Σ|S| − Σ|A| = 3 等于第 8、13、19 批类 I 之和。这是本任务的计算，不是登记值；总数措辞仍为"期望 705,826 / 实际按批登记"。
- **种子类别**：CL80 草稿把 `seed` 记为"偏离-待裁定"（上游 42）。三个锁定种子本身是协议要求（协议第 267 行），只有执行顺序待核。
- **Adam 参数**：`optim.Adam(..., eps=0.0001)`（autobot.py 第 387 行）未传 betas、weight_decay，`configure_optimizers` 无 warmup。这补上 CL80 未找到项 #8 的源码事实；缺省值随 torch 版本，待核。

## 10. 停止点

本报告交付后停止。以下各自另批，本任务未做：
- C-2 结果审查；第 2–5、1 批的冻结记录填写；
- dev 补写、dev-v1 残留验收、A5 裁定、v0.85 确认外壳；
- 训练入口实现、GPU batch size 试跑、配置冻结；
- 服务器 7a 扫描（只给出提示草稿）；
- 训练与训练放行。
