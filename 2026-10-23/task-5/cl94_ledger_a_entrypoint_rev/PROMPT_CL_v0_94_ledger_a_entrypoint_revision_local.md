# 执行任务 CL v0.94：账本方向 A 适配计划 + 训练入口修订（仅本地）

状态：DRAFT_FOR_REVIEW，待用户审阅后批准。启动粘贴行：「批准 CL v0.94：账本方向 A 适配与训练入口修订（本地）」。用户批准原文另存为批准附言并绑定，冲突时附言优先。
取代 `PROMPT_CL_v0_94_ledger_a_entrypoint_revision_PARTIAL.md`（6d690dfd…）与 `_PARTIAL_v2.md`（8bf34cc1…），两份保留为历史。

## 0. 边界

- **仅本地。** 不连接服务器，不安装任何包，不使用 GPU / CUDA，不 import 服务器环境的包；本机已有的 Python 只用于纯逻辑与桩测试。
- **代码只在副本上改：** 把 `cl89_training_entrypoint\` 的七个 `.py` 与 `tests\` 复制到 `cl94_ledger_a_entrypoint_rev\src\`、`tests\` 后修改，交 diff。CL89 原件不动。
- **账本服务不改：** 本任务只交「账本适配计划」与入口侧接口；账本代码改动及其部署另批。
- **不替用户填值。** §1 中标 S、F 的字段在模板里保持 `__PENDING_DECISION__`，运行入口对缺失的必需值继续拒绝。夹具可用合成值（标明「合成」），不得回填到模板、缺省值或正式运行。
- 三阶段分开：本任务只做**本地实现**；服务器试跑按 `SERVER_TEST_PLAN_CL94_v1.md` 另批；正式训练另批。不把后两阶段的证据要求前移成本任务的前置条件。
- 返工标准（用户 13:38）：越权、改变数据定义、造成错误放行 / 不可控写入 / 损坏证据的实质问题才停下另审；纯措辞、非关键覆盖不足和已接受的信息缺失，在报告中披露或局部附注。

## 1. 依据（先核完整 SHA，不符即停；只有前缀或无期望值的实算后标「本次首次登记」）

**用户裁定（按时间，后者优先）：**
- `cl94_ledger_a_entrypoint_rev\RULINGS_2026-10-31_1338_cl94_values.md` 2137d1143dedb186b5c4c5f2d783f1b3688e30fdd774a2ce2a676423f6cf3f0b
- `cl92_server_env_read\RULINGS_2026-10-31_1320_p3_four_items.md` 3ba6d47941ceade42d48ce20b7aa292f6c245156e51c7179be13137d9268f6a0
- `cl91_pretraining_plan\RULINGS_2026-10-31_0141_parallel_prep.md` c58fd5d260c64b7b8aec8d2bfb824d8ab8c9046511d9ee616c60d88ef762505a
- `cl89_training_entrypoint\RULINGS_2026-10-30_2336_effective_record.md` 95d738e07e9203f1d9f73fbae111ceb2447ee95df7c50108e2d6e4155632ee4d
- `cl89_training_entrypoint\RULINGS_2026-10-30_2324_verification_records.md` e11d734b22123e51a3e70a53eaf9f55d1d52aa60d80cd8d4b0c1d98f1f5b2286
- `cl89_training_entrypoint\RULINGS_2026-10-30_2320_cross_root_resume.md` 43422bb4af2d6896b15523f0d0f8d2cfcb1dc08ca6580e64fa3eee047960ff24
- `cl89_training_entrypoint\RULINGS_2026-10-30_2314_ledger_direction_review.md` d610008aab5d79af2fbb652a10130fb54a1e260fbdc66a6f243fd24e0cac607d
- `cl86_training_gate_prep\RULINGS_2026-10-30_1417_closeout.md` 5d451fe198a3d100c070a1815adb5366381a6a3e9c0ac9857e7598e916fe0a53
- `cl86_training_gate_prep\RULINGS_2026-10-30_1409_shell_lineage_coverage.md` c0c765c917187fb5aa491c8cb42c95be72d1d944fda8862446a6202a719260c0
- `cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md` d516e78159d0d75a4ed412b8e44a1f90f27c49e838e44c30ed5bf49a784e16ca
- `cl86_training_gate_prep\RULINGS_2026-10-30_1357_training_config.md` 23f4994a9b0f4316d55bdfe56ebad551a40bab6a35ef4579c93b853f91b68d10
- `cl86_training_gate_prep\RULINGS_2026-10-28_1859.md` 2a9855f766a591de96e3a901a2a3f8865b706f4b8088f210a894ba25dcbc7406

**CL89 交付（被修版本）：** `cl89_training_entrypoint\` 下 `PROMPT_CL_v0_89_training_entrypoint_local.md` 968bf26fd3bc5040585d177a78f7ae0c85fc8f32576d3bda3f5e17721483ca6c、`APPROVAL_NOTE_CL_v0_89.md` 6a8b4b26256d5f8ac98b6cb11127978a87576ed8106ebdbf75e6845255b31605、`REPORT.md` 8aee559fcee5b01c1e84968e6b9500b2740fcedf13dd13279ff0e61729f4e548、`ENTRYPOINT_SPEC.md` 6c7bba6f0717a904584e891311f14aed35d888127f8bb850b47297359e20bf22、`LEDGER_FIT_REVIEW.md` 079bad9ad2c6c35041cf3678a60213fc2dd8b1b58d9e6bea626c3e4a41349eae、`RESUME_STATE_PLAN.md` 82c97682ced19f3106c31988f3543327c3bfc48f22bec8f3ce50214e9478423c、`SERVER_TEST_PLAN.md` 6700fa56fb4d598b1687708555d747aff8fae224bbd995e49ae5f4110f4adee0（由新计划取代，保留）、`RUN_CONFIG_TEMPLATE.json` f4d2a4ead001eaf1a6532ede389fb457de902245628e94e9ec367b4db9b7b619、`ENTRYPOINT_DEVIATION_REGISTER_v1_DRAFT.md` 153c3cd77614d2568a9920336b86257906e6945f40b2983f06d3c2795fa79b34；七个 `.py` 与 `tests\` 的 SHA 开工时实算登记。

**环境读数：** `cl92_server_env_read\CL92_ENV_REPORT.md` ce47ea8a489905b67c3410b2380039594ccaad4a52590ff076674cd18864f9f3；`cl92_server_env_read\evidence\server_env_read\metadata\attempt_01\stdout.jsonl` 6614a79efc7fca22d0ae4ca8e1149f001aae7ab3e6a6827457d0d6279a98ba99。

**账本绑定副本：** `cross_stage_ledger.py` 81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f（CL89 报告所引；第 219–220 行阶段上限）。路径按 CL89 报告所记取，不另行搜索。

**同批的服务器测试计划：** `cl94_ledger_a_entrypoint_rev\SERVER_TEST_PLAN_CL94_v1.md`（与本提示同时交审，SHA 批准时填）。本任务的测试编号与其对齐。

## 2. 已定取值与字段分类（用户 13:38）

**已定（直接实现，写入模板时注明来源）：**
- 账本新阶段名 `autobot_training`；**测试阶段**额度 17,179,869,184 B（16 GiB），只用于测试阶段，不是体积估算，不承诺足够。正式训练额度另定。
- 启动采用**正常 site**；接受现有四个 `.pth`（两个 editable finder、`_cuda_bindings_redirector`、distutils 条件 shim）引入的启动行为，登记其绑定与实际模块路径，不修改、不声称副作用已证明安全。
- 第一组短段测试：单 GPU；每设备 `batch_size=1`；`accumulate_grad_batches=1`（显式写入，不依赖 Lightning 缺省）；严格确定性；**不**因这个测试 batch 自动缩放学习率。不是正式训练 batch，不代表吞吐量或完整训练轨迹。具体 GPU 由测试申请绑定。
- 沿用：`max_epochs=100`、`remove_outliers=false`、`num_sanity_val_steps=0`、`checkpoint_monitor=null`、种子顺序 20261006 → 20261007 → 20261008（顺序规则，不是训练批准）。

**模板中其余字段按三类登记（新增列 `stage_needed`：L / S / F），值一律不由本任务填写：**

| 类 | 含义 | 字段 |
|---|---|---|
| L | 本地实现可用显式参数完成（接口、校验、拒绝缺失） | 全部字段的读取与校验逻辑；`accumulate_grad_batches`（新增字段）；`stage_name`、`stage_test_cap_bytes`（新增，填已定值） |
| S | 服务器测试申请前须定（由测试申请写定，入口缺则拒绝） | `seed`（测试段用）、`exp_name`、`output_dir`、`write_domain`、各次运行的 `budget_reservation_bytes` 及四项子预留与 `budget_save_hard_limit_bytes`（合计受 16 GiB 约束）、测试输入根与 `frozen_h_manifest`（测试子集）、`use_cache` / `cache_path` / H5 读取映射、`load_num_workers`、`logger`、`profiler`、`precision`、`float32_matmul_precision`、`train_shuffle`、`drop_last`、`strategy`、`learning_rate`（测试值）、`required_process_env` 名单与取值、`upstream_config_yaml` / `method_yaml` / `unitraj_root` / `bound_source_sha256`（由测试组第 0 步读取核定）、`segment`、`coverage_declared`、GPU 编号 |
| F | 正式训练前须闭合 | 正式阶段额度、正式 `train_batch_size` 与学习率 / 缩放规则、完整训练集 `train_roots` 与 `frozen_h_manifest`（含 0001 验收结果）、`max_data_num ≥ |H|`、`preregistered_recovery_reasons`、`first_seed_lineage_sha256`、Landlock 是否采用、正式 epoch 集成验收、统计登记（默认关闭，见 §5） |

`precision` 特别说明：本任务只实现「显式取值 + 运行时登记解析结果 + 与申请值不符即停」，不推断 `None` 解析成什么。解析链的证据由测试组第 0 步读取，依赖它的测试在读取核对之后才开始。

## 3. P1：账本方向 A 适配计划（`LEDGER_ADAPTATION_PLAN_A.md`；只写计划与入口侧接口，不改账本）

- 新阶段 `autobot_training`，**不借 `autobot_h5`**，不放宽任何既有阶段上限与 4 TB 底线；测试阶段上限 17,179,869,184 B。
- 每个被批准的运行身份与其输出根**一次预占**，覆盖 checkpoint、临时文件、日志、曝光表、lineage、核验记录与失败留存；运行期间授权写入；结束时整目录结算；checkpoint 各自带 SHA / epoch / 谱系，不逐 epoch 提交。
- **阶段累计计费 + 未结预占 ≤ 17,179,869,184 B。** 各次试跑预占在同一份测试申请中列清，不把 16 GiB 分别授给每次运行；不足就停，不自动扩容，不删除已承诺保留的文件。
- 计划必须写明：(a) 每个输出在首次写入前已在预占之内；(b) 中断后如何证明退出并结算残留；(c) 恢复运行用新身份、新根、新预占，绝不复用旧 ACTIVE，绝不重开 CLOSED_RESIDUAL 或 COMMITTED 目录写入，旧文件保留并计费。
- 运行中的预算检查同时看任务剩余预占与全局实时空间 / 底线；预占不是物理独占。
- checkpoint 临时写入、替换、恢复与计费是否与现有账本语义相容：逐项核对绑定副本的相应行，不从 H5 用法类推；需要新语义的地方列为「需账本改动，另批」。
- 交付：账本侧需要的改动清单（代码位置、语义、迁移与回滚）；**不写入任何部署脚本的可执行版本**。

## 4. P2：入口修订（`src\`；交 ruling → mechanism → test 表）

**4.1 写入路径全部纳入预算守卫（23:14）：** 运行记录、样本清单在 BudgetGuard 建立之后才写；日志、曝光表、谱系、核验记录走受控写路径；segment 模式的 `initial_model_state.pt` 加保存前后预算检查与写入中全局空间复查；`entry_checkpoint.py` 第 207 行 `checkpoint_complete` 只在第 211 行 `after_save`（发布、SHA 回读、预算后检）全部通过之后追加；预算 / 发布检查未过的 checkpoint 即使已有完成行也不进正式候选集（机制 + 反例测试）；谱系与预算日志自身的空间计入预算；保存峰值如何有界要写明（两份副本峰值计入），不得把单次实测大小当硬上限。

**4.2 跨根恢复（23:20）** 与 **4.3 核验记录及唯一有效记录（23:24、23:36）：** 按 PARTIAL v1 §3.2、§3.3 原文实现，每条规则配反例测试（v1 文字视为本条的一部分，SHA 6d690dfd…）。

**4.4 调度器里程碑（23:14）：** 保留「实际状态与入口预期不符即停并查原因」；里程碑测试比较每次实际 optimizer step 的学习率与完整调度器状态，不比 epoch 摘要；不预批额外 step 或保存时点改动。钩子顺序可引本机同 SHA 副本行号（CL92 报告 §8），服务器实际行为由测试组 T6 判定。

**4.5 自定义 checkpoint 发布器：** 保留为候选，理由收窄为「为把这些步骤放在同一受控流程内而选用」。真实 Trainer 回调检查放入测试组 T2。

**4.6 H5 读取映射：** 不采用占位映射；实现「实际打开的 `h5_path` ↔ 产物身份、验收依据、SHA 绑定」的检查，输入为冻结记录中的根清单与 SHA。CL92 只读到每根一层布局（一个 `0.h5`、一个 `file_list.pkl`），`file_list.pkl` 内部与 `h5_path` 映射由测试组 T3 读取核对；不新增布局。

**4.7 环境绑定接口：** 按 PARTIAL v2 §3.7 的回填与缺口表实现读取、登记与核对接口；缺口不在本地补值。

**4.8 启动器与环境约束（13:20 第 4 点、13:38 第 2 点）：** 新增启动器（独立脚本，不 import torch / numpy / Lightning）：在解释器启动前设置或校验 `required_process_env` 名单中的变量，校验解释器路径与参数（正常 site，不加 `-S`），记录 `.pth` 绑定（路径 + SHA）；进程内入口首行在任何重模块 import 之前登记实际值，与启动器记录比对，不符即停。只记录点名变量，不导出整个环境，不清空或修改其他变量。现有入口「先 import 后检查 required env」的顺序须改正；改不掉的部分如实登记为未满足。

**4.9 实际导入信息登记（13:20 第 1 点）：** 入口在 import 后登记：解释器与启动方式、关键模块 `__file__`、版本属性、关键文件 SHA（与测试组第 0 步读到的绑定比对）、cuDNN 等运行时 API 读数。版本字符串不作唯一凭据；缺失或冲突如实记录，不挑一个字符串作最终答案。

**4.10 短段测试规格：** `segment` 模式强制 `devices=1`、每设备 `batch_size=1`、`accumulate_grad_batches=1`，三者缺一或与申请不符即拒绝；`lr_scale_with_batch` 在 segment 模式下必须为显式「不缩放」。

## 5. 统计登记接口（13:38）

入口与运行记录不实现任何正式推断开门逻辑。训练前登记文本另由登记任务写，本任务只保证运行记录能提供登记所需的字段（运行身份、种子、样本清单 SHA、主链）。正式推断默认关闭，本任务不改。

## 6. P3：本地测试与交付

- 纯逻辑 + 桩集成 + 变异检查，覆盖 4.1–4.3 的每条反例、4.8 的启动器顺序（启动器未运行 / 变量不符 / 解释器参数不符都拒绝）、4.10 的规格拒绝、§2 中 S 类字段缺失时的拒绝。
- 交付：`REPORT.md`（含三阶段分类表的最终版）、`LEDGER_ADAPTATION_PLAN_A.md`、`DIFF_cl89_to_cl94.diff`、`RUN_CONFIG_TEMPLATE_v2.json`、`ENTRYPOINT_DEVIATION_REGISTER_v2_DRAFT.md`、`TEST_MAPPING.md`（本地测试 ↔ 服务器测试计划各步）、`DELIVERY_MANIFEST.sha256`。交付后停。
- 真实 Lightning / H5 / GPU 不在本任务内；本地通过只说明本地范围。
