# Wayformer nuPlan 末两项补充分析的本机合成结果

Tier 2 - 若漏掉负改善或误换赢家，同次评分会丢失无法由均值还原的信息。本件可在本机撤回，不支配任何实读 [C16][C56]。
Action: none
台北 2026-12-26 15:05。补充分析，非登记终点。两项内存接口已在造数上核对。只交候选与合成结果，无接站、正式评分、实物接入或封存权限 [C56][C61][C62][C63]。

## 1　第 0 步与边界

派发和回执两摘要、填时后摘要与末行通过相符，原单 15 项、盘点与核收旁证、两项研究规范、六件运算源码均核符。原三菜单函数的逐抽损失在归约后只留下允许不动的均值，联合版收尾未接末两项，和派发理由一致。未发现实证冲突 [C04][C05][C27][C35][C36][C40][C42][C56][C57][C58][C59]。

SUPERSEDED-OK after_host22.py 同目录 after_host22_test.py 为固定加载前者的测试。只引用原实现的提交顺序，本次两者均未运行 [C04][C06][C56]。

## 2　有符号的强制单换

候选 final_two.py 的 forced_row 接收同窗校准中心、按原算术得到的合法单换、已抽编号和同序伪目标、真实出手位、原 H′ 与 AM。全部轨迹以毫米计，前 30 帧。同一抽中只在合法单换内找最好，最后平均。另含不动核回原 H′。先核抽号，严禁另抽。门关时 AM′ 为 0，开门无池或不足 20 抽记缺，开门无合法单换核对失败。校准误差恰为 0 仍照算 [C16][C17][C36][C61]。

手算用每帧相同的横坐标，中心 0、伪目标 −1，换法为 2、4 和更远的 40。原距离 1，强制最近距离 3，改善 −2 毫米，含不动为 0。交替目标时逐抽重选。原输出第20–53行还区分真零、无池、缺抽、缺日、非正分母、错抽号与空菜单 [C60][C62][C63]。

forced 分颗与三颗共同支持归约，先录制内窗均、再同日录制均，再日等权。开门缺抽的窗不计入 AM′ 有定义支持，关门无池仍计 0。两项 H′ 贡献共用有供体支持、组外置零。分母沿原全有效窗 AM。分别给窗、录制、日计数及差异，缺必需日不删日。四窗两日算例 AM′ 均值为 1/4，分母 3/4，比值 1/3，关门与开门贡献分别 1/8、1/2，和为 5/8。比值只在分母正且日齐时提供。这里不推断 S 选中动作的保留率 [C16][C17][C54][C60][C61][C63]。

## 3　双向照搬与描述带

split 按换出槽、换出对象和换入对象对齐。固定原两赢家，弃权位移取零。核同窗、菜单与给定 H 及双向照搬收益，未在混合轨迹重选。以 ss、ts、st、tt 排列四差，按原式分别平均两种改动顺序，逐窗核误差项加响应项等于双向照搬损失。仅作有符号分账 [C16][C18][C61]。

|合成四差（毫米）|误差项|响应项|合计|
|---|---:|---:|---:|
|−6，−4，6，6|1|11|12 [C60][C63]|
|−1，1，−5，1|4|−2|2 [C60][C63]|
|−1，−5，3，3|−2|6|4 [C60][C63]|

前两窗 R 减两倍轨迹距离分别为 10 和 −4。逐窗取正部再平均为 5，反序只得 3。改动正部列导致上界失守时按计划拒绝。换行序仍对齐，改单个物理身份或照搬收益分别拒绝。双弃权两项均为 0 [C16][C60][C62][C63]。

五城、60 个合成日，每日一窗。三对和同日三对等权平均各算两个分项，各有城市分层日级学生化、车号与日期双向聚类两带。用原纯计算件一次生成合成日索引供各项复用，原索引数组摘要前后相同，未重置或消耗真实工作流的随机流。少一对不合并，另一完整对保留。数值与带限造数，原输出第73–106行，不作真实估计 [C16][C18][C50][C51][C52][C53][C54][C61][C62][C63]。

用原分档函数生成窗数等分及固定切点两版，逐对五组含余弦未定义与不可替换。各组在全体权重下组外补零，按项重组。第55–72行等分组数为 17、17、16、4、6。固定档在本例有空组，中档没有非空样例。未验证真实分档来源或全规模资源 [C17][C55][C61][C62][C63]。

## 4　一次读取的衔接条件

主件必须先私存成功，保留原预判、共同出手及旧补充的顺序。after_primary 只接外部已核结果，替身传假时两回调均未进入。分别注入两次算术故障，出错支标缺，另一支保留。测试检查合成索引前后相同，未执行原主件或旧补充，尚不能证明实装后的旧输出逐字不变。真实身份或权限冲突仍归原受托流程，不能作为可忽略算术故障 [C06][C35][C56][C61][C62][C63]。

- 第一项要在 three 的同一抽号与伪目标尚在内存时取数，排除附带的真实目标，按原单位顺序传入 C 和 C+(V−P)。窗口内可直接归约，候选为验算方便使用造数集合，尚无真实逐窗回调接线。仅有归约后的 H′ 无法还原 M′ [C16][C36][C61]。
- 第二项要在原两赢家、三颗原生预测、同目标及合法物理行、两方向收益和 v1 两套分档仍可用时传入。赢家及破同分由原 v2 提供，候选不重新选赢家。外层仍需认证原共同支持、键序、同颗跨对一致及日索引来源。候选使用同一合成名册，未测真实缺件装配或全量内存 [C16][C17][C18][C35][C61]。
- 本件不新增逐窗留存、抽号落盘、N6 起点分析或重读。未形成正式入口。没有查 08 或向任何站点发令 [C16][C19][C56][N01]。

## 5　验收计划、前提与扫描

验收计划 ACCEPTANCE.md 先于运行固定，A 至 F 的原预期、单字段反例与手算值见表。synthetic.py 经本机隔离解释器一次运行，退出 0，106 行原记录保留。脚本、候选和计划前后摘要一致。本次仅载入指定纯计算源码及本候选，未执行旁证所列旧测试 [C59][C60][C61][C62][C63][C65]。

原样底单和破坏性命令扫描见 records/scan.txt。前提按正文标签分节，C04 至 C06、C35 至 C36、C40 和 C42 对应原缺口及主件先后，C16 至 C18 对应两式和原口径，C50 至 C55 为所用纯计算件。C19、C20、C41、C49 仅背景摘要，C27 为技能版本，C56 至 C65 为本单及核验工具与证据。未见本次应有而缺的合成记录，无服务器命令 [C56][C59][C64][C65]。

扫描取本次 Codex 会话命令头人工摘录与四份本机程序语法树。手核三处独占写入为本目录 records 新文件，动态加载只在逐项核摘要后用于六件原运算和本候选。未覆盖完整命令行参数、系统包内部和后续交付动作，后者限本稿、摘要和原门禁。门禁按绑定核原文件和同源文件名 [C58][C62][C64][C65][N01]。

```claims
C04 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\REPORT_NUPLAN_RETURN_20261226_r2.md | d11804cdf6e8acf37b8c8c1e9d212e35a0d7181a50dfe59e4dd96788f3a50902
C05 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\CLAIMS_REPORT_NUPLAN_RETURN_20261226_r2.txt | c9fed611a552e6ce11f1d11562b1181bc3330269eae3174d5f51eae2a523ee8b
C06 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22.py | 93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d
C16 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | 873548c3064853986f7ad090ef6ecaa755053e2717e31693e1f36aff376e002a
C17 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10
C18 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438
C19 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_DESIGN_R5_FINAL_AND_B3_FIVE_ADDS_20261226.md | 201ba50c668b1d1e68262f6de0db485742bb49b6b25df757e06a3b39be892fcb
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_RETURN_20261226.md | 52355b782980b20b9d2a27c150b5396b95d9095969d54483c7db7cd7f1ef44d8
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C35 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\flow.py | d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee
C36 | sha | T5\cl1328_wf_origin\nuplan_donor_pc22\calibration_v1\three.py | 5ad9d9af9ff384f097a257e21afab06aa9a6d317e5a19a1aef0fa5d749316dc2
C40 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.md | b5b365fa7265dea9275d8cce2b12d7f1a9a755d81b7622c3752d3113c5922c10
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C42 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.txt | 6bfaf29f99f5af1082c6ee0e14acf135feda89bc1c964a1421161f66076a8326
C49 | sha | T5\cl1347_coordinator_20261226\HANDOVER_TO_CODEX_COORDINATOR_20261226.md | 07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\day_bands.py | 6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4
C51 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C52 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\postlabel_analysis.py | a1bf3cd3927e4b8aec116785ebda99137fd1e5c93163b670c5f7b0383f84ab0f
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\secondary22\secondary_r2.py | 674851b4ae8682205210cdbd7fb201e494c5f8b2be7a6815d8ef54322c656871
C54 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\cosine22\bands.py | 8c87627fe90f8eea1f263895095d5db071ededd6f4b44f603e64840f280a086b
C55 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\cosine7b_pc\cosine4.py | 03ba72da94a8545517539392f3db5b4988be54769abcca4d0b844ecaafaf1a19
C56 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WF_FINAL_TWO_SYNTH_20261226_r2.md | 037ff1fe1a12f1adb0450b76c5c20a8db0a65fb5b1d3e34665f1d35024e4967f
C57 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_WF_FINAL_TWO_SYNTH_20261226_r2.txt | ddbda1ca6a2f7d02195d5036768bf1f070a80dee830368c59d6bf4291838320b
C58 | sha | T5\cl1332_mtr_nuplan_118\wf_final_synth26\pc01\inventory.py | 5f8cd698ccf514e042700f351ba4e5c1ede9c11320c0380a49fbe5cbc4124935
C59 | sha | T5\cl1332_mtr_nuplan_118\wf_final_synth26\pc01\records\inventory.txt | 9982ab1c86a4f621218010fd1121607e71eda383c851c99269f638b870bb3cdf
C60 | sha | T5\cl1332_mtr_nuplan_118\wf_final_synth26\pc01\ACCEPTANCE.md | 45814e0f33519ac373e179c96d374a1cc05b0724f6a7aeb86cb66c8fce3c5cd1
C61 | sha | T5\cl1332_mtr_nuplan_118\wf_final_synth26\pc01\final_two.py | 2d0d751999ff776866046553520fc199b06d1c29fe38d632622953006ab2fc21
C62 | sha | T5\cl1332_mtr_nuplan_118\wf_final_synth26\pc01\synthetic.py | cff8f697cb8bee2187b4c2adcdee05d6ee4b3cf12ff1218b54764dc70305ff99
C63 | sha | T5\cl1332_mtr_nuplan_118\wf_final_synth26\pc01\records\synthetic.txt | b68744b3da3fe6357b89abf9a38487ae3b96251cefbd0266252e93240a49481b
C64 | sha | T5\cl1332_mtr_nuplan_118\wf_final_synth26\pc01\scan26.py | b937643d6f2eaf4c9bf1639342f26189317055c080ce4c7f880aa5b872ff0d50
C65 | sha | T5\cl1332_mtr_nuplan_118\wf_final_synth26\pc01\records\scan.txt | fe462dd5348f4b3744480e1766aba1b9eb1237d577651cfe60b92cacbf5ede7c
N01 | nocode | 本轮本机边界及未执行事项
```
