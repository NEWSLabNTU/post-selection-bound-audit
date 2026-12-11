# 配置待裁定清单（v3；CL v0.93 由 CL v0.86 P2 派生；DRAFT_NOT_FROZEN）

状态：**DRAFT_NOT_FROZEN**。本清单只整理，不作裁定（提示 §0 第 22 行）。CL v0.93 从 v1 派生：只改状态栏与来源栏，追加「来源」小节和逐行变更清单；v1 原件不动；裁定日期取实际日期，不倒签；批准项仍全部未勾选。v3 由 CL v0.93 按用户 2026-10-31 09:48 补充裁定（`RULINGS_2026-10-31_0948_conflict_rulings.md`（`f8c9cdcf6ac0f28b6862cc373e3989c694ca79c9bbd6526ad8f32893a4e3befe`））从 v2 派生，只改 C-06、C-07、C-10 相关处；v2 不动。仍是草稿，不等于训练门已签完。不填 `proposed_value`，除 0948 裁定的 #17、#18、#26 外「待裁定 / 待试跑」不改为已定值；「候选与后果」栏保留 v1 文字，状态以状态栏为准。配套文件：`RESOLVED_MODEL_CONFIG_v2_DRAFT.json`（四栏：`upstream_value` / `category` / `proposed_value` / `frozen_value`）、`TRAIN_PY_VALIDATION_REVIEW.md`、`LOCAL_ENV_REPORT.md`。

## 0. 写法

- `proposed_value` 只在找到用户原文时填写（批准附言第 14 行；附注 (1)）。（v1 时）本机找到的用户原文只有 CL v0.86 批准附言（`6a9f4199…`）：第 21 行"固定 epoch、最后 epoch 为主检查点，确实使'不跑逐 epoch dev 验证'成为合理方案"，第 23 行"本次定的是 A1 的实现方向"、"dev 最优仍只作密封补充，不能替换最后 epoch 或挽救主门"。提示第 40 行所列其余候选（每 epoch 存 checkpoint、种子 20261006 先行、wandb 等外联关闭、`load_data_workers` 走 worker patch、学习率不随 batch 缩放、输出目录、不做 early stopping、取上游 `max_epochs`）只在草稿中出现（v0.68.1 冻结规格第 36–52、131 行等，§7 仍待签），v1 时用户原文**未找到**，一律标「待核」；v2 逐键状态见下表与文末「来源」，仍无原文的继续标「待核」。
- "训练不依赖 dev"只写为实现方向（A1）；本清单**不写"配置冻结后即可训练"**；训练放行另批，须四道门的依赖表与配置审查（附言第 21 行）。**B1 实施与正式训练是否并行：待裁定**（附言第 23 行），本清单不预设。
- 行号均指 `RESOLVED_MODEL_CONFIG_v2_DRAFT.json` `sources` 中列出的绑定文件；config.yaml / autobot.yaml 为本地 CRLF 副本（`78211573…` / `86c649df…`）。

## 1. 逐键清单（偏离-待裁定 / 待核 / 待试跑）

"阻塞 GPU 试跑"指 ≤100 步 batch size 试跑（冻结规格第 44 行，试跑另批）开始前必须先定的项。

| # | 键 | 上游值（来源） | 候选与后果 | 状态 | 阻塞 GPU 试跑 |
|---|---|---|---|---|---|
| 1 | `exp_name` / 输出目录 | `'test'`（config.yaml 第 2 行）；作 wandb 名（train.py 第 52 行）与 checkpoint 目录 `./unitraj_ckpt/{exp_name}`（第 37 行）；Hydra 每次切换运行目录（第 16 行；S2B 第 686 行） | 候选：固定绝对目录 `P/runtime/train_autobot_v1/<seed>/`，不用 Hydra 自动目录（冻结规格第 131 行草稿）。后果：须进账本预占与写域（v0.77 C4 第 38 行，R 待定） | 待核（用户原文未找到） | 是（写域与预占） |
| 2 | `ckpt_path` / 自动恢复 | `null`（第 3 行）；自动搜索 `./unitraj/<exp_name>`，与保存路径不同（train.py 第 62–66 行） | 候选：恢复时显式传入路径（CHECKPOINT 草稿第 45 行） | 原文已核（10/30 13:57，1357 第 15 行） | 否 |
| 3 | `seed` | `42`（第 4 行） | 三个锁定种子 20261006 / 20261007 / 20261008 是协议要求（协议第 267 行）。候选执行顺序：20261006 先行，另两种子为明确待完成项（冻结规格第 52 行草稿）；三种子结论在三者跑完前不写 | 种子值：协议要求；执行顺序：原文已核（10/28 18:59:18，1859 第 45 行；措辞 C-08） | 否（试跑记录须写明所用种子） |
| 4 | `debug` | `True`（第 5 行）：CPU、无 logger、`devices=1`（train.py 第 52–56 行） | GPU 运行须为 `False`，此时第 52 行启用 WandbLogger（外联）、第 58 行 `ddp` | 待核 | 是 |
| 5 | `devices` / `strategy` | `[0]`（第 6 行）；`strategy="auto" if cfg.debug else "ddp"`（train.py 第 58 行） | 候选：单卡 `auto`（S2B 冒烟做法，S2B 第 680 行）。后果：DDP 会换 `DistributedSampler`（默认打乱，S2B 第 680 行，报告转述），样本顺序与随机流不同 | 待裁定（相关原文 1357 第 21 行，不定值） | 是 |
| 6 | `load_num_workers` | `0`（第 9 行；train.py 第 43、47 行） | DataLoader worker 数；影响吞吐与 worker 种子（utils.py 第 42 行 `workers=True`） | 待裁定 | 否（可沿用 0） |
| 7 | `train_data_path` | `["data_samples/nuscenes"]`（第 10 行） | 须指向登记的训练批 H5（第 6 r2–20 批已提交；第 2–5、1 批待 C-2 回执）；试跑用哪些批另定 | 待裁定 | 是 |
| 8 | `val_data_path` / 验证循环 | `["data_samples/nuscenes"]`（第 11 行）；验证集总是构建并传给 fit（train.py 第 25、46–48、68 行） | A1：训练过程不依赖 dev，不跑逐 epoch dev 验证——**用户原文（附言第 21、23 行），只作实现方向**；入口缺省验证的方式待实现与审查（`TRAIN_PY_VALIDATION_REVIEW.md` §1.3）；A1 成立证据见该文件 §3 | 方向：已裁定（原文已核，附言第 21、23 行）；实现要求：原文已核（10/30 13:57，1357 第 8、10 行）；实现：待实现 | 是（入口须先定是否构建验证集） |
| 9 | `cache_path` | `"./cache"`（第 12 行），相对路径随 Hydra 目录移动（S2B 第 686 行） | 读 H5 分支按 `cache_path/<dataset_name>/<phase>/file_list.pkl` 取清单（base_dataset 第 48、521 行）；须与各批 H5 产物布局对应 | 待裁定 | 是 |
| 10 | `max_data_num` | `[null]`（第 13 行），按目录 | 须与 H5 批的目录列表一一对应；`null` = 全部 | 待裁定（相关规则原文 1357 第 23 行：该不等式不能独自证明成员完整；不定值） | 是 |
| 11 | `starting_frame` | `[0]`（第 14 行），按目录 | 生产读取配置 c9986209 第 37 行为 `0`；读 H5 分支（第 520–535 行）不使用该值 | 待裁定 | 否 |
| 12 | `use_cache` | `False`（第 23 行） | 读 H5 的 `get_data_list` 分支只在 `use_cache` 为真或 DDP 时走（base_dataset 第 52–53 行）；否则走预处理分支（第 55–81 行，需 `load_data_workers`） | 待裁定 | 是 |
| 13 | `max_epochs` | `100`（autobot.yaml 第 15 行 `max_epochs: 100 #150 #40`） | "固定 epoch"有用户原文（附言第 21 行）；取上游值 100 的裁定原文未找到；入口最终解析值待核 | 取值规则原文已核（10/28 18:59:18，1859 第 44 行：「100 是报告抄录到的上游值，最终入口解析仍需核实」）；入口解析待核 | 否 |
| 14 | `learning_rate` | `0.00075`（第 16 行） | 候选：不随 batch 缩放（冻结规格第 45 行草稿）。后果：batch 改变后有效步长随之改变，须登记为偏离 | 待核 | 否 |
| 15 | `train_batch_size` | `128`（第 21 行；train.py 第 27 行按 `len(devices)` 整除） | 拟采用「待试跑」；"取能跑的最大 2 的幂"为草稿规则（第 44 行）；冻结值空 | 待试跑 | —（试跑的产出） |
| 16 | `eval_batch_size` | `256`（第 22 行） | A1 方向下训练期是否用到待入口设计；事后评估另定 | 待试跑 / 待裁定 | 否 |
| 17 | `load_data_workers` | 上游无此键；worker patch 要求显式正整数（patched base_dataset 第 65–67 行） | 候选：走 worker patch（冻结规格第 46 行草稿）；只在预处理分支生效，读 H5 分支不用；生产读取配置为 `1`（c9986209 第 15 行） | 待核 | 否 |
| 18 | `remove_outliers` | 上游 YAML 无此键（CL80 草稿） | 协议要求明写进正式配置（协议第 60 行"`remove_outliers=False` 明写进正式配置，不依赖缺省值"）；入口须显式写入 | 协议要求；写入方式待核 | 是（试跑配置宜同正式配置） |
| 19 | checkpoint 回调 | `ModelCheckpoint(monitor='val/brier_fde', save_top_k=1, mode='min')`（train.py 第 32–38 行） | 主检查点 = 最后一个 epoch、dev 最优只作密封补充：用户原文（附言第 21、23 行）。每 epoch 保存、不设 monitor、`save_top_k=-1`：草稿（冻结规格第 37 行；偏离登记 #5），待核 | 部分已裁定（附言第 21、23 行）；每个完成的 epoch 保存、不按 dev 淘汰、`monitor=None`：原文已核（10/30 13:57，1357 第 14、16 行，不倒填为 10/28）；保存参数按绑定版本核：待核 | 否（试跑不存 checkpoint 时） |
| 20 | early stopping | 上游无（train.py 第 10、30、40、59 行） | 候选：不做 early stopping（冻结规格第 36 行草稿）；附言第 21 行只写"固定 epoch" | 依赖验证指标的早停：原文已核（10/30 13:57，1357 第 10 行）；其余写法无原文：待核 | 否 |
| 21 | logger / 外联 | WandbLogger（train.py 第 52 行，`debug=False` 时） | 候选：关闭 wandb 等外联（冻结规格第 47 行草稿；偏离登记 #4） | 待核 | 是 |
| 22 | Trainer `precision` | 未传（train.py 第 50–60 行），取 Lightning 缺省 | 服务器 Lightning 版本待核；影响显存与数值 | 待核 | 是（影响试跑显存） |
| 23 | `MultiStepLR(verbose=True)` | autobot.py 第 388–389 行 | S2B 第 689 行记 torch 2.11 下报错（报告转述）；服务器 torch 版本下是否报错待核；适配方式属入口偏离 #10 | 待核 | 是（报错则试跑失败） |
| 24 | optimizer 其余参数 | `optim.Adam(self.parameters(), lr=self.config['learning_rate'], eps=0.0001)`（autobot.py 第 387 行）：未传 betas、weight_decay；`configure_optimizers`（第 386–390 行）无 warmup | 上游未显式设置，取 torch `Adam` 缺省（版本待核）；无 warmup。这补上 CL80 未找到项 #8 的源码事实 | 上游默认（缺省值待核） | 否 |
| 25 | 样本顺序 | `get_data_list` 第 528 行 `np.random.shuffle(data_list)`；train_loader 未传 `shuffle`（train.py 第 42–44 行） | 冻结规格第 13 行"不重排、不重算排序"指样本顺序还是 agent 排序：待核；顺序由种子决定 | 「不重排」所指：原文已核（10/30 13:57，1357 第 19 行：agent／槽位及 S0 输入基线，追溯 10/26 21:33:10 与 21:33:39）；实际采样顺序：待核（1357 第 21 行） | 否 |
| 26 | 验证与训练随机流耦合 | DataLoader 迭代器从全局 torch 生成器抽种（本机 torch 2.8.0 `dataloader.py` 第 699–703 行；1.12.1 第 652 行）；sanity check 缺省 2 步（本机 PL 2.1.4 `trainer.py` 第 396 行） | （v2 此处要求同种子开 / 关验证实测；已被 1357 第 8、10 行替代，原草稿保留，0948 第 54 行） | 开 / 关验证轨迹等价实测：不再作关闭条件（C-06 已关闭）；改为检验无验证训练方案自身的重复性、无 dev 依赖和事后评估口径：待实测 | 否 |
| 27 | checkpoint 内容与恢复 | — | RNG 范围（CHECKPOINT 草稿第 37 行）、恢复 hash 的组成（第 44 行）：待裁定；恢复测试、SIGTERM 保存、GPU 外壳、输出预算：需实现证据（第 63–66 行）；cgroup 内存上限：待裁定（第 67 行） | 待裁定 / 需实现证据 | GPU 外壳：是；其余：否 |
| 28 | 入口偏离登记 #1–#14 | `ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md` 第 23–36 行 | 每条待裁定 / 待补；正式入口上的零访问证据待补（第 49 行） | 待裁定 / 待补 | 是（入口须先实现） |
| 29 | 参照与评分器 | CL80 `reference_predictors.py` / `ego_scorer.py`（草稿） | D1：评分实现落实"评分帧 21–50 全部有效"判据并加差异测试（附言第 29 行用户原文）；CL80 #17 规则已定：按定义应锚点有效的 H5 中心若触发锚点无效，作为数据／映射异常停下，不普通剔除。CL80 #18 规则已定：比较用预登记历史可用性得到的 R；H5 必须覆盖整个 R，不取 R∩H；T 的覆盖和 T∖R 另报。CL80 #19：真实 H5 映射与接口验收未完成。CL80 #20：生产参照最终冻结未完成（0948 第 56–61 行） | 分项：#17、#18 规则已定（实现未验收）；#19、#20 未完成；D1 判据与差异测试待实现；审批归属按依赖表第 16 行，不后移 | 否 |

## 2. 只有实现运行入口后才能得到最终解析值的项

- 全部键的 `final_resolved_value`（入口实际使用值；YAML 抄录只是来源草稿，冻结规格第 32 行）。
- `OmegaConf.merge(cfg, cfg.method)`（train.py 第 20 行）后同名键的覆盖结果。
- Lightning 缺省：`precision`、`check_val_every_n_epoch`、`num_sanity_val_steps`、`deterministic`、`benchmark`、梯度裁剪算法（`gradient_clip_val` 第 54 行）——服务器版本下的值。
- torch 缺省：`Adam` 的 betas、weight_decay；`MultiStepLR(verbose=True)` 在服务器 torch 版本下能否构造。
- 每设备 batch（第 27 行按 `len(devices)` 整除）与实际 `devices`。
- 读 H5 分支的实际路径：`cache_path` / `max_data_num` / `use_cache` / DDP 组合下 `get_data_list` 读到的 `file_list.pkl` 与 H5 文件 SHA。
- 随机流：`set_seed`（utils.py 第 21–42 行）在入口中的调用位置与 DataLoader worker 种子。
- checkpoint 实际保存内容（model / optimizer / scheduler / RNG / epoch / global_step）与恢复接受条件。
- 无验证训练方案自身的重复性、无 dev 依赖和事后评估口径（§1 #26；替代 v2 的「开 / 关验证时训练轨迹是否一致」，0948 第 54 行）。

## 3. 四类归并（配置相关项 + 四道门依赖）

### 3.1 阻塞 GPU 试跑

§1 中标"是"的 #1、#4、#5、#7、#8（入口是否构建验证集）、#9、#10、#12、#18、#21、#22、#23、#27（GPU 外壳 V 测试）、#28；另加：试跑本身的单独授权与 `nvidia-smi` 无他人占用确认（协议第 291 行；v0.77 C2 第 36 行）；与服务器训练解释器同版本的可用环境（`LOCAL_ENV_REPORT.md` §3）。

### 3.2 阻塞训练集冻结（配置侧无直接项；见 `freeze\TRAINING_SET_FREEZE_v1_DRAFT.md`）

C-2 五批回执；第 9–20 批 `0.h5` / provenance SHA 的回执核对；dev-v1 部分（A5、B1、残留验收）。

### 3.3 阻塞训练

协议第 290 行："完成7a数据计数与共同步长登记、候选历史信息审计、训练配置和STAT-INFERENCE。任一未通过不得训练。"四道门各自的依赖：

| 门 | 依赖项（本任务所知；每项均另批或待用户签） |
|---|---|
| 1 7a 计数与共同步长登记 | 勘误衔接记录（`records\ERRATA_BRIDGING_RECORD_v1_DRAFT.md`）批准，其中 #9 等价性结论与 #10 时间登记的用户原文已核（1859 第 24–35 行）；逐窗计数登记（`records\SEVENA_REGISTRATION_v1_DRAFT.md`）批准，其中 CL80 #21–#23 的用户原文已核（1859 第 70 行；#21 差异 C-02、C-03）、契约第 15 行 `eligible` 语义的差异待裁定；服务器只读扫描（`sevena\PROMPT_CL_v0_78_server_scan_DRAFT.md`，另批）及其汇总；第 2–5、1 批 `expected_set.json`（C-2 之后）；B 线 40 天 full 的派生计数（v0.68.1 C3） |
| 2 候选历史信息审计 | A1–A5 登记文本（`records\CANDIDATE_HISTORY_AUDIT_RECORD_v1_DRAFT.md`）批准；A5 的用户原文已核（1859 第 39 行，10/28 18:59:18）。**A5 的实施（B1 补写、方案证明、dev-v1 残留验收、v0.85 对 783 项的确认）是否阻塞训练：待裁定**（附言第 23 行"是否允许 B1 实施与正式训练并行，等四门的依赖表和配置审查后另定"） |
| 3 训练配置 | 冻结规格 v0.68.1 §7 五项的用户签署；§1 全部"待核 / 待裁定 / 待试跑"项；运行入口实现与入口偏离登记；最终解析值核对；checkpoint 与恢复规则及其实现证据；参照与评分器（含 D1 的全帧判据与差异测试）；A1 成立证据（改为无验证方案自身的重复性、无 dev 依赖和事后评估口径，0948 第 54 行；`TRAIN_PY_VALIDATION_REVIEW.md` §3 原文的开 / 关验证要求已被替代，原文件不改）；batch size 试跑（另批）；CONFIG_LOCK_AUDIT（未生成） |
| 4 STAT-INFERENCE | D1–D3 分段解释（`records\STAT_GATE_RECORD_v1_DRAFT.md`）批准；20 个预定运行格结果按 G1 / V1 规则的登记审阅；依赖情景非覆盖率 0.512 与"确认阶段前仍需处理依赖"保留为未解决（不写成已解决）；v3 时点两层（0948 第 64 行）：针对已有元数据依赖风险的统计决策与登记在训练前完成，具体方法未批准；D2 诊断在训练后、confirmation 开放前；0.512 不是新增的训练否决阈值，也不被 G1 / V1 通过抵消 |

门外但同属训练前的项：训练集冻结记录（`freeze\`）批准；训练输出目录进入空间账本（v0.77 C4）；GPU 外壳 V 测试；训练放行本身另批。

### 3.4 不阻塞（配置侧）

#2、#3 的执行顺序以外部分、#6、#11、#13 的取值（方向已定）、#14、#16、#17、#20、#24、#25、#26（不阻塞试跑；但 #26 属门 3 的 A1 证据）、#29（属门 3，不阻塞试跑）；遗留产物处置（v0.77 B8 第 29 行"不阻塞训练"）。

（同一项在不同类中出现，表示它对不同节点的作用不同；最终归类由用户裁定。）

## 4. 来源（CL v0.93 新增）

| 简称 | 文件 | SHA-256 | 实际日期 |
|---|---|---|---|
| 1859 | `cl86_training_gate_prep\RULINGS_2026-10-28_1859.md` | `2a9855f766a591de96e3a901a2a3f8865b706f4b8088f210a894ba25dcbc7406` | 原发送 2026-10-28 18:59:18；2026-10-30 14:02 重贴存档 |
| 1357 | `cl86_training_gate_prep\RULINGS_2026-10-30_1357_training_config.md` | `23f4994a9b0f4316d55bdfe56ebad551a40bab6a35ef4579c93b853f91b68d10` | 2026-10-30 13:57 |
| 1403 | `cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md` | `d516e78159d0d75a4ed412b8e44a1f90f27c49e838e44c30ed5bf49a784e16ca` | 2026-10-30 14:03 |
| 1409 | `cl86_training_gate_prep\RULINGS_2026-10-30_1409_shell_lineage_coverage.md` | `c0c765c917187fb5aa491c8cb42c95be72d1d944fda8862446a6202a719260c0` | 2026-10-30 14:09 |
| 1417 | `cl86_training_gate_prep\RULINGS_2026-10-30_1417_closeout.md` | `5d451fe198a3d100c070a1815adb5366381a6a3e9c0ac9857e7598e916fe0a53` | 2026-10-30 14:17 |
| 附言 86 | `cl86_training_gate_prep\APPROVAL_NOTE_CL_v0_86.md` | `6a9f4199d29215293fd87dfce6f62143c3e5fbd55e205093f9ed1f8009ac2212`（本次首次登记） | 2026-10-30 09:47 |
| 0141 | `cl91_pretraining_plan\RULINGS_2026-10-31_0141_parallel_prep.md` | `c58fd5d260c64b7b8aec8d2bfb824d8ab8c9046511d9ee616c60d88ef762505a` | 2026-10-31 01:41 |

路径相对 `D:\Codex\2026-10-23\task-5`。冲突编号 C-nn 指 `cl93_registration_fill\REPORT.md` 第 4 节。

| # | 键 | v1 状态 | v2 状态 | 原文 |
|---|---|---|---|---|
| 1 | `exp_name` / 输出目录 | 待核 | 待核（不变） | 裁定存档中无；1357 第 29 行「其他配置项不在这条里一揽子批准」 |
| 2 | `ckpt_path` / 自动恢复 | 待核 | 原文已核 | 1357 第 15 行 |
| 3 | `seed` 执行顺序 | 待核 | 原文已核 | 1859 第 45 行 |
| 4 | `debug` | 待核 | 待核（不变） | 无 |
| 8 | 验证循环实现要求 | 方向已裁定 | 补原文来源 | 1357 第 8、10 行 |
| 10 | `max_data_num` | 待裁定 | 待裁定（不变；补来源） | 1357 第 23 行 |
| 13 | `max_epochs` | 部分待核 | 取值规则原文已核；入口解析待核 | 1859 第 44 行 |
| 14 | `learning_rate` | 待核 | 待核（不变） | 无 |
| 17 | `load_data_workers` | 待核 | 待核（不变） | 无 |
| 18 | `remove_outliers` | 协议要求；写入方式待核 | 不变 | 协议第 60 行（v1 已引） |
| 19 | checkpoint 回调 | 部分已裁定；其余待核 | 见状态栏 | 1357 第 14、16 行 |
| 20 | early stopping | 待核 | 部分原文已核 | 1357 第 10 行 |
| 21 | logger / 外联 | 待核 | 待核（不变） | 裁定存档用户原文中无 |
| 22 | Trainer `precision` | 待核 | 待核（不变） | 1403 第 9 行只要求绑定，未定值 |
| 23 | `MultiStepLR(verbose=True)` | 待核 | 待核（不变） | 无 |
| 24 | optimizer 缺省 | 缺省值待核 | 不变 | 无 |
| 25 | 样本顺序 | 待核 | 分两层，见状态栏 | 1357 第 19、21 行 |
| 26 | 随机流耦合 | 待实测 | 开 / 关验证等价实测不再作关闭条件；C-06 已关闭 | 1357 第 8、10 行；0948 第 54 行 |
| 27 | checkpoint 内容与恢复 | 待裁定 / 需实现证据 | 不变 | 相关：1403 第 28–30 行；1409 第 17–19 行；1417 第 12–19 行 |
| 28 | 入口偏离 #1–#14 | 待裁定 / 待补 | 不变 | 相关：1403 第 9 行；1357 第 14–15 行 |
| 29 | 参照与评分器 | 待裁定 | 分项见 §1 #29；C-07 已按 0948 拆分 | 0948 第 56–61 行；1859 第 46–47、51–58、68 行；附言 86 第 29 行 |

未列的键（#5–#7、#9、#11、#12、#15、#16）状态不变。`RUN_CONFIG_TEMPLATE.json` 的 37 个待定字段未填值。

## v1 → v2 逐行变更清单（v1 `4920fef8487062a484520056cc523c896072af43502581f2e2a1e0bbd68ad83e`；由脚本比对生成，其余行逐字未变）

**第 1 行**

旧文：

> # 配置待裁定清单（CL v0.86 P2；DRAFT_NOT_FROZEN）

新文：

> # 配置待裁定清单（v2；CL v0.93 由 CL v0.86 P2 派生；DRAFT_NOT_FROZEN）

**第 3 行**

旧文：

> 状态：**DRAFT_NOT_FROZEN**。本清单只整理，不作裁定（提示 §0 第 22 行）。配套文件：`RESOLVED_MODEL_CONFIG_v2_DRAFT.json`（四栏：`upstream_value` / `category` / `proposed_value` / `frozen_value`）、`TRAIN_PY_VALIDATION_REVIEW.md`、`LOCAL_ENV_REPORT.md`。

新文：

> 状态：**DRAFT_NOT_FROZEN**。本清单只整理，不作裁定（提示 §0 第 22 行）。CL v0.93 从 v1 派生：只改状态栏与来源栏，追加「来源」小节和逐行变更清单；v1 原件不动；裁定日期取实际日期，不倒签；批准项仍全部未勾选。不填 `proposed_value`，「待裁定 / 待试跑」不改为已定值；「候选与后果」栏保留 v1 文字，状态以状态栏为准。配套文件：`RESOLVED_MODEL_CONFIG_v2_DRAFT.json`（四栏：`upstream_value` / `category` / `proposed_value` / `frozen_value`）、`TRAIN_PY_VALIDATION_REVIEW.md`、`LOCAL_ENV_REPORT.md`。

**第 7 行**

旧文：

> - `proposed_value` 只在找到用户原文时填写（批准附言第 14 行；附注 (1)）。本机找到的用户原文只有 CL v0.86 批准附言（`6a9f4199…`）：第 21 行"固定 epoch、最后 epoch 为主检查点，确实使'不跑逐 epoch dev 验证'成为合理方案"，第 23 行"本次定的是 A1 的实现方向"、"dev 最优仍只作密封补充，不能替换最后 epoch 或挽救主门"。提示第 40 行所列其余候选（每 epoch 存 checkpoint、种子 20261006 先行、wandb 等外联关闭、`load_data_workers` 走 worker patch、学习率不随 batch 缩放、输出目录、不做 early stopping、取上游 `max_epochs`）只在草稿中出现（v0.68.1 冻结规格第 36–52、131 行等，§7 仍待签），用户原文**未找到**，一律标「待核」。

新文：

> - `proposed_value` 只在找到用户原文时填写（批准附言第 14 行；附注 (1)）。（v1 时）本机找到的用户原文只有 CL v0.86 批准附言（`6a9f4199…`）：第 21 行"固定 epoch、最后 epoch 为主检查点，确实使'不跑逐 epoch dev 验证'成为合理方案"，第 23 行"本次定的是 A1 的实现方向"、"dev 最优仍只作密封补充，不能替换最后 epoch 或挽救主门"。提示第 40 行所列其余候选（每 epoch 存 checkpoint、种子 20261006 先行、wandb 等外联关闭、`load_data_workers` 走 worker patch、学习率不随 batch 缩放、输出目录、不做 early stopping、取上游 `max_epochs`）只在草稿中出现（v0.68.1 冻结规格第 36–52、131 行等，§7 仍待签），v1 时用户原文**未找到**，一律标「待核」；v2 逐键状态见下表与文末「来源」，仍无原文的继续标「待核」。

**第 18 行**

旧文：

> | 2 | `ckpt_path` / 自动恢复 | `null`（第 3 行）；自动搜索 `./unitraj/<exp_name>`，与保存路径不同（train.py 第 62–66 行） | 候选：恢复时显式传入路径（CHECKPOINT 草稿第 45 行） | 待核 | 否 |

新文：

> | 2 | `ckpt_path` / 自动恢复 | `null`（第 3 行）；自动搜索 `./unitraj/<exp_name>`，与保存路径不同（train.py 第 62–66 行） | 候选：恢复时显式传入路径（CHECKPOINT 草稿第 45 行） | 原文已核（10/30 13:57，1357 第 15 行） | 否 |

**第 19 行**

旧文：

> | 3 | `seed` | `42`（第 4 行） | 三个锁定种子 20261006 / 20261007 / 20261008 是协议要求（协议第 267 行）。候选执行顺序：20261006 先行，另两种子为明确待完成项（冻结规格第 52 行草稿）；三种子结论在三者跑完前不写 | 种子值：协议要求；执行顺序：待核 | 否（试跑记录须写明所用种子） |

新文：

> | 3 | `seed` | `42`（第 4 行） | 三个锁定种子 20261006 / 20261007 / 20261008 是协议要求（协议第 267 行）。候选执行顺序：20261006 先行，另两种子为明确待完成项（冻结规格第 52 行草稿）；三种子结论在三者跑完前不写 | 种子值：协议要求；执行顺序：原文已核（10/28 18:59:18，1859 第 45 行；措辞 C-08） | 否（试跑记录须写明所用种子） |

**第 21 行**

旧文：

> | 5 | `devices` / `strategy` | `[0]`（第 6 行）；`strategy="auto" if cfg.debug else "ddp"`（train.py 第 58 行） | 候选：单卡 `auto`（S2B 冒烟做法，S2B 第 680 行）。后果：DDP 会换 `DistributedSampler`（默认打乱，S2B 第 680 行，报告转述），样本顺序与随机流不同 | 待裁定 | 是 |

新文：

> | 5 | `devices` / `strategy` | `[0]`（第 6 行）；`strategy="auto" if cfg.debug else "ddp"`（train.py 第 58 行） | 候选：单卡 `auto`（S2B 冒烟做法，S2B 第 680 行）。后果：DDP 会换 `DistributedSampler`（默认打乱，S2B 第 680 行，报告转述），样本顺序与随机流不同 | 待裁定（相关原文 1357 第 21 行，不定值） | 是 |

**第 24 行**

旧文：

> | 8 | `val_data_path` / 验证循环 | `["data_samples/nuscenes"]`（第 11 行）；验证集总是构建并传给 fit（train.py 第 25、46–48、68 行） | A1：训练过程不依赖 dev，不跑逐 epoch dev 验证——**用户原文（附言第 21、23 行），只作实现方向**；入口缺省验证的方式待实现与审查（`TRAIN_PY_VALIDATION_REVIEW.md` §1.3）；A1 成立证据见该文件 §3 | 方向：已裁定（原文已核）；实现：待实现 | 是（入口须先定是否构建验证集） |

新文：

> | 8 | `val_data_path` / 验证循环 | `["data_samples/nuscenes"]`（第 11 行）；验证集总是构建并传给 fit（train.py 第 25、46–48、68 行） | A1：训练过程不依赖 dev，不跑逐 epoch dev 验证——**用户原文（附言第 21、23 行），只作实现方向**；入口缺省验证的方式待实现与审查（`TRAIN_PY_VALIDATION_REVIEW.md` §1.3）；A1 成立证据见该文件 §3 | 方向：已裁定（原文已核，附言第 21、23 行）；实现要求：原文已核（10/30 13:57，1357 第 8、10 行）；实现：待实现 | 是（入口须先定是否构建验证集） |

**第 26 行**

旧文：

> | 10 | `max_data_num` | `[null]`（第 13 行），按目录 | 须与 H5 批的目录列表一一对应；`null` = 全部 | 待裁定 | 是 |

新文：

> | 10 | `max_data_num` | `[null]`（第 13 行），按目录 | 须与 H5 批的目录列表一一对应；`null` = 全部 | 待裁定（相关规则原文 1357 第 23 行：该不等式不能独自证明成员完整；不定值） | 是 |

**第 29 行**

旧文：

> | 13 | `max_epochs` | `100`（autobot.yaml 第 15 行 `max_epochs: 100 #150 #40`） | "固定 epoch"有用户原文（附言第 21 行）；取上游值 100 的裁定原文未找到；入口最终解析值待核 | 部分待核 | 否 |

新文：

> | 13 | `max_epochs` | `100`（autobot.yaml 第 15 行 `max_epochs: 100 #150 #40`） | "固定 epoch"有用户原文（附言第 21 行）；取上游值 100 的裁定原文未找到；入口最终解析值待核 | 取值规则原文已核（10/28 18:59:18，1859 第 44 行：「100 是报告抄录到的上游值，最终入口解析仍需核实」）；入口解析待核 | 否 |

**第 35 行**

旧文：

> | 19 | checkpoint 回调 | `ModelCheckpoint(monitor='val/brier_fde', save_top_k=1, mode='min')`（train.py 第 32–38 行） | 主检查点 = 最后一个 epoch、dev 最优只作密封补充：用户原文（附言第 21、23 行）。每 epoch 保存、不设 monitor、`save_top_k=-1`：草稿（冻结规格第 37 行；偏离登记 #5），待核 | 部分已裁定；其余待核 | 否（试跑不存 checkpoint 时） |

新文：

> | 19 | checkpoint 回调 | `ModelCheckpoint(monitor='val/brier_fde', save_top_k=1, mode='min')`（train.py 第 32–38 行） | 主检查点 = 最后一个 epoch、dev 最优只作密封补充：用户原文（附言第 21、23 行）。每 epoch 保存、不设 monitor、`save_top_k=-1`：草稿（冻结规格第 37 行；偏离登记 #5），待核 | 部分已裁定（附言第 21、23 行）；每个完成的 epoch 保存、不按 dev 淘汰、`monitor=None`：原文已核（10/30 13:57，1357 第 14、16 行，不倒填为 10/28）；保存参数按绑定版本核：待核 | 否（试跑不存 checkpoint 时） |

**第 36 行**

旧文：

> | 20 | early stopping | 上游无（train.py 第 10、30、40、59 行） | 候选：不做 early stopping（冻结规格第 36 行草稿）；附言第 21 行只写"固定 epoch" | 待核 | 否 |

新文：

> | 20 | early stopping | 上游无（train.py 第 10、30、40、59 行） | 候选：不做 early stopping（冻结规格第 36 行草稿）；附言第 21 行只写"固定 epoch" | 依赖验证指标的早停：原文已核（10/30 13:57，1357 第 10 行）；其余写法无原文：待核 | 否 |

**第 41 行**

旧文：

> | 25 | 样本顺序 | `get_data_list` 第 528 行 `np.random.shuffle(data_list)`；train_loader 未传 `shuffle`（train.py 第 42–44 行） | 冻结规格第 13 行"不重排、不重算排序"指样本顺序还是 agent 排序：待核；顺序由种子决定 | 待核 | 否 |

新文：

> | 25 | 样本顺序 | `get_data_list` 第 528 行 `np.random.shuffle(data_list)`；train_loader 未传 `shuffle`（train.py 第 42–44 行） | 冻结规格第 13 行"不重排、不重算排序"指样本顺序还是 agent 排序：待核；顺序由种子决定 | 「不重排」所指：原文已核（10/30 13:57，1357 第 19 行：agent／槽位及 S0 输入基线，追溯 10/26 21:33:10 与 21:33:39）；实际采样顺序：待核（1357 第 21 行） | 否 |

**第 42 行**

旧文：

> | 26 | 验证与训练随机流耦合 | DataLoader 迭代器从全局 torch 生成器抽种（本机 torch 2.8.0 `dataloader.py` 第 699–703 行；1.12.1 第 652 行）；sanity check 缺省 2 步（本机 PL 2.1.4 `trainer.py` 第 396 行） | 开 / 关验证可能改变训练期 dropout 随机流；须入口实现后以同种子开 / 关验证实测 | 待实测 | 否 |

新文：

> | 26 | 验证与训练随机流耦合 | DataLoader 迭代器从全局 torch 生成器抽种（本机 torch 2.8.0 `dataloader.py` 第 699–703 行；1.12.1 第 652 行）；sanity check 缺省 2 步（本机 PL 2.1.4 `trainer.py` 第 396 行） | 开 / 关验证可能改变训练期 dropout 随机流；须入口实现后以同种子开 / 关验证实测 | 待实测（与 1357 第 8、10 行的关系：C-06） | 否 |

**第 45 行**

旧文：

> | 29 | 参照与评分器 | CL80 `reference_predictors.py` / `ego_scorer.py`（草稿） | D1：评分实现落实"评分帧 21–50 全部有效"判据并加差异测试（附言第 29 行用户原文）；锚点帧无效时的 CV（CL80 #17）、最低可用性门用哪个集合（CL80 #18）、真实 H5 字段映射（CL80 #19）、参照最终冻结（CL80 #20）：待裁定 | 待裁定 | 否 |

新文：

> | 29 | 参照与评分器 | CL80 `reference_predictors.py` / `ego_scorer.py`（草稿） | D1：评分实现落实"评分帧 21–50 全部有效"判据并加差异测试（附言第 29 行用户原文）；锚点帧无效时的 CV（CL80 #17）、最低可用性门用哪个集合（CL80 #18）、真实 H5 字段映射（CL80 #19）、参照最终冻结（CL80 #20）：待裁定 | 待裁定（#17、#18、#19 相关原文：1859 第 46–47、51–58、68 行；状态不改，见 C-07） | 否 |

**第 75 行**

旧文：

> | 1 7a 计数与共同步长登记 | 勘误衔接记录（`records\ERRATA_BRIDGING_RECORD_v1_DRAFT.md`）批准，其中 #9 等价性结论与 #10 时间登记的用户原文待核；逐窗计数登记（`records\SEVENA_REGISTRATION_v1_DRAFT.md`）批准，其中 CL80 #21–#23 的用户原文待核、契约第 15 行 `eligible` 语义的差异待裁定；服务器只读扫描（`sevena\PROMPT_CL_v0_78_server_scan_DRAFT.md`，另批）及其汇总；第 2–5、1 批 `expected_set.json`（C-2 之后）；B 线 40 天 full 的派生计数（v0.68.1 C3） |

新文：

> | 1 7a 计数与共同步长登记 | 勘误衔接记录（`records\ERRATA_BRIDGING_RECORD_v1_DRAFT.md`）批准，其中 #9 等价性结论与 #10 时间登记的用户原文已核（1859 第 24–35 行）；逐窗计数登记（`records\SEVENA_REGISTRATION_v1_DRAFT.md`）批准，其中 CL80 #21–#23 的用户原文已核（1859 第 70 行；#21 差异 C-02、C-03）、契约第 15 行 `eligible` 语义的差异待裁定；服务器只读扫描（`sevena\PROMPT_CL_v0_78_server_scan_DRAFT.md`，另批）及其汇总；第 2–5、1 批 `expected_set.json`（C-2 之后）；B 线 40 天 full 的派生计数（v0.68.1 C3） |

**第 76 行**

旧文：

> | 2 候选历史信息审计 | A1–A5 登记文本（`records\CANDIDATE_HISTORY_AUDIT_RECORD_v1_DRAFT.md`）批准；A5 的 10/28 19:00 用户原文待核。**A5 的实施（B1 补写、方案证明、dev-v1 残留验收、v0.85 对 783 项的确认）是否阻塞训练：待裁定**（附言第 23 行"是否允许 B1 实施与正式训练并行，等四门的依赖表和配置审查后另定"） |

新文：

> | 2 候选历史信息审计 | A1–A5 登记文本（`records\CANDIDATE_HISTORY_AUDIT_RECORD_v1_DRAFT.md`）批准；A5 的用户原文已核（1859 第 39 行，10/28 18:59:18）。**A5 的实施（B1 补写、方案证明、dev-v1 残留验收、v0.85 对 783 项的确认）是否阻塞训练：待裁定**（附言第 23 行"是否允许 B1 实施与正式训练并行，等四门的依赖表和配置审查后另定"） |

## v3 补充裁定来源（CL v0.93）

裁定：`RULINGS_2026-10-31_0948_conflict_rulings.md`（`f8c9cdcf6ac0f28b6862cc373e3989c694ca79c9bbd6526ad8f32893a4e3befe`），2026-10-31 09:48。

- C-06（第 53–54 行，逐字）：「删除"同种子开／关验证轨迹等价实测"这一关闭条件。改为检验无验证训练方案自身的重复性、无 dev 依赖和事后评估口径。」原草稿保留，本文件记录替代关系。
- C-07（第 56–61 行）：拆开规则、实现和冻结。「不能把这四项统一写成"规则待裁定"，也不能因为规则已定就写成实现已验收。」
- C-10（第 63–66 行）：只改 §3.3 门 4 的时点文字；具体方法未批准。
- 其余键未改；`RUN_CONFIG_TEMPLATE.json` 的 37 个待定字段未填值。

## v2 → v3 变更表（v2 `59a33ede7c1bd9b0608081b08962dbee6356ebf3afc4b67462ce472f5b1f71b4`；由脚本比对生成，其余行逐字未变）

**v2 第 1 行**

旧文：

> # 配置待裁定清单（v2；CL v0.93 由 CL v0.86 P2 派生；DRAFT_NOT_FROZEN）

新文：

> # 配置待裁定清单（v3；CL v0.93 由 CL v0.86 P2 派生；DRAFT_NOT_FROZEN）

**v2 第 3 行**

旧文：

> 状态：**DRAFT_NOT_FROZEN**。本清单只整理，不作裁定（提示 §0 第 22 行）。CL v0.93 从 v1 派生：只改状态栏与来源栏，追加「来源」小节和逐行变更清单；v1 原件不动；裁定日期取实际日期，不倒签；批准项仍全部未勾选。不填 `proposed_value`，「待裁定 / 待试跑」不改为已定值；「候选与后果」栏保留 v1 文字，状态以状态栏为准。配套文件：`RESOLVED_MODEL_CONFIG_v2_DRAFT.json`（四栏：`upstream_value` / `category` / `proposed_value` / `frozen_value`）、`TRAIN_PY_VALIDATION_REVIEW.md`、`LOCAL_ENV_REPORT.md`。

新文：

> 状态：**DRAFT_NOT_FROZEN**。本清单只整理，不作裁定（提示 §0 第 22 行）。CL v0.93 从 v1 派生：只改状态栏与来源栏，追加「来源」小节和逐行变更清单；v1 原件不动；裁定日期取实际日期，不倒签；批准项仍全部未勾选。v3 由 CL v0.93 按用户 2026-10-31 09:48 补充裁定（`RULINGS_2026-10-31_0948_conflict_rulings.md`（`f8c9cdcf6ac0f28b6862cc373e3989c694ca79c9bbd6526ad8f32893a4e3befe`））从 v2 派生，只改 C-06、C-07、C-10 相关处；v2 不动。仍是草稿，不等于训练门已签完。不填 `proposed_value`，除 0948 裁定的 #17、#18、#26 外「待裁定 / 待试跑」不改为已定值；「候选与后果」栏保留 v1 文字，状态以状态栏为准。配套文件：`RESOLVED_MODEL_CONFIG_v2_DRAFT.json`（四栏：`upstream_value` / `category` / `proposed_value` / `frozen_value`）、`TRAIN_PY_VALIDATION_REVIEW.md`、`LOCAL_ENV_REPORT.md`。

**v2 第 42 行**

旧文：

> | 26 | 验证与训练随机流耦合 | DataLoader 迭代器从全局 torch 生成器抽种（本机 torch 2.8.0 `dataloader.py` 第 699–703 行；1.12.1 第 652 行）；sanity check 缺省 2 步（本机 PL 2.1.4 `trainer.py` 第 396 行） | 开 / 关验证可能改变训练期 dropout 随机流；须入口实现后以同种子开 / 关验证实测 | 待实测（与 1357 第 8、10 行的关系：C-06） | 否 |

新文：

> | 26 | 验证与训练随机流耦合 | DataLoader 迭代器从全局 torch 生成器抽种（本机 torch 2.8.0 `dataloader.py` 第 699–703 行；1.12.1 第 652 行）；sanity check 缺省 2 步（本机 PL 2.1.4 `trainer.py` 第 396 行） | （v2 此处要求同种子开 / 关验证实测；已被 1357 第 8、10 行替代，原草稿保留，0948 第 54 行） | 开 / 关验证轨迹等价实测：不再作关闭条件（C-06 已关闭）；改为检验无验证训练方案自身的重复性、无 dev 依赖和事后评估口径：待实测 | 否 |

**v2 第 45 行**

旧文：

> | 29 | 参照与评分器 | CL80 `reference_predictors.py` / `ego_scorer.py`（草稿） | D1：评分实现落实"评分帧 21–50 全部有效"判据并加差异测试（附言第 29 行用户原文）；锚点帧无效时的 CV（CL80 #17）、最低可用性门用哪个集合（CL80 #18）、真实 H5 字段映射（CL80 #19）、参照最终冻结（CL80 #20）：待裁定 | 待裁定（#17、#18、#19 相关原文：1859 第 46–47、51–58、68 行；状态不改，见 C-07） | 否 |

新文：

> | 29 | 参照与评分器 | CL80 `reference_predictors.py` / `ego_scorer.py`（草稿） | D1：评分实现落实"评分帧 21–50 全部有效"判据并加差异测试（附言第 29 行用户原文）；CL80 #17 规则已定：按定义应锚点有效的 H5 中心若触发锚点无效，作为数据／映射异常停下，不普通剔除。CL80 #18 规则已定：比较用预登记历史可用性得到的 R；H5 必须覆盖整个 R，不取 R∩H；T 的覆盖和 T∖R 另报。CL80 #19：真实 H5 映射与接口验收未完成。CL80 #20：生产参照最终冻结未完成（0948 第 56–61 行） | 分项：#17、#18 规则已定（实现未验收）；#19、#20 未完成；D1 判据与差异测试待实现；审批归属按依赖表第 16 行，不后移 | 否 |

**v2 第 57 行**

旧文：

> - 开 / 关验证时训练轨迹是否一致（§1 #26）。

新文：

> - 无验证训练方案自身的重复性、无 dev 依赖和事后评估口径（§1 #26；替代 v2 的「开 / 关验证时训练轨迹是否一致」，0948 第 54 行）。

**v2 第 77 行**

旧文：

> | 3 训练配置 | 冻结规格 v0.68.1 §7 五项的用户签署；§1 全部"待核 / 待裁定 / 待试跑"项；运行入口实现与入口偏离登记；最终解析值核对；checkpoint 与恢复规则及其实现证据；参照与评分器（含 D1 的全帧判据与差异测试）；A1 成立证据（`TRAIN_PY_VALIDATION_REVIEW.md` §3）；batch size 试跑（另批）；CONFIG_LOCK_AUDIT（未生成） |

新文：

> | 3 训练配置 | 冻结规格 v0.68.1 §7 五项的用户签署；§1 全部"待核 / 待裁定 / 待试跑"项；运行入口实现与入口偏离登记；最终解析值核对；checkpoint 与恢复规则及其实现证据；参照与评分器（含 D1 的全帧判据与差异测试）；A1 成立证据（改为无验证方案自身的重复性、无 dev 依赖和事后评估口径，0948 第 54 行；`TRAIN_PY_VALIDATION_REVIEW.md` §3 原文的开 / 关验证要求已被替代，原文件不改）；batch size 试跑（另批）；CONFIG_LOCK_AUDIT（未生成） |

**v2 第 78 行**

旧文：

> | 4 STAT-INFERENCE | D1–D3 分段解释（`records\STAT_GATE_RECORD_v1_DRAFT.md`）批准；20 个预定运行格结果按 G1 / V1 规则的登记审阅；依赖情景非覆盖率 0.512 与"确认阶段前仍需处理依赖"保留为未解决（不写成已解决） |

新文：

> | 4 STAT-INFERENCE | D1–D3 分段解释（`records\STAT_GATE_RECORD_v1_DRAFT.md`）批准；20 个预定运行格结果按 G1 / V1 规则的登记审阅；依赖情景非覆盖率 0.512 与"确认阶段前仍需处理依赖"保留为未解决（不写成已解决）；v3 时点两层（0948 第 64 行）：针对已有元数据依赖风险的统计决策与登记在训练前完成，具体方法未批准；D2 诊断在训练后、confirmation 开放前；0.512 不是新增的训练否决阈值，也不被 G1 / V1 通过抵消 |

**v2 第 121 行**

旧文：

> | 26 | 随机流耦合 | 待实测 | 不变；C-06 | 1357 第 8、10 行 |

新文：

> | 26 | 随机流耦合 | 待实测 | 开 / 关验证等价实测不再作关闭条件；C-06 已关闭 | 1357 第 8、10 行；0948 第 54 行 |

**v2 第 124 行**

旧文：

> | 29 | 参照与评分器 | 待裁定 | 不变；C-07 | 1859 第 46–47、51–58、68 行；附言 86 第 29 行 |

新文：

> | 29 | 参照与评分器 | 待裁定 | 分项见 §1 #29；C-07 已按 0948 拆分 | 0948 第 56–61 行；1859 第 46–47、51–58、68 行；附言 86 第 29 行 |
