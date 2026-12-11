# REV12_CHANGES_FROM_REV11（CL123 W9）

基线：`cl117_port_entry\rev11\`（CL117 交付清单 aa431b9f… 内，W0 核对 283/283 一致）。rev12 = 复制后只加一个字段 `cpu_numerics_env`。
只改 4 个入口文件；其余 9 个入口文件与 5 个辅助文件字节不变。完整差异：`DIFF_rev11_to_rev12.diff`（含测试与模板）。行号为 rev12 文件中的行号。

## 0. 入口文件 SHA256（13 个）

| 文件 | SHA256 | 相对 rev11 |
|---|---|---|
| entry_budget.py | 98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219 | 同 |
| entry_checkpoint.py | c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400 | 同 |
| entry_config.py | 5b271ecb0f769a8dbd02740d981f3268a4cd81dba61b088ef1c6631e5c98ae0f | 改 |
| entry_determinism.py | d798fb5f2d8329b000cafbe43d884e76d970cb8d6aab7c928a01a0c541e2ddb8 | 改 |
| entry_env.py | 9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9 | 同 |
| entry_launcher.py | 7b268b6037bba6f109924ded77a65579468cf600e5d13b4b310d8d5fb1c25dde | 改 |
| entry_ledger.py | 5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c | 同 |
| entry_lr_adapter.py | eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0 | 同 |
| entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd | 同 |
| entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9 | 同 |
| entry_verification.py | 69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be | 同 |
| lineage_check.py | 71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66 | 同 |
| train_entry.py | ee9232b3a93241bcac444c5c28eaae78c16a7e8ae66c7d7426e0131a77e54fef | 改 |

`RUN_CONFIG_TEMPLATE_v2.json` 由 rev12 `entry_config.py --write-template` 重新生成（c2027fdf…）。

## 1. 入口改动（逐处）

| # | 文件:行 | 改动 | 理由（W9 条文） |
|---|---|---|---|
| 1 | `entry_config.py:211-212` | `CPU_NUMERICS_KEYS = ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')`；`CPU_CAPABILITY_EXPECTED = {avx2: AVX2, avx512: AVX512, default: DEFAULT}` | "键只能取 ATEN_CPU_CAPABILITY、MKL_CBWR"；"avx2→AVX2，avx512→AVX512，default→DEFAULT" |
| 2 | `entry_config.py:215-228` | `_cpu_numerics_problem`：null，或键 ⊆ 两个名字、值为非空字符串的映射；`ATEN_CPU_CAPABILITY` 只能取 avx2/avx512/default（映射之外的值无法核对能力，故拒绝）；空映射 `{}` 允许，含义为"两个名字都必须不存在" | 字段形状；"出现未知键时拒绝" |
| 3 | `entry_config.py:353-357` | `FIELDS` 新增 `cpu_numerics_env`，模板值 `__PENDING_DECISION__`，所有模式必填 | "必须显式给出，可以为 null"；缺失或 pending → `required field missing` / `field still pending a decision`（rev10 拒绝语义，退出码 2） |
| 4 | `entry_config.py:371-372` | `STAGE_S_F` 加入该字段 | 与 rev11 的四个新字段同类 |
| 5 | `entry_determinism.py:48-78` | 新类 `CpuNumericsRefused`；`check_cpu_numerics_env(spec, keys, environ)`：null → 返回 None，**不读环境**；映射 → 列出的名字必须等于给定值，未列出的必须不存在，否则抛出；返回两个名字的实际状态；`check_cpu_capability(spec, torch, expected_map)`：null → 不读；列出 `ATEN_CPU_CAPABILITY` 时 `torch.backends.cpu.get_cpu_capability()` 必须等于映射值 | "入口在导入 torch 之前核对 os.environ 与 payload 完全一致，未列出的那个键必须不存在；导入 torch 后核对 cpu_capability"（本模块不导入 torch，由调用方传入） |
| 6 | `entry_launcher.py:7-8` | 文档字符串补一句：映射时还会写入它列出的 CPU 数值变量 | 如实描述 |
| 7 | `entry_launcher.py:93-128` | `cpu_numerics_field`：配置中该字段有值时才取（缺失/pending 交给入口拒绝，见 D11）；`apply_cpu_numerics`：null → 什么也不读不改、返回 None；映射 → 列出的名字写进子进程环境（已设为同值记 verified，异值拒绝、绝不覆盖），未列出但已设置的名字拒绝 | "启动器/job 在启动解释器之前，把这些变量写进子进程环境" |
| 8 | `entry_launcher.py:160,165-166` | `build` 调用上一条；只有映射时启动记录才多一个 `cpu_numerics_env` 键 | null 时启动记录与 rev11 相同 |
| 9 | `train_entry.py:645-656` | 新函数 `check_cpu_numerics_after_import`：null → None，不读；映射 → 再核一次环境，再核能力；不一致 → `Refused(EXIT_CONFIG)`（预占前，什么也不写） | "导入 torch 后核对……任何不一致都按 rev10 的配置拒绝语义退出" |
| 10 | `train_entry.py:661,666-667` | `run_inner` 在 `load_runtime` 之后立即调用；映射时把结果（declared、environ、cpu_capability、expected_cpu_capability）写进运行记录 `import_report.cpu_numerics_env` | "实际值写进运行记录"；null 时运行记录结构与 rev11 相同 |
| 11 | `train_entry.py:976-979` | `main` 在 `check_required_env` 之后、任何重型导入之前调用 `check_cpu_numerics_env`；不一致 → `Refused(EXIT_CONFIG)` | "在导入 torch 之前核对" |

null 时与 rev11 的关系：不读任何环境变量、不调用 `get_cpu_capability`、不写新事件、启动记录与运行记录结构相同；唯一不可避免的差别是运行记录 `values` 多一个键 `cpu_numerics_env: null`、`entry_code_sha256` 不同、`binding_config_sha256` 不同（与 rev11 的四个新字段同理，CL117 D05）。

## 2. 测试改动（rev10 原套件 + rev11 测试在 rev12 上运行所需；照 CL117 D05 只扩充期望名单）

| 文件:行 | 改动 | 理由 |
|---|---|---|
| `tests/fixture_factory.py:152` | `synthetic_values` 加 `cpu_numerics_env: None` | test 模式必填字段要有合成值 |
| `tests/test_formal_stop.py:27` | `REV11_NEUTRAL` 加 `cpu_numerics_env: None`（与 rev9 取值比较时一并去掉；"rev9 形状配置在 rev12 被拒"因而断言为只缺 5 个新字段） | 登记新字段 |
| `tests/test_gpu_allocator.py:218` | "与 rev7 只差这些函数"的新增名单加 `check_cpu_numerics_after_import`（`run_inner`、`main` 本已在"改"名单中） | 登记新函数 |

新增：`tests/test_cl123_rev12.py`（11 个测试）、`tests/cl123_rev12_driver.py`（子进程驱动：在给定环境变量下全新导入 torch 跑一次夹具）。

## 3. 测试结果（本地 Windows，Python 3.9.13 / torch 2.8.0+cpu；scratchpad 镜像，同 CL117 D02）

- 第一次全套（只改夹具，未调整钉子测试，新测试尚未写）：666 项，15 项失败——10 项为启动器在 imports-only 配置上因字段 pending 拒绝（已改为第 1 节第 7 条的做法，见 DECISIONS D11），2 项 `test_formal_stop`、1 项 `test_gpu_allocator` 钉子，1 项模板未重新生成，1 项新测试名尚不存在（`test_results\rev12_full_run1.txt`）。
- 第二次全套（上述处理后）：**677 项 OK，跳过 12**（`test_results\rev12_full_run2.txt`）。
- W9 要求的六类测试：null 与 rev11 相同（`test_cpu_numerics_null_matches_rev11`：同一夹具上 rev11 与 rev12 的 manifest、shuffle、步记录、曝光、事件种类、`np.random.seed` 调用、运行记录键、import_report 键、白名单环境逐项相同；`..._null_reads_no_environment`：环境被读即失败的探针；`..._null_launcher_child_equals_rev11`：启动器子进程 argv、环境与启动记录同 rev11）；对象且一致时通过（`..._object_consistent_passes`、`..._forced_default_in_a_fresh_process`）；环境不一致拒绝（`..._env_mismatch_refused`，4 种情形，退出码 2，无任何写入）；未知键拒绝（`..._unknown_key_refused`）；能力不一致拒绝（`..._capability_mismatch_refused`，mock torch）；字段缺失拒绝（`..._missing_refused`）；另有启动器 2 项。
- 实测事实：本地 torch 2.8.0+cpu 在 `ATEN_CPU_CAPABILITY=default` 下报告 `NO AVX`，不是 `DEFAULT`；139 上 torch 2.11.0+cu128 报告 `DEFAULT`（sandbox_log #20）。rev12 按 W9 原文以 `DEFAULT` 为期望，因此在旧版 torch 上 `default` 会被拒绝（测试按实际报告分支断言）。

## 4. 服务器上对 rev12 的运行

无。rev12 只在本地测试；CL123 的 139 运行全部用 rev11 原样（`code_rev11/`）。
