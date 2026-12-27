# MTR WOMD 低速分组次要分析 · Codex 对事先页的修订意见（第二版建议稿）

Tier 3 - 如在首次接触标签后才确定读法，会失去事先复核的证据。到时只按实际时序披露，无从补签。〔[C01][C04][N01]〕
Action: none

**意见为保留两套分组，改写读法。** 首要问题是已读两格的低层优势在 MTR 是否重现。第二个问题是给带门整段修正 CG 加一条低层回退规则后，换对象 S 还能否领先。前者用组间差回答，后者用全窗配对差回答。两者都保留原首读的 W4、W2、W1。〔[C01][C02][C04][N01]〕

给负责人和原 Codex 统筹。依据负责人 14:58 的原话记录，只对 12 月 26 日原事先页第 16–34 行提修订，保留原分组顺序与分析项。独立存稿时间以本文件首次写成的本机记录为准。须将实际采用版本的时间与 06 首次接触标签回执对照，先后未核明时不声称读前采用。未取任何本格结果。这里不签发、不改首读、不增加启动条件，不触发读取或另花费用。〔[C01][C02][C04][N01]〕

**读前意见已有时序凭据。** 台北时间 15:09 的[统筹记录](../../cl_mainline_coord_resume_20261226/takeover/NOTE_COORD_STATIONARY_BEFORE_06_20261226.md)第 5、9–17 行载明，当时未发 06 起跑令，未开标签，已收到主要分组、配对差与回退规则意见。本文的 I 对应统筹的 H。该记录只证明当时已记下的部分，后续书面细节不倒填。合并后拟由原 241 保管岗承接，科研（11）先做两旧格纸面安排，开件前另核授权。〔[C32][C33][C34][C35]〕

## 一　建议采用的正文

**分组。** 主要复核用各模型拟合所用的 P10 最低三层为 L，其余七层为 U。沿每窗所在外折，用其余四折可替换窗的预测时刻速度 v0，等权线性十分位，原精度，等于切点归右层。对该折全部窗分组。独立并报固定口径 L* 为 v0 严格小于 0.05 m/s，其余为 U*。只将 L* 称作“按输入速度定义的近静止组”。固定阈值是旧格启发的操作定义。两种口径结论分歧就写“依赖分组”，固定口径不补救主口径。〔[C04] 16–21，[C11] 82–87、100–101，[C12] 279–286，[C14] 33–36，[C15] 153–167，[C16] 19–26、51–55，[N01]〕

**对象。** 合并后按首读正式可用名单，在同序全窗上先逐窗等权平均可用拟合，再窗等权。至少两颗可用才给合并，若只剩一颗只列单颗并留明缺失，全未过则无结果。若窗序、速度、外折或可换掩码在入选颗间不一致，先核身份，不能默取首颗。每口径给组窗数、全窗占比、可换数；不可替换窗仍计入。按原层号另列 v3–v6、v7–v9 的组内 S−CG 点差，仅作探索。〔[C04] 16–21，[C10] 77–85、508–526、733–743，[C13] 30–51，[C08] 16–19、36–39，[N01]〕

**估计。** 每臂收益按校准后 ADE 减该臂 ADE 计，正为改善，单位毫米。对不带门整段修正 C(F0)、CG、N6、S 各报两组均值与带。记 S、CG 的增量为 s、g，D₀、D₁ 分别为 L、U 内 s−g 的均值，π 为 L 的全窗占比。两种分组分别计算下列量。〔[C04][C10] 458–461，[C15] 220–232，[N01]〕

|问题|统计量|能写的句子|
|---|---|---|
|低层是否更强|I = D₀ − D₁，按同一抽号直接作差|D₀ 与 I 两条带下端均大于零，才写“低层有正差且强于其余窗”。D₀ 正、I 含零只支持低层有正差。I 上端小于零支持相反排序。I 正但 D₀ 未确立为正，只说相对差别。〔[C04][N01]〕|
|低层占全窗多少|原差 G = πD₀ + (1−π)D₁，分别报两项贡献|低层组内效应更大不能推出贡献过半。D₁ 带正说明其他窗也有优势，带负说明其他窗方向相反，含零只能说方向未定。没有预定等效界，不写“只在低层”。〔[C04][C29][N01]〕|
|低层优势来自哪里|并看低层 s 与 g 各自对校准的带|g 带负表示 CG 净受损，s 带正表示 S 净改善，允许二者同时成立。两者都负且 D₀ 正才写 S 相对少亏。g 含零不代表没有出手，原出手位也不能由收益是否为零代替。〔[C10] 81–83、514–526，[C15] 227–232，[N01]〕|
|简单回退后还能否领先|CG 低层返回校准，余窗和拟合原样。全窗 R = E[s−1_U g] = π E[s∣L] + (1−π)D₁ = G + π E[g∣L]|R 带正，S 仍领先这条规则。带负，回退臂更好。含零，未分胜负。回退臂相对原 CG 的改善是 −π E[g∣L]。不把打赢一个对照扩大成打赢整个修正族。〔[C02][C04][C15][C29][N01]〕|

**区间。** 用登记的同一张场景索引表，保持拟合、分组和各臂逐窗配对。每次重抽重算两组出现次数、各自均值、π、I、G、R，再逐量取 2.5% 与 97.5% 分位。空组报未定义及次数，受影响带缺报，不补零或另抽。全窗量仍可单独计算。带触零按含零读，符号用未舍入端点。均为名义边际描述带，不声称所有格和对比同时覆盖。〔[C04][C06] 75，[C13] 7–10、30–51，[C17] 108–114，[N01]〕

**跨格措辞。** 旧两格按相同分组补出 D₀、D₁、I 和 R，才能按相应结果合写。三格都支持低层正且更强，才写“三个已训练系统上观察到相同排序”。同一批或重合场景上的新架构复核不提供独立场景复现。旧格属事后分析，MTR 以实际时序列为事先写定的次要分析或事后补充。D₀ 带含零只说明未确立，严格负才是反向。〔[C01][C02][C04][C06][N01]〕

## 二　为什么这样改

**两组之间有可证明的错分风险。** 旧两格 5,858 窗的速度逐窗一致。即使计入表中四位小数的舍入，NDPNet 的所有第三切点都低于 AutoBot 的任一第三切点，后者又都低于 0.05。故 NDPNet 最低三层严格包含于 AutoBot 最低三层，二者都包含在固定低速组中。两组相差的 1,626 − 1,492 = 134 窗，必在 NDPNet 的其余七层且速度低于 0.05，占其余 4,366 窗至少 3.06%。第三、第四切点相隔很远，不说明中间没有窗。旧两格固定组确数与 MTR 的切点均未取。〔[C06] 86、99–117，[C28][C29]〕

**原读法第 27–32 行把三个问题叠在一起。** 首行与后两行是总述及可能的解释。末两行是另一条策略的独立比较。合成例中两组差值分别为 (1,1)、(−1,3)，都均值 1。用同一小组配对抽号可以得到 D₀ 带 [1,1]、D₁ 带 [−1,3]、I 带 [−2,2]。原首行会命中，组间点差恰好为零。另取低层 1 窗差 2、余组 9 窗各差 1，低层更强却只贡献 2/11。〔[C04][C28][C29][N01]〕

**旧表复算。** 以下用已显示的层均值和窗数做近似，单位毫米。D₀、D₁、I 用组内分母，最后三列用全窗分母。旧表没有这些合并组的配对带。〔[C06] 103–117、123–149，[C08][C28][C29]〕

|格|D₀|D₁|I|低层 S 对校准贡献|余组 S−CG 贡献|回退后 R|
|---|---:|---:|---:|---:|---:|---:|
|AutoBot|8.293|0.010|8.283|−0.309|+0.007|约 −0.30 [C29]|
|NDPNet|1.102|0.013|1.089|+0.283|+0.010|约 +0.29 [C29]|

两格都见低层点差更大，回退后却反向。AutoBot 其余窗中段和高段对全窗分别约 −2.428、+2.435 毫米，净值接近零藏着抵消。另一个关键反例是 AutoBot 低层 S 对 N6 的全窗贡献约 −0.288 毫米。低层相对 CG 的发现不能代替 W2。〔[C08] 16–19，[C24] 47–71，[C29][N01]〕

## 三　给统筹的最小落实意见

合并后建议由原 MTR 记录保管执行岗在原授权覆盖内负责新格，科研（11）负责 AutoBot 和 NDPNet 两格的配对重算。指定与权限由统筹落实。首选同时给两套分组的组内差、组间差和回退对照。旧格另按便条列不带门的回退对照，随后再做锁首步的七代表对照。Wayformer 保留速度条件四缺口，DenseTNT 沿原访问限制。其他数据集不据此补行。〔[C01][C02] 16、33–42，[C06] 10–12、97，[N01]〕

**第 0 步。** 负责人同意的范围是分组及读前意见。原件与两份对应回执相符，事先页对应后缀 _2 的通过件。未发现推翻授权或原读条件的原件矛盾。以下是科学口径与脚本性质意见，不是执行验收。〔[C01][C02][C03][C04][C05][C18][C19][N01]〕

- **分组来源。** 首读 F_statistics 与 F_acted 的列名能证总收益和出手位。不能据此认定这两份数组给出了逐窗速度。使用原先获准的同版 v0、场景顺序、折号及可换位，核明来源。严禁用末两帧差分速度、原始回执的其他 cuts 或从结果列猜分组。若缺可用来源，缺项交统筹。造数复核也共用了速度与折号读取，不能单凭它独证这两项。〔[C10] 77–85，[C11] 82–87、116，[C12][C14][C26] 38–48，[C27] 66〕
- **收益起点。** F_statistics 的各臂是总量，先减 baseline。低层置零的是增量，置回原总量时应等于 baseline。逐窗核 W1、W4、W2 的原等式；只核 S−N6 抓不到共同漏减校准。合成例把总量置零使 R 从 0.5 变成 3.5。〔[C10] 458–461，[C15] 231–232，[C28][C29][N01]〕
- **配对。** 三颗完整等权时，直接拼池也能给出相同点值。拒例需使同一场景的多颗抽号错开或错序，并验证会检出。同一行组内分母须随抽号改变。先用既有造数核字段和回退，多颗配对另用无真实资料的手例检验。执行岗按原分工出检查脚本与验收计划。〔[C02] 18–31，[C13] 30–51，[C17][C27][C29][N01]〕

**前提文件与范围。** 负责人、Claude 侧便条及事先页为 [C01]–[C05]，旧表与既有复算为 [C06]–[C08]，候选代码与纸面核对为 [C09]–[C17]、[C26][C27]，Claude 侧前轮解释为 [C24][C25]。本机 [输入核对](records/inputs.txt) [C18][C19]、[原件摘录](records/basis.txt) [C20][C21]、[候选绑定核对](records/source.txt) [C22][C23]、[旧表和手例](records/contrasts.txt) [C28][C29]。候选 20 件比摘要，方法部分只核上述有关行，未以静态代码代替实际验收。未打开站点、输入流、逐窗记录、真值、保管件或封存预测。〔[C18][C19][C20][C21][C22][C23][C28][C29][N01]〕

**工具与扫描。** 本机 research-core 和 research-analysis。采用负责人转来的 Claude 科学侧原稿，未另发外部咨询。插件和窗口清单仅查专用入口。自有会话 [原扫描](records/scope.txt) 覆盖记录行 5650–5878，扫描词未命中。嵌套调用包括技能读取、本机新件写出和核验、原统筹收取早期意见。此后另写本件、执行本地文证核验、向原统筹及负责人回报。无站点命令。〔[C30][C31][N01]〕

**文证更正。** 本件取代本地未交工作稿 [C39]。首轮在同名前缀检查停下，原输出见[依赖核对](records/dependency.txt)。候选同时绑定两个文件，前者导入并调用后者，特征定义仍需前者。保留原绑定，补足被导入文件的绑定及上文统筹时序凭据。判断、数值、核验脚本和预期未改变。扫描截点后核对统筹回件，核同名依赖，另存本件并复核。〔[C09][C14][C32][C33][C34][C35][C36][C37][C38][C39][N01]〕

SUPERSEDED-OK features.py 候选第四版共同钉定两个模块，features.py 第 8 行导入 features_v1.py，第 32–37 行同时需要二者。〔[C09][C14][C36][C38]〕
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md 以负责人指定原版为审阅对象，采用与否及实际先后由统筹留据。[C04][C05][N01]

```claims
C01 | sha | T5\cl_mainline_owner_20261226\OWNER_AGREE_PRESPEC_MTR_STATIONARY_1458_20261226.txt | eef134c9a58f035621ac4b138d670698d5036ac9acab4178a6f41af927d707f5
C02 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.md | e1f830ebff702ae8708097b10e9b4b8b418e616107bd2215b3920bb439d4fc12
C03 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.txt | 69ff4f28d68d763df4976bd0942dc4bbf657c9944dc262152a82e31fbc144cfd
C04 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C05 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_2.txt | 3ac1eaba2901637bf9ea82abad7821328b66b5107d6fe22c34e3bf70a55f9b4a
C06 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C07 | sha | T5\cl1329_keyan11\b2_1226\deliv3\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt | ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3
C08 | sha | T5\cl_mainline_private_20261226\records\SPEED_GROUPS_20261226.txt | dd9c2164c48cc68f37354d309540d0de1e7d56602b435669e5cb2b168559346f
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json | 73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\prelabel41.py | b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\ledger41.py | 94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\features.py | 3115ff914ab032334c8caa6374520de919efcea9e71f024ccddbad06a88fe82a
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl243_core.py | ffe00148341ee8612e986268d5478116f0e4bbe630a3517702bbe8092921a8f6
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C18 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\paper_inputs.py | 6b1e46afffddb52d7e7408a74dfdace0ed2223b76b990101e11d08e4ffe6883e
C19 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\records\inputs.txt | 2d7b8bdb4c9c43cbfe91b286a915df9326fbd332c480fb6aeac1870525257329
C20 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\basis.py | 21a70b73684db0bf2cf5b43a5fa6ae1cc28397a0bfdd8910ba2dd4db864dbeb9
C21 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\records\basis.txt | bfa167af23073761dddd548cd1477a7a0c56a50016313abd07b119590ef8fdbb
C22 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\source.py | 1f1c7115747386f90936964539c3bfe1a8a8a3361c545ce6222702923bfe82d6
C23 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\records\source.txt | 8516d7b43ed246bb62c9d1c15a8adeae7bb0c88365621997b9d113d6eb347a8b
C24 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_RULING_ACL_ROUTE_SPEED_20261226.md | 30a3f3e1527f4b30f1d39a9911660ac062d18593d1c537671b73c09ffdb47414
C25 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_JUDGEMENT_CODEX_RULING_ACL_ROUTE_SPEED_20261226.txt | b1e1241ffd78918c89e9582823192532c222e079d16e70a1d4f8c3e140e7a3a8
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\read54.py | 7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C28 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\contrasts.py | 247f277083237f1712b641fe3430c04b555c9e4d3df854610cbe12ba7a00d3e2
C29 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\records\contrasts.txt | 6ee119e21c83be0b562480d9eddcee6672373793d40b329aa8b9e9ea6fd8efac
C30 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\scope.py | 3bffc2659fb5415e757e9301d7bcc6df806fd86914c6b3000fef9e1794da388f
C31 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\records\scope.txt | 7c3b032f82162b1c85f36537e1b742af1ded803bbba28c3b533428f551bc04df
C32 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NOTE_COORD_STATIONARY_BEFORE_06_20261226.md | efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402
C33 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NOTE_COORD_STATIONARY_BEFORE_06_20261226.txt | da082a650d1c3c2f3a4f3cdb03ca5315bee1b8474bc88996186d80906d78c56e
C34 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\check_note.py | 5ec505b0d3b3c2fb3d11548497c33ff86069a83a3db6af762357a95c9c924176
C35 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\records\check_note.txt | 4197758fd3d5aa448f10731e327fc8e65bdaec2bb35b21f8454a90769cf5b530
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\features_v1.py | ab19a4a2452f44ae01894b53b8e0ca7aaf5820a5913651553ab1115395ee86e3
C37 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\dependency.py | 4454fb8206c716e3dcd1443a6dea993fd8f7308f864694b64f3d7b1038a9044f
C38 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\records\dependency.txt | f5e8aa3c08352240bbbf32a0265f695b877159f9d2dfef4e13bc7e6395da8e98
C39 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\REVIEW_MTR_WOMD_STATIONARY_SPLIT_20261226_R2_PROPOSED.md | 7e6d7eb4788c5ed63cfb371a005b99b83a2640b344b337e7f62dc332cdbcfb23
N01 | nocode | 科学判断、读法建议、数学关系及本次意见的适用范围。没有执行首读、代签、修改登记或向执行端发令
```
