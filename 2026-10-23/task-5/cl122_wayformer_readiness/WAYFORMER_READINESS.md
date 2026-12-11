# CL122：Wayformer 准备度盘点与最快路径（本地只读）

- PROMPT：`PROMPT_CL122_wayformer_readiness_local.md`，SHA256 `9d459bbaa8d21e7d47cd3a699e1963ce4f7ad9599c56fb06901443957c92653d`（开工前实测，一致）。
- 范围：只读本机文件，只写本目录。没有任何 SSH 或服务器操作，没有运行训练、数据转换或 H5 构建，没有安装软件包，没有修改已有目录中的文件。
- 记号：
  - `T5` = `D:\Codex\2026-10-23\task-5\`
  - `PROT` = `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`（SHA `9e69eb48…c9583`）
  - `RCF` = `T5\plan_2026-10-31_first_training\RESEARCH_CLAIM_FRAMEWORK_v1.md`（SHA `71277e0a…79150`）
  - `S2B` = `D:\RTX5090\S2B_logs\S2B_MINI_PIPELINE_2026-10-17.md`（SHA `06bb09df…d7772`，10/17 在 243 上的 mini 实测）
  - `U` = `T5\readonly_consumer_binding_20261026\originals\project\unitraj\`（10/26 从 243 项目目录只读取回的 UniTraj 源码；HOST_FINGERPRINT 为 10.4.42.243）
  - `U2` = `T5\readonly_selected_model_imports_20261026\originals\unitraj\`（同日、同主机的补充取回）
  - `R11` = `T5\cl117_port_entry\rev11\src\`（CL117 进行中的 rev11，`train_entry.py` 当前 SHA `a93c6010…71592`，**未冻结**）
- 标注：**【估计】** = 按已有实测换算，不是实测；**【待核】** = 本机材料不足以确定；**【倾向】** = 我的意见，不是裁定。

---

## 0. 一页结论

1. **数据、入口、工具三条线都缺，硬阻塞是 H5 和构建工具。** Wayformer 训练 H5 和 dev H5 都不存在。现有 H5 构建驱动写死了 `autobot_h5` 阶段和 AutoBot 的 writer（`T5\cl83_driver_v4_1\serial_driver.py:86, 850, 961`），不能直接用来构建 Wayformer。
2. **依赖不是阻塞项。** Wayformer 的导入链（`wayformer_dataset.py` → `base_dataset.py`；`wayformer.py` → `base_model.py`、`wayformer_utils.py`）不经过 natten。rev10/rev11 的 route 方式可以照搬。新增的第三方依赖只有 `einops`：10/17 时 `unitraj_cu128` 环境里已装 `einops==0.8.2`。拷到 139/241 的副本中是否同样存在，【待核】。
3. **协议有一条比工程更早的门槛：** PROT §2.6 第 106–113 行规定，两个模型的训练缓存按"构建→训练→完成 dev 研究→批准删除旧 train H5→再构建下一模型"的顺序生命周期处理。在 AutoBot 还在训练时构建 Wayformer 训练 H5，**无论放在哪台机器上，都需要用户裁定或登记偏离**（见第 6 节 R1）。
4. **空间：在 243 上构建可行，但余量很薄。** 按 mini 实测比例，Wayformer 每样本约 1.513 MB，是 AutoBot 的 2.21 倍。705,832 个训练样本约 1.07 TB【估计】。如果像 AutoBot 一样"先构建、再按训练顺序重写"并保留两份，就是约 2.14 TB【估计】；加上 dev H5 约 0.05 TB【估计】，离 `wayformer_h5` 阶段上限 2.25 TB 只差约 0.06 TB。
5. **GPU：Wayformer 需要基本独占一张 32 GB 卡。** 训练峰值为已分配 26,583 MiB / 保留 27,832 MiB，`nvidia-smi` 看到约 28.5 GB（S2B:37、:351、:372）。所以它不能和 AutoBot 同卡运行。243 的卡正被 seed 1 和他人占用。候选只有 139 的单卡和 241 的 GPU1，这两张卡也正是 AutoBot 迁移计划要用的卡。
6. **最快路径【估计】：** 用户当天裁定后，约 7 天可以启动 Wayformer seed 1；考虑逐项审批的节奏，现实是 10–14 天。关键路径是"裁定 → 场景传输与 Wayformer 构建工具 → 固定样本门与 1 批 pilot → 全量构建 → 训练顺序重写 → 入口服务器测试 → 启动"。其中本地工具与入口开发可以和 AutoBot 工作完全并行。场景传输会读 243 的机械盘，和 seed 1、CL118 争用。

---

## 1. 已登记的要求

| # | 要求 | 内容 | 出处 | 状态 |
|---|---|---|---|---|
| 1.1 | 角色（协议原文） | "Wayformer：主确认模型。" "AutoBot：主确认模型。" | PROT:127–128 | 协议 V1.2 冻结文本 |
| 1.2 | 角色（研究框架） | "AutoBot 为唯一主确认研究，98.75% 同时区间"；"Wayformer 为预登记次要复现，在 AutoBot 揭盲前锁定" | RCF:68–69。该批细节在 RCF:66 标为**"据既有记录，原文待绑定"**；RCF:72 写明 15:52 的决定"不追认未读到的历史裁定" | **与 1.1 冲突，原文未绑定**（见 R2） |
| 1.3 | 执行顺序 | "AutoBot（K=14）先；Wayformer（K=31）按同一已冻结协议在其自身 H5 上重做一遍（不改问题）" | `T5\cl70_stage2_protocol\STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md:29` | v0.70 草稿，标"[已登记]" |
| 1.4 | 结论边界 | "AutoBot 与 Wayformer 不同 → 结论依赖模型，收窄范围；不能归因于架构" | RCF:104；v0.70:95 | 已裁定（RCF 第 6 节） |
| 1.5 | 次要分析 | ρ(H_d, U_{m,p,d})，m ∈ {WF, AutoBot}；"没有运行的模型，不能为了凑齐 6 项临时加实验" | RCF:79、:87 | 候选来源未冻结 |
| 1.6 | K | "Wayformer：`K=31` 个非目标 agent（配置总槽位32，含目标）" | PROT:136；`T5\cl93_registration_fill\SEVENA_REGISTRATION_v2_DRAFT.md:20–22`（`MODEL_K = {"wayformer": 31, …}`） | **已冻结** |
| 1.7 | 训练锚点与目标 | 两模型使用相同的原始训练锚点，各自生成原生缓存（PROT:61）；s\*=2 秒，69,149 个训练锚点，"AutoBot 和 Wayformer 各 705,826 个目标" | PROT:57–61；`T5\cl93_registration_fill\ERRATA_BRIDGING_RECORD_v2_DRAFT.md:57`（引 `task_E\v0_7\DECISION_RECORD.md`） | 已冻结；Wayformer 一侧的实际构建尚未核过 |
| 1.8 | 训练目标与配置 | 全部通过 `trajectory_filter` 的 VEHICLE；`remove_outliers=False` 明写 | PROT:59–60 | 已冻结 |
| 1.9 | H5 预算 | "Wayformer 当前活动的 train+development H5：2.25 TB"；`/mnt/disk1` 最低空闲 4.00 TB；十进制字节，守住硬上限 | PROT:102、:104、:121 | 已冻结（硬上限） |
| 1.10 | 缓存生命周期 | 两模型训练缓存"不得默认同时长期保留"；顺序为构建→训练冻结→dev 研究→长期保留项→逐项批准删除 train H5→"再构建下一模型缓存" | PROT:106–115 | **已冻结，直接约束 Wayformer 的开工时点**（R1） |
| 1.11 | 种子 | "三个已锁定种子20261006/20261007/20261008分别评估后平均，不集成、不选优"（B 线语境） | PROT:267；`STAT_INFERENCE_REGISTRATION_V1.md:96` | 已登记 |
| 1.12 | 种子的含义 | "三种子是三次完整训练还是冻结 checkpoint 下仅选择器三种子：须与协议的数据流图逐层标明，不能混写" | `NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\TRAINING_CONFIG_DRAFT.md:34` | **待定**（AutoBot 一侧按三次完整训练执行：`T5\cl107_formal_v3\GATE3_SIGNOFF_RECORD_v3_DRAFT.md:22`，"后续种子 20261007、20261008 另行运行"） |
| 1.13 | 种子顺序与数据顺序 | 20261006 先行，另两种子是明确的待完成项（`T5\cl86_training_gate_prep\RULINGS_2026-10-28_1859.md:44` 第 2 点）；三个预测器种子统一采用顺序 A；D2 未裁定 | `T5\plan_2026-10-31_first_training\RULINGS_2026-11-08_1100_order_D1.md:8` | 1100 的裁定字面上针对"三个预测器种子"，没写是否包括 Wayformer【待核】 |
| 1.14 | 最低可用性门 | 训练、恢复续训、确定性评估；重复前向轨迹差 ≤1e-5 m、分数差 ≤1e-6；dev matched 上优于常速度参照 | PROT:141–152 | 已冻结；对每个正式 checkpoint 适用 |
| 1.15 | 训练配置冻结 | "模型和训练超参数……将在训练前另行冻结。模型导入策略……commit和本地patch必须一并登记" | PROT:152 | 对 Wayformer **全部待定** |

### 1.16 训练配置项：哪些已冻结、哪些待定

| 项 | Wayformer 现值或候选 | 状态与出处 |
|---|---|---|
| K / `max_num_agents` | 31 / 32 | 已冻结（PROT:136；`U\configs\method\wayformer.yaml:34`） |
| `remove_outliers` | False | 已冻结（PROT:60） |
| 训练锚点与目标集合 | 与 AutoBot 相同（705,826 个目标） | 已冻结（1.7） |
| 训练期不用验证（A1）、每个 epoch 存 checkpoint、`monitor=None`、`ckpt_path=None` | AutoBot 已按此执行 | `T5\cl86_training_gate_prep\RULINGS_2026-10-30_1357_training_config.md:8–16`。裁定文字没有限定模型，**是否自动适用于 Wayformer【待核】** |
| `max_epochs` | 上游 yaml 为 150（`wayformer.yaml:23`）；AutoBot 冻结为 100 | **待定**。1859:44 的"固定 100 epoch"是 AutoBot 上游抄录值。Wayformer 的调度器把 `epochs=150` 写死在代码里（`U\models\wayformer\wayformer.py:190`），见 R4 |
| optimizer / scheduler | `AdamW(lr=config.learning_rate, eps=1e-4)` + `OneCycleLR(max_lr=2e-4, steps_per_epoch=1, epochs=150, pct_start=0.02, div_factor=100, final_div_factor=10)`，按 epoch 步进 | 上游代码（`wayformer.py:187–193`；S2B:365 有解读）。yaml 里的 `learning_rate_sched`、`scheduler: multistep` 不生效。**待登记** |
| `learning_rate` | yaml 为 1e-4，但构造 OneCycleLR 后初始 lr 实为 2e-6 | 待定（R4） |
| train batch | yaml 为 128；S2B 在 batch 128 下实测显存 26.6/27.8 GB | 待定；仅有 mini 先验（`TRAINING_CONFIG_DRAFT.md:19–20`） |
| eval batch | 512 已 OOM；128 可运行 | 先验（S2B:35、:345） |
| 精度 | `float32_matmul_precision='medium'`：GPU 上 304 步全部有限；CPU 上第 0 步间歇出现 NaN | 先验；正式 GPU pilot 仍须做梯度门控（`TRAINING_CONFIG_DRAFT.md:20`；S2B:21、:38、:381） |
| workers | AutoBot 为 4（`RULINGS_2026-11-08_1104_workers4.md:19`） | Wayformer 待定；每样本字节约 2.2 倍，需重测 |
| 数据顺序 | AutoBot 为 A（固定、按根分块） | Wayformer 待定（见 2.2 与 R6） |
| seed 1 | 20261006 | 按 1.13 推定；是否适用于 Wayformer【待核】 |
| 导入方式、chain 文件 SHA、环境例外 | 无 | 待定（第 4 节） |
| checkpoint 输出预算 | 单个 ckpt 182,640,606 B（S2B:351） | 待定；100 epoch 全存约 18.3 GB，150 epoch 约 27.4 GB【估计】 |

---

## 2. 现有与缺失清单

### 2.1 总表

| 项 | 状态 | 事实 | 出处 |
|---|---|---|---|
| ScenarioNet 训练与 dev 场景 | **已有**（只在 243） | 共享层，与模型无关。账本 `scenes` 已提交 435,265,761,280 B（1,990 个产物）；其中 dev 场景目录 `task_D_dev_anchors_2026-10-23_v1` 为 2,919 个文件、11,124,757,221 B。训练场景约 424.1 GB 是本机减法【估计】；`du -sb` 实测【待核】 | `T5\cl60_readonly_checks\FINDINGS.md:212–218, 275`；PROT:88 |
| 训练锚点与目标身份（A） | **已有** | 两模型共用一套资格名单，`wayformer_predicted_targets` 与 AutoBot 精确相同 | `数据集\research_execution_2026-10-23\task_A\docs\PRODUCTION_CALL_AUDIT.md:36`；1.7 |
| Wayformer 训练 H5 | **缺失** | 账本阶段 `wayformer_h5`：上限 2.25e12，已提交 505,462,784 B（1 个产物，身份【待核】，体量远小于正式 H5，推测是 pilot），预占 0 | `T5\cl83_4_preflight\PREFLIGHT_REPORT.md:189`；`T5\cl102_postrun\LEDGER_RESTART_REPORT_attempt_01.md:54`；`FINDINGS.md:276` |
| Wayformer dev H5 | **缺失** | 训练开始前不需要（A1：训练期不读 dev），但最低可用性门、dev 研究前需要。AutoBot dev-v1 有 783 个 ego 缺口（`FILTER_SILENT` 769，`EXCEPTION_IN_NATIVE_LOG` 14），共用 `BaseDataset` 过滤，Wayformer 很可能有同样的缺口【待核】 | `T5\cl75_driver_v4\SERIAL_RUN_REPORT_v4.md:62–66`；`GATES_SIGNOFF_RECORD_v1.md:18–21` |
| Wayformer 固定样本门 | **缺失（已推迟）** | "run only the fixed Wayformer sample gate…: 292 training identities exactly equal A, plus 8/8 scene-level SDC-to-ego-track mappings. Wayformer needs its own fresh reservation/output" | `数据集\research_execution_2026-10-23\task_D_v0_15_…\reports\CLOSE_HELD_ASSESSMENT.md:92`；v0_23、v0_24 报告："Wayformer … deferred until before its H5 stage" |
| H5 构建驱动与 writer | **缺失（AutoBot 专用）** | v4.1 驱动的 `CODE_FILES` 含 `run_full_autobot_h5.py`；`stage='autobot_h5'` 写死；未来字节只按 `autobot_h5` 计 | `T5\cl83_driver_v4_1\serial_driver.py:86, 302, 850, 961, 1104` |
| S0 provenance（槽位记录） | **待核** | AutoBot 用 `base_dataset_provenance.py`，记录槽 0 为目标、槽 1–14 为非目标；Wayformer 需要槽 1–31 | v4.1 `CODE_FILES`；v0.70:27 |
| 训练顺序重写工具 | **已有（逻辑通用，参数待改）** | `repack_h5.py` / `verify_repack.py` 按清单复制 group，与模型无关；但清单与根表是 AutoBot 的 | `T5\cl104_repack\REPORT_CL104.md` 第 2 节 |
| 入口 route | **缺失** | rev10 与 rev11 都只接受 `model_name == 'autobot'`（`R11\train_entry.py:65, 91–94, 306–307`）；chain 文件清单只列 AutoBot 文件（:69–70）；优化器检查要求 Adam + MultiStepLR（:195, :221–236） | 第 4 节 |
| 依赖：natten | **不需要** | Wayformer 链不导入 natten；natten 只在整包 `unitraj.models` 初始化时经 FMAE 被拉进来，route 方式绕开了它 | `U\models\wayformer\wayformer.py:1–8`；`U2\models\wayformer\__init__.py`（0 字节）；`U\datasets\wayformer_dataset.py:1`；`T5\cl98_server_test_d0_tools\T0T1_REPORT_CL_v0_98.md:24`；`cl120_port_probe_241\REPORT_CL120.md:258–259` |
| 依赖：einops | **已有（10/17）／拷贝副本待核** | `U2\models\wayformer\wayformer_utils.py:5` 写 `from einops import rearrange`。10/17 在 243 上 `unitraj_cu128` 的 pip freeze 有 `einops==0.8.2`（`D:\RTX5090\S2B_logs\server_logs\logs\unitraj_cu128_pip_freeze_stageB4_after.txt:29`，SHA `0f4ca0ce…`）；同一份文件中 torch 为 2.11.0+cu128、PL 为 2.6.6，与正式环境一致。S2B:147–159 的缺失模块静态扫描也没有 einops。CL118 拷到 139、CL116 拷到 241 的副本里是否存在，以及当前 243 环境是否与 10/17 相同，**【待核】** | 同左 |
| 其余依赖 | **已有** | `base_model.py` 需要 `pytorch_lightning`、`wandb`、`unitraj.utils.visualization`，与 AutoBot 链相同，rev10 已经走通 | `U\models\base_model\base_model.py:1–9`；`T1R2_REPORT_CL_v0_98.md:3` |
| 服务器上的 Wayformer 源码身份 | **待核** | 本机副本来自 243 的 `project` 目录。训练用的是 `isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`（CL121 stderr）。AutoBot 链的 `base_dataset.py`（`c190bd89…`）、`models/__init__.py`（`b9f44e55…`）两边 SHA 相同；Wayformer 文件在训练副本中的 SHA 没有读过。本机 SHA：`wayformer.py` `98c0ea8b…`，`wayformer_utils.py` `c77e50ce…`，`wayformer_dataset.py` `d2bb739f…`，`wayformer.yaml` `eecbb007…` | 本次本机计算 |
| 显存 | **已知，有硬约束** | 10/17 实测：训练峰值已分配 26,583 MiB / 保留 27,832 MiB；`nvidia-smi` 进程占用 28,460 MiB；batch 128 验证峰值约 21.9 GB。需基本独占一张 32 GB 卡 | S2B:37、:351、:372 |
| 每样本缓存 | **已知（mini 比例）** | Wayformer 约 1.513 MB/样本，AutoBot 约 0.685 MB/样本（mini train+val：Wayformer 54,601,312,325 B，AutoBot 24,720,018,809 B）。读速诊断另测得 Wayformer 缓存约 1.44 MB/样本、每 batch 约 184 MB。AutoBot 正式 H5 实测为 684,253 B/样本，与 mini 吻合 | `数据集\pretraining_readiness_2026-10-21\GOOGLE_DOC_APPEND_DRAFT.md:63`；S2B:441；`REPORT_CL104.md:77` |
| 数据顺序方案 | **待核／待裁定** | 见 2.2 | — |
| 本地预算模式 | **已有于 rev11（未冻结）** | `LocalBudgetBackend`：固定配额 + 磁盘下限，启动前和每次保存前后检查，不够就停 | `R11\entry_budget.py:139–205, 323, 485–487`；`R11\entry_config.py:202–206`；`cl117_port_entry\RULINGS_2026-11-10_0100_port_choices.md:12` |
| 入口阶段名 | **待改** | `STAGE_NAME = 'autobot_training'` | `R11\entry_config.py:36` |
| 常速度与简单多模态参照、评分器 | **部分已有** | F3 评分器已对照过 Wayformer 的输出坐标系（`wayformer.py:145–182`）；真实 H5 字段适配没有做 | `T5\cl100_f3_scorer\REPORT_CL_v1_01.md:41–46` |

### 2.2 顺序 A 是否同样适用

- **规则本身可以照用。** A 的定义是：在种子 20261006 下，构建数据集时对每个根执行一次 `base_dataset.py:528` 的 `np.random.shuffle`，按根依次拼接，每个 epoch 相同（`T5\cl107_formal_v3\DEVIATION_TRAINING_ORDER_A.md` 第 1 节；`REPORT_CL104.md` 第 1 节）。这一路径是 `BaseDataset` 的公共代码，Wayformer 走的也是它（`wayformer_dataset.py` 只继承 `BaseDataset`）。
- **得到的顺序是否与 AutoBot 的 manifest `3ffda6be…` 在样本身份上一致，没有核过。**
  - 排列只取决于随机状态和每根的长度。如果 Wayformer 每根的 `file_list.pkl` 键序与 AutoBot 一一对应（同场景、同处理次序），身份顺序就会相同。
  - 但 group 名带 batch_id（`STAGE1R2_REPORT.md` §6.7 `naming_trace`），Wayformer 的根名或键名可能不同。另外，class I 条目（6 个）是否在 Wayformer 中同样出现，也未知。
  - 结论：顺序 A"规则同样适用"可以直接登记；"身份顺序与 AutoBot 相同"【待核】，构建后用身份映射核一次即可（不影响训练，只影响模型间可比性的表述）。
- **物理布局：** AutoBot 为了顺序读，把 H5 按训练顺序重写了一遍（`RULINGS_2026-11-06_1157_repack.md`）。Wayformer 每 batch 约 193.7 MB（128 × 1.513 MB）【估计】，在机械盘上更依赖顺序读，所以同样需要重写。代价是空间（第 3 节）。
- **D2 未裁定**（1100:8）：另外两个种子是否共用数据顺序种子。Wayformer 的 seed 1 不受影响。

---

## 3. 构建 Wayformer 训练 H5 的路径比较

### 3.1 共同的估计基础（全部是【估计】）

- **样本数：** 705,832（20 根键总数，`DEVIATION_TRAINING_ORDER_A.md` 第 2 节）。
- **字节：** AutoBot 重写后的 20 根实测合计 481,355,460,738 B（`T5\cl115_port_prep\REPORT_CL115.md:72–97`）。乘以 mini 比例 1.513/0.685 = 2.209，得 Wayformer 训练 H5 约 **1.063 TB**；按 705,832 × 1.513 MB 计约 **1.068 TB**。
  - dev H5：AutoBot dev-v1 为 22,508,087,979 B（`SERIAL_RUN_REPORT_v4.md:117`），乘以 2.209 约 **49.7 GB**。
  - 正式 pilot 必须实测，替换这一比例（PROT:82–83）。
- **CPU 与时间：** 取 CL75 第 9–20 批的串行实测（单 writer，`memory.peak` 打到 12 GiB 上限；`SERIAL_RUN_REPORT_v4.md:105–116`）：
  - 12 批 434,134 个样本、297,056,515,335 B；WRITE 合计 25,649 s，EXPECT 10,231 s，VERIFY 2,599 s；驱动墙钟 2026-10-28 14:58:19 → 10-29 02:22:04 = 41,025 s。
  - 换算：每样本墙钟 0.0945 s；WRITE 约 16.9 样本/s、11.6 MB/s。可见 writer 受 CPU 限制，不受磁盘限制。
  - **AutoBot 705,832 个样本串行约 18.5 h。** Wayformer 每样本的地图容量更大（`max_num_roads` 384 对 256，`max_points_per_lane` 30 对 20：`wayformer.yaml:36–37`、`autobot.yaml`），字节是 2.21 倍。用"耗时不变"到"耗时与字节同比"作为区间：**Wayformer 串行约 18.5–41 h**。
  - 若能并行 k 个 writer（受内存限制：AutoBot 每个 writer 打到 12 GiB；S2B:256 中 Wayformer 64 场景重建的整组 RSS 峰值 12.6 GB），大约除以 k。139 可用内存 49（单位未标，按 GiB 读），只够约 3 个；241 可用 67，约 4–5 个。
- **训练顺序重写：** CL104 对 AutoBot 的估计是读前 SHA 约 2,000–2,600 s，按顺序复制约 16,519–31,200 s，核对再加约 2 个 SHA 遍历和一遍随机读（`REPORT_CL104.md:80–84`）。按 2.2 倍字节放大，Wayformer **约 15–30 h**。
- **传输：** 都受 243 机械盘限制，因为场景只在 243 上。CL116 实测 0001 根 10.76 GB 时为 23,517,246 B/s（`REPORT_CL116.md:517`）；裁定背景写"10–24 MB/s"（`RULINGS_2026-11-10_0017_redirect_to_139.md:3`）。三台都是 1 Gbps 网卡（`REPORT_CL114.md:361–367`），网络不是瓶颈。
  - 场景约 435 GB：5.1–12.1 h。场景是数万个小 pkl，rsync 的小文件开销可能更慢【待核】。
  - Wayformer H5 约 1.07 TB：12.6–29.7 h。

### 3.2 比较表

| | (a) 在 243 上构建 | (b) 场景拷到 139，在 139 上构建 | (c1) 场景拷到 241，在 241 `/home` 上构建 | (c2) 在 243 构建后把 H5 拷到 GPU 主机 | (c3) 照协议生命周期等待 |
|---|---|---|---|---|---|
| 需要搬运的数据 | 0（构建阶段）；但 243 的卡被占用，**训练前仍要把 H5 搬走**，约 1.07 TB（如果先重写，约 1.07 TB 的有序副本） | 场景约 435 GB（账本数）；环境、仓库、代码已在 CL118 的 25 项里（`PROMPT_CL118…:7`） | 场景约 435 GB；环境副本已在 241 `/mnt/evo`（CL116 第一项 `END`，`REPORT_CL116.md` 状态读取 #3） | 约 1.07 TB | 0 |
| 构建工作量 | 串行 18.5–41 h；243 的 CPU 核数与可用内存本机无读数【待核】 | 串行 18.5–41 h；Ryzen 9 9950X，32 线程，可用内存 49 → 并行约 3 个，**约 6–14 h** | 串行同左；24 核，可用内存 67 → 并行约 4 个，**约 5–10 h** | 同 (a) | 同 (a)，但在 AutoBot 研究完成之后 |
| 磁盘 | `/mnt/disk1` 11/09 可用 6,713,077,075,968 B（`REPORT_CL115.md:50–55`），扣 4 TB 底线后余 2.71 TB。两份 H5 + dev ≈ 2.19 TB → 余约 0.5 TB；`wayformer_h5` 阶段 2.19/2.25 TB，只余约 0.06 TB | `/mnt/wd` 在 CL118 启动时可用 3,335,403,253,760 B（`REPORT_CL118.md:155–160`），CL118 写入约 491 GB 后约 2.84 TB；场景 0.435 + 两份 H5 2.14 + dev 0.05 + ckpt 0.02 ≈ 2.65 TB → **余约 0.2 TB**。`/mnt/wd` 为 1777 共享目录，他人约占 2.4 T | `/home`（sdb，7.3 T 机械盘）可用 4.2 T（`REPORT_CL114.md:304–312`）→ 余约 1.5 TB；`/mnt/evo` NVMe 只有约 0.54–0.66 TB 且被他人以约 65 GB/h 写入，放不下 | 243 端同 (a)，目标端同 (b)/(c1) | 按生命周期删除 AutoBot train H5 后再建，空间最宽 |
| 对 seed 1 的影响 | **最大**：构建读场景、写约 1–2 TB，与 seed 1 同在 sda 机械盘；seed 1 已经是读盘受限（等数据 0.594 s 对计算 0.381 s，`REPORT_CL121.md:112`）；同时争用 CPU | 传输期间读 243 盘 5–12 h；其后无影响 | 同 (b) | 构建期同 (a)，另加 12.6–29.7 h 传输读盘 | 无 |
| 对 CL118 的影响 | 无直接冲突；但 CL118 也在读 243 盘 | 应排在 CL118 完成之后（避免两路同时读 243，`PROMPT_CL118…:13` 的同一理由）；还要和 AutoBot 在 139 上抢磁盘和唯一一张 GPU | 应排在 CL118 之后；241 GPU1 也是 CL117 移植测试用卡（`RULINGS_2026-11-10_0100_port_choices.md:13`） | 同 (a) | 无 |
| 风险 | 空间余量薄；拖慢 seed 1；最后仍要搬运 | `/mnt/wd` 余量小、共享；CL114 时 139 的 IO pressure some avg10≈41.6（`REPORT_CL114.md:172–178`）；139 机械盘读速未测 | 241 GPU0 长期被他人占满（`REPORT_CL121.md` §2），GPU1 也可能被占；`/home` 机械盘读速未测；`/home` 是共享文件系统 | 搬运时间长 | AutoBot 完成后才开工，可能晚数周【估计】 |
| 新工具或审批 | Wayformer writer 与驱动变体（`wayformer_h5` 阶段）；新的账本预占；R1 偏离 | 同左 + 构建工具的本地预算模式（139 无账本）+ 传输工具（由 CL118 派生）+ R1 偏离 + 非 `/mnt/disk1` 主机的空间底线定义（R12） | 同 (b) | 同 (a) + 传输工具 | 无 R1；其余工具同 (a) |

### 3.3 小结

- **(a) 不是最快的。** 243 没有空闲的 32 GB 卡，在 243 上构建后还要搬一次 H5，而且对 seed 1 的影响最大。只有在 seed 1 结束、243 的卡空出来之后，(a) 才有意义。
- **(b) 和 (c1) 的时间相当**【估计】：传输 5–12 h + 构建 5–14 h + 重写 15–30 h。区别在磁盘余量（241 `/home` 宽、139 `/mnt/wd` 紧）和 GPU 归属（139 唯一的卡，或 241 GPU1）。哪个更好，取决于 AutoBot 的种子 2/3 或切换用哪台机器（R3）。
- 在任何非 243 主机上，**直接按训练顺序写出**（或重写后经批准删除无序副本）都能省下约 1.07 TB，对 139 尤其关键（R7）。

---

## 4. 入口改造需求（在 rev11 上支持 Wayformer；只列改动点，未改代码）

前提：rev11 还在 CL117 中进行，最好在它冻结之后另起 rev12，不和 AutoBot 的 rev11 混改。

| # | 改动点 | 现状（rev11） | 需要的改动 | 需要的测试 |
|---|---|---|---|---|
| E1 | 模型名闸门 | `AUTOBOT_MODEL_NAME`，`only_autobot`，`resolve_model_config` 拒绝非 autobot（`train_entry.py:65, 91–94, 306–307`） | 由冻结配置选定单一模型（autobot 或 wayformer），一次运行只接受一个；拒绝其他名字 | 两个模型名各自通过；其他名字退出码为 EXIT_CONFIG；混配（模型名与 yaml 不符）被拒 |
| E2 | route 加载 | `load_autobot_route` 导入 `unitraj.datasets.autobot_dataset.AutoBotDataset`、`unitraj.models.autobot.autobot.AutoBotEgo`（:167–191） | 增加 `load_wayformer_route`：`unitraj.datasets.wayformer_dataset.WayformerDataset`、`unitraj.models.wayformer.wayformer.Wayformer`；仍然只注册空包路径（:116–126），不执行 `datasets/__init__.py`、`models/__init__.py` | 真实链（`tests\real_chain` 补入 Wayformer 的真实文件字节）：加载的文件正好是预期清单；不请求 natten、SMART、FMAE、MTR、EMP；`wayformer/__init__.py`（0 字节）执行无副作用 |
| E3 | chain 文件清单与 SHA 绑定 | `AUTOBOT_CHAIN_FILES`（:69–70） | Wayformer 清单：`datasets/wayformer_dataset.py`、`datasets/base_dataset.py`、`datasets/common_utils.py`、`datasets/types.py`、`models/wayformer/__init__.py`、`models/wayformer/wayformer.py`、`models/wayformer/wayformer_utils.py`、`models/base_model/base_model.py`、`utils/visualization.py`；SHA 取自服务器训练副本 `UniTraj_dea7c744_worker_patch`（【待核】是否等于本机 `U`、`U2` 副本） | 源文件 SHA 不符即停；多出或缺少文件即停（沿用 `check_route_modules` 的测试形式） |
| E4 | 第三方依赖 | 环境例外与导入核对只针对 AutoBot 链 | 把 `einops` 加入导入核对，绑定版本（10/17 为 0.8.2）；环境例外按新机器路径重新表达（0100 裁定第 2 点） | 缺 einops 时原样报 ImportError（沿用"真实依赖缺失仍报 ImportError"测试，`REPORT_ROUTE_A.md:50`） |
| E5 | 优化器与调度器检查 | `optimizer_construction_check` 要求 Adam、MultiStepLR、eps 1e-4、milestones = yaml、gamma 0.5、`lr == cfg.learning_rate`（:195, :202–243） | Wayformer 分支：AdamW、eps 1e-4；OneCycleLR 的 `max_lr=2e-4`、`total_steps=150`、`pct_start=0.02`、`div_factor=100`、`final_div_factor=10`、按 epoch 步进；**构造后 lr 为 2e-6，不等于 `cfg.learning_rate`**，检查项要改成核对 `initial_lr` 与 `max_lr` | 构造检查的正反例；与 R4 的 epoch 裁定联动：`max_epochs > 150` 时 OneCycleLR 第 151 次 step 会报错，必须在启动前拒绝；`max_epochs < 150` 时调度被截断，必须作为登记项显式写出 |
| E6 | LR 适配器 | `entry_lr_adapter` 只为 AutoBot 的 `MultiStepLR(verbose=True)` 删除关键字（`entry_lr_adapter.py:1–40`） | Wayformer 的 OneCycleLR 不传 `verbose`，适配器应为 `none`；拒绝在 Wayformer 模块上安装 AutoBot 适配器 | `none` 时不触碰模块；误装被拒 |
| E7 | `max_epochs` 固定值 | `FIXED_MAX_EPOCHS`（100），`resolve_model_config` 核对（`entry_config.py:243`；`train_entry.py:304–305`） | 改为按模型绑定的固定值（R4 的裁定值） | `test_max_epochs_must_be_…` 两套 |
| E8 | K 与张量形状 | 入口没有显式核对 `max_num_agents` | 解析配置后核对 `max_num_agents == 32`（K=31）、`max_num_roads == 384`、`max_points_per_lane == 30`；首个 batch 核对 `obj_trajs` 第 2 维为 32 | 改错一个值即拒；形状核对 |
| E9 | batch、显存与 GPU 选择 | `SEGMENT_GPU_BATCH_SIZES = (1, 64, 128)`（`entry_config.py:597`）；`gpu_allocator_limit_mib` 字段存在 | Wayformer 候选 batch 128（或裁定值）；启动前要求目标卡的已用显存低于阈值（例如 ≤ 2 GiB）且没有他人计算进程，否则不启动；`gpu_allocator_limit_mib` 不得低于约 28,000 MiB | 段测试在真实 GPU 上测峰值显存，并与 26.6/27.8 GB 先验对照；他人进程在场时被拒 |
| E10 | 精度与 NaN 门控 | AutoBot 的精度设置 | Wayformer 显式写 `float32_matmul_precision`；保留梯度非有限值的检测与停止（S2B 的 NaN 记录） | 第 0 步起逐步检查梯度有限性；出现非有限值即停并留证据 |
| E11 | 身份清单 | `frozen_h_manifest`、`frozen_root_record`、读绑定（`entry_samples.py` 按冻结根记录核 SHA，`REPORT_CL104.md:89`）均为 AutoBot 的 20 根 | 新增 Wayformer 的 20 根表、`file_list.pkl` 与 `0.h5` 的 SHA、身份 manifest（行数应为 705,832 或实测值）、曝光表；`h5_path` 前缀映射照 0100 裁定第 1 点 | 根表 SHA 不符即停；映射后路径必须等于绑定根的 `0.h5`，数量等于 \|H\| |
| E12 | 预算与阶段 | `STAGE_NAME = 'autobot_training'`（`entry_config.py:36`）；本地预算模式（`entry_budget.py:139–205`） | 阶段名按模型区分（`wayformer_training`）；配额按 100 或 150 个 ckpt × 182.6 MB + 日志与曝光表定（约 18–28 GB 以上【估计】） | 配额不足时启动前就拒绝；保存前后检查下限（rev11 已有的测试在 Wayformer 配置下复跑） |
| E13 | 顺序与曝光核对 | A 的诊断 1（曝光表与 manifest 逐项一致，两个 epoch 相同） | 换成 Wayformer 的 manifest；另做一次与 AutoBot manifest 的身份映射对照（只作描述） | 同 `DEVIATION_TRAINING_ORDER_A.md` §4.1 |
| E14 | 跨机复现 | 0100 裁定第 4 点：AutoBot 用 123 步 loss 逐步比对 | Wayformer 没有"另一台机器上的已运行参照"；改为同机两次独立短段逐位一致，加上重复前向门（PROT:146） | `test_two_independent_standin_runs_match` 的真实 GPU 版本 |

---

## 5. 建议的最快关键路径（全部为【估计】）

前提：用户在 D0 白天完成 R1–R8 的裁定；"D0" = 2026-11-10。每个服务器步骤仍要按惯例逐项批准；下面的天数不含等待批准的时间。

| 日 | 步骤 | 依赖 | 可否与 AutoBot 并行 |
|---|---|---|---|
| D0 | 裁定 R1（生命周期偏离）、R2（角色）、R3（主机）、R4（epoch 与调度）、R6/R7（顺序与重写方式）、R8（种子） | — | 是（纯决策） |
| D0–D2 | **本地 L1**：由 v4.1 驱动派生 Wayformer writer 与驱动（阶段 `wayformer_h5`，或非 243 主机上的本地预算模式），加 K=31 provenance；在 WSL 上用合成夹具测试 | R1、R3、R12 | **是**（只在本地） |
| D0–D2 | **本地 L2**：rev12 入口的 Wayformer route（第 4 节 E1–E14），在本地真实链与替身上测试 | rev11 冻结（CL117）；R4 | **是** |
| D1 | 场景传输 243 → 选定主机，约 435 GB，5–12 h | CL118 完成；R3；R11（是否限速） | 部分：会和 seed 1 争用 243 的盘 |
| D2 | 在目标主机上跑 Wayformer 固定样本门（292 身份 + 8/8 sdc），再跑 1 批 pilot，实测每样本字节和秒数，并按实测值复核 2.25 TB 上限与空间 | L1；场景到位 | 是 |
| D2–D3 | 全量训练 H5 构建（20 批），按并行度约 5–14 h，串行最长约 41 h；含 EXPECT 与 VERIFY | pilot 通过 | 是（不在 243 上时） |
| D3–D4 | 训练顺序重写 + `verify_repack`，约 15–30 h；然后申请删除无序副本（R7） | 构建完成；R6 | 是 |
| D4–D5 | 冻结与等价登记：根表、身份 manifest、chain SHA、环境例外、配置冻结 | 重写完成；L2 | 是 |
| D5–D6 | rev12 在目标主机上的服务器测试：T1 导入、T2 优化器构造、短段 GPU 测试（显存、梯度有限性、两次独立运行逐位一致、重复前向门） | L2；GPU 空闲 | 是（不同 GPU） |
| D6–D7 | **Wayformer seed 1（20261006）正式启动** | 以上全部 | — |
| 启动后 | Wayformer dev H5（约 50 GB，WRITE 约 1.3 h）+ dev 判定（同样的 783 类缺口处置） | 场景（dev 11.1 GB） | 是；不在训练关键路径上 |

- **最好情况约 7 天**；加上逐项审批与可能的返工，**现实约 10–14 天**。
- **训练本身的时长【估计】：** 每 epoch 5,515 步。
  - 按机械盘顺序读 240.89 MB/s（`RULINGS_2026-11-06_1157_repack.md:3`），每步至少约 0.8 s；按 seed 1 在 243 上的实际等数据时间换算，约 1.3 s/步。
  - 由此每 epoch 约 1.2–2.0 h：100 epoch 约 5–8.5 天，150 epoch 约 7.7–12.7 天。
  - 139 和 241 `/home` 机械盘的读速都没有实测，这个区间只是按 243 的实测外推。

**并行性小结：**
- 完全并行：L1、L2、所有裁定与登记文书。
- 有争用：场景传输与 seed 1、CL118（同读 243 的 sda）。
- 互斥：Wayformer 与任何 AutoBot 运行不能同卡；139 只有一张卡。

---

## 6. 需要用户裁定的事项

| # | 事项 | 选项与代价 | 倾向 |
|---|---|---|---|
| R1 | **PROT §2.6 生命周期**（:106–115）：在 AutoBot 训练与 dev 研究完成、AutoBot train H5 获批删除之前，是否允许构建 Wayformer 训练 H5 | (i) 照协议：等 AutoBot 全部完成，可能晚数周【估计】，零合规成本。(ii) 登记偏离：允许在另一台主机上并存，各主机独立记空间账、设下限，不碰 243 的 4 TB 底线。(iii) 另立协议版本：最正式，文书最多 | 【倾向】(ii)。该条的作用是控制 `/mnt/disk1` 的空间峰值；在另一台主机上并存并不增加 243 的占用。偏离理由要写明："不改变科学采样，只改变缓存时序"（PROT:119 已允许"只暂停、不改采样规则"这类处理） |
| R2 | **Wayformer 的角色**：PROT:127 写"主确认模型"，RCF:69 写"预登记次要复现"（原文待绑定） | (a) 绑定 10/27 的原裁定原文，按次要复现执行。(b) 找不到原文时作现时确认。(c) 维持协议原文（两个主确认） | 【倾向】(a)，找不到则 (b)。必须在锁定 Wayformer 配置之前定，因为它决定区间宽度与 family 结构。RCF:69 要求"在 AutoBot 揭盲前锁定" |
| R3 | **构建与训练主机** | (b) 139：磁盘余约 0.2 TB，与 AutoBot 抢唯一一张卡。(c1) 241 `/home` + GPU1：磁盘余约 1.5 TB，GPU1 与 CL117 测试和他人共享。(a) 243：要等 seed 1 结束 | 【倾向】把 139 留给 AutoBot（CL118 的数据正在过去），Wayformer 走 (c1)。前提是 241 GPU1 能基本独占，并先读一次 `/home` 机械盘读速 |
| R4 | **epoch 与调度器** | (i) 150 epoch，保留上游 OneCycleLR 原样：模型原生，训练时间多 50%。(ii) 100 epoch，与 AutoBot 一致：OneCycle 只走到 2/3，学习率没有退火到终值，等于改了模型原生调度，需登记偏离。(iii) 100 epoch，把 OneCycle 的 epochs 参数改为 100：要改模型代码或做适配器，也是偏离 | 【倾向】(i)。理由：PROT 要求各模型使用原生处理；(ii) 会让 Wayformer 停在未收敛的学习率上，削弱"最低可用性"的意义 |
| R5 | batch、精度、workers、eval batch | batch 128、`medium`、workers 由段测试定、eval batch 128；或先在 GPU 上测 64 与 128 两个候选 | 【倾向】按 AutoBot 的做法：两个候选测速，按峰值显存（须低于约 30 GB）和吞吐定 |
| R6 | **Wayformer 的数据顺序** | (A) 同一规则：对 Wayformer 自己的根执行种子重放。(A′) 直接采用 AutoBot manifest 的身份顺序：需要身份映射，可比性更强，但要新写工具。(M1) 每 epoch 打乱根的先后 | 【倾向】(A)，与 1100 裁定"三个预测器种子统一 A"保持一致；构建后做一次身份顺序对照，只作描述 |
| R7 | **重写方式与空间** | (i) 先构建、再重写，两份并存：约 2.14 TB，在 243 上几乎顶满 2.25 TB 阶段上限，在 139 上余量约 0.2 TB。(ii) 重写并核验后，申请删除无序副本：需逐项批准（PROT:112 的要求同样适用）。(iii) 新写"按顺序直接写出"的 writer：省空间，但工具更复杂 | 【倾向】(ii)。不新写工具，删除前照 PROT:112 出示路径、`du -sb`、上游哈希、重建命令 |
| R8 | **种子的含义与 Wayformer 的种子安排** | (i) Wayformer 也做三次完整训练（20261006/7/8）。(ii) 只训练一个 checkpoint，三种子只用于选择器（`TRAINING_CONFIG_DRAFT.md:34` 指出的另一种读法） | 【倾向】先按 (i) 推进 seed 1（不论哪种读法，20261006 都要跑）。是否补跑 2/3 须在看到任何 Wayformer 结果之前定（1859:44 第 2 点的同一原则） |
| R9 | **GPU 独占规则** | Wayformer 进程约 28.5 GB，任何同卡的他人或 AutoBot 进程都可能导致 OOM。要么启动前要求整卡空闲，要么接受 OOM 风险并定好恢复规则 | 【倾向】启动前整卡空闲才启动；运行中被挤占导致的失败，按已登记的恢复原因处理（F7） |
| R10 | **Wayformer dev H5 的时点** | 训练启动前一并构建（多约 1.3 h + 判定），或训练期间构建 | 【倾向】训练期间构建，不占关键路径；783 类缺口沿用 AutoBot 的甲/乙层处置 |
| R11 | **场景传输是否限速** | 不限速：seed 1 变慢（用户对 CL118 的裁定是不限速）。限速：传输时间翻倍 | 【倾向】排在 CL118 完成之后，不限速，这样任何时刻只有一路读 243 |
| R12 | **非 243 主机上的空间底线与构建预算** | PROT 的 4 TB 底线写的是 `/mnt/disk1`；在 139 或 241 上需另定：构建的固定配额（例如 1.2 TB）+ 主机下限（例如 150 GB，同 CL118:9） | 【倾向】照 rev11 本地预算模式的思路，构建工具也用"固定配额 + 下限"，登记为偏离；配额按 1 批 pilot 的实测字节外推后再定 |

---

## 7. 本次未能确定、需在服务器只读核对的事项

1. 当前 243 的 `unitraj_cu128`，以及 139、241 上拷贝的副本中，是否有 `einops`（10/17 为 0.8.2）。
2. 训练副本 `isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch` 中 Wayformer 四个文件的 SHA，是否等于本机 `U` / `U2` 副本。
3. `data/scenarionet` 下训练与 dev 场景的 `du -sb` 和文件数（本报告用的是账本数 435.27 GB）。
4. 账本 `wayformer_h5` 下已提交的 505,462,784 B 产物的身份。
5. 243 的 CPU 核数与可用内存；139 `/mnt/wd` 与 241 `/home` 机械盘的读写速度。
6. AutoBot H5 构建 writer 所用的 Python 环境与依赖（决定在 139 或 241 上构建时还要拷什么）。
