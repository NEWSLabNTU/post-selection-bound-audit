# REV11_CHANGES_FROM_REV10（CL117 P2）

基线：`cl98_server_test_d0_tools\cl99_formal\rev10\src\`，13 个入口文件的 SHA 与 seed 1 正式运行 payload 的 `entry_code_sha256` 逐一相同（已核）。
rev11 = 复制后最小修改。只改 4 个文件；其余 9 个入口文件与 5 个辅助文件（compare_runs、landlock_shell_candidate、ledger_migration_l2、settle_held、tpack_compare）字节不变。
完整差异：`DIFF_rev10_to_rev11.diff`（含测试夹具的 2 行）。行号为 rev11 文件中的行号。

## 1. 入口改动（逐处）

| # | 文件:行 | 改动 | 理由 | 条款 |
|---|---|---|---|---|
| 1 | `entry_config.py:186` | `GPU_BUS_RE` | gpu_bus_id 的格式校验 | P2「按 payload 指定 GPU bus id」 |
| 2 | `entry_config.py:187` | `LEDGER_ONLY_FIELDS = ('ledger_endpoint', 'test_application')` | 本地预算模式下这两项必须显式 null | 裁定 3 |
| 3 | `entry_config.py:190-208` | `_h5_map_problem`、`_local_budget_problem` 两个校验函数 | 新字段形状：null 或精确的键集合 | 裁定 1、3 |
| 4 | `entry_config.py:323-332` | `FIELDS` 新增 `data_order_seed`、`h5_path_map`、`local_budget`、`gpu_bus_id`，模板值均为 `__PENDING_DECISION__`，所有模式必填 | 第 5 条要求 data_order_seed 必须显式给出；其余三项也不设缺省（null 要写出来），与 rev10「无缺省」的规则一致 | 裁定 1、3，第 5 条，P2 |
| 5 | `entry_config.py:345-346` | `STAGE_S_F` 加入四个新字段 | 模板中 stage_needed 标为 S/F | 同上 |
| 6 | `entry_config.py:444-445` | `local_mode`：非 test 模式且 `local_budget` 为映射 | 决定是否走下一条 | 裁定 3 |
| 7 | `entry_config.py:457-462` | 本地模式下 `ledger_endpoint`、`test_application` 必须显式 null，否则拒绝 | 不用账本 | 裁定 3 |
| 8 | `entry_config.py:509-513` | `local_budget.quota_bytes` 必须等于 `budget_reservation_bytes`；test 模式不收本地预算（夹具后端代替一切预算后端） | 配额与预占是同一个数 | 裁定 3 |
| 9 | `entry_config.py:612-613`（`check_flow`） | cpu 上 `gpu_bus_id` 必须为 null | 与 gpu_allocator_limit_mib 同规则 | P2 |
| 10 | `entry_budget.py:138-212` | 新类 `LocalBudgetBackend`：开始前（`open_run`：根不存在、`剩余 − 配额 ≥ 下限`）、授权（`authorize`：已用+将写 ≤ 配额，且剩余−将写 ≥ 下限）、结算（`LOCAL_SETTLED` / `LOCAL_FAILED`，不留 HELD） | 本地预算模式，拒绝语义同账本（BudgetStop → 退出码 6；预占前拒绝不写任何字节） | 裁定 3 |
| 11 | `entry_budget.py:262-276` | `BudgetGuard._gates` 用 `self.floor_bytes()`；新方法 `floor_bytes()` 返回后端的 `floor_bytes`，没有则 rev10 的 `FOUR_TB_FLOOR` | 账本与夹具后端没有该属性，数值与 rev10 相同 | 裁定 3；243 账本路径不变 |
| 12 | `entry_budget.py:311` | `recheck_during_write` 用 `self.floor_bytes()` | 同上 | 裁定 3 |
| 13 | `entry_budget.py:323-326` | `after_save`：仅当后端是本地预算（`local_budget = True`）时加 `global_free_bytes`、`global_floor_ok`，并计入 `passed` | 裁定 3「每次保存后检查剩余空间下限」；账本模式该行与 rev10 相同 | 裁定 3 |
| 14 | `entry_budget.py:337` | `post_complete` 用 `self.floor_bytes()` | 同 11 | 裁定 3 |
| 15 | `entry_budget.py:485-487` | `backend_for`：`local_budget` 非 null → `LocalBudgetBackend(output_dir, quota, floor, write_domain)`；否则 rev10 原路（`entry_ledger.backend_from_values`） | 不导入账本模块 | 裁定 3 |
| 16 | `entry_samples.py:12` | `import posixpath` | 映射后的路径是目标机 POSIX 路径 | 裁定 1 |
| 17 | `entry_samples.py:49-81` | 新函数 `map_h5_paths(dataset, roots, mapping)`：null 什么也不做并返回 None；否则把以 `from_prefix/` 开头的 `h5_path` 换成 `to_prefix`，核对：每个映射后路径等于某个已绑定根的 `h5_dir/0.h5`；每根映射数 = \|H\|；映射后没有任何路径仍以旧前缀开头；不在旧前缀下的路径也算问题 | 裁定 1 原文三项核对 | 裁定 1 |
| 18 | `train_entry.py:381-395` | 新函数 `check_gpu_bus`：gpu 且 `gpu_bus_id` 非 null 时，读逻辑 0 号卡 `pci_domain_id/pci_bus_id/pci_device_id`，与 payload 比对，不同或读不到即拒绝（退出码 2，预占前） | 按 payload 指定的卡运行 | P2 |
| 19 | `train_entry.py:548-551` | `build_data` 开头：`data_order_seed != seed` 时 `np.random.seed(data_order_seed)` 并记 `data_order_seeded` 事件；相等时什么也不做 | 第 5 条原文：只在构建数据集之前立刻 seed，之后不再改动其他随机源 | 第 5 条 |
| 20 | `train_entry.py:560-564` | shuffle 核对之后、建 manifest 之前调用 `map_h5_paths`；有问题即拒绝（退出码 7）；非 null 时记 `h5_path_map` 事件 | 映射必须在 build_manifest / check_read_binding 用到 h5_path 之前 | 裁定 1 |
| 21 | `train_entry.py:693` | `run_inner` 在 `apply_gpu_allocator_limit` 之后调用 `check_gpu_bus` | 预占前 | P2 |

裁定 2（PYTHONPATH 与环境例外）**没有入口代码改动**：PYTHONPATH 写进 `required_process_env`，由 rev10 启动器原有的 `apply_env` 设置并记录（`PYTHONPATH` 本就在 `ENV_WHITELIST` 中）；例外条目由 `make_payload_rev11.reexpress_exceptions` 只改 `real_path`。

## 2. 243 账本模式与 rev10 的关系（同一 payload 下）

「同一 payload」在 rev11 中必须带上四个新字段（第 5 条：缺失即拒绝），取 rev10 路径的值：`data_order_seed = seed`、`h5_path_map = null`、`local_budget = null`、`gpu_bus_id = null`。此时：
- 不做额外 RNG 调用、不改路径、走 `entry_ledger` 原路、地板仍为 4 TB、不读 GPU 属性；新事件一个也不出现（测试 `test_data_order_seed_equal_matches_rev10_bytes`：与 rev10 入口在同一夹具上 manifest、shuffle、步记录、曝光、事件种类、np.random.seed 调用逐项相同）。
- 不可避免的差别：`run_record.json` 的 `values` 多 4 个键；`entry_code_sha256` 不同；`binding_config_sha256` 覆盖全部 values，故与 rev10 不同（去掉 4 个新字段后相同，`test_server_test_values_and_binding_equal_rev9` 断言）。rev10 形状（无新字段）的配置在 rev11 被拒，问题只有 4 条「required field missing」。

## 3. 测试改动（rev10 原套件在 rev11 上运行所需）

| 文件:行 | 改动 | 理由 |
|---|---|---|
| `tests/fixture_factory.py:150-151` | `synthetic_values` 加四个新字段的 rev10 路径值 | test 模式下必填字段要有合成值 |
| `tests/test_static_checks.py:131,134` | 「只在设备守卫后碰 torch.cuda」的白名单加 `check_gpu_bus`（同样要求函数开头的 `values['accelerator'] != 'gpu'` 守卫） | 新函数 |
| `tests/test_gpu_allocator.py:217-220` | 「与 rev7 只差这些函数」的名单加 `check_gpu_bus`（新）与 `build_data`（改） | 登记 rev11 改动 |
| `tests/test_formal_stop.py:26-30,310-311,372-379` | 与 rev9 的取值比较先去掉四个新字段，并断言它们取 rev10 路径值；rev9 形状配置改为断言 rev11 拒绝且只因 4 个新字段缺失 | 第 5 条 |

新增：`tests/test_cl117_port.py`（P4 第 1–4 项及 GPU bus，23 个测试）、`tests/cl117_seed_driver.py`（第 3 项用的子进程驱动，可指向 rev10 测试目录运行 rev10 入口）。

## 4. 沙盒运行中对 rev11 的修改

无。241 上 a01、a02 两次运行都用本文件第 1 节的代码（部署端 `sha256sum` 与本地一致，见 sandbox_log #5、#22）。

## 5. 发现但未处理的其他问题（只记录）

- `job_formal.py` 的账本核对与 `event_problems` 中「seeded 与 shuffle 前 numpy 状态相等」的核对：目标机 formal 运行前需要无账本版本；`data_order_seed ≠ seed` 时后一项必然不等（D2 裁定后再改）。
- 沙盒根目录名 `cl117_dev` 触发入口的 `dev` 路径段禁令（DECISIONS D03）：formal 目标目录不应含 `dev`/`val`/`validation` 段。
- 初始权重依赖 CPU 指令集分派（见 REPORT 第 5 节诊断）。
