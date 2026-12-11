# 只读核查：训练—评估邻居一致性、mini 组成与候选上限（neighbor_split_audit_v1）

本报告只列事实与计数。不判断性能是否受损，不决定是否重训，不评价 headroom 的来源，不提出修复方案。

证据分三类，全文按此标注：

- **读代码**：当前代码规则，附 文件:行号。
- **实测**：在当前恢复缓存或现有数据上运行本目录脚本得到的计数，附脚本与输出文件。
- **未认证**：历史 checkpoint 与缓存、代码版本之间的绑定。WF 的全部统计只适用于**当前恢复缓存**，不是历史训练过程的事实。

路径约定：`S:` 指服务器 `/root/autodl-tmp/`；`L:` 指本机 WSL 的 `/home/thsxw/`；本机输出目录为 `C:\Users\12254\Documents\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\neighbor_split_audit_v1\`（下称“本机目录”），其结果文件已复制到服务器目录的 `local_part/`。

---

## 需要先看的要点

1. **两个训练缓存都没有保存逐 agent 的 nuPlan token。** 缓存每条样本只有场景 token；agent 行里只有第 4 列“首见序号”（样本内的轨迹编号）。按任务规定“以缓存中的 token 作为身份、缺少可靠 token 记为无法判定”，**主口径下几乎全部样本的集合差异与次序差异都是“无法判定”**（区间见 1.2）。本报告另给一组“以第 4 列首见序号为样本内身份”的补充计数，明确标注为替代身份，不是任务规定的 token 口径。
2. **缓存里只存了截断后的邻居行**（每样本最多 19 行邻居），没有完整候选池。所以缓存内的比较只能回答“训练用的行是否等于缓存行内按评估规则重排的前 K 个”，不能回答“是否等于完整候选池下的原生 Top-K”。五个下界条件没有全部成立，所有 d_set 结果一律标为“**缓存可见候选范围内的差异，完整候选池下未知**”。
3. **SF（读代码 + 实测）**：受控训练实际送入模型的是“ego + 缓存中前 18 行邻居”（`a[:19]`），评估是“ego + 原生 Top-18”。缓存每样本存了至多 19 行邻居；补充口径下，1195 个样本的缓存行全部按历史最小距离非降序排列，训练所用集合与缓存行内重算的 Top-18 相同（d_set 全为 0）；次序不同的样本 10 个（训练 1、开发 9），全部含并列距离。
4. **WF（读代码 + 实测，仅限当前恢复缓存）**：训练时不重新排序，按缓存次序原样送入；缓存行由与评估管线相同的代码（文件哈希一致）按历史最小距离排序后截 19 行生成。补充口径下 d_set 全为 0；次序不同的样本 train 7、val 3，全部含并列距离。历史 `last.ckpt` 与当前缓存的绑定未认证。
5. **SF 缓存的生成代码与 SF 评估代码不是同一版本（读代码）**：缓存所在项目按“类型分组”遍历对象，评估代码按原始顺序遍历。这会改变第 4 列（进入模型的输入）的取值约定，也会在原始轨迹超过 100 条时改变被上限截掉的对象。
6. **100 条上限（实测，开发集）**：994 个窗口中 45 个生效（4.5%），集中在 10 个 recording。因上限被截掉、但通过原筛选的 agent：SF 894 个、WF 911 个，分布在 32 个窗口。移除上限后的反事实 Top-K 中，原先被上限排除的成员：SF 60 个（20 个窗口、8 个 recording），WF 106 个（22 个窗口、8 个 recording）。
7. **mini（实测）**：64 个 DB → 52 个 recording → 35 个 vehicle-day，总时长 25,945.9 秒，同一 recording 的分片无时间重叠。按登记规则估计的 anchor 容量：1 秒网格 25,630 个，2 秒网格 12,831 个。
8. 运行前后两台机器的文件清单与 mtime 比对**完全一致**；未用 GPU，未前向，未训练，未安装任何包。

---

## 执行记录

| 项 | 事实 |
|---|---|
| 新目录 | 服务器 `S:neighbor_split_audit_v1/` 与本机目录运行前均不存在（已检查），本次新建 |
| “本机 outputs”的认定 | 用户随后确认的 `…\referenced-chatgpt-conversation-this-is-an-4\outputs`；WSL 家目录下没有名为 outputs 的目录 |
| 环境变量 | 全部 Python 运行均设 `PYTHONDONTWRITEBYTECODE=1`、`CUDA_VISIBLE_DEVICES=""`，脚本开头断言；`nice -n 19`；线程数限制为 2 |
| DB 打开方式 | 服务器：进程内把 `sqlite3.connect` 替换为带断言的只读连接（`mode=ro`），nuPlan SDK 的所有查询都经过它；本机：`mode=ro&immutable=1` |
| allow / deny | 服务器：allow = 80 个开发 recording，deny = 20 个封存 recording，且 DB 必须位于 `ordinary_development/`（`cap_audit.py::guarded_connect`）。本机：allow = 官方 mini 52，deny = 封存 20 与开发 80（`mini_audit.py::open_ro`）。实际打开：服务器 80 个开发 DB，本机 64 个 mini DB |
| 封存 20 | 只用了 ID 名单；封存目录未列出、未打开 |
| 研究结果 | 未打开 gains.npz、学习曲线或事后分解输出、selector 分数、训练日志指标、checkpoint 权重；`complete.json` 只取 `tokens` |
| 运行前的任务记录 | `running_tasks_before.txt`（服务器，仅系统服务，GPU 无进程）、`local_part/running_tasks_before_local.txt`；未对任何现有进程做操作 |
| 文件清单比对 | 服务器 40,797 行、本机 9,591 行，运行前后逐字节相同（`snapshots/server_pre.tsv` 与 `server_post.tsv`；`local_part/snapshots/`） |
| 网络 | 只用现有密钥的 SSH/SCP，在本机与服务器的两个新目录之间传了审计文件（ID 名单、脚本副本、结果）；未访问其他主机。SSH 由 Windows 自带的 OpenSSH 客户端发起，不是在 WSL 内发起 |
| 未认证项 | 见各节与“未完成或无法判定的项目” |

---

## 第 1 项：训练时与评估时的邻居选择

### 1.1 规则（读代码）

**评估与打标签时的原生 Top-K**

| 步骤 | SF（K=18） | WF（K=19） |
|---|---|---|
| 类别筛选 | 只取 PEDESTRIAN / VEHICLE / BICYCLE。`S:confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:162-188`（`extract_agent_feature`），逐帧按**原始对象顺序**遍历并筛类型（169 行） | 同三类。`S:selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:162-185`，用 `get_tracked_objects_of_types(type_list)` 按**类型分组**遍历（166 行）；评估用的带 token 镜像在 `S:…/dev_vendor/cross_backbone/extract_wayformer.py:11-53` |
| 首见序号 | 对象第一次出现时按遍历顺序编号（同文件 172-177 行） | 同（同名函数） |
| 100 条上限 | `max_agents = 100`，只保留首见序号 < 100 的轨迹（`utils.py:257-266`）。**在类别筛选之后、有效性筛选之前** | 同（`utils.py:243-245`；镜像 `extract_wayformer.py:28`） |
| 有效性筛选 | 末帧时间戳 ≥ 1.8 且首帧时间戳 < 0.5（`utils.py:275`） | 同（`utils.py:263`；镜像 `extract_wayformer.py:38`） |
| 排序键 | 每个候选 20 帧内 x²+y² 的最小值；x、y 同时为 0 的帧记 1e8（`diagnostics/extract.py:47-49`） | 同（`wf_dataset.py:81-91`；镜像 `extract_wayformer.py:44-47`） |
| 排序调用 | `minimum.argsort()`（`diagnostics/extract.py:50`） | `min_dist.argsort()`（`wf_dataset.py:90`；镜像 `extract_wayformer.py:48`） |
| 截取 | `neighbor_budget = NUM_AGENTS − 1 = 18`，取排序后前 18 个（`diagnostics/extract.py:55-59`） | 前 19 个（`wf_dataset.py:193-194`） |
| 打标签时的组装 | `S:data_size_learning_curve_v1/data.py:85-92` 取得 pool；swap 后按原生名次排回：`r=tuple(sorted(…))`（103 行） | 同 |

**并列处理**：两条管线都调用 `torch.argsort` 的默认形式，即 `stable=False`（`torch/_torch_docs.py:9865` 的签名）。代码里没有第二排序键；并列时的先后由 torch 的不稳定排序实现决定，不保证按首见序号或任何固定键。

**训练时**

- **SF 受控训练（skillformer_seed_20261003）**：`S:controlled_seed_training_v1_1/protocol.py:31` 为 `a[:19]`，即 ego（第 0 行）加缓存中**前 18 行邻居**，保持缓存次序，不补行；同文件 136 行的合同文字为“ego row0 + first18 cached neighbor rows; preserve order; no synthetic row padding”，`DESIGN.md:17` 同义。读取样本在 `protocol.py:35-42`（校验样本文件哈希后取数组）。训练时没有按距离重新排序的代码。
- **WF 训练路径**：`S:…/direct_wayformer/train_wf.py:40-62` 用 `NuplanDataset(reuse_cache=True)` 加载缓存；`wf_dataset.py:249-254` 直接 `pickle.load` 缓存，`__getitem__`（337-360 行）解压后**原样返回** `instance`。训练时**不重新排序、不再截取**，按缓存次序使用。

**缓存生成代码写入邻居行的规则**

- **WF 缓存**：`wf_dataset.py:294` 对每个场景调用 `data_processor(sc).build_mapping()`；其中 `collect_agents`（162-198 行）先 `sampled_tracked_objects_to_agents`（类型分组遍历、100 上限、有效性筛选），再 `sort_agents_hist_by_distance`，超过 19 行则截到 19 行，最后把 ego 拼在第 0 行。本机训练项目 `L:Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master/` 中的 `Wayformer/wf_dataset.py`、`Wayformer/utils.py`、`train_wf.py` 与服务器评估用副本 **SHA256 相同**（实测）。
- **SF 缓存**：来源路径是 `L:real-Skillformer/config/ex_list_nuplan_train.pkl`（`S:mini_training_samples_v1/samples.json` 的 `cache_path`）。该目录下**当前**的 `Wayformer/wf_dataset.py:188-195` 是 WF 式写法：`get_tracked_objects_of_types` 遍历（`utils.py:166`）、100 上限（243-245）、排序后截 **19** 行（192-193）。这份代码与 SF 评估代码不同：评估用的 `wf_dataset.py:230-231` 截 `NUM_AGENTS − 1 = 18` 行，且遍历方式是原始顺序。两个文件的 SHA256 不同（实测）。缓存内容与“截 19 行”一致（997 个样本有 19 行邻居），与评估代码的“截 18 行”不一致。

**未认证**：WF 历史 `last.ckpt` 与当前恢复缓存的绑定未认证（`S:time_source_audit_v1/TRAINING_SPLITS.json` 的 `binding_to_historical_checkpoint` 为 `NOT_RECOVERED`）；WF 的结论只适用于当前恢复缓存。SF 缓存文件与“当前位于该目录的生成代码”之间的绑定同样没有记录可证，上面关于 SF 缓存生成规则的描述是“当前代码 + 缓存内容的一致性”，不是已认证的生成记录。

### 1.2 计数（在训练缓存上）

**缓存来源核验（先于读取）**

| 缓存 | 核验 | 结果 |
|---|---|---|
| SF：`S:mini_training_samples_v1/samples/*.npz`（1195 个，npz） | `samples.json` 中每个样本的 `parent` 与官方 mini 52 名单、开发 80、封存 20 比对；与受控训练 manifest 的签名、`TRAINING_SPLITS.json` 的训练/开发名单比对 | 42 个 recording 全在 mini 52 内；与开发 80、封存 20 交集为 0；manifest 签名一致；训练 33 / 开发 9 名单与 `TRAINING_SPLITS.json` 相同 |
| WF train：`L:…/config/ex_list_nuplan_train.pkl` | 文件 SHA256 与 `WF_CACHE_TOKEN_AUDIT.json` 记录比对；1195 条场景 token 记录各自解析到的 recording 与三份名单比对 | SHA256 相同；每条记录解析到恰好 1 个 recording；43 个 recording 全在 mini 52 内；与开发 80、封存 20 交集为 0 |
| WF val：`L:…/config/ex_list_nuplan_val.pkl` | 同上 | SHA256 相同；265 条；42 个 recording 全在 mini 52 内；交集为 0 |

**读取方式**

- SF（npz，可按字段读）：只解码了 `agents.npy`；`labels.npy`、`matrix.npy` 没有解码。为计算文件 SHA256，整个 npz 的原始字节被读入过内存（标签成员以未解码的字节形式在其中）。
- WF（pickle）：**整体反序列化，未来轨迹等标签字段进入了内存。** 每条记录的键为 `agents、labels、map_api、matrix、token`；`map_api` 的两个 nuPlan 地图类被受限反序列化器丢弃（未导入 SDK）。**代码实际访问的字段只有 `agents` 和 `token`**；`labels`、`matrix` 的数值没有被访问、统计、打印或保存，也没有用作任何判断的依据。反序列化器是 `S:mini_training_assets_v1/_restricted_pickle.py` 的副本（未改动）。

**缓存结构（实测）**

| | SF 训练 | SF 开发 | WF train | WF val |
|---|---:|---:|---:|---:|
| 样本数 | 888 | 307 | 1195 | 265 |
| recording 数 | 33 | 9 | 43 | 42 |
| 缓存邻居行总数 | 16,065 | 5,239 | 20,844 | 4,698 |
| 每样本缓存邻居行：最多 | 19 | 19 | 19 | 19 |
| 恰有 19 行邻居的样本 | 780 | 217 | 961 | 221 |
| 是否含排序所需的完整 20 帧历史 | 是 | 是 | 是 | 是 |
| 逐 agent 的 nuPlan token | **无** | **无** | **无** | **无** |
| 第 4 列首见序号缺失或不恒定的行 | 0 | 0 | 0 | 0 |

坐标系：缓存行由与评估相同的函数写出（以场景第 0 帧 ego 后轴为原点、旋转使 ego 朝向为 +y），与评估管线相同（读代码），无需换算。缓存没有记录 anchor 时刻，所以**无法回到 DB 核对**这些行与完整候选池的关系，按任务要求未重建。

**第一步：R_train（训练实际输入的邻居行）**

| | SF 训练 | SF 开发 | WF train | WF val |
|---|---:|---:|---:|---:|
| 送入模型的邻居行总数 | 15,285 | 5,022 | 20,844 | 4,698 |
| 被 `a[:19]` 裁掉的缓存行 | 780（780 个样本各 1 行） | 217（217 个样本各 1 行） | 0 | 0 |
| padding 行（20 帧全无效） | 0 | 0 | 0 | 0 |
| 部分帧无效的行 | 0 | 0 | 0 | 0 |
| 重复身份的行（按第 4 列） | 0 | 0 | 0 | 0 |
| 缺少 nuPlan token 的行 | 15,285（全部） | 5,022（全部） | 20,844（全部） | 4,698（全部） |
| agents 含 NaN/Inf 的样本 | 0 | 0 | 0 | 0 |

**第二、三步：集合差异与次序差异**

主口径（任务规定：身份 = 缓存中的 token）。因为所有邻居行都没有 token，只有“没有任何邻居行”的样本可判定。比例按 N 计，区间为 [已判定为是 / N，(已判定为是 + 无法判定) / N]。

| 主口径 | SF 训练 | SF 开发 | WF train | WF val |
|---|---:|---:|---:|---:|
| 样本总数 N | 888 | 307 | 1195 | 265 |
| 可判定 / 无法判定 | 1 / 887 | 0 / 307 | 6 / 1189 | 1 / 264 |
| d_set 分布（可判定样本） | 0：1 个 | — | 0：6 个 | 0：1 个 |
| d_set > 0 的比例区间（按样本） | [0, 0.9989] | [0, 1] | [0, 0.9950] | [0, 0.9962] |
| 次序不同的比例区间（按样本） | [0, 0.9989] | [0, 1] | [0, 0.9950] | [0, 0.9962] |
| d_set > 0 的比例区间（按 recording 等权） | [0, 0.9848] | [0, 1] | [0, 0.9900] | [0, 0.9881] |
| 次序不同的比例区间（按 recording 等权） | [0, 0.9848] | [0, 1] | [0, 0.9900] | [0, 0.9881] |

补充口径（**非任务规定的 token 口径**）：以第 4 列“首见序号”作为样本内身份。它是缓存生成时由 track_token 映射出的整数，在一个样本内与轨迹一一对应，不是行号；但它不是 nuPlan token，不能跨样本或回到 DB 对应。S_TopK 用评估规则的原函数逻辑在缓存行内重算（有效性筛选 + 历史最小距离 + `torch.argsort`，K 取 SF 18、WF 19）。

| 补充口径 | SF 训练 | SF 开发 | WF train | WF val |
|---|---:|---:|---:|---:|
| 样本总数 N / 可判定 / 无法判定 | 888 / 888 / 0 | 307 / 307 / 0 | 1195 / 1195 / 0 | 265 / 265 / 0 |
| d_set 分布 | 0：888 | 0：307 | 0：1195 | 0：265 |
| d_set 平均值 | 0 | 0 | 0 | 0 |
| d_set > 0 的样本比例（按样本；区间） | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] |
| d_set > 0（按 recording 等权） | 0 | 0 | 0 | 0 |
| T_train 与 S_TopK 相同的样本 | 888 | 307 | 1195 | 265 |
| 其中次序不同的样本（按样本） | 1（0.11%） | 9（2.93%） | 7（0.59%） | 3（1.13%） |
| 次序不同（按 recording 等权） | 0.04% | 1.15% | 0.24% | 0.47% |
| 次序不同的样本中含并列距离的 | 1 / 1 | 9 / 9 | 7 / 7 | 3 / 3 |
| 缓存行按历史最小距离非降序的样本 | 888 / 888 | 307 / 307 | 1195 / 1195 | 265 / 265 |
| 缓存行中未通过评估有效性筛选的行 | 0 | 0 | 0 | 0 |
| 含并列距离的样本 | 10 | 16 | 25 | 6 |
| 并列恰好落在第 K 与 K+1 名之间的样本 | 0 | 0 | 0 | 0 |

评估规则下（缓存行内）候选数 ≤ K 的样本，单独统计：

| | SF 训练 | SF 开发 | WF train | WF val |
|---|---:|---:|---:|---:|
| 缓存行内候选数 ≤ K 的样本 | 108 | 90 | 1195（全部） | 265（全部） |
| 其中 T_train 与 S_TopK 相同（补充口径） | 108 | 90 | 1195 | 265 |
| 其中不同 | 0 | 0 | 0 | 0 |
| 主口径下可判定 / 无法判定 | 1 / 107 | 0 / 90 | 6 / 1189 | 1 / 264 |

说明两点结构性事实：WF 缓存每样本至多 19 行邻居而 K=19，只要这些行都通过有效性筛选，缓存行内的 d_set 必为 0；SF 缓存至多 19 行而 K=18，缓存行内的 d_set 只可能是 0 或 1。这些数字不涉及缓存之外的候选。

**下界条件的核验**

| 条件 | SF | WF（当前恢复缓存） |
|---|---|---|
| (i) T_train 的成员全部来自缓存行 | **成立**。`protocol.py:31` 取缓存行前缀（读代码）；R_train 行数 = 缓存行数 − 被裁行数（实测） | **成立**。`wf_dataset.py:337-360` 原样返回缓存实例（读代码）；裁行数 0（实测） |
| (ii) 原生规则是“逐候选筛选 + 逐候选分数排序取前 K”，不含依赖整个集合的步骤 | **不完全成立**。类别与有效性筛选、排序分数都是逐候选的；但 **100 条上限依赖遍历顺序和集合组成**（只留首见序号 < 100），并列的先后依赖不稳定排序。上限在开发窗口上有 4.5% 生效（第 3 项）；训练缓存生成时是否生效没有记录 | 同左 |
| (iii) 缓存行上通过原生筛选的候选都属于评估管线的原生候选池 | **无法核验，且有反例条件**。缓存生成代码按类型分组遍历，评估代码按原始顺序遍历；原始轨迹超过 100 条时两者截掉的对象可以不同。缓存与生成代码的绑定也未认证 | 当前代码下规则相同（文件哈希一致）；但缓存与生成时代码版本的绑定**未认证**，按“无法核验”处理 |
| (iv) 缓存行上的筛选结果与排序分数，与评估管线对同一对象的计算一致 | 读代码：同一套变换函数、20 帧 2 秒历史、同一坐标基准。实测：缓存行全部 20 帧有效、全部通过有效性筛选。**无法对同一对象逐一核对**（缓存无 anchor 时刻、无 token） | 同左 |
| (v) 并列一致：加入缓存外候选后，缓存内候选间的相对排序不变 | **不成立**。`torch.argsort` 默认不稳定，并列元素的先后可随数组长度和组成变化，没有固定并列键 | 同左 |

**标注**：五个条件没有全部成立。按任务规定，上表所有 d_set 与“d_set > 0”一律标为“**缓存可见候选范围内的差异，完整候选池下未知**”，不标为下界。次序差异一律标为“缓存可见候选范围内”。

### 1.3 次序依赖的可能来源（只读代码，未做前向验证）

以下只列环节与出处，不判定次序差异影响的大小。编码器结论引用此前的读代码核查（`S:h_precount_v1/precount.md` 第 3(b) 节）。

| 环节 | 出处 | 读代码结论 |
|---|---|---|
| 槽位 0 固定为 ego | `direct_wayformer/Wayformer/utils.py` 的 `EarlyFusion.forward_history_embedding`（约 598-616 行）取 `agent[0]`；WF `wayformer.py:104` 把 `agent[0]` 传给解码器 | ego 必须在第 0 行；其余槽位才谈得上次序 |
| agent 维上的位置编码 | `forward_interact_embedding`（约 567-596 行）；`state_attention_encoder.py:18` 的 `pos_emb` | 加到各槽位上的是按坐标内容计算的 `FourierEmbedding(x, y, 朝向)`，没有按槽位编号的编码；`pos_emb` 的维度是 8 个状态通道，不是 agent 槽位 |
| 编码器块 | `EncoderBlock`（346-422 行），构造函数 `assert not self.latent_query`；checkpoint 保存的配置为 temporal / spacial 交替 6 块 | 标准 Transformer 层；唯一会引入位置依赖的 `latent_mapping` 未启用 |
| mask 与填充 | `merge_tensors`（117-125 行）在行数不足时于**末尾**补零；`get_2D_padding_mask`（150-157 行）按行数生成 mask | 行数少于批内最大值时，补位在末尾并被 mask；SF 受控训练“不补造行”，由批内 padding 处理（`DESIGN.md:17`） |
| 截断 | SF 训练 `protocol.py:31`（前 19 行）；缓存生成 `wf_dataset.py:193-194` | 截断发生在排序之后，被截掉的是排序靠后的行 |
| 并列排序 | `diagnostics/extract.py:50`、`wf_dataset.py:90` | `torch.argsort` 默认不稳定；并列时的行次序不由代码规定 |
| 第 4 列首见序号 | `extract_agent_feature`（两个项目的 `utils.py:162-188`）；两个 checkpoint 的 `projection2` 输入维度为 9（此前核查） | 这一列作为数值输入进入模型；它的取值取决于对象遍历顺序，与槽位次序无关但与预处理写法有关 |
| 打标签时的次序 | `data.py:103`、`cross_backbone/adapters.py` 的 `ordered_ranks` | 评估与打标签总是把所选 agent 按原生名次排回，不产生乱序输入 |

此前核查的结论是：在精确算术下，打乱 ego 之后的槽位次序不应改变输出，实际差异应来自浮点求和顺序。**该结论未做前向验证**，本轮也没有做。

---

## 第 2 项：mini 的 vehicle-day 组成与 anchor 容量（本机 WSL，实测）

脚本 `local_part/mini_audit.py`，输出 `local_part/item2_*.csv`、`item2_counts.json`。只读了 `lidar_pc.timestamp`、对应 `ego_pose` 行是否存在、`log.location` 与 `log.map_version`；没有读任何位置数值。

**组成**

| 量 | 数值 |
|---|---:|
| DB 文件 | 64 |
| recording | 52 |
| vehicle-day（log 名前 10 位日期 + `_veh-` 后编号） | 35 |
| 含 1 / 2 / 3 个 recording 的 vehicle-day | 22 / 9 / 4 |
| 有多个分片的 recording | 10 |
| 同一 recording 内时间重叠的分片对 | **0** |
| 分片之间的时间间隙（处） | 12 |
| 各分片时长之和 | 25,945.9 秒 |
| 去重后的时长 | 25,945.9 秒（无重叠，与上一行相同） |
| 单个 recording 时长范围 | 86.0 – 1,305.8 秒 |
| 缺少 ego 位姿记录的 lidar 帧 | 0 |
| lidar 帧间隔中位数 | 约 50.0 ms；最大单次间隔 57.2 ms |

| 城市（`log.location`） | recording | vehicle-day | 时长（秒） |
|---|---:|---:|---:|
| las_vegas | 38 | 24 | 20,400.7 |
| sg-one-north | 5 | 3 | 1,791.7 |
| us-ma-boston | 4 | 4 | 1,950.8 |
| us-pa-pittsburgh-hazelwood | 5 | 4 | 1,802.8 |

每个 vehicle-day 的 recording、DB、时长、城市逐行列在 `local_part/item2_mini_vehicle_days.csv`；逐 recording 与逐 DB 的明细在 `item2_mini_recordings.csv`、`item2_mini_db.csv`。

**各组涉及的 vehicle-day（只用名单）**

| 组 | recording | vehicle-day |
|---|---:|---:|
| SF 受控训练组 | 33 | 25 |
| SF 开发组 | 9 | 8 |
| WF 当前恢复缓存 train | 43 | 30 |
| WF 当前恢复缓存 val | 42 | 30 |

- SF 训练组与开发组共用的 vehicle-day：4 个（`2021.06.08|26`、`2021.06.09|12`、`2021.06.14|38`、`2021.08.17|45`），与 `TRAINING_SPLITS.json` 记录一致。
- WF train 与 val 共用的 vehicle-day：30 个（即两者涉及的 vehicle-day 完全相同）。
- 不属于以上任何一组的 vehicle-day：5 个（`2021.06.07|26`、`2021.06.14|35`、`2021.07.09|38`、`2021.08.09|28`、`2021.08.24|45`）。
- 具体名单见 `item2_counts.json` 的 `roles`，以及 vehicle-day 表中的四个计数列。

**按登记规则估计的 anchor 容量**

规则：每个 recording 一个固定网格，起点 = 该 recording 所有分片中最早的 lidar 时间戳 + 2.0 秒；每个 anchor 需要 −2.0 至 +3.0 秒、步长 0.1 秒的 51 个目标时刻，全部在同一分片内匹配到偏差 ≤ 30 ms 的 lidar 帧（取偏差最小者，相等取较早者），且各帧的 ego 位姿记录存在；身份为“recording + 网格时刻”，只计一次。

| 网格间隔 | 网格点 | anchor | 匹配偏差中位 / P90 / P99 / 最大（ms） |
|---|---:|---:|---|
| 1 秒 | 36,735 | **25,630** | 0.334 / 1.032 / 15.022 / 24.961 |
| 2 秒 | 18,376 | **12,831** | 0.334 / 1.033 / 15.017 / 24.961 |

| 城市 | 1 秒网格 anchor | 2 秒网格 anchor |
|---|---:|---:|
| las_vegas | 20,164 | 10,093 |
| sg-one-north | 1,762 | 883 |
| us-ma-boston | 1,926 | 964 |
| us-pa-pittsburgh-hazelwood | 1,778 | 891 |

| 组 | 1 秒网格 anchor | 2 秒网格 anchor |
|---|---:|---:|
| SF 受控训练组 | 18,332 | 9,176 |
| SF 开发组 | 4,259 | 2,132 |
| WF train 涉及的 recording | 22,978 | 11,502 |
| WF val 涉及的 recording | 22,526 | 11,276 |

按 vehicle-day 的计数在 `item2_mini_vehicle_days.csv`（`anchors_1s`、`anchors_2s` 列）与 `item2_anchor_capacity.csv`。网格点数大于时长秒数，是因为网格覆盖了分片之间的间隙；落在间隙里或距分片两端不足 2 / 3 秒的网格点不计入。

**这是“按登记规则估计的 anchor 容量”。它不等同于原生训练流水线实际能生成的样本数，不涉及样本是否适合训练，也不代表独立场景的数量。** WF 的 train 与 val 两行按 recording 汇总，两组 recording 高度重叠，不能相加。

---

## 第 3 项：候选池 100 条上限在开发窗口上的生效情况（服务器，实测）

**先后顺序（读代码）**：两条管线都是“类别筛选 → 首见序号编号 → 100 条上限 → 有效性筛选 → 距离排序 → 截 K”。出处见 1.1 表。上限判断的是首见序号，所以**先被枚举到的对象优先保留**，与距离无关。SF 与 WF 的差别只在遍历顺序（SF 按原始对象顺序，WF 按类型分组），因此两者分别计算。

**方法**：脚本 `cap_audit.py` 用 nuPlan SDK 读取每个窗口 anchor 前 20 帧的对象（只读 DB），对象特征函数 `extract_agent_feature` 取自两个项目 `utils.py` 的原文副本（`code_copies/`），候选函数是 `collect_with_tokens` 的参数化副本，只把上限值改成可配置。**复现核对**：994 个窗口上，按原上限重算的候选 token 及其次序与 `complete.json` 中保存的 `tokens` **逐一相同**（SF 994/994，WF 994/994）。位置数值只在内存中用于筛选和排序。

| 量 | SF | WF |
|---|---:|---:|
| 窗口数 / recording 数 | 994 / 80 | 994 / 80 |
| 上限之前枚举到的对象数：最小 / 中位 / 均值 / P90 / 最大 | 0 / 24 / 31.56 / 62 / 238 | 同左（两者逐窗口相同） |
| **上限生效的窗口（枚举数 > 100）** | **45（4.53%）** | **45（4.53%）** |
| 上限生效，按 recording 等权 | 4.15% | 4.15% |
| 有上限生效窗口的 recording | 10 | 10 |
| 因上限被截掉、但通过原筛选的 agent 总数 | 894 | 911 |
| 存在这类 agent 的窗口 | 32 | 32 |
| 上限生效但没有截掉任何合格 agent 的窗口 | 13 | 13 |
| 单个窗口内这类 agent 数：最大 | 90 | 92 |
| SF 与 WF 被截数量不同的窗口 | 23（遍历顺序不同所致） | — |

**移除上限后的反事实 Top-K**（只移除 100 条上限，其他筛选、距离计算、排序调用不变；这不是原生管线实际选中的成员）：

| 量 | SF（K=18） | WF（K=19） |
|---|---:|---:|
| 反事实 Top-K 中原先被上限排除的成员总数 | 60 | 106 |
| 反事实 Top-K 与原生 Top-K 集合不同的窗口 | 20（2.01%） | 22（2.21%） |
| 同上，按 recording 等权 | 1.81% | 2.11% |
| 涉及的 recording | 8 | 8 |
| 每窗口被换入成员数的分布（个数：窗口数） | 1：9，2：3，3：3，5：1，7：3，10：1 | 1：4，2：2，3：3，4：3，5：3，6：1，7：1，9：3，10：1，12：1 |
| 有 swap 的窗口数：原生 / 反事实 | 474 / 474 | 459 / 459 |

并列：反事实排序中存在并列距离的窗口 7 个；上限生效的 45 个窗口里，并列恰好落在第 K 与 K+1 名之间的窗口为 0，所以这些窗口的反事实 Top-K 集合不受并列次序影响。并列窗口内部的先后次序由不稳定排序决定，无法保证重建。逐窗口明细在 `item3_cap_windows.csv`。

---

## 可据以决定披露或另行注册修复的事实

只列事实，不给方案。

1. SF 受控训练的输入是“ego + 缓存前 18 行邻居”；评估与打标签是“ego + 完整候选池的原生 Top-18”。（读代码）
2. SF 训练缓存每样本只存至多 19 行邻居；1195 个样本的缓存行全部按历史最小距离非降序排列；以首见序号为身份时，训练集合与缓存行内重算的 Top-18 在 1195 个样本上全部相同。（实测，缓存可见候选范围内；完整候选池下未知）
3. SF 训练缓存的生成代码（当前位于缓存目录的版本）与 SF 评估代码在对象遍历方式上不同（类型分组 vs 原始顺序），截断行数也不同（19 vs 18）。遍历方式决定第 4 列首见序号的取值和 100 条上限截掉的对象；第 4 列是模型输入。（读代码；缓存与该代码版本的绑定未认证）
4. WF 训练按缓存次序原样使用，不重排；缓存由与评估相同哈希的代码生成，规则为“历史最小距离排序后截 19 行”。当前恢复缓存上，以首见序号为身份时训练集合与缓存行内重算的 Top-19 在 1460 个样本上全部相同。（读代码 + 实测，仅限当前恢复缓存；与历史 `last.ckpt` 的绑定未认证）
5. 两个缓存都没有逐 agent 的 nuPlan token，也没有 anchor 时刻；按任务规定的 token 身份口径，集合与次序差异对几乎全部样本都是“无法判定”。（实测）
6. 次序不同的样本共 20 个（SF 训练 1、SF 开发 9、WF train 7、WF val 3），全部含并列距离；并列的先后由 `torch.argsort` 的不稳定排序决定，代码没有并列键。（实测 + 读代码）
7. 五个下界条件中，(i) 成立；(ii) 因 100 条上限和并列不完全成立；(iii) 无法核验；(iv) 只能读代码确认、无法逐对象核对；(v) 不成立。d_set 的结果不能作为完整候选池下的下界。
8. 100 条上限在 994 个开发窗口中的 45 个生效（10 个 recording）。移除上限后的反事实 Top-K 在 SF 20 个、WF 22 个窗口上与原生 Top-K 不同（各 8 个 recording），涉及成员 SF 60 个、WF 106 个。（实测）
9. 上限保留的是先被枚举到的对象，与距离无关；SF 与 WF 的遍历顺序不同，23 个窗口上两者被截的合格 agent 数不同。（读代码 + 实测）
10. mini 共 35 个 vehicle-day；SF 训练组与开发组共用 4 个 vehicle-day；WF 当前缓存的 train 与 val 涉及的 30 个 vehicle-day 完全相同。（实测，名单比对）
11. 按登记规则估计的 mini anchor 容量：1 秒网格 25,630，2 秒网格 12,831；其中 las_vegas 占约 79%。（实测）

## 其他发现（未展开）

- 训练样本来自 nuPlan 带标签场景（`NuPlanScenarioBuilder` + `ScenarioFilter`，`wf_dataset.py:255-286`），评估窗口来自 15 秒网格 anchor。两者的场景选取方式不同；本轮未统计。
- `L:real-Skillformer/config/` 下还有一份 `ex_list_nuplan_val.pkl`，`L:real-Skillformer-master/` 是另一份项目副本（其 `wf_dataset.py`、`utils.py` 与服务器 SF 评估代码哈希相同）。本轮没有打开这些缓存文件。
- WF 的 `__getitem__` 在样本含 NaN/Inf 时会随机换成另一条样本（`wf_dataset.py:344-358`）。当前缓存的 `agents` 中没有 NaN/Inf；`matrix` 与 `labels` 是否触发该分支本轮未检查（未访问这两个字段）。
- mini 的 `log.location` 取值为 `las_vegas`、`sg-one-north`、`us-ma-boston`、`us-pa-pittsburgh-hazelwood`，与扩量目录使用的城市名写法不同。
- 开发窗口上，原生候选排序中存在并列距离的窗口：SF 5 个、WF 6 个。
- 服务器 `time_source_audit_v1/TRAINING_SPLITS.json` 与本机 outputs 中同名文件的 SHA256 相同（`b4228eff871c261a57bcceb6d11fcb1a1dbc59ae91d32b112b8662371c87fccf`）。

## 未完成或无法判定的项目

| 项目 | 状态 | 原因 |
|---|---|---|
| 主口径（nuPlan token 身份）下的集合差异与次序差异 | **无法判定**（SF 训练 887/888、SF 开发 307/307、WF train 1189/1195、WF val 264/265） | 缓存没有逐 agent 的 nuPlan token |
| 训练集合与完整候选池下原生 Top-K 的差异 | **无法判定** | 缓存只存截断后的行，无 anchor 时刻，无法回到 DB 重建（任务规定不重建） |
| SF 缓存是否由“当前位于缓存目录的代码”生成 | **无法判定** | 没有生成记录；只能说明缓存内容与该代码的截断行数一致 |
| WF 历史 `last.ckpt` 是否由当前恢复缓存训练 | **未认证** | 既有审计结论为 NOT_RECOVERED，本轮未涉及 |
| 条件 (iii)、(iv) 的逐对象核验 | **无法核验** | 同上，缺 token 与 anchor 时刻 |
| 训练缓存生成时 100 条上限是否生效 | **无法判定** | 缓存不保存枚举数 |
| 次序差异对模型输出的影响 | 未做 | 任务规定不前向 |
| 服务器 80 个开发 DB 的打开方式 | 已完成，但说明：SDK 连接为 `mode=ro`，未加 `immutable` | 运行前后文件清单与 mtime 相同 |
| 第 3 项的一次试运行 | 说明：正式运行前做过一次 120 秒的试运行（超时终止、未写出结果），日志保留为 `run_item3_probe.log` | — |

## 输出文件

服务器 `S:neighbor_split_audit_v1/`：

- `report.md`（本文件）
- 第 1 项 SF：`item1_sf_counts.json`、`item1_sf_samples.csv`
- 第 3 项：`item3_counts.json`、`item3_cap_windows.csv`
- `local_part/`：本机结果的副本——`item1_wf_counts.json`、`item1_wf_samples.csv`、`item2_counts.json`、`item2_mini_db.csv`、`item2_mini_recordings.csv`、`item2_mini_vehicle_days.csv`、`item2_anchor_capacity.csv`、本机脚本、日志与快照
- `files_read.csv`：全部读取文件的路径与 SHA256（合并自各项清单，含人工阅读的源码）
- 脚本：`neighbor_core.py`、`sf_cache_audit.py`、`cap_audit.py`、`snapshot_server.sh`、`code_copies/`（复用的原代码副本）
- 日志：`run_item1_sf.log`、`run_item3.log`、`run_item3_probe.log`
- 文件清单比对：`snapshots/server_pre.tsv`、`snapshots/server_post.tsv`、`snapshots/compare.txt`
- `id_lists.json`（仅 ID 名单）、`running_tasks_before.txt`

本机目录：同名的本机脚本、结果、日志、快照，以及 `report.md` 的副本。
