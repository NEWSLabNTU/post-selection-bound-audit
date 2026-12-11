# Wayformer WOMD 训练签字包：训练合同、缓存构建、GPU 排期、训练后步骤

Tier 3 - 若写错，签字后冻结的训练登记会让三颗 A100 训练跑在错的数据、配置或种子上，丢掉约 196 [C117] 到 237 [C118] 个 A100 小时及相应日程；恢复途径：签字与冻结之前本文件不触发任何执行；冻结之后发现错误，只能另写勘误并重训受影响的种子。
Action: none
Kind: registration

写于 2026-12-06 13:55，会话「Wayformer 装批修订审查（6）」，skills 发布 `T5\cl635_skills_release_active`，提交检查 v6 [C01]。
本会话收到的要求原文：“请一次交齐，交负责人签字，签字前不开训” [C02]；“签字前做一次跨家族终审，不反复。” [C04]

- 输入：交接件 `T5\cl858_handoff_wayformer_review_4\wayformer_posttraining\HANDOFF_WAYFORMER_REVIEW_6_20261206.md` [C10]；WOMD 模块 v0.4 草稿 [C11]；WOMD 训练登记 v1.0 冻结版与补充 01–03 [C22][C32][C34][C39]；Wayformer nuPlan 训练设置裁定记录 [C116]；台账快照 `records\LEDGER_SNAPSHOT_20261206.txt` [C114]；本会话消息照录 `records\OWNER_MESSAGE_2026-12-06.txt` [C115]；执行方存在本机的 142 读数（第 6 节）。
- 写出：本文件；同目录 `code\` 下的估算脚本与 `records\` 下的输出 [C109][C110][C111][C112][C113]；设计页 `DESIGN_WAYFORMER_WOMD_20261206.md`（封存概率只给摘要）；跨家族终审记录。
- 下游：签字后，审查方把第 1.4 节写成 Wayformer WOMD 训练登记 v1.0 冻结件，附 WALK/EVIDENCE，推送取时间戳，再写缓存构建与训练派发；执行方只按派发做。
- 开销：本文件不触发执行，不连服务器，不读真值、封存件、评分载荷或策略收益。签字后的开销见第 2–4 节。

## 0 结论与签字项

1. 训练合同：第 1 项建议的三项（同一组 100 个训练分片、三颗同号种子、Wayformer nuPlan 正式训练设置不变）审查方都接受，理由见第 1.1 节。必须改的 10 项列在第 1.2 节，都是“数据从 nuPlan 换成 WOMD”带来的：数据根、`max_data_num`、`starting_frame`、转换、缓存格式、运行身份、冻结清单、CUDA 设备、读盘位置、缓存时序。模型、优化器、学习率计划、精度、批大小、轮数都不改 [N01]。
2. 缓存：在 142 建。241 上 AutoBot 已有的转换场景 `converted_v2` 经本机中转到 142，在 142 用 Wayformer nuPlan 正式训练所绑的 UniTraj 代码写 Wayformer 原生 32 槽缓存，再 lzf 无损重新打包 [N01]。评估分片一律不动，照 11-29 原话“评估分片不离开 241” [C08]。
3. GPU：训练只能在 142。三颗不能同时跑：142 只有两份 40 GB 级显存，一颗约占 33,028 MiB [C71]；241 两张卡都有人用 [C68][C69]。与 08 证书冲突（证书占 MIG，完成时间估不了）；与 MTR WOMD 的训练不冲突，但训练后第 4 节第 5、6 步要用 241 的卡，与 MTR WOMD 冲突。
4. 训练后：9 步，见第 4 节；训练本身按排卡甲为开始后 196.5 [C77] 到 236.1 [C79] 小时，出登记读数的日期估不了。

签字项（请负责人签）：

- **S1** 第 1 节训练合同：第 1.3 节的模块行替换文本与第 1.4 节的训练范围文本，含第 1.2 节第 10 项的缓存时序偏离。
- **S2** 第 3.4 节排卡：甲（审查方建议）或乙。
- **S3**（可选）第 2 节缓存构建可先于 S1 单独签：签了就先派缓存构建，与合同冻结并行；缓存构建不是训练，不碰评估分片。

## 1 训练合同

### 1.1 三项建议

本会话的建议原文：“建议用 AutoBot WOMD 同一组 100 个训练分片（10%）、种子 20261006/07/08、Wayformer nuPlan 正式训练设置不变” [C03][N02]。

- 训练总体：同一组 100 个分片，即 `TRAIN_SHARDS_v1.txt`，按冻结版第 38 行的哈希规则取得 [C23]。模块第 11 行已写“Wayformer 若同规模用同一规则、同一组，不按结果另抽” [C12]，本建议正落在这一条。理由：两个架构在 WOMD 上的训练数据与评估集合完全相同，跨模型比较不混入数据差异；模块第 169 行的“固定原评估 20 分片”也不变 [C21]。
- 种子：20261006、20261007、20261008，按此顺序；`seed`、`PYTHONHASHSEED`、`data_order_seed` 三者同号 [C40]，与 AutoBot WOMD 和 Wayformer nuPlan 相同。理由：跨种子分析可做，两数据集同号对照可做。
- 设置：逐键继承 Wayformer nuPlan 三颗正式配置（三份配置的 SHA 见执行方 142 记录 [C49][C50][C51]），不继承 AutoBot WOMD 的 100 个 epoch 运行合同，模块第 14 行要求在这两者之间作选择 [C15]。理由：Wayformer 在两个数据集上用同一训练配方，数据集之外没有别的变动；这套配方已在 nuPlan 上训完三颗 [C41]。

### 1.2 必须改的（改什么、为什么）

| # | 项 | nuPlan 正式设置 | WOMD 改为 | 为什么 |
|---|---|---|---|---|
| 1 | 训练数据根 | 20 批 nuPlan lzf H5 | 100 个 WOMD 根，每分片一个，按分片序号升序 [C26] | 数据集换了；根顺序沿用 WOMD 登记 |
| 2 | `max_data_num` | 各批原值 | 各根取值不小于该根样本数 | WOMD 登记“允许的差异（仅限）”之一 [C27] |
| 3 | `starting_frame` 与窗口 | nuPlan 设置 | 每根一个 0；历史 21 帧、未来 60 帧、interval 1 [C24] | 每场景一个窗口，与 AutoBot WOMD 相同；模块第 12 行同数 [C13] |
| 4 | 转换 | nuPlan 场景 | 复用 AutoBot 的 `converted_v2`：去掉 `tracks_to_predict`，转换与写出进程启动前设 `PYTHONHASHSEED=0` [C33] | 目标按冻结 `trajectory_filter` 取；哈希种子固定为的是目标顺序与序列化可复现，与训练种子无关 [N01] |
| 5 | 缓存格式 | Wayformer 原生 32 总槽缓存与地图 | 同一 UniTraj 树与 `wayformer.yaml`、`config.yaml` 写 WOMD 的 Wayformer 原生缓存 | AutoBot 的 `cache_v2` 是 AutoBot 格式（`max_num_agents = 15`）[C29]，Wayformer 不能直接读；模块第 12 行同此 [C13] |
| 6 | 运行身份与输出目录 | `formal-s<种子>-v1` | 新运行名（建议 `womd-formal-s<种子>-v1`）与新目录 | 与 nuPlan 产物分开 |
| 7 | 冻结清单 | nuPlan 20 批清单 | 100 根清单、样本身份清单与 SHA、逐根记录数 | WOMD 登记要求身份清单写出取 SHA [C26] |
| 8 | CUDA 设备 | 06 在 GPU 1、07 在 MIG，08 在先空出的卡 [C47] | 按第 3.4 节排卡 | 卡况不同；两份显存同为 A100 40 GB 级，nuPlan 三颗也在这两份上 |
| 9 | 读盘位置 | 142 本地 lzf | 142 本地 lzf，盘位由执行方第 1 步按 df 定 | 照 nuPlan；142 与 241 不通 [C57] |
| 10 | 缓存时序 | 冻结协议 §2.6 规定两模型训练缓存不得默认同时长期保留，按“构建→训练→dev 研究→批准删除→再构建下一模型”走 [C105] | AutoBot 的 WOMD `cache_v2` 不删，Wayformer 的 WOMD 缓存在 142 另建，两者并存 | 与 11-21 nuPlan 上已批准的提前建数据同类：只改缓存的时序，不改采样 [C104]；不删除任何文件 |

不改但须写明的后果：

- 每轮步数：若记录数与 AutoBot 相同，每轮 3,801 步，nuPlan 为 5,515 步 [C36]；轮数同为 150 时，总更新数约为 nuPlan 的 68.9% [C37]。模块第 13 行要求报告样本和更新相对 nuPlan 的比值 [C14]，照报，不为补齐更新数改轮数。
- 轮数与确定性和 AutoBot WOMD 不同：AutoBot 跑 100 个 epoch、严格确定 [C30]；Wayformer 照 nuPlan 跑 150 个 epoch、关闭严格确定性 [C41][C44]。这是“各用本架构正式配方”的后果，论文照写。
- 冻结协议 §2.6 的 2.25 TB 上限是 nuPlan 时期为 243 `/mnt/disk1` 定的 [C106][C132]；WOMD 训练登记没有引用它，WOMD 的存放由该登记自己规定 [C26]。本包按 WOMD 登记处理：142 上记独立的空间账，下限由执行方第 1 步按正在运行作业的预留定 [N01]。

### 1.3 模块行替换文本（签字后进入模块下一版）

- 第 5 行（实施记录）[C16]：改为“无条件实施。”依据是 12-06 原话“要在5个模型2个数据集上实现” [C05]。
- 同一行的“晚签时披露届时已见信息”删去，依据是 12-06 原话“论文不需要写这些，也没人这么做” [C06]；签字时已见的信息台账已有条目（Wayformer nuPlan 06 的登记打分已完成 [C102]，AutoBot WOMD 登记读数已打开 [C99]），不另写披露。
- 第 11 行（训练总体与比例）[C12]：改为“同。官方 training 中按冻结版第 38 行规则取哈希最小的 100 个分片（10%）[C31]，即 AutoBot 所用 `TRAIN_SHARDS_v1.txt` 同一组，不另抽；转换场景复用 241 上 AutoBot 的 `converted_v2`，先核对分片 00008 独立重转逐字节相同。” [C23]
- 第 12 行（训练目标与缓存）[C13]：保持“改”，句末加“转换场景复用 `converted_v2`；缓存在 142 用 Wayformer nuPlan 正式训练所绑 UniTraj 树写出；逐根记录数须等于 AutoBot `cache_v2` 同根记录数，不等即停。” [N01]
- 第 13 行（训练量与更新数）[C14]：原文不变。
- 第 14 行（训练种子及配置）[C15]：改为“改（继承 Wayformer nuPlan 正式配置）。种子 20261006、20261007、20261008 按此顺序，seed、PYTHONHASHSEED、data_order_seed 同号；配置逐键继承 Wayformer nuPlan 三份正式配置，只改训练登记列明的各项；不继承 AutoBot 100 epoch／批 128 的运行合同。开训前逐键核差异，列明以外有差异即停。OOM 即停，不缩批；中断按 nuPlan 现行规则同种子从第 0 步重来；其他失败停报，重跑另裁；三颗全部跑完，不按结果挑种子或 checkpoint。” [C48][N01]

### 1.4 训练范围文本（签字后冻结为 Wayformer WOMD 训练登记 v1.0）

1. 范围：Wayformer 在 WOMD 上的正式训练，三颗种子。本登记只管训练；分析、预测与读取顺序由模块 v0.4 的科学冻结另签，顺序见模块第 141–143 行的①至⑤ [C18][C19][C20]。
2. 训练总体：100 个训练分片，即 `TRAIN_SHARDS_v1.txt`，规则同冻结版第 38 行 [C23]。训练分片的未来帧属训练数据。评估分片留在 241，本登记的任何步骤都不读 [C08][C28]。
3. 转换：复用 241 `/mnt/evo/thsxw/womd_train/converted_v2/` [C53]，共 33,920,809,078 B [C52]。使用前在 241 用原转换环境 `env_stage0_py39_plan2`、`PYTHONHASHSEED=0`、去掉 `tracks_to_predict`，独立重转分片 00008 一次，须与 `converted_v2` 中的 00008 逐字节相同 [C33][N01]。
4. 样本：每场景一个窗口，`starting_frame = 0`，历史 21 帧、未来 60 帧、interval 1；窗口内所有通过冻结 `trajectory_filter` 的对象各作一个目标 [C24]。原生预处理只跳过两类已知异常，即 `common_utils.py:349` 的 TypeError 与 `common_utils.py:197` 的 IndexError，逐类计数，其他异常即停 [C25]。
5. 缓存与写出：Wayformer 原生格式（32 总槽与地图），每根 `0.h5` 加 `file_list.pkl`；用 Wayformer nuPlan 正式训练所绑的 UniTraj 树与 `wayformer.yaml`、`config.yaml`，只改数据路径相关键 [C13][N01]。转换与写出进程启动前设 `PYTHONHASHSEED=0`。分片 00008 在 142 独立写两遍，`0.h5` 逐字节相同，`file_list.pkl` 统一路径前缀后逐字节相同，全量中的 00008 与独立件相同 [C13]。随后 lzf 无损重新打包，逐根逐元素零差异；原始缓存保留到三颗训练结束，照 nuPlan [C46][N03]。
6. 计数：训练入口自己读全部 100 根，总记录数等于逐根之和；逐根记录数等于 AutoBot `cache_v2` 同根记录数，`cache_v2` 合计 486,484 [C35]；样本身份清单写出取 SHA，并与 `cache_v2` 身份清单（摘要前缀 9ca2b31f）逐根比较键集合 [C38]。任一不等即停并报告，不改规则重建。另报原始与保留场景数、目标数、每轮步数、实际更新数，以及样本与更新相对 nuPlan 的比值 [C14][N01]。
7. 配置：逐键继承三颗 nuPlan 正式配置 [C49][C50][C51]：精度 fp32 [C43]、关闭严格确定性 [C44]、batch 128 与 workers 8 [C45]、150 个 epoch、取末轮、原生 AdamW 与 OneCycleLR [C41]，其余照配置。允许的差异只限第 1.2 节十项中落在配置里的各项（数据根、`max_data_num`、`starting_frame`、运行身份与目录、CUDA 设备）。开训前逐键列出差异交审查方；其他差异即停 [N01]。
8. 种子：20261006、20261007、20261008，按此顺序开训；`seed`、`PYTHONHASHSEED`、`data_order_seed` 同号 [C40]。三颗全部跑完，不设日期截止。
9. 硬件与运行：142 的两份 A100 40 GB 级显存（GPU0 的 MIG 7g.40gb 实例、GPU1 整卡）[N05]，一份一颗，不与其他作业同卡；脱离会话运行，每轮写 lineage 与 checkpoint；checkpoint 归档位置由派发定。
10. 失败：OOM 即停，不缩批；中断按 nuPlan 现行规则同种子从第 0 步重来 [C48]；其他失败停报，重跑另裁；不训练其他配置、不调参数，不按任何结果挑种子或 checkpoint。
11. 与 AutoBot WOMD 的可比界限（论文照写）：训练分片、评估分片、种子相同；架构各用自己的正式配方，轮数（AutoBot 100、Wayformer 150）[C30][C41]、确定性设置 [C44] 与训练主机（Wayformer 在 142 [C42]）不同。

## 2 缓存构建计划

### 2.1 在哪台机器建：142

- 盘：原始缓存估约 735,790,899,206 B [C93]，算法是 AutoBot 实际样本数乘 Wayformer nuPlan 每记录字节数，两者每记录字节比 2.209 [C87]；lzf 后约 109,868,732,150 B [C94]，用 CL465 四批合计压缩比 6.697 [C90]。142 `/tmp3` 在 12-06 11:02 的可用量为 2,659,377,291,264 B [C60]（执行方读数）。
- 代码与环境：训练读的格式由 142 上已绑的 UniTraj 树决定，在同一棵树上写缓存，格式对得上。
- 训练就在 142 读本地盘；142 与 241、243 都不通，只能经本机中转 [C57]。
- 不选 241：241 `/mnt/evo` 当前可用量我没有读数，11-29 以后 MTR 又在 241 建了 WOMD 训练与评估输入 [C97]，放得下上面那份原始缓存没有证据；241 的 CPU 与盘正供 MTR WOMD 训练 [C68]。
- 不选 243：要经本机中转两次（241 到 243，再 243 到 142）；它的长处是与 nuPlan Wayformer 缓存同为 x86 构建。
- 平台差别：142 是 aarch64 [C54]，AutoBot 的 `cache_v2` 在 x86 的 241 上建。数值库在两种平台上可能有末位差别，能影响到的是边界上的过滤与跳过；第 1.4 节第 6 条的逐根记录数与键集合比较就是对这一点的核对，不等即停，退路是改在 243 建。

### 2.2 步骤（执行方）

0. 第 0 步：本节和第 1.4 节每条理由，有文件或实测与之矛盾的，先报。
1. 第 1 步（只读）：142 与 241 的 df；142 上正在跑的作业（08 证书、MTR nuPlan）各自的护栏或降速条件会不会被建缓存触发；记下 MTR nuPlan 步时中位数与证书吞吐作基线；142 的训练环境能否跑原生预处理（导入加一个场景），不能就停报。
2. 241：独立重转分片 00008（第 1.4 节第 3 条），与 `converted_v2` 的 00008 逐字节比；只碰训练分片 [N01]。
3. 中转：`converted_v2` 的 100 个分片经本机到 142，两端逐文件 SHA 清单核对。
4. 142：分片 00008 独立写一遍 Wayformer 原生缓存（第 1.4 节第 5 条）。
5. 142：全量 100 根，并行进程数由执行方定；两类登记异常以外即停；全量中的 00008 与第 4 步独立件比对。
6. 计数核对（第 1.4 节第 6 条）。
7. lzf 无损重新打包与逐元素比对；原始缓存保留。
8. 交付：清单、计数、比对回执与各步时间；审查方把关后才写训练派发。

降速：建缓存期间 MTR nuPlan 步时中位数或证书吞吐比基线差出 10% 以上就降速或暂停 [C96]，沿用 11-29 为建 nuPlan 输入定的门槛。

### 2.3 耗时估计与依据

| 步 | 估计 | 依据 | 未计入 |
|---|---|---|---|
| 00008 重转 | 估不了精确值，单个分片 | — | — |
| 中转 | 0.41 [C83] 到 0.97 [C84] 小时 | 33,920,809,078 B [C52]；本机到 142 两次实测 9.3 [C58] 与 21.9 [C59] MiB/s | 241 到本机一段没有实测；并发占用 |
| 写缓存 | 8 路理想 2.01 [C86] 到单进程 16.09 [C85] 小时 | AutoBot 在 241 的 100 片原生写出秒数之和 26,224 s [C95]，乘每记录字节比 2.209 [C87] | 142 aarch64 核与 241 核的速度差、机械盘、与证书和 MTR 的争用 |
| 计数与键集合核对 | 估不了 | 无先例计时 | — |
| lzf 重新打包 | 单进程 3.21 小时 [C88] | CL465 第 0001 批单进程用时 375.2 s [C89]，按字节数外推 | 逐元素比对的时间、并行 |

能估的几项都没有计入争用，也没有本机型的实测；合计日期给不出一个数。

## 3 GPU 计划

### 3.1 卡况（执行方读数，我没有连服务器核对）

| 卡 | 现在谁在用 | 何时空 |
|---|---|---|
| 142 GPU0 的 MIG 7g.40gb [N05] | Wayformer nuPlan 08 证书，11:10:48 启动 [C63]，11:11:27 首进度 1/2,915 窗 [C64]；证书之后还有四窗串行审计、比对与 access_check [C65]；CL807 的 GPU 段（07、08 的噪声生产）也绑这张 [C66] | 估不了；按 06 证书推断的速度，证书本身约 34.9 小时 [C91]，即约 2026-12-07 22:06 [C92]，只作参考 |
| 142 GPU1 整卡 | MTR nuPlan 06，12-03 02:01 首进度 [C108]；GPU1 归 MTR 的 nuPlan [C67]；另有 pid 3043336 占 2,524 MiB，归属未知 [C61] | 按首轮 3.195 小时 [C74]：06 约 2026-12-08 09:49 [C72]；07、08 若同卡接续约 2026-12-19 01:25 [C73]（推断） |
| 241 GPU0 | 留出线 7b 盲终拟合，代码把 GPU 固定为 0 [C70]，同卡另有其他用户进程，剩余显存最低 19,809 MiB [C69] | 估不了 |
| 241 GPU1 | MTR WOMD 06 的 a0009，07、08 排队 [C68] | 估不了 |

### 3.2 三颗能否并行：不能

- 一颗 Wayformer 训练在 A100 上约占 33,028 MiB [C71]；142 只有两份 40 GB 级显存，一份一颗，最多两颗同时。
- 241 两张卡都有人用；GPU0 剩余显存最低 19,809 MiB [C69]，放不下一颗。
- 别的主机没有新读数；NDPNet/DenseTNT 统筹 12-06 的文件也写了“142、243、133 有无空卡没有新读数” [C103]。换卡型还会与 Wayformer nuPlan 的 A100 不同，不建议。
- 两颗并行也要用 GPU1，而 GPU1 现归 MTR 的 nuPlan [C67]。

### 3.3 冲突

- 与 Wayformer 08 证书：冲突。证书及其后的审计在 MIG 上 [C63][C65]，结束前 WOMD 不能用 MIG。
- 与 CL807 的 07、08 噪声生产：冲突。其 GPU 段绑 MIG [C66]；06 的生产已交最终清单 [C107]，07、08 的生产我没看到开始的记录，时长估不了。
- 与 MTR nuPlan：GPU1 归 MTR 的 nuPlan [C67]，按首轮速度 07、08 若接续约到 2026-12-19 [C73]。
- 与 MTR WOMD：训练不冲突，MTR 在 241 GPU1 [C68]，Wayformer 在 142。冲突在训练后：第 4 节第 5、6 步的评估端输入与无标签生产要在 241 上做（“评估分片不离开 241” [C08]），要用 241 的卡，两张卡现在都没有结束日期。
- 建缓存与 142 上作业的盘和 CPU 争用：降速规则见第 2.2 节。

### 3.4 排卡（S2）

- **甲（审查方建议）**：WOMD 三颗都在 MIG 上串行。开始时刻取缓存就绪与 MIG 空出两者中较晚者；MIG 空出前要排完 08 证书及其审计，还有 CL807 的 07、08 GPU 段。训练纯时长 196.5 [C77] 到 236.1 [C79] 小时，即 8.19 [C78] 到 9.84 [C80] 天，两端分别按每颗 65.5 [C75] 与 78.7 [C76] 小时，即 08 在 GPU1 整段与 06、07 同时训练时的每批耗时。
- **乙**：MTR nuPlan 06 结束后把 GPU1 给 WOMD，两颗并行、第三颗随后，约 144.2 [C81] 小时（6.01 [C82] 天）；代价是 MTR nuPlan 07、08 要换卡或推后，须负责人定。
- MIG 上 CL807 与 WOMD 的先后：11-21 原话“优先级肯定是先nuplan” [C07]；把这句用到 MIG 排队上是审查方的推论，不是裁定，照此默认 CL807 在先。若要 WOMD 在先，07、08 的噪声生产顺延至少一颗的训练时长。
- 建议甲、CL807 在先。理由：nuPlan 优先的原话（推论适用）、GPU1 的现行分配，以及乙要动 MTR 的排期。改主意的条件：五模型排期表显示 Wayformer WOMD 是赶 2027-01-22 的最长路径。

## 4 训练后到出登记读数

| 步 | 内容 | 在哪 | 估计与依据 | 先后 |
|---|---|---|---|---|
| 1 | 每颗训练回执：150 轮、退出码、末轮 checkpoint 与 lineage、配置 SHA 与登记一致；checkpoint 归档 | 142 | 估不了（归档方式由派发定） | 每颗训完即做 |
| 2 | ① 训练侧 ego 原生误差与位移逐记录数组私封，只交计数、v₀ 分布与 SHA [C18] | 142 | 估不了；本模型在 WOMD 上没有先例 | 三颗训完 |
| 3 | ② 科学冻结：模块 v0.4 其余 35 行逐项裁定、独立复审、批准确切字节、时间戳 [C100][C18] | 本机 | 估不了，取决于裁定；现在就能开始，与训练并行 | 与训练并行 |
| 4 | 分析代码移植到 Wayformer WOMD：CL250、CL308、CL436、CL298、CL986 及 E306、E308 合同；阈值 AutoBot 14、Wayformer 31 [C101] | 本机与 241 | 估不了；现在就能开始 | 与训练并行 |
| 5 | Wayformer 评估端输入（32 槽缓存）在 241 建，“建不是读”，不打开未来字段 [C09] | 241 | 估不了：241 盘余量没有读数，AutoBot 评估缓存的耗时记录我没有找到 | 训练期间可做，照降速规则与 MTR WOMD 共用 CPU 与盘 |
| 6 | ③ 生产者与正幅封存，三颗共 30 套 [C19] | 241，要一张卡 | 估不了：本模型 WOMD 前向成本未测；241 的卡何时空没有读数 | 与 ② 无固定先后 [C19]；要训好的 checkpoint |
| 7 | ④ 最终冻结：整合读者代码与 E306、E308 合同，绑定已打时间戳的文本、训练表、全种子根清单、全部闸与替身端到端凭据 [C20]；WALK/EVIDENCE、跨家族终审、推送 | 本机 | 估不了 | ②③ 之后 |
| 8 | ⑤ 每颗只读一次，再出联合读数、Δ_W 记定与 W 状态 [C20] | 241 | 最后一步可参照 AutoBot：打开读数的派发 12:42 发出 [C98]，12:58 读数已打开 [C99] | 三颗回执齐 |
| 9 | 读后脚本与打开读数，照 AutoBot WOMD 的 CL986、CL989 先例 | 241 | 同上 | 第 8 步后 |

出登记读数的日期估不了：第 2、3、5、6、7 步都没有本模型的耗时依据，第 6 步还要等 241 的卡。

## 5 风险与未核实

- 服务器状态全是执行方读数，我没有连服务器 [N04]。
- 每批耗时：WOMD 与 nuPlan 同为 32 槽，估计假设同批耗时；数据读取差别未测。
- aarch64 构建：见第 2.1 节。
- `/tmp3` 是机械盘 [C55]，没有设置 sticky bit，任何用户都能删别人的文件 [C56]；nuPlan 三颗已在此训完。
- 142 GPU1 上 pid 3043336 占 2,524 MiB，归属未知 [C61]。
- NDPNet/DenseTNT 的 nuPlan 训练若要用 142 的卡，会与本计划争用 [C103]。
- 模块其余 35 行不在本包内，归第 4 节第 3 步 [C100]。

## 6 读过的文件（按角色）

- 全读：交接件 [C10]；WOMD 模块 v0.4 草稿 202 行 [C11]；WOMD 训练登记 v1.0 冻结版 112 行 [C22]；裁定 11-21 00:08 与 00:30 两份 [C119][C120]；`SCORING_ENTRY_07_08.md` 21 行；审查工具 v6 README 与设计页模板。
- 读了所引各行：补充 01–03 [C32][C34][C39]；nuPlan 训练设置裁定第 5–30 行 [C116]；11-29 构建裁定第 3 行 [C121]；08 证书启动报告第 3、23、25、27、31、35 行 [C122]；CL463 报告第 11–25、56–58、69–101 行 [C123]；CL465 报告第 15、39 行 [C124] 与补充 02 第 38、48、100–101 行 [C125]；CL591 开训报告第 26 行 [C126]；准备度报告第 7、21、35–41、204 行 [C127]；冻结协议 v1.2 第 98–122 行（摘要前缀 9e69eb48，由准备度报告第 7 行绑定 [C127]）；NDPNet/DenseTNT 方案第 1–12 行与含 142、241、GPU 的各行 [C128]；CL211 报告第 12 行与派发第 26 行 [C129][C130]；CL807 报告第 6–48 行中的检索命中行 [C131]；MTR 补充 04 第 1–22 行、补充 06 第 5、14 行、06 派发第 5 行；台账快照中所引各行及 12-06 各条。
- 由脚本读取：CL211 汇总与聚合、CL447 最终报告第 176、181 行、142 记录 0168、1587、2159、2161、MTR nuPlan 06 的 milestones（脚本与输出见第 0 节写出项）。
- 未读：准备度报告与 v0.2 计划草稿的其余行；`wayformer.py` 的学习率步进代码（本包不对步进单位作断言）；AutoBot WOMD 评估缓存的构建计时记录（未找到，第 4 节第 5 步记估不了）；其他线的封存件（不开）。

SUPERSEDED-OK REPORT_CL465.md 补充 02 不取代该报告第 0001 批单进程重新打包的计时，本包两份各引各的行 [C124][C125]。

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
N01 | nocode | 对执行方的要求或审查方的计划，不是对现有代码行为的断言
N02 | nonvalue | 10% | 本会话建议原文中的训练比例，照录
N03 | nocode | 照 nuPlan 的保留做法写成本登记的要求，不是对代码的断言
N04 | nocode | 说明本包证据的来源性质，不涉及代码
N05 | nonvalue | .40 | MIG 配置名 7g.40gb 中的字样，不是数值
```
