# CL v0.98 T2–T6 执行申请（草稿，未批准）

状态：DRAFT。本文件不批准任何服务器操作。**前提是 D0 已完成：** 账本里没有 `autobot_training` 阶段时，工具在预检就停，不写任何东西。

批准行：`批准 CL v0.98：T2–T6 服务器执行`。一次批准整组，一次 SSH，组内按顺序，前一步不符合预期就整组停。绑定见 `FINAL_SHA_TPACK.txt`。

## 1. 需要你先看的三点

1. **CPU 的 `devices` 只能确定到一半。** 已读到的 `accelerator_connector.py` 第 319–328、363–366 行说明：`[]`、`0`、`"0"` 被拒绝，`"auto"` 走 `auto_device_count()`，其余交给 `accelerator_cls.parse_devices`。真正的解析函数在 `pytorch_lightning/accelerators/cpu.py` 和 `lightning_fabric/accelerators/cpu.py`，这两份**本地没有，也从未读过**。Lightning wheel 当时下载失败（`DOWNLOAD_LOG.txt`，代理 403），这次也没有再试。
   - **提议：** CPU 写整数 `1`，不用 GPU 的列表。凭记忆，Lightning 2.x 的 CPU 解析只接受正整数或数字字符串，列表会报错。这只是记忆，不是已读源码。
   - **怎么不靠试错：** 预检先把这两份文件当文本读回（不 import），文本不符合预期就在 T2 之前停，什么都不写。这增加了两项读取，需要你批准。
   - 入口已改：CPU 只接受整数 1，GPU 仍只接受一元素列表，两种写法互不通用。
2. **样本键本地拿不到完整清单。** 本地只有 `file_list.pkl` 的头尾各 64 KiB，所以冻结清单只能在服务器上生成：预检读 `file_list.pkl`（18,901,288 B），只取键，不构建任何值。判据是键数等于登记的 38,063、每个键符合本批形式。**这份清单来自文件自身，所以键集合的一致性不是独立证明**；独立的部分是入口之后对 `0.h5` 和 `file_list.pkl` 字节的 SHA 核对，以及键数与登记值相符。
3. **T5 会留下一条 HELD。** 「配置变更被拒绝」只能在预占之后发生，所以 `t5-config-change` 预期退出 4，并留下一条 HELD，占 640 MiB。工具不处置它，要你之后决定。不想留的话，可以去掉这一条，T5 就少一个反例。

## 2. 已定的测试值（直接采用）

`strategy=auto`、`train_shuffle=false`、`drop_last=false`、`load_num_workers=0`、`precision=32-true`、`profiler=none`、`train_batch_size=1`、`accumulate_grad_batches=1`、`lr_scale_with_batch=false`、`logger=none`、`fixed_overhead_bytes=0`、`seed=20261006`、`run_phase=server_test`。这些是测试配置，不自动成为正式训练配置。

例外表：`APPROVED_ENVIRONMENT_EXCEPTIONS.json`，5 条。每次运行都重新检查；T2 开头匹配且没有新问题才继续，不另加一次 T1。

## 3. 提议的值（请审）

### 测试批次

| 项 | 值 | 依据 |
|---|---|---|
| 批次 | `train-s02-batch-0007` | COMMITTED，token、`0.h5`、provenance、tree_state 都已登记，补证 CONSISTENT，S∖H = 0、H∖S = 0。不用 0001，不用任何 dev |
| 根 | `P/data/h5/train-s02-batch-0007-autobot-full` | CL92 L80 |
| `0.h5` | `5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd`，26,045,494,934 B | `gate_report.json`，每次读数据的运行都实算 |
| \|H\| | 38,063 | `gate_report.json`：`targets_actual` |
| 验收依据 | `gate_report.json` `c5b66c3f…`（checker PASS） | 本地取回副本，运行时核服务器字节 |
| 训练样本 | 数据集索引 0–7，共 8 个（`segment_indices.json`） | 提议。实际是哪 8 个键，由 T3 的有序清单和 T4 的曝光记录登记 |
| 布局 | `cache_path=P/data`，`train_data_path=data/train-s02-batch-0007-autobot-full/h5` | 入口核 `file_list.pkl` 落在绑定目录 |

为什么选 0007 而不是 0006：两批都满足条件，0007 更小，读和哈希更快。

**只说明这个子集，不代表完整训练集冻结。** 入口会加载全批键，只训练这 8 个。

### 运行身份、写域和预占

写域 `P/runtime/task_CL98_tpack`（须不存在，排他创建）。每次运行一个新根：`写域/<运行身份>`。代码和配置在 `P/code/task_CL98_entry_rev5_tpack`，都在输出根外。

| 运行身份 | 步 | 设备 | 流程 | 预占 |
|---|---|---|---|---|
| `t2-trainer` | T2 | cpu，`devices=1` | `--stop-after trainer` | 640 MiB |
| `t3-data` | T3 | cpu，`devices=1` | `--stop-after data` | 640 MiB |
| `t4-a`、`t4-b` | T4 | gpu，`devices=[0]` | 4 epoch，两次独立 | 各 1 GiB |
| `t5-part` | T5 | gpu | 2 epoch | 1 GiB |
| `t5-rest` | T5 | gpu | 从 `t5-part` 第 2 epoch 恢复到 4 | 1 GiB |
| `t5-branch` | T5 | gpu | 从 `t4-b` 第 2 epoch 新分支到 4 | 1 GiB |
| `t5-config-change` | T5 | gpu | 恢复时改配置，预期退出 4 | 640 MiB |
| `t6-whole` | T6 | gpu | 12 epoch，越过里程碑 10 | 1.5 GiB |
| `t6-from-9`、`t6-from-10` | T6 | gpu | 从第 9、10 epoch 恢复到 12 | 各 1 GiB |

**合计 10.375 GiB（11,140,071,424 B），上限 16 GiB。** 入口启动时还会连同阶段已有计费再算一次。

每次运行相同的分项：单次保存硬限 128 MiB，日志 64 MiB，恢复副本 128 MiB，失败留存 64 MiB，核验记录 16 MiB。

**这些是估算，不是实测：** 真实模型 1,506,694 个参数，6,026,776 B，用真实 yaml 在本地构造得到。checkpoint 估计约 18 MB 以上（参数加 Adam 状态）。T4 会登记实测大小，只作后续参考。

### 恢复切点和里程碑

| 项 | 值 | 依据 |
|---|---|---|
| 短段 | 4 epoch，每 epoch 8 步 | 提议 |
| T5 切点 | 第 2 epoch | 提议 |
| T6 里程碑 | 第 10 epoch | 绑定的 `autobot.yaml`：`learning_rate_sched: [10, 20, 30, 40, 50]`，不改 |
| T6 切点 | 第 9、10 epoch | 计划：里程碑前一 epoch 和所在 epoch |
| T5 拒绝反例 | 错 SHA、错运行身份、未登记文件、配置变更 | 计划 T5 |

### 设备和环境

| 项 | CPU（T2、T3） | GPU（T4–T6） |
|---|---|---|
| `accelerator` | `cpu` | `gpu` |
| `devices` | `1` | `[0]`（服务器只有 GPU 0） |
| `PYTHONHASHSEED` | `20261006` | `20261006` |
| `CUDA_VISIBLE_DEVICES` | `""` | `0` |
| `CUBLAS_WORKSPACE_CONFIG` | 不设 | `:4096:8` |

`float32_matmul_precision=medium`（上游值；严格确定性不靠这个字段）。`CUBLAS_WORKSPACE_CONFIG` 凭 PyTorch 确定性文档的记忆提出，这个值没有本地来源，若实际不需要也不影响结果。

### 上限

SSH 14,400 s，每次运行 3,600 s，每次比对 1,800 s。`file_list.pkl` 读取 64 MiB，运行记录每个 8 MiB，运行输出每个 8 MiB。都是提议，只是上限。

## 4. 顺序和判据

预检（不写）→ 部署 → T2 → T3 → T4 两次 → 比对 → T5 主干 → 3 个拒绝反例 → 恢复 → 比对 → 新分支 → 比对 → 配置变更 → T6 → 恢复 → 比对 → 恢复 → 比对。判据沿用 `SERVER_TEST_PLAN_CL94_v2.md`。

| 结果 | 退出码 | 含义 |
|---|---|---|
| 每一步符合预期 | 0 | 这些测试在此绑定下看到的结果，不是训练放行 |
| 某次运行返回 9 | 9 | 新的环境观察，整份报告带回裁定，不重试 |
| 预检、部署或冻结文件处停 | 6 | 没有任何运行开始 |
| 运行或比对不符合预期 | 7 | 整组停 |
| SSH 结果不明 | 1 | 不重连 |

## 5. 随申请披露

- **未验证真实环境：** 入口只在替身上走过流程。真实 Lightning、真实 H5 读取、GPU、`torch` 确定性都要到这里才第一次见。任何一步都可能停，尤其是 T2 和 T4。
- **`base_dataset` 与 provenance 副本的等价性留到 T3。** 工具没有增加专门比对；T3 只核读取绑定和成员。这条等价性怎么算核过，请你定。
- **GPU 与他人共用：** 最近读数 21,606 / 32,607 MiB 已被其他账号占用。显存不足就报错停，工具不碰其他进程。共用下的复现结论只限这次观察。
- **哈希有时间代价：** 每次读数据的运行都要哈希约 26 GB 的 `0.h5`，共 9 次。耗时未测；14,400 s 不够时 SSH 结果不明，退出 1。
- **第 9–20 批内容 SHA 缺项不涉及：** 这次只用 0007，缺项继续保留。
- **失败时：** 入口按规则 hold 或留待人处理。工具不结算、不清理、不发信号。等待超限的进程原样留着。
- **`preregistered_recovery_reasons` 等 F 字段保持待定。**
- **不与其他服务器操作并行。**
