# WOMD 两条新线的实际训练数据、读盘选择与开训准备

Tier 1 - 物理人群、时域或存储读速口径有误，会使模型比较或训练预算失真。逐片成员与实际模型读取回执可复核。
Action: none

## 范围与科学决定

研究的是同一已训练预测器对邻居名单变化的响应，以及其中多少能在决策时利用。两条新线均从原始 Scenario 独立构建模型输入，共用同一物理训练人群、决策时点和名单规则。训练中心以 raw20 为锚，历史 raw0–20，未来 raw21–80。中心外最多 31 个邻居。评估仍在原登记自车窗读模型原生 Top-1 的 raw21–50。负责人确认用 raw80 端点有效训练交集，保留 DenseTNT 的真实 6 秒目标分类与条件轨迹回归。与前三模型比较时，训练人群可能影响跨模型差异；同一检查点内的干预效应来自配对前向。两份实现及三颗种子限定了可写的结论。完整问询逐项取舍见科学复核。[C01]

## 全量训练人群

100 片共 48,379 个原场景、486,484 个物理中心，逐片求和无重复、无失配。所有中心在 raw20 有效。若沿用 raw10，只有 454,052 个当时有效。raw80 有效 387,903 个，排除 98,581 个，占 20.264%。保留的中心中，60 步全部有效的有 355,600 个，有真实终点且中间缺测的有 32,303 个。两条新线使用相同 387,903 个中心，三份种子顺序均为既有顺序的子序列。NDPNet 同时具有 3、5 秒分类有效标签的交集成员为 384,704，其余 3,199 个仍可贡献有效时步的回归。各损失项使用的标签分母因而可精确披露。[C02][C03]

## 存放位置与同序读速

正式训练库已在 118 建成。逐片复算两份成品的中心数，100 个分片全部对应，均含 387,903 个物理中心，三颗种子各自的正式顺序均已读回。NDPNet 将 48,287 个至少有一个入选中心的场景存成共享图。DenseTNT 的 100 份 SQLite 按中心存向量并在分片内共享候选网格。字节为文件逻辑长度，容量单位 GB 采用十进制。[C02][C11][C12][C13]

| 成品 | 118 训练读路径 | 字节 | GB |
|---|---|---:|---:|
| NDPNet | `/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store` | 10,203,480,064 | 10.20 | 
| DenseTNT | `/mnt/renegade/ndpnet_densetnt_dense_packs_20261202` | 42,949,128,192 | 42.95 | 
| 两套合计 | 每模型三种子共享 | 53,152,608,256 | 53.15 |

共享成员、三份种子序及选择摘要共 444,062,845 B，逐片选择表再占 10,587,243 B。两套模型库加这些选择资料合计 53.61 GB。DenseTNT 在 40 个分片遇到原生代码的 1,000 个道路特征槽上限；按每个场景原有稠密 ID 扩容后，这 40 片全部成功构建。其余 60 片保留原成品。该修订沿用原特征顺序、半径和目标网格。[C11][C12][C13][N01]

118 从本账户 lab drive 路径 `/home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202` 读取两线共用的 100 个原始 TFRecord。原片 43,399,739,986 B，随附清单、证书和原成员顺序后合计 43,956,709,742 B。241 作为训练源数据提供方。两条线实际训练读取各自的 118 本地 NVMe 数据库，三颗种子只改变读取顺序。[C02][C07][C08][C09]

| 118 实际读取项目 | 本地 /mnt/renegade | lab drive 经 NAS | 条件 |
|---|---:|---:|---|
| DenseTNT 首次正式读取 | 461.62 中心/秒 | 102.79 中心/秒 | 同文件同序 512 个中心，包括 SQLite 读取、解压、恢复样本。完成原片写入后测量。[C08] |
| DenseTNT 立即复读 | 1,057.26 中心/秒 | 100.93 中心/秒 | 仍为上述相同 512 个中心和同一读法。[C08] |
| NDPNet 正式加载 | 179.33 中心/秒 | 125.26 中心/秒 | 同文件同序 128 个中心，批 8、两个加载进程；原片写毕，和 DenseTNT 错峰。[C09] |
| NDPNet 含 GPU 前后向与更新 | 30.20 中心/秒 | 24.57 中心/秒 | 同一轮计量，含第一批；去掉第一批后为 32.29 和 28.65。[C09] |

单片一次性 NAS→本地复制，NDPNet 100,196,352 B 用 2.55 秒，DenseTNT 432,181,248 B 用 4.24 秒。测试请求逐文件释放客户端缓存，服务端和控制器缓存状态未观测。NDPNet 在原片仍写入且顺序相反的首测中，纯加载也是本地快，但含 GPU 的短测中 NAS 略快。两次顺序均支持选本地作为训练数据源；长期 GPU 加速比未测。DenseTNT 的 4.49 倍是首次读数之比，不能乘到 GPU 训练速度上。[C08][C09][C10]

## 训练入口

DenseTNT 使用 M2I 的纯矢量配置和六模式原生分数。每个正式输入包含 20 个历史线段，后十段的时间位使用 60–69，避开原对象类别位；仅在可见的未来时步计算条件轨迹回归。每个数据分片共享本地坐标下的密集目标网格，训练读取按选中种子的物理清单顺序，保留尾批。候选配方为每批 16 个中心、Adam 初始学习率 0.001、每 5 轮乘 0.3、30 轮，选择最后一轮。滚动检查点保留优化器与随机数状态。读数来自纯矢量适配，无法作为官方栅格边际预测配方的榜单复现。[C01][C04][C05]

NDPNet 使用原生异构场景图，每个训练中心按自己的名单取图。采用已裁的无独立朝向输出头、两个运动一致性项权重 0.5/0.1。分类和匹配统一采用有真实标签的 3/5 秒；轨迹回归用 60 步中的有效观测。训练准备配置为单卡物理批 8、累加 4、总计 32 轮，最后一轮为选用检查点。每个微批次内按其可用标签归一。原 README 每卡 8、4 张卡，其训练图和目标人群与本次不同。[C01][C06][N01]

每轮 NDPNet 48,488 个微批、约 12,122 次更新，DenseTNT 24,244 个物理批和更新；两者均含尾批。按 NDPNet 本地两轮剔首批 30.70–32.29 个中心/秒作规划，32 轮约 107–112 GPU 小时/种子；测量每次微批均更新，正式方案为四个微批累加。DenseTNT 实测批 16 的四个稳态步平均 0.43657 秒，按 30 轮折算约 88.2 GPU 小时/种子。单模型三种子串行分别约 13.4–14.0 天、11.0 天，计划在两卡间并行。以上仅据首片不同真实中心短样本估算，全量场景密度、尾批、两线同时读取及检查点写入都会影响墙钟。这些读数不能充当训练结果。[C02][C05][C09][C10][N01]

实际采用批 8、累加 4 的 NDPNet 在六个种子窗口中，从首次完整更新之后计时为 29.52–38.23 个中心/秒。按这个更接近正式入口的口径，单种子约 90–117 小时，三种子约 11.3–14.6 天。该跨度描述短窗口外推，不是整次训练墙钟的保证区间。[C15][C16]

## 每颗种子的单卡显存

下表是 118 上 RTX 4090 的实测结果。每模型每颗种子各测两个真实顺序窗口，每窗 128 个中心，在新进程中从独立初始化开始，包含前向、反向和优化器状态。三份顺序的开头都落在 00008；第二窗按该种子完整物理批次内的压缩记录字节总和挑选较重输入，再读取附近连续完整批次。压缩长度用于选取窗口，显存来自设备分配器。每列取两窗观测最大值，分配和预留的最大值可出现在不同窗口。1 GiB 为 1,073,741,824 字节。12 个窗口均完成。[C14][C15]

| 种子 | NDPNet 分配 / 预留 GiB | DenseTNT 分配 / 预留 GiB |
|---|---:|---:|
| 20261006 | 17.060 / 22.525 | 5.363 / 6.674 |
| 20261007 | 18.876 / 22.676 | 5.139 / 6.361 |
| 20261008 | 16.573 / 22.691 | 5.246 / 5.596 |

NDPNet 使用 GPU 0，每窗 16 个物理微批、4 次 AdamW 更新。DenseTNT 使用 GPU 1，每窗 8 个物理批、8 次 Adam 更新。已分配表示 PyTorch 活跃张量使用的分配器内存；预留包含分配器维护的缓存，实际整卡还含 CUDA 上下文等开销。正式全程最高值取决于其余全部批次。本轮完成的是训练准备。正式入口将按种子写出每轮累计峰值，继续训练时沿用此前记录。记录短窗和完整训练使用不同口径。[C04][C14][C15][N01]

工程交付实际读回了共享源、100 片两套成品、物理成员及三颗种子、两种介质的同序消费数据与三种子的单卡显存。正式训练未启动。本文没有访问评估真值、留出数据或封存判断。[C01][C07][C11][C12][C14][C15][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\consultation\REVIEW_AND_DESIGN_OPTIONS_r2.md | c6f57d0f408e72d35c3c702e0544052f7693c27b403a4858465c21f80c898f3e
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\coverage_total.json | 1bda1af5577bb0bbea7195f9654461aa4d4c64faab8e059f50176cd4533ecd29
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\coverage_by_shard.jsonl | 21304e429bc3e9850bc7d5c8014eb0379a1674454708747293d388027044943c
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\womd_dense.py | 77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\DELIVERY_DENSE_LINUX_KERNEL_FIRST_PACK_AND_BATCH.md | d6092efb93c7b7a786da1bedebd6d72df9d2fa55e19793baeb7b27ca48b93d15
C06 | line | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | 108 | contains "--devices 4"
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\shared_raw_landing\DELIVERY_SHARED_TRAIN_SOURCE_118.md | 7ea3fa57558dd20b4aef7aa56c21e0ae94ab80a49519c312e36ab4758462b552
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\pack_media.txt | f5b662113043e17a8236a9c1cc67797cd1e93292ffe7a0af0b76a56e38669586
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\storage_clean_118.txt | 6409438a47932e3880f4accdf25f18c79ebe599436bf1702a03286b2ff718436
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\storage_118.txt | 8c7a864c05dc18d849ac70b2f58af00a25c07c6601bd4e47c3aef0aa43d15c41
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\full_build_118.txt | 3dbb22f3c601ccdb110c7421dd167b3ef7a6b9df2e6fe8867d21523f09e7262c
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\final_build.txt | 3a969e9912abf99960da78e6b53c0abcf6988c89f7980d7b5af7b831cd3edc0d
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\census\DELIVERY_118_WOMD_TRAINING_COHORT.md | fd87791f43df058a5c9fd2aa68347fbe38fb96feb9b3fce6e1ad4887723b5e99
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\executor\records\linux_runtime\map_capacity\DELIVERY_DENSETNT_COMPLETE_DATA_AND_SEED_MEMORY.md | 340638392542a612c831133f3799dc1e39a41e813c0cd9aa42c7104ced9014a8
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\seed_windows_118.txt | e2af36c9a66f26de414a3761951585351c64e6c21bae49f54b821c1345cff99f
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\DELIVERY_NDPNET_FULL_WOMD_PREPARATION.md | 9bb091017181aa691d3607853adf5fd5a834037e38c73ac397f30c96553b0244
N01 | nocode | 本次负责人确认的范围、预算选择及计量边界。
```
