# Wayformer WOMD 训练登记 v1.0（冻结版）

**冻结于 2026-12-08 09:08:28（UTC+08:00，读钟）**，依据负责人签的 S1（`T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_3.txt`）与本会话 12-08 收到的要求（`T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-08_V1_0_FREEZE.txt`）。自下一行“候选稿原文的抬头”之后，本文件与冻结候选稿 `WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_CANDIDATE.md`（填时后 SHA-256 4fd048aead620150e79df31325c52000432694b531a58e45e89a43c8923104ee，提交检查回执 `CLAIMS_WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_CANDIDATE.txt` 为 PASS）第 2 行起逐字节相同。推送提交的时间与摘要记在同目录 `REPORT_CL992_V1_0_PUSH.md`。此后的改动只能以带日期的补充说明追加，原文不改。

候选稿原文的抬头：# Wayformer WOMD 训练登记 v1.0 冻结候选稿（CL992）

Tier 3 - 若写错，三颗 Wayformer WOMD 训练会跑在错的数据、配置、种子或设备上，丢掉相应的 A100 卡时与日程；推送取得的时间戳不能撤回。恢复途径：冻结后发现错误，只能另写带日期的补充说明，必要时重训受影响的种子。
Action: freeze
Kind: registration

候选稿写于 2026-12-08 09:07（提交检查读钟后填入），会话「Wayformer 装批修订审查（6）」，skills 发布 `T5\cl635_skills_release_active`，提交检查 v6 [C01]。冻结件另起抬头记冻结时间，抬头之后与本候选稿第 2 行起逐字节相同；推送提交的时间另记在推送记录里 [N01]。冻结之后的改动只能以带日期的补充说明追加，原文不改 [N01]。

- 依据：负责人签 S1，原话“负责人签 S1（r3，第 9 条那句保留）。” [C201]；签字文本是签字包 r3 [C200] 的第 1.4 节 [C202]；r3 写明签字后由审查方把第 1.4 节写成本冻结件，附 WALK/EVIDENCE，推送取时间戳 [C203]。
- 本会话 12-08 收到的要求原文：“请现在就按 S1 签的 r3 第 1.4 节写 Wayformer WOMD 训练登记 v1.0 冻结件，附 WALK/EVIDENCE，推送取时间戳” [C204]；照录件 [C205]。
- 输入：r3 [C200]；S2 定稿 [C206]；缓存构建 phase A 验收记录 [C207]；phase B 准备记录 02 的审查 [C230]；台账快照 `records\LEDGER_SNAPSHOT_20261208.txt` [C252]；142 上的 Wayformer 训练入口，读的是本机副本 `T5\cl471_wayformer_training\entry`，其 13 个文件与 142 上的摘要相同 [C226]。
- 写出：本候选稿及其回执；冻结件；`T5\cl992_wayformer_womd_prelaunch\` 下的 WALK 与 EVIDENCE；推送记录。本文件不触发执行，不连服务器，不读真值、封存件、评分载荷或策略收益 [N06]。
- 冻结时没有任何 Wayformer 模型在 WOMD 上训练过：台账 12-08 08:36 条记“训练前仍需缓存 B9 接受、S1 冻结与 T1” [C260]，08:39 条记“训练登记 v1.0 冻结件尚未写” [C261]。

## 0 读法

1. 第 1 节照录 r3 第 1.4 节第 1–11 条，一字未改，脚本逐行比对相同 [C208][C209]；方括号里的标记与 r3 同号，所指证据见文末同号的 claims 行。
2. 第 2 节是缓存构建 phase A 验收第 4 节要本冻结件带上的更正 [C207]；第 1 节与第 2 节不一致处以第 2 节为准，这些更正不改变缓存的内容 [C216]。
3. 第 3–6 节是本冻结件新增的执行规定、未登记次要指标、登记时间与届时已知的结果、排卡与开训前提；它们补充第 1 节，不放宽第 1 节的任何一条 [N01]。

## 1 训练范围（照录 r3 第 1.4 节，签字文本）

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

## 2 缓存构建验收带来的更正（不改缓存内容）

- 第 1 节第 3 条第 2 项“与 CL211 留在 241 的逐文件清单相符”：改为验收 S2 的替代，即 `p2agg` 核对，加 phase B 第 2 步在 241 写出的 `converted_v2` 逐文件 SHA-256 清单，P4 以它作 241 端清单 [C210][C211]。
- 第 1 节第 3 条第 3 项“独立重转分片 00008 一次，须与 `converted_v2` 中的 00008 逐字节相同”：改为验收 S5 接受的 P3 规则 [C212]。场景 pickle 逐字节相同 [C213]；转换把输出的绝对路径写进 `raw_identity.jsonl` 的每一行 [C229]，这类字段按 P3 规则比较 [C212]。
- 第 1 节第 5 条第 3 项“与 CL211 写 `cache_v2` 时解析出的写出配置逐键比较”：比较的键集改为验收 S6 所定，即沿写出路径（绑定的数据集类与 E 写出器）读取的全部配置键，由脚本从绑定代码导出并附摘要 [C214][C215]。允许的差异仍照第 1 节第 5 条 [N01]。
- 第 1 节第 4 条的两类异常，AutoBot 一侧的参照：冻结版 AutoBot 登记第 41 行的“4/472 跳过（TypeError 3、IndexError 1）”出自 CL206 单分片试跑 [C218]，是在 `tracks_to_predict` 分支下测得的，已由该登记补充 01 宣布作废 [C219]。在冻结 `trajectory_filter` 分支下的参照取 CL211：分片 00008 写了两次，各 472 个场景 [C220]，跳过 IndexError 1、TypeError 0 [C228]；100 个分片共跳过 69 个场景，IndexError 51、TypeError 18 [C221]。这些数作参照，Wayformer 的计数照实测报 [C217]。
- 第 1 节第 7 条及 r3 第 1.2 节的 OneCycleLR 停报条件：绑定的 `wayformer.py` 以 `steps_per_epoch=1, epochs=150` 建 OneCycleLR [C223]，入口固定 150 个 epoch [C224]；调度的 150 步就是 150 个 epoch，不是 nuPlan 的步数，这一停报条件不触发 [C222]。这一结论以 142 上的入口文件摘要与配置所记相同为条件 [C225]，phase B 已在 142 核得 13 个文件三方相同 [C226][C227]。

## 3 开训前的数据读验（入口 segment 流程，每颗一次）

1. 每颗正式开训前，用同一正式入口以 `--mode segment --stop-after data` 跑一次数据读验，读第 1 节第 6 条读验通过的同一份有序 lzf 根清单，对照同一份冻结根记录 [C230]。入口只在 segment 流程接受 `--stop-after` [C231]，正式分支跑 train 与 resume 两种流程 [C237]，所以这次读验不用正式配置本身跑 [N01]。
2. 读验经入口的读取绑定核对 [C232]：冻结根记录逐根的验收状态须为 COMMITTED 或 ACCEPTED [C233][C234]，验收依据、H5 字节与 `file_list.pkl` 须与绑定的 SHA 相同 [C242][C243][C244]。冻结根记录在缓存 P9 交付并经审查方接受后写出，写出方与格式在训练派发里定，审查方核后按 SHA 写进开训前绑定表 [N01]。
3. 读验配置相对该颗正式配置的差异逐键列入开训前绑定表，由开训前闸核 [N01]。数据身份相关的键（`train_roots`、冻结根记录、`seed`、`data_order_seed`、`cache_path`、`h5_path_map`、`max_data_num`、`starting_frame`）不得不同 [N01]。入口要的 `segment` 与 `coverage_declared` 两值仍是待定字段，用于 segment 模式 [C238][C239]；它们在绑定表里定，管这次读验，不改正式运行的任何输入 [N01]。读验的输出目录与运行身份另起，不与正式运行共用 [N01]。
4. 读验在写入 `run_start` 之后、训练之前停下 [C235][C236]，不训练，不写 checkpoint [N01]。`run_start` 里的 `manifest_sha256` 按数据集顺序逐行序列化根身份、H5 文件名与记录键 [C240][C241]。正式运行写出 `run_start` 后，执行方只读核它的 `manifest_sha256` 与该颗读验的相同；不同即停报，查明原因前不续 [N01]。
5. 读验被入口拒绝（读取绑定、配置或环境）就不开该颗的正式运行，停报 [N01]。读验不训练，不算第 1 节第 10 条意义上的一次训练；原因查明、修正经审查方核后可重跑读验 [N01]。

## 4 未登记的次要指标（描述性）

负责人一方 12-08 的要求原文：“冻结件里加一条：minADE6 与 FDE（Top-1 FDE、minFDE6，3.0 s）作为未登记的次要指标、描述性报告，不进任何确认性读法” [C250][N07]；所指的是负责人 12-07 12:40 同意的事项 [C253]，台账记为“次要指标写进三份未冻结文本” [C251]。

- 指标：minADE6、Top-1 FDE 与 minFDE6，时点 3.0 s [C250][N07]。
- 地位：未登记的次要指标，作描述性报告；不进任何确认性读法 [C250]，不作任何门、停止规则、选择或通过条件 [N01]。
- 本条不改变训练的任何输入、配置、种子、停止规则或开训前提 [N01]。计算所用的帧序号、代码、读取时机与报告格式在相应的读取或分析文本里写定，本登记不定 [N01]。

## 5 登记时间与届时已知的结果

按 r3 第 1.3 节，依 11-21 00:49 裁定第 3 条“标明登记时已经知道哪些结果” [C138]，本节注明实际登记时间与届时已知的结果，引用带时间的台账条目，不倒签 [C262]。

- 登记时间：冻结件抬头所记的冻结时间与推送提交的时间，后者记在推送记录里 [N01]。
- AutoBot WOMD：登记读数已于 12-06 12:58 打开 [C263]。
- Wayformer nuPlan 06：登记打分已完成 [C102]；按 CL1001 派单，06 的正式输出在 Δ_WF 锁定前不打开 [C264]。
- Wayformer nuPlan 07、08：台账 12-07 23:30 条记两颗待签 F3 节，打分节在 F3 回执通过之后 [C265]。
- Wayformer WOMD：没有训练过 [C260]，因而没有任何 Wayformer 在 WOMD 上的预测或读数 [N01]。缓存构建第 3–5 步已交付并经核对 [C267]；第 6 步 12-08 起以 N=4 续做，第 7、8 步与 P9 随后 [C268]。
- 审查方本会话没有打开 Wayformer nuPlan 任何一颗的正式打分输出，也没有打开任何真值、封存件、评分载荷或策略收益 [N06]。

## 6 排卡与开训前提

1. 排卡照 S2 定稿第 1 节第 1–7 条 [C206][C270]，由训练派发写入；第 1 节第 9 条的设备规定不因此放宽 [N01]。负责人一方 12-08 的消息原文“WOMD 06 开在 GPU1 上；负责人今天又确认了一次”，所确认的是 S2 乙案 [C271]；这与 12-06 签的定稿一致，不形成新裁定 [C272]。
2. GPU1：MTR nuPlan 06（a0002）的结束记录写明 `completed_epochs` 40 [C273]，CL462 的只读核对结果 PASS [C274]。按 S2 定稿第 1 节第 4 条，WOMD 06 开在两份设备中先空出的那份上 [C275]。开训前执行方核 GPU1 的归属与独占，不以旧快照放行 [C276][C277]。
3. 开训前提：本冻结件与开训前绑定表就绪，缓存获审查方接受，训练派发过开训前闸 [C278]；负责人一方原话“冻结件和缓存都齐了才能开训” [C279]。第 1 节第 6 条最后一项（正式入口读取全部 100 个 lzf 根）与第 3 节的数据读验都在开训前做 [N01]。

## 7 送审

本冻结件与 WALK/EVIDENCE 不另送跨家族审查。签字包已做过一次跨家族终审 [C134] 与一次收口复核 [C165]，负责人原话“复核后不再送审，改完过 v6 闸直接交负责人签 S1。” [C167]；12-08 的要求是现在写冻结件并推送取时间戳 [C204]。第 2 节的更正出自审查方的验收记录 [C207]，第 3 节出自审查方的准备记录 02 审查 [C230]。

## 8 冻结之后的文件

- 开训前绑定表（第 1 节第 7 条）：缓存 P9 交付后写，作为带日期的补充附在本冻结件之后，不改本文件 [N01]。
- 冻结根记录：P9 接受后写，按 SHA 进绑定表（第 3 节第 2 项）[N01]。
- 训练派发：写入第 6 节的排卡规则与 GPU1 的归属、独占核对 [C277]；派发前过开训前闸，开训用的 WALK/EVIDENCE 另出 [N01]。
- 本冻结件附的 WALK [C280] 与 EVIDENCE [C281] 在 `T5\cl992_wayformer_womd_prelaunch\`，列出开训前尚缺的各行；结论是本文本可冻结，开训不放行 [N01]。

```claims
C01 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C08 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "评估分片不离开 241"
C13 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 12 | contains "改为 32 总槽、Wayformer 原生缓存和地图"
C14 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 13 | contains "样本和更新相对 nuPlan 的比值"
C18 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 141 | contains "①每颗训练 ego 原生误差／位移逐记录数组私封"
C19 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "三颗共 30 套"
C20 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 143 | contains "每颗只读一次"
C23 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 38 | contains "`TRAIN_SHARDS_v1.txt` 的 100 个分片"
C24 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 40 | contains "`starting_frame = 0`，历史 21 帧、未来 60 帧"
C25 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 41 | contains "只接受两类已知异常"
C28 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 52 | contains "任何评估窗口的未来真值在三颗种子全部训练结束前不读"
C30 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 56 | contains "（100 个 epoch；单卡；批大小 128"
C33 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md | 11 | contains "`PYTHONHASHSEED=0`"
C35 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 8 | contains "训练样本 **486,484** 个"
C36 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 9 | contains "每个 epoch 3,801 步（nuPlan 5,515 步）"
C38 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 10 | contains "9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c"
C40 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_03.md | 5 | contains "三者都等于该颗登记种子"
C41 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 7 | contains "150 epoch、末轮、原生 AdamW 与 OneCycleLR 已登记"
C42 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 18 | contains "训练主机为 142"
C43 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 25 | contains "**精度：fp32**"
C44 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 26 | contains "**关闭严格确定性**"
C45 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 27 | contains "**batch 128，workers 8**"
C46 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 28 | contains "原文件保留在 142 与 243 直到三颗训练结束"
C48 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 29 | contains "同种子从第 0 步重来"
C49 | line | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 5 | contains "6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe"
C50 | line | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 6 | contains "0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c"
C51 | line | T5\cl471_wayformer_training\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 7 | contains "c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b"
C52 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 12 | contains "converted_v2 共 33,920,809,078 B"
C53 | line | T5\cl211_womd_train_repilot\PROMPT_CL211_womd_train_repilot.md | 26 | contains "`/mnt/evo/thsxw/womd_train/cache_v2/` 与 `converted_v2/`"
C102 | line | T5\cl858_handoff_wayformer_review_4\wayformer_posttraining\HANDOFF_WAYFORMER_REVIEW_6_20261206.md | 11 | contains "Access 69 completed the separate registered score"
C134 | sha | T5\cl992_wayformer_womd_training_package\review\response_gpt62astra\RESPONSE_CL992_GPT62ASTRA.md | 0655f5afdb63faabff3d41ea669b80401880efc522fbf24fce2720e14ab3df59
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
C153 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 12 | contains "按本配置独立处理 00008 两遍"
C154 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 27 | contains "`pin_memory=True` 在 300 步 checkpoint"
C160 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 13 | contains "用正式训练入口读取全部根"
C165 | sha | T5\cl992_wayformer_womd_training_package\review\recheck_gpt62astra\RESPONSE_CL992_GPT62ASTRA_RECHECK.md | 4ad3f3ab85b2b6248eb587957fb3be33ffa364af850c8bb5146c264755ed55b5
C167 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 3 | contains "复核后不再送审，改完过 v6 闸直接交负责人签 S1。"
C175 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 30 | contains "a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c"
C176 | line | T5\cl211_womd_train_repilot\full_code\config_pilot.py | 12 | contains "formal-s20261008-v1.json"
C177 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 59 | contains "差异只限 cache_path、train_data_path、max_data_num、starting_frame、exp_name"
C178 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 200 | contains "`max_num_agents` 15→32（K）、`max_num_roads` 256→384（地图容量）、`max_points_per_lane` 20→30（地图容量）、`model_name`"
C179 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 25 | contains "`precision 32-true`，`float32_matmul_precision medium`"
C180 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 26 | contains "`deterministic=False`、`benchmark=True`"
C182 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 59 | contains "原始配置逐键仅变更 cache_path、exp_name、h5_path_map、output_dir、run_identity、train_roots、write_domain"
C183 | sha | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt | 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4
C200 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 1ade79da6afde119f66dad306c8e112977e8009f6744ff08813df966c4714d69
C201 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_3.txt | 3 | contains "负责人签 S1（r3，第 9 条那句保留）。"
C202 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 70 | contains "### 1.4 训练范围文本（签字后冻结为 Wayformer WOMD 训练登记 v1.0）"
C203 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 14 | contains "审查方把第 1.4 节写成 Wayformer WOMD 训练登记 v1.0 冻结件，附 WALK/EVIDENCE，推送取时间戳"
C204 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-08_V1_0_FREEZE.txt | 4 | contains "请现在就按 S1 签的 r3 第 1.4 节写 Wayformer WOMD 训练登记 v1.0 冻结件，附 WALK/EVIDENCE，推送取时间戳"
C205 | sha | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-08_V1_0_FREEZE.txt | 64e146cffc4ab0b51794ea4488cb2175979d1ac1703e05527ebeb394d93a7ae2
C206 | sha | T5\cl992_wayformer_womd_training_package\S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md | 2479fc899a7a381f9a5c05dc2d7612571c7afbccce33b7c6b6b3c9c5c8fe644f
C207 | sha | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 7ff9cd058af6d85c6942531fda8afa6b94007ada7b4cfbe59df3db56054cc8dd
C208 | output | T5\cl992_wayformer_womd_training_package\records\CANDIDATE_V1_0_SECTION1_COMPARE.txt | regex ^EQUAL 26 lines$ | exactly 1
C209 | sha | T5\cl992_wayformer_womd_training_package\code\compare_freeze_section.py | 08ff3bd91a069e841eab4179680b2cceaa90ac4bc20b883cabddafa94b87b316
C210 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 56 | contains "Item 3's per-file manifest becomes the S2 substitute plus the new manifest"
C211 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 32 | contains "Phase B step 2 writes a per-file SHA-256 manifest of `converted_v2` on 241 under `cl992_s3`, and P4 uses it as the 241-side list"
C212 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 57 | contains "Item 3's byte identity of the 00008 reconversion becomes the S5 rule"
C213 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 38 | contains "Scene pickles are compared byte for byte"
C214 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 58 | contains "Item 5's key-by-key comparison with CL211's resolved config becomes the S6 key set"
C215 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 40 | contains "The compared key set is every configuration key read along the writer path (the bound dataset classes and the E writer), derived by a script from the bound code and delivered with its digest"
C216 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 55 | contains "none of which changes what the cache contains"
C217 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 53 | contains "The freeze cites the CL211 values as the AutoBot reference and says the CL206 figure is void."
C218 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 41 | contains "单分片实测：4/472 跳过（TypeError 3、IndexError 1）"
C219 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md | 16 | contains "是在 `tracks_to_predict` 分支下测得的，**全部作废**"
C220 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 20 | contains "两次各 472 场景"
C221 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 7 | contains "原生预处理跳过 69 个场景（0.14%）：`find_true_segments` 空掩码 IndexError 51，`get_kalman_difficulty` TypeError 18"
C222 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 54 | contains "the stop of r3 section 1.4 item 7 does not apply"
C223 | line | T5\cl471_wayformer_training\remote\ssh142_log\2166_10.2.15.142\stdout.txt | 55 | contains "OneCycleLR(optimizer, max_lr=0.0002, steps_per_epoch=1, epochs=150,"
C224 | line | T5\cl471_wayformer_training\entry\entry_config.py | 30 | contains "FIXED_MAX_EPOCHS = 150"
C225 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 54 | contains "This holds once phase B confirms on 142 that the entry files have these digests"
C226 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COMPARE_ENTRY_142.json | regex .equal.: true | exactly 13
C227 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_01.md | 16 | contains "13 of 13 equal on the three sides"
C228 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 20 | contains "已知 IndexError 空地图异常 1，已知 kalman TypeError 0"
C229 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 38 | contains "The conversion writes the absolute output path into each `raw_identity.jsonl` row"
C230 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_02.md | 77 | contains "The v1.0 training launch is to include the entry's own `--mode segment --stop-after data` run against the frozen manifest and root record before training starts."
C231 | line | T5\cl471_wayformer_training\entry\train_entry.py | 974 | contains "--stop-after is only for the segment flow"
C232 | line | T5\cl471_wayformer_training\entry\train_entry.py | 591 | contains "problems = entry_samples.check_read_binding(dataset, values['train_roots'], frozen_roots, sha256_file)"
C233 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 109 | contains "if acceptance.get('state') not in ACCEPTED_ROOT_STATES:"
C234 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 15 | contains "ACCEPTED_ROOT_STATES = ('COMMITTED', 'ACCEPTED')"
C235 | line | T5\cl471_wayformer_training\entry\train_entry.py | 828 | contains "'manifest_sha256': binding['manifest_sha256']})"
C236 | line | T5\cl471_wayformer_training\entry\train_entry.py | 830 | contains "if args.stop_after == 'data':"
C237 | line | T5\cl471_wayformer_training\entry\entry_config.py | 36 | contains "FORMAL_FLOWS = ('train', 'resume')"
C238 | line | T5\cl471_wayformer_training\entry\entry_config.py | 325 | contains "'segment': (PENDING, '待裁定：固定短段的 epoch 数与样本集合（只 segment 模式）'"
C239 | line | T5\cl471_wayformer_training\entry\entry_config.py | 327 | contains "'coverage_declared': (PENDING, '待裁定：验收段预先列明的覆盖项"
C240 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 27 | contains "one canonical JSON object per line, UTF-8, LF, in dataset index order"
C241 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 14 | contains "ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')"
C242 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 113 | contains "acceptance basis does not match its bound SHA"
C243 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 121 | contains "differ from the frozen SHA"
C244 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 124 | contains "file_list.pkl differs from the frozen SHA"
C250 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-08_V1_0_FREEZE.txt | 4 | contains "冻结件里加一条：minADE6 与 FDE（Top-1 FDE、minFDE6，3.0 s）作为未登记的次要指标、描述性报告，不进任何确认性读法"
C251 | ruling | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261208.txt | 7819 | contains "「次要指标写进三份未冻结文本」"
C252 | sha | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261208.txt | 4b6697656b3dfc389052793ae3493ba6912337463c00b247312b7671192741f6
C253 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-08_V1_0_FREEZE.txt | 4 | contains "负责人 12-07 12:40 同意的"
C260 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261208.txt | 8130 | contains "训练前仍需缓存 B9 接受、S1 冻结与 T1"
C261 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261208.txt | 8138 | contains "训练登记 v1.0 冻结件尚未写"
C262 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 64 | contains "第 1.4 节冻结件内注明实际登记时间及届时已知的结果，引用相应带时间的台账条目"
C263 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261208.txt | 6999 | contains "2026-12-06 12:58 科研（3）：AutoBot WOMD 登记读数已打开"
C264 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261208.txt | 8099 | contains "执行方指出派单规定锁定前不打开 06 正式输出"
C265 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261208.txt | 8089 | contains "待负责人签两颗的 F3 节，打分节在 F3 回执通过后"
C267 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261208.txt | 8064 | contains "REPORT_CL992_S3_PHASE_B_STEPS_3_5.md 81e3cbbf"
C268 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261208.txt | 8129 | contains "缓存第 6 步即刻以 N=4 续做"
C270 | line | T5\cl992_wayformer_womd_training_package\S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md | 16 | contains "## 1 排卡规则（进入 WOMD 训练派发）"
C271 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-08_V1_0_FREEZE.txt | 3 | contains "WOMD 06 开在 GPU1 上；负责人今天又确认了一次"
C272 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261208.txt | 8137 | contains "今天的“S2乙案”与 12-06 裁定一致，不形成新裁定"
C273 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_MTR_END_CHECK_RAW.txt | regex completed_epochs.: 40, | exactly 1
C274 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_MTR_END_CHECK_RAW.txt | regex ^CL807_S08_MTR_END_CHECK .*protected_pid.: 632320, .result.: .PASS | exactly 1
C275 | line | T5\cl992_wayformer_womd_training_package\S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md | 21 | contains "两份设备中先空出的开 06"
C276 | line | T5\cl992_wayformer_womd_training_package\S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md | 23 | contains "执行方核该设备的归属、MIG 实例与独占"
C277 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-08_V1_0_FREEZE.txt | 5 | contains "派发要求执行方开训前核 GPU1 的归属与独占"
C278 | line | T5\cl992_wayformer_womd_training_package\S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md | 23 | contains "训练登记 v1.0 冻结件与开训前绑定表已就绪，缓存获审查方接受，训练派发过开训前闸"
C279 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-08_V1_0_FREEZE.txt | 5 | contains "冻结件和缓存都齐了才能开训"
C280 | sha | T5\cl992_wayformer_womd_prelaunch\WALK_CL992_WOMD_TRAINING_20261208.md | d459b67d3255b2270675aaf65335bfbe7b0f44a94181026facc0130134150712
C281 | sha | T5\cl992_wayformer_womd_prelaunch\EVIDENCE_CL992_WOMD_TRAINING_20261208.md | 452a6e67a1753a3722d189b2f4b510c0e80269f4a06a410dd94085ce24c99841
N01 | nocode | 对执行方的要求或审查方的计划，不是对现有代码行为的断言
N03 | nocode | 照 nuPlan 的保留做法写成本登记的要求，不是对代码的断言
N05 | nonvalue | .40 | MIG 配置名 7g.40gb 中的字样，不是数值
N06 | nocode | 审查方对本会话自身读取与写出范围的陈述，依据本会话的工具记录，不是对代码的断言
N07 | nonvalue | 3.0 | 负责人一方原话中的指标时点 3.0 s，照录，不是本文算出的数
```
