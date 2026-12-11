# 恢复状态方案（CL v0.89；实现候选，DRAFT_NOT_FROZEN）

依据：批准附言第 27 行「恢复方案还须说明数据集有序清单、sampler、generator 与 worker 随机状态如何恢复或确定性重建，不能只恢复模型和优化器就声称轨迹续接。实际闭合仍靠后续恢复测试」。

**本文件不证明恢复后轨迹续接。** 下面的挂点按本机 pytorch-lightning 2.1.4 源码写，只是旁证；服务器 Lightning 版本未核（附言第 24 行）。替身上的通过只说明入口自身的逻辑自洽，替身的循环是照 2.1.4 的顺序手写的，不能反过来验证 Lightning。

## 1. 逐项状态

| 状态 | 方式 | 代码 | 替身测试 | 闭合 |
|---|---|---|---|---|
| 模型、优化器、调度器 | Lightning checkpoint 恢复（`ckpt_path` 为已登记路径） | `train_entry.run_inner`、`entry_checkpoint.build_checkpoint_io` | `test_resume_matches_uninterrupted_on_standin` | 服务器恢复测试 |
| 数据集有序清单 | **确定性重建 + 比对**：恢复时用同一种子重新构建数据集；新清单 SHA 须等于 checkpoint 的 `cl89_meta.manifest_sha256`，否则拒绝 | `verify_resume_binding` | `test_resume_rejects_manifest_mismatch`、`test_resume_refused_on_different_config` | 真实数据读取 |
| numpy 全局状态 | 先走完上一行的重建（消耗随机数），再由 `cl89_rng.numpy` 覆盖 | `restore_global_rng` | `test_rng_roundtrip_all_sources` | 服务器恢复测试 |
| Python `random`、torch 全局 | 存入 `cl89_rng`，首个恢复 epoch 的 `on_train_epoch_start` 还原 | 同上 | 同上 | 服务器恢复测试 |
| CUDA RNG | 只在设备确为 cuda 时存取；checkpoint 有无 CUDA 状态与当前设备不符即拒绝 | `capture_rng_state`、`restore_global_rng` | 只测了「不符即拒绝」，**CUDA 路径未运行** | 服务器恢复测试（须 GPU 批准） |
| DataLoader `generator` | 入口显式建 `torch.Generator`，用种子初始化；状态存入 `cl89_rng.loader_generator`，在 `on_load_checkpoint` 还原 | `build_publisher` | `test_resume_matches_uninterrupted_on_standin` | 服务器恢复测试 |
| sampler | 不单独存状态，确定性重建：`RandomSampler` 由 generator 决定；`SequentialSampler` 无状态；`DistributedSampler` 由 `seed + epoch` 决定，epoch 由 Lightning 调 `set_epoch`。实际类和 `set_epoch` 调用写入 `run_events.jsonl` | `describe_sampler`、`EntryRecorder` | `test_sampler_record_written`、`test_set_epoch_calls_recorded` | 待 #5 裁定后服务器核 |
| DataLoader worker 随机状态 | 不存，确定性重建：每次建迭代器时从 generator 抽 base seed，worker 由此再播种；`persistent_workers=False` 显式写定，避免 worker 跨 epoch 带状态 | `build_loader` | 替身只跑了 `num_workers=0`，**多 worker 路径未运行** | 服务器恢复测试 |
| epoch、global_step、循环进度 | Lightning 恢复；入口的已完成 epoch 计数取自 lineage 的恢复来源，并与 meta 交叉核对 | `on_load_checkpoint` | `test_resume_matches_uninterrupted_on_standin` | 服务器恢复测试 |
| 恢复点位置 | 只接受 epoch 边界：`cl89_meta.at_epoch_boundary` 非真即拒绝 | `verify_resume_binding` | `test_resume_rejects_manifest_mismatch` | 能（逻辑） |

## 2. 恢复的前置条件

只接受 `RUN_LINEAGE.jsonl` 登记的 checkpoint；须同时给路径、SHA、运行身份；lineage 结构检查须无问题；文件 SHA 须相符。任何一项不符退出码 4。每次恢复开新分支，新分支首行 `prev_same_branch=null`、`resume_origin` 指向来源。

`cl89_meta` 里的绑定（配置、清单、源码 SHA、种子）比对严格相等。这条取自 `CHECKPOINT_AND_OUTPUT_RULES_DRAFT.md` 第 44 行（草稿，hash 的具体组成待裁定），本实现先按最严处理，见偏离登记 D-20。

## 3. 为什么 generator 和全局 RNG 分两个时点还原

本机 2.1.4 旁证：
- `fit_loop.py` 第 258 行：`setup_data` 内 `iter(data_fetcher)`，早于第 323 行 `on_train_start`。
- `training_epoch_loop.py` 第 168 行：`if current_epoch > 0 and not restarting` 才重建迭代器，所以恢复后的第一个 epoch 用的正是 `setup_data` 建的那个。
- `trainer.py` 第 955–982 行：`on_load_checkpoint` 早于 `fit_loop.run()`。

因此 generator 必须在 `on_load_checkpoint` 还原，否则 base seed 已经抽走；全局 RNG 放到 `on_train_epoch_start`，那是第一个 batch 之前最晚的公开钩子，可以覆盖其间任何消耗。

服务器版本如果改了这些顺序，这个设计要跟着改。`SERVER_ENV_READ_PLAN.md` 已把这几个文件列入 SHA 读取。

## 4. 已知风险：epoch 末调度器时序

本机 2.1.4 `fit_loop.py` 第 372–382 行：`on_train_epoch_end` 钩子先于 epoch 级 `update_lr_schedulers`。所以 epoch 末保存的 checkpoint 里，调度器**还没走这一步**。第 379–382 行的注释表明 Lightning 考虑过重载 epoch 末 checkpoint 的情形，但恢复时这一步到底补不补，本任务没有在真实 Lightning 上验证。

风险是实在的：AutoBot 的里程碑是 10/20/30/40/50，丢一步会让后续学习率全部错后一个 epoch，且不报错。

本实现的处理：
- 每个 epoch 开始时核 `scheduler.last_epoch == 已完成 epoch 数`，不符即抛 `SchedulerMisaligned` 停止（`test_resume_scheduler_misalignment_stops`）。**这只把静默错误变成停止，不修复它。**
- 每步 `lr_hex` 写入步日志，供比对。
- 若服务器测试确认会丢一步，入口无法继续恢复，须另定修正方式（不在本任务内）。

替身里的恢复补了这一步（见 `tests\standins\pytorch_lightning\__init__.py` 的注释），这是替身的选择，不是对 Lightning 行为的证据。

## 5. 未覆盖

真实 Lightning 下的任何恢复；GPU / CUDA RNG；多 worker；DDP；`precision` 非 32 时的 scaler 状态；SIGTERM 中断后的恢复；真实数据下的清单重建耗时。
