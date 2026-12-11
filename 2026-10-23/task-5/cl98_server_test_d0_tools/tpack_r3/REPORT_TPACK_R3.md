# CL v0.98 T-pack 第三轮本地合并修订：交付报告

状态：**可审查的本地候选，只在本机做。** 这部分工作没有连接服务器。T2–T6 的任何服务器执行都未批准。交付后停。

依据：`APPROVAL_NOTE_CL_v0_98_Tpack_r3_local.md`（2875e012…）第 1–6 点。底稿 `tpack_r2`（清单 356a4576…，开工前和交付时都已核对）。

**旧交付不动：** `tpack\`、`tpack_r2\` 都保留。修订另存在 `tpack_r3\`，入口目录为 `rev7`。

## 1. 需要你知道的结论

**T6 判据的问题比措辞更实。** 绑定的 Lightning 源码里，调度器在末批 `on_train_batch_end` **之前**步进。所以每个 epoch 的第 8 行步日志已是步进后的状态。按 r2 的判据，`cmp-t6-milestone` 第一次跑就会误判失败。

**我要更正一处错误。** r2 的申请和报告说本地没撞到 `verbose` 问题，原因之一是本地 torch 2.8 还带这个参数。**这是错的。** 本机 2.8.0+cpu 同样没有 `verbose`，传了同样报 `TypeError`。真正的原因只有一个：本地测试从未调用 `configure_optimizers`。

**有一项没能按附言核实：`interval` 默认值。** 实现文件 `core/optimizer.py` 本机没有，也不在 CL92 绑定行里。只有未绑定的 `core/module.py` 文档串写了默认 epoch。判据因此不依赖这个默认值，改为逐行看实际 `last_epoch`：不是每 epoch 步进一次就会被查出。这是到服务器才有的实测行为，不是读到了默认值。

## 2. 六点的落实

| 点 | 落实 |
|---|---|
| 1. 方案 A | 新文件 `entry_lr_adapter.py`，配置值 `drop_verbose_keyword_v1`。只改 `autobot` 模块局部名称，只删 `verbose`，返回真实对象。上游文件和 torch 的类不改；其他参数错误原样抛出。测试和正式入口同一路由 |
| 2. 本地比对 | 真实 torch 2.8.0+cpu：参数转发、25 步学习率序列、每步完整状态、跨里程碑的保存和恢复，都与原生类相同。上游 `configure_optimizers` 原始字节：不适配报 `TypeError`，适配后与原生相同。**不代表服务器验证** |
| 3. T2 构造检查 | 真实 `configure_optimizers()`，核类型、绑定关系、参数归属和关键值，记入事件，远端再判。不步进，不改权重，对象丢弃 |
| 4. 单样本前反向 | 没有增加 |
| 5. T6 判据 | 见下表。里程碑 10、`gamma` 0.5 未动 |
| 6. 其余 | 10 次运行、9.75 GiB、其余已定值都不变 |

**T6 现在的预期（第 E epoch，从 1 数）：**

| 记录时点 | 含义 | `last_epoch` | 学习率 |
|---|---|---|---|
| 第 0–6 批的日志行 | 这一轮实际使用的学习率 | E−1 | E≤10 基准，E≥11 一半 |
| 第 7 批的日志行 | 已步进后的状态 | E | 第 E+1 epoch 的 |
| 第 E epoch 末的 checkpoint | 保存时调度器状态 | E | 第 E+1 epoch 的 |

源码依据在申请 v3 第 6 节。比对多读第 9、10 epoch 两个 checkpoint，只读。

## 3. 和附言不完全一样的两处

- **T2 检查放在预占之前。** 附言按「失败也可能留下 HELD」考虑。放在这里，这项检查本身失败不留预占、不留根（有测试）。T2 后面的步骤失败仍可能留下 HELD，所以这不是零残留。
- **改了一处测试替身。** `standins/pytorch_lightning` 原来在 epoch 结束钩子之后才步进，恢复时再补一步，与绑定源码不符。这正是 r2 判据和测试互相印证、却都错了的原因。现在改为末批钩子之前步进，恢复时不补。

## 4. 实际重跑的测试

| 范围 | 结果 | 文件 |
|---|---|---|
| rev7 全部 18 个单元测试文件（含新增 `test_lr_adapter`） | 573 项通过，跳过 6 项（都是 Windows 不能建链接或没有真实 `/proc`） | `test_results\rev7_unittest_full.txt` |
| 本地（runner、配置规则、短名、条目、比对、里程碑） | 103 项，0 失败 | `test_results\runner_tests.json` |
| 远端夹具（WSL；真实远端脚本和判定，替身入口和账本 socket） | 110 项，0 失败 | `test_results\remote_fixture_tests.json` |
| 变异：rev7 全部 | 179 条全部拦住，含新增 18 条 | `test_results\mutation_rev7_r3.json` |
| 变异：T-pack 本地 | 31 条全部拦住，对照组干净 | `test_results\mutation_tpack_local.json` |
| 变异：T-pack 远端 | 46 条全部拦住，对照组干净 | `test_results\mutation_tpack_remote.json` |

过程中有过失败，都已处理后重跑：1 条静态测试过时（已改）；4 条变异没拦住，其中 2 条是模式串过时，2 条是真实测试缺口（只错 `lr_schedulers` 状态、事件文件里没有检查记录），已补测试。

**没有重跑：** `route_mutation`（`mutation_route.py`）和 3 个 `wsl_*` 脚本。其中 `wsl_launcher_check` 和 `wsl_env_issue_check` 走到的 `train_entry.py` 这轮有改动，改动没有碰启动器和环境判定，但这是推断，不是重跑的结果。

**最后一处改动：** 全部变异跑完后，修了 `tpack_compare.py` 文档串里的一处笔误，只动注释。之后重跑了本地测试、远端夹具和 `tpack_compare` 相关的 rev7 测试，变异没有再跑。

**变异跑全量的原因：** 我本来只想跑新增项，筛选参数写错，空参数让它跑了全部 179 条。结果更完整，但不是计划之内。

## 5. 没有覆盖的

- **最大的缺口仍在：** 真实 Lightning 的调度和保存顺序只读过源码，没有运行过。替身的顺序是我按源码写的，所以替身通过不是证据。T6 不符就停并查因，也可能是我读错了。
- **适配器只在 torch 2.8 上比对过。** 服务器是 2.11，文件不同。不能据此宣称跨版本训练等价。
- **`interval` 默认值和 `core/optimizer.py`：** 见第 1 节。
- **末批实际用的学习率不在任何日志行里。** 只能由前一行推出。
- **恢复时 Lightning 的 `restarting` 分支** 没有细读，由 T5、T6 实测。
- **真实 `AutoBotEgo` 在 T2 上构造：** 本地只跑过上游 `configure_optimizers` 方法本身，没有构造完整的真实模型。
- **D0 新守护进程是否还活着** 未读，预检会看。
- **14,400 s 和 GPU 显存是否够用** 未知。

SHA：`FINAL_SHA_TPACK_R3.txt`。清单：`DELIVERY_MANIFEST_TPACK_R3.sha256`。
