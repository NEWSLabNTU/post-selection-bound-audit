# CL v0.98 T2–T6 执行申请 v3（草稿，未批准）

状态：DRAFT。本文件不批准任何服务器操作。取代 `tpack_r2\T2_T6_EXECUTION_REQUEST_v2_DRAFT.md`（342a9ff4…，保留）。依据：`APPROVAL_NOTE_CL_v0_98_Tpack_r3_local.md`（2875e012…）。

批准行：`批准 CL v0.98：T2–T6 服务器执行`。一次批准整组，一次 SSH，第一个不符合预期的步骤就整组停。绑定见 `FINAL_SHA_TPACK_R3.txt`。

D0 按「迁移已完成、当前存活待下一次既定预检确认」对待（`d0_rev3\D0_EXECUTION_REPORT_CL_v0_98.md`）。预检读不到 `status` 就停，不写任何东西。

## 1. `MultiStepLR` 不兼容：已按方案 A 处理

**问题：** 服务器 torch 2.11 的 `MultiStepLR` 没有 `verbose` 参数（`lr_scheduler.py` `e5618b99…` 第 709 行起），上游 `autobot.py`（`ab3e1f1e…`）第 388–389 行传了 `verbose=True`。

**实现：** 新文件 `entry_lr_adapter.py`，配置值 `multistep_lr_adapter=drop_verbose_keyword_v1`。只替换 `autobot` 模块里的 `MultiStepLR` 名字，只删除 `verbose` 关键字，其余参数原样交给真实类，返回真实调度器对象。上游文件和 torch 的类都不改；`milestones`、`gamma`、`last_epoch`、状态保存和恢复都走真实类。测试和正式入口走同一条路由，文件 SHA 由 `entry_code_sha256` 绑定。

**更正：** v2 第 1 节说本地没撞到的原因之一是本地 torch 2.8，v2 的报告还说 2.8「还带这个参数」。**这是错的。** 本机 2.8.0+cpu 同样没有 `verbose`，传了同样报 `TypeError`。真正的原因只有一个：本地测试从未调用 `configure_optimizers`。

**本地比对（真实 torch 2.8.0+cpu，没有安装或下载）：** 适配器收到 `verbose=True`，与同版本原生类不传 `verbose` 相比，参数转发、25 步学习率序列、每步完整状态、跨里程碑的保存和恢复都相同。上游 `configure_optimizers` 的原始字节：不装适配器时报 `TypeError`，装上后与原生结果相同。

**边界：** 这是 2.8 上的本地结果，不代表服务器验证，也不能据此宣称跨版本训练等价。本方案只解决接口不兼容，不构成正式训练批准。

## 2. 这轮改了什么

| 项 | 改动 |
|---|---|
| 适配器 | 第 1 节 |
| T2 | 增加一次真实 `model.configure_optimizers()` 构造检查，见下 |
| T6 判据 | 区分「这一轮实际使用的学习率」和「保存时调度器状态」，见第 6 节 |
| `t6` 里程碑比对 | 多读 `t6-whole` 第 9、10 epoch 的两个 checkpoint 和谱系，只读，CPU |
| 不变 | CPU 单样本前向／反向不加；其余测试值、10 次运行、9.75 GiB 都不变 |

**T2 构造检查：**

- **核什么：** 优化器确是 `torch.optim.Adam`，调度器确是真实 `MultiStepLR` 类（子类不算），调度器绑在这个优化器上，优化器持有的正是模型全部参数。
- **记什么：** `lr`、`eps` 等全部组参数，`milestones`、`gamma`、`last_epoch`、`base_lrs`，优化器状态条目数。写入 `run_events.jsonl`，远端再判一次，也进裁定表。
- **不做：** 不调用 `optimizer.step`、`scheduler.step`，不做前向或反向，不改权重。调度器构造函数自带一次初始化步进（`_initial_step`，服务器文件第 176–180 行），这是 torch 自己的行为，所以构造后 `last_epoch=0`。
- **对象不复用：** 检查完就丢弃，进程随 T2 结束。T4 由 Lightning 自己初始化。

**与附言的一处差异，请留意：** 附言按「T2 有预占，失败也可能留下 HELD」考虑。我把这次检查放在预占**之前**，和其他运行建模型的位置相同，所以**这项检查本身失败不留预占、不留根**（有测试）。这不等于 T2 零残留：检查之后的步骤失败，仍可能留下 HELD。

## 3. 已定的值

**测试配置（不自动成为正式训练配置）：** `strategy=auto`、`train_shuffle=false`、`drop_last=false`、`load_num_workers=0`、`precision=32-true`、`profiler=none`、`train_batch_size=1`、`accumulate_grad_batches=1`、`lr_scale_with_batch=false`、`logger=none`、`fixed_overhead_bytes=0`、`seed=20261006`、`float32_matmul_precision=highest`、`run_phase=server_test`。

**例外表：** 5 条精确条目（`6660749d…`）。T2 开头用同一张表重新检查，5 条全部匹配且没有新问题才继续，不另加 T1。历史 T1 rc 9 不改。

**测试子集：** 已验收批次 0007，集成测试用 8 个确定性样本。绑定内容如下：

| 项 | 值 |
|---|---|
| `0.h5` | `5d446292…`，每次读数据的运行都实算 |
| `file_list.pkl` | 18,901,288 B；SHA 在预检首读时记录，之后由入口核字节 |
| 验收依据 | `gate_report.json` `c5b66c3f…`，账本状态 COMMITTED |
| 选择规则 | 数据集顺序（种子决定）的索引 0–7 |
| 实际键和顺序 | T3 登记并取回 |

38,063 个键和格式检查只是辅助证据。8 个样本不证明全训练集覆盖。

## 4. 运行表和预占

写域 `P/runtime/task_CL98_tpack`（须不存在）。代码和配置在 `P/code/task_CL98_entry_rev7_tpack`。

| 运行身份 | 步 | 设备 | 流程 | 预占（MiB） |
|---|---|---|---|---:|
| `t2-trainer` | T2 | cpu，`devices=1` | `--stop-after trainer` | 640 |
| `t3-data` | T3 | cpu，`devices=1` | `--stop-after data` | 640 |
| `t4-a` | T4 | gpu，`devices=[0]` | 4 epoch | 1,024 |
| `t4-b` | T4 | gpu | 4 epoch，独立第二次 | 1,024 |
| `t5-part` | T5 | gpu | 2 epoch | 1,024 |
| `t5-rest` | T5 | gpu | 从 `t5-part` 第 2 epoch 恢复到 4 | 1,024 |
| `t5-branch` | T5 | gpu | 从 `t4-b` 第 2 epoch 新分支到 4 | 1,024 |
| `t6-whole` | T6 | gpu | 12 epoch | 1,536 |
| `t6-from-9` | T6 | gpu | 从第 9 epoch 恢复到 12 | 1,024 |
| `t6-from-10` | T6 | gpu | 从第 10 epoch 恢复到 12 | 1,024 |
| **合计** | | | | **9,984（9.75 GiB）** |

上限 16 GiB。入口启动时连同阶段已有计费再算一次。每次运行相同的分项：单次保存硬限 128 MiB，日志 64 MiB，恢复副本 128 MiB，失败留存 64 MiB，核验记录 16 MiB。**这些是受约束的额度，不是写入许可；数字是估算**（模型 6,026,776 B，checkpoint 约 18 MB 以上，未实测）。

**T5 拒绝反例（不预占，不留根）：** 错 SHA、错运行身份、未登记文件。

## 5. `base_dataset` 静态比对

`base_dataset_read_compare.py`，结果 `BASE_DATASET_READ_COMPARE.json`。比较 `c190bd89…`（训练读）和 `8eb457b6…`（写 H5 时用）。

- **读路径完全相同：** `__init__`、`load_data`、`get_data_list`、`__len__`、`_get_file`、`__getitem__`、`close_files`、`collate_fn`，语法树逐个相同；模块导入相同。
- **全文差异：** 只有 36 行，都带 `CL61-PROVENANCE` 标记；去掉这些行，字节与原生文件完全相同。
- **差异所在：** `process_data_chunk`、`process`、`get_agent_data`，加文件末尾的辅助函数。这些只在写 H5 时走到，缓存读取不经过。
- **判断：** 差异不涉及读出的字段、顺序、过滤或值，所以**不向 T3 增加专门核对**，T3 既有的真实读取和成员核对保留。

**这只证明这几段代码相同，** 不证明实际 H5、provenance 和训练张量全部等价，也不能用 0001 的验收替代 0007。

## 6. 顺序和判据

预检（不写）→ 部署 → T2 → T3 → T4 两次 → 比对 → T5 主干 → 3 个拒绝反例 → 恢复 → 比对 → 新分支 → 比对 → T6 → 里程碑核对 → 恢复 → 比对 → 恢复 → 比对。

| 结果 | 退出码 | 含义 |
|---|---|---|
| 每一步符合预期 | 0 | 这些测试在此绑定下看到的结果，不是训练放行 |
| 某次运行返回 9 | 9 | 新的环境观察，整份报告带回裁定 |
| 预检、部署或冻结文件处停 | 6 | 没有运行开始 |
| 运行或比对不符合预期 | 7 | 整组停 |
| SSH 结果不明 | 1 | 不重连 |

**里程碑判据（第 E epoch，从 1 数；每 epoch 8 步）：** 不再统一写「第 e epoch 的 `last_epoch=e−1`」。

| 记录时点 | 含义 | `last_epoch` | 学习率 |
|---|---|---|---|
| 第 0–6 批的步日志行 | **这一轮实际使用的学习率** | E−1 | E≤10 为基准，E≥11 为一半 |
| 第 7 批（末批）的步日志行 | 已步进后的状态，不是这一批用的 | E | 第 E+1 epoch 的学习率 |
| 第 E epoch 末的 checkpoint | **保存时调度器状态** | E | 第 E+1 epoch 的学习率 |

所以第 10 epoch：前 7 行是基准学习率、`last_epoch=9`；末行和 `epoch=010` 的 checkpoint 已是一半、`last_epoch=10`；第 11 epoch 从一半开始。里程碑 10、`gamma` 0.5 都没有动。此外 `global_step` 须连续，批次须按序。checkpoint 只核第 9、10 两个，分别在变化两侧，`cl89_meta` 和 `lr_schedulers` 都要对。不符就停并查因，不预设哪边错。

**依据（绑定的 2.6.6 源码，与 CL92 同 SHA）：**

- `training_epoch_loop.py`（`a423e932…`）第 360–362 行步进调度器，第 375 行才调用 `on_train_batch_end`，步日志就在这里写。
- `fit_loop.py`（`abdd453b…`）第 482–484 行调用 `on_train_epoch_end`，checkpoint 在这里保存，晚于上面的步进。第 488–491 行的第二次调用传 `update_plateau_schedulers=True`，`training_epoch_loop.py` 第 479 行的异或判断会跳过非 plateau 调度器，所以不会再步进一次。
- 入口原有的 epoch 开始核对（`last_epoch` 等于已完成 epoch 数）与此一致，未改。

**r2 判据的问题不只是措辞：** 按上述顺序，每个 epoch 的末行都不符合 r2 判据，`cmp-t6-milestone` 第一次跑就会误判失败。

**两点没有核实到底：**

- **`interval` 默认值：** 实现文件 `pytorch_lightning/core/optimizer.py` 本机没有，也不在 CL92 的绑定行里。本机只有 `core/module.py`（`ba5461af…`，也无 CL92 行）的文档串写 `default "epoch"`。所以判据不依赖这个默认值：上游返回的是不带字典的 `[optimizer], [scheduler]`，若实际不是每 epoch 步进一次，逐行的 `last_epoch` 就会对不上。**这是实测行为，不是读到了默认值。** 为此不增加服务器读取。
- **末批实际用的学习率不在任何一行里：** 只能由前一行推出，两者之间源码上没有调度器步进。

**上限：** SSH 14,400 s，每次运行 3,600 s，每次比对 1,800 s。都只是上限。

## 7. 随申请披露

- **`CUBLAS_WORKSPACE_CONFIG`：** 依据你核到的 cuBLAS 12.8 文档。写错未必报错，这不是验证。
- **`cpu.py` 结构规则来自记忆：** 夹具里的文本也是按记忆写的。真实文件若写法不同（即使行为相同）也会停，这是有意的保守。
- **未验证真实环境：** 真实 Lightning、H5、GPU、前反向都要到这里才第一次见。
- **T2 的真实建模：** 真实 `AutoBotEgo` 的构造从 T3 提前到 T2，CPU 上构造一次。
- **适配器在服务器上第一次跑：** 本地比对用的是 2.8，2.11 的表现要看 T2 和 T6。
- **GPU 与他人共用：** 最近读数其他账号占用约 13.9 GiB。显存不足就报错停。
- **哈希代价：** 约 26 GB 的 `0.h5`，共 9 次，耗时未测。
- **失败时：** 入口按规则 hold 或留待人处理。工具不结算、不清理、不发信号。
- **不与其他服务器操作并行。**
