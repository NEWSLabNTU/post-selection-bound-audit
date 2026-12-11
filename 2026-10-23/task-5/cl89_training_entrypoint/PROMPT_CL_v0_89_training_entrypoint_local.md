# 执行任务 CL v0.89：AutoBot 训练入口与训练外壳——本地实现与测试（只本地）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.89：训练入口与训练外壳本地实现」。用户批准原文另存为批准附言并绑定。冲突时：批准附言 > 用户裁定记录原文（§1.1）> 本提示 > 一切草稿（§1.2–§1.3 中标 DRAFT 的文件）。建议新开本地会话执行。

目的：按用户 10/28–10/30 的裁定，实现正式训练用的入口与外壳，并完成本地能完成的测试；同时备好在服务器上闭合真实环境所需的只读环境读取工具与测试计划。本任务不连服务器、不用 GPU、不训练、不冻结配置。

## 0. 边界

- **只本地**：不 SSH，不以任何方式连服务器，不运行任何工具的服务器模式。不初始化 CUDA，不访问 GPU，不安装或升级任何包。`python -B` 运行，不产生 `__pycache__`。只在 `D:\Codex\2026-10-23\task-5\cl89_training_entrypoint\` 下新建文件；不改任何既有文件，包括 vendored UniTraj 源码、生产绑定的 `base_dataset.py`、CL80 / CL86 的草稿与裁定记录。
- **不改上游源码**：对上游行为的任何改变（不建验证集、换 checkpoint 回调、关外联、调度器适配等）只能在新文件中以包装、子类或显式参数实现，并逐条登记为入口偏离。
- **不替用户定研究参数**：§3 的「待裁定」项在代码中实现为必填字段，**没有缺省值**；运行配置里任一项仍为待裁定标记，入口拒绝训练（只允许测试模式在本地夹具上运行）。执行方不得为了让测试跑通而填入候选值。
- **不改数据定义**：读取只用生产绑定的 `base_dataset.py`（c190bd89…），不重排 agent / 槽位，不重算排序。若读 H5 需要新建缓存布局、软链接、复制或改写任何产物目录，停止并报告选项，不实现。
- **不改账本语义**：训练输出（checkpoint 等）能否用现有账本阶段表示，只做源码核对和报告；若需要新阶段、新状态或新的计费规则，停止并报告，不实现。
- **停止规则**：遇到需要改上游源码、放宽任何裁定、改数据定义或账本语义、或执行方无法确定的路径 / 版本 / 逻辑时，停下报告，不猜、不现场放宽。
- **措辞**：本地测试只能写「在替身 / 夹具上通过」；不得写「入口已验证」「可复现已证」「dev 零访问已证」。

## 1. 依据（先核全 SHA，任一不符即停）

### 1.1 用户裁定记录（原文逐字，最高优先）
`D:\Codex\2026-10-23\task-5\cl86_training_gate_prep\` 下：
- `RULINGS_2026-10-30_1357_training_config.md` 23f4994a9b0f4316d55bdfe56ebad551a40bab6a35ef4579c93b853f91b68d10
- `RULINGS_2026-10-30_1403_entrypoint_rules.md` d516e78159d0d75a4ed412b8e44a1f90f27c49e838e44c30ed5bf49a784e16ca
- `RULINGS_2026-10-30_1409_shell_lineage_coverage.md` c0c765c917187fb5aa491c8cb42c95be72d1d944fda8862446a6202a719260c0
- `RULINGS_2026-10-30_1417_closeout.md` 5d451fe198a3d100c070a1815adb5366381a6a3e9c0ac9857e7598e916fe0a53
- `RULINGS_2026-10-28_1859.md` 2a9855f766a591de96e3a901a2a3f8865b706f4b8088f210a894ba25dcbc7406
- `APPROVAL_NOTE_CL_v0_86.md` 6a9f4199d29215293fd87dfce6f62143c3e5fbd55e205093f9ed1f8009ac2212（第 21、23 行：固定 epoch、最后 epoch 为主检查点、A1 为实现方向、dev 最优只作密封补充）

### 1.2 审查与清单（DRAFT，只作定位，不作裁定）
- `cl86_training_gate_prep\CL86_REPORT.md` 1e580994b6f63526719ddd9dcc8f9f773806aa9d8a831d60ec0c6d9538e8cf88
- `cl86_training_gate_prep\config\TRAIN_PY_VALIDATION_REVIEW.md` e1d59f749fac01aebb10d1330b67c97042f48ec02775a2baee5d467fa033bce8
- `cl86_training_gate_prep\config\CONFIG_DECISIONS_PENDING.md` 4920fef8487062a484520056cc523c896072af43502581f2e2a1e0bbd68ad83e
- `cl86_training_gate_prep\config\RESOLVED_MODEL_CONFIG_v2_DRAFT.json` 143ce01561062537051596c8f29287f9192f041fe62efd51a715a2dd70010f29（其 `sources` 列出协议 V1.2 9e69eb48…、冻结规格 v0.68.1 8fec7d4c…、读取配置 c9986209…，按其中路径与全 SHA 核对）
- `cl86_training_gate_prep\config\LOCAL_ENV_REPORT.md` b1cc1fdd3b3f23b1056896cff575cba704033f0045a3010f50cbd8cb185c223c
- `cl80_local_prep\ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md` 180a388a6b952b9659e48c9788a476a76f0516db508b9ab790d106095c6cff08
- `cl80_local_prep\CHECKPOINT_AND_OUTPUT_RULES_DRAFT.md` a02ad5f3a10030dc956714bce50d491dcb2a5feb62ae29cf0d97a8330a0cd91f

### 1.3 源码（只读）
vendored UniTraj：`D:\Codex\NewsLab RTX5090\数据集\writer_adapter_2026-10-22\vendor\UniTraj\unitraj\` 下
- `train.py` 1e1cdb74b5c1899f4534b113a01a9f8538ef563579797a8db0d550de66fe96a8
- `models\autobot\autobot.py` 530427fcd5eb8cfcea9d8e0d27230457efa773accd5d19f6809b28b550068f30
- `models\base_model\base_model.py` 9022697c0418ec9ba38783c083bb61b30a646569b0d58f56ec5ace11102012eb
- `datasets\__init__.py` 0ddffa543add3c1a06ee38c84458b77fa8a63ab59ba89768874508c9e6e264c1
- `utils\utils.py` 93da18fef9d0fc1c66a14bc3e77f695f5a4e41318752aec25eeab3d6f6f61058
- `configs\config.yaml` 78211573b3ecc847cb02903a9e2f7aea014361e484e3aefaa534656c66feb7fc
- `configs\method\autobot.yaml` 86c649df5070b65aa7ad94f574cf79858c92d6c2d6d8a2e09ddfae33dea6771e

生产绑定的读取实现：`D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py` c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3。

账本与预算（只读，用于 §4.6 的核对）：`cl76_supplement_6_7\deploy\task_CL76_supplement_v1\ledger_client.py` 与 `shared_budget.py`，全 SHA 以 `cl83_driver_v4_1\PAYLOAD_MANIFEST_v4_1_DRAFT.json`（4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79）的 `code_files` 为准。

## 2. P1：裁定到实现的对照表（先交，再写代码）

交 `ENTRYPOINT_SPEC.md`：把 §1.1 每份裁定拆成逐条要求，每条给出「原文引用（文件 + 行）→ 实现机制 → 代码位置 → 测试名 → 本地能否闭合（能 / 只能替身 / 须服务器）」。不得把草稿里的候选写成要求。对照表须至少覆盖 §4 列出的全部机制；若某条裁定在实现上与另一条冲突，停下报告。

## 3. 必填而待裁定的项（实现为无缺省的必填字段）

运行配置 `RUN_CONFIG_TEMPLATE.json` 的每个字段写明：取值、来源（裁定文件 + 行，或「待裁定：CONFIG_DECISIONS_PENDING #n」）、谁读取它、对哪些测试有影响。下列项只建字段与校验，不填值：

- 设备与策略（#5：单卡 `auto` 还是上游 `ddp`）——它决定采样器类型与样本顺序，入口须在训练开始时把实际采样器类、`shuffle`、`drop_last`、`set_epoch` 调用写入运行记录；
- `use_cache` / `cache_path` / `train_data_path` / `max_data_num` 与各训练根的对应（#7、#9、#10、#12）；
- DataLoader worker 数（#6）；logger（#21）；`precision` 与 `float32_matmul_precision`（#22、偏离 #9）；`MultiStepLR(verbose=True)` 的适配方式（#23，只在服务器版本确认报错时才需要）；输出目录与写域（#1）；学习率是否随 batch 缩放（#14）；batch size（#15，试跑产出）；
- 种子：三个锁定种子是协议要求；字段只接受 20261006 / 20261007 / 20261008 之一，执行顺序待核。

已裁定、直接实现的项（引用 §1.1 原文）：不建验证集、`num_sanity_val_steps=0`、无任何依赖验证指标的调度 / 早停 / 选模；每个完成的 epoch 保存 checkpoint、`monitor=None`、不按 dev 指标淘汰（保存参数须对照绑定的 Lightning 版本核验，本地只能对照本机 2.1.4 源码作旁证，标「服务器版本待核」）；新训练 `ckpt_path=None`，不按修改时间自动恢复；固定 epoch；`remove_outliers=False` 显式写入（协议第 60 行）；agent / 槽位顺序不重排。

## 4. P2：实现（新文件，只在 `cl89_training_entrypoint\` 下）

### 4.1 入口 `train_entry.py`
- 模式：`train`（新训练）、`resume`（从登记的 checkpoint 续跑）、`segment`（固定短段，供两次独立运行比对；段长与批集合由运行配置给定，本任务不定值）、`test`（只在本地夹具上）。
- 启动时：核运行配置全 SHA 与命令行给定值一致；任一字段为待裁定标记即拒绝（`test` 模式除外）；记录实际解释器与全部相关包版本、关键源码文件 SHA、进程级环境变量。
- 数据集只构建训练集：不调用 `build_dataset(cfg, val=True)`，不构建 `val_loader`，`fit` 不传 `val_dataloaders`。配置中出现任何验证路径即拒绝。
- 训练期不得读取任何 dev 路径；入口内不出现 dev 路径常量。

### 4.2 严格确定性（1403 第 1 条）
- 开启 PyTorch 严格确定性模式；遇到不支持确定性的算子即报错停止，不降级为告警，不自行登记例外。
- 记录并固定：硬件与软件版本、精度、所有随机源（Python / numpy / torch / CUDA、DataLoader worker 种子与 `generator`）、采样器设置、该版本要求的进程级环境变量（例如 cuBLAS 的 workspace 设置，按实际版本文档核对后再写）。
- 种子在数据集构建前设置；`base_dataset.py` 第 528 行 `np.random.shuffle` 的调用顺序要绑定并记录（只设一次种子不等于绑定了调用顺序）。

### 4.3 样本身份清单与曝光表（1357 第 4 条、1403 第 3 条）
- 每个载入样本的身份 = 绑定的 H5 根 / 产物身份 + 记录键（键的确切来源由执行方从 `base_dataset.py` 读 H5 的分支核定并写明行号）。
- 生成有序清单，固定序列化方式并给出 SHA；按根与全局分别核对：无遗漏、无多余、无重复，计数 = Σ|H|；不只比总数或去重后的集合。
- `max_data_num` 必须 ≥ 各根 |H|，否则拒绝（成员随随机截断而变）。
- 每个 epoch 记录实际取到的样本身份序列，生成逐样本使用次数表，并与采样器 / `drop_last` / 分布式补齐规则逐项对照。成员与曝光两层分开登记。
- 真实成员核对只能在另批的真实数据读取中完成；本任务只用夹具验证实现。

### 4.4 checkpoint、RUN_LINEAGE 与恢复（1357 第 2 条、1403 第 2、4 条、1409 第 2 条、1417 第 2 条）
- 每个完成的 epoch 保存一次 checkpoint（含模型、优化器、调度器、全部 RNG 状态、epoch、global_step），先写临时文件，核 SHA 后再发布；只有发布并核对成功后，才向 `RUN_LINEAGE.jsonl` 追加完成行。
- `RUN_LINEAGE.jsonl` 只追加，每行至少含：run / branch 身份、epoch、global_step、checkpoint 路径与 SHA、**同一分支上一个完成的 checkpoint**、**本次运行的续跑起点**（两种关系分开记）。
- 主链：从单独追加的「选定叶子」决定行出发，沿续跑关系回溯，不用修改时间，不用每行可改的「主链」标记。叶子决定行只追加；更改选择须给出预先写明的恢复原因，不得依据 dev 分数。
- 机械检查器 `lineage_check.py`：无环；父 SHA 存在且相符；epoch 与 global_step 顺序合法；正式候选中 epoch 1–100 各恰好一次；链不完整时明确报告，不得声称「全部 100 个」。dev 最优的候选集 = 已核主链上每个 epoch 一个 checkpoint；主检查点 = 主链最后一个 epoch。未登记的文件不进入评估集合。
- 恢复：只接受 `RUN_LINEAGE` 中登记的 checkpoint，须给出路径、SHA 与运行身份；只在 epoch 边界恢复。

### 4.5 checkpoint 预算守卫（1403 第 4 条、1409 第 2 条）
- 保存前核：本任务预留的剩余额度，以及实时全局可用空间与 4 TB 下限；两者都须足够容纳下一次保存（含临时文件与发布时两份并存的峰值）。不足即停止训练，不自动扩容，不删除已登记保留的 checkpoint。
- 保存后核实际占用（逻辑字节与分配字节分开），与预算比对并记录。
- 预算数值由运行配置给定，本任务不定值。

### 4.6 训练输出与现有账本的关系（只核对，不实现）
- 读 `ledger_client.py`、`shared_budget.py` 源码，报告：现有阶段（scenes / autobot_h5 / wayformer_h5）能否表示训练输出的预留、临时写入、替换、恢复与计费；若不能，列出需要用户裁定的选项。不改账本，不新增阶段。

### 4.7 读访问限制外壳（候选，1409 第 1 条、1417 第 1 条）
- 只作候选实现，标 `CANDIDATE`，不替换旧生产外壳，不部署。
- worker 以干净状态启动，在读取数据、创建线程或子进程之前施加 Landlock 读规则；检查继承的文件描述符等资源。白名单逐个列出实际训练根和必要依赖路径，不允许包含 dev 的公共父目录，不在现场放宽到项目根。
- 拒绝测试用白名单外的合成哨兵文件：先证明它存在且可读，再证明受限进程打不开它。不读取任何真实 dev 数据。
- 报告用语：「记录的规则集 + 拒绝测试 + 源码 / 输入清单」是候选证据组合，不得称为全程访问审计。实际 ABI（服务器为 ABI 4，内核 6.8.0）下能否记录拒绝事件，只报告已知事实。

### 4.8 运行比对工具 `compare_runs.py`（1403 第 1 条、1409 第 3 条）
- 两次独立运行逐项比较：样本身份与顺序；初始模型状态逐张量逐位；逐步未舍入的损失（按二进制精确比较）；指定检查点处模型、优化器、调度器、RNG 状态逐张量。不用 epoch 平均损失或整文件 SHA 代替。
- 每次比对附覆盖清单：输入形状、agent / mask 分支、优化器状态首次创建、checkpoint 保存 / 恢复、与确定性相关的算子路径、存在时的末尾不满批；未覆盖项单列。结论只写「在本绑定环境与本测试范围内复现」。

### 4.9 入口偏离登记 v1
交 `ENTRYPOINT_DEVIATION_REGISTER_v1_DRAFT.md`：在 CL80 草稿 #1–#14 的基础上，逐条写明本实现采用的机制、对应裁定原文（若有），以及仍待裁定的部分；新增偏离按同样格式追加。

## 5. P3：测试（本地）

- **纯逻辑单元测试**（可在本机 Python 完成）：配置必填与待裁定拒绝；SHA 不符拒绝；验证路径出现即拒绝；身份清单（遗漏 / 多余 / 重复 / 计数不符各一个反例）；`max_data_num` < |H| 拒绝；曝光表与采样器规则对照；RUN_LINEAGE 检查器（环、父 SHA 缺失、epoch 重复、跳号、叶子更改无预写原因各一个反例）；按修改时间恢复被拒；预算守卫（预留不足、全局空间低于下限、两份并存峰值超额各一个反例）；比对工具（逐位相同、单步损失末位不同、某张量不同各一例）。
- **替身集成测试**：本机没有 h5py、hydra、与服务器同版本的 Lightning（`LOCAL_ENV_REPORT.md` §1）。只能用替身走通入口的控制流（不建验证集、不传 `val_dataloaders`、checkpoint 回调参数、lineage 写入顺序），结论标「不覆盖真实 H5 读取 / 真实 Lightning 版本 / GPU」。
- **WSL**（若可用）：Landlock 候选的合成哨兵拒绝测试；记录 WSL 内核版本与 Landlock ABI，并注明与服务器（6.8.0 / ABI 4）不同之处。
- **不在本任务内**：真实 H5 读取、真实 Lightning 下的训练循环、确定性两次运行、续跑测试、里程碑测试、完整一个 epoch。这些列入 §6 的服务器测试计划。

## 6. P4：服务器侧准备（只写文件，不运行）

- `SERVER_ENV_READ_PLAN.md` 与只读读取工具（stdin 脚本 + 本地 runner，含夹具测试，不运行）：读取训练解释器 `unitraj_cu128` 的包版本（只读元数据）、相关 Lightning / torch 源码文件 SHA（trainer、ModelCheckpoint、分布式采样器注入、DataLoader）、服务器上 vendored UniTraj 与 `base_dataset.py` 的位置与 SHA、各训练根产物目录布局（只列名字与大小，不读内容）。不初始化 CUDA，不用 GPU，不写服务器文件。是否允许 `import torch` 读版本，由用户在该次批准中决定，工具两种方式都备好。
- `SERVER_TEST_PLAN.md`：按顺序列出须分别批准的服务器步骤及各自的写域、时长上限、停止条件和判据——环境只读读取；入口在真实环境下的无 GPU 冒烟（如需要）；固定短段两次运行比对；续跑测试；学习率里程碑测试；完整一个 epoch 的集成验收（在短试跑确定 batch size 与资源之后，于拟定冻结配置下进行，测实际曝光、时长、显存与内存峰值、含恢复状态的 checkpoint 大小）。注明：C-2 运行期间轮询会定时 SSH，服务器读取的时间安排由用户决定。

## 7. 交付（交付后停）

`cl89_training_entrypoint\REPORT.md`，内容：
- 依据核对结果；裁定 → 实现 → 测试的对照（`ENTRYPOINT_SPEC.md` 摘要）；
- 全部新文件及其 SHA；
- 测试结果，每条注明「纯逻辑 / 替身 / WSL」及未覆盖项；
- §4.6 账本核对结论与需要用户裁定的选项；
- 偏离登记 v1 摘要；
- 仍待裁定项清单（按「阻塞服务器测试 / 阻塞 GPU 试跑 / 阻塞正式训练」分组）；
- 服务器读取工具的 stdin SHA（未运行）。

本任务不连服务器、不部署、不用 GPU、不训练、不冻结配置。
