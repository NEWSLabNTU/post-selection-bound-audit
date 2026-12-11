# 完整历史审计方案（本地只读，待批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`。状态：`PLAN_ONLY / NOT_EXECUTED`。日期：2026-10-28。

这份方案只描述怎么做，审计本身还没有执行。它不包含任何服务器动作。执行前需要你批准本方案；方案中需要你单独点头的环节，在第 9 节逐项列出。

## 0. 为什么要做

- 历史账本 `preflight/history_exposure.json` 的状态是 `PARTIAL_REQUIRES_FULL_DATASET_HISTORY_AUDIT`，结论是：冻结角色清单之前，必须完成完整的历史审计。
- 角色分配提案 `roles/role_allocation_run02/` 中，有 20 个本地 nuPlan-mini 父日志被分进了角色：D0 11 个，A 7 个，B 2 个（`2021.06.09.17.23.18_veh-38`、`2021.07.16.18.06.21_veh-38`）。
- 旧资产的训练和选择来源都还没有查清，`asset_ledger.json` 记为 `unknown`。涉及的资产有：
  - 两个 VAE checkpoint；
  - `z_stats.pt`；
  - 10 个 Wayformer checkpoint 文件；
  - 265 行的 `temp_config/ex_list_nuplan_val.pkl`。
- 已登记的确认性路线是：在 D0 上重训 codec，在 V0 上选择，旧 VAE 只作探索用（preregistration `codec_training_and_selection_provenance`）。所以审计的首要目的，不是给旧资产“洗白”，而是确认两件事：
  1. B 里有没有我们以前看过结果的父日志；
  2. 旧资产会不会通过任何途径进入确认性流程。

## 1. 要回答的问题

1. **Q1 数据在哪里出现过。** 489 个已分配父日志，加上已排除的 117 个（用作对照），分别出现在哪些本地数据容器里？这里的容器包括：
   - mini DB；
   - cache；
   - `.npz`；
   - 结果表；
   - ID 列表。
2. **Q2 用于什么。** 每一次出现属于哪种用途：
   - 仅存放；
   - 用作旧资产的训练或选择数据；
   - 结果曾被计算并写进表格或图里（也就是“结果已被观察”）。
3. **Q3 旧资产的来源。** VAE、`z_stats`、Wayformer checkpoint 和那份 cache 分别用哪些数据、哪种划分训练或估计，又按什么指标选出来？
4. **Q4 对角色的影响。** 每个角色里，各有多少父日志属于哪个暴露等级（第 5 节）？B 能否被认定为“结果未被观察”？

## 2. 范围

**父日志范围**
- 已分配的 489 个父日志：D0 195、V0 133、A 63、B 98。
- 已排除的 117 个，用作对照：如果审计连它们都找不到，说明方法有漏洞。
- 重点集合：
  - 20 个 mini 父日志；
  - B 的全部 98 个，其中包括受影响的 2 个 B 天上的 7 个父日志；
  - V0 的 133 个，因为 V0 用于选模，同样需要知道是否已被看过。

**数据位置（全部在本机，只读）**
- **WSL 源码树** `/home/thsxw/real-Skillformer-master/real-Skillformer-master`：
  - P0 清单覆盖的 2,089 个文件（含 1,065 个 `.json`、763 个 `.npz`、137 个 `.py`、33 个 `.csv`）；
  - git 忽略的资产目录：`pth/`、`output/`、`temp_config/`，以及 `z_stats.pt`。
- **本地 nuPlan-mini**：`/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini`，共 64 个 DB。
- **本线自己的产出**：`D:\Codex\Skillformer\aris-handoff\pilot\` 和 `runs\`，用来核对我们自己的暴露记录。
- **不在范围内：**
  - 服务器上的任何文件；
  - 另一主线的目录；
  - 你的 shell 历史和浏览器历史。

## 3. 方法

全部步骤由一个新的本地只读审计工具 `tools/history_audit_v1.py` 完成。这个工具会先用合成数据做测试，并经过复审，然后才对真实文件运行。

**A. 静态代码溯源（回答 Q3）**
- 逐行阅读以下代码中的数据路径、split 选择、过滤和选模逻辑：
  - `train_VAE.py`、`train_wf.py`、`utils/dataset.py`、`nuplan_data_processor.py`、`Wayformer/wf_dataset.py`；
  - `mini_training_assets_v1/`，包括它自己的 `reference.json`、`VALIDATION.json`、`exclusions.json`、`DESIGN.md`；
  - `confirmation_audit_v1/caches.py`、`analysis/check_cache_mapping.py`、`selector_prototype_v1/audit_local_split.py`。
- 读取配置与训练记录：
  - `config/wayformer.1.json`；
  - 各 `output/*/version_*/` 下的 `hparams.yaml` 或同类文件（如果存在）；
  - `pth/trajectory_vae_8d_loss.csv`（只看列名、行数和训练轮次，不看具体数值的含义）。
- 只读查看 git 历史：`git log` 和 `git show --stat`，并设置 `GIT_OPTIONAL_LOCKS=0`。目的是确认训练脚本在资产生成时的版本。不运行 `git status`，不改动工作区。

**B. 文本 ID 扫描（回答 Q1、Q2）**
- 扫描 `.json`、`.csv`、`.txt`、`.md`、`.log`、`.yaml`、`.py` 文件的文本内容，匹配三类标识：
  - 日志名：`YYYY.MM.DD.HH.MM.SS_veh-NN`；
  - DB 分片名；
  - 16 位以上的十六进制 token。
- 对每个命中，记录文件、所在位置和上下文类型：ID 列表、结果表的一行、配置，还是代码。
- 结果表要区分两种情况：只出现了 ID，还是同一行里有指标数值。“结果已被观察”的判定依据就是这一点。

**C. 二进制容器扫描（不反序列化）**
- **pickle**（cache）：用标准库 `pickletools.genops` 逐个读取操作码，只收集其中的字符串常量，再与第 B 步的模式匹配。
  - 不调用 `pickle.load`，不构造任何对象，也不解码数组。
  - 这样可以确定 265 行 cache 里到底有哪些日志或 token，又不会把其中的未来轨迹读成数值。
- **Lightning `.ckpt` 和 `.pt`**（都是 zip）：只列出成员名，并用同样的方式扫描其中的 `data.pkl` 和 hyper_parameters 部分。不读取张量数据，不调用 `torch.load`。
- **`.npz`**：只读取成员名和 `.npy` 头。成员是定长字符串类型（`<U`、`|S`）时，按头部信息直接读出字节；遇到 object 类型的成员，一律跳过并记入“未解析”。
- **单个文件的扫描上限：** 不超过 256 MiB。超过上限的文件只记录名称和大小，留待单独处理。

**D. token → 日志映射（本地 mini，需要你单独确认）**
- 历史产出中的场景多用哈希或 token 表示（例如 `scene_-001_005fd0f78d2c`），文件名里一个日志名都没有。
- 要把 token 归到父日志，需要本地 mini DB 里的对照表。读取方式沿用阶段 A/B 的做法：
  - 以 `mode=ro&immutable=1` 打开；
  - 列级 authorizer 只允许读 `log.logfile`、`scene.token`、`scene.log_token`、`lidar_pc.token`、`lidar_pc.scene_token`、`log.token`；
  - 不读坐标、位姿、box、未来值或标签。
- 同时用 `log.logfile` 把 52 个由文件名推得的 mini 候选，升级为经元数据核验的身份。
- **限制：** 如果历史产出里的 token 来自完整数据集，本地 mini 无法映射这些 token，它们会记为“本地无法解析”。要解析它们，需要在服务器上做 token 索引，那是另一份合同、另一次审批，不在本方案范围内。

**E. 本线自身记录的核对**
- 用审计结果反向核对已有的暴露记录：17 个工程 pilot 父日志、117 个排除项、阶段 A/B 只读过时间戳。
- 如果发现账本漏记，按负结果如实报告。

## 4. 只读保证

- **解释器：** 用 WSL 系统 Python 3.10 运行，参数为 `-I -S -B`，脚本通过 stdin 传入。只用标准库，不导入项目代码、nuPlan、torch 或 numpy。
- **写入：** 不写源码树和 mini 目录。产出只写到本线新的唯一目录：`aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run01/`。
- **反序列化与模型：** 不反序列化 pickle，不加载 checkpoint，不运行任何训练或推理脚本。
- **数据库：** SQLite 以 `mode=ro&immutable=1` 打开，并启用列级 authorizer（只在第 D 步使用）。
- **git：** 只用 `git log` 和 `git show --stat`，设置 `GIT_OPTIONAL_LOCKS=0`；不运行 `status`、`add`、`checkout`、`reset` 等任何会改变状态的命令。
- **atime：** 被读取文件的 atime 可能会更新。这是本机文件，不影响服务器。
- **规模：** 源码树约 271 MB，忽略目录中的资产约 0.91 GB（其中 10 个 checkpoint 共 0.90 GB，但只扫描其中的 pickle 部分），mini 元数据只读少量表。预计几分钟内完成，用 `nice` 降低优先级。

## 5. 暴露等级（在看到任何审计结果之前定义）

| 等级 | 含义 | 判定依据 |
|---|---|---|
| E0 | 本地没有发现 | 所有扫描都没有命中 |
| E1 | 仅存放 | 只出现在数据容器里（mini DB、cache 行），没有使用痕迹 |
| E2 | 训练或选择数据 | 出现在旧资产的训练、验证或选模数据中（依据 Q3 的代码溯源和容器内容） |
| E3 | 结果已被观察 | 出现在包含该父日志结果数值的表、图或报告里，或者其未来轨迹曾被解码使用（例如工程 pilot） |
| EX | 已在排除名单内 | 属于登记的 117 个排除项 |
| U | 无法判定 | 容器里有无法映射到父日志的条目，且无法排除该父日志就在其中 |

一个父日志取它最高的等级。U 单独计数，不并入其他等级。

## 6. 预先规定的处理建议（在看到任何结果之前写定）

以下处理的都是将来的提案，不是自动执行的规则。凡是改变角色的，都写进 `AMENDMENT_REQUEST.md`，由你决定。

- **B 中出现 E3：** 建议把该父日志所在的整个 vehicle-day 从 B 移出，并且不放进其他角色，以免改动其余已登记的分配。如果移出后 B 少于 80 个父日志，则按已登记的后备规则，评估是否释放 `test` 命名空间。
- **B 中出现 E2：** 不直接移出，但必须证明对应的旧资产不会进入确认性流程。按已登记路线，codec、归一化统计和预测头都在 D0 上重新训练，所以这一条预期可以满足。如果无法证明，就按 E3 处理。
- **B 中出现 E1：** 只披露，不调整。仅仅存放在本地，不构成看过结果。
- **B 中出现 U：** 如实报告“无法排除”的父日志数，以及相关容器。在你决定之前，B 不得被描述为“结果未被观察”。你可以选择：
  - 把它们当作 E3 处理；
  - 另做一份服务器端 token 索引合同去解析；
  - 接受这一局限，并在论文中披露。
- **V0 中出现 E3：** 只披露。V0 只用于选模，不用于确认性检验；但如果选模用的结果早就被看过，要在报告中说明。
- **D0、A 中出现 E2 或 E3：** 只披露。训练和分析角色可以使用以前用过的数据，前提是这些数据不进入 B。
- **对照：** 117 个排除项中，凡是有历史记录的，都应当被审计找到。如果有漏检，说明方法不完整，审计结论标为“不完整”，不能作为冻结依据。

## 7. 产出

写入 `history_audit/run01/`：
- `parent_exposure.csv`：606 行（489 个已分配 + 117 个排除），列出每个父日志的等级、来源文件和上下文类型；
- `containers.csv`：每个被扫描文件的路径、大小、哈希、可解析程度，以及命中的 ID 数；
- `asset_provenance.json`：Q3 的结论，每个旧资产一条，附代码行号和证据文件哈希；
- `mini_identity.csv`：52 个 mini 候选的元数据核验结果（只有执行了第 D 步才会生成）；
- `AUDIT_REPORT.md`：按角色汇总暴露等级，列出按第 6 节应当提出的建议，以及审计的局限。

如果第 6 节触发了任何调整建议，我会另外起草 `AMENDMENT_REQUEST.md`。在你决定之前，角色提案保持原样。

## 8. 局限（预先声明）

- 审计只能查到本机现存的文件。已经删除的产出、只在别处（服务器、其他电脑）留下的记录，以及人当时“看过”的东西，都无法从文件中还原。所以 E0 的意思是“本地没有证据”，不等于“从未被看过”。
- 来自完整数据集的 token，本地无法映射到父日志，会计为 U。
- 旧资产的来源如果只能从代码推断（例如没有保存训练清单），结论会标为“推断”，并说明依据。
- 审计不判断旧资产好坏，只判断它们和角色之间的关系。

## 9. 步骤与审批点

1. **H0 编写工具（只在本地，不需要审批）。** 编写 `tools/history_audit_v1.py`，并用合成文件测试：埋入日志名和 token，覆盖 pickle、zip、npz、csv、json 各类容器，确认不触发反序列化。之后交 fresh reviewer 复审。
2. **H1 本机只读扫描（需要你批准本方案）。** 第 A、B、C、E 步。对象是 WSL 源码树、忽略的资产目录和本线产出，不读 mini DB。
3. **H2 读取本地 mini 元数据（需要你在批准本方案时单独确认）。** 第 D 步：只按列级 authorizer 读取 6 个 token 和 log 列。如果不批准，相关 token 计为 U。
4. **H3 分级与报告（只在本地）。** 按第 5、6 节写报告，有调整建议时起草 `AMENDMENT_REQUEST.md`，然后交给你。
5. **后续（不在本方案内）：**
   - 你决定是否接受审计结论，以及是否修订分配；
   - 之后才进入角色冻结，那是另一个需要你批准的步骤；
   - 如果需要服务器端 token 索引，另写合同、另行审批。

每一步都会记录进 tracker 和 MANIFEST。不会运行任何服务器命令，也不会修改 WSL 源码。
