# AM · MTR WOMD · A04 历史范围与候选身份交班
Tier 1 - 若错配评测窗或候选，范围表的分母会变。按本机普通源码与原文订正，原案不动。
Action: none

**可交共用岗的是字段定义与身份核对位置。当前未证 A04 的历史专用输入已获准、实用窗序已签收或已有完整同口径汇总。** 本件无实测结果、运行入口或现场许可。乙只登记 MTR WOMD 独立手续，未启动模拟 [C01][C572][C274]。

## 0　第零步与分工

- 28D 与旁证、历史便条与旁证、辅助台账第三稿与旁证，三组摘要、绑定和通过末行均相符。两答核到 C572 第 17、23 行。第 07 版两技能身份见 C27 与本机对照。上单 AM、AM2 沿原绑定复用 [C01][C02][C570][C571][C572][C274][C275][C27][C31][C32][C33][C38]。
- 历史便条第 20 行的旧样本范围由新答限定，本岗只做 WOMD。便条第 22–47 行沿用指标和汇总定义。台账第 81 行列已有尺子表、校准位移和响应表，逐格等价仍待证。未见与本岗派发理由冲突的文证 [C01][C570][C572][C274]。
- 甲的共用程序、算法口径与自造验收由科研（11）承接。本岗按派发第 11、15、18、30 行只交本机静态证据和缺口。速度原拒和原流程保持，未取旧拒件、实物或原运行日志 [C01][C41][C43]。

## 1　原支持及签收

1. 原门的有序链见 `ledger41.py` 第 148–179 行。输入与选择清单的窗键须唯一且逐位同序，选择项的原清单位置严格递增并逐窗回接场景。按窗核输入分片绑定和槽位、候选、动作数，首槽等于目标且等于原场景自车。原 AM2 第 02、03 项可复用作字段地图 [C08][C11][C33]。
2. `Source.index` 同时绑定有序窗、原位置、字典序位和本模型槽位与候选。旧预检的签收结构在 `prelabel41.py` 第 116–120 行，含发布版本、种子、索引和窗数。原岗可在获准范围内以既有签收回接同次发布与合法历史来源。此处只证结构，未核任何实票 [C11][C18][C35][C38]。
3. 模型特有索引并非独立的跨模型窗序凭据。共用岗需要原域签收的同序窗支持和同版历史定义，另保留 MTR 资格。窗数相等或窗集合相同不足以并表，模型索引不同也未必是窗序不同。未证一致时单列 [C01][C11][C570]。
4. 既有响应适配器按原预测账交回轨迹、分数和动作，见 `read_mtr.py` 第 1–7、29–48 行。它不能证明全窗和可换窗各组的有效与缺失数、分位、格点及速度与纵向峰值的二维计数齐备。同支持、同量纲和同口径的现成格可抵用，本次未核见足以抵整表的凭据 [C21][C274][C570]。

## 2　截断前对象与实际资格

| 接点 | 可证定义及使用边界 |
|---|---|
| 原池 | `stage_objects` 合并原排序的槽内与槽外对象，核对象唯一、名次和与模型两侧成员的集合相同。原池 N 等于非空非自车槽数 m 加实际槽外候选数 L，核 `L_mtr` 与候选顺序。不能数补空槽、只数槽内或再加自车。见 `ledger41.py` 第 104–114、161–168 行 [C11]。 |
| 真正可换 | `fit29/native.py` 第 30–37 行要求自车在首位、非空槽连续、对象与候选不重，存在槽外候选时 31 个非自车槽须满。类型 2 动作把实际非自车槽与实际候选配对。核清原名单与合法菜单后，至少一个这样的动作才算可换，对应第 135 行的候选非空口径。删除和原状不算替换，收益或是否选择该动作不参与判别 [C13][C22]。 |
| 历史接点 | `ledger41.Menus` 第 127–138 行按名单造原菜单。旧 `downstream.py` 第 20–41 行另有键序与事后成员核对。A04 只需在获准原域确认历史名单及菜单，无须为取得资格打开预测账。未取得证据记未知，已核菜单无合法替换才记不可换，身份冲突留停 [C01][C11][C12][C13]。 |
| 分组 | 按 N 不多于 14、15 至 31、大于 31 交叉实际资格，留全窗和本模型可换窗。分组边界不充当资格。特征排名函数第 181 行注释写 14，第 28、189 行实现用 K 为 31，故资格依据取原名单与菜单，未沿注释推断 [C01][C13][C14][C572]。 |

## 3　历史字段与单位

下表列号、帧号从 0 起。均为本机源程序定义，不保证实物可读 [C01][C11][C14]。

| 项目 | 接点 | 缺口或不可混用项 |
|---|---|---|
| 时间和掩码 | 21 帧，0 至 20，20 为锚点，步长 100 毫秒。原槽内 `s0_obj_trajs` 为 32 槽、21 帧、39 列。对应布尔掩码逐槽逐帧，原门要求自车锚点有效。槽外 `cand_obj_trajs_mask` 与原对象历史有效帧数、锚点有效位对应 [C11][C14][C17]。 | 缺帧与短历史按共用岗事前规则保留缺失。不能拿旧特征的回填当观测 [C01][C16]。 |
| 自车速度 | `fit29/cache_build.py` 第 2–11 行及 `ledger41.py` 第 279–286 行以自车锚点第 35、36 列的向量模为速度，单位米每秒。预检第 84–87、100–101 行核对两路 [C11][C15][C18]。 | `features.py` 第 28–38 行另有末两有效位置差分、路径长度和锚点速度，须区分。沿派发第 21–22 行的原三档与严格近静止条件，后者另列 [C01][C14][C16]。 |
| 航向与加速度 | 局部平面位置第 0、1 列，单位米。第 33、34 列为航向正弦、余弦。见 `fit29/features_v1.py` 第 15、28–31、38–47、105–123 行 [C14]。 | 旧 `a0_est` 取末段位置拟合初始加速度，不替代历史纵向峰值和最强减速。历史角差绕回、时间差分、横摆角速度及侧向峰值由共用岗按统一定义计算，旧末帧航向不够 [C01][C17][C570]。 |
| 距离与覆盖 | 原对象有 `current_valid` 和 `current_distance`。第 104–114 行只核当前有效时距离非负有限，失效时为空。末帧最近与历史最近须分别确认对象覆盖、距离参照、有效位和米制 [C11][C570]。 | `h_vec` 的末有效帧或到坐标原点的最小距离不能直接替代同帧自车与对象的距离。第 181–206、248–252 行送出的历史仅含槽内轨迹与掩码，槽外只核了掩码。虽有候选轨迹的特征接口，未证本次可用的槽外轨迹或同口径距离汇总 [C11][C14][C39]。 |

## 4　真正缺项与持有人

- 原 MTR WOMD 输入保管岗先定位已有的历史专用授权、版本、原评测窗有序签收、对应原池及本模型槽位和候选身份。需有覆盖槽外对象的获准历史坐标及有效位，或相同支持、掩码与距离定义的既有汇总。未证历史独立、混存或出处不明者留缺，不能打开混存件再切历史 [C01][C11][C14][C572]。
- 科研（11）掌握跨模型共用口径和合成验收。由统筹对接原岗签收、共用证据和当次办理手续。可先补行政签收，不因模拟或速度旧案延后，也不沿旧案寻址。只转汇总，身份与逐窗值留原域 [C01][C570][C572]。

## 5　现有门与本次权限

原免标签发布仍核身份、时期、代码和关闭范围。旧父入口限制为检查与预检，预检会取校准及原预测账，响应接口也会打开正式臂。其权限不能直接延用为 A04 历史专用读取许可。现有核对位置可作规格，未证合规的本次执行入口。见 `release41.py` 第 236–258、279–285 行，`parent41.py` 第 141–145 行，`prelabel41.py` 第 57–77 行 [C01][C18][C19][C20][C21]。

## 验收计划与前提文件

- 依据派发第 18 行，本岗无新增算法、正反例或实跑性质。计划为静态核原窗身份、菜单资格、历史字段、已有汇总及权限五项。未复跑 AM、AM2 或旧预检。普通程序只读源码，未导入。原输出按顺序为受单、历史依据、版本、程序位置、门、历史字段、定义、边界及双路速度 [C01][C31][C32][C33][C34][C35][C36][C37][C38][C39]。
- 第零步读正文前先在本岗新建的 `a04_am_pc28d/records` 留下 `s0_28d.py` 和原输出。得知目录要求后只写 `range_a04_28d`，原留痕未移改。记录中的摘要含各次脚本开跑前值及运行后值。未见需声明为物理缺失的指定文件，上列均指本次未获证明 [C31][C41][C44]。
- Codex 本轮实时调用记录在 `records/invocations_A04_AM.json`。前提底单 `records/premises28d.tsv` 逐行对应段号。破坏性命令自扫原样附 `records/scan28d.txt`，覆盖截点前 24 次本机调用、九个脚本及扫描器。唯一名称命中为扫描器第 49 行的 `ast.walk`，遍历自己程序的语法树，未遍历目录。无服务器命令或 SSH 行号，未开存档 [C41][C42][C43][C44]。
- 截点后手工补列工具为调用底单、扫描器及所列输出、本交班、门控留证脚本 `records/bind28d.py` 与同名文本和相邻回执。依原版文证工具检查本件所绑普通文件及其同名版次，控制台只取摘要和通过状态。扫描不覆盖运行库内部活动 [C27][C41][C43][C1800]。

SUPERSEDED-OK features.py 两文件同包并用，该件第 7–8、28–38 行导入并调用 features_v1.py 的历史方法，保留两项绑定 [C16][C14]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C570 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C571 | sha | T5\cl_mainline_range_table_20261224\CLAIMS_NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.txt | dc63a752b72a89f0ca8b952ba2ab0a2ce7d8ddd7f3c1b76fe5dc7c01720eef67
C572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C274 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001
C275 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_REGISTER_20261228_r3.txt | e7868b1bd9464116ce487c827ac6ca1779ffe16f875383aa990ca2b1c567928c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_am2_pc28\W21_AM2_28.tsv | 6bb2db7516a43b1a1e91f4c17e7c6840093fcdb9d57279a0959c0807503a21d7
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\ledger41.py | 94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\downstream.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\features_v1.py | ab19a4a2452f44ae01894b53b8e0ca7aaf5820a5913651553ab1115395ee86e3
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cache_build.py | 35bc4026e9151c855b86a97bd49a84f49e3b451970db47a9d303ece1b99c3f77
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\features.py | 3115ff914ab032334c8caa6374520de919efcea9e71f024ccddbad06a88fe82a
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl247_core.py | acc60736099dd815931c236b7b2e3ce2792e716f1ebc81e37f5b7cea9c3c6f7d
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\prelabel41.py | b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\release41.py | a96a48572ff818ffbcdb1c61b65ebc0faa6ba147412514777fa5982dd9a09787
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\parent41.py | 95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\response_table\read_mtr.py | 4ceffb614b5dcb674d94b16dd12aee0e33c52c633a09709151e12380690af7a1
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\independent.py | df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\a04_am_pc28d\records\s0_28d.txt | efd2991a95ea98534f45608d36dbffcdb9c9052bb6145b0f0a036a7db77a6fb1
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\records\history28d.txt | a87995acee4ae3f9a9371cc148c1ad083b86064b7cf836a3531af324954033f9
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\records\catalog28d.txt | eeec57265ed957cc600742f37c749bd19b0d9be22bba266f663006092e301b7a
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\records\contact28d.txt | 8943e2fd305bdef6b6ec04b4d45dcf2c3a5e895885a5c5e62be175fc6878f92c
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\records\role28d.txt | 6c9bb4b658116f64114adfbc897488aed3449cabbd96fc1445f2888b07a5350d
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\records\history_fields28d.txt | 5071cbab5b8ca1a45f41f1a6a1401ecacb0068e3fbd736214c2fbf383cc609e1
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\records\definition28d.txt | 6f212911c9d870b8cafdbd17a772897ffc23c9a606e1649a75fec666c273cf9c
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\records\limits28d.txt | cfdc35f97174c45fa3d8aa1fa7c9fa1d211e098b252b716fc936aea30a8c7505
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\records\context28d.txt | f1b5aaa074008a9d67ec9acd81167540ef709a9ae6ffa89f243b57b2eab015dd
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\records\invocations_A04_AM.json | 69a76c1ac43151e0a385231056ad008ba209abed33ca69d0ffdd3012ea242f69
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\records\scan28d.py | 831f9a686afe7d47019cc7d885e65619b8fae747b450647f4c9ffec11bc7072d
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\records\scan28d.txt | e2d7d2d4a829010c02adbe924f56c354467b3e5078828a3bdd2672a8f3e51a65
C44 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\records\premises28d.tsv | 0b05715f7b052bba88800248046f3d15486d2b107a8d4be7a99904679aaedd39
```
