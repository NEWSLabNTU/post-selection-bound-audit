# Wayformer WOMD 训练签字包 r3：训练合同（签 S1 用）、缓存构建、GPU 排期、训练后步骤

Tier 3 - 若写错，签字后冻结的训练登记会让三颗 A100 训练跑在错的数据、配置或种子上，丢掉约 196 [C117] 到 237 [C118] 个 A100 小时及相应日程；恢复途径：签字与冻结之前本文件不触发任何执行；冻结之后发现错误，只能另写勘误并重训受影响的种子。
Action: none
Kind: registration

写于 2026-12-06 15:02，会话「Wayformer 装批修订审查（6）」，skills 发布 `T5\cl635_skills_release_active`，提交检查 v6 [C01]。
本文件取代 `WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r2.md`（摘要前缀 26560c4c）[C164]，r2 取代首版 `WAYFORMER_WOMD_TRAINING_PACKAGE_20261206.md`（摘要前缀 d1ba5fd7）[C133]。r2 的改动来自唯一一次跨家族终审 [C134]，处理见第 7 节；本版的改动来自负责人 12-06 第二条消息、唯一一次收口复核（GPT，结论 REVISE）[C165] 与审查方自查，处理见第 8 节。
本会话收到的要求原文：“请一次交齐，交负责人签字，签字前不开训” [C02]；“签字前做一次跨家族终审，不反复。” [C04]
负责人 12-06 第二条消息原文：“负责人同意签字包 r2，同意保留训练目标身份闸。” [C166]；“复核后不再送审，改完过 v6 闸直接交负责人签 S1。” [C167]

- 输入：交接件 `T5\cl858_handoff_wayformer_review_4\wayformer_posttraining\HANDOFF_WAYFORMER_REVIEW_6_20261206.md` [C10]；WOMD 模块 v0.4 草稿 [C11]；WOMD 训练登记 v1.0 冻结版与补充 01–03 [C22][C32][C34][C39]；Wayformer nuPlan 训练设置裁定记录 [C116]；11-21 00:49 裁定记录 [C159]；台账快照 `records\LEDGER_SNAPSHOT_20261206.txt` [C114]；本会话消息照录 `records\OWNER_MESSAGE_2026-12-06.txt` [C115] 与 `records\OWNER_MESSAGE_2026-12-06_2.txt` [C168]；执行方存在本机的 142 读数（第 6 节）；终审回复 [C134]；收口复核回复 [C165]；CL211 的配置审计脚本 [C169] 与报告 [C129]；CL447 最终报告 [C170]。
- 写出：本文件；同目录 `code\` 下的估算脚本与 `records\` 下的输出 [C109][C110][C111][C112][C113][C136]；设计页 r2 `DESIGN_WAYFORMER_WOMD_20261206_r2.md` [C171]（封存概率只给摘要；本版改动不涉及其内容，不重出）；终审与收口复核的发送脚本、发送原文与回复在 `review\`。
- 下游：签字后，审查方把第 1.4 节写成 Wayformer WOMD 训练登记 v1.0 冻结件，附 WALK/EVIDENCE，推送取时间戳，再写缓存构建与训练派发；执行方只按派发做。
- 开销：本文件不触发执行，不连服务器，不读真值、封存件、评分载荷或策略收益。签字后的开销见第 2–4 节。

## 0 结论与签字项

1. 训练合同：三项建议（同一组 100 个训练分片、三颗同号种子、Wayformer nuPlan 正式训练设置不变）审查方都接受，理由见第 1.1 节。第 1.2 节列 10 项须写明的事，都由“数据从 nuPlan 换成 WOMD”带来，分三类：落在训练配置里的改键（数据根、`max_data_num`、`starting_frame`、运行身份与目录、CUDA 设备）；数据与核验（转换来源、在 Wayformer 原生格式下重建 WOMD 内容、冻结清单）；排程与授权（读盘位置照 nuPlan、缓存时序偏离须批准）。模型、优化器、学习率计划、精度、批大小、轮数都不改 [N01]。
2. 缓存：在 142 建。241 上 AutoBot 已有的转换场景 `converted_v2` 先在 241 核来源，再经本机中转到 142，在 142 用 Wayformer nuPlan 正式训练所绑的 UniTraj 树、照 CL211 写 AutoBot `cache_v2` 的写出流程写 Wayformer 原生 32 槽缓存，再 lzf 无损重新打包 [N01]。评估分片一律不动，照 11-29 原话“评估分片不离开 241” [C08]。
3. GPU：训练只在 142。三颗不能同时跑：本合同只准 142 的两份 40 GB 级显存、一份一颗，一颗约占 33,028 MiB [C71]。与 08 证书及其后的审计冲突（都在 MIG，完成时间估不了）；与 MTR WOMD 的训练不冲突。训练后第 4 节第 5 步在 241 用 CPU 与盘，与 MTR WOMD 争 CPU、盘与带宽；第 7 步（无标签前向生产）要用 241 的卡，与 MTR WOMD 及 241 其他占用排队。
4. 训练后：10 步，见第 4 节；训练本身按排卡甲为开始后 196.5 [C77] 到 236.1 [C79] 小时（外推，见第 3.4 节），出登记读数的日期估不了。

签字项（请负责人签）：

- **S1** 第 1 节训练合同：第 1.3 节的模块行替换文本与第 1.4 节的训练范围文本，含第 1.2 节第 10 项的缓存时序偏离。签本版（r3）。
- **S2** 第 3.4 节排卡：暂缓，负责人原话“S2 暂缓，等关键路径表” [C172]；甲乙两案保留，本次不签。
- **S3** 第 2 节缓存构建先于 S1 单独签。负责人原话“S3 不等复核：现在写缓存构建派发交负责人签字放行，与复核并行” [C173]；派发另交，缓存规格绑定本版第 1.4 节第 3–6 条。原条件不变：须同时签第 1.2 节第 10 项（两份缓存并存、不删除）、第 1.4 节第 3–6 条的缓存规格，以及执行方第 1 步给出的盘位与暂停线规则；签了就先派缓存构建，与合同冻结并行。S1 最终文本若改了缓存规格，按 S3 建的缓存不自动进训练。缓存构建不是训练，不碰评估分片。

## 1 训练合同

### 1.1 三项建议

本会话的建议原文：“建议用 AutoBot WOMD 同一组 100 个训练分片（10%）、种子 20261006/07/08、Wayformer nuPlan 正式训练设置不变” [C03][N02]。

- 训练总体：同一组 100 个分片，即 `TRAIN_SHARDS_v1.txt`，按冻结版第 38 行的哈希规则取得 [C23]。模块第 11 行已写“Wayformer 若同规模用同一规则、同一组，不按结果另抽” [C12]，本建议正落在这一条。理由：两个架构共享同一组 100 个原始训练分片、同一 20 个评估分片和同一选取规则 [C21]；训练目标身份按第 1.4 节第 6 条核，最终评估成员与过门种子数照实报。
- 种子：20261006、20261007、20261008，按此顺序；`seed`、`PYTHONHASHSEED`、`data_order_seed` 三者同号 [C40]，与 AutoBot WOMD 和 Wayformer nuPlan 相同。理由：跨种子分析可做，两数据集同号便于并列。
- 设置：逐键继承 Wayformer nuPlan 三颗正式配置（三份配置的 SHA 见执行方 142 记录 [C49][C50][C51]），不继承 AutoBot WOMD 的 100 个 epoch 运行合同，模块第 14 行要求在这两者之间作选择 [C15]。理由：Wayformer 在两个数据集上用同一训练配方，第 1.2 节列明的各项之外不改配方；这套配方已在 nuPlan 上训完三颗 [C41]。

### 1.2 必须写明的（改什么、为什么）

| # | 项 | 类别 | nuPlan 正式设置 | WOMD 改为 | 为什么 |
|---|---|---|---|---|---|
| 1 | 训练数据根 | 配置改键 | 20 批 nuPlan lzf H5 | 100 个 WOMD lzf 根，每分片一个，按分片序号升序 [C26] | 数据集换了；根顺序沿用 WOMD 登记 |
| 2 | `max_data_num` | 配置改键 | 各批原值 | 各根取值不小于该根样本数 | WOMD 登记“允许的差异（仅限）”之一 [C27] |
| 3 | `starting_frame` 与窗口 | 配置改键 | nuPlan 设置 | 每根一个 0；历史 21 帧、未来 60 帧、interval 1 [C24] | 每场景一个窗口，与 AutoBot WOMD 相同；模块第 12 行同数 [C13] |
| 4 | 转换来源 | 数据与核验 | nuPlan 场景 | 复用 AutoBot 的 `converted_v2`（其元数据已去掉 `tracks_to_predict`，转换时 `PYTHONHASHSEED=0`）[C33]，先在 241 核来源（第 1.4 节第 3 条） | 目标须走冻结 `trajectory_filter` 分支；哈希种子 0 只为转换与写出可复现，与训练种子无关 [N01] |
| 5 | 缓存内容 | 数据与核验 | Wayformer 原生 32 总槽缓存与地图 | 格式不变，用同一 UniTraj 树与 `wayformer.yaml`、`config.yaml`，照 CL211 的 WOMD 写出流程重建 WOMD 的内容，配置差异照第 1.4 节第 5 条 | AutoBot 的 `cache_v2` 是 AutoBot 格式（`max_num_agents = 15`）[C29]，Wayformer 不能直接读；模块第 12 行同此 [C13] |
| 6 | 运行身份与输出目录 | 配置改键 | `formal-s<种子>-v1` | 新运行名（建议 `womd-formal-s<种子>-v1`）与新目录 | 与 nuPlan 产物分开 |
| 7 | 冻结清单 | 数据与核验 | nuPlan 20 批清单 | 100 个 lzf 根清单、样本身份清单与 SHA、逐根记录数、三份 WOMD 配置的 SHA | WOMD 登记要求身份清单写出取 SHA [C26] |
| 8 | CUDA 设备 | 配置改键 | 06 在 GPU 1、07 在 MIG，08 在先空出的卡 [C47] | 按第 3.4 节排卡 | 卡况不同；两份显存同为 A100 40 GB 级，nuPlan 三颗也在这两份上 |
| 9 | 读盘位置 | 排程 | 142 本地 lzf | 142 本地 lzf，盘位由执行方第 1 步按 df 定 | 照 nuPlan，不是配方变更；142 与 241 不通 [C57] |
| 10 | 缓存时序 | 授权 | 冻结协议 §2.6 规定两模型训练缓存不得默认同时长期保留，按“构建→训练→dev 研究→批准删除→再构建下一模型”走 [C105] | AutoBot 的 WOMD `cache_v2` 不删，Wayformer 的 WOMD 缓存在 142 另建，两者并存 | 与 11-21 nuPlan 上已批准的提前建数据同类：只改缓存的时序，不改采样 [C104]；那次批准不授权删除原件 [C163]，也不自动批准本次并存，故列入 S1（S3 单签时随 S3）；不删除任何文件 |

不改但须写明的后果：

- 每轮步数：若记录数与 AutoBot 相同，每轮 3,801 步，nuPlan 为 5,515 步 [C36]；轮数同为 150 时，总更新数约为 nuPlan 的 68.9% [C37]。模块第 13 行要求报告样本和更新相对 nuPlan 的比值 [C14]，照报，不为补齐更新数改轮数。OneCycleLR 的总步数若由运行时的轮数与每轮批数得出，照常；若调度总步数或训练终止条件在配置或代码里写死为 nuPlan 的数，开训前停报，由负责人裁定，执行方不猜步进单位 [N01]。
- 轮数与确定性和 AutoBot WOMD 不同：AutoBot 跑 100 个 epoch、严格确定 [C30]；Wayformer 照 nuPlan 跑 150 个 epoch、关闭严格确定性 [C41][C44]。这是“各用本架构正式配方”的后果，论文照写。
- 空间：142 上长期占用的三份估约 879,580,440,434 B [C135]（转换件、原始缓存、lzf 件；不含两份独立 00008、临时文件、checkpoint 与其他作业的预留）。冻结协议 §2.6 的 2.25 TB 上限是 nuPlan 时期为 243 `/mnt/disk1` 定的 [C106][C132]，241 的 70 GB 暂停线是 AutoBot WOMD 建缓存时为 241 `/mnt/evo` 定的 [C161]；两者都不移植到 142。开工前执行方给 142、本机中转盘与 241 各自的峰值估计与可判的暂停线，交审查方；没定线或可用量低于线就不写 [N01]。

### 1.3 模块行替换文本（签字后进入模块下一版）

- 第 5 行（实施记录）[C16]：改为“无条件实施。”依据是 12-06 原话“要在5个模型2个数据集上实现” [C05]；负责人 12-06 第二条消息删去“nuPlan 优先”，原话“排期由 S2 定，不进登记” [C174]。
- 同一行的“晚签时披露届时已见信息”删去，模块第 5 行只写实施决定 [C16]。论文不另加披露段，依据是 12-06 原话“论文不需要写这些，也没人这么做” [C06]。按 11-21 00:49 裁定第 3 条“标明登记时已经知道哪些结果” [C138]，第 1.4 节冻结件内注明实际登记时间及届时已知的结果，引用相应带时间的台账条目；本包编制时已知 Wayformer nuPlan 06 的登记打分已完成 [C102]、AutoBot WOMD 登记读数已打开 [C99]。不倒签。这一句不改变训练的任何输入（理由见第 8 节第 9 条）。
- 第 11 行（训练总体与比例）[C12]：改为“同。官方 training 中按冻结版第 38 行规则取哈希最小的 100 个分片（10%）[C31]，即 AutoBot 所用 `TRAIN_SHARDS_v1.txt` 同一组，不另抽；转换场景复用 241 上 AutoBot 的 `converted_v2`，使用前按训练登记核来源与转换确定性。” [C23]
- 第 12 行（训练目标与缓存）[C13]：保持“改”，原文的两遍独立写出与两类特定异常的跳过规则不变，句末加“转换场景复用 `converted_v2`；缓存在 142 用 Wayformer nuPlan 正式训练所绑 UniTraj 树、照 CL211 的写出流程写出，配置差异照训练登记；训练目标身份须与 AutoBot `cache_v2` 逐根相同（新增的可比性放行条件），不等即停。” [N01]
- 第 13 行（训练量与更新数）[C14]：原文不变。
- 第 14 行（训练种子及配置）[C15]：改为“改（继承 Wayformer nuPlan 正式配置）。种子 20261006、20261007、20261008 按此顺序，seed、PYTHONHASHSEED、data_order_seed 同号；配置逐键继承同号 Wayformer nuPlan 正式配置，只改训练登记列明的各项；不继承 AutoBot 100 epoch／批 128 的运行合同。开训前逐键核差异，列明以外有差异即停。OOM 即停，不缩批；经日志确认的外部中断按 nuPlan 现行规则同种子从第 0 步重来；其他失败停报，重跑另裁；三颗全部跑完，不按结果挑种子或 checkpoint。” [C48][N01]

### 1.4 训练范围文本（签字后冻结为 Wayformer WOMD 训练登记 v1.0）

1. 范围：Wayformer 在 WOMD 上的正式训练，三颗种子。本登记只管训练；分析、预测与读取顺序由模块 v0.4 的科学冻结另签，顺序见模块第 141–143 行的①至⑤ [C18][C19][C20]。
2. 训练总体：100 个训练分片，即 `TRAIN_SHARDS_v1.txt`，规则同冻结版第 38 行 [C23]。训练分片的未来帧属训练数据。评估分片留在 241，本登记的任何步骤都不读 [C08][C28]。
3. 转换与来源：复用 241 `/mnt/evo/thsxw/womd_train/converted_v2/` [C53]，共 33,920,809,078 B [C52]。使用前在 241 核三件事，任一不符即停 [N01]：
   - `TRAIN_SHARDS_v1.txt` 的完整 SHA-256 `1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4`，取自冻结版第 29 行 [C141]，本机 `T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt` 同此 [C183]，前缀相符不算；100 个五位序号；241 原始哈希清单的 SHA 与冻结版第 30 行所记相同 [C175]，并按第 38 行在 241 重算，100 个序号与原始文件一一对应 [C142]；
   - 现存 `converted_v2` 与 CL211 留在 241 的逐文件清单相符 [C145]；转换侧的两次独立处理与全量复现采用 CL211 已通过的证据 [C144]；
   - 用冻结版第 39 行的转换工具、版本与环境（241 `env_stage0_py39_plan2`，含 `SD.update_summaries` 生成 `object_summary`）[C143]、`PYTHONHASHSEED=0`、元数据不写 `tracks_to_predict` [C33]，独立重转分片 00008 一次，须与 `converted_v2` 中的 00008 逐字节相同。
   中转时由 241 端生成逐文件 SHA 清单，142 落地后逐文件核。
4. 样本：每场景一个窗口，`starting_frame = 0`，历史 21 帧、未来 60 帧、interval 1；窗口内所有通过冻结 `trajectory_filter` 的对象各作一个目标，`only_train_on_ego = False` [C24]。写出时核 `trajectory_filter` 的调用次数等于场景数（AutoBot 的同类核对见补充 02 [C146]）[N01]。原生预处理只按场景跳过两类异常：`common_utils.py:349` `get_kalman_difficulty` 的 `TypeError: 'NoneType' object is not iterable` [C139]，与 `common_utils.py:197` `find_true_segments` 的 `IndexError: index 0 is out of bounds for axis 0 with size 0` [C140]；逐类计数，不设比例线；位置、函数、类型或消息有一项不同即停 [C25]。先核绑定树中这两处的位置与冻结版所指相同；不同就先停报，不按相似报错放行 [N01]。
5. 缓存与写出：Wayformer 原生格式（32 总槽与地图），每根 `0.h5` 加 `file_list.pkl`；用 Wayformer nuPlan 正式训练所绑的 UniTraj 树与 `wayformer.yaml`、`config.yaml` [C13]。写出流程照 CL211 写 AutoBot `cache_v2` 的做法：以 nuPlan 种子 20261008 的正式配置为基线，经正式训练入口的配置解析得出写出配置 [C176]，原生预处理、两类异常的跳过与计数、冻结 `trajectory_filter` 分支都照第 4 条。写出配置的允许差异由本条列定，不由写出方自列 [N01]：
   - 基线是 Wayformer nuPlan 种子 20261008 的正式配置 [C51]。原始配置只准改 CL211 改过的同一组键：`cache_path`、`exp_name`、`h5_path_map`、`output_dir`、`run_identity`、`train_roots`、`write_domain` [C182]；解析后的配置键集合与基线相同，差异只准落在 `cache_path`、`train_data_path`、`max_data_num`、`starting_frame`、`exp_name` [C177]。
   - 解析后的值：历史 21 帧、未来 60 帧、interval 1、每根 `starting_frame` 为 0、`only_train_on_ego = False`（第 4 条）[C24]。
   - 与 CL211 写 `cache_v2` 时解析出的写出配置逐键比较 [C177]，差异只准是 CL447 为 Wayformer nuPlan 改的四个字段（`max_num_agents` 15→32、`max_num_roads` 256→384、`max_points_per_lane` 20→30、`model_name`）[C178]，以及路径与运行名。
   - 键、值或写出流程不符即停。S3 先行时用同一规格。
   转换与写出进程在解释器启动前设 `PYTHONHASHSEED=0`。分片 00008 在 142 写进两个空输出根，由两个独立进程各写一遍：`0.h5` 逐字节相同，`file_list.pkl` 只统一路径前缀后逐字节相同，不排序 [C153]；全量另写一次，其中的 00008 与独立件相同。随后 lzf 无损重新打包，逐根逐元素零差异，含形状与 dtype，按记录键对齐比较；每个 lzf 根的 `file_list.pkl` 与对应原始根的只统一根路径前缀后逐字节相同，不排序，记录到 H5 的对应与读取顺序因此不变 [N01]。原始缓存保留到三颗训练结束，照 nuPlan [C46][N03]。
6. 计数与身份（模块第 13 行要求自读自报 [C160]；逐根身份相同是本登记新增的可比性放行条件）：
   - 训练身份键取能跨格式识别的（分片、原始场景 ID、窗口起帧、目标原始 Track.id），或由执行方证明现有记录键与之等价；从两边实际记录各自取键，逐根比身份及其重数，查重复与遗漏 [N01]。
   - 参照是 AutoBot `cache_v2` 的身份清单，先用补充 02 所记的全长 SHA（前缀 9ca2b31f）核它 [C38]，再由它生成逐根期望值；`cache_v2` 合计 486,484 是 AutoBot 的实测 [C35]，只作参照，不作 Wayformer 的计数。
   - Wayformer 侧另存根目录、记录键、顺序与映射的清单并取 SHA；两种格式的清单字节不要求相同。
   - 拿不到可映射的身份就停报，不写“已核相同”；任一不等也停报、查因，不重编号、不补删样本、不另抽分片 [N01]。
   - 最后用正式训练入口读取将用于训练的全部 100 个 lzf 根：总记录数等于逐根之和，没有指向原始根的 `file_list.pkl`，没有截样或漏根 [N01]。
   - 另报原始与保留场景数、目标数、每轮步数、实际更新数，以及样本与更新相对 Wayformer nuPlan 的比值（nuPlan 训练样本 705,832 [C147]，每轮 5,515 步 [C36]）[C14]。
7. 配置：开训前在冻结件附绑定表——三颗各自的 nuPlan 基线配置与 SHA [C49][C50][C51]、训练入口、UniTraj 树、写出脚本与两份 YAML 的 SHA [N01]。派发解析出的三份 WOMD 配置开训前归档并取 SHA，回执核这三个 SHA。每颗与同号 nuPlan 基线逐键比较，允许的差异只限第 1.2 节标“配置改键”的五项：数据根列表（100 个 lzf 根，按分片序号升序）、各根 `max_data_num`、`starting_frame` 列表（每根一个 0）、运行身份与目录、CUDA 设备；其他差异即停 [N01]。数值以三份基线配置的实际值为准：精度 fp32 [C43]、关闭严格确定性 [C44]、batch 128 与 workers 8 [C45]、150 个 epoch、取末轮、原生 AdamW 与 OneCycleLR [C41]；`pin_memory` 在 nuPlan 是有条件的建议 [C154]，同样取基线配置的实际值。正式入口从头训练，不读 nuPlan 根或任何 checkpoint [N01]。三份生效配置的数据根逐项取自第 6 条正式入口读验通过的同一份有序 lzf 根清单，各根 `max_data_num` 取绑定表所列值，且不小于该根实测记录数；设备按 S2 解析 [N01]。生效的精度与后端设置等于同号 nuPlan 正式运行的实际值，裁定记录写为 `precision 32-true`、`float32_matmul_precision medium` [C179] 与 `deterministic=False`、`benchmark=True` [C180]。原生 AdamW、OneCycleLR 及其步进单位不改；若配置、入口或绑定代码把调度总步数或训练终止条件写死为 nuPlan 的数，开训前停报，由负责人裁定，不改轮数补齐更新 [N01]。
8. 种子：20261006、20261007、20261008，按此顺序开训；`seed`、`PYTHONHASHSEED`、`data_order_seed` 同号 [C40]。训练解释器启动前核环境中的 `PYTHONHASHSEED` 等于该颗种子，生效的 `seed` 与 `data_order_seed` 也等于该颗种子；写出缓存时的 `PYTHONHASHSEED=0` 不得带进训练 [N01]。先例：AutoBot WOMD 有两次运行误用数据顺序种子而作废 [C148]。三颗全部跑完，不设日期截止。
9. 硬件与运行：142 的两份 A100 40 GB 级显存（GPU0 的 MIG 7g.40gb 实例、GPU1 整卡）[N05]，一份一颗，不与其他作业同卡；开训前执行方核设备归属、MIG 实例与独占，不以旧快照放行。脱离会话运行，每轮写 lineage 与 checkpoint；查看进度只读；checkpoint 归档位置由派发定。
10. 失败：OOM 停报，不缩批。只有经日志确认属于外部中断（主机重启、断电、驱动或卡掉线、进程被他人终止）的，才按 nuPlan 现行规则同种子、同配置从第 0 步重来 [C48][C137]；旧目录标废保留，不续训，不进任何分析，记录并在论文披露。程序或数据异常、非有限的训练值、原因不明的退出，一律停报，重跑另裁 [N01]。关闭严格确定性，不承诺全程重训逐字节相同 [C44]。不训练其他配置、不调参数，不按任何结果挑种子或 checkpoint。
11. 与 AutoBot WOMD 的可比界限（论文照写）：共享原始 100 个训练分片、20 个评估分片和规定的选取规则；训练目标身份按第 6 条核，最终评估成员及过门数照实报。各用本架构正式配方，轮数（AutoBot 100、Wayformer 150）[C30][C41]、确定性设置 [C44] 与训练主机（Wayformer 在 142 [C42]）不同；同号种子便于并列，不消除配方、硬件、暴露量或训练随机性的差异，不作受控的数据集或架构效应估计。

## 2 缓存构建计划

### 2.1 在哪台机器建：142

- 盘：原始缓存估约 735,790,899,206 B [C93]，算法是 AutoBot 实际样本数乘 Wayformer nuPlan 每记录字节数，两者每记录字节比 2.209 [C87]；lzf 后约 109,868,732,150 B [C94]，用 CL465 四批合计压缩比 6.697 [C90]。142 `/tmp3` 在 12-06 11:02 的可用量为 2,659,377,291,264 B [C60]（执行方读数）。
- 代码与环境：训练读的格式由 142 上已绑的 UniTraj 树决定，在同一棵树上写缓存，格式对得上；写出流程与配置差异照第 1.4 节第 5 条（CL211 的做法）。
- 训练就在 142 读本地盘；142 与 241、243 都不通，只能经本机中转 [C57]。
- 不选 241：241 `/mnt/evo` 当前可用量我没有读数，11-29 以后 MTR 又在 241 建了 WOMD 训练与评估输入 [C97]，放得下上面那份原始缓存没有证据；241 的 CPU 与盘正供 MTR WOMD 训练 [C68]。
- 不选 243：要经本机中转两次（241 到 243，再 243 到 142）；它的长处是与 nuPlan Wayformer 缓存同为 x86 构建。
- 平台差别：142 是 aarch64 [C54]，AutoBot 的 `cache_v2` 在 x86 的 241 上建。第 1.4 节第 6 条的身份闸只核训练人口，不证明跨平台张量逐位相同；同机两遍写出只测可重复，lzf 比对只测重新打包无损，都不测跨平台数值相等。本登记采用 142 的原生写出作训练输入，残余的末位数值差异写为限制。身份闸不过时先查原因；改在 243 建是须批准的退路，不是自动通过的条件。

### 2.2 步骤（执行方）

0. 第 0 步：本节和第 1.4 节每条理由，有文件或实测与之矛盾的，先报。
1. 第 1 步（只读）：142、本机中转盘与 241 的 df，并给各自的峰值估计与暂停线（第 1.2 节）；142 上正在跑的作业（08 证书及其审计、MTR nuPlan）各自的护栏会不会被建缓存触发；记下 MTR nuPlan 步时中位数与证书吞吐作基线（开工前最近一段，窗口长度写明）；142 训练环境的版本与绑定树 SHA；OneCycleLR 总步数与训练终止条件在绑定树里怎么得出（第 1.2 节）；CL211 写出流程在 142 绑定树上的对应（正式入口的配置解析、原生预处理、两类异常的位置），以及 CL211 留在 241 的写出配置解析记录（第 1.4 节第 5 条）。
2. 241：第 1.4 节第 3 条的三项核对（分片清单与原始文件、`converted_v2` 对 CL211 清单、独立重转 00008）；只碰训练分片 [N01]。
3. 中转：`converted_v2` 的 100 个分片经本机到 142，241 端逐文件 SHA 清单，142 落地逐文件核。
4. 142：用已核过的训练分片 00008 做导入与单场景预检（训练环境能否跑原生预处理），不能就停报。
5. 142：00008 写进两个空输出根，两个独立进程各一遍，两份比对（第 1.4 节第 5 条）。
6. 142：全量 100 根另写一次，并行进程数由执行方定；两类登记异常以外即停；全量中的 00008 与两份独立件比对。
7. 身份与计数核对（第 1.4 节第 6 条前四项）。
8. lzf 无损重新打包与逐元素比对；原始缓存保留；正式训练入口读取全部 100 个 lzf 根（第 1.4 节第 6 条第五项）。
9. 交付：清单、计数、比对回执与各步时间；审查方把关后才写训练派发。

降速：建缓存期间 MTR nuPlan 步时中位数比基线升超 10%，或证书吞吐比基线降超 10%，就降速或暂停 [C96]，沿用 11-29 为建 nuPlan 输入定的门槛；没有有效基线就停报。241 上只做一个分片的重转和读盘传出，照 241 现行护栏，不套用 142 的基线。

### 2.3 耗时估计与依据

下表是情景外推，不是端到端区间。

| 步 | 估计 | 依据 | 未计入 |
|---|---|---|---|
| 241 核对与 00008 重转 | 估不了 | 无先例计时 | — |
| 中转（本机到 142 一段） | 0.41 [C83] 到 0.97 [C84] 小时 | 33,920,809,078 B [C52]；本机到 142 两次实测 9.3 [C58] 与 21.9 [C59] MiB/s | 241 到本机一段没有实测；两端清单与哈希的读盘；并发占用 |
| 写缓存 | 8 路理想 2.01 [C86] 到单进程 16.09 [C85] 小时 | AutoBot 在 241 的 100 片原生写出秒数之和 26,224 s [C95]，乘每记录字节比 2.209 [C87]；假设耗时随字节数线性、八路理想扩展 | 写出未必由输出字节决定；142 aarch64 核与 241 核的速度差、机械盘、与证书和 MTR 的争用；预检与两份独立 00008 的写出与比对 |
| 身份与计数核对、正式入口读取 | 估不了 | 无先例计时 | — |
| lzf 重新打包 | 单进程 3.21 小时 [C88] | CL465 第 0001 批单进程 375.2 s [C89]，即每秒 63,577,935 B [C158]，按原始字节数外推 | 逐元素比对的时间、并行 |

能估的几项都没有计入争用、排队、降速与交付，也没有本机型的实测；合计日期给不出一个数。

## 3 GPU 计划

### 3.1 卡况（执行方读数，我没有连服务器核对）

| 卡 | 现在谁在用 | 何时空 |
|---|---|---|
| 142 GPU0 的 MIG 7g.40gb [N05] | Wayformer nuPlan 08 证书，11:10:48 启动 [C63]，11:11:27 首进度 1/2,915 窗 [C64]；证书之后还有四窗串行审计、比对与 access_check [C65]；CL807 的 GPU 段（07、08 的噪声生产）也绑这张 [C66] | 估不了；按 06 证书推断的速度，证书本身约 34.9 小时 [C91]，即约 2026-12-07 22:06 [C92]，只作参考 |
| 142 GPU1 整卡 | MTR nuPlan 06，12-03 02:01 首进度 [C108]；GPU1 归 MTR 的 nuPlan [C67]；另有 pid 3043336 占 2,524 MiB，归属未知 [C61] | 按首轮 3.195 小时 [C74]：06 约 2026-12-08 09:49 [C72]；07、08 若同卡接续约 2026-12-19 01:25 [C73]（推断） |
| 241 GPU0 | 留出线 7b 盲终拟合，代码把 GPU 固定为 0 [C70]，同卡另有其他用户进程，历史读数中剩余显存最低 19,809 MiB [C69] | 估不了 |
| 241 GPU1 | MTR WOMD 06 的 a0009，07、08 排队 [C68] | 估不了 |

### 3.2 三颗能否并行：不能

- 充分理由：本合同只准 142 的两份设备、一份一颗（第 1.4 节第 9 条），最多两颗同时；一颗 Wayformer 训练在 A100 上约占 33,028 MiB [C71]，两颗也挤不进一份 40 GB。
- 241 两张卡都有人用，都没有结束日期 [C68][C69]；历史最低余量不能证明任何时刻都装不下，但 241 不在本合同的训练主机内。
- 别的主机没有新读数；NDPNet/DenseTNT 统筹 12-06 的文件也写了“142、243、133 有无空卡没有新读数” [C103]。没有读数不等于没有空卡；换卡型还会与 Wayformer nuPlan 的 A100 不同，不建议。
- 两颗并行也要用 GPU1，而 GPU1 现归 MTR 的 nuPlan [C67]。

### 3.3 冲突

- 与 Wayformer 08 证书：冲突。证书及其后的审计在 MIG 上 [C63][C65]，结束前 WOMD 不能用 MIG。
- 与 CL807 的 07、08 噪声生产：冲突。其 GPU 段绑 MIG [C66]；06 的生产已交最终清单 [C107]，07、08 的生产我没看到开始的记录，时长估不了。
- 与 MTR nuPlan：GPU1 归 MTR 的 nuPlan [C67]，按首轮速度 07、08 若接续约到 2026-12-19 [C73]。
- 与 MTR WOMD：训练 GPU 不冲突，MTR 在 241 GPU1 [C68]，Wayformer 在 142。241 上训练分片的核对与传出、第 4 节第 5 步的评估端建输入与 MTR 争 CPU、盘与带宽；第 7 步的无标签前向生产要 241 的卡，与 MTR WOMD、GPU0 的固定任务及其他占用按实况排队。“评估分片不离开 241” [C08] 只规定位置，不规定用卡；某个建输入或读者子步骤若确需卡，在其派发里指明。
- 其他：GPU1 上归属未知的进程 [C61]；NDPNet/DenseTNT 若要借 142 的卡会争用 [C103]。
- 建缓存与 142 上作业的盘和 CPU 争用：降速规则见第 2.2 节。

### 3.4 排卡（S2）

- **甲（审查方建议）**：WOMD 三颗都在 MIG 上串行。开始时刻取四者中最晚的：训练登记冻结并取得时间戳、缓存交付获审查方放行、MIG 上排在前面的工作（08 证书及其审计、CL807 的 07、08 GPU 段）完成、MIG 可独占。训练纯时长 196.5 [C77] 到 236.1 [C79] 小时，即 8.19 [C78] 到 9.84 [C80] 天，两端分别按每颗 65.5 [C75] 与 78.7 [C76] 小时，即 08 在 GPU1 整段与 06、07 同时训练时的每批耗时；这是 nuPlan 单跑与并跑批时的外推，不是 MIG 上单跑 WOMD 的实测上下界。
- **乙**：须负责人把 GPU1 改派给 WOMD，且两份设备与缓存都就绪；两颗并行、第三颗接先空出的设备，约 144.2 [C81] 小时（6.01 [C82] 天），这假设两份设备同时可用。MTR nuPlan 06 结束只空出 GPU1 一份；两份设备错峰空出时按实际释放时刻排，不承诺从 MTR 06 结束起这个时长内完成。代价是 MTR nuPlan 07、08 要换卡或推后。
- MIG 上 CL807 与 WOMD 的先后：11-21 原话“优先级肯定是先nuplan” [C07]；把这句用到 MIG 排队上是审查方的推论，不是裁定，照此默认 CL807 在先。若要 WOMD 在先，07、08 的噪声生产顺延至少一颗的训练时长。
- 建议甲、CL807 在先。理由：少动 MTR 的排期，合 nuPlan 优先的推论；不是说甲一定更早完工。改主意的条件：含排队的五模型关键路径表显示 Wayformer WOMD 是赶 2027-01-22 的最长路径。

## 4 训练后到出登记读数

| 步 | 内容 | 在哪 | 估计与依据 | 先后 |
|---|---|---|---|---|
| 1 | 每颗训练回执：150 轮、退出码、末轮 checkpoint 与 lineage、配置 SHA 与登记一致；checkpoint 归档 | 142 | 估不了（归档方式由派发定） | 每颗训完即做 |
| 2 | ① 每颗训练侧 ego 原生误差与位移逐记录数组私封，只交计数、v₀ 分布与 SHA [C18] | 142 | 估不了；本模型在 WOMD 上没有先例 | 该颗回执齐后；也可三颗齐后统一做 |
| 3 | ② 科学冻结：模块其余 35 行的文本起草可与训练并行 [C100]；①齐后才做逐项裁定、独立复审、批准确切字节与时间戳；取得时间戳后，按批准的代码从私封数组算 12b/C-train 表并取 SHA [C150] | 本机 | 估不了，取决于裁定 | 起草与训练并行；定稿在①之后 |
| 4 | 分析代码移植到 Wayformer WOMD：CL250、CL308、CL436、CL298、CL986 及 E306、E308 合同；阈值 AutoBot 14、Wayformer 31 [C101]；替身测试 | 本机与 241 | 估不了；现在就能开始 | 与训练并行 |
| 5 | 241 建 Wayformer 评估端输入（32 槽缓存），按评估专属规则：固定 20 个评估分片，自车为唯一目标，转换不调用 `update_summaries` [C155][C156]；记录资格与排除；“建不是读”，不打开未来字段 [C09]；带真值的缓存或窗口不作移植样例转出 [N01] | 241，CPU 与盘 | 估不了：241 盘余量没有读数，AutoBot 评估缓存的耗时记录我没有找到 | 训练期间可做，照降速规则与 MTR WOMD 共用 CPU 与盘 |
| 6 | 交接：获准的末轮 checkpoint、配置与代码由 142 经本机送 241，两端核 SHA、种子与 lineage；只送模型过去，评估分片的任何内容不送出 | 142 → 本机 → 241 | 估不了 | 第 1 步之后 |
| 7 | ③ 生产者与正幅封存，三颗共 30 套 [C19]，照模块第 142 行的全部核对：过滤前全集 UTF-8 序号，P/T/U/K 与伪真值数组，完整 R/V 与 R 调查 [C162]，固定生产者与日期，对齐每颗正式 xy30，封四＋四＋二套并签总根 | 241，要一张卡 | 估不了：本模型 WOMD 前向成本未测；241 的卡何时空没有读数 | 与 ② 无固定先后 [C19]；要第 6 步 |
| 8 | ④ 最终冻结：整合读者代码与修订后的 E306、E308 合同，绑定已打时间戳的 ② 文本、训练表、每系统 36 列 [C151]、全种子根清单、全部闸、替身端到端与独立重算凭据 [C152]；WALK/EVIDENCE、跨家族终审、推送 | 本机 | 估不了 | ②③ 之后 |
| 9 | ⑤ ④完成且全部登记种子完训、回执齐才放行。每颗只由一个获准进程读真值一次，真值留在该进程内存；先判 21–50 帧资格，同一读内完成 #1–15 中用真值的项目；跨种子只交获准的键和标量；齐后先一次记定 Δ_W，再算终点带、状态与预测；运行失败停报，不修改重跑 [C20] | 241 | 估不了：唯一读取的计算时长与等卡时间都没有本模型的依据 | 第 8 步之后 |
| 10 | 发布并打开获准结果，照 AutoBot WOMD 的 CL986、CL989 先例；不再开真值 | 241 | 只打开一步可参照 AutoBot：打开读数的派发 12:42 发出 [C98]，12:58 读数已打开 [C99]；这不是唯一读取与联合计算的耗时 | 第 9 步之后 |

出登记读数的日期估不了：第 2、3、5–9 步都没有本模型的耗时依据，第 7 步还要等 241 的卡。

## 5 风险与未核实

- 服务器状态全是执行方读数，我没有连服务器 [N04]。
- 每批耗时：WOMD 与 nuPlan 同为 32 槽，估计假设同批耗时；数据读取差别未测。
- OneCycleLR 的总步数与训练终止条件：绑定树的 `wayformer.py` 我在本机已知的 Wayformer 任务目录里没有找到，没读；若写死为 nuPlan 的数，开训前停报（第 1.2 节）[N04]。
- CL211 写 `cache_v2` 时解析出的写出配置：报告第 59 行说键集合相同、差异只限五个键 [C177]，逐键记录留在 241，我没有读；归执行方第 1 步 [N04]。
- 训练身份键：Wayformer H5 记录键的构成我没有读数；拿不到可映射的身份就停报（第 1.4 节第 6 条）。
- aarch64 构建：见第 2.1 节。
- `/tmp3` 是机械盘 [C55]，没有设置 sticky bit，任何用户都能删别人的文件 [C56]；nuPlan 三颗已在此训完。
- 142 GPU1 上 pid 3043336 占 2,524 MiB，归属未知 [C61]。
- NDPNet/DenseTNT 的 nuPlan 训练若要用 142 的卡，会与本计划争用 [C103]。
- 模块其余 35 行不在本包内，归第 4 节第 3 步 [C100]。

## 6 读过的文件（按角色）

- 全读：交接件 [C10]；WOMD 模块 v0.4 草稿 202 行 [C11]；WOMD 训练登记 v1.0 冻结版 112 行 [C22]；补充 01–03 全文 [C32][C34][C39]；Wayformer nuPlan 训练设置裁定 30 行 [C116]；11-21 00:49 裁定 31 行 [C159]；裁定 11-21 00:08 与 00:30 两份 [C119][C120]；`SCORING_ENTRY_07_08.md` 21 行；审查工具 v6 README 与设计页模板；终审回复全文 [C134]；收口复核回复全文 [C165]；负责人第二条消息照录 [C168]；CL211 配置审计脚本 46 行 [C169]。
- 读了所引各行：11-29 构建裁定第 3 行 [C121]；08 证书启动报告第 3、23、25、27、31、35 行 [C122]；CL463 报告第 11–25、56–58、69–101 行 [C123]；CL465 报告第 15、39 行 [C124] 与补充 02 第 38、48、100–101 行 [C125]；CL591 开训报告第 26 行 [C126]；准备度报告第 7、21、35–41、204 行 [C127]；冻结协议 v1.2 第 98–122 行（摘要前缀 9e69eb48，由准备度报告第 7 行绑定 [C127]）；NDPNet/DenseTNT 方案第 1–12 行与含 142、241、GPU 的各行 [C128]；CL211 报告第 3、12–13、22、44、57、59、65、71、73 行与派发第 26 行 [C129][C130]；CL447 最终报告第 17–21、192–212 行 [C170]；冻结版第 25–44 行 [C22]；CL807 报告第 6–48 行中的检索命中行 [C131]；MTR 补充 04 第 1–22 行、补充 06 第 5、14 行、06 派发第 5 行；台账快照中所引各行及 12-06 各条。
- 由脚本读取：CL211 汇总与聚合、CL447 最终报告第 176、181 行、142 记录 0168、1587、2159、2161、MTR nuPlan 06 的 milestones（脚本与输出见写出项）。
- 未读：准备度报告与 v0.2 计划草稿的其余行；绑定树的 `wayformer.py`（本机按文件名查过 cl440–cl469、cl471、cl472 各目录，没有；归执行方第 1 步）[N04]；AutoBot WOMD 评估缓存的构建计时记录（未找到，第 4 节第 5 步记估不了）；其他线的封存件（不开）。

## 7 跨家族终审的处理

终审回复 [C134] 共 18 条：11 条 MUST、7 条 SHOULD，一次处理，不再送审。

| 条 | 严重度 | 处理 | 改在哪 |
|---|---|---|---|
| 1 配置绑定与种子环境 | MUST | 采纳：绑定表、三份 WOMD 配置归档取 SHA、与同号基线比较、数值取基线实际值、从头训练、训练时哈希种子等于该颗种子；OneCycleLR 写死则停报 | 第 1.2 节后果、第 1.4 节第 7、8 条 |
| 2 转换来源 | MUST | 采纳：241 核分片清单与原始文件、核 CL211 逐文件清单、按冻结版工具重转、写出时核 `trajectory_filter` 分支 | 第 1.4 节第 3、4 条，第 2.2 节第 2 步 |
| 3 跳过规则不全 | MUST | 采纳：补齐函数与消息，位置不符先停 | 第 1.4 节第 4 条 |
| 4 两遍独立写出、步骤顺序 | MUST | 采纳：两个空根两个进程各写一遍，再全量；转换侧引 CL211 已过的证据；预检移到中转之后 | 第 1.4 节第 3、5 条，第 2.2 节 |
| 5 身份闸 | MUST | 采纳：明写为新增放行条件，跨格式身份键、逐根比重数、参照清单先核全长 SHA、正式入口读 lzf 全部根 | 第 1.3 节第 12 行 [C13]、第 1.4 节第 6 条 |
| 6 aarch64 说法过窄 | SHOULD | 采纳：身份闸不证明跨平台数值相等，写为限制；改在 243 建须批准 | 第 2.1 节 |
| 7 十项分类、S3、空间 | MUST | 采纳：十项分三类；S3 单签须同签第 10 项与缓存规格；空间峰值与暂停线开工前定，243 与 241 的旧线不移植；降速写明方向与基线 | 第 0、1.2、2.2 节 |
| 8 中断与失败的分界 | MUST | 采纳：外部中断才从第 0 步重来，其余停报 | 第 1.3 节第 14 行 [C15]、第 1.4 节第 10 条 |
| 9 晚签记录与可比性措辞 | SHOULD | r2 部分采纳；收口复核判 r2 的理由不成立，本版改为采纳：可比性措辞照改；内部登记引用已有带时间的台账，标明登记时已知结果，不另加论文披露段（第 8 节） | 第 1.1、1.3 节，第 1.4 节第 11 条 |
| 10 估计的性质 | SHOULD | 采纳：标为情景外推，列未计入项，lzf 写出速率 | 第 2.3 节 |
| 11 第 5 步不用卡 | SHOULD | 采纳：改正第 5 步为 CPU 与盘，补其他占用 | 第 0、3.2、3.3 节 |
| 12 排卡起点与乙的假设 | SHOULD | 采纳 | 第 3.4 节 |
| 13 ①②与训练表的先后 | MUST | 采纳：起草并行，定稿在①后，取时间戳后算训练表 | 第 4 节第 2、3 步 |
| 14 交接与③④清单 | MUST | 采纳：加交接步，③④照模块第 142–143 行列全 [C19][C20] | 第 4 节第 5–8 步 |
| 15 ⑤放行条件 | MUST | 采纳：④完成才放行；第 10 步只发布打开；12:42–12:58 只作打开一步的参照 | 第 4 节第 9、10 步 |
| 16 设计页的“已覆盖” | SHOULD | 采纳 | 设计页 r2 第 2 节 |
| 17 分辨率说法 | SHOULD | 采纳 | 设计页 r2 第 4 节 |
| 18 结果表漏丁中全带负与过门情形 | MUST | 采纳，照模块第 86、93 行 [C149][C157] | 设计页 r2 第 5 节 |

## 8 收口复核与本版改动

收口复核回复 [C165] 只有一次，结论 REVISE。照负责人原话“复核后不再送审” [C167]，审查方逐条判断后改完，不再送审。

| 项 | 复核结论 | 审查方判断与处理 | 改在哪 |
|---|---|---|---|
| 第 1 条 配置与种子 | 未到位：生效配置的数据根没有绑定到已核清单；终止条件写死没有覆盖 | 采纳：数据根取自第 6 条读验通过的同一份有序 lzf 根清单；`max_data_num` 不小于实测；精度与后端设置等于同号 nuPlan 正式运行，值引裁定记录 [C179][C180]；终止条件写死与调度总步数同样停报。复核要求“签 S1 前停报”，本版写“开训前停报”：读绑定树是执行方第 1 步的事，可能晚于签 S1，训练派发在其后，停报仍在任何训练之前 | 第 1.2 节后果、第 1.4 节第 7 条、第 2.2 节第 1 步 |
| 第 2 条 转换来源 | 未到位：分片清单只核 SHA 前缀；写出差异由写出方自列 | 采纳：写全长 SHA，核原始哈希清单的 SHA 并重算；允许差异由第 1.4 节第 5 条列定，与下面的审查方自查一并改 | 第 1.4 节第 3、5 条 |
| 第 5 条 身份闸 | 未到位：重打包后 `file_list.pkl` 的对应或次序对调查不出 | 采纳，写法更短：lzf 根的 `file_list.pkl` 与原始根只统一路径前缀后逐字节相同、不排序，逐元素比对按记录键对齐；性质与复核的替换句相同，不另读一遍原始根 | 第 1.4 节第 5 条 |
| 第 3、4、7、8、13、14、15、18 条 | 到位 | 不改 | — |
| 第 9 条部分采纳的理由 | 不成立：12-06 那条原话所撤销的是“NDPNet/DenseTNT r2 随推送打时间戳与相应披露” [C181]，讲的是论文；11-21 00:49 第 3 条针对 Wayformer 的 WOMD 登记 [C138]，两者可同时执行 | 采纳。r2 把“论文不需要写这些，也没人这么做” [C06] 推到内部登记，原文不支持。改为登记件内注明登记时已知结果、引用已有带时间的台账，不另加论文披露段，不倒签。这一句不改变训练输入；如与 12-06 原话不合，可由负责人签 S1 时划掉，其余文本不受影响 | 第 1.3 节第 5 行的第二条 [C16] |
| 第 3 项 删去“nuPlan 优先” | 无问题 | 改为“无条件实施。”，原话“排期由 S2 定，不进登记” [C174] | 第 1.3 节第 5 行 [C16] |
| 其他 | 无 | — | — |
| 审查方自查：写出流程 | — | r2 写“用 Wayformer nuPlan 正式训练所绑的……写出脚本”，并让写出方自列与 nuPlan 写出配置的差异。CL211 写 `cache_v2` 是以 nuPlan 正式配置为基线、经训练入口解析、只改七个原始键 [C182]；CL447 的 Wayformer nuPlan 构建与 AutoBot 只差四个字段 [C178]。本版把写出流程定为 CL211 的做法，并列定两组允许差异。照 r2 写，可能用 nuPlan 的构建流程写 WOMD，或放过写错的数据集键 | 第 0 节第 2 条、第 1.2 节第 5 项、第 1.3 节第 12 行 [C13]、第 1.4 节第 5 条、第 2.1、2.2 节 |

SUPERSEDED-OK REPORT_CL465.md 补充 02 不取代该报告第 0001 批单进程重新打包的计时，本包两份各引各的行 [C124][C125]。
SUPERSEDED-OK WAYFORMER_WOMD_TRAINING_PACKAGE_20261206.md 本文件取代 r2，r2 取代它；绑定它只为记录所取代的字节。
SUPERSEDED-OK WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r2.md 本文件就是它的取代件，绑定它只为记录所取代的字节。
SUPERSEDED-OK LEDGER_SNAPSHOT_20261206.txt `_2` 是 14:46 以后另取的快照，不取代本件；本包所引行号都按本件，复核附件 H 引的也是本件。
SUPERSEDED-OK OWNER_MESSAGE_2026-12-06.txt `_2` 照录负责人的第二条消息，不取代第一条的原文。

```claims
C01 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C02 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06.txt | 13 | contains "请一次交齐，交负责人签字，签字前不开训"
C03 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06.txt | 14 | contains "建议用 AutoBot WOMD 同一组 100 个训练分片（10%）、种子 20261006/07/08、Wayformer nuPlan 正式训练设置不变"
C04 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06.txt | 18 | contains "签字前做一次跨家族终审，不反复。"
C05 | ruling | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 6991 | contains "要在5个模型2个数据集上实现"
C06 | ruling | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 6990 | contains "论文不需要写这些，也没人这么做"
C07 | ruling | T5\cl445_gate_spec_v0_2_survey_wayformer_plan\RULINGS_2026-11-21_0008_wayformer_womd_o2_o4.md | 7 | contains "优先级肯定是先nuplan"
C08 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "评估分片不离开 241"
C09 | line | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "照“建不是读”记账，不打开未来"
C10 | sha | T5\cl858_handoff_wayformer_review_4\wayformer_posttraining\HANDOFF_WAYFORMER_REVIEW_6_20261206.md | bc5194e2985e7cd18088c69ec2fffa403aacaadd4d0bbd21c0c2ea57b37828f5
C11 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e
C12 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 11 | contains "Wayformer 若同规模用同一规则、同一组，不按结果另抽"
C13 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 12 | contains "改为 32 总槽、Wayformer 原生缓存和地图"
C14 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 13 | contains "样本和更新相对 nuPlan 的比值"
C15 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 14 | contains "是否承诺同三颗及复用 nuPlan Wayformer 原生训练配置须裁定"
C16 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 5 | contains "首个正式 Wayformer 标签前须记录是否无条件实施"
C17 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 7 | contains "模型专属训练登记在开训前单独冻结并取时间戳"
C18 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 141 | contains "①每颗训练 ego 原生误差／位移逐记录数组私封"
C19 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "三颗共 30 套"
C20 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 143 | contains "每颗只读一次"
C21 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 169 | contains "固定原评估 20 分片"
C22 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C23 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 38 | contains "`TRAIN_SHARDS_v1.txt` 的 100 个分片"
C24 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 40 | contains "`starting_frame = 0`，历史 21 帧、未来 60 帧"
C25 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 41 | contains "只接受两类已知异常"
C26 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 42 | contains "每个训练分片一个根目录，根目录顺序按分片序号升序"
C27 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 57 | contains "允许的差异（仅限）"
C28 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 52 | contains "任何评估窗口的未来真值在三颗种子全部训练结束前不读"
C29 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 40 | contains "`max_num_agents = 15`"
C30 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 56 | contains "（100 个 epoch；单卡；批大小 128"
C31 | value | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 10 | 比例（(\d+)%） | 10% | exact | single
C32 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md | 735c1fd06deb0c280341adcc107d0575034612b3c2362c182e1582264d767a35
C33 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md | 11 | contains "`PYTHONHASHSEED=0`"
C34 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 14700b929c4d56a0ad8d5f6ec70c2766bb41ef46b14068c2b30bbd969d8af549
C35 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 8 | contains "训练样本 **486,484** 个"
C36 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 9 | contains "每个 epoch 3,801 步（nuPlan 5,515 步）"
C37 | value | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 9 | 约为其 (\d+\.\d+)% | 68.9% | point | single
C38 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 10 | contains "9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c"
C39 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_03.md | 5a09a5079681fa7b561fdfb0a127f0f600fd1686a4ee1c31473c1ef66fc53d16
C40 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_03.md | 5 | contains "三者都等于该颗登记种子"
C41 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 7 | contains "150 epoch、末轮、原生 AdamW 与 OneCycleLR 已登记"
C42 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 18 | contains "训练主机为 142"
C43 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 25 | contains "**精度：fp32**"
C44 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 26 | contains "**关闭严格确定性**"
C45 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 27 | contains "**batch 128，workers 8**"
C46 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 28 | contains "原文件保留在 142 与 243 直到三颗训练结束"
C47 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 29 | contains "种子 20261006 在 GPU 1、20261007 在 GPU 0 的 MIG 实例同时开训"
C48 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 29 | contains "同种子从第 0 步重来"
C49 | line | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 5 | contains "6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe"
C50 | line | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 6 | contains "0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c"
C51 | line | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 7 | contains "c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b"
C52 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 12 | contains "converted_v2 共 33,920,809,078 B"
C53 | line | T5\cl211_womd_train_repilot\PROMPT_CL211_womd_train_repilot.md | 26 | contains "`/mnt/evo/thsxw/womd_train/cache_v2/` 与 `converted_v2/`"
C54 | line | T5\cl463_a100_survey\REPORT_CL463.md | 75 | contains "aarch64（Neoverse-N1，80 核"
C55 | line | T5\cl463_a100_survey\REPORT_CL463.md | 101 | contains "HGST 机械盘"
C56 | line | T5\cl463_a100_survey\REPORT_CL463.md | 25 | contains "没有设置 sticky bit"
C57 | line | T5\cl463_a100_survey\REPORT_CL463.md | 11 | contains "142 连 243、241、139 的 22 端口都超时"
C58 | value | T5\cl463_a100_survey\REPORT_CL463.md | 57 | 142 . (\d+\.\d+) MiB/s | 9.3 | point | single
C59 | value | T5\cl463_a100_survey\REPORT_CL463.md | 57 | MiB/s . (\d+\.\d+) MiB/s | 21.9 | point | single
C60 | line | T5\cl471_wayformer_training\remote\ssh142_log\2159_10.2.15.142\stdout.txt | 4 | contains "2659377291264"
C61 | line | T5\cl471_wayformer_training\remote\ssh142_log\2159_10.2.15.142\stdout.txt | 4 | contains "3043336"
C62 | line | T5\cl471_wayformer_training\remote\ssh142_log\2161_10.2.15.142\stdout.txt | 9 | contains "632320, 23680"
C63 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_DISPOSITION_AND_S08_CERTIFICATE_LAUNCH_20261206.md | 23 | contains "launched at 11:10:48.269"
C64 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_DISPOSITION_AND_S08_CERTIFICATE_LAUNCH_20261206.md | 25 | contains "1/2915 windows, 12/2,563,170 actions"
C65 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_DISPOSITION_AND_S08_CERTIFICATE_LAUNCH_20261206.md | 31 | contains "four-window serial audit, comparison and access_check"
C66 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 3854 | contains "CL807 GPU 段只用 GPU 0 MIG"
C67 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 3873 | contains "GPU 1 归 MTR 的 nuPlan"
C68 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 6964 | contains "a0009在241 GPU1接续"
C69 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 5582 | contains "W1 期间剩余显存最低 19,809 MiB"
C70 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 5559 | contains "冻结 make_binding.py 把 GPU 固定为 0"
C71 | line | T5\cl471_wayformer_training\REPORT_CL471_CL591_LAUNCH_01_20261123.md | 26 | contains "33,028"
C72 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_MTR_142_01.txt | regex ^ESTIMATE seed06_end at epoch1 pace 2026-12-08 09:49$ | exactly 1
C73 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_MTR_142_01.txt | regex seed08_end_if_serial_no_gap at epoch1 pace 2026-12-19 01:25$ | exactly 1
C74 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_MTR_142_01.txt | 1 | epoch1_hours (\d+\.\d+) | 3.195 | point | single
C75 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | 22 | epochs 150 (\d+\.\d+)$ | 65.5 | point | single
C76 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | 23 | epochs 150 (\d+\.\d+)$ | 78.7 | point | single
C77 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_02.txt | 1 | three seeds serial hours (\d+\.\d+) | 196.5 | point | single
C78 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_02.txt | 1 | days (\d+\.\d+) | 8.19 | point | single
C79 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_02.txt | 2 | three seeds serial hours (\d+\.\d+) | 236.1 | point | single
C80 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_02.txt | 2 | days (\d+\.\d+) | 9.84 | point | single
C81 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | 25 | hours (\d+\.\d+) days | 144.2 | point | single
C82 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | 25 | days (\d+\.\d+)$ | 6.01 | point | single
C83 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_03.txt | 4 | MiB/s (\d+\.\d+)$ | 0.41 | point | single
C84 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_03.txt | 3 | MiB/s (\d+\.\d+)$ | 0.97 | point | single
C85 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | 15 | \) (\d+\.\d+)$ | 16.09 | point | single
C86 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | 16 | hours (\d+\.\d+)$ | 2.01 | point | single
C87 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | 12 | ratio (\d+\.\d+)$ | 2.209 | point | single
C88 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_03.txt | 6 | bytes (\d+\.\d+)$ | 3.21 | point | single
C89 | value | T5\cl465_a100_repack\REPORT_CL465.md | 39 | 重新打包 (\d+\.\d+) s | 375.2 | point | single
C90 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_01.txt | 1 | ratio (\d+\.\d+)$ | 6.697 | point | single
C91 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_01.txt | 6 | pace (\d+\.\d+) end | 34.9 | point | single
C92 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_01.txt | regex end about 2026-12-07 22:06$ | exactly 1
C93 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | regex raw cache bytes .* 735790899206$ | exactly 1
C94 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_01.txt | regex ^ESTIMATE lzf bytes at source ratio 109868732150$ | exactly 1
C95 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | regex sum_native_write_s 26224\.0 | exactly 1
C96 | value | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 3003 | 升超 (\d+)% | 10% | exact | single
C97 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 3003 | contains "WOMD 100 训练分片与 5,858 窗评估输入在 241 建"
C98 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 6989 | contains "打开读数的派发 CL989"
C99 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 6999 | contains "AutoBot WOMD 登记读数已打开"
C100 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 6998 | contains "另 35 行是分析、预测、解释"
C101 | line | T5\cl858_handoff_wayformer_review_4\wayformer_posttraining\HANDOFF_WAYFORMER_REVIEW_6_20261206.md | 21 | contains "threshold 14 for AutoBot, 31 for Wayformer"
C102 | line | T5\cl858_handoff_wayformer_review_4\wayformer_posttraining\HANDOFF_WAYFORMER_REVIEW_6_20261206.md | 11 | contains "Access 69 completed the separate registered score"
C103 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 144 | contains "142、243、133 有无空卡没有新读数"
C104 | line | T5\cl446_round34_reading_and_wayformer_rulings\RULINGS_2026-11-21_0030_wayformer_seeds_exposure_noise_build.md | 28 | contains "偏离只改变缓存的时序，不改变采样"
C105 | line | T5\cl122_wayformer_readiness\WAYFORMER_READINESS.md | 41 | contains "不得默认同时长期保留"
C106 | line | T5\cl122_wayformer_readiness\WAYFORMER_READINESS.md | 40 | contains "Wayformer 当前活动的 train+development H5：2.25 TB"
C107 | line | T5\cl807_wayformer_noise_production\REPORT_S06_FINAL_MANIFEST_COMPLETE_20261205.md | 10 | contains "06 同一次 v5 续跑及最终预测清单流程已正常完成"
C108 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_MTR_142_01.txt | regex ^first_progress 2026-12-03T02:01:50 | exactly 1
C109 | sha | T5\cl992_wayformer_womd_training_package\code\estimate_womd_wayformer.py | 8ad1b558a2fd97aa2fb0337aab5f97a81fea49ea40f1e12def2b74c614ee47d1
C110 | sha | T5\cl992_wayformer_womd_training_package\code\estimate_mtr_nuplan_142.py | 24105a995c804f29d8204101be5c75735f64d5fb53d9b3999e2bebb89d0e26fa
C111 | sha | T5\cl992_wayformer_womd_training_package\code\estimate_supplement_01.py | 851d00ae5f05a771a2cb429a727690567b273433cde2194396d39fdf77959a77
C112 | sha | T5\cl992_wayformer_womd_training_package\code\estimate_supplement_02.py | 12191d8da3436bdcaf8374c5924b76f50db2a012e65c98e8fed875f241fc86a0
C113 | sha | T5\cl992_wayformer_womd_training_package\code\estimate_supplement_03.py | 20e4ca2a4aa3d734b64da99e63f06aa5b241b6da1bb021055bf904ca764b6a86
C114 | sha | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 2e085ba486be7b91678a573c53be97e574bd3e3f2201a0a43346ad9f9a400523
C115 | sha | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06.txt | d7bffb033260fc9b22b6c37a4c88555127c08d52921361f041811044162c53c9
C116 | sha | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | f1b63f39245348f4ff5dbac9c038768732d0f2d2fdb8946f60b3821a03603505
C117 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_02.txt | 1 | three seeds serial hours (\d+\.\d+) | 196 | lower | single
C118 | value | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_02.txt | 2 | three seeds serial hours (\d+\.\d+) | 237 | upper | single
C119 | sha | T5\cl445_gate_spec_v0_2_survey_wayformer_plan\RULINGS_2026-11-21_0008_wayformer_womd_o2_o4.md | e0eae715be6c04c318774fdafc783b5bcae4b465e93cd7230dc099cb7af25e82
C120 | sha | T5\cl446_round34_reading_and_wayformer_rulings\RULINGS_2026-11-21_0030_wayformer_seeds_exposure_noise_build.md | b065cd2c8d33b14d90b4ad6200c4188e3cc458c683ba2e3ab593df12ec7b3ca7
C121 | sha | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | f446b49b179f4d35958c710b2e9441eeac1dd84c918b148bd7762fb251158437
C122 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_DISPOSITION_AND_S08_CERTIFICATE_LAUNCH_20261206.md | 908bd45c34bb48d9f309fba43dedf361a119f6520c760ce2fc07dcc10298ff9b
C123 | sha | T5\cl463_a100_survey\REPORT_CL463.md | 572bc95b83d5c8554758258aab1fcce32fc3aec86aec412b1c039b443cc86107
C124 | sha | T5\cl465_a100_repack\REPORT_CL465.md | 9e5b88fd8e2fbc130bc1e8ef237dad8587261d2c113a9b10070fed22d5402c35
C125 | sha | T5\cl465_a100_repack\REPORT_CL465_SUPPLEMENT_02.md | 95853dcb8d25722c428b6bdbba3b6d01a05907326ded5163969425a48ea0ff50
C126 | sha | T5\cl471_wayformer_training\REPORT_CL471_CL591_LAUNCH_01_20261123.md | 75e42061394f6e3dd3f867d77394d1a1df71c85a6ebe97acdc2eed24905ca2c9
C127 | sha | T5\cl122_wayformer_readiness\WAYFORMER_READINESS.md | 266310f73f71158b04e23667260baad9596aefff73b7d1f46201473fb2f635df
C128 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 56d8d5df4e313294fa397ccb5739de4eea862cd3b8b6efebe71d96f6698d1b82
C129 | sha | T5\cl211_womd_train_repilot\REPORT_CL211.md | 61e3335ce009fc6a9a02007304d628ab421a2396ae4a339fb3a3493ae921d83c
C130 | sha | T5\cl211_womd_train_repilot\PROMPT_CL211_womd_train_repilot.md | 373bde7ef85a1ec5c2abcc7a41dfe7ac4af60c65e2fd9ff6fe8e0d5f441c0b31
C131 | sha | T5\cl807_wayformer_noise_production\REPORT_S06_FINAL_MANIFEST_COMPLETE_20261205.md | ccbcb08803e18c0224b59e9fe9f3447b3e12c528e591922323c6e72e8a093f12
C132 | value | T5\cl122_wayformer_readiness\WAYFORMER_READINESS.md | 40 | H5：(\d+\.\d+) TB | 2.25 | exact | single
C133 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206.md | d1ba5fd7b6811cbfe4b7970324ae0c38fdeb449d74ecaa5925b451772dd75730
C134 | sha | T5\cl992_wayformer_womd_training_package\review\response_gpt62astra\RESPONSE_CL992_GPT62ASTRA.md | 0655f5afdb63faabff3d41ea669b80401880efc522fbf24fce2720e14ab3df59
C135 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_04.txt | regex lzf 879580440434$ | exactly 1
C136 | sha | T5\cl992_wayformer_womd_training_package\code\estimate_supplement_04.py | a581e64b03ddec35dede74980aecacf5584cb293c8dbd115daddd53b677a9a87
C137 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 11 | contains "同种子从第 0 步重来"
C138 | ruling | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 13 | contains "WOMD 以后单独登记，并标明登记时已经知道哪些结果"
C139 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 41 | contains "`TypeError: 'NoneType' object is not iterable`"
C140 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 41 | contains "`IndexError: index 0 is out of bounds for axis 0 with size 0`"
C141 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 29 | contains "1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4"
C142 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 38 | contains "核对 100 个文件名与清单一一对应"
C143 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 39 | contains "`SD.update_summaries` 生成 `object_summary`"
C144 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 22 | contains "场景 pickle 472/472 逐字节相同"
C145 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 73 | contains "完整逐文件清单、校验与删除日志留在 241 的 cl211_logs"
C146 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 8 | contains "调用 48,379 次，与场景数相同"
C147 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 8 | contains "nuPlan 为 705,832 个"
C148 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_03.md | 6 | contains "误用 `data_order_seed = 20261008`"
C150 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 141 | contains "之后才从封存数组计算 12b/C-train 表"
C151 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 143 | contains "每系统 36 列"
C152 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 143 | contains "替身端到端与独立重算凭据"
C153 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 12 | contains "按本配置独立处理 00008 两遍"
C154 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 27 | contains "`pin_memory=True` 在 300 步 checkpoint"
C155 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 52 | contains "评估集转换照 CL196 的做法（不调用 `update_summaries`）"
C156 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md | 7 | contains "评估集（以自车为唯一目标，`only_train_on_ego=True`）不受影响"
C158 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_03.txt | regex bytes/s 63577935$ | exactly 1
C159 | sha | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 2b6b0194814f12a18696693cd648e102a0168c838f65c5fc992e3289b5a353b3
C160 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 13 | contains "用正式训练入口读取全部根"
C161 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 20 | contains "暂停线由 100 GB 降为 70 GB"
C162 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "R：零幅每行全部六模态前 30 帧 xy"
C163 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 8 | contains "不授权删除原件"
C149 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 86 | contains "一颗过门只列该颗数值"
C157 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 93 | contains "全带负时说该策略较差"
C164 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r2.md | 26560c4c5f96ec49659f925914062548bc99ef32f9267dbe4d52b691c26c617a
C165 | sha | T5\cl992_wayformer_womd_training_package\review\recheck_gpt62astra\RESPONSE_CL992_GPT62ASTRA_RECHECK.md | 4ad3f3ab85b2b6248eb587957fb3be33ffa364af850c8bb5146c264755ed55b5
C166 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 3 | contains "负责人同意签字包 r2，同意保留训练目标身份闸。"
C167 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 3 | contains "复核后不再送审，改完过 v6 闸直接交负责人签 S1。"
C168 | sha | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 7dee5816ba8701c6a9df8e8500ca900d4fb4cd03afddb1d43f17f7c29f5f1f6f
C169 | sha | T5\cl211_womd_train_repilot\full_code\config_pilot.py | 24939c96e1746175188f3bd50d6445a4386b224b161a01d8c51421308905a912
C170 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 5ae10875b679445f4ae121f6fc066dce23a3447b4c3cce5ea73c4e72c00c939f
C171 | sha | T5\cl992_wayformer_womd_training_package\DESIGN_WAYFORMER_WOMD_20261206_r2.md | 2619bb9f33a6d32714459705594328f75aae92cbe4f51a90e5d0f531c482bf0d
C172 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 3 | contains "S2 暂缓，等关键路径表"
C173 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 3 | contains "S3 不等复核：现在写缓存构建派发交负责人签字放行，与复核并行"
C174 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 3 | contains "排期由 S2 定，不进登记"
C175 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 30 | contains "a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c"
C176 | line | T5\cl211_womd_train_repilot\full_code\config_pilot.py | 12 | contains "formal-s20261008-v1.json"
C177 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 59 | contains "差异只限 cache_path、train_data_path、max_data_num、starting_frame、exp_name"
C178 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 200 | contains "`max_num_agents` 15→32（K）、`max_num_roads` 256→384（地图容量）、`max_points_per_lane` 20→30（地图容量）、`model_name`"
C179 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 25 | contains "`precision 32-true`，`float32_matmul_precision medium`"
C180 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 26 | contains "`deterministic=False`、`benchmark=True`"
C181 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 6990 | contains "撤销：NDPNet/DenseTNT r2 随推送打时间戳与相应披露"
C182 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 59 | contains "原始配置逐键仅变更 cache_path、exp_name、h5_path_map、output_dir、run_identity、train_roots、write_domain"
C183 | sha | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt | 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4
N01 | nocode | 对执行方的要求或审查方的计划，不是对现有代码行为的断言
N02 | nonvalue | 10% | 本会话建议原文中的训练比例，照录
N03 | nocode | 照 nuPlan 的保留做法写成本登记的要求，不是对代码的断言
N04 | nocode | 说明本包证据的来源性质，不涉及代码
N05 | nonvalue | .40 | MIG 配置名 7g.40gb 中的字样，不是数值
```
