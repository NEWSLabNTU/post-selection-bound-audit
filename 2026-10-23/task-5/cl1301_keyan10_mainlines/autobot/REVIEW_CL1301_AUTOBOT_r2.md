# CL1301 · AutoBot 多对象 · 批摆放能否改变两项论文对比 [C300]
Tier 3 - A mistaken interpretation could affect an irreversible read. Hold execution and preserve the evidence.
Action: none

科研（10） · 2026-12-15 21:25 台北 · 研究协调审查稿 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis [C491][C492]

## 科学结论和适用域

在相同历史信息下，选择相对于已做一次输出修正的 N6 还有多少增量？允许换多个对象比一次换一个又多多少？现存核查能支持“同菜单原序抽核复现，单换决策复现”，不能把不同动作、不同批次的输出差当作摆放误差。建议先把需要排除的解释定为“连可选动作、出手和组合都允许改变时，执行差异能否改变两项收益”。按这个目标只选下面全菜单方案。当前是无标签设计，无实测摆放误差、无留出结果、无执行许可。WOMD 多对象沿用已结判读。[C141][C100][C122][C131][C300]

## 查明到哪一步

- 单动作。A23 第 10–15、127–133 行与 A21 第 11–22、42–44 行给三次作业及头，A24 第 69–74 行有启动设置，A25 第 77–99 行每窗按原动作次序连续取最多 128，不补尾。实际每行的批号、行位、陪行可由窗内动作序号整除和取余复原，旧回执没有逐批设备跟踪。[C123][C121][C124][C125]
- 组合。A26 第 6–16 行约束代码，A22 第 32–55 行记录子进程 241118。A30 第 99–115 行按窗将通过阈值的多换键排序去重，A31 第 163–201 行分别提交原序抽核、错接、组合、随机删除，A29 第 107–134 行每个请求独立构造和切批。因此实际组合是每个有效系统窗一批，大小为不同组合数，范围 1 到 3。单换直接用原账。旧文件保留选择、预测增益、出手、前 30 帧首选轨迹和最终输出等，不能从它补出组合全部模态、分数或可靠历史首选编号，见 A31 第 203–237 行。[C126][C122][C130][C131][C129]
- 实际绑定。三颗均在 241，逻辑 cuda:0，逐颗检查点摘要对应，epoch 100，Torch 2.11.0+cu128，CUDA 构建 12.8，highest 和确定性记录相符。单动作有 cuDNN 91900，组合记录未列。单动作启动设置可见卡与 CUBLAS，组合有 PCI_BUS_ID、可见卡和隔离参数。挂载设备节点、开跑前容量和序号都不足以证明进程落在同一物理卡。A32 第 209 行、A33 第 17–42 行、Q03 第 28–56、94–114 行和 A29 第 88–95 行分开看。[C1304][C121][C122][C123][C124][C129][C132][C133][C303]
- RECEIPT_SEARCH 按文件列出命中位置。所查旧材料未找齐两次前向 PID 到 UUID、实际装入库的路径与摘要、两项 TF32 实值。启动配置、包版本、检查进程和今日机器信息都不能补历史进程事实。若原执行方另存同 PID 同起始时刻的记录，只补缺列。[C1306][C1304][C1301][C100]
- 每系统 500 窗原序全动作抽核，合 1,012,316 行，轨迹和概率逐位一致。各系统 4,817 窗的单换复核不能验证组合摆放。不要把错接、随机删除算成目标重放。旧子进程汇总 1,143,632 行中，另有随机删除 36,729、错接残差 67,878、实际组合 26,709。残差按总数扣除其余三类推得，非独立读到的计数。[C1302][C1303][C1307][C302][C122][C127][C131]

## 配对核查设计（另签才可实施）

用 H 表示原件，O 表示按旧摆放复原，U 表示统一每次一行。H 永远不覆盖。对每颗同一进程、同一物理 GPU 和模型，按系统、共同支持窗、规范动作键配对。键含原行号、槽、候选、删除或替换、组合成员，贪心加入顺序另存。先复原 O 的批长、序位及全部陪行，U 只去掉陪行并置于首行。完整输入指适配器转换后真正送入网络的逐行张量，逐项核对象、掩码、地图、目标索引、归一化、形状、类型、轴序和数值字节，另记步长、批维和内存布局。单换走两条构造路径时也要相等。行内容不等即拆为输入构造问题，不计摆放效果。[C125][C129][C303][C130][C300]

在同一次拟议作业内保留 PID、开始时间、物理 UUID、驱动、检查点、代码和依赖摘要、运行中已载库、autocast、数据类型、矩阵精度、两项 TF32、确定性、CUBLAS 设置及 CPU 校正参数。O、U 交错处理，原批长已为一的同键是自然对照。输入相同只把 O→U 称作整体批摆放敏感性，不能细分批长、行位和陪行的独立作用。H→O 报历史锚复现误差，H→U 报整体偏移，不用后者替代 O→U。组合锚只核旧有字段。若 H→O 不复现，单列差异，不能归因历史 GPU。[C303][C121][C129][C131][C1304][C300]

| 层次 | 必须分开的读数和分母 |
|---|---|
| 数值 | 单动作与组合按系统、批长、行位、类别、k 分列。逐动作六路轨迹和分数逐位差、最大绝对差、逐模态前 30 帧平均欧距及峰值。保留全长检查。按动作均值、每窗最大值的窗均值和总体峰值分别报，组合去重行与按 k 使用次数分开。[C125][C129][C1303] |
| 首选 | 统一原始顺序首个最大，列并列、前两名差、编号切换、同号漂移、异号同轨及实际首选轨迹变化。分数变化不等于首选变化。旧组合 H 仅比较可见轨迹。[C129][C131][C130] |
| 出手 | 每臂从各自 S0 重新生成 F0 输入及 N6 修正，开发参数、λ、τ、共同支持和缺项规则不变。另算 S 及各 k 的预测增益距 τ、出手四格、多换长度、停步及未出手回落。严格大于才动。按全部窗和有机会窗各报，禁止删不动窗。[C130][C140][C131][C307][C142] |
| 组合 | 另列首步改变、首个分歧步、同集合异序、同长度异成员、长度变化和最终组合键变化。组合选择来自单动作的贪心近似，真正组合前向影响落地轨迹，不回灌选择。新选键在 U 补算，旧键也保留 U。不得插入 O 改写原批。新键无旧批对照，单列选择效应。[C140][C130][C131] |

先固定选择，比较 O 与 U 的同一旧键。再将 U 的旧键输出与 U 自身重选输出相较。两段分别反映固定决策的数值偏移与重选后果，不能把两条绝对距离直接加成净效应。若 O 自身选择已偏离 H，用 H 固定选择的 O 作桥，单列历史复现缺口，未定义的 O 新批不声称已观测。[C130][C131][C307]

## 无标签能证明什么

令 D_j 为同窗同系统下两个版本最终送评轨迹前 30 帧欧距的帧均值，以 mm 计。须用实际的修正、出手、回落和重新选择之后的轨迹。若 G 为损失 B 减损失 S_k，欧氏距离反三角不等式逐帧给出 |G_U − G_H| ≤ D_B + D_Sk，B 分别取 N6 和 S。O 与 U 也可同法比较。两版内两臂均相同时差为零，可利用精确相消。若错误地只看未校正轨迹或固定旧键，此式不再覆盖策略变化。[C131][C142][C144][C307]

按原录制、车日、共同三系统和等日嵌套权重汇总非负右端，给两组各 k 点值偏移上界及逐系统结果。若所有参与对比的最终输出完全相同，则同一标签、同一统计实现的输入相同。上界非零时仅界定点值敏感性，不能判收益符号、是否越 Δ、两带端点或哪版更准。若将来需真值对比，先单裁目的、绑定、次数和披露，保留已封版本，不能借核查重开。[C142][C144][C145][C152][C416]

## 覆盖和预算

三系统 × 4,817 窗，共 14,451 系统窗，12,243 有替换机会。全单动作账 9,419,724 行。k 为 2、3、5 时多换使用 8,860、9,160、9,439 次。贪心停后增益重复，已选前缀若再次使用只算一次，故新增长度二、三、四或五的键分别 8,860、8,944、8,905，合 26,709，扣重复 750。逐颗见 SCALE、逐 k 见 ARMS。[C1301][C1302][C1303][C1307][C122][C140][C130]

- 只答固定选择。U 为 14,451 个 S0 加 8,260 个实际单换与 26,709 个组合，共 49,420 行。O 为覆盖这些目标的 14,451 至 22,711 个完整单动作批，加 9,439 个组合批。固定出手和动作，按原参数计算修正。只能排查已用输出，不能排除竞争行变动引起重选。[C1302][C1303][C1309][C1310][C308]
- 推荐全菜单重选。O 重建完整单动作原批及 9,439 个组合批。U 基本量 9,446,433 行，另按新选而未覆盖的键补 0 至 36,729 行。实际新增键数未知。两种范围互斥，不叠加申请。[C1302][C1309][C1310]
- 单卡串行考虑，时间单位 ms。固定范围按各类调用数乘平均时间，相加除 3,600,000。全量 O 的单动作沿用 14,721 秒墙钟代理，其余逐类计。假设单动作原批 200、组合原批 20、统一行 10 ms，固定约 0.99–1.45 卡时，全量约 30.38 卡时，新增键至多另约 0.10 卡时。U 每行每增加 1 ms，全量多约 2.62 卡时。另加未覆盖的读写、加载、审计和等待。三组情景见 COST_ADDENDUM，均非测速、申请额或上限。旧 5.05 卡时混合了单动作墙钟与整个组合子进程，后者含抽核、错接及其他工作，不用于新预算。[C1309][C1310][C1305][C1307][C123][C122][C300]

## 唯一下一步 [C300]

先裁全菜单或固定输出的证据范围，建议前者。卡位在 MTR 06 实际释放后顺位优先，未预约。另件明确允许的历史无标签缓存、动作字典及输入构建件、三颗权重、旧单动作账、原选键及已封输出的只读锚、校正与策略参数、共同支持和分组权重、限域新输出及保管、卡时与前向。若锚的保管规则不允许再次打开，H 只用既有回执，O→U 单独报告。用途、文件访问、前向及后续评分均未随本稿取得。[C300][C416][C152][C121][C131]

## 原件定位

行号从 1 起。短码与文末 SHA-256 声明的对应关系如下，T5 为本机项目根。

Q00 [C300] · H91 [C491] · H92 [C492] · A41 [C141] · A00 [C100] · A22 [C122] · A31 [C131] · A23 [C123] · A21 [C121] · A24 [C124] · A25 [C125] · A26 [C126] · A30 [C130] · A29 [C129] · X04 [C1304] · A32 [C132] · A33 [C133] · Q03 [C303] · X06 [C1306] · X01 [C1301] · X02 [C1302] · X03 [C1303] · X07 [C1307] · Q02 [C302] · A27 [C127] · A40 [C140] · Q07 [C307] · A42 [C142] · A44 [C144] · A45 [C145] · A52 [C152] · H16 [C416] · X09 [C1309] · X10 [C1310] · Q08 [C308] · X05 [C1305]

```claims
C300 | sha | T5\cl1301_keyan10_mainlines\REQUEST_CL1301.txt | ddcee5e6fa31ce272cf1f11dbf7e664cf734bdef491db4987d5f93eaf6b1b840
C491 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C492 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C141 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C100 | sha | T5\cl1294_autobot_service\REPORT_CL1294.md | 8601964c419258a8b4a3da8b204dd35ffe4f5df4f819e47e9bc15e226bb84f32
C122 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\SUMMARY_a1.json | c4ea34986b093bfb429e77e344a8e49390309f8c688ddf75ee40c9a74234e796
C131 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_prelabel.py | b0b47e51338bd8196dcba36c3ef74fc972db330b23ba985a00ebb13b62ece4dc
C123 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | dd38b1bee51b4434b103090d92172777ee42893a408f4ce1cf33ae4c3f01a074
C121 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\H1_READONLY.txt | 461ab5454ae5dce97a88108256c3767b4a50a973ac4f43c85def8d4a4f89a336
C124 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | f0c0d73afa8075d17105248c9efa09bbc1f3b16a54238541cc12081811707fd3
C125 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C126 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\P1_START.txt | f81fc9a79ae53d279e670cf9335858892ca464eb9ae472d7b6a21d2ed1e59377
C130 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_core.py | cb7279aa0fae83d1271e92048dd74911dfe4994f01df1cfb88d89e20268b5cb0
C129 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_child.py | 3d58f6b58b725033baa2989f91cf5f6970fd6a254660a521fb5655407299025e
C1304 | sha | T5\cl1301_keyan10_mainlines\autobot\ENVIRONMENT.tsv | 4018fcc79ec3defd947b722e89514fe5089d3b2f0a8bba6fbe09b637bd07de12
C132 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_common.py | f3d6c0d5fa915f66c881dd671d3697b759a699796f79b26f08870afe7603408b
C133 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_sandbox.sh | f232d4f50de76c2130aa4a156f3de8299e08842e51a702c0e1a0cc2d9334b116
C303 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C1306 | sha | T5\cl1301_keyan10_mainlines\autobot\RECEIPT_SEARCH.tsv | 4c44766438c4f56aaddc084e034f783d877e9f3e36317c01e2542c420eafb4e1
C1301 | sha | T5\cl1301_keyan10_mainlines\autobot\coverage.py | 8507896c9fb137b3e7a4025244f35d1d01a8835570b6d6adbd61a9e52742d4db
C1302 | sha | T5\cl1301_keyan10_mainlines\autobot\SCALE.tsv | 1725728c4b22e67ebc166283ae0563331ae1e3567bf2e485aafdad57cc68b6d0
C1303 | sha | T5\cl1301_keyan10_mainlines\autobot\ARMS.tsv | 7ce236bf9516d69210a469ee615824cfce9139d6cdb188543d93689d8df81d93
C1307 | sha | T5\cl1301_keyan10_mainlines\records\coverage.txt | 7fd0715a4101761061ffd97cf0c9541a845d8617d547096053797643e58fb60b
C302 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_pool.py | 4e636438b52f54e2d13cbdb6b5f55745b5740126c45f73bb38092314f397a70f
C127 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\P1_END.txt | 3cd607aed54cff24a7f858f5026a9aba8f0aa0d7c67d638ab9870ed400f3da36
C140 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\cl1005_core.py | 4bd5962d8070742bd8bf9eb389ae7df68d7370163b019cf241fd49084a8abae4
C307 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\actions.py | 32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4
C142 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C144 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_glue_rehearsal\join_build\bound\postlabel_analysis.py | 37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e
C145 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_glue_rehearsal\join_build\bound\day_bands.py | 6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4
C152 | sha | T5\cl1225_owner_q6_and_boundary\DRAFT_CL1225_CL1208_Q6_AND_SCOPE.md | 9e342039cd208910345f6b08f4a67541b65c30adc82da0bace5ef6dab89c12c5
C416 | sha | T5\cl1235_q6_owner_record\OWNER_CL1235.txt | e54b331e8bd5579c1d7c632c65e3ea0a4a926deb00aa54cda355d00fb0d2cc98
C1309 | sha | T5\cl1301_keyan10_mainlines\autobot\COST_ADDENDUM.tsv | 55ca66eb72c724fa89ff90d69312a91342738b6652f54178d6ac8e180fc16dd3
C1310 | sha | T5\cl1301_keyan10_mainlines\autobot\fixed.py | 5457fcdf3d9da38754f514f5cde8df352d018b2f8c302b0fd3060222ab6048f6
C308 | sha | T5\cl1301_keyan10_mainlines\records\fixed.txt | 13c877695104f8e84480664ed16b7f2293eab5fa5b8eb3b032f4138156a55ca5
C1305 | sha | T5\cl1301_keyan10_mainlines\autobot\GPU_SCENARIOS.tsv | 65fbc1ce3ee87d10b90a139650ab5e1830f9804b7cbbe23fe677285a288c9278
```
