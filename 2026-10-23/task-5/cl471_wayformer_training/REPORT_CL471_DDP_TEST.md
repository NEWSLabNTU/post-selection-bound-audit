# REPORT_CL471_DDP_TEST：两卡合训一颗种子的测试（CL471 补充 03）

- 派发：`cl481_wayformer_ddp\PROMPT_CL471_SUPPLEMENT_03_ddp_test.md`（`f3ec54c3…`）；裁定记录 `RULINGS_2026-11-22_1120_wayformer_ddp.md`（`8895ebe9…`）。两份在开工时都核对过，一致。
- 时间：2026-11-22 11:23–11:52（UTC+08:00）。
- 未使用 workflow skill、子代理或多代理编排。
- 142 上只写了 `/home/thsxw/wf_train/`（`entry_v2/`、`configs/`、`logs/`、`tools/`）和 `/tmp3/thsxw_wf/ddptest/`；没有装包，没有用 sudo，没有碰别人的进程。中转循环与重连规则没有动。
- 测试产物只用于检查，不属于正式结果。

## 结论

**e = t1 / (2·t2) = 0.4113 / (2 × 0.3283) = 0.626，低于 0.85。测试也不干净。判定：不采用两卡合训，开训守护保持"两卡各训一颗"，已原样重启。**

- t1 取两卡合训之后紧接着跑的单卡基线（11:48，均值 0.4113 s/步），t2 取合训 rank 0 的均值 0.3283 s/步。换其他组合，e 都在 0.60–0.64 之间：
  - 用 rank 1 的均值 0.3407 s：0.604；
  - 用更早的单卡基线 0.4204 s：0.640；
  - 用中位数 0.3946 / (2 × 0.3179)：0.621。
- 不干净的地方有三处：
  1. NCCL 默认选择的 SHM/direct 传输在 MIG 实例与另一张卡之间报 CUDA 错误 217（peer access is not supported）；
  2. 改用 `NCCL_SHM_USE_CUDA_MEMCPY=1` 后报同样的错误；只有 `NCCL_SHM_DISABLE=1`（走本机 socket）能跑通；
  3. Lightning 自动换上的 DistributedSampler 是 `shuffle=True`，每个 epoch 都会重新打乱顺序，超出了"只做切分"的范围（见第 1.4 节）。
- 折算：两卡合训每颗约 827,250 × 0.328 s ≈ 75 小时，三颗依次 ≈ 226 小时；现方案约 110 + 105 ≈ 215 小时（两颗并行，第三颗随后）。合训没有更快。

## 1 阅读结果

### 1.1 归一化层

Wayformer 模型（`wayformer.py`、`wayformer_utils.py`、`base_model.py`）里只有 `nn.LayerNorm`，在 `wayformer_utils.py` 的第 284、285、343、537 行；**没有 BatchNorm**。

损失是 `(reg_loss + loss_cls).mean()`（`wayformer.py:268`），对批内求均值。两个 rank 各 64 条时，DDP 对梯度取平均，等于 128 条整批均值的梯度。

### 1.2 入口各模块在多进程下

| 模块 | 多进程下的情况 | 要改 / 已改（`entry_v2`，仅测试用） |
|---|---|---|
| train_entry | 第二个进程会撞上"根目录必须是新的"检查、重复预占、以及共用的单写者文件 | 已改：rank 0 走原路径；rank ≥1（follower）不检查新根、不预占、不结算，不写 binding、根目录、sample_manifest 或 lineage，等 rank 0 的 run 目录出现后只写带 `rank<r>` 后缀的文件（`run_events_rank1`、`run_record_rank1`、`coverage_rank1`）；每卡 batch = 全局 batch ÷（每节点卡数 × 节点数）；Trainer 增加 `num_nodes`；各 rank 共用一个 run id，由作业通过 `CL471_RUN_ID` 传入 |
| entry_budget | 预占与结算只能有一份 | 只由 rank 0 做；follower 用一个不存盘的占位守卫 |
| entry_samples | `ExposureRecorder` 本来就按 rank 写 `exposure_rank<r>`；清单两个 rank 各自构建，内容相同 | 不改。样本账为 `exposure_rank0` 加 `exposure_rank1`；只有 rank 0 写清单 |
| entry_checkpoint | 发布器本来就用 `trainer.is_global_zero`，只有 rank 0 存盘、算哈希、写 lineage；`save_checkpoint` 是集体操作 | 不改。`cl89_rng` 只记 rank 0 的随机状态；要从中途恢复需另改，但中断规则是从第 0 步重来，用不到 |
| entry_stop | 停止请求只在 rank 0 读并设 `should_stop` | 若采用，需要把这个决定广播给各 rank，否则可能挂起。测试用不到，没有改 |
| entry_ledger / entry_verification / lineage_check | 本地预算模式，申请只读；核验只在恢复时用；lineage 归 rank 0 | 不改 |
| entry_launcher / entry_env | 每个 rank 用自己的配置（`CUDA_VISIBLE_DEVICES`、`gpu_bus_id` 不同），各自走启动器和环境检查 | 不改 |
| entry_config | — | 新增字段 `num_nodes` |

上述改动没有碰损失、优化器或调度。采样器的问题出在 Lightning 自动替换 sampler，而不是我们的改动，见 1.4。

`entry_v2` 与单卡入口的 diff：`raw\diff_ddp_train_entry.py.txt`（102 行改动）、`raw\diff_ddp_entry_config.py.txt`（3 行）；补丁脚本 `remote\patch_entry_ddp.py`（14 处替换）。SHA：`train_entry.py` `bc0b7903…`、`entry_config.py` `396b1a57…`，全部见 `raw\entry_v2_sha256.txt`。

单卡路径没有被改坏：用 `entry_v2`、`num_nodes=1`、种子 1 重跑第一个 300 步检查，去掉入口自加的两个键后的 checkpoint 仍为 `54fa0987…`，逐字节相同（`raw\ddptest\run_ddp_test.log`）。

### 1.3 两卡怎么通信

- 两个 rank 在外部分别启动，用 Lightning 的外部启动环境（`NODE_RANK=0/1`、`LOCAL_RANK=0`、`WORLD_SIZE=2`、`MASTER_ADDR=127.0.0.1`）。每个进程只看到一张卡：rank 0 设 `CUDA_VISIBLE_DEVICES=<GPU 1 UUID>`（bus 00000001:01:00.0），rank 1 设 `<MIG UUID>`（bus 00000000:01:00.0）。Trainer 为 `devices=[0]`、`num_nodes=2`、`strategy=ddp`。
- NCCL 2.28.9，`NCCL_DEBUG=INFO`：
  - 默认（11:40）：`Channel 00 : 0[1] -> 1[0] via SHM/direct/direct`，随后 `transport/shm.cc:590 NCCL WARN Cuda failure 217 'peer access is not supported between these two devices'`，两个 rank 都以 DistBackendError 退出（`raw\ddptest\ddpt_ddp_rank0.out/.err`）。
  - `NCCL_SHM_USE_CUDA_MEMCPY=1`（11:44）：同样的错误 217，外加 `Cuda failure 'invalid resource handle'`（`ddpt_ddp2_*`）。
  - `NCCL_SHM_DISABLE=1`（11:44–11:46）：`Using network Socket`，`NCCL_SHM_DISABLE set by environment to 1.`，初始化完成，300 步跑完（`ddpt_ddp3_*`）。

### 1.4 采样器

| | 单卡 | 两卡合训（实测记录） |
|---|---|---|
| sampler | `SequentialSampler` | Lightning 自动换成 `torch.utils.data.distributed.DistributedSampler`，`shuffle=True`，seed 20261006，`num_replicas=2`，`drop_last=False` |
| 每步样本数 | 128 | 每个 rank 64，全局 128 |
| 每 epoch 步数 | 第 0001 批（15,772 条）124 步；全量（705,832 条）5,515 步 | 每个 rank 7,886 条，124 步；全量每个 rank 352,916 条，5,515 步（与单卡相同） |
| 每 epoch 的末批 | 28 条 | 每个 rank 14 条 |
| 补齐的重复样本 | — | 0（15,772 与 705,832 都是偶数） |

Lightning 把 sampler 设成了 `shuffle=True`，而单卡入口是 `shuffle=False`、每个 epoch 顺序相同（顺序由 `get_data_list` 按种子打乱一次）。所以两卡合训每个 epoch 会按 seed+epoch 重新打乱，这超出了"只做切分"。要保持单卡的顺序，需要设 `use_distributed_sampler=False`，由入口自己构造 `DistributedSampler(shuffle=False)`：这样每一步的全局 128 条与单卡那一步的成员相同（偶数下标给 rank 0，奇数下标给 rank 1）。因为 e 已经远低于门槛，这一项没有改，也没有重测。

## 2 测试的数字

都在 GPU 1 / MIG 实例空闲时运行（每次开跑前检查：两卡已用显存 ≤ 1 GiB，且没有任何计算进程）。数据是第 0001 批的 lzf 文件，300 步，pin_memory 开，fp32 `32-true`，matmul medium，deterministic 关，benchmark 开，每个进程 8 个 worker。

| | 单卡 A（11:34） | 两卡合训（11:44，socket） | 单卡 B（紧接着，11:46） |
|---|---|---|---|
| 去掉前 20 步后每步均值（中位数） | 0.4204 s（0.4001） | rank 0：**0.3283 s**（0.3179）；rank 1：0.3407 s（0.3176） | **0.4113 s**（0.3946） |
| 每步等数据 | 0.030 s | rank 0：0.019 s；rank 1：0.030 s | 0.026 s |
| 等数据超过 0.5 s 的步数 | 2 | 各 2 | 2 |
| `max_memory_allocated` / reserved | 27.92 GB / 34.08 GB | 每个 rank 14.18 GB / 17.34 GB | 27.92 GB / 34.08 GB |
| `nvidia-smi` 峰值（2 s 采样） | GPU 1：33,075 MiB | GPU 1：17,429 MiB；MIG（gpu0）：17,376 MiB | GPU 1：33,075 MiB |
| loss 有限 | 是 | 两个 rank 都是 | 是 |
| 每 50 步 loss 均值 | 6089.9, 701.9, 284.6, 130.5, 94.8, 127.8 | 两 rank 平均：6350.7, 694.8, 274.0, 129.5, 95.2, 138.1 | 与 A 相同 |

- 两卡合训的 loss 与单卡同一量级、同一走势（不逐值相同，原因之一是 1.4 的 shuffle）。
- 两卡合训的 checkpoint 只由 rank 0 保存（`pilot_last.ckpt`，`3758a906…`）。单进程在 GPU 1 上 `load_state_dict(strict=True)` 成功，对 128 条的一批做一次前向：loss 138.02，有限；输出形状 [128, 6, 60, 5]（`remote\ckpt_forward.py`，结果在 `raw\ddp_retest.txt`）。
- 原始数据：`raw\ddptest\`（两个运行器的日志、各次运行的 .out/.err、nvidia-smi 采样）和 `raw\ddp_retest.txt`；指标脚本是 `remote\ddp_metrics.py`。
- 142 上 `/tmp3/thsxw_wf/ddptest/` 里留着两个失败的合训根（`ddpt_ddp_s20261006`、`ddpt_ddp2_s20261006`），都只是测试产物。

## 3 判定与切换

- e = 0.626 < 0.85；第 1.3 节有两次 NCCL 报错，第 1.4 节采样器超出了切分范围。**按补充 03 第 3 节，不切换。**
- 开训守护 v2（`0125aedd…`，与测试前相同，没有改）11:50 原样重启：状态仍为 `runs` 空、等条件 A。它调用的正式入口仍是单卡入口 `/home/thsxw/wf_train/entry`（`train_entry.py` `84f28892…`）。`entry_v2` 留在 142 上，不被任何正式流程使用。
- `make_config.py` 在 142 上更新为 `85eae8a7…`，只多了两个可选参数（`entry_dir`、`num_nodes`）；守护不传这两个参数，所以生成的配置与之前相同。
- 本机观察脚本已重新启动（launch 模式）。中转循环在测试期间一直在跑，没有动过。
