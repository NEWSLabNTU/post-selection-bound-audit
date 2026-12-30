# Wayformer WOMD W05–07 两批读前方法与字段核对 [C1][C3][C23]

Tier 1 - 本件只确定方案和读法。两批均未执行。本件不签发访问、保管或计算权限 [C1][C3]。
Action: none

## 0　结论与原据 [C1][C2][C3][C6][C7]

**有条件足够。** 如在原受限域内同时具备同一最终场景表、三颗原账本及每颗两档扰动全账本的带键 Top-1 ADE，场景、动作与弃权可辨，且共用抽样行能逐行对照，就能从标量重建方案 C 的全部入向收益和比值。无需另存模型概率、坐标、逐帧误差、逐抽动作、带符号向量或新增跨颗真值读取。仅保留扰动侧、原赢家在本颗的兑现、单颗均值、先前的比值或区间均不够。当前只证字段可以充分，实件是否齐全未核，现有手例程序尚不能据此执行正式读取 [C3][C4][C22][C23]。

派发与邻证的填后摘要、末行和七项逐行匹配，负责人第 1 答与本单范围相符。第 07 版与纪律 v4 沿用。04 第 234、557 行的原始安排是每颗一次。CL1018 第 23–32、40–42 行将主线与噪声分开，CL1304 第 29 行提出两批，本次第 1 答定下两批及允许留存的上限。此处只按新答改噪声分批和留存，主读不开第二遍。没有发现反驳本次派发理由的依据。v0.4 第 1 行与 CL1034 第 13–15 行表明所引原稿状态，只沿用有原程序及后续依据支持的模型适配，逐字句按下文引用定稿，不以草稿本身作许可 [C1][C2][C3][C8][C9][C10][C12][C23][C24][C25][C26][C35]。

## 1　读次和支持先定 [C3][C10][C11][C15][C16][C17][C23][C24][C27]

|按 20261006、20261007、20261008 逐颗分别受理|本颗正幅集合与原幅序号|结果用途|
|---|---|---|
|第一批，每颗四件|N1 和 N1b 各 0.1 m，均为序号 0。N2 的 0.01、0.1 m，序号 0、1|小幅搜索与双幅重测。仅这一批按第 4 节读法 [C1][C3][C10][C19][C23]|
|第二批，每颗六件|N1 和 N1b 各 0.3、1.0、3.0 m，原序号 1、2、3|连同首批已核的 0.1 m 点按幅度作曲线，逐法分列。无新判词|

三颗完整时分别十二及十八件。每颗每批独立授权、登记和核退。单颗单批内所需打分只用同一进程内存中的同一份目标，失败保留原号。未获授权不得补取原账本、旧结果或跨批读。第二批不重取第一批正幅，不用第一批结果选择曲线或更改计算。原 #1–8、主终点和策略臂中同名 N1、N2 不变。每次使用前核本颗权重与原 S0、源窗表、冻结程序、P/T/U/K、零幅 R/V、构造核对、独立重算、所需正幅封存及正式授权。历史生产覆盖不证明本次输入合格 [C1][C3][C10][C11][C13][C14][C15][C23][C26]。

原全集按 scenario_id 的 UTF-8 字节升序从零编号，排除窗和无候选窗都保号。噪声流按 SeedSequence([20261117, 实验号, 原幅序号, 全集序号]) 和 PCG64，N1、N1b、N2 的实验号为 1、3、2，同窗同抽跨颗配对。仅核生产身份与顺序，不再造预测。原生资格及自车第 21–50 帧有效筛出最终集合，按原存储 superset_index 顺序对齐再连续编号。把场景键、原始全集序、件内行和最终行区分开。原录制号对应场景，连锚点与中心对象核到唯一窗口，禁止用哈希排序、列表到达顺序或车日配对。两批都沿同一正式资格及过门结论，不取局部交集 [C11][C15][C16][C17][C20][C23][C24]。

## 2　打分、对齐和跨颗计算 [C10][C11][C19][C22][C23][C24][C27][C28]

J 是六路原概率中首个最大者的前 30 帧平面欧氏误差均值乘 1000，单位 mm，原生中心系，保留计算精度。只用这一个 Top-1 标量，不用最小误差或概率加权列。用原 S0 与各合法替换之差 D(a)=J(S0)−J(a)，H=max({0}∪{D(a)})。仅收益严格为正才有赢家，正并列依次取较小换出槽、较小换入 ID 的 UTF-8 字节串。否则明确弃权，含 L=0。删除另对账，不能竞争替换赢家。下文 M 均按最终场景等权，真正弃权的兑现为零，不按动作条数加权 [C11][C19][C22][C23][C27]。

**N1、N1b 搜索（W06 小幅，W07 曲线）。** 有候选时每窗 31L 抽。N1 的 q=(o−1)L+r，槽 o 从 1 起，槽内 r 从 0 起。N1b 的每次 q 同动 31 个对象，角序 31q+o−1。各抽相对同颗原 S0 得有符号收益。逐窗取最高正部 P、全部抽的有符号均值与最坏损失 max(0,−最小收益)，无候选三项计零。逐颗逐幅报三个场景均值、ρ=M(P)/M(H) 及其带，N1b 单列。L≥1 上 P 对 H 的跨窗 Spearman 只报点。L≥32 另列 N1 每槽前 32 抽、N1b 前 992 抽的窗最大正部的均值及带，并列原 #5 同颗同窗含弃权 U32 与原区间，不重算或替换。联合位移为 √31 倍。第二批照同式，只展示 [C11][C16][C17][C19][C23][C24][C27]。

**N2 重测（W06 第一批两幅）。** 对每个目标 B 和 ε，原占用非自车槽后接候选，各对象一个方向，在该窗本幅所有动作复用。保留 S0′、全合法删除与替换的对应关系，D′(a)=J(S0′)−J(a′)，H′ 只取替换最大正部。a_X 为来源 X 的原赢家，按场景与动作身份查目标收益，保留负号。A、C 为 B 外两颗。设 d_X=M(D_B(a_X))，d′_X=M(D′_B(a_X))，h=M(H_B)，h′=M(H′_B)。每颗每幅只作原赢家到目标的方向 [C16][C23][C24][C27][C28]。

- R(ε)=d′_B/h′，两幅均报点值与第 4 节的名义配对带。H̄′/H̄=h′/h 只列点。原两入向 Q_X=d_X/h，T=(Q_A+Q_C)/2，S=(R(0.1)−T)/(1−T)。逐方向与原 #7 对齐，不把 #7 只报的点当作重抽行 [C23][C27]。
- 扰动两入向 Q′_X=d′_X/h′，T′=(Q′_A+Q′_C)/2，S′=(R(ε)−T′)/(1−T′)。两幅均列 T′、S′ 与带。只有 0.1 m 的 S、S′ 参与分支。列 R、1−R、T、S 及相应端点，1−R 的端点按 1−上端、1−下端换序。可列差值不作成分解释。严禁用目标重选赢家代替来源原赢家 [C23][C24][C28]。
- 另报可替换窗 H 对 H′ 的 Spearman 点，窗内替换 D 对 D′ 秩相关的定义窗均值及不足两动作或任侧常数的排除计数，同一最优替换数除全部可替换窗数（双弃权只进分母），全部可评分窗含 L=0 的原生绝对误差变化均值。秩与并列沿原包装。三档辅助计数的 m_mm 取原过门 07，否则最小过门号的全场 S0 均值乘 1%，边界归中档，不筛赢家，不进入比值 [C10][C23][C24][C27]。

## 3　准留字段能否闭合 [C3][C11][C22][C23]

04 第 207–234、400、406–411、557、606 行逐项对应如下。全部逐窗内容只能在服务器原受限域内使用。所列对齐依据应由原有已核绑定提供，不能把新增标识、独立名册、私表或逐窗收益文件自行加进本次留存 [C1][C3][C23]。

|所需量|准留值及独立来源|充分性与最小缺口|
|---|---|---|
|谁和谁对齐|原种子、权重、原账本或 ε、资格和门、场景和有序行对应。场景键包含在可核的逐窗动作键关系里。原窗表和逐颗状态用于逐一核对|同一最终表、每场景每来源唯一才足够。孤立行号、件号、裸动作号不够。缺时先补原域内可核的场景对应、名单及门依据 [C3][C11][C15][C23][C24]|
|原赢家和原入向|原 S0 及全替换 J，键中动作类、原槽、候选序、换出及换入物理 ID。正式完整空菜单仍有 S0。原动作表核合法性|可由原误差重建 H、赢家或明示弃权及带符号 d。只存原均值、正部极值或原本颗赢家兑现无法还原别颗动作。最小需可核原动作标量，或等价的完整原赢家与弃权、逐窗 H 和两入向原兑现依据|
|两档扰动|各档 S0′ 及相同键全替换 J′。原、扰动两侧删除另留作包装对账|同一目标逐场景查 B、A、C 三个原动作即可求 d′ 及 h′。完整网格才能验错绑、算秩和重选一致率。仅 R 或按幅各存一个赢家不够 [C3][C16][C19][C23][C27]|
|权重和带|原评估场景等权、两入向各半。第 r 行场景重数为权重，按原共同矩阵在域内分别累计各自分子分母，按目标、来源、幅度、量和行序对应|每抽先作各比，再作 T、T′ 和 S、S′。保留抽中重复，不能把不同抽、不同方向独立排序，也不能平均逐窗比。若只剩点或分位端点，缺同一重抽行的分子分母或可从带键标量重建它们的原行序。无需另存概率或每窗重数表|
|跨批曲线|沿同颗同窗原 H 和 S0，首批 0.1 m 已核准汇总与次批三点并列，U32 用同一原行|两档 N2 均在首批，第二批不参与任何 N2 还原。不依赖跨批保留真值或全预测。原 H、S0 或原 U32 无授权来源时留缺|

每颗每批只在进程内计算。首批三颗均交状态后才做可用来源的跨颗联结。每个来源每个期望场景须恰有一个原赢家或可核弃权，核验分母为共同合格网上未弃权数，错配数须零。允许从完整键和标量在受托进程内重建，不需另存赢家文件。若原主读没有可获准复用的原全动作标量，首批必先明确原侧从何取、是否可在该次同内存生成。没有证明就留缺，不能事后重开。现有 consume28i.py 第 147–169、210–239 行接外给赢家、核位置和物理键，未核该赢家的原收益资格，也没有另两颗原赢家查目标、共同抽样和逐条判读。其合并均值不能顶替上述比值。真实接入还缺原身份与资格绑定、每颗每批单独的持久记用及这段跨颗计算，独立手例不证明实物和正式实现 [C3][C4][C5][C10][C11][C21][C22][C23]。

## 4　带与写法固定 [C3][C10][C23][C24][C27][C28]

按 04 第 209、213–217、394–411 行，n 为最终场景数，PCG64(20261115) 先取形状 (2000,n) 再用同发生器取 (18000,n)，均为 [0,n) 整数。核首段与冻结索引逐项相等，并核普通入向比逐抽一致。每行同一抽样、同一重数、各量各自支持。逐颗均值类、占比、排除计数和规定比值用 20,000 行线性百分位 0.00625 与 0.99375，标名义 98.75%，假定场景独立，只含固定权重的场景波动，无多重校正解释。第 2 节明确的只点项与三颗算术平均只列点，先逐颗算比值再平均，不用跨颗分子之和除分母之和。小格单位 ≤4 只列数目。原 #5、#7 不换带 [C23][C24]。

任何一次必需重抽空支持、分母零或非有限，对应带 NA，保留有定义的点。h 或 h′ 为零，该侧自迁移均值须为零，自迁移比不适用。h=0 且 h′>0 时 R=0。h′=0 时 R、T′ 及依赖量 NA，h=0 时 h′/h 与原入向比 NA。T 或 T′ 等于 1 时对应归一化量 NA。其他核账失败停。缺来源不改用单向。先报三门及缺失对，任一未过则两项读法不适用，只列通过颗可得数，无三颗平均。明示原因的输入缺失只使依赖量 NA。意外缺键、重复或错绑任一幅触发完整性停止，保留未受影响的数和失败计数并标第 10 项不完整、不作判读，负见证只入失败记录。若故障牵涉原侧，相关搜索也须等裁定。不丢行、不补零、不重读 [C23]。

论文句按下列行号原文选取。所有比较用未舍入量。无预设 WOMD 数值预测，次批不出判词。只交获准汇总与行政回执，绝不带回逐窗量，不存坐标、逐帧误差或小格分位数 [C1][C3][C23][C24]。

1. 搜索仅 0.1 m，两法三颗六带全齐才判。任一法三下端均 >0.50，按 v0.4 第 157 行的 31L 句写明达标方法，两法均满足分别指明，并列另一法数字。仅 N1b 高时加第 159 行 √31 限定。否则六上端均 ≤0.20 用 04 第 252 行。其余或缺带只报数。对齐版不出判词 [C23][C24]。
2. 重测先验零幅 V 和每颗 R(0.01)≥R(0.1)，必需点缺失或前提失败即停查。完成双方入向及完整性核验后，只看 0.1 m。任一 S 或 S′ 带上端严格 <0 即依 06、07、08 同颗先 S 后 S′，逐见证用 04 第 284、286 行诊断句并查因，其他带缺失不掩盖见证。无负见证且缺必需带只报数。六带齐则依次为下端全 ≥0.80 用第 290 行，全 ≥0.50 用第 294 行，全含零且上端均 ≤0.20 用第 298 行。其余只报数。0.01 m 的 T′、S′ 只描述。不得据此改判主线 [C23][C24][C28]。

## 5　前提与扫描 [C7][C31][C32][C33][C34][C35]

本单是纸面逐项核对，无数值验收、合成或正式操作。Codex 记录 1–8 按公用前缀、长度和正文还原，逐项行政来源见 files.json，审计脚本及原输出另附。编号 2 前的 JS 数组闭符漏写使指令未进 PowerShell，核原状态后仅补闭符。两处长显示截断已按原行定位，未缩减比较。已扫描这些命令，无破坏或现场动作。无应到未到的本机指定文件。未覆盖解释器和历史依赖内部、另一单或随后文证工具。随后仅新建日志、索引、审计、交接件和旁证，运行本单行政审计与文证核回，无模型、研究件或服务器动作 [C31][C32][C33][C34][C35]。

## 6　统筹核收的版本说明 [C40004][C40013][C43322][C43352][C43354][C43355]

台北 2026-12-28 22:37。本件用于接替原岗修订稿。第 5 节记录原岗工作。依据本轮原答和原表，W05 是分批及入口，W06 是第一批，W07 是展示。第 27、29 行原题注有误，按第 16、17 行原有分组纠正。第 31 行据 04 第 406、407 行明确配对带归属。正文其他行、公式、判据和原始凭据不变。本次仅定方案，实物对应与实际权限均未核发 [C23][C40004][C40013][C43322][C43352][C43354][C43355]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_W05_TWO_BATCHES_28I.md | ed98a2c4af4376426f2a418e1a47847a93f1f01056f7bcf20b4967100a08b84f
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_W05_TWO_BATCHES_28I.txt | dd2c8bcad154d7cd0a1efe2678e11d7632c57304332984a4866b34f469edad57
C3 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_28i_q1.txt | dc724b5cae83fce47fc3eee772f50357611356d2236a6c74429e284a7fd6f1b1
C4 | sha | T5\cl1328_wf_origin\aux_28i_boundary\HANDOFF_W05_INDEPENDENT_28I.md | 4e6ec8ee4b9241bf56112e80adfb7397c6f2f6fe284c8b6e181768e6d433b19f
C5 | sha | T5\cl1328_wf_origin\aux_28i_boundary\CLAIMS_HANDOFF_W05_INDEPENDENT_28I.txt | 6a3e3061cd921e967bab4d2ea102b3a6a2c1b9c469260baef91daf86dcd11a5c
C6 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C8 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C9 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_28i.json | 86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311
C10 | sha | T5\cl1304_keyan10_execution\wayformer\SIGN_WF_TRAIN_CL1304_r2.md | 10d8ffe1548f24f7c3cbe124261565ce49fab0a919edf5bffcf1bb33f152fc32
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988
C12 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a
C13 | sha | T5\cl1328_wf_origin\aux_W05_28h\HANDOFF_W05_28H.md | 1030b60a7e49afbce8d65cc49fc31adc489746085c485212942cdfe7a25b3e2d
C14 | sha | T5\cl1304_keyan10_execution\wayformer\RECEIPT_WOMD_CL1304.md | 3e29ab2039fed9aacca9c1d9db233be1e13d66c6cb34d9f6d381852a3fe7ab2d
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_frozen.py | 8c117da7112aa53bcbf3a0bd423e0b6940f74932e6b4d70f0a6a90d5ac5d27ca
C19 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\aw2_keys.py | d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca
C20 | sha | T5\cl1328_wf_origin\aux_w05_index28\window_index.py | e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a
C21 | sha | T5\cl1328_wf_origin\aux_W05_28h\symbolic_w05.py | 7b8e5b4a62cda53dd27e8445420e6a1fe927aafddb2b0df95cf7a4b74d296e3e
C22 | sha | T5\cl1328_wf_origin\aux_28i\consume28i.py | 7f794ab5ccfbacbb79ca403f575b9524d3c91be4a1658856c7c66f40676cd9e2
C23 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C24 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e
C25 | sha | T5\cl1034_wfwomd_module_v0_4_freeze_start\FREEZE_START_CL1034_WFWOMD_MODULE_V0_4_r2.md | 3cd7d7d712387b7e7ff312cbbb50936670dba086d4ed40106610afae7168ca79
C26 | sha | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4
C27 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C28 | sha | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504
C31 | sha | T5\cl1328_wf_origin\w05_plan_28i\records\scope.txt | 6d0fb5db7403fd90cacb104982614087b750f48b855a7d9b6d1215355861ddd7
C32 | sha | T5\cl1328_wf_origin\w05_plan_28i\records\log.json | f599515d96b7ce205d81198e1dcc5f4cd7e1c5e1286505dc550f28929ff67c06
C33 | sha | T5\cl1328_wf_origin\w05_plan_28i\records\files.json | 2b7757bcb5ff753119e79bc269b3631eeae369100221f575e4d209a18ebbd9cd
C34 | sha | T5\cl1328_wf_origin\w05_plan_28i\audit.py | d7543e92e541830353fe940cfaa7d0e1328a9e0694217ac0eb693cfcb5ce3118
C35 | sha | T5\cl1328_wf_origin\w05_plan_28i\records\audit.txt | 098878a22804f1ede3090ae199207a38fa1e97195fc3d0973c3e6e4295e0cb82
C40004 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r11.html | 42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42
C40013 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C43322 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_28i_q1.txt | dc724b5cae83fce47fc3eee772f50357611356d2236a6c74429e284a7fd6f1b1
C43352 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_DECISIONS_28I_r3.md | 6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77
C43354 | sha | T5\cl1328_wf_origin\w05_plan_28i\HANDOFF_W05_TWO_BATCHES_28I_r2.md | d8dbb9b009ab09643fc92fd420b663a6b48d877fa95c007b4ac584694674fa15
C43355 | sha | T5\cl1328_wf_origin\w05_plan_28i\CLAIMS_HANDOFF_W05_TWO_BATCHES_28I_r2.txt | 5f36d009cdcf4a129f88bfdef28064233a120c529b8418900069b13ac54bd4f2
```
