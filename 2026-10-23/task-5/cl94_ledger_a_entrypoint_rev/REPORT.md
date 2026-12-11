# CL v0.94 报告：账本方向 A 适配计划与训练入口修订（只本地）

状态：**可审查、可测试的实现候选，不是生产可用的入口。** 全部产出 DRAFT_NOT_FROZEN。没有连接服务器，没有登记 SSH 尝试，没有安装，没有用 GPU，没有部署，也没有更换在用账本文件、守护进程或配置。D0、T0–T6、GPU 测试和正式训练都没有批准执行。

**一句话结论：** 账本适配计划与入口修订（§4.1–§4.10）都已完成，331 个本地测试通过（1 个在 Windows 跳过，已在 WSL 跑过），96 个注入故障全部被抓到。范围限于替身、夹具和只读载入的绑定账本副本；真实 Lightning、真实 H5、GPU、运行中的账本都没有碰过。

## 1. 需要你先看的五件事

1. **账本要动的不止一行。** 除第 214–220 行的上限校验外，现有数据库绑定配置身份（第 316–318 行），`budgets` 表只在初始化时写入。所以必须单独做一次数据库迁移，一旦阶段里有了预占或产物就不能回滚。账本 SHA 一变，`serial_driver.py` 第 177 行也使现有 C-2 配置不再适用，这是 D0 排在 G3 之后的具体原因之一。见 `LEDGER_ADAPTATION_PLAN_A.md` §4–§6。
2. **我加了提示没列的 `--stop-after imports / trainer / data`。** 计划的 T1、T2 要求停在 `fit` 之前，CL89 入口没有这样的停止点，不加就跑不了。请审（偏离 D-34）。
3. **「四项子预留」的第四项是我选的。** 原文没有点名，我取核验记录（`budget_verification_reserve_bytes`），其余三项是日志、恢复副本、失败留存。若原意不同，改动很小（偏离 §3 第 4 点）。
4. **`logger` 现在只接受 `none`。** Lightning 的 `CSVLogger` 不走受控写路径，不满足 23:14 第 2 点。字段仍待写，但只剩一个可选值（偏离 §3 第 2 点）。
5. **T-pack 申请前还缺一件工具。** 被杀进程的进程外 `hold` / `close_held` 工具没有写。提示要求不写可执行部署脚本，所以这里只有步骤。

## 2. 依据核对

- **开工前全部相符，无一不符：** 批准附言 58da581e…、提示 7093ffaf…、计划 05a43209…；提示 §1 的 12 份裁定、9 份 CL89 交付、2 份 CL92 读数；账本绑定副本 81af7620…（路径取自 CL89 `LEDGER_FIT_REVIEW.md` 第 11 行）。
- **优先级：** 附言与提示冲突处按附言：`devices` 是一元素列表，不是整数 `1`。
- **一处计数差异，已按实际处理：** 提示写「七个 `.py`」，CL89 实有九个。七个入口文件之外，`compare_runs.py` 改了，`landlock_shell_candidate.py` 未改、仅复制（SHA 相同），因为测试依赖它们。开工时的 43 项 SHA 见 `evidence\CL89_CODE_SHA_AT_START.sha256`。
- **PARTIAL v1、v2：** 按提示读取并作为 §4.2、§4.3、§4.7 的一部分；SHA 与提示所列相符。
- **只核 SHA、未通读的依据：** 裁定 1357、1859，CL89 的提示与 `ENTRYPOINT_SPEC.md`。相关机制沿用 CL89，未改动。其余裁定、CL92 报告和账本副本都已全文读过。

## 3. 交付内容

| 文件 | 内容 |
|---|---|
| `LEDGER_ADAPTATION_PLAN_A.md` | P1：设计、三项必答、逐行核对、账本改动清单、D0 顺序 |
| `src\` | 9 个 CL89 文件的修订副本 + 4 个新模块（`entry_launcher.py`、`entry_env.py`、`entry_ledger.py`、`entry_verification.py`） |
| `tests\` | 回归 + 新增测试 |
| `RULING_MECHANISM_TEST.md` | 裁定 → 机制 → 测试 |
| `TEST_MAPPING.md` | 本地测试 ↔ 服务器各步 |
| `RUN_CONFIG_TEMPLATE_v2.json` | 59 个字段，含 `stage_needed` |
| `ENTRYPOINT_DEVIATION_REGISTER_v2_DRAFT.md` | 修改、新增、请审的决定、未满足项 |
| `SERVER_TEST_PLAN_CL94_v2.md` | 附言第一、二条写入后的计划；v1 原件保留 |
| `DIFF_cl89_to_cl94.diff`、`DELIVERY_MANIFEST.sha256` | 差异与清单 |

## 4. 三阶段分类表（最终版）

模板 59 个字段，52 个待定。已定值的 7 个：`stage_name`、`stage_test_cap_bytes` 与 CL89 沿用的 5 个。

| 类 | 数 | 字段 |
|---|---|---|
| **L** 本地实现 | 8 | 已定值：`stage_name`、`stage_test_cap_bytes`、`max_epochs`、`remove_outliers`、`num_sanity_val_steps`、`checkpoint_monitor`、`seed_policy`。逻辑已实现、值由申请写：`accumulate_grad_batches` |
| **S** 服务器测试申请前 | 42 | 提示所列：`exp_name`、`output_dir`、`write_domain`、`budget_reservation_bytes` 及子预留与 `budget_save_hard_limit_bytes`、`use_cache`、`cache_path`、`load_num_workers`、`logger`、`profiler`、`precision`、`float32_matmul_precision`、`train_shuffle`、`drop_last`、`strategy`、`required_process_env`、`upstream_config_yaml`、`method_yaml`、`unitraj_root`、`bound_source_sha256`、`segment`、`coverage_declared`、`devices` |
| | | 提示未列、我归入 S：`debug`、`accelerator`、`multistep_lr_adapter`、`lr_scale_with_batch` |
| | | 本任务新增：`run_phase`、`run_identity`、`ledger_endpoint`、`test_application`、`interpreter_path`、`site_pth_bindings`、`entry_code_sha256`、`bound_import_sha256`、`budget_verification_reserve_bytes`；只限恢复：`approved_verification_rule_version`、`parent_roots`、`verification_roots` |
| **S/F** 测试写定、正式另定 | 6 | `seed`、`learning_rate`、`train_batch_size`、`train_roots`、`frozen_h_manifest`、`frozen_root_record` |
| **F** 正式训练前 | 3 | `formal_stage_cap_bytes`、`first_seed_lineage_sha256`、`preregistered_recovery_reasons` |

**F 类的非字段项：** 正式 batch 与学习率规则、完整训练集（含 0001 验收结果）、Landlock 是否采用、完整 epoch 集成验收、统计登记（正式推断默认关闭，本任务未改；运行记录提供运行身份、种子、样本清单 SHA 和主链所需字段）。

**入口行为：** `server_test` 配置要 L、S 全部写定，F 须保持待定；`formal` 一律拒绝（退出码 3）；`train` 流在测试阶段拒绝。合成值只在 `test` 模式、夹具文件内，没有进模板或缺省值（`test_template_holds_no_filled_s_value`）。

## 5. 主要改动

- **写入（§4.1）：** 被拒绝的运行不留一个字节。次序改为只读检查与数据构建 → 预占 → 建根 → 写入。完成行排在改名、SHA 回读、预算后检之后。完成行本身不算数：候选资格要看预算日志里该 SHA 有无通过的 `after_save` 与 `post_complete`。
- **目录布局：** 一个运行身份一个新根。CL89 多次运行共用 `output_dir`，与账本一根一产物（第 277 行）冲突，已改。
- **跨根与核验（§4.2、§4.3）：** 父引用绑定运行、分支、epoch、SHA 和根；只读显式绑定且 lineage SHA 相符的根。恢复运行在新根内逐行核验父链并追加记录。当前结果只由引用图决定，分叉、多末端、跨对象、缺失、成环都阻塞。
- **调度器（§4.4）：** 文案改为不符即停并查原因；步日志记完整调度器状态，新增逐步比较。没有补 step。
- **启动（§4.8、§4.9）：** 环境约束移到启动器；入口第一条语句登记，比对不符退出码 8，且发生在重模块 import 之前。

## 6. 测试结果

全部是本地范围。输出：`evidence\local_test_output.txt`、`evidence\wsl_output.txt`、`evidence\mutation_check.json`。

| 类型 | 文件 | 结果 |
|---|---|---|
| Windows，Python 3.9、CPU torch 2.8.0 | 12 个测试模块 | 331 个：330 通过，1 跳过（符号链接测试需要 POSIX） |
| WSL，Python 3.10、真实 st_blocks | `test_ledger_contract.py` | 30 个通过，含 Windows 跳过的那个 |
| WSL | `wsl_launcher_check.py` | 9 项通过：`execve` 同 PID，`orig_argv` 实读，`-S`、缺启动器、变量被改都拒绝 |
| WSL | `wsl_landlock_sentinel.py`（被测文件未改） | 8 个通过 |
| 变异 | `mutation_check.py` | 96 个全部抓到 |

**测试是否抓错。** 第一轮漏了 2 个：

- **恢复绑定：** 钩子内的绑定检查在集成路径上已被更早的核验拦下，集成测试分不出来。补了直接测钩子的测试。
- **目录计费：** Windows 上目录分配字节是 0，所以少算目录看不出来。补了不依赖平台的测试。

补测试后只重跑这 2 个，都抓到；其余 94 个的结果来自第一轮，那之后只改了测试文件，`src\` 未变。

**走查结果（夹具，不是证据）：** `test_full_flow_on_real_ledger_semantics` 经启动器、独立进程、回环上的绑定账本处理函数，走完不中断、停止、新根恢复，三次都 COMMITTED，恢复后步日志与不中断的一条逐位相同。替身恢复时补调度器步是替身自己的选择，所以这**不能说明真实 Lightning 恢复正确**。

**未覆盖：** 真实 Lightning 2.6.6 的一切（含 `trainer.precision`、回调、`CheckpointIO` 签名、恢复时的调度器行为）；真实 H5 与 `file_list.pkl`；真实 AutoBot；GPU、CUDA RNG；多 worker；DDP；四个 `.pth` 的真实执行；真实 SIGKILL 后的退出证明；服务器文件系统的块分配；运行中账本的实际加载文件。

## 7. 边界核对

- CL89 代码与测试 43 项交付后复核 SHA 全部未变；`REPORT.md` 等文档原件未改；账本绑定副本 81af7620… 未改；`SERVER_TEST_PLAN_CL94_v1.md` 未改。
- 无 `__pycache__`。Windows 测试临时文件在本会话 scratchpad，WSL 临时文件在 `/tmp`，测试自行清理。
- `cl94` 之外，比批准附言新的文件只见 `cl96_g2_preflight_tool\` 下的内容，不是本任务写的。
- `tests\test_server_env_read.py` 只读引用 CL89 的 `server_env_read\`，该工具未修订。

## 8. 交付后状态

交付后停。下一步都需要你另批：D0 的时点取决于 0001 的 G3；T-pack 申请需要 §4 的 S 值和进程外结算工具。
