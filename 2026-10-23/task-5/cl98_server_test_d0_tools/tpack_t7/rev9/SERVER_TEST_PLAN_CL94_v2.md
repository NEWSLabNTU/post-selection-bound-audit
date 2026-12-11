# 服务器测试计划 CL94 v2（成组；草稿，未批准，未运行）

状态：DRAFT_FOR_REVIEW。**D0、T0–T6、后续 GPU 测试和正式训练都没有批准执行。** rev2 副本：在 rev1 副本上只改 T1 与环境判定（`APPROVAL_NOTE_CL_v0_94_rev2.md` 3400b496…）；rev1 副本与更早版本保留。

本版按批准附言 CL v0.94（`APPROVAL_NOTE_CL_v0_94.md`，58da581e7525e825fdf64b8c07d75e0a6a604f7193183719cab78fc221ced72a）第一、二条更新，并按本地实现写清执行接口。原件 `SERVER_TEST_PLAN_CL94_v1.md`（05a43209639432ed1e0dd3b61bd09aac11b875ebd7c507edfc1d65e8ec8a953e）保留。v1 取代 `cl89_training_entrypoint\SERVER_TEST_PLAN.md`（6700fa56…，保留）。

依据：用户 2026-10-31 13:38 裁定（2137d114…）、01:41 第 5 点（c58fd5d2…）、13:20 裁定（3ba6d479…），以及 10/30 1403 / 1409 / 1417 / 23:14 各条。

**相对 v1 的改动：** §0 顺序重写；§1 D0 增加前置；§2 改 `devices` 类型并补字段；各步写明入口接口；T0 列出 `precision` 解析链文件。判据没有放宽。

## 0. 总则

- **三阶段：** 本计划只覆盖服务器**试跑**。正式训练的批准、额度与证据另定，本计划任何一步通过都不是训练放行。
- **两种依赖，分开看：**
  - **数据：** 测试只用已验收（COMMITTED / ACCEPTED）批次中的一个小子集，不读第 0001 批，也不读 dev-v1 或任何 dev 数据。测试子集**不依赖 0001**。
  - **账本基础设施：** D0 和其后的测试组**有顺序依赖**。D0 默认排在 0001 的 G3 按旧绑定正常完成、证据取回之后。
- **G3 未正常完成时：** 须先裁定后续处置，不能仅凭「进程退出了」就切换账本。
- **提前部署：** 若以后要在 G3 之前部署，须另批兼容或隔离方案，本计划不含这条支线。
- **现在可做的：** CL94 本地实现、测试和部署方案准备。不部署，不更换在用账本文件、守护进程或配置。
- **提交申请的前置（全部满足）：** CL94 本地实现交付并审阅；§2 列出的 S 类取值由申请写定；D0 另批完成。
- **统一停止规则：** 任一步失败、超时、结果不明即保存证据、报告后停，不重试、不现场放宽、不跳步。确定性算子报错即停，不降级为警告。预算守卫停止时不自动扩容、不删除已承诺保留的文件。
- **SSH 纪律沿用：** 每次 SSH 前 `nvidia-smi`（含 compute-apps）；只用 `ssh -i … -o BatchMode=yes`；不向已有终端输入；不 kill 或修改其他用户进程；不用 sudo；不与其他 SSH 并行；会前状态由用户在执行会话确认。
- **证据先于依赖它的测试：** T0 读取的源码与解析链证据在 T2 之前核对完成，不先跑再补依据。

## 1. 审批单元

| 单元 | 内容 | 写入 | 前置 | 是否需要独立批准 |
|---|---|---|---|---|
| D0 | 账本适配部署：新阶段 `autobot_training`，上限 17,179,869,184 B；入口代码部署到独立测试代码目录（0444）。改动清单见 `LEDGER_ADAPTATION_PLAN_A.md` §5 | 账本、测试代码目录 | 0001 的 G3 按旧绑定正常完成且证据取回；否则先裁定 | 是（部署，单独批准） |
| T-pack | T0–T6 一组，在一份申请中写定输入、各运行预占、顺序与停止规则 | 测试写域 | D0 完成 | 是（一次批准整组；组内按顺序执行，前一步不过即停） |
| 后续 | T7 定正式 batch 与资源、T8 一个完整 epoch 集成验收、Landlock 候选（如采用） | 另定 | 另定 | 各自另批，不在本组 |

## 2. 申请时须写定的 S 类取值（本计划不填）

**测试规格（已定，申请照写，入口不符即拒绝）：**

- `devices`：**仅含测试申请绑定 GPU ID 的一元素列表**，`len(devices) == 1`。不是整数 `1`。具体 ID 由申请绑定并在启动前确认。
- 每设备 `batch_size=1`（`train_batch_size=1`）；`accumulate_grad_batches=1`；`lr_scale_with_batch=false`；严格确定性；正常 site 启动。

**由申请写定：**

- `run_phase=server_test`；各运行的 `run_identity`、`output_dir`、`write_domain`；`ledger_endpoint`。
- **测试申请文件 `test_application`**：一份，列全部运行。顶层 `stage_name`、`stage_test_cap_bytes`；每行 `run_identity`、`output_dir`、`devices`、`budget_reservation_bytes` 及四项子预留（日志、恢复副本、失败留存、核验记录）、`budget_save_hard_limit_bytes`。配置须与申请行一致。
- **合计（含 D0 之后阶段内已有计费）≤ 17,179,869,184 B。** 16 GiB 是阶段累计计费与全部未结预占的共同上限，不分别授给每次运行。
- 测试输入子集（批次、根、样本键清单及其 SHA）：`train_roots`、`frozen_h_manifest`、`frozen_root_record`（根清单、验收状态与依据、H5 与 `file_list.pkl` 的 SHA）。
- `seed`；`use_cache` / `cache_path`；`load_num_workers`；`logger`（当前实现只接受 `none`）；`profiler`；`precision`；`float32_matmul_precision`；`train_shuffle`；`drop_last`；`strategy`；测试学习率；`debug`；`accelerator`；`multistep_lr_adapter`。
- `required_process_env` 名单与取值；`interpreter_path`；`site_pth_bindings`（purelib 与四个 `.pth` 的 SHA）；`entry_code_sha256`；`bound_import_sha256`。
- `upstream_config_yaml`、`method_yaml`、`unitraj_root`、`bound_source_sha256`（由 T0 核定）。
- `segment`（段长、样本索引文件及 SHA、比对点）与 `coverage_declared`；T5、T6 的 `parent_roots`、`verification_roots`、`approved_verification_rule_version`；T6 的里程碑设置；每步时长上限。

**F 类字段（`preregistered_recovery_reasons`、`first_seed_lineage_sha256`、`formal_stage_cap_bytes`）在测试配置中保持待定；填了入口拒绝。** 因此种子只能是 20261006。

配置文件不得放在输出根内（否则命令行含根路径，`close_held` 的引用扫描会命中）。

## 3. 各步

每步都经启动器，形式为（路径由申请写定）：

`<python> -B -I -S <测试代码目录>/entry_launcher.py --mode <m> --config <C> --config-sha256 <S> [参数]`

### T0 只读证据读取（无写入，无 GPU，不 import 目标包）

- 读取并哈希：CL94 源码闭合清单 §1 的 12 份文件；`precision` 解析链文件（下表）；`upstream_config_yaml`、`method_yaml`、`unitraj_root` 下绑定源文件；四个 `.pth` 全文与 SHA；`nvidia-smi` 与 compute-apps。
- 读取规则沿用 CL92 fix4 工具的边界（有界、链接拒绝、四态、`-S` 启动）。
- **判据：** 每项有完整 SHA 或明确缺失；与 CL92 stdout 的 SHA 一致。缺失项把依赖它的后续测试标为不可执行，不现场补读。
- **闭合：** 12 份源码的行号引用依据；`precision` 解析链；配置文件服务器字节。

**`precision` 解析链文件（相对 purelib，均未读过服务器字节）：**

| 文件 | 列入依据 |
|---|---|
| `pytorch_lightning/trainer/connectors/accelerator_connector.py` | 同 SHA `trainer.py` 第 56、417–426 行 |
| `pytorch_lightning/plugins/precision/precision.py` | 同 SHA `trainer.py` 第 1223–1224、1289–1290 行指向 `strategy.precision_plugin.precision`；文件位置是推断 |
| `pytorch_lightning/strategies/strategy.py`、`pytorch_lightning/strategies/single_device.py` | 同上；单卡 `auto` 落到哪个策略待核，文件位置是推断 |
| `lightning_fabric/connector.py`、`lightning_fabric/plugins/precision/precision.py` | 推断：连接器的取值转换可能在此；CL92 已见 `lightning_fabric/` 目录 |

除第一行外是根据包结构的推断，本机没有 2.6.6 的这些文件。清单在申请时写定；T0 读到 `accelerator_connector.py` 的 import 后如需增补，属于计划变更，报告后停，不现场补读。

### T1 启动器与导入登记（无 GPU 计算，无训练数据读取，无写入）

- `--mode segment --stop-after imports`，用 T2 的配置。不连账本，不预占，不建根，结果只在 stdout。
- 启动器在解释器启动前设置或校验点名变量，以正常 site 启动绑定解释器；入口首行登记，import 后登记模块路径、版本属性、关键文件 SHA（与 T0 比对）。`accelerator` 为 gpu 时读 `torch.backends.cudnn.version()` 等运行时 API，这会初始化运行时，须在申请中写明。
- **判据：** 启动器与进程内登记一致；导入的关键文件 SHA 与 T0 一致；`conflicts`、`missing` 非空或 `heavy_modules_at_first_line` 有意外项时如实记录并停。**机器判定（rev2）：** 入口把观察分成六类记录：版本属性缺失、分发元数据缺失、版本冲突、purelib 外加载、UniTraj 根外加载、入口首行前已导入重模块。`approved_environment_exceptions` 默认空表，只接受逐项精确条目（种类、模块、实际路径、SHA，版本类再加两个版本字段）。任何一项未获精确批准：保留完整 stdout 报告（原始问题、已匹配、未匹配、未出现的条目分列），`not_continuable: true`，退出码 9，不预占、不建根、不进入 T2。已绑定文件 SHA、配置 SHA、启动器比对不符仍按原规则拒绝，这张表到不了那里。组内只有退出码 0 才能继续。
- **用空表申请 T0＋T1（用户 16:35）：** 不预定 T1 的结果，不预填任何条目。T1 返回 0 就保留空表，按已批准顺序推进。因环境问题返回 9，再依据完整读数集中裁定条目，改表产生新配置 SHA，复核后继续。不为走流程强造一次失败，也不强加第二次 T1。这张表不证明兼容性、可重复性或训练正确性。**同一检查对 T2–T6 及任何真实运行分支都生效，不依赖 T1 通过（补充 1 第 3 项）。**
- **闭合：** 实际导入信息的首次验证（13:20 第 1 点「不等正式训练才首次验证」）。

### T2 无 GPU 冒烟 + 真实 Trainer 回调检查

- `--mode segment --stop-after trainer`。真实 Lightning、真实 `unitraj` 导入，构建 Trainer 与发布器，停在 `fit` 之前；不读数据，不读 dev。`accelerator` 与 `devices` 取值须使本步不做 GPU 计算，由申请写定；若 Trainer 构建本身要求设备，报告后停。
- **判据：** `build_trainer_kwargs` 全部参数被该版本接受（含显式 `accumulate_grad_batches=1`）；无意外 ModelCheckpoint（入口核 `checkpoint_callbacks`），无绕过预算 / 发布 / 谱系的保存路径；`enable_checkpointing=True` 的实际行为登记；`trainer_resolved` 事件中 `precision` 等于申请值，否则停；运行记录完整；根内无预期外文件。
- **预占：** 本步运行身份一次预占，结束后结算。

### T3 真实读取核对（测试子集）

- `--mode segment --stop-after data`。读 `file_list.pkl` 键集与 `h5_path`，核对实际打开路径 ↔ 产物身份 / 验收依据 / SHA（`check_read_binding` 实际哈希字节）；有序样本清单及 SHA；`np.random.shuffle` 调用 trace；只限申请写定的测试子集。
- **判据：** `check_membership`、`check_read_binding` 无问题，计数 = 子集 |H|；需要新布局即停并报告。
- **只说明测试子集**，不代表完整训练集冻结。

### T4 固定短段两次独立运行比对（GPU）

- `--mode segment`。规格见 §2；段长、样本索引文件及 SHA、种子、比对点、`coverage_declared` 申请时写定。两次独立启动，各自运行身份、根与预占。
- **判据：** `compare_runs.py` 无差异：样本身份与顺序、初始模型状态、每步未舍入损失、学习率与调度器状态、指定 checkpoint 的完整训练状态（键、类型、数组 / 张量、标量）。不用 epoch 平均或文件 SHA。
- **结论只写**「在本绑定环境与本测试范围内复现」，附未覆盖项。
- **另登记：** 实测 checkpoint 大小（逻辑 / 分配字节分开），只作后续申请的参考，不作硬上限。

### T5 续跑测试（GPU）

- 一条不中断；另一条 `segment.max_epochs=k` 停下，结算后以**新运行身份、新根、新预占**从已登记 checkpoint 恢复到同一 epoch：`--mode resume --resume-root-id … --resume-checkpoint … --resume-sha256 … --resume-run-id …`，配置写 `parent_roots`、`verification_roots`。另测「完成到 b、从 a<b 恢复、新分支继续」，主链 = 原分支 1–a + 新分支 a+1 起。
- 恢复运行在新根内对父链逐行核验并追加记录，计入本运行的预占。
- **判据：** 恢复后逐步损失、学习率、样本序列与不中断的一条逐位相同；最终状态 `deep_compare` 无差异（身份字段除外）；错 SHA、错身份、未登记文件、配置变更均被拒绝；跨根父引用只读显式绑定的根；旧根文件前后 SHA 不变。
- 多 worker 情形若 `load_num_workers > 0`，单独一条运行。

### T6 学习率里程碑测试（GPU）

- 很小的固定样本跑过至少一个里程碑；分别在里程碑前一 epoch、里程碑所在 epoch 的 checkpoint 上恢复。
- **判据：** `compare_lr_scheduler_by_step` 无差异：每次实际 optimizer step 的学习率与完整调度器状态与不中断运行逐位相同。入口报 `SchedulerMisaligned` 或比对有差异，都是实际状态与入口预期不符：停并查原因（入口解释或版本行为），不预设结论，修正另裁定，不预批补 step 或改保存时点。

## 4. 预算组织（13:38 第 1 点）

- 申请中列出 T2–T6 每个运行身份的预占上限（含 T5、T6 的恢复运行各自新预占），并写明合计与阶段剩余；合计不得超过 17,179,869,184 B 减去阶段已有计费。入口启动时机械核算。T1 不预占。
- 预占覆盖 checkpoint、临时文件（两份副本峰值）、日志、曝光表、lineage、核验记录与失败留存。
- 任一运行预算守卫停止 → 该步失败，按统一停止规则处理；不挪用其他运行的预占，不扩容。
- 成功运行结束时入口整目录 `commit`。失败运行入口 `hold`；被杀进程由进程外确认退出后 `hold`；之后 `close_held`。进程外入口是 `src\settle_held.py`（rev1，本地测过；只限绑定了 worker 身份的新运行，先核 boot 与 PID 命名空间，再判进程状态，不接管旧 HELD）。预占已建而绑定记录保存失败时入口退出码 10，预占保持未结，按统一停止规则由人裁定；服务器上的实际结算操作仍按后续批准范围执行。
- 结束后逐运行结算，实际用量登记；正式训练额度据此另定。

## 5. 本计划不能说明的

- 测试子集上的结果不代表完整训练集、正式 batch 或完整 100 epoch 轨迹。
- 单 GPU、batch 1 的复现只说明该规格；正式规格改变后，受影响的测试须按新规格重做或另行论证。
- 不验证 Landlock 读限制（未采用）；不证明 dev 零访问（只有源码与调用链检查，访问记录另定）。
