# 换入候选越多，事后能挑得越好，决策时也能吗？

Tier 1 - 误把同窗搜索、跨窗比较和决策收益混在一起会改变论文主句。本文供负责人讨论，不能据此发令或开件。
Action: none

2026 年 12 月 21 日，按 cl635_skills_release_active 复核。使用已交付汇总、本机程序、原登记和已回传的运行回执。未连接计算服务器，未打开受限汇总、逐窗研究件、私表或真值。停止对旧聚合量的连续外审。本轮没有新增正式模型读数。[C35][C47][C49][C156][C170][C330][C331][C373][C375]

本版补入科研（10）回传的交接和接线实况，修正初稿一行出处标签。初稿核验未通过，保留记录。本版替代初稿。[C379][C380][C381][C383][C384]

## 一、现在怎么排

**我支持把计数对照放在论文主读数之后、噪声幅度曲线之前展示。暂不为 AutoBot 或 Wayformer 再开真值。** 新模型按既定读取程序跑，先交主表。计数对照已有程序和存储位置可查，待核的是原域保留情况和可披露字段。噪声前向的原安排独立处理。三条线均不为这张表加等待。[C170][C193][C343][C344][C346][C349][C350][C352][C355][C369]

- **DenseTNT 优先。** 负责人已条件批准 r4。发令前核清，满足即执行一次。保持八列主表与 33 列补表。T1 的实际入口和 32 GiB 进程线已有专门决定，K6 是正控，不能代替 T1。原端短时在线完成三颗交接，随后由 241 自主计算。原端优先交接时段为 21 日 22 时至 22 日 10 时，可随实际完成提前或顺延。尚未发令，初始交接仍需短时在线。[C379][C59][C60][C331][C332]
- **时间预期。** 台北 00:52:25 至 01:37:27 从 41 到 44 个组标记，最后回执仍在运行，未交还。以缓存就绪以来的均速推到 107 个标记约 21 日 23:26。近三个标记外推为 17:23，观察太短，不据此承诺提前。按前者只加训练代理 12–16 小时，到 22 日 11:26–15:26，还要验收、交接、扫描、安慰剂、评分和收表。争取 22 日下午至夜间，预留跨到 23 日的可能。没有用标记数替代验收。[C307][C333][C334][C368][C369][C370][C59]
- **MTR 同步推进。** 06 顺序 O 已生产且独立回读退出 0。241 在 01:40:45 已见 O_CERT 提交 1,500 窗、38,109 个动作。139 机钟 01:37 的 08 C 仍在算，07 顺序对照由原父进程按资源续排。最近一次等待记录为显存可用 10,176 MiB、计划 18,132 MiB，主存净余 8,844,050,432 字节也未到 16 GiB。按原许可有余量就接，不等完全空卡。原端已把六例、点值界与双报范围合在同一份 [CURRENT.md](../cl1330_keyan10/mt/primary30/CURRENT.md)，第五节是我的复核意见。[C380][C303][C326][C373][C374][C375][C376]
- **NDPNet 无噪声主读不等 V。** 接收端已有合成核对。S5 接口仍需外部绑定独立合成源和隔离宿主，另欠历史构建与有效精度的处置、本模型正控实收、实际绑定和正式许可。[C384]速度不能靠把局部零幅反例外推为整套账本一致来换取。[C170][C179][C181][C222][C223][C224][C377]
- **Wayformer nuPlan 做读前准备。** 建议预先固定两项配对差及其原层级推断。第一项在整批难度门共同选中窗比较两种去门动作，组外记零，以全体为分母，同时报交集覆盖。第二项在全体比较整批 W-S 与原 N6。前者取决于共同支持，后者保留选窗差异。本机候选已按上述符号、交集与全体分母接线，合成算术和绑定核对通过。尚无真实带，原登记未动，均须获得明确修订许可才生效。[C381][C382][C383]AutoBot 上已有的派生点值不追补登记带，留出继续关闭。[C156][C157][C185][C238][C330]

## 二、我修正了对同窗证据的判断

上轮局限在留出的横截面表，漏掉 CL155 和 CL197。我撤回“整个项目还没有分开候选数与场景组成”这个泛化判断。同一窗口内，固定模型、换出位置和已列出的单换动作，缩小可供挑选的换入对象子集，已经量到搜索宽度对事后极值的影响。留出 6.9 的高低 L 仍是不同场景，这一层的混杂尚存。[C330][C336][C337][C338][C339][C156]

**口径很要紧。** 一名换入对象仍可搭配多个换出位置。对于每窗收益矩阵，先对每列取换出位置的最好值，再比较抽一个、抽 32 个或使用全部列。CL155 每档抽 200 次，按日等权。CL197 的 U1 取全部列最佳值的精确均值，U32 取 100 次无放回抽样的平均，按场景等权。以下都列允许弃权版本，单位 mm，仅限 L≥32。[C336][C337][C338][C339][C341][C342]

| 来源 | 共同支持 | 一个 | 32 个 | 全部 | 32 减一个 |
|---|---:|---:|---:|---:|---:|
| CL155 开发集种子 2，最佳改善 | 1,445 窗 | 37.263 | 66.328 | 78.997 | 29.065 [C336][C366] |
| 同窗最坏损失幅度 | 1,445 窗 | 57.859 | 92.863 | 104.445 | 35.004 [C336][C366] |
| CL197 WOMD 探针 07，最佳改善 | 2,061 窗 | 49.899 | 80.870 | 89.559 | 30.971 [27.748, 35.008] [C340] |
| CL197 WOMD 探针 08，最佳改善 | 2,061 窗 | 52.144 | 85.964 | 94.830 | 33.820 [30.762, 37.551] [C340] |

CL155 是单颗事后探索。CL197 是用 nuPlan 权重跑的早期跨域探针，非后来在 WOMD 上训练的正式三颗。CL197 原表用不含弃权作主版本，U32−U1 分别为 31.607、34.677，另报上表的含弃权版本，区间为原 95% 场景重抽。CL197 这张表没有随候选数逐档给出最坏损失，双侧极值扩张在此只引 CL155。[C336][C338][C340][C341][C343]

**比倍数更有辨别力的一项，是把最优删除 D 放回去。** CL197 含弃权时，U1−D 为 −0.217 [−1.322, 0.594] 和 −0.062 [−1.060, 0.721]。Uall−D 点值却为 +39.443、+42.624。两种对照都保留事后挑换出位置的能力。固定一名随机换入者时，替换没有显示出高于最优删除的优势。把换入者也交给事后选择，差距就大了。不含弃权版本 U1−D 的两条带还都在零下。这是同一探针内的比较，不能作等效检验或对象身份效应。[C338][C339][C340][C369]

还有一个更贴近“两头放大”的同窗结果。CL155 按原生误差三分位，从一个换入对象到全部时，事后最佳改善和最坏损失幅度各自增加如下。它描述可选集合两端的变化，尚未测量 S 实际选中了哪一端。[C336][C337][C369]

| 事后误差层 | 最佳改善增量 | 最坏损失增量 |
|---|---:|---:|
| 低 | +0.953 | +7.187 [C369] |
| 中 | +30.402 | +69.436 [C369] |
| 高 | +98.964 | +71.201 [C369] |

低误差窗能改善的上限就是原生误差，这个不对称部分由指标决定。高误差窗同时扩张了两个方向。两张表都没有对缩小后的菜单重新运行决策策略，不能推出 S 能分辨、或必定分辨不了新增动作。[C336][C337][C339]

## 三、留出表里，值得移到论文主线的是相对 N6 的变化

按原格中车日权重，用 S−C = (S−N6)+(N6−C) 复算。15 个种子与预测难度组合里，H/J 都随三档 L 严格上升。H/J 为格均值之比。按真实原生误差五分位，S−C 的高 L 端绝对值大于低端有 13/15，N6−C 为 9/15。严格要求两端非零且同号，分别是 **12/15 与 8/15**。再要求三档同号、绝对值逐档上升，分别为 **9/15 与 4/15**。07 最低误差、低 L 时 S 没出手，08 最低误差 N6 从正变负。两处不能算严格同号放大。[C156][C158][C189][C365][C366][C367]

**换成论文实际关心的 W2。** 下表是同一误差档内 W2 的高 L 组均值减低 L 组均值，mm。低组 1–26，高组至少 53。这是已交付格均值的事后差，没有配对带。[C156][C158][C367][C369]

| 实际原生误差档 | 06 | 07 | 08 |
|---|---:|---:|---:|
| Q1 | −0.851 | −0.239 | −0.344 [C369] |
| Q2 | −4.506 | −7.390 | −13.376 [C369] |
| Q3 | −16.746 | −5.422 | −3.332 [C369] |
| Q4 | +11.916 | +1.275 | −6.005 [C369] |
| Q5 | +32.063 | +5.019 | +14.948 [C369] |

**前三档九格全降，最高档三格全升。** 这比只看 S−C 更接近研究问题。上升只指相对差变化。07 最高档的 W2 从 −7.68 升至 −2.66，S 仍落后于 N6。按决策前的预测难度，最高档 W2 高减低为 +3.005、+6.256、−11.177，没有重现三个同号。三颗共享窗口，不能按独立重复计算显著性。[C156][C367][C369]

还可以排除一种过于简单的解释。写 S−C 的格均值为出手率 r 乘出手条件均值 y。两端 r 均大于零时，高低差恰等于均值 y 乘出手率差，加上均值 r 乘条件收益差。实际 Q5 后一项分别是 +32.012、+18.108、+27.988，出手率项为 +2.493、+12.775、+0.058。实际 Q3 的条件收益项为 −8.474、−12.692、−13.262。仅靠出手频率解释不了这两个层的变化。条件均值同时受所选窗口、步幅和方向影响。[C365][C366][C367][C369]

**我保留机制假设，不把它写成发现。** 一维例中固定原生输出为零，真值取 0 或 100，动作均向右。步子从 5 增至 10，前者收益从 −5 到 −10，后者从 +5 到 +10。同一现象既可由菜单变宽改变决策产生，也可由不同场景本来就有不同的固定步幅产生，后一种世界再添候选也不改动作。原表只有格均值，缺少同窗菜单缩减下 S 的位移和实得反应。按事后误差分组还共享了评分的真值。秩相关约 0.29 不能证明全部决策信息无法区分，两个不同分层表也不能直接相减来分解抵消。[C156][C158][C162][C202][C365][C366][C378]

## 四、K2 该怎么取，什么结果值得反驳

“计数对照”至少涉及两种数据。实替换的 D、U1、U32、Uall 和相邻差，原 WOMD 登记第 4 节第 5 项已经列入。R3 的 K2 保留它们，第 101 行把无需噪声产品的内容放进 T1。另一个问题是与相同次数的扰动搜索相比怎样，后者才要匹配噪声输出。K6 正控里出现同名编号也不能证明已有正式结果。[C343][C344][C170][C59]

| 模型 | 我核到的计算和保存位置 | 还不能声称 |
|---|---|---|
| AutoBot WOMD | 正式清单所绑 items18 调用 candidate_alignment，seed_main 对共享索引前 2,000 行做重抽，写入 SEED_AGGREGATES.json 的 items_1_8。14 个换出位置。 [C345][C346][C347][C348][C369] | 已交 READINGS.json 没有该组字段。没打开原域文件确认存续和数值。 [C47][C369][C372] |
| Wayformer WOMD | 核对 freeze28 的 81 件压缩包。native 计算，parent 保留均值和 ci95，output 把过门颗的 frozen 写入 CORE_PRIVATE.json。31 个位置。统计模块与原版有两处相对导入差异。 [C349][C350][C365][C366][C369][C371] | WF_SUMMARY_ONLY 不含这组量。字段可达与实际允许取出是两回事。 [C49][C369] |
| DenseTNT WOMD | r4 布局所绑 reader_r2 调用候选数对齐，主入口串起逐窗、重抽及原域 seed.json 的 summary。 [C351][C352][C353][C369] | 首读未实收。给主线的八列和 33 列不含计数表，不更改这次批准。 [C59][C60][C331] |
| NDPNet WOMD | 本机候选同样从 score_prepared 到统计和原域逐颗汇总。 [C354][C355][C369] | 仍是候选。未实读、未取得结果。 [C222][C223][C377] |
| MTR WOMD | 本模型复制文本列明四项，拟合候选按 31 个换出位置和 L 个换入对象计算，当前 F 入口保留逐颗 stats。 [C193][C194][C296][C297][C356][C357] | 仍须确认最终父端的保存和披露范围。不能照搬另两模型的 R3 授权。 [C178][C301] |

**建议一次处理旧汇总用途。** 如负责人决定取表，优先让原保管方依据既有目录清单确认可用性。只有在对应权限明确后，由原端提取每颗支持数、四项均值和三个相邻配对差的原带，含与不含弃权分别报告。预留原始缺失和失败状态，不接触真值、场景明细或其他用途。若找不到成品，先评估是否已留足获准的派生统计。到确有证据缺口时再决定是否值得追加访问。本轮没有发出提取令。[C346][C349][C350][C352][C355][C369]

**先防止把方向预测当成强检验。** 固定同一窗、同一收益矩阵，记每个换入对象经位置择优后的值为 u。对一个均匀随机排列，前 m 列的最大值逐步不降。这给出精确抽样期望下 U1 ≤ U32 ≤ Uall，有无弃权均成立。既定算法对 U32 取有限次均值，U1 又是全列均值，故不保证每个蒙特卡洛实现的首差都非负，更不保证重抽带下端大于零。保留你的两条预测原样计分，但把检验重心放在增量大小和平台位置。[C337][C339][C340][C344]

建议先看 U1−D 是否已为正，再看 U32−U1、Uall−U32。若首项已明显为正，“比删除更好全靠扩充换入候选”的强解释就失败。若末项仍大，早期探针的收益趋缓不能推广。Uall/U1 仅在分母合适时解释，明确弃权版本和逐颗或合并口径。K14 和 K31 各抽 32 名对应 448 和 992 次替换，L≥32 的窗口集合也可能不同，不能把架构差当纯算法效应。规模对照只识别事后搜索，检验决策收益还需要相同信息与支持的实得比较。[C170][C193][C343][C344][C369]

## 五、MTR 第 10.3 节第 6 条的裁定依据

**我的意见是继续保全现有结果，维持科学锁，先准备一次合并判断。** 原条款要求查明坐标失败、保留失败比较、禁止把证书升格为主账。首选换序本身并非单独否决条件。能解释机制和证明对读数影响小，是互补问题。[C171][C178][C301][C303]

1. **六例干预。** 06、07 分别选全部同号、触达首选、仅触达六路的极端例。先复现 F 与单行 C，早期连续差异出现在折线编码。固定发生分岔层的动态地图候选后，06 三例同号单坐标峰值从 538.647、25.188、353.660 mm 降至 0.041、0.042、0.061 mm，07 从 237.511、24.401、216.434 mm 降至 0.022、0.065、0.060 mm。干预支持该处离散选择是这些案例的放大环节。仍不等于覆盖全部异常，也未识别引发初始差异的单个算子，不能据此证明实现无误。两颗合计 3,057 个同号超线动作中 3,056 个没有换序，不能用最终首选切换统一解释。07 原 C 退出 1 和末态缺证永久保留。[C171][C254][C258][C261][C262][C301]
2. **无标签界。** 同一真值下，ADE 改变量受输出轨迹间平均距离限制。先在每窗对动作取最大，再跨窗平均。固定 F 的支持、拟合、校准、出手和动作索引，06、07 的 W1 和 W2 点值差上界各为 0.3108、0.2902 mm，W4 为 0.1972、0.2111 mm，W3 为 0.3233、0.3372 mm。上界按已有摘要向上保留四位。它本身不能约束改选、重拟合、区间端点或未收齐的 08。minADE@6 和 64 路加权误差按原第 5 条另作精确比较。[C178][C193][C284][C285][C330]
3. **正式双报拟案。** 同精度 O 核 F，O_CERT 核 C。先固定 F 的资格、阈值和已选动作，再用相同支持与抽样索引报 F、C、C−F 的 W1 至 W4，不在 C 重拟合。待 08 实收，逐项补是否同机制、未覆盖例和点值界，任何新失配保留。若 08 未存收紧界所需统计，采用可证的较宽界或缺值。不能由六例推成自动放行，也不要求为填表全量重算。[C178][C296][C298][C301][C303][C327]

## 六、三模型的代码纠正与下一轮检验

**NDPNet。** 引用 Hu 等人 CVPR 2026，页 24875–24884。[作者仓库与推荐引文](https://github.com/HuaHu-yizhou/NDPNet#citation) 和 [CVF 原文](https://openaccess.thecvf.com/content/CVPR2026/papers/Hu_Perceiving_the_Near_Reasoning_the_Distant_Coherent_Long-Horizon_Trajectory_Prediction_CVPR_2026_paper.pdf) 对应本地 [正确的会议版](../cl649_three_model_tech_survey/refs/NDPNet_CVPR2026_Hu_paper.pdf)。CL657 已指出旧同名图像分类文献放错，正确文件早已另存。作者说明其源自 [QCNet](https://openaccess.thecvf.com/content/CVPR2023/papers/Zhou_Query-Centric_Trajectory_Prediction_CVPR_2023_paper.pdf)。这里明确引文，不改历史存档。[C359][C360][C361][C362]

关键纠正是 **只评分前 30 帧，生成和排序却用了两段表征**。项目配置 60 帧、近段 30 帧。原生解码器第 374–400 行把近段与远段特征拼接，经轨迹嵌入与注意力产生共同的 m_ref，再生成整条精修轨迹和 pi。适配代码按 sigmoid 分数选择精修轨迹，最后取前 30 帧。远段是模型生成的表征，不能由此推论使用未来标签，也不能把得分解释为单独近端分支的性能。[C315][C316][C358][C170]

**DenseTNT。** 项目走速度缩放目标 NMS，阈值基准 7.2。对非空有限分数先排序，首个最大目标必入选。补位只追加，按存储分数首次最大不会把首位挤掉，但补位可能影响后五路及使用六路离散度的特征。并列时不能把排序首位等同于原网格最小编号。函数返回的 pred_indices 是排序后循环位置，跨动作比较这个编号尤其会误导。没有由代码推算实际补位频率。[C170][C312][C313][C314][C363]

**MTR。** 唯一最大时保留该赢家。精确并列时，正式首选取 64 路中最小原编号，NMS 的降序排列只保证首位属最大集合。实测 07 的 3,247 个可替换窗首选在六路之外为零是本批事实，不是一般定理。中间动态地图选集发生分岔与最终首选改号是两件事。[C171][C178][C318][C364]

**关于“首选切换率越高，事后空间越大”。** 暂不汇总跨架构的裸编号切换率。DenseTNT 的局部名次、MTR 的查询编号和 NDPNet 的模式编号含义不同。即使各自可追踪，两个编号可能对应几乎相同的轨迹，同一编号也可大幅移动。优先用原有同窗计数表检验第一问，用 W2 原带、正反向金额和缺格检验第二问。以后若需要解释结构，再在有可比支持的原域中评估首选轨迹移动距离，区分“每动作比例”和“每窗至少一次”。这不是首次读取条件。[C170][C178][C193][C314][C316][C318][C364]

## 复算位置与限制

本机从 T5 运行 `python -IB cl_mainline_k2_20261221/audit.py` 和 `python -IB cl_mainline_k2_20261221/source_checks.py`。先按登记清单核对原分层文件，再按原格权重复算。可查 [90 格及分解](CELLS.tsv)、[计数与绑定核对](CHECKS.txt)、[逐档差值及对照结果](SOURCES.txt)。第一轮代码核对把 Wayformer 的统计模块当成与 CL197 逐字节相同而停止，核出两行包内导入变化后按实际差异重验通过。未执行任何正式读取器。以上新增差值都是读后分析，不能升为登记结论。[C156][C158][C189][C365][C366][C367][C368][C369]

```claims
C35 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C47 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C49 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C59 | sha | T5\cl1330_keyan10\t1\REQUEST_r4.md | 8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\outer30_r2\summary30.py | 16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac
C156 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C157 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C158 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\difficulty.json | be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc
C162 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o10.json | 4a5aa89dd57884e80855490ccc2da6884ce64fc5088c31240bf7998173f6f703
C170 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C171 | sha | T5\cl1330_keyan10\mt\DECISION_07B.md | bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb
C178 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C179 | sha | T5\cl1305_keyan10_mainlines\readers\READERS_CL1305.md | efd21584f2486bd22c4c6aff6fa27d1e546122b4eff1a5f69c172a73ab23d504
C181 | sha | T5\cl1307_keyan10\OWNER_CL1307.txt | 0e6acc4b40dff48b3f22d258f4c2d7f690867bd9b3dcdda2ceeb1f3559bc3d1b
C185 | sha | T5\wayformer_plan_amendment_01\AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
C189 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H_02.txt | db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5
C193 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C194 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C202 | sha | T5\cl_mainline_registered_controls_20261220\MEASURES.txt | 75ac486466204a67628adb6871ec818fe727600d4b7c275b7e85e15f4dcf6337
C222 | sha | T5\cl1330_keyan10\ndp\receive30.py | 7965694977e1efcec6f67f980d20be2c77e15e90024a28acbe46651018a70e9b
C223 | sha | T5\cl1330_keyan10\records\ndp_join30.txt | ddb040eabb8927d8fee32b1c1ea62d3e863e54ec4e3ca48d2efa66708322bcdd
C224 | sha | T5\cl1279_ndpnet_version\REPORT_CL1279_NDPNET_VERSION.md | d7bf1884e0455774582138915d1bcb10577cfbd86f9758005ddb1f8d216682b1
C238 | sha | T5\cl_mainline_registered_controls_20261220\PREFIX.txt | df9e66201d2b7fda7ee12a604c4f45afc180add6dc61adbee6174bccd1be35bb
C254 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\trace139r2_collect04.out | 5b5b0ec35b16206ae44f7e1eabbbd35326b4f4e718dec4d3e2ded1ee0bd75d39
C258 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\trace139r2\instrument.py | e7abb1d342f19900c65d67f72472dfa1b7d76fd23202a8331ebd88d4e219b4fc
C261 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10235_10.4.42.241\stdout.txt | 19cb222c179cd55baba9628d054dd04a8bb5ebcabced8b76ffd9bf970fe108b6
C262 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\trace241r6\instrument.py | e7abb1d342f19900c65d67f72472dfa1b7d76fd23202a8331ebd88d4e219b4fc
C284 | sha | T5\cl_mainline_mtr_scope_20261221\bounds.py | 862cade2cba69e413e3877ce90cb5cdf32c0802e1466242a503e469f637b9fa2
C285 | sha | T5\cl_mainline_mtr_scope_20261221\BOUNDS.txt | d8c590efe4b879b0d4f247c552ce57b6075d3b0c69b772fc380e95140fe76d41
C296 | sha | T5\cl1330_keyan10\mt\primary30\staged.py | 167e690a02cf0d6f8ae328435650be0b002180b56b07d80e92cd189c751e59a2
C297 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C298 | sha | T5\cl1330_keyan10\records\primary30_staged.txt | 8a1874c41ec6499501ce774814f513a03c818b2a77fc7cf030bd0cbedb2168fd
C301 | sha | T5\cl1330_keyan10\mt\primary30\BEFORE_08.md | 832e388747e44b6cc834a604246ef59acd49468e37a1cc31be379703fafa17b4
C303 | sha | T5\cl1330_keyan10\mt\primary30\OWNER_ORDER_HIGH.md | cbb2d4af1b3b9fc1ffedebf3adc8f334366c72a0b473f23607e683e6d9bfd06b
C307 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10293_10.4.42.241\stdout.txt | cbe23b1fec1b60b60a268716f3cbb23c371a46d9ae66824439aa9ad6a86c05e5
C312 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\densetnt.yaml | b441206f7d45ec9c4158bd74f349c678b64a4ee8660c29f3809cbade8b53737d
C313 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\womd_dense.py | 77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09
C314 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\native\utils.py | a0ea9e5e252b1071388a568f0d97a06981cc7642da7209d27bf9695d4ca122b9
C315 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\ref_s7\sources\ndpnet\executor\native\predictors\NDPNet.py | 00c9dafdb7d179f7cdaade39804c04fef6c1c5d13e43498e1109b53ffe873d26
C316 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\ref_s7\sources\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
C318 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\mtr_adapter.py | 34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5
C326 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10294_10.4.42.241\stdout.txt | ffce54f9b3a2f24e3f4d471f475ac67e87f08cb6038abd6881d08601ec51a1d8
C327 | sha | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md | 083105e4efa7d1b8d1fa8dffb6ab6456938434a443ad49cda77a799d0750c932
C330 | sha | T5\cl_mainline_mtr_scope_20261221\REPORT_r2.md | 7b6d361e3336dd685f6d0b5a53a73536ae6aa33bd9638c88d19db79a1bb16119
C331 | sha | T5\cl1330_keyan10\t1\DECISION_T1_r4.md | d5f47d3f3a8ef842fcabbf8168880eba4224caa28b9988e4f7fdb936488e7979
C332 | sha | T5\cl1330_keyan10\t1\OWNER_T1_r4.md | 3454635581a346c2d3510ad849e65f4e6d38061363cdcac6439cc129d637f823
C333 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10296_10.4.42.241\stdout.txt | ece0d6ea00049849b028bfe34b6b2633f037aaa1555aaa11c044dbb840ca6f66
C334 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10296_10.4.42.241\meta.json | bba0e86f6a245db3f92325791abdc4ddc96c0fc56d946b20f6906b324d949110
C336 | sha | T5\cl155_seed2_posthoc_analyses\REPORT_CL155.md | 1b710607672e920479a2f2bdd5637547f17d20bb4b91327fdd10fd7521c39a93
C337 | sha | T5\cl155_seed2_posthoc_analyses\cl155_posthoc.py | 4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640
C338 | sha | T5\cl197_womd_probe_stage1\REPORT_CL197.md | dc6f0316094190e9903fd52666224f7863f055db6d26bac43ef5de96c1896836
C339 | sha | T5\cl197_womd_probe_stage1\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C340 | sha | T5\cl197_womd_probe_stage1\NUMERIC_TABLES_CL197.md | d46ceb55c63734046052b77c49a25692cc6412e24a7e8229e255d363f2d90237
C341 | sha | T5\cl197_womd_probe_stage1\PROMPT_CL197_womd_probe_stage1.md | 2204aa60e8f676e3a74763dfd5b749e9515bd893511527354ead43b1111aab7f
C342 | sha | T5\cl197_womd_probe_stage1\score_and_analyze.py | 6ea7478d606f39a66ac384f98ca1ceef09d4385aeaf1f7af2ecbd04d65e22589
C343 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C344 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C345 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CODE_MANIFEST.json | c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987
C346 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C347 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C348 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c
C349 | sha | T5\cl1328_keyan10\wf\freeze28.json | f1d86178f6a5e55453ea12062045b8b45f5c64450c135240dbebe22f7d544fc6
C350 | sha | T5\cl1328_keyan10\wf\cpu28\wf24\WF21_tree.zip | eb3acc7df12c3aecb36641156a791922e5615cbbaa0489c70e029b717cd60871
C351 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
C352 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | 76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968
C353 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\LAYOUT.tsv | ea4f5f1e14291dccf41b8d206fd934777de1f31942ae75ffcda9f7577747db1d
C354 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C355 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 9b8a0f7507b62f51b6a1ee7480e460da2121d653c9e72c4769632689f7aaffa6
C356 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\items18_k31.py | 45c0a5914deb4b07ae51ce650e2bfc9fb3de3d5cac198e694effeda62d3fe1e3
C357 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C358 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\ref_s7\sources\ndpnet\executor\native\modules\NDPNet_decoder.py | 5135654992f14b2aa7cfab90f5da4561f34fcc73cd5dc54d614b1aba54eeff73
C359 | sha | T5\cl649_three_model_tech_survey\repos\NDPNet\README.md | ad7d17057016201b317d4789fbaccbb4fc85926bb3524d23461151bfa80f0994
C360 | sha | T5\cl649_three_model_tech_survey\refs\NDPNet_CVPR2026_Hu_FETCH_RECORD.txt | e76c03b70b717c250e4934ffd28e72b51ea6934e5b887b9d4f1e038d5575e446
C361 | sha | T5\cl649_three_model_tech_survey\refs\NDPNet_CVPR2026_Hu_paper.pdf | 925fbb7ade8a82500d956a4f728c37f2e9f6dcc54d01d3a32c768bea468b63e3
C362 | sha | T5\cl657_fetch_ndpnet_paper\DISPATCH_CL657_FETCH_NDPNET_PAPER.md | 67ca5b8f01768a533362d42fe741e0835176875e1b9ff8aad2136d6f1c81920a
C363 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ref_dense\run03\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
C364 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\motion_utils.py | bc09a049815e5338744104186412a762ae0ec7b40c78dda4d19b9d8d46eba575
C365 | sha | T5\cl_mainline_k2_20261221\audit.py | 22474959551d24c3774c111b586add7f3e3ee9bcfd4368f9fa8d87d00923da39
C366 | sha | T5\cl_mainline_k2_20261221\CHECKS.txt | bdbcf7c90bf87cfbe3009dc4ba8dc13f4ef266fd46ce8d5dfc81a8d17524d01c
C367 | sha | T5\cl_mainline_k2_20261221\CELLS.tsv | edffd25f5452514ce57d950c3e30aa26fd3b95a3bf089a95643ab9d52f65418c
C368 | sha | T5\cl_mainline_k2_20261221\source_checks.py | 37311410d54e446798084c3f9c49b778261ecd6895099aff6b8cf03ebc81ca00
C369 | sha | T5\cl_mainline_k2_20261221\SOURCES.txt | abf68f87d6c87008df8f4622ff82cf8e287dd97329c0b7a35b532127e66616f6
C370 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10293_10.4.42.241\meta.json | dfd2d87eb1b946ccd1f69e145d6f30fdc4ac811c1239afb281b1524b381b46e3
C371 | sha | T5\cl1328_keyan10\SUMMARY_CL1328_r2.md | 7e6dcb725b5c65bccd6939ac3ee5f1585a5c73164bed599b5a06023110f8aec1
C372 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\REPORT_CL989.md | bc7af27568c20dfe715a87a1c633373369dac90bfbbf04b51fe87c5a652d55a9
C373 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10297_10.4.42.241\stdout.txt | 29cb3027f450eda8f047b8d51c02ee9c8ecc7e0d5d4428edd4da8c0e0b8b22e1
C374 | sha | T5\cl1330_keyan10\records\return_10297.txt | 9782aa9bf6f4ea28fd2d7197989166f40cd29aa07402c48a65792203dcc89e52
C375 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139_collect07_progress_0140.out | e094d1450fc4652081f44f87014500b5aa1d95891f270ed79de5f4300e5ed2f0
C376 | sha | T5\cl1330_keyan10\records\return_139_07_progress_0140.txt | 36f3b6e091141ec250eb43a7127590ef4f1a1d2adc5347db1dc2b048f4943567
C377 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\parent30.py | 25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4
C378 | sha | T5\cl_mainline_registered_controls_20261220\REPORT_r2.md | 5f0dedfe397857a4ea66b6b9081186846d650c8c8001009b0cad2eb1a03d01ae
C379 | sha | T5\cl1330_keyan10\t1\HANDOFF_r4.md | b9c116e2ac5e58658474dfa1f9d00d3685a88f19517add75ff6f300b7a864f61
C380 | sha | T5\cl1330_keyan10\mt\primary30\CURRENT.md | 20859d2fb5947ba4545fe583706679d5997c11c4857f65f7b5041e395ad663c6
C381 | sha | T5\cl1330_keyan10\wf\paired_candidate.py | ae234bcbeae004b7d621152a12a70ef6837b8a82fc13e99d088cf5a8b0f9344c
C382 | sha | T5\cl1330_keyan10\wf\paired_fixture.py | 4b2e67caa2269b0ab75fb0566eb6e2b271c7b81a513de21abcb24dab90744f3c
C383 | sha | T5\cl1330_keyan10\records\paired_fixture.txt | 26087fcc0b0cf6fd55a670f88560fb76e7c0b43c1e98bc44185c1dc52d096d74
C384 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\s5_adapter.py | d734646ce605329b689bb598e2eedde6e835b8aea85d824c8f0707077425f6a4
```
