# 科研（11）｜第三批速度对照　两格合成验收计划

Tier 2 - 若组内分母或共同基线错，组间差和回退臂可能支持相反读法。在本机替身上先核，实际读取另审 [C04][C11]。
Action: none

范围为 AutoBot、NDPNet 的两套速度分组及两条回退对照，单位毫米。输入为同目录 fixture.py 的手写整数增量、非零校准总量、速度、折号、可换位和抽号。只核内存归约候选，输出新建 records/check_speed01.txt。不读原研究件、不运行旧入口、不占用站点，不改变任何原表、登记终点、首读或其他任务 [C01][C02][C04][C25][C26][C28]。

## 第 0 步

派发相邻回执原字节、末行 RESULT: PASS、填时后摘要与所给派发正文原字节一致。便条、事先页、原对照稿与统筹意见各自核正文和指定回执。事先页用末尾带 _2 的那份。合计五对。见 [C04][C05][C17][C18][C21][C22][C23][C24]。

便条 L37–42 调整顺序，先做两格速度，原对照稿其余项留原位。主分组与固定阈值并报，分组来自事后观察。原页 L27 的读法按统筹意见 L9–11 收窄，D1 带含 0 不能推出收益只在低层。低层优势与组间差各需本身带的下限大于 0。两臂可以同时一正一负，不能由区间判断出手。与本轮派发未见矛盾 [C01][C02][C04][C09][C11][C12]。

## 验收计划

每行脚本均为本目录 check_speed.py，SHA-256 为 43f7ef77ae99fa2edce953b25d027f3833049b606827a1f55cf219e8ea91bbe0 [C28]。同一脚本核固定的 speed_arrays.py [C25] 和 fixture.py [C26]。只允许 --fixture-only。独立参照由手列增量、明列组员、整数百分之一米每秒、分数插值和逐个抽号枚举求得，不取候选输出作答案。合成浮点比较绝对误差 1e−12，相对误差 0。原臂逐窗三式用旧乙部 TOL 的 1e−3 毫米，不以小例精度另改原约定 [C06][C28]。

| 原便条性质 | 同目录脚本，摘要见同号绑定 | 判据来源及应通过的例 | 单处错误例，独立核对须拒 |
|---|---|---|---|
| 24 分组 | check_speed.py [C28] | [C02] L17–18、[C06] L705–716、800–814、[C11] L9。只用速度、折、可换位，核五折逐点和全窗层号。低组下标为 AutoBot 0、1 和 NDPNet 0、1、2、4。固定组两格均为 0 至 4 | 只把固定小于换成小于等于，错收 5。另列用正增益分组、切点等号下归两种单错 |
| 25 臂与基线 | check_speed.py [C28] | [C06] L295–308、336–342、389–419、1003–1004。逐颗逐窗核 S 总量减 B 对 W1，N6 总量减 B 对 W4，两增量之差对 W2。NDPNet 取存值，AutoBot 以两存增量相减作派生对照，不称独立存值 | 只将某窗 B 改成 0，W2 仍相合而 W1 不符。另各改单列 W4、W2 或将 CG 列换成 C |
| 26 两组及贡献 | check_speed.py [C28] | [C01] L26、[C11] L17。每个抽号两组计数之和为 10，贡献 n0·D0/10 与 n1·D1/10 之和等于全窗 S−CG。无支持的组按空和算贡献，组内均值记缺 | 只把贡献换成组内均值相加，AutoBot 原样本 1+13/8 不等于 15/10 |
| 27 两种回退 | check_speed.py [C28] | [C01] L27、38、[C11] L17。对 k 取 CG、C，低组增量 0、总量回到 B，余组逐窗原值。逐颗核总量，另核逐窗 S 减回退、全窗均值、带与加权式 | 只让低组窗 1 保留 CG 的 −2。另例只把总量退至 0，或把余组窗 5 的 CG 换成 C |
| 28 先颗后窗、同抽 | check_speed.py [C28] | [C02] L16、19、[C06] L864–880、893–898、[C14] L167–204。逐窗先平均三颗，再窗等权。按有序抽号含重复重算分母和 H，逐列核线性 A95。第一抽 AutoBot 低组 3 窗，D0=2、D1=11/7、H=3/7 | 只把本抽低组分母固定为 2，得 3。另将 D1 改用第二抽，或用端点差、颗窗混池、错位键、错表，各自单错 |
| 29 造数先行 | check_speed.py [C28] | [C01] L29、37–38 和 [C04] L9–13。旧两格仅用本地新造数，核模式、输入模块来源和前后摘要，不调用第三格造数或实件。逐窗真出手位仅作有独立参照的小例，增量 0 仍可出手 | 只改本轮合成抽号表顺序而保留原钉，身份应拒。独立另例只将一个真实出手位从真改假，增量仍为 0，须检出。真用前须另核实物及授权 |

### 纸笔参照与缺组

十窗按 a 至 j 排列。折号 0 至 4 重复两次，速度以百分之一米每秒计为 0、1、2、2、2、5、10、20、30、40。AutoBot 拟合时排除不可换的 9，NDPNet 排除 0、3。两格各折再排除本外折。评价不剔除不可换窗。等切点按右侧插入，等固定阈值归余组 [C06][C08][C11][C26]。

每窗校准总量 B=10+窗下标+颗下标。三颗的臂增量在窗 2、5、7 加对称异量，均值回到下表。登记表和真实键未被使用。五行合成抽号见 [C26]，第一行为 1、1、1、2、3、4、5、6、7、9。两种分组共享同表 [C26][C28]。

| 相对校准的窗均量 | a | b | c | d | e | f | g | h | i | j |
|---|---|---|---|---|---|---|---|---|---|---|
| S | 0 | 0 | 6 | 0 | 4 | 3 | −1 | 2 | 1 | 0 |
| CG | 0 | −2 | 1 | 0 | −1 | 2 | 1 | 0 | −1 | 0 |
| C | 0 | 2 | 3 | 0 | 1 | −1 | 3 | 1 | 2 | 0 |
| N6 | 0 | 1 | −1 | 0 | 3 | 2 | 0 | 1 | 1 | 0 |

D0、D1 为各组 S−CG 的条件均值，H=D0−D1。R_k 为全窗 S 减低组回退后的 k，等于低组 S 增量之和加余组 S−k 之和再除以全窗数。后式在空组时也有定义。以下均为手造点值 [C01][C11][C26][C28]。

| 手例 | n0、n1 | D0 | D1 | H | R_CG | R_C |
|---|---|---|---|---|---|---|
| AutoBot 最低三层 | 2、8 | 1 | 13/8 | −5/8 | 13/10 | 6/10 |
| NDPNet 最低三层 | 4、6 | 3 | 3/6 | 5/2 | 13/10 | 10/10 |
| 固定分组，两格各自 | 5、5 | 12/5 | 3/5 | 9/5 | 13/10 | 10/10 |

额外在同一替身的抽号表末尾加全抽 0、全抽 9 各一次。该次空组均值和 H 缺，对应整条带缺，不删抽、不补抽。全体贡献、两条 R 和全体差仍可核。原程序有明文的按原法办理。原折无可换训练窗、未映射键、缺颗、版本或门证不足时不猜测处置，不自行改分组 [C06][C11][C14][C28]。

## 前提文件节与命令扫描

前提 [C01][C02][C04][C05][C11][C12][C21][C22] 支撑范围、分组、配对及读法。[C06][C08][C14] 支撑旧臂、切点、重抽及缺组。[C25][C26][C28] 为新候选、造数、独立检查。背景 [C03][C07][C09][C10][C13][C19][C20][C41] 仅作分工或身份对照。其余岗入口不调用，未取派发 C27，不替原岗核首读 [C04][C24]。

工具 [C15][C16] 为原文证工具，[C17][C18] 对应 [C23][C24] 两份原始核对记录。按 [C36] 扫描本会话命令，原样附 records/scope01.txt [C37]，覆盖 96820–97034 行的 24 次调用。97022 行命中扫描词表。手工补记变量展开中本岗旧公开正文、来源摘录、两研究规范、同一会话记录与本目录工具。本页及其旁证、后续本机验收与报告在截点后另列。未列服务器命令、无实件目录查缺 [C04][C37][N01]。

工程例外 E 单列。摘录工具把整数 97 与两个数组直接相加而报错。首次指令与原输出 [C34][C29]，原值诊断 [C33][C30]，先留原因与差异 [C31]，只把 97 放入数组，原项不减，另名再摘一次 [C35][C32]。无研究判据参与 [N01]。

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
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
N01 | nocode | 本轮分工、手写合成用例、工程处置与未核事项，不作研究实测结论。
```
