# CL v0.98 T2–T6 执行申请 v2（草稿，未批准）

状态：DRAFT。本文件不批准任何服务器操作。取代 `tpack\T2_T6_EXECUTION_REQUEST_DRAFT.md`（ca95c9b5…，保留）。依据：`APPROVAL_NOTE_CL_v0_98_D0R3_exec_Tpack_rev.md`（e297b6a3…）。

批准行：`批准 CL v0.98：T2–T6 服务器执行`。一次批准整组，一次 SSH，第一个不符合预期的步骤就整组停。绑定见 `FINAL_SHA_TPACK_R2.txt`。

D0 已完成（`d0_rev3\D0_EXECUTION_REPORT_CL_v0_98.md`）。新守护进程在 SSH 结束后是否还活着未读；预检读不到 `status` 就停，不写任何东西。

## 1. 需要你先裁定：T4 现在几乎必然失败

**服务器 torch 2.11 的 `MultiStepLR` 没有 `verbose` 参数，上游 `autobot.py` 第 388–389 行却传了 `verbose=True`。**

- **证据：** 已取回的服务器 `torch/optim/lr_scheduler.py`（`e5618b99…`，与 CL92 相同）第 709 行起，`__init__` 只有 `optimizer, milestones, gamma, last_epoch`，全文件没有 `verbose`，也没有 `**kwargs`。上游 `autobot.py`（`ab3e1f1e…`）第 388–389 行是 `MultiStepLR(optimizer, milestones=..., gamma=0.5, verbose=True)`。
- **后果：** `configure_optimizers` 在 `fit` 时才调用。T2、T3 不进 `fit`，能跑完；`t4-a` 会报 `TypeError`，返回 1，整组停，这次预占转为 HELD。本地没撞到，是因为本地测试只构造模型，不调用这个方法，且本地 torch 是 2.8。
- **这不是新问题：** `CONFIG_DECISIONS_PENDING` #23 和入口偏离 #10 早就列为待核，`multistep_lr_adapter` 只接受 `none`，适配方式留待裁定。现在有服务器字节，可以定了。
- **这次没有改：** 附言范围不含它，这属于对训练代码的行为偏离。

**选项：**

| 选项 | 做法 | 代价 |
|---|---|---|
| A（建议） | 入口在路由内替换 `autobot` 模块里的 `MultiStepLR` 名字，只丢弃 `verbose`，其余参数原样传给 torch 的类；`multistep_lr_adapter` 增加一个取值并登记。上游文件不改 | 又一项偏离；要改 `entry_config`、`train_entry`，重算 SHA |
| B | 现在就跑，只取 T2、T3 的证据 | T4 预期失败，留一条 1 GiB 的 HELD；T4–T6 要另走一轮 |
| C | 只批准 T2、T3（工具改为停在 T3） | 没有 HELD；T4–T6 仍要先定适配 |

`verbose` 只控制打印，选项 A 不改变调度计算；这是读源码得出的，T6 的里程碑核对会实测。

**建议选 A，再批整组。** 否则最想要的前反向和恢复证据拿不到。

## 2. 这轮改了什么

| 项 | 改动 |
|---|---|
| `float32_matmul_precision` | 改为 `highest`。这是先建立全精度测试基线，不是证明它最适合正式训练 |
| 上游差异登记 | 绑定的上游 `train.py` 第 4 行是 `medium`，与本次不同。没有下载、没有新读服务器，也不覆盖本次取值 |
| `CUBLAS_WORKSPACE_CONFIG=:4096:8` | 只在 GPU 运行，由启动器在解释器启动前设置或核验，已设为别的值就停。它不保证整个训练确定性 |
| T5 配置变更负例 | 从服务器删除，不再留 HELD。改由本地 `test_config_change_on_resume_refused_and_held` 覆盖：用真实拒绝代码、真实账本语义，只有第三方包是替身 |
| 运行表 | 10 次，9.75 GiB（10,468,982,784 B），逐项核算见下 |
| CPU `devices` | 不再看字符串是否出现：预检解析两份 `cpu.py` 的函数结构，要求解析器有「非 int 或 ≤0 就抛错」的判断并返回参数，且 `parse_devices` 直接调用它。形状不符就在 T2 前停。**真实文件仍未读过** |
| 8 个样本 | T3 登记实际顺序和这 8 个键，行数须等于 38,063 |
| 里程碑 | `t6-whole` 后新增核对：看实际步数、学习率和调度器状态，不看 epoch 标签 |
| `base_dataset` | 本地静态比对，见第 5 节 |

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

写域 `P/runtime/task_CL98_tpack`（须不存在）。代码和配置在 `P/code/task_CL98_entry_rev6_tpack`。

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

**里程碑判据：** 每 epoch 8 步，`global_step` 连续，第 e epoch 的 `last_epoch` 是 e−1，学习率在第 1–10 epoch 不变、第 11–12 epoch 恰为一半。不符就停并查因，不预设哪边错。

**上限：** SSH 14,400 s，每次运行 3,600 s，每次比对 1,800 s。都只是上限。

## 7. 随申请披露

- **`CUBLAS_WORKSPACE_CONFIG`：** 依据你核到的 cuBLAS 12.8 文档。写错未必报错，这不是验证。
- **`cpu.py` 结构规则来自记忆：** 夹具里的文本也是按记忆写的。真实文件若写法不同（即使行为相同）也会停，这是有意的保守。
- **未验证真实环境：** 真实 Lightning、H5、GPU、前反向都要到这里才第一次见。
- **GPU 与他人共用：** 最近读数其他账号占用约 13.9 GiB。显存不足就报错停。
- **哈希代价：** 约 26 GB 的 `0.h5`，共 9 次，耗时未测。
- **失败时：** 入口按规则 hold 或留待人处理。工具不结算、不清理、不发信号。
- **不与其他服务器操作并行。**
