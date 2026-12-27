# 科研（11）｜AutoBot 与 NDPNet 的速度分组和两种回退对照

Tier 2 - 若分错组、漏减校准增益或重抽错配，会误判替换相对修正的优势。先用手写数组查这些错误，真用前再核取数依据 [C01][C04][C11]。
Action: none

**交付结论。** 只交本机数组归约及合成证据。原计划六行，首次本机核对退出 0，276 项观察相合，含文件身份和错例检测。两格的实际组间差、配对带和回退收益尚未计算。当前不能写优势集中于哪一组，亦不能由增益推测出手 [C25][C26][C28][C38][C39][C42][C43][C45]。

## 第 0 步

先核派发相邻回执原字节、末行 RESULT: PASS、填时后摘要和正文原字节，均符。随后核便条、事先页、原对照稿及统筹意见四对原件，事先页用 _2 回执。共五对。第 0 步原始观察和预期见 records/dispatch01.txt、records/sources01.txt [C01][C02][C04][C05][C09][C10][C11][C12][C17][C18][C21][C22][C23][C24]。

便条 L37–42 的优先顺序与派发一致。旧乙部十层不等于两组在同抽号内的配对差。事先页 L27 的解释按统筹意见 L9–11 收窄。旧两格属事后对照。第三格的首读、脚本、造数和开读时点不在本岗。未见本岗范围内需改变科学定义的冲突。AutoBot 的 W2 来源与 NDPNet 不同，下面分列到能证明的程度 [C01][C02][C04][C06][C08][C11][C13]。

## 一　真用前最小所需表与边界

下表是源字段和归约输入的对应。仅据历史交付与程序静读。标明文件名用于确定来源，不据此打开文件。若原域已有完整合规窄表，优先核其身份、授权和与旧口径的一致性。否则下列任何新增提取均待明确另批。已有聚合表只能提供历史核对依据，不能恢复逐窗配对、精确切点或新分组带 [C04][C06][C08][C11][C13][C14]。

| 归约必需项 | AutoBot 原来源 | NDPNet 原来源 |
|---|---|---|
| 键、折、可换位 | ARM_GAINS.csv 的 scenario_id、fold、replaceable。按旧规范场景序对齐，三颗同键同折同可换位 [C06] L379–395 | 旧 actions.jsonl 的 id、index、fold，旧可换位由 outside 非空确定。只需已核可换位，不向归约端交动作或候选名单 [C06] L275–307 |
| 速度，米每秒 | FEATURES_WOMD_HISTORY.csv 只留 scenario_id 与 v0，原 CSV 零基第 0、5 列。拟合特征 ALL_NAMES[4] 和 common[:,4] 的 4 不可当 CSV 下标。前后核原件摘要 [C06] L112–124、603–617、1068–1077，[C08] L17–29 | k31_a.jsonl 的 id、fold、speed，按 id 对齐并核 fold。一窗一速。前后核原件摘要。即使旧两格速度曾相合也不借另一格的速度、可换位或切点 [C06] L110–111、584–600、1054–1055，[C08] L29、34–41 |
| 校准基线 B，毫米 | 同一 ARM_GAINS 的 C_eval_minus_S0_mm [C06] L389 | 同一 F0-29 下的 C_eval，不能用另一视图 [C06] L287–300 |
| 相对原生的四臂总增益，毫米 | S_F0_total_mm、N6_F0_total_mm、CG_F0_total_mm、C_F0_total_mm。来自旧臂名映射与总量取法 [C06] L99–104、369、397–398 | F0-29 的 S、N6 和 other_totals 中 F0 的 CG、C 两键，完整键为 CG 与 C 各接竖线及 F0 [C06] L99–104、295–300 |
| 旧增量锚 | S_F0_increment_mm、N6_F0_increment_mm。W2 由这两列相减，旧程序本段未读独立 W2 存列 [C06] L393–419 | 同一 F0-29 的 W1、W4、W2 三个原存值，逐颗逐窗对回 [C06] L300–308、336–342 |
| 原资格、次序及抽号 | 旧 SEED_AGGREGATES 的 gate.pass。另需此次可用名单、规范窗序与同一抽号表的独立身份 [C06] L350–366、864–880、893–898 | 原 seed.json 的 gate.pass 和 bootstrap.sha。旧聚合以上述模型的首颗 id 序为规范序，键集、次序、折分和抽号表须一起绑定 [C06] L261–266、864–880 |
| 仅在另议出手判读时才需 | S_F0_action_row 非负可核 S。旧 N6 非零代理和汇总计数不证明逐窗位，CG 原位未证 [C06] L390–422，[C09] L53–55 | S_abstain 与有据的 N6_abstain 分别取反。缺位不拿非零补。CG 原位未证 [C06] L301–306，[C09] L53–55 |

各臂统一用总量减 B，C 是不带门整段修正，CG 是带门整段修正，B 才是校准。逐颗核 S−B 对 W1、N6−B 对 W4，再核两增量之差对 W2。容差按旧乙部的 1e−3 毫米，首读逐格合同如有更细约束仍须核准。AutoBot 可核总量差对两存增量差，不能声称核到独立存档 W2。若真用强制要求独立 W2，需补明其既有出处或裁定派生对照的适用范围。四臂映射仍须以原字段来源验证，W 三式单独抓不到 CG 与 C 调换 [C04][C06][C25][C43]。

**授权边界。** AutoBot 原次历史表核对保留。后续在 formal_v1 该历史来源只准点名历史表一件，不能沿旧守卫再放入三份动作身份件。历史表授权不自动涵盖各颗的臂表或行政表，需用另有依据的窄表或另批。NDPNet 的历史输入和增量也各需原域取数权。两格均无须为本题新读标签、预测轨迹或私表全文，本次没有读取接口。P3 三档计数与 AutoBot 原存十层窗数分列，后者仍未核 [C04][C08] L10–11、23–29、232 [C13]。

### 各折分组

主分组按本格另外四折可替换窗的九个十分位切点定层。每窗只用自身外折对应的原精度切点，平手用右侧插入，等于第三切点就进余组。评价含不可换窗，最低三层与其余七层互补。固定分组另用速度严格小于 0.05，等号归余组。两套各报组数，不把最低三层叫作全体最低三成，也不把余组都称为行驶 [C02][C06][C08][C11]。

旧乙部表 B3-2 L108–117 的第三切点如下，单位米每秒。四位小数只供定位，禁作输入，另外八个切点仍以原表对应行为索引 [C08]。

| 格 | 折 0 | 折 1 | 折 2 | 折 3 | 折 4 |
|---|---|---|---|---|---|
| AutoBot | 0.0245 | 0.0144 | 0.0261 | 0.0230 | 0.0159 | 
| NDPNet | 0.0049 | 0.0018 | 0.0021 | 0.0031 | 0.0024 |

原程序按各格绑定模块求切点与层号。本机仅依其小例模拟线性分位与右侧插入，不证明与正式模块逐字节同值。真用需原折九点原精度或能重建的上述全体速度、折和可换位，复核本格绑定实现与旧层数。无外折训练支持或原编码与上述规则不一致则留待裁定，不换割点 [C06] L118、705–716、800–814、1061–1064、1083–1092 [C08][C11][C25]。

## 二　验收计划与本轮结果

按首次运行前固定的 [C38] 六行执行，v6 对原计划 37 项文件摘要均核符，回执 [C39]。脚本 [C28] 的 SHA-256 为 43f7ef77ae99fa2edce953b25d027f3833049b606827a1f55cf219e8ea91bbe0。从任务根执行 python -IB -X utf8 cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/check_speed.py --fixture-only。Python 3.9.13，NumPy 2.0.2，输入全为固定合成数组，无随机取样。候选和造数前后摘要不变，实核原始输出见 records/check_speed01.txt，退出 0 [C25][C26][C28][C42][C43][C45]。

| 原便条行 | 正例与单错对照，独立参照见计划同号行 | 本机结果 |
|---|---|---|
| 24 | 分组入口只收速度、折号和可换位。两格共十套九点与分数插值逐点对照。把等号下归或以增益分组会变组 [C25][C28][C38] | 主分组低组下标分别为 0、1 和 0、1、2、4。固定分组均为 0 至 4 [C43] |
| 25 | 两格各把一窗 B 单改成 0，另单改 W1、W4、总量和 NDPNet 存 W2。只替换 CG 列用独立结果识别 [C28][C38] | 漏 B 时 W2 都仍为 −1，W1 拒。两格换 CG 列均改变 D0 [C43] |
| 26 | 两组计数、组内均值和全窗贡献分开。用组内均值直接相加作错例 [C28][C38] | 原样本和合成抽号的计数、两项贡献及全窗差均相合 [C43] |
| 27 | 逐窗检查 CG、C 两类回退增量、总量与 S 减回退。错留低组、错退原生、错用另一臂各自识别 [C28][C38] | 低组示例的总量回到 11，错退原生为 0。余组示例的两种差为 1 与 4，不能互用 [C43] |
| 28 | 三颗先在窗内平均，重复窗按出现次数。错用固定分母、错配 D1、直接相减带端点或将三颗当三窗分别核 [C28][C38] | 首抽低组计数从 2 变为 3，D0=2，D1=11/7，H=3/7。固定分母错得 3，错配抽号使 H 变为 −8/9 [C43] |
| 29 | 旧两格用本次独立替身。表顺序单变、资格不齐和窗键错位均作拒例，门位与增量另外核 [C28][C38] | 错表、资格、错序照预定拒绝。出手而恰得 0 的位仍保留，错改为假可检出。没有本次真实门位证据 [C43] |

候选直接拒绝身份、三式等失配。固定分母、错误分群、调换修正臂等反例由独立检查器与手写参照比较识别。两类检查作用不同。出手位函数只演示有独立参照时怎样比，不能认证真实来源。没有原位也可用已核增量求速度分组差与两回退，不作出手归因 [C11][C25][C28][C43]。

**合成点值，均为毫米，与实际研究结果无关** [C26][C38][C43]。

| 格与分组 | 低、余窗数 | D0 | D1 | H | R_CG | R_C |
|---|---|---|---|---|---|---|
| AutoBot 替身，最低三层 | 2、8 | 1 | 13/8 | −5/8 | 13/10 | 6/10 |
| NDPNet 替身，最低三层 | 4、6 | 3 | 3/6 | 5/2 | 13/10 | 1 |
| 两替身各自固定阈值 | 5、5 | 12/5 | 3/5 | 9/5 | 13/10 | 1 |

每套分别核 S、CG、C、N6 相对校准的组内均值和带。D0、D1 为低组和余组的 S−CG，H 是每抽重算两分母后相减。令 p、q 为本抽两组频率，则 p·D0+q·D1 还原全窗 S−CG。R_CG=p·低组 S 均值+q·D1。R_C 用余组 S−C 替换 D1。直接逐窗式与加权式相合。归零作用于相对校准的增量，总量对应 B，拟合不动 [C01][C02][C11][C25][C28][C43]。

候选只接收传入的抽号，不重建真实表。旧程序对照为 PCG64 种子 20261115，前 2000 行接后 18000 行，同一生成器，表按连续小端有符号八字节整数取摘要。必须独立绑定旧表摘要与规范窗序，不得另抽或以候选自算摘要代替来源。合成五抽只验证公式。按原线性 2.5% 与 97.5% 分位直接求各列带，判读用未取整值。再添两次单组抽号后，D0、D1、H 各自有未定义抽则整条带缺。贡献用组内和除全窗数，空和按 0，相应全窗差和回退带仍有定义 [C06][C08][C11][C14][C43]。

## 三　尚未闭合

1. 仅有本机合成结果。没有实物授权、原域窄表、独立验真的窗序及抽号、逐颗原资格与精确切点的本轮核收。真用还需分别核本轮逐项来源、原读者容差、字段单位及受控取数安排。AutoBot 旧法 W2 的派生身份和十层原计数缺口照上文保留 [C04][C06][C08][C11][C13]。
2. 现候选只验三颗齐备的输入。旧程序按原资格取用，缺颗时本岗不自行放宽。新出现的无训练支持、原记录缺失、无明文的并列或其他缺组规则交统筹明确。已有右侧插入及缺抽即带缺的明文沿用 [C04][C06][C11][C14][C25]。
3. H 问低层相对优势是否更强，R 问让修正臂在低层退回校准后全窗谁更优。D1 含 0 只说明余组尚未分清。固定值分组单列，不能从 P10 直接推出固定速度规律。原最短距离补充按新便条 L46 保留 δ 均值，只读占比、交集大小与损失幅度，不以负号本身立论。其他工作仍依原台账 [C01][C11]。

## 前提文件节与命令扫描

- 前提 [C01][C02][C04][C05][C11][C12][C21][C22] 支撑第 0 步范围、第二节定义和第三节读法。[C06][C08][C09][C13][C14] 支撑第一节来源、守卫、各折边界及第二节旧归约。[C25][C26][C28][C38][C39][C42][C43] 支撑计划及合成观察。背景 [C03][C07][C10][C19][C20][C41] 只核身份或原交付顺序。没有从其他岗读取实物。
- 工具 [C15][C16][C40] 为文证程序与调用器，按设计只核绑定件。[C17][C18] 与 [C23][C24] 留第 0 步和原始比较。[C36][C37]、[C44][C45] 为本会话 Codex 自扫，原样附 records/scope01.txt 及 records/closure01.txt。连续覆盖 96820–97034、97035–97102 行的 24 和 8 次调用，97022 与 97090 命中词表自身。变量展开、原有纸稿、同一会话和规范的补录沿计划末节 [C38]。截点后新增本页、相邻回执与 records/report_gate01.txt。无远程命令、无实件目录检索，缺证按原稿边界列示，不推定文件不存在 [C04][C37][C45][N01]。
- 工程例外 E。原摘录 [C34]，首次错误转存 records/excerpt01.txt [C29]。原值诊断 [C33] 与 records/viewdiag01.txt [C30] 见整数加数组。差异和原因见 repair01/reason.diff [C31]。修订只把行号 97 装入数组，另名 [C35] 单次摘录 records/excerpt02.txt [C32] 退出 0，未调整科学判据。

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.md | e1f830ebff702ae8708097b10e9b4b8b418e616107bd2215b3920bb439d4fc12
C02 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C03 | sha | T5\cl_mainline_owner_20261226\OWNER_AGREE_PRESPEC_MTR_STATIONARY_1458_20261226.txt | eef134c9a58f035621ac4b138d670698d5036ac9acab4178a6f41af927d707f5
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_B3_SPEED_SYNTH_20261226.md | 2b5d1babe4d54ac4a6f8eee20c8a644863b4e84062f37c6dbd5bd29ac9ac98b3
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_B3_SPEED_SYNTH_20261226.txt | 3cef781b71e04c55f3750313ee4dc0657935be4089ef34e04a3c09017995935e
C06 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\read54.py | 7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb
C08 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C09 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\B3_CROSSWALK_20261226.md | e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0
C10 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_B3_CROSSWALK_20261226.txt | 38cf11eff1ac90a3a45139218bed7e45c276b10978b335dd8577d89783d0e758
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NOTE_COORD_STATIONARY_BEFORE_06_20261226.md | efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NOTE_COORD_STATIONARY_BEFORE_06_20261226.txt | da082a650d1c3c2f3a4f3cdb03ca5315bee1b8474bc88996186d80906d78c56e
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\TAKEOVER_RECEIPTS_20261226_r2.md | 195cba5bc8156b06031c919c6c0c3743a4de504845328d147b53318ffa4f0246
C14 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C15 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C16 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C17 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\dispatch01.py | 99f7ab7d5f3a3a528df1605dc8adc8cc42c704883b66a4fe86fa83dc7bf42ac4
C18 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\sources01.py | 8183449197e8a1e782e9a96c7ff0e0c43386238ccac3c4878753eefc957cb79f
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PAPER_RECEIPTS_20261226.md | f143aa195d23c233e5d7608f20936a41eb5da0c21b3ca5824ae673b0fa663ed2
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.md | b5b365fa7265dea9275d8cce2b12d7f1a9a755d81b7622c3752d3113c5922c10
C21 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.txt | 69ff4f28d68d763df4976bd0942dc4bbf657c9944dc262152a82e31fbc144cfd
C22 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_2.txt | 3ac1eaba2901637bf9ea82abad7821328b66b5107d6fe22c34e3bf70a55f9b4a
C23 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\dispatch01.txt | 55ecacf4dde69d6527024465274fc4cabe5b085e36c5083c134867b46ae35a73
C24 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\sources01.txt | 8def2a36f096dd52cc03b828f0baf999cd2c0e42f33c3d995979213db03ee43f
C25 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\speed_arrays.py | 1ab0e8c5a60a63f3afd7553b4b9ed599f5d7bc71ac3c63ea2155543b2a591686
C26 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\fixture.py | 0eb8ab82ed7d3c92f068f9443b35d94d0815fbe289aa806de4acd055f91ed3f2
C28 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\check_speed.py | 43f7ef77ae99fa2edce953b25d027f3833049b606827a1f55cf219e8ea91bbe0
C29 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\excerpt01.txt | 2be1689a04a4d1cbe16817b3dcfafcba8e2f676307d4822ae040bbf64a71ac78
C30 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\viewdiag01.txt | 6742e2e52d5db796fdfd153e7bdefe23f570b0eb2beaf9342011c32d30381de9
C31 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\repair01\reason.diff | 37d86a4489e6a1271cc9ffb2ea47444bcf8410595e5c513c427a6b24260a0768
C32 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\excerpt02.txt | 330737f7b382324c541b851a8a80a4098c318afa285363c664127bfd83c8f8b7
C33 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\viewdiag01.ps1 | 125966c0c444e9a15cacd9fb14724f570caaab8693c360ac8fe72d8d0fe438e4
C34 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\excerpt01.ps1.txt | 8c02a5a7b9bb32ccdf43372ff3c51a831d3d587af4324ea5b01d0daf5014d60b
C35 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\repair01\excerpt02.ps1 | d467e25661326db9749e58ec70581d25f9cc3122b2f3443c8faacf36e98a8ec1
C36 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\scope01.py | 71022c39e383506c3c5753495ae37a25c11a8fa8b405785bb4c2ea5011f59161
C37 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\scope01.txt | 66dac64df51bd4ff175ec2eaf7b76449107b1be982344fa737df79d31c5364ca
C38 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\PLAN_B3_SPEED_SYNTH_20261226.md | 95fbc772c0bde607a65daf09e6baad4234594edcf2e1a07f65a90878e51276e5
C39 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\CLAIMS_PLAN_B3_SPEED_SYNTH_20261226.txt | 647e05de583d76b97b0ec0fb606b6c6c98c22202f09b354cdcb04b3412f31f8f
C40 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\v6_speed01.py | 49c11a1290f4f58e1c292ea84f3402b603f6f3034c986c5a1720318e546a48b7
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C42 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\plan_gate01.txt | da5901085f0b4e808817e8d17fdda40799d0d489cbfa167065a293b03681b67a
C43 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\check_speed01.txt | cd8e6b700b65a1a7b029504888806cf798590a57dc702d7b2aec98dd74fe41b5
C44 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\closure01.py | d7d2adadf5f3c32d2ce61c9ad9e1cfd731b93e1abcea99157f5761bdc487ea8d
C45 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\closure01.txt | 198a5f8c37095b6ad8614a3c89eed52926dccd5f465839faf4d58c5d6a2b516d
N01 | nocode | 本轮分工、手写合成用例、工程处置与未核事项，不作研究实测结论。
```
