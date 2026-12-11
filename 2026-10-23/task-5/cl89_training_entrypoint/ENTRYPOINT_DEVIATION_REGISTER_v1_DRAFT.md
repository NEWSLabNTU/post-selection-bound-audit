# 入口偏离登记 v1（CL v0.89；DRAFT_NOT_FROZEN）

基础：`cl80_local_prep\ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md`（180a388a…）#1–#14。本表写明本实现采用的机制、对应的裁定原文（有则列）和仍待裁定的部分。**登记不等于批准。** 除标「已裁定」的方向外，每条都待用户审。上游基准：`train.py` 1e1cdb74…。没有修改任何上游文件，全部偏离都在 `cl89_training_entrypoint\` 的新文件里。

## 1. CL80 #1–#14

| # | 项目 | 上游 | 本实现机制 | 裁定原文 | 仍待裁定 |
|---|---|---|---|---|---|
| 1 | 分布式策略与采样 | `debug=False` 时 `ddp` | `strategy`、`train_shuffle`、`drop_last` 都是必填字段，无缺省；入口只传值，实际采样器、`set_epoch` 写入运行记录 | 1357 第 21 行（须核，不作结论） | **#5 全部**：单卡 `auto` 还是 `ddp`；是否 shuffle |
| 2 | 数据加载分支 | `use_cache` 或 ddp 时读 `file_list.pkl` | `use_cache`、`cache_path` 必填；启动前核 `base_dataset` 第 47–48 行拼出的路径等于绑定目录且已有 `file_list.pkl`，否则拒绝；`overwrite_cache=False` 写死（防第 62–64 行 `rmtree`）。不建布局、不软链接 | 提示第 12 行 | **#7、#9、#12**；可行映射见第 3 节 |
| 3 | batch size | `train_batch_size // len(devices)` | 沿用上游公式；值必填 | 无 | **#15**（试跑产出） |
| 4 | 日志 | `WandbLogger` | `logger` 必填，只实现 `none` / `csv`，不实现 wandb | 无（关外联只见草稿） | **#21** |
| 5 | checkpoint | `ModelCheckpoint(monitor='val/brier_fde', save_top_k=1)` | `EpochPublishCheckpoint`：继承公开的 `Checkpoint` 基类，`monitor=None`，每个完成的 epoch 一份，从不淘汰；先写 `.part`，核 SHA，改名，回读，再写 lineage。**未用 `ModelCheckpoint`：** 它的发布步骤要覆盖私有方法 `_save_checkpoint`，版本间更脆，而且其回调状态带路径。代价是 `monitor=None` 只是本类属性，不是传给 Lightning 的参数 | 1357 第 14 行（方向已裁定；**保存参数须按绑定版本核，服务器版本待核**） | 这个选择本身；Lightning 版本核验 |
| 6 | 自动恢复 | 按 mtime 搜 `./unitraj/<exp>` | 入口无任何搜索；新训练显式 `ckpt_path=None`；恢复须路径、SHA、运行身份，且已登记 | 1357 第 15 行（已裁定） | 无 |
| 7 | Hydra 输出目录 | `@hydra.main`，每次切目录 | 不用 Hydra；`OmegaConf.load` 读上游 YAML 并按 SHA 绑定，再显式覆盖；绝对路径 | 无 | **#1** 输出目录与写域 |
| 8 | profiler | `simple` | `profiler` 必填，`none` / `simple` | 无 | 是否保留 |
| 9 | 精度 | `set_float32_matmul_precision('medium')`，`precision` 未传 | 两个字段都必填，无缺省 | 1403 第 9 行（须绑定精度，未定值） | **#22** |
| 10 | 版本兼容与占位 | `MultiStepLR(verbose=True)` 可能报错；导入非目标模型依赖 | `multistep_lr_adapter` 只接受 `none`，其它拒绝；不做占位模块，真实导入失败即停 | 无 | **#23**；占位范围（服务器读取后才知道是否需要） |
| 11 | 运行时配置覆盖 | YAML 原值 | 全部覆盖项集中在 `resolve_model_config` 的 overlay，并写入运行记录；`remove_outliers=False` 显式写入 | 协议第 60 行（`remove_outliers`） | 除 `remove_outliers` 外的取值 |
| 12 | 每 epoch 批数上限 | 全部批 | `train`、`resume` 不设任何上限（测试核 kwargs 无 `limit_train_batches`）；`segment` 用固定样本子集，不用批数上限 | 1403 第 10 行（固定小段） | 段长与样本集合 |
| 13 | DataLoader worker | `load_num_workers: 0` | 必填；`persistent_workers=False` 写死 | 无 | **#6** |
| 14 | 预处理 worker | `os.cpu_count()//2` | 不适用：入口绝不走预处理分支（见 #2 的前置检查）；`load_data_workers` 不设 | 无 | 无 |

## 2. 新增偏离

| # | 项目 | 上游 | 本实现机制 | 裁定原文 | 仍待裁定 |
|---|---|---|---|---|---|
| D-15 | 样本身份传递 | 无 | `IdentityTrackingDataset` 包一层，collate 时把索引放到 batch 顶层 `cl89_sample_indices`，不进 `input_dict`，record 不变 | 1403 第 23 行；1357 第 19 行 | 真实 Lightning 对 batch 顶层 list 的处理待验证 |
| D-16 | shuffle 次序绑定 | 无 | 数据集构建期间包住 `np.random.shuffle`，记调用行、长度、前后状态 SHA，并要求一根一次、第 528 行、根间无其它消耗 | 1357 第 24 行 | 无 |
| D-17 | 严格确定性 | 未开 | `use_deterministic_algorithms(True, warn_only=False)`、`cudnn.deterministic=True`、`benchmark=False`、`Trainer(deterministic=True)`；运行前后回读 | 1403 第 9 行（已裁定，明确要求登记为偏离） | `required_process_env` 的取值（按服务器版本核定） |
| D-18 | 不建验证集 | 总是建并传 `fit` | 只调一次 `build_dataset(cfg, val=False)`；不传 `val_dataloaders`；`num_sanity_val_steps=0`；从配置删除 `val_data_path`；配置里出现验证路径即拒绝 | 1357 第 10 行（已裁定） | 无 dev 依赖的访问证据（见 D-23） |
| D-19 | 显式 generator | 未传 | `torch.Generator` 用种子初始化并传给 DataLoader，状态进 checkpoint | 1403 第 9 行（须绑定随机源） | generator 种子直接取运行种子，是本实现的选择 |
| D-20 | 恢复绑定 | 无 | 配置（除输出路径）、清单、源码 SHA、种子任一不同即拒绝恢复 | 1357 第 15 行要求路径、SHA、身份；hash 组成只见草稿第 44 行 | **hash 组成待裁定**；本实现按最严 |
| D-21 | 写入硬限 | 无 | `CheckpointIO` 插件经 `BoundedWriter` 落盘，超限即停，拒绝删除 | 1403 第 30 行；附言第 31 行 | 硬限数值；插件接口服务器版本待核 |
| D-22 | 调度器对齐检查 | 无 | 每个 epoch 开始核 `last_epoch == 已完成 epoch`，不符即停 | 无（实现者加的防线，见 `RESUME_STATE_PLAN.md` §4） | 真实 Lightning 下是否会触发 |
| D-23 | Landlock 读限制 | 无 | **候选，未接入入口**：`landlock_shell_candidate.py`，未部署 | 1409 第 8 行（候选，未批准部署）；1417 第 9–11 行 | 是否采用；白名单实际路径；记录途径 |
| D-24 | 种子函数 | `utils.set_seed` | 入口自己的 `seed_all`，含 `pl.seed_everything(workers=True)`。不调上游函数，以避开 `torch.cuda.manual_seed` 调用 | 1403 第 9 行 | 无 |
| D-25 | 模块路径 | `from models import …` | `from unitraj.models` / `unitraj.datasets`，与 `base_dataset.py` 自身的导入一致；`unitraj_root` 必填 | 无 | 真实 `sys.path` 下能否导入，待服务器读取 |
| D-26 | 额外输出 | 无 | 运行记录、事件、清单、曝光、步日志、预算日志、覆盖表、`initial_model_state.pt`（只 segment）。**曝光表按索引逐步写，全量训练时体积不小，须计入日志预算，并在完整 epoch 验收时实测** | 1403 第 23–25、29 行 | 日志预算数值 |

## 3. 读 H5 的路径映射（选项，未采用）

`base_dataset.py` 第 47–48 行：`phase, dataset_name = path[-2], path[-1]`，读 `cache_path/<dataset_name>/<phase>/file_list.pkl`；第 52 行 `use_cache=True` 时走 `get_data_list`。生产产物在 `<P>/data/h5/<batch>/file_list.pkl`（`run_full_autobot_h5.py` 第 274 行）。

- **选项 A（不建任何布局）：** `cache_path=<P>/data`，`train_data_path=[<占位>/<batch>/h5, …]`，`use_cache=True`。路径串只用于拼接，入口不列举 `<P>/data`。待核：真实 `file_list.pkl` 里的 `h5_path` 是否等于产物路径（写入时 `ds.cache_path=str(output)`，本地源码如此，服务器文件未读）；`data_path` 是占位串，语义上不好看，须用户接受。
- **选项 B：** 新建 `cache_path` 目录与软链接。按提示第 12 行**未实现**。
- **选项 C：** 子类覆盖 `load_data`。违反「读取只用生产绑定的 base_dataset」，**未实现**。

## 4. 未实现、须留意

- **SIGTERM 保存：** `CHECKPOINT_AND_OUTPUT_RULES_DRAFT.md` §5 列为需实现证据（草稿）。裁定没有要求，本实现不做；中断后从最近的已登记 epoch 恢复。
- **`find_latest_checkpoint`、`WandbLogger`：** 入口不导入。
- **验证相关钩子：** `base_model.py` 的 `validation_step` 仍存在，没有验证 loader 时不会被调用（本机 2.1.4 旁证，服务器版本待核）。
