# rev10 相对 rev9 的改动登记（逐文件、逐项）

- 底：`tpack_t7r1/rev9`（T7、T8 运行的入口字节）。复制后逐项修改；完整差异见 `DIFF_rev9_to_rev10.diff`。
- 未改的源文件（字节相同）：`entry_budget.py`、`entry_determinism.py`、`entry_env.py`、`entry_launcher.py`、`entry_lr_adapter.py`、`entry_samples.py`、`entry_verification.py`、`lineage_check.py` 及其余工具文件。checkpoint 格式未改（F8②）。
- server_test 分支：`test_formal_stop.FormalConfigRules.test_server_test_values_and_binding_equal_rev9` 用 rev9 原文件与 rev10 解析同一份 server_test 配置，值与 `binding_config_sha256` 逐一相等；rev9 模板（无新字段）的配置也一样。

## src/entry_stop.py（新增）
| # | 内容 | 依据 |
|---|---|---|
| S1 | 控制路径配置 `{control_path}`：规范绝对路径；启动时不得在输出根之内（含经链接解析），不得已有文件，否则拒绝启动 | 14:23 第一部分第 4 点 |
| S2 | 读取：`lstat`，拒绝符号链接、非普通文件、硬链接数≠1、超过 4,096 B；`O_NOFOLLOW` 打开，打开后核同一 inode；记录内容 SHA | 同上 |
| S3 | 有效请求：键恰为 schema、run_identity、run_id、branch_id、request_id，且三项身份为本次运行；request_id 限定形式 | 同上；第 3 点 |
| S4 | 无效请求不生效：每种不同内容与原因只记一行 `controlled_stop_seen`；在第 100 epoch 看到的请求不改变什么 | 14:23 第 2 点（测试项「旧／错身份请求不生效」） |
| S5 | 只读：本模块没有写、改名、删除；不起线程、不装信号 | 第 1、4 点 |

## src/entry_checkpoint.py
| # | 内容 | 依据 |
|---|---|---|
| C1 | `_publish` 末尾：checkpoint 保存、`.part` SHA、改名后回读 SHA、`after_save`、lineage 行、`post_complete`、前缀核对全部完成之后，才调用 `StopWatch.at_epoch_boundary`；有效则 `trainer.should_stop = True` | 第 1 点；Lightning 2.6.6 同 SHA 本地副本 `fit_loop.py` 第 173–198、471–500 行（on_train_epoch_end 之后照常执行 epoch 调度器步，下一轮 `done` 退出） |
| C2 | `on_train_epoch_start`：已接受停止后又开始新 epoch 即抛错（走失败路径） | 不让「请求被忽略」变成更长的训练 |
| C3 | `PublishContext` 新增 `stop_watch`、`last_complete` | 第 2 点「最后一个完整 checkpoint」 |
| C4 | `BINDING_OUT` 增 `formal_run_application`、`controlled_stop`、`formal_stage_cap_bytes` | 与 `test_application` 同类：单次运行的批准、控制路径与计费；否则恢复分支（新申请、新控制路径）会因绑定不同被拒。server_test 值中没有这三项，SHA 不变 |

## src/entry_config.py
| # | 内容 | 依据 |
|---|---|---|
| G1 | 新字段 `formal_run_application`（绑定）、`controlled_stop`；与 `formal_stage_cap_bytes` 同属 F 级、只在 formal 分支读 | §1.1、14:23 第 4 点 |
| G2 | formal 分支 = run_phase formal **且**配置填了 formal_run_application。未填：完全走 rev9 路径（所有问题照列，配置完整则 `check_flow` 以原文「run_phase formal is refused: formal training has no approval」拒绝，exit 3） | §1.1「未绑定则仍按现行规则拒绝」 |
| G3 | formal 分支：F 字段任一 pending 即拒绝；`preregistered_recovery_reasons` 须逐字等于 `F7_RECOVERY_REASONS`；`test_application` 必须保持 pending；只运行 train、resume 两个流程 | §1.2；F7 原文 RULINGS_2026-11-02_0940「有证据的基础设施中断、checkpoint 完整性故障、与评分无关的入口／运行错误」三类 |
| G4 | server_test 配置若填了两个新字段即拒绝（与其余 F 字段相同）；`formal_stage_cap_bytes` 在 server_test 仍不读（rev9 原样） | §1.1 |
| G5 | 测试模式：run_phase 来自合成值时也能识别 formal 分支（只影响新分支判断） | 本地测试需要 |
| G6 | 模板 `RUN_CONFIG_TEMPLATE_v2.json` 由 FIELDS 重新生成（schema 名不变，`cl94-run-config-v2`） | 模板与代码同步测试 |

## src/entry_ledger.py
| # | 内容 | 依据 |
|---|---|---|
| L1 | `load_formal_application`：按 SHA 读正式申请，schema `cl99-formal-run-application-v1`；阶段名与 `formal_stage_cap_bytes` 与配置一致；本运行一行，且设备、预占与子预留、输出根、控制路径、workers、分配器上限、种子与配置一致 | §1.1 |
| L2 | `check_application`、`TrainingLedgerBackend` 增额度参数；formal 分支把运行中账本阶段的额度核到 `formal_stage_cap_bytes`。阶段名仍固定 `autobot_training`，不新建、不改阶段 | §4 核清；BUDGET_FORMAL_v1.md 第 6 节 |

## src/train_entry.py
| # | 内容 | 依据 |
|---|---|---|
| E1 | formal 分支在预占之前：读正式申请（不符即 exit 6，与测试申请不符相同），核控制路径（不符或已有请求即 exit 2），不留根 | 第 4 点；§1.1 |
| E2 | formal 分支只跑固定 100 epoch（短段即拒绝）；绑定 `StopWatch`，记 `controlled_stop_bound` | §1.2、第 1 点 |
| E3 | 三种终态 `terminal_state`：到 100 为 finished（exit 0）；有效请求在已完成的 epoch 边界停为 controlled_stopped（exit 12，照常结算）；其余提前返回为 `EarlyReturn`（exit 11），走原失败路径（HOLD）。每个 epoch 须有自己的完整 checkpoint | 第 2、3 点；§1.4 |
| E4 | `run_end_record.json`（结束时新写；`run_record.json` 在开头排他写入，不能改写）：终态、目标与实际完成 epoch、最后一个完整 checkpoint、接受的请求、「COMMITTED 是账本结算，不是训练完成」「有计划的提前中断，不授予恢复」 | §1.4；第 3、5 点 |
| E5 | 失败行 `run_failed` 增记已完成 epoch 与最后完整 checkpoint | §1.4 |
| E6 | 文件头登记 exit 11、12 | — |

## tests（改动的现有文件）
| 文件 | 内容 |
|---|---|
| `standins/pytorch_lightning/__init__.py` | 替身 Trainer 照同 SHA `fit_loop` 读法响应 `should_stop`；`CL99_STANDIN_IGNORE_SHOULD_STOP` 造一个不响应的 Trainer |
| `fixture_factory.py` | `formal_values`、`write_formal_branch_config`：合成的正式申请文件、每个运行一个控制目录 |
| `test_gpu_allocator.py` | rev7 函数级差异守卫登记 rev10 的新增（EarlyReturn、_formal_end、terminal_state）与改动（_settle_failure、main） |
| 新增 `test_formal_stop.py`、`workers_toy.py` | 见 REPORT 测试节 |
