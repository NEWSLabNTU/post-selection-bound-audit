# CL v0.98 第一段交付报告：T0＋T1（只本地）

状态：**可审查的本地候选。** 没有连接服务器，没有登记 SSH 尝试，没有部署，没有停服。T0、T1、D0 都没有批准执行。D0 部分还没有做，等审完这一段。旧交付未动：rev2、CL97、CL92 只读。

## 1. 依据（开工前核对，全部相符）

| 文件 | SHA-256 |
|---|---|
| `APPROVAL_NOTE_CL_v0_98.md` | 366c7006a36c2bf2b4271a9b62e0c7c54a74811e69ecfaae3e5cf09049df4073 |
| `RULINGS_2026-10-31_1811_cl98_scope.md` | 3479f038e4f3b2f734f839830e75afe9da782d54c22771daad6ede8a8eea6868 |
| `PROMPT_CL_v0_98_server_test_d0_tools_local.md` | e08c56bac50cd02c570fc64a817350e2b3a0257d4a22975cce6a0448dca658fd |
| rev2 清单（68 项相符） | a1c7d508e5a6f89abf0a2f71f48ceb2eaa8d42d81d4438b5de72f37b209a4b54 |

提示 A3 的 12 行回执已对照 `TRAINING_SET_FREEZE_v5_DRAFT.md`（2ce0f916…）核过：路径和 SHA 都在对应批次的同一行。runner 每次运行都会重核。

## 2. 你要求核对的白名单：可以设置

**结论：rev2 的启动器和白名单都能设置 `CUDA_VISIBLE_DEVICES` 为空字符串、`PYTHONHASHSEED=20261006`，不需要改代码。**

| 环节 | 位置 | 结果 |
|---|---|---|
| 入口白名单 | `entry_determinism.py` 第 13–18 行 | 两个名字都在内 |
| 配置校验 | `required_process_env` 用 `_strmap` | 只要求值是字符串，空字符串合法 |
| 启动器 | `entry_launcher.py` `apply_env` | 未设置就设上；已设为相同值就核对；已设为其他值就拒绝（退出 8） |
| 入口比对 | `check_required_env`、`check_startup` | 用 `environ.get(name) != value` 比较，空字符串不会被当作未设置（未设置会被拒绝） |
| 实测 | Windows 真实进程；WSL 端到端 | 入口首行读到 `{'state': 'set', 'value': ''}` 和 `20261006`；启动器记录 `action: set`；预设 `CUDA_VISIBLE_DEVICES=0` 时退出 8 |

**两点边界：**
- 启动器本身不查白名单，任何名字都能设；白名单在入口的 `check_required_env` 里判。这两个名字不受影响。
- 服务器的 SSH 会话是否已预设这两个变量，CL92 没有记录（它的 `env` 行只有解释器信息）。工具在 T0 读取；若已设为其他值，停在配置规则，不运行 T1。

## 3. A1：`--stop-after imports` 的最小配置路径

入口只改两个文件（`DIFF_rev2_to_rev3.diff`，65 行改动），其余源文件与 rev2 字节相同：

- `entry_config.py` 新增 `resolve_imports_only` 和 `IMPORTS_ONLY_FIELDS`（10 个字段）。
- `train_entry.py` 的 `main`：`--mode segment --stop-after imports` 走新路径，且不构造账本 backend（传 `None`；`run_inner` 在用到它之前就返回）。其他情况都走原来的完整校验。

**不变：** 同一启动器、同一导入报告、同一批准表、同样的完整性硬拒绝。

**按附言第 2 点改的措辞：** T1 的 `notice` 和文件头不再写「没有写入」，改为入口未写未预占、`.pth` 和第三方导入可能有副作用。

**我作的决定（请审）：**
1. **最小路径拒绝 `accelerator=gpu`。** rev2 的 T1 允许 gpu，并会读运行时 API。附言定本次为 cpu，所以这里直接拒绝，避免配置写错时初始化 CUDA。以后若要 gpu 版 T1，需要另改。
2. **`run_phase` 仍是必填项，formal 拒绝。** T1 不读它，但这是现有的安全边界，不应绕开。
3. **`--mode test` 不走新路径。** 它继续走完整校验，rev2 的测试含义不变。
4. **其他字段完全不读。** 含非法值也不报错，因为这条路径只保证它用到的字段。

**提示要求的四个反例都有测试：** T1 缺训练字段照常运行；T2 缺训练字段仍被拒；T1 完整性错误仍被拒；T1 不碰账本接口。

## 4. T0＋T1 工具

**单元：** 一次申请、一次 SSH，内部设停止点，未拆分。理由：拆开只会多几次 SSH，而部署、读取和生成配置之间没有需要人工判断的环节；任何不符都会在下一步之前自动停。

**复用：** `runner_common_cl98.py` 按片段复制自 CL97 runner；`remote_t0t1.py` 的读取函数复制自 CL97 库（同一套读取规则：逐级 lstat、拒绝链接、四态、有界）。差异见 `DIFF_from_cl97.diff`。提示写的是 CL92 fix4 的读取函数，我用的是更新的 CL97 版本，规则相同，这一点请知悉。

**部署文件：** 由 AST 算出的导入闭包，共 11 个，不含迁移、结算和比对工具：

| 文件 | SHA-256 |
|---|---|
| `entry_budget.py` | 54f8e14aa1e5c7351a5028882a961351ca66ecddae17c3916f1804de0e58fadf |
| `entry_checkpoint.py` | 6bf8061fcef62ae749fa6b2b8326a9aaae5de8e833fe38f88b54539aef3695bd |
| `entry_config.py` | 3378f811878717fc4aa0c9c92c02c8568df2b83aaa8932db21745deaabbffe18 |
| `entry_determinism.py` | 62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e |
| `entry_env.py` | 7abc809d00bb3bca123a38f85696246b42fb40c4a37e324e521e1796749c4573 |
| `entry_launcher.py` | efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884 |
| `entry_ledger.py` | c52d73498ae8632552ec1a6e306e6ea729d85c44f4f29df5fff8a03e81d6c699 |
| `entry_samples.py` | 24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452 |
| `entry_verification.py` | 69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be |
| `lineage_check.py` | 71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66 |
| `train_entry.py` | 9d4addc90b6a41c60a254266ee17285412940c29c9fe091a7302befa4264f932 |

`entry_ledger.py` 在内是因为 `entry_budget.py` 要导入它；T1 不调用其中任何账本接口。

**路径、上限和写域：** 集中在 `READ_WRITE_LIST_T0T1.md`。**生成规则和需批准的值：** 集中在 `T0T1_EXECUTION_REQUEST_DRAFT.md`。

## 5. 测试结果

| 范围 | 结果 |
|---|---|
| rev3 全量回归（Windows） | 505 项通过，跳过 4 项（rev2 为 470 项通过、跳过 4 项；新增 35 项）。`rev3\evidence\local_test_output.txt` |
| T0＋T1 夹具（WSL，私有 tmpfs 和 PID 命名空间） | 79 项，0 失败。`test_results\remote_fixture_tests.json` |
| runner（桩 SSH） | 36 项，0 失败。`test_results\runner_tests.json` |
| 新增变异 | 52 条全部拦住（对照组干净）。A1 12 条：`mutation_a1.json`；工具 40 条：`mutation_t0t1.json` 38 条 + `mutation_t0t1_real_rerun.json` 补 2 条 |
| rev3 原变异里涉及 T1 的 4 条 | 全部拦住。`rev3\evidence\mutation_check_t1_labels.json`。**rev2 的其余 157 条没有重跑**：这两个文件之外的代码字节未变 |
| 真实本地列示空跑 | 退出 5，无 attempt 目录，stdin SHA 相符 |

**端到端夹具用的是真实 rev3 启动器和入口、真实 `base_dataset.py`（c190bd89…），解释器是 venv 形式，第三方包是假的。** 覆盖了 T1 返回 0、返回 9、导入异常、完整性拒绝（T0 和 T1 之间文件被改）、等待上限（进程不被干预）。

**测试过程中的问题（如实记录）：**
- 第一轮变异漏了 5 条，其中生成规则和回执判定缺少直接测试，已补。
- 补测试时我引入一个语法错误，导致夹具整体跑挂，而旧变异脚本把「测试崩溃」也算成「拦住」，一度显示 40/40。发现后修复，并改为对照组不干净时一律不算拦住。上表是修复后的结果。

## 6. 需要你知道的发现

1. **第 9–20 批回执可能提取不到文件 SHA。** 本地较早的 COMMITTED 回执（0007，v0.72 驱动）只有 `product_checks.sizes`，没有 `0.h5` 和 `provenance.jsonl` 的 SHA；`commit` 步骤只有整目录的 `manifest_sha256`。v4 驱动（`run-1793170699…`）的回执本地没有副本，我没能确认。冻结记录草稿写「在服务器回执」，这一点**未经证实**。工具会逐批报 `found` / `conflict` / `not_found`，不补查。若全部 `not_found`，第 9–20 批的这两个 SHA 需要另外的来源，这会影响首训清单第 1 项，需要你到时裁定。
2. **「没有初始化 CUDA」的证据有限。** 工具只能证明入口自己没有调用运行时 API；第三方包在导入时的行为看不到。
3. **T1 只有一次。** 返回 9 后若要带批准条目再做，部署目录和 attempt 都已存在，需要另批和新版工具。这符合「不强加第二次 T1」，但下一步不是零成本。
4. **过等待上限时进程留在服务器上。** 没有 kill 权限，它可能继续运行，需要你决定。

## 7. 未复现项

- 没有连接服务器。真实 torch、Lightning、metadrive、scenarionet 的导入行为，以及 `.pth` 的实际效果，都没有复现；T1 在服务器上返回什么，我不作预测。
- 夹具的第三方包是假的，WSL 解释器是 3.10，与服务器主次版本相同，但不是同一构建。
- 服务器路径是否存在、权限是否允许，只有 CL92 的旧读数。
- SSH 超时和 255 用桩验证，没有真实断连。
