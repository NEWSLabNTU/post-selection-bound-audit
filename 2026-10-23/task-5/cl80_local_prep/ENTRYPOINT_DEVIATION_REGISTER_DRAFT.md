# ENTRYPOINT_DEVIATION_REGISTER（DRAFT_NOT_FROZEN）

**状态**：DRAFT_NOT_FROZEN。CL v0.80 P3 生成。

**内容边界**：内容只取自 S2B mini 已有证据。对应的正式训练入口尚未实现；缺的写"待补"。本表不批准任何偏离，每一条都是**待裁定**。

**依据**

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `D:\RTX5090\S2B_logs\S2B_MINI_PIPELINE_2026-10-17.md` | `06bb09dfb3c952f27b6033faf9108a40b0e6645183b321c40f93db92468d7772` | 与同目录 `.sha256` 文件及 READINESS_STATUS 第 48 行登记值相同 |
| 原生入口本地副本 `D:\Codex\NewsLab RTX5090\数据集\writer_adapter_2026-10-22\vendor\UniTraj\unitraj\train.py` | `1e1cdb74b5c1899f4534b113a01a9f8538ef563579797a8db0d550de66fe96a8` | CRLF；native_h5_baseline `EXECUTION_PLAN.md`（`f06d93bb…`）第 47 行登记同值 |
| `TRAINING_CONFIG_DRAFT.md`（`d225fbfc…`） | — | 第 17 行登记"自写入口 + 非目标模型占位模块"方案 |

**S2B 的自写脚本**是 `runs/smoke/scripts/smoke_train.py`，是冒烟脚本，不是正式入口。S2B 报告第 676 行记：环境为 hydra 1.3.7、pytorch-lightning 2.6.6，原生入口为 `train.py`（`dea7c744`）。

## 1. 相对上游 `train.py` 的偏离

逐条摘自 S2B 报告第 678–690 行的差异表。

| # | 项目 | 原生 `train.py` | S2B 冒烟脚本 | 正式入口 | S2B 行号 |
|---|---|---|---|---|---|
| 1 | 分布式策略与采样 | `debug=False` 时 `strategy="ddp"`，DDP 换用 `DistributedSampler` | 单卡 `strategy="auto"`，`shuffle=True`（RandomSampler） | 待补（单卡策略与采样器、种子传递） | 680 |
| 2 | 数据加载分支 | `use_cache` 或 `is_ddp()` 为真时直接读 `file_list.pkl` | 预建缓存，`use_cache=False`、`overwrite_cache=False`，走 `get_data_list` | 待补（读 H5 产物的方式；不重排、不重算排序） | 681 |
| 3 | batch size | `train_batch_size // len(devices)` | GPU 用 yaml 原值 | 待补（试跑另批） | 682 |
| 4 | 日志 | `WandbLogger(project="unitraj")` | `CSVLogger`，`WANDB_MODE=disabled` | 待补（关闭外联） | 683 |
| 5 | checkpoint | `ModelCheckpoint(monitor='val/brier_fde', save_top_k=1, …)` | 每 epoch 保存，`save_top_k=-1`，不设 monitor | 待补（主检查点 = 最后 epoch，见 CHECKPOINT 草稿） | 684 |
| 6 | 自动恢复 | `find_latest_checkpoint` 搜 `./unitraj/<exp_name>`，与保存路径不一致 | 显式传入 `ckpt_path` | 待补 | 685 |
| 7 | Hydra 输出目录 | `@hydra.main(version_base=None)`，每次切换新目录 | 不用 Hydra，OmegaConf 读 yaml，绝对路径 | 待补（固定输出目录） | 686 |
| 8 | profiler | `profiler="simple"` | 不用 | 待补 | 687 |
| 9 | 精度 | 第 4 行 `set_float32_matmul_precision('medium')` | 同样设置 | 待补（Trainer `precision` 未传，待核） | 688 |
| 10 | 版本兼容与占位 | torch 2.11 下 AutoBot 的 `MultiStepLR(verbose=True)` 报错；导入需 natten、torch_scatter、torch_cluster、waymo_open_dataset | AutoBot 测试子类做版本适配；4 个模块进程内占位；`PYTHONPATH` 指向仓库根目录与 `unitraj/` | 待补（正式环境的 torch 版本与适配方式） | 689 |
| 11 | 运行时配置覆盖 | yaml 原值；`remove_outliers` 未定义 | 数据路径、缓存路径、`remove_outliers=False`、`debug=False`、`devices=[0]`；`max_epochs` 分两段 | 待补（全部覆盖项登记到 `RESOLVED_MODEL_CONFIG`；`remove_outliers=False` 为协议要求） | 690 |
| 12 | 每 epoch 批数上限 | 全部批 | `SMOKE_LIMIT_TRAIN_BATCHES=50`、`SMOKE_LIMIT_VAL_BATCHES=20`（冒烟专用） | 正式入口不得设上限；待补 | 410–411 |
| 13 | DataLoader worker | `load_num_workers: 0` | `SMOKE_NUM_WORKERS` 由用户定 | 待补（待裁定） | 412 |
| 14 | 预处理 worker（worker patch） | 上游 `os.cpu_count()//2` | — | `load_data_workers` 显式正整数（patch `2464fb2d…`，patched base_dataset 第 65–67 行） | — |

## 2. 零访问证据（非目标模型占位模块）

| 证据 | 内容 | S2B 行号 |
|---|---|---|
| 占位实现 | `runs/smoke/scripts/stub_modules.py`（SHA `7d40f07f…cd20`，报告只给出截断值）：只在测试进程内注册；记录每次属性访问；真正调用或实例化即抛错 | 137–139、175 |
| 导入阶段访问 | 共 13 次，都是 `from X import Y` 的名字绑定与 smart.py 的类型注解 | 176–177 |
| 导入之后 | 数据加载（train / val 各 2 个 batch）与 CPU 前向期间占位访问为 0 次（`placeholder_access_after_import = []`） | 217–219 |
| 第 5 次运行 | AutoBot、Wayformer 各加载 969 / 961 个样本，CPU 前向 loss 有限；导入之后占位访问 0 次 | 34 |
| 局限（原文） | 第 4 次运行的预处理阶段访问记录没有保存，"不能据此断言数据加载路径不访问这些模块" | 186 |

**待补**
- 正式入口上的零访问证据：GPU 训练全程、评估全程、恢复后。
- `stub_modules.py` 的完整 SHA：本机副本未核。`D:\RTX5090\S2B_logs\` 中有 `server_logs/` 副本，本次未逐个核对。
- 占位范围是否扩大：**待裁定**。

## 3. S2B 已有的 SIGTERM / 恢复工程证据（只作背景，不是正式入口的证据）

- **T1**（S2B 第 403 行）：第 1 阶段 50 步，存 `epoch=0.ckpt`；恢复后第 2 阶段 50 步，存 `epoch=1.ckpt`；评估 8 项指标有限。
- **T2**（S2B 第 404 行）：60 s 时发 SIGTERM，`train_result.json` 状态为 `terminated_sigterm`，没有遗留临时文件。
- **GPU**（S2B 第 35 行）：AutoBot 在 mini 上跑通"训练 1 epoch → 存 → 恢复到第 2 epoch → 评估"，486 步损失有限。

正式入口上的对应证据：**需实现证据**（见 `CHECKPOINT_AND_OUTPUT_RULES_DRAFT.md` §5）。
