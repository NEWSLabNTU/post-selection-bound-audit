# `train.py` 验证集与训练轨迹依赖审查（CL v0.86 P2；DRAFT_NOT_FROZEN）

状态：**DRAFT_NOT_FROZEN**。只抄录行号与原文，供 dev 选项（A1）使用；不作裁定，不改任何文件。范围按提示 P2 第 43 行，并按批准附言第一节第 3 条与附注 (3) 扩为：验证 loader 的构建与可缺省性、回调（checkpoint 的 `monitor`）、学习率调度器是否依赖验证指标、early stopping、日志与外联。

## 0. 被审文件

| 别名 | 路径 | SHA-256 | 说明 |
|---|---|---|---|
| train.py | `D:\Codex\NewsLab RTX5090\数据集\writer_adapter_2026-10-22\vendor\UniTraj\unitraj\train.py` | `1e1cdb74b5c1899f4534b113a01a9f8538ef563579797a8db0d550de66fe96a8` | 绑定副本（CRLF；CL80 RESOLVED_MODEL_CONFIG_DRAFT `sources.train.py` 同值） |
| datasets/__init__.py | 同目录 `datasets\__init__.py` | `0ddffa543add3c1a06ee38c84458b77fa8a63ab59ba89768874508c9e6e264c1` | vendored 上游 |
| base_dataset.py（补丁后） | `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py` | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` | 生产绑定版本（v4 配置 `unitraj_source_sha256`） |
| base_model.py | vendored `models\base_model\base_model.py` | `9022697c0418ec9ba38783c083bb61b30a646569b0d58f56ec5ace11102012eb` | vendored 上游 |
| autobot.py | vendored `models\autobot\autobot.py` | `530427fcd5eb8cfcea9d8e0d27230457efa773accd5d19f6809b28b550068f30` | vendored 上游 |
| utils.py | vendored `utils\utils.py` | `93da18fef9d0fc1c66a14bc3e77f695f5a4e41318752aec25eeab3d6f6f61058` | vendored 上游 |
| config.yaml / autobot.yaml | vendored `configs\config.yaml` / `configs\method\autobot.yaml` | `78211573…6fc` / `86c649df…71e`（全 SHA 见 `RESOLVED_MODEL_CONFIG_v2_DRAFT.json` `sources`） | CRLF |

本机 Lightning / torch 源码只作版本相关的旁证（不是服务器版本；均只读源码文本，未 import）：

| 别名 | 路径 | 版本 | SHA-256 |
|---|---|---|---|
| PL214.trainer | `C:\Users\12254\miniconda3\envs\Wayformer\Lib\site-packages\pytorch_lightning\trainer\trainer.py` | pytorch-lightning 2.1.4 | `7a798771bd829511c631d456e1ef37e16b2b34f7de0a7785ced135e9c765c65c` |
| PL214.ckpt | 同包 `callbacks\model_checkpoint.py` | 2.1.4 | `f4a5af50a2ae137dd9c801969ddc3c2411381753be73ab20a4ff76074959e0a3` |
| TORCH28.dataloader | `C:\Users\12254\AppData\Local\Programs\Python\Python39\Lib\site-packages\torch\utils\data\dataloader.py` | torch 2.8.0+cpu | `6161c12814642140c169be93f43df3aac934136b3b790fa7d4b6bccebbf46360` |
| TORCH112.dataloader | `C:\Users\12254\miniconda3\envs\Wayformer\Lib\site-packages\torch\utils\data\dataloader.py` | torch 1.12.1 | `eebb77af7a72c5d1932ffa2472fd35e08e73dbed9959eb56dd9e94276448cf3c` |

服务器训练环境的 Lightning / torch 版本：本任务依据中**未找到**。S2B 报告（`D:\RTX5090\S2B_logs\S2B_MINI_PIPELINE_2026-10-17.md`，`06bb09df…7772`）第 676 行记 S2B 环境"hydra 1.3.7、pytorch-lightning 2.6.6"（报告转述，不是本次训练环境的读数）。所以下文凡依赖 Lightning / torch 行为的结论都标「本机版本旁证，服务器版本待核」。

## 1. 提示的三个问题

### 1.1 是否每 epoch 跑验证

| 位置 | 原文 | 说明 |
|---|---|---|
| train.py 第 68 行 | `trainer.fit(model=model, train_dataloaders=train_loader, val_dataloaders=val_loader, ckpt_path=cfg.ckpt_path)` | 验证 loader 总是传入 fit |
| train.py 第 50–60 行 | `trainer = pl.Trainer(` … `max_epochs=cfg.method.max_epochs,` … `callbacks=call_backs` `)` | 未传 `check_val_every_n_epoch`、`limit_val_batches`、`num_sanity_val_steps` |
| PL214.trainer 第 115 行 | `check_val_every_n_epoch: Optional[int] = 1,` | 缺省每 1 个 epoch 验证一次（本机版本旁证） |
| PL214.trainer 第 116、396 行 | `num_sanity_val_steps: Optional[int] = None,` / `num_sanity_val_steps = 2` | 缺省训练前先跑 2 个验证 batch（sanity check；本机版本旁证） |

结论（只到源码与本机版本）：上游入口按缺省**每 epoch 跑验证**，训练开始前另有 sanity check；服务器 Lightning 版本下的缺省值**待核**。

### 1.2 验证集从哪个配置键来

| 位置 | 原文 |
|---|---|
| train.py 第 25 行 | `val_set = build_dataset(cfg, val=True)` |
| datasets/__init__.py 第 19–22 行 | `def build_dataset(config, val=False):` / `dataset = __all__[config.method.model_name](` / `config=config, is_validation=val` |
| base_dataset.py 第 29–30 行 | `if is_validation:` / `self.data_path = config['val_data_path']` |
| config.yaml 第 11 行 | `val_data_path: [ "data_samples/nuscenes" ] # list of paths to the validation data` |
| train.py 第 28 行 | `eval_batch_size = max(cfg.method['eval_batch_size'] // len(cfg.devices), 1)` |
| train.py 第 46–48 行 | `val_loader = DataLoader(` / `val_set, batch_size=eval_batch_size, num_workers=cfg.load_num_workers, shuffle=False, drop_last=False,` / `collate_fn=train_set.collate_fn)` |
| base_dataset.py 第 50–51 行 | `data_usage_this_dataset = self.config['max_data_num'][cnt]` / `self.starting_frame = self.config['starting_frame'][cnt]` |
| base_dataset.py 第 533–534 行 | `else:` / `data_loaded = dict(data_list)`（验证集不按 `max_data_num` 截取） |

键：`val_data_path`（数据目录）、`eval_batch_size`（autobot.yaml 第 22 行）、`load_num_workers`（config.yaml 第 9 行）；`max_data_num`、`starting_frame`、`cache_path`、`use_cache` 按目录同样作用于验证集的读取分支。

### 1.3 缺省时能否不跑

- 上游入口**没有开关**：第 25 行总是构建 `val_set`，第 46–48 行总是构建 `val_loader`，第 68 行总是传给 `fit`。
- `val_data_path` 置空时，base_dataset 第 46 行 `for cnt, data_path in enumerate(self.data_path):` 不执行，得到空数据集；空 DataLoader 在 Lightning 中的行为本任务**未核**。
- 因此"不跑逐 epoch dev 验证"需要入口偏离（例如不传 `val_dataloaders`，或设 `limit_val_batches=0` 与 `num_sanity_val_steps=0`），属 ENTRYPOINT 偏离登记，**待实现与审查**；本审查不选定方式。

## 2. 扩展审查项（附言第一节第 3 条、附注 (3)）

| 项 | 位置与原文 | 结果 |
|---|---|---|
| checkpoint 回调与 `monitor` | train.py 第 32–38 行：`checkpoint_callback = ModelCheckpoint(` / `monitor='val/brier_fde',  # Replace with your validation metric` / `filename='{epoch}-{val/brier_fde:.2f}',` / `save_top_k=1,` / `mode='min',  # 'min' for loss/error, 'max' for accuracy` / `dirpath=f'./unitraj_ckpt/{cfg.exp_name}'` | **依赖验证指标**：只按 `val/brier_fde` 保留最优 1 份。与"主检查点 = 最后一个 epoch"（附言第 21、23 行用户原文）冲突，入口须替换（偏离登记 #5，`ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md` 第 27 行）。本机 PL 2.1.4 `model_checkpoint.py` 第 360–369 行：monitor 键不存在且验证循环未运行时只告警（`warning_cache.warn(m)`），已运行过则抛 `MisconfigurationException`；不跑验证时此回调能否保存任何文件，本任务未逐行追到底，**待核**（本机版本旁证） |
| `val/brier_fde` 的来源 | base_model.py 第 56–60 行 `validation_step`：`self.log_info(batch, batch_idx, prediction, status='val')`；第 258 行 `brier_fde = minfde + np.square(1 - predicted_prob)`；第 325 行 `self.log(status + "/" + k, v, on_step=False, on_epoch=True, sync_dist=True, batch_size=size_dict[k])` | 原生 60 帧口径的验证指标，不是冻结评分器（30 帧、名单输入）的口径 |
| 学习率调度器 | autobot.py 第 386–390 行：`def configure_optimizers(self):` / `optimizer = optim.Adam(self.parameters(), lr=self.config['learning_rate'], eps=0.0001)` / `scheduler = MultiStepLR(optimizer, milestones=self.config['learning_rate_sched'], gamma=0.5,` / `verbose=True)` / `return [optimizer], [scheduler]`；autobot.yaml 第 17 行 `learning_rate_sched: [ 10, 20, 30, 40, 50 ]`、第 19 行 `scheduler: multistep # plateau, multistep` | **不依赖验证指标**：MultiStepLR 按 epoch 里程碑衰减，返回值无 `monitor`。另：S2B 第 689 行记"原生代码在 torch 2.11 下，AutoBot 的 `MultiStepLR(verbose=True)` 会报错"（报告转述），服务器 torch 版本下是否同样报错**待核** |
| early stopping | train.py 第 10 行只导入 `ModelCheckpoint`；第 30 行 `call_backs = []`，第 40 行只 `call_backs.append(checkpoint_callback)`；第 59 行 `callbacks=call_backs` | **无** EarlyStopping；训练长度只由第 51 行 `max_epochs=cfg.method.max_epochs`（autobot.yaml 第 15 行 `max_epochs: 100 #150 #40`）决定 |
| 日志与外联 | train.py 第 5 行 `from pytorch_lightning.loggers import WandbLogger`；第 52 行 `logger=None if cfg.debug else WandbLogger(project="unitraj", name=cfg.exp_name, id=cfg.exp_name),`；第 57 行 `profiler="simple",`；base_model.py 第 6 行 `import wandb`，第 327–329 行 `wandb.log` 一段为注释 | `debug=False`（GPU 运行所需，第 53、56 行）时**启用 WandbLogger**（外联）；需入口另设 logger（偏离登记 #4） |
| 自动恢复 | train.py 第 62–66 行：`if cfg.ckpt_path is None and not cfg.debug:` / `search_pattern = os.path.join('./unitraj', cfg.exp_name, '**', '*.ckpt')` / `cfg.ckpt_path = find_latest_checkpoint(search_pattern)`；utils.py 第 10–18 行按修改时间取最新 | 搜索路径 `./unitraj/<exp_name>` 与保存路径 `./unitraj_ckpt/<exp_name>`（第 37 行）不同（S2B 第 685 行同记）；入口须显式传恢复路径（CHECKPOINT 草稿第 45 行，待裁定） |
| 验证轮末钩子 | base_model.py 第 67–83 行 `on_validation_epoch_end`：只在 `eval_waymo` / `eval_nuscenes` / `eval_argoverse2` 为真时计算官方指标；config.yaml 第 29–31 行三者均为 `False` | 缺省配置下不额外写文件、不改训练状态 |

## 3. A1 成立所需证据的现状（备忘 v2 §3 第 1–2 条；附言第二节第 22 行）

| 证据要求 | 现状 | 依据 |
|---|---|---|
| 调度器不以验证指标为输入 | **已核（上游源码）** | autobot.py 第 386–390 行 |
| checkpoint 回调的 `monitor` 不依赖验证指标 | **上游不满足**：依赖 `val/brier_fde`；须入口偏离后再核 | train.py 第 32–38 行 |
| 无 early stopping | **已核（上游源码）** | train.py 第 10、30、40、59 行 |
| 验证 loader 可缺省而不改变训练循环 | **上游不可缺省**（§1.3）；缺省后训练轨迹是否不变：**无法从源码判定，待入口实现后实测** | 见下一行 |
| 训练轨迹不受验证循环影响（随机流） | **待实测**。旁证 1：本机 torch 2.8.0 `dataloader.py` 第 699–703 行 `self._base_seed = (` / `torch.empty((), dtype=torch.int64)` / `.random_(generator=loader.generator)` / `.item()`；torch 1.12.1 第 652 行同义——每次创建 DataLoader 迭代器都从全局 torch 生成器抽一个数（`val_loader` 未设 `generator`），所以验证（含 sanity check）会推进训练期 dropout（autobot.yaml 第 9 行 `dropout: 0.1`）所用的全局随机流；服务器 torch 版本待核。旁证 2：base_dataset.py 第 528 行 `np.random.shuffle(data_list)` 在构建数据集时消耗全局 numpy 随机流；train.py 第 24–25 行先建训练集后建验证集，故验证集的构建不改变训练集顺序，但改变其后的 numpy 随机状态；训练期是否还有 numpy 随机消费者**未核**。建议的实测（待入口实现后、另批）：同一种子、同一数据，分别开 / 关验证，逐步比较训练损失与参数 | 本机源码旁证 |
| 事后评估与训练时评估等价的前提：同一模型状态、冻结评分器、评估名单、确定性条件（附言第 22 行用户原文） | **需入口实现证据**：上游回调只留 1 份（第 35 行 `save_top_k=1`），不满足"每 epoch 完整 checkpoint"；评分器 `ego_scorer.py` 为 CL80 草稿；名单待 A5 / B1；确定性检查（冻结规格 §4.4）未实现 | train.py 第 35 行；冻结规格第 111–112 行 |

在上表各项闭合前，A1 只是实现方向（附言第 23 行"本次定的是 A1 的实现方向"），不是放行依据；本草稿不写"配置冻结后即可训练"。

## 4. 训练集读取顺序（与 B5"读取时不重排"相关的观测）

- train.py 第 42–44 行 `train_loader = DataLoader(` / `train_set, batch_size=train_batch_size, num_workers=cfg.load_num_workers, drop_last=False,` / `collate_fn=train_set.collate_fn)`：未传 `shuffle`，单卡（`strategy="auto"`）时为顺序采样；`debug=False` 时第 58 行为 `ddp`，S2B 第 680 行记 DDP 会换用 `DistributedSampler`（默认打乱、按 epoch 设种子）（报告转述）。
- 读 H5 的分支：base_dataset.py 第 52–53 行 `if self.config['use_cache'] or is_ddp():` / `file_list = self.get_data_list(data_usage_this_dataset)`；第 520–535 行 `get_data_list` 读 `file_list.pkl` 后在第 528 行 `np.random.shuffle(data_list)`。所以样本顺序由种子决定（utils.py 第 36 行 `np.random.seed(seed_value)`、第 42 行 `pl.seed_everything(seed_value, workers=True)`），不是 `file_list.pkl` 的原顺序。
- 冻结规格第 13 行"读取用绑定的 `base_dataset.py` c190bd89…；不重排、不重算排序"所指的是样本顺序还是 agent 排序：**待核**（列入 `CONFIG_DECISIONS_PENDING.md`）。

## 5. 不在本审查内

入口实现、开 / 关验证的实测、GPU 运行、服务器版本读取：各自另批。
