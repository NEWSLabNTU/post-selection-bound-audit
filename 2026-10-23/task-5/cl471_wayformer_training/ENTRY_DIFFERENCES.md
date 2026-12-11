# CL471 — Wayformer 正式入口与 241 AutoBot 正式入口的差异登记

- 蓝本：241 `/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/`（AutoBot 种子 20261007 正式运行所用目录）。只读取回到 `ref241\`，13 个入口文件的 SHA 与该运行 job payload 中的 `entry_code_sha256` 逐一相同（`train_entry.py` 为 `a93c6010…`）。
- 生成方式：`remote\patch_entry.py` 对蓝本做 31 处精确替换，每处必须恰好命中一次，否则中止。换行保持 LF，与 241 相同。逐文件 diff 见 `raw\diff_<file>.txt`。
- 部署位置：142 `/home/thsxw/wf_train/entry/`；源码树用与 243 一致的未改树 `/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch`（不用 `src_patched`）。

## 入口文件 SHA

| 文件 | 241 AutoBot | 142 Wayformer | 改动 |
|---|---|---|---|
| train_entry.py | `a93c6010…` | `84f28892…` | 是（W0–W4） |
| entry_config.py | `b76d053c…` | `2a4229aa…` | 是（C1–C5） |
| entry_determinism.py | `62a54dc1…` | `54e99293…` | 是（D1） |
| lineage_check.py | `71fa2a11…` | `0143da89…` | 是（L1） |
| entry_ledger.py | `5a3d366c…` | `829c7787…` | 是（L2） |
| entry_budget.py / entry_checkpoint.py / entry_env.py / entry_launcher.py / entry_lr_adapter.py / entry_samples.py / entry_stop.py / entry_verification.py | `98c38758…` / `c9ab6d4a…` / `9f2eff16…` / `efbefcc9…` / `eff4a9e8…` / `3b6f8a8b…` / `6dece0b7…` / `69327cf2…` | 相同 | 否 |

完整 SHA 见 `raw\entry_sha256.txt`。

## 代码差异（按派发允许的四类归类）

| # | 文件 | 差异 | 类别 |
|---|---|---|---|
| W0 | train_entry.py | 文件头注明来源与 CL471 | 说明 |
| W1 | train_entry.py | 路由由 AutoBot 换成 Wayformer：`WayformerDataset`、`Wayformer`；链文件清单换成 `wayformer_dataset.py`、`wayformer.py`、`wayformer_utils.py` 等；解析后的 `model_name` 必须为 `wayformer`。两个 `__init__.py` 仍按 SHA 绑定且不执行，与 AutoBot 相同 | method=wayformer |
| W1′ | train_entry.py | lr 适配器只接受 `none`。Wayformer 的 OneCycleLR 没有 `verbose` 参数，AutoBot 的 `drop_verbose_keyword_v1` 不适用 | method=wayformer |
| W2 | train_entry.py | 构造检查（只在 `--stop-after trainer` 时运行）由 Adam/MultiStepLR 换成 Wayformer 原生的 AdamW eps=1e−4 与 OneCycleLR：max_lr=2e−4、initial_lr=2e−6、min_lr=2e−7、total_steps=150，并核对等于固定 epoch 数 | method=wayformer |
| W3 | train_entry.py | `deterministic`、`benchmark` 由配置给出（AutoBot 写死 True/False）；严格确定性的开启与回读改为按配置模式进行；`DataLoader(pin_memory=…)` 由配置给出 | 裁定设置 |
| W4 | train_entry.py | 仅限 segment 流程（server_test 检查运行）：可选 `max_steps` 和 `final_checkpoint_name`，训练结束时由 trainer 存一个 checkpoint，经预算守卫记账。formal 流程不读这两项 | 第三节检查 |
| D1 | entry_determinism.py | 新增 `apply_mode`、`assert_mode`。strict=True 时等于原 `enable_strict_determinism`/`assert_strict`；strict=False 时关闭确定性算法，并按配置设 benchmark，再回读 | 裁定设置 |
| C1 | entry_config.py | `FIXED_MAX_EPOCHS` 100 → 150（计划 v1.0 第 319 行；Wayformer 原生 OneCycleLR epochs=150） | method=wayformer |
| C2 | entry_config.py | `STAGE_NAME` autobot_training → wayformer_training | method=wayformer |
| C3 | entry_config.py | 种子：增加只限 server_test 的检查种子 1、2；随行种子不再要求 20261006 的 lineage，因为裁定让 20261006 与 20261007 同时开训（字段保留） | 种子 |
| C4 | entry_config.py | segment 字段允许可选的 `max_steps`、`final_checkpoint_name`（见 W4） | 第三节检查 |
| C5 | entry_config.py | 新字段 `deterministic`、`benchmark`、`pin_memory`（布尔，必须显式写出） | 裁定设置 |
| L1 | lineage_check.py | `REQUIRED_EPOCHS` 100 → 150 | method=wayformer |
| L2 | entry_ledger.py | `STAGE_NAME` → wayformer_training（formal 申请的 stage 必须一致） | method=wayformer |

## 配置值差异（同一字段、同一机制，取值换成 142 与 Wayformer 的）

| 字段 | 241 AutoBot | 142 Wayformer | 原因 |
|---|---|---|---|
| method_yaml | autobot.yaml `df0d98e9…` | wayformer.yaml `eecbb007…` | method=wayformer |
| learning_rate | 0.00075 | 0.0001（wayformer.yaml 原值；OneCycleLR 构造后实际起点为 2e−6） | method=wayformer |
| max_epochs | 100 | 150 | 已登记 |
| multistep_lr_adapter | drop_verbose_keyword_v1 | none | method=wayformer |
| precision / float32_matmul_precision | 32-true / medium | 32-true / medium | 相同 |
| deterministic / benchmark | 严格确定（代码写死） | False / True | 裁定 |
| pin_memory | （无，即 False） | True（第三节第 2 项） | 裁定 + 检查 |
| load_num_workers | 4 | 8 | 裁定 |
| train_batch_size / drop_last / train_shuffle / strategy / devices | 128 / false / false / auto / [0] | 相同 | — |
| train_roots / frozen_h_manifest / frozen_root_record | AutoBot 20 根 `h5_trainorder` | Wayformer 20 根 lzf（`/tmp3/thsxw_wf/repack/lzf/<product>`）；清单与根记录由 `make_frozen.py` 从 lzf 的 file_list 生成（只用记录键，无标签）；验收依据为每根的回执 manifest 一致加逐元素 0 差异 | 数据路径 |
| cache_path / h5_path_map | `/mnt/evo/…/data`；`/mnt/disk1/thsxw/unitraj_av2_v1` → `/mnt/evo/…` | `/tmp3/thsxw_wf/repack`；`/mnt/disk1/thsxw/cl447_wayformer_h5/h5` → `/tmp3/thsxw_wf/repack/lzf` | 数据路径 |
| seed / data_order_seed / PYTHONHASHSEED | 20261007 | 20261006、20261007、20261008（检查运行用 1） | 种子 |
| unitraj_root / bound_source_sha256 | 241 隔离副本；AutoBot 链 | 142 `/home/thsxw/cl464/src/…`（与 243 逐文件相同）；Wayformer 链的 17 个文件 | method=wayformer |
| interpreter_path / site_pth_bindings / bound_import_sha256 | 241 conda 环境 | 142 venv（包清单与 241 逐行相同）；同样四个 .pth；同样 18 个文件，另加 `torch/optim/adamw.py`（Wayformer 用 AdamW） | 主机 + method |
| approved_environment_exceptions | 5 项（lightning_fabric 无元数据；metadrive、scenarionet 各缺版本属性且位于 purelib 外） | 同样 5 项、同样的文件 SHA，只换成 142 路径（T1 实测与 241 完全同类） | 主机 |
| required_process_env | `CUDA_VISIBLE_DEVICES=1`、PYTHONPATH 指向 241 repos | `CUDA_VISIBLE_DEVICES=<GPU1 UUID 或 MIG UUID>`（MIG 必须用 UUID）；PYTHONPATH 指向 142 的 src；CUBLAS 与 CUDA_DEVICE_ORDER 相同 | 主机 |
| gpu_bus_id | 00000000:04:00.0 | GPU 1 为 00000001:01:00.0，MIG 为 00000000:01:00.0（torch 实读） | 主机 |
| 预算（save 上限 / 预占 / 日志 / 恢复副本 / 阶段额度） | 128 MiB / 4 GiB / 1.25 GiB / 128 MiB / 16 GiB | 256 MiB / 40 GiB / 2 GiB / 256 MiB / 120 GiB | Wayformer checkpoint 约 183 MB（AutoBot 的 128 MiB 上限放不下）；150 epoch × 约 185 MB；步数为 AutoBot 的 1.5 倍 |
| local_budget | quota 4 GiB，floor 150 GB | quota 40 GiB（= 预占），floor 150 GB | 同上 |
| output_dir / write_domain / controlled_stop | 241 路径 | `/tmp3/thsxw_wf/train/<run>`；控制文件在 `/home/thsxw/wf_train/control/` | 主机 |

## 不属于入口、另写的部分

- `job_formal_local.py` 是 241 上的作业包装，负责等卡和 MPS 共跑，没有沿用。142 上改用 `remote\formal_daemon.py` 负责等待条件、空闲卡检查、启动、中断重来、第三颗种子排程和状态行。它只通过入口自带的 `entry_launcher.py` 启动入口，不改变入口的任何行为。
