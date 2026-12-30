# MTR WOMD 28J　出具依据与 A18 独立核对 [C01][C04]

Tier 1 - 把程序中的列或结束标记当成实际签收会误报进度。本件分别列证据所及与缺项，仅供本机交接 [C01][C04][C87]。
Action: none

A18 的单折及两支持接点已用新造输入核齐。A16 将三个本机候选缩到一个与原交班四段设计标识相符的版本，实际发出号和独立签收仍未证。A11 已对上原 12749 的两端软件，联合带在该批输出定义内明确留空。A03、A04、A05 各自缺件见第 1 节 [C23][C27][C53][C79][C83][C92][C96]。

## 0　第零步与分工 [C01][C02][C03][C04]

[第零步原输出](records/intake_j.txt) 记录点名十三件、五组正文与相邻回执的存在、摘要、填后绑定及末行，另核第 07 版 research-core、research-analysis 与文证工具。派发的并行指示与原行政记录相符，原核收及本岗 28I 续件支持保留旧核算。前单首错照旧，W21–25 依原裁定后置。原入口在第 41 行先用速度而第 55–58 行按同一批材料接出补位，支持先办不需速度的独立核对。未见与这些理由相反的本岗文证 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C41][C81]。

## 1　出具及签收追溯 [C01][C83][C96]

按前单明列的普通文件逐件回接。[出具依据](records/lineage_j.txt) 核 51 个文件身份，按固定行摘录，核原文引用及设计标识。[收发两端核对](records/trace_j.txt) 再对签发、交班、核收的同件绑定和原程序终态。只有文件名或行引而未给原始整件摘要的 test_read_mtr.py、check_records42.py，本次登记本机字节，不能据此认证实用部署。未接站、未沿旧文中的实物或日志引用继续读取 [C04][C12][C46][C62][C66][C68][C79][C83][C95][C96][C97][C99]。

### A16　优先回核的发出候选 [C23][C46][C83]

1. 原交班第 165、166、181、192 行的 A、B、none、AB 四个命令标签去掉末项后，分别与三份本机片段第 26 行的五项原文比较。只有 b02_45301.part 四处相符。b02_45302.part 和 b02_9602.part 各无相符。见原输出第 267、269、271 行。只比较行政文字，未读取所引记录。既有根版本交班第 12–17 行把首份片段对到 b02_run_45301.sh，后两份同样保留 [C23][C24][C46][C74][C75][C76][C79][C83]。
2. 原交班第 187 行另钉定 read54.py。pack53.py 第 16–17、48 行的本机打包规则用本轮演练目录按相对名更新，并打印包和整件身份。pre06_54.py 第 76–77、84、102–116 行核程序清单，按角色出具发布件，将版本与路径写入角色记录再交同一入口。issue41.py 第 60、64、73–81 行是演练签发。read54.py 第 29、62–75 行用相同清单常量核设计、两角色的发布及退出，另见 release41.py 第 307、314 行的代码树与逐件摘要核对。这里核到的是本机规则及清单常量，未以模板内的模拟签字代独立签收 [C46][C47][C58][C67][C70][C71][C83][C96]。
3. 原交班第 185 行引的是进程号。片段第 17、20–24 行依次可定位启动标记、生成、两角色运行、等待、读回和结束标记。第 23–24 行没有显式判断读回退出码。pre06_54.py 第 117–121 行可在原进程失败或有暂停时返回失败，read54.py 第 78–83、128–132 行有逐角色交付、验收末行及失败退出规则。单凭结束标记无法证明这些条件都满足。本次只判断程序语句，未推断当时的终端状态 [C46][C70][C71][C74][C83][C96]。
4. 最先待补的是原 241 发出岗的获准普通登记，将实发号、整件摘要及启动目标对到候选。优先对照 45301 对应整件，文件后缀不能充当实发号。原发布和保管岗位还须核同次实际部署清单、两角色分别独立签发与交接、每一角色退出、交付和读回终态。现有本岗普通文证止于上述接点，交统筹接查。保护停点保留，前核和正式取速均未办 [C01][C23][C24][C67][C70][C71][C74][C83][C87][C96]。

### A03、A04、A05　逐项断点 [C31][C60][C87]

|项|已核的本机出具端及接收端|未接上的实际证据及影响 [C01][C87]|
|---|---|---|
|A03|AM 前提表第 9、10 行分别是读取器和它的自造测试。read_mtr.py 第 2、40–48 行只交单颗版本说明、窗位、动作、轨迹与分数，尾部报文件与字节。test_read_mtr.py 第 1、20、24–34 行固定一颗，逐行核赢家和动作，每隔七行核所留轨迹与分数，打印说明。两个程序都不能给共用程序的实发号 [C37][C62][C65][C66][C83][C91]。|共用响应岗欠第五格实际成表的出具号、程序版本、纳入行列、交付与签收，正式账岗据同号逐颗对 F 和原序。尚不能把本格记为共用表已收 [C12][C60][C65][C87][C88]。|
|A04|ledger41.py 第 104–114、161–179 行能按身份复原池的索引、原位与菜单。第 189、194–206、251–252 行用槽外有效掩码核帧数与当前有效性，留在 history 的只有槽内轨迹和掩码。prelabel41.py 第 116–120 行出具发布、索引、颗号与窗数，parent41.py 第 112–119 行按同一发布核就绪。28H 接点另需独立主视图、全池次序、槽外轨迹和真实资格 [C31][C32][C35][C57][C59][C60][C77][C78][C83]。|旧预检回执未证明主视图及槽外坐标已交。共用历史出具岗和本格保管岗须按同批号对独立原序、全池及槽外有效历史、速度来源和有效位、可换资格与接收签认。不能把缺失资格填成不可换，未重跑适配 [C31][C60][C78][C87]。|
|A05|downstream.py 第 20–41、62–72 行逐位核动作键、操作后成员、候选数与动作数。check_records42.py 第 181–188、196、515–517 行在另一端按非自车槽数 m、槽外数 k 核顺序行 m、菜单行 1+m+m×k，并将可换位对回菜单是否多出替换行。test_read_mtr.py 第 30、33 行只核候选乘积和动作总数 [C35][C36][C66][C68][C69][C83]。|可核菜单和可换定义。仍缺 K2 实际出具号、同版行名、删除和换入的等次选择及计数、固定候选支持、真实分母和终收。共用 K2 出具岗与本格正式账岗接同一版，此前不将潜在菜单数填为已取次数 [C12][C87][C88]。|

### A11　原票 12749 的软件与交接范围 [C29][C30][C54][C55][C96]

- 原派发第 194、202、232 行分别指向余段、整件及接收器。保管岗交班第 28、34、51、53 行与统筹核收第 35、37、50、68–69、83–84 行对回相同的引用。保管岗交班第 15、20–21 行记录两段收妥和原帧回核，统筹第 16 行界定 H 的已收范围。只用原普通回执复核版本，未开旧流 [C27][C29][C30][C53][C54][C55][C89][C90][C95][C96]。
- check_records42.py 第 464–485 行按原生单换列取含不换的上界，核窗数和均值。其第 42–48 行对其他字段说明了仅凭表头绑定的限度。visit_tail.py 第 12–21、89、102–103 行核每颗的同表、同抽前缀和原带，给联合均值及均值之比，明确 joint95 为空。visit_receive_resume.py 第 95–97、115、167 行又要求该空值才接收。原生逐颗点带和联合点可沿旧收件，不能据此认定联合带已交或带已逐窗独立复算 [C27][C29][C53][C68][C83][C96]。
- 原生联合带及校准上界逐颗和合并点带仍须原出具与保管岗给独立的出具版本、支持定义和终收。同号现有投影不能补这些缺项。以上缺证均限本岗获准的文件链，未推断未生产或他岗未持有 [C01][C12][C27][C29][C53][C87]。

## 2　A18 验收计划、实测和 A17 的接合 [C01][C10][C85][C86]

[内存适配](a18_j.py) 只接独立端已经过身份、同批原序、总量、真门和选择核对的内存字段。输入与原 unpack 后传给 mtr_fallback 的前两对相同。未另做读取器或签发路径。原身份、受托门和整批独立比较仍在原处 [C16][C34][C41][C42][C43][C45][C82]。

|入口|可独立核的范围|仍由原批负责的部分 [C34][C41][C82]|
|---|---|---|
|A18.one_fold|一颗一折只消费所需头字段、同序折号、可换、C、CG、S 真门及基线、C 总量。O 为可换且 CG 关闭，U 再取 S 打开。按原序核两数及两组 C 相对基线的带符号和，保留有动作但无增量的窗。无需供体、其他颗、抽号或速度 [C42][C43][C82][C84]。|逐折接口不验证其他臂和完整交付，不签收单折实物 [C01][C34][C82]。|
|A18.project|三颗在全窗和可换窗分别核减 CG、减供体补位、减 N6 补位、减 S 单用及同窗 S 减 C。沿原双精度增量、原真门、同窗先跨颗平均、同抽和各支持真实分母。O 与 U 不替换分母。调用原独立端的 _prepare 和 _fallback，只返回 fallback 与 folds [C41][C42][C43][C45][C82]。|仍需同批三颗的各臂、供体补位、原抽号和独立输入。没有重取直接借菜单行。同窗解读门沿原交班第 17 行，本机手例无研究解释 [C16][C34][C41][C87]。|
|A17 原接点|原 analyse 第 41–45、63–75 行给两类速度掩码、组间配对、回退及中高段。既有独立端可接同批的 stationary 与 middle_high，未改未重测 [C10][C16][C34][C41][C42][C45]。|仍需有效同源速度、分层和切点。原 Peer 第 42–63 行核整份投影，A18 两字段单独不能通过整批核收。A16 两项前核及原域正式指令在实取前仍需具备。未拆单 [C01][C34][C41][C87]。|

[验收计划](PLAN_A18_J.md) 与 [回执](CLAIMS_PLAN_A18_J.txt) 在首跑前已核，填后 SHA-256 为 669f8b68dc531fb94c3d0cc9bf0480b283a37b9fcedc8ccc849119b8e5db3b7c。[检查脚本及手表](check_a18_j.py) SHA-256 为 b4a9dcf289ef8bd2ca42da965e2bf739b0dcfd4ba2229f4acbc385fb61328651。接点 SHA-256 为 a1d60572020ecd4c3a5c60e56321d0997c716e95e97758a0ed76a15cd720b008。计划第 2 节逐项载明预期、原式出处、正例和单字段反例。脚本首尾复核绑定相符 [C80][C82][C84][C85][C86][C92][C93]。

[首次原输出](records/check_a18_j.txt) 第 36–65 行，J1 三颗各五折共十五格、六十个合计字段逐格同手表，含空 O。十五个单改各拒为 review-values。第 66–68 行，J2 两支持各五行及逐折投影与原共用核的对应字段序列化相同，单改首抽首号拒为 matrix-order。第 69–72 行，J3 合并后的逐折字段仍同手表，单改第一颗动作头的原序摘要拒为 unit-order。共十七个单改拒例。第 101 行为总体通过，命令退出 0。没有运行原 28I 手例、真实收件、整套受托前台或现场环境 [C43][C45][C82][C84][C85][C92][C96][C97][C99]。

## 3　前提文件与破坏性命令扫描 [C04][C97][C98][C99][C100]

以本轮 Codex 工作区调用逐次保存的 [命令原表](records/calls_j.json) 为源，包括展开的 PowerShell 命令与退出码、补丁文件名及两次首次定稿前的草稿记录。范围从本单第 1 项至第 47 项。附 [本岗扫描脚本](audit_j.py)、[原样输出](records/audit_j.txt) 及 [前提文件表](records/premises_j.tsv)。表中 81 个位置按前提、背景、工具逐行列出，前提节号对应上文陈述。未检出远程或破坏性命令。没有服务器读数、SSH 调用和应有未见的本机指定文件。尚缺的外部行政证据见第 1 节，未列其目录 [C04][C97][C98][C99][C100]。
手工补列。两技能按第 07 版核，既有 proof_r.py 与早期验收计划仅作工具和历史背景。第 79、95 号脚本的 replace 是内存字符串处理。第 84 号只执行已绑普通程序字节，shared 载入原共用核。第 80 号只调本机文证工具并写其输出，文证工具依自身设计读取已绑普通件。未展开标准库、依赖库或门内子程序。截止后仅新增命令原表、扫描脚本与两份输出，读取相应摘要，新建本交班、相邻 CLAIMS_HANDOFF_MTR_WOMD_28J.txt 与 records/gate_handoff_j.txt。后两件以门实退为准。没有原址改动冻结件 [C03][C14][C15][C79][C80][C81][C84][C95][C97][C98][C99][C100]。

### 原版本用途 [C01][C12][C23]

SUPERSEDED-OK DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md 仅引历史交班中的命令标签与版本定位，无新执行效力 [C46]。
SUPERSEDED-OK AUX_REGISTER_20261228_r3.md 仅引早期登记和引用链，分工按本单 [C01][C88]。
SUPERSEDED-OK STOP_MTR_WOMD_28I.md 保留首错与前提，后续手例沿 28I 独立复核件 [C10][C12]。
SUPERSEDED-OK post27.py 原序及抽号定义沿旧版，未用旧入口取件 [C42]。
SUPERSEDED-OK fallback.py 仅作为原共用核核对新接口 [C43]。
SUPERSEDED-OK paired_i.py 沿原复核件的独立归约，新接点另名 [C10][C45][C82]。
SUPERSEDED-OK issue41.py 只用于定位历史演练签发 [C67]。
SUPERSEDED-OK read54.py 仅引旧交班绑定的读回规则 [C46][C70]。
SUPERSEDED-OK pre06_54.py 仅引两角色的原程序链 [C71]。
SUPERSEDED-OK b02_45301.part 历史候选，按原交班的设计标识比较 [C74][C83]。
SUPERSEDED-OK b02_45302.part 历史并列候选，未选作实发 [C75][C83]。
SUPERSEDED-OK b02_9602.part 历史并列候选，未选作实发 [C76][C83]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PARALLEL_28J.md | 50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PARALLEL_28J.txt | e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408
C03 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_and_pre_28j.json | 6a0e140cceaac5d996d55ee28caf4f15974a59d6413a4e79fef7cea313f083e7
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28I.md | b196adf8f934f7ed1f4fd98c8c6984d11e9de96dbc8f3ea6ec2e9444004796ed
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AUX_28I.txt | dade7b868d2a20020048a587162d9272b47f9b9a7b71fc7c653cc879a86ee30c
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_DECISIONS_28I_r3.md | 6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_FOUR_DECISIONS_28I_r3.txt | 7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\HANDOFF_MTR_A17_A18_28I_R2.md | 946045f829f49837d0f47d577c3f5bf8e6e8fae09a57616c5f66bc61dcb039b0
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i_recheck\CLAIMS_HANDOFF_MTR_A17_A18_28I_R2.txt | 4f35611d9665f9212b237e2aaa5b967c1eae15e1412bd6bd8a3ac1374e6d7652
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\STOP_MTR_WOMD_28I.md | 65a90225c9ed6e439d396886b0ebdf27ea3e1a484a240c14f17419124df557d0
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\CLAIMS_STOP_MTR_WOMD_28I.txt | 795bbec29118e85a2fee845d7557a6082eb828b87358a79dd6ad8685f11da3f7
C14 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\intake_j.py | 2d192b68ab37e231638a0a2ae24cf326d8ff8575282b6cf8bdd47b54a3f7f4d7
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\HANDOFF_REMAINING_28.md | d37643b6cc2ae7125403743e227eafc393cc2e21a77853dbf5eae8e189a8fa8e
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\CLAIMS_HANDOFF_REMAINING_28.txt | 3c347fb904cd0222fcd0a8df233f07f757a7854f214724035686ddcb2c037e65
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\ROOT_VERSION_HANDOFF_28.md | 264f021164b08259ae0e468b570f5d454122164f715cb3c43b432dffc119fda3
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_front_continue_pc_1228\CLAIMS_ROOT_VERSION_HANDOFF_28.txt | a68e60a9e4853481e2c3aceda53af54f65a64f49e2c8fcf68d7d4450ca685f35
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\visit_tail.py | 129e5e0926837f970860fca8bfba20cdfdffc89327d7cc47f7e86ea802ec1005
C29 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIVED_MTR_SCG_12749_20261227.md | 63005c08ea731c19e284e5b3704668ef6d976a29ec78dc33d38baa91011591e0
C30 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIVED_MTR_SCG_12749_20261227.txt | dbf8844b74d58ecd67f0886c70f2590825b9c0c2f6473327a7125c28183c305c
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\HANDOFF_MTR_WOMD_A04_28D.md | de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\CLAIMS_HANDOFF_MTR_WOMD_A04_28D.txt | 142a84441f1671f3556959eea8dc42d8f690ad798b1f5e63c283d88ccf6c0c3e
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\peer28.py | 64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\ledger41.py | 94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\response_table\read_mtr.py | 4ceffb614b5dcb674d94b16dd12aee0e33c52c633a09709151e12380690af7a1
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\reduce_remaining28.py | c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C43 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\paired_i.py | 573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\site241\pack53.py | 0ffbe71b65f124890383cede5f5caa966b8160d7b3050f5bfb8adc29721ff92a
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\visit_receive_resume.py | 3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\HANDOFF_241_RESUME_12749.md | 88a6cb531c56c6ece325f79f8dacb21434d2da6a24777ae7a555a6447de7370d
C55 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md | 8a4594044deeb126e3df9505ced228d2c5c4fcde8966107406edeb8a1a9c29de
C57 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\prelabel41.py | b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096
C58 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\release41.py | a96a48572ff818ffbcdb1c61b65ebc0faa6ba147412514777fa5982dd9a09787
C59 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\parent41.py | 95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1
C60 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\DELIVERY_MTR_WOMD_28H.md | debcfc3341bab79e99ec08cd47b7ba707f3366bf44f931ca4e5826b111966e11
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_pc28\records\am_premises28.tsv | 373107527a3347001aff7d9492ceb3d350abd5b077d9d4152ea5ff2de66fedc0
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\a03_sources_28h.tsv | 38a99b13cb321ce0f512b129da59e695dd7f6bc28a82f60609cf8b86999db503
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\response_table\test_read_mtr.py | fe98dcad596de41805d730f6516aab1d16884fb76a65e781638bdf2051c0aa42
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\issue41.py | 3ab8e081dde0f74f2c1db46a75f76fc68eb66fe09cb55601ad8c51d87f81385a
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\downstream.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\read54.py | 7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\pre06_54.py | e6192f7d36ee5cea1c0d4cd8ade9304f5025a35f29f1ab103247a6cfffe5a363
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\site241\b02_45301.part | ddcc89d593fa273bda4cb85d6976b43015811bc665787b7a21d490ba0bba2743
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\site241\b02_45302.part | c5cd2d81ca3035e4027aa5981bf3dcedc9f1e5924d05d3735764fe8d4c679d26
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\site241\b02_9602.part | 07e149c5c1709713fae71cd8b2558c7e798b22e2a79497d1f3c9640353b4e547
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\CLAIMS_DELIVERY_MTR_WOMD_28H.txt | 5486f1cdb0142a348704d988bb573ab53811dddbd6321faf0d8a67d48ea92ac8
C78 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\mtr_projection_h.py | 8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8
C79 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\lineage_j.py | d114b6f315cb38115bc4a24da1c0650edea4aef439a5a0a4a486347358815b59
C80 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\doc_j.py | 076c9ef8d38abf3fc44c5008c2e5a787063b057b1a18745b2d4d1f1e6f30b647
C81 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\records\intake_j.txt | b396167a316f9346ea168fbb6adb998c6652cee0eb3942bfb6cf836fb61fa922
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\a18_j.py | a1d60572020ecd4c3a5c60e56321d0997c716e95e97758a0ed76a15cd720b008
C83 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\records\lineage_j.txt | 0ca9a24f361494a6b5dc7d44106a6b79da113c4197427a14dbb8e0a8a314b67e
C84 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\check_a18_j.py | b4a9dcf289ef8bd2ca42da965e2bf739b0dcfd4ba2229f4acbc385fb61328651
C85 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\PLAN_A18_J.md | 669f8b68dc531fb94c3d0cc9bf0480b283a37b9fcedc8ccc849119b8e5db3b7c
C86 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\CLAIMS_PLAN_A18_J.txt | 1e722575306af12227d05a1712905035a344faf57eb381d9b229f940d8f41f2d
C87 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_28i\records\rows_i.txt | c1e78ceee1a9b84ec4c6d008aa1ac755938e238b6a280e6fc7f2d255e5ed742e
C88 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001
C89 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_SCG_RESUME_ONCE_20261227.txt | a210b251d03fbf196bf3c76e9b3c832af06188810b7c37806941a94ac0e9c0f7
C90 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\records\CLAIMS_HANDOFF_241_RESUME_12749.txt | 18854ba1af9afdd9d571563bc674eb5b57cfde50b858351c3a3219a2d45f3c75
C91 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\aux_mt_28.json | 82d3b341651bd99f79b2cf70427a7e7f050b2fb493aa9d1c87e589addaab3792
C92 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\records\check_a18_j.txt | 194c902c0f13178f4b33846eb2de07a0e7f0cf25557d4c917b80172fc1991d66
C93 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\records\gate_plan_j.txt | 4e4336f16dc8dd6b4a12235cc62ca608e370f128991b83ad3b0d1d23373e00cc
C95 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\trace_j.py | 1e9eec39b3d2e7da71832ba74bc107fe13c5b90e8431a88f6949eaaccda9639a
C96 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\records\trace_j.txt | 0b6b5f2d8f5db79fbb91f342e1010e8889915130f99b2951bad70b95ad0583fd
C97 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\records\calls_j.json | 89a75258b351d0a9178642883f3bd538f51ba410c591b5967621cf6e298048a9
C98 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\audit_j.py | 21ef23737877754478ca9578d498f74279ccb7f1c5eb438dc6c34e921d85c585
C99 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\records\audit_j.txt | b9e90221c47ff00e38f54024cbd330858ae0b8b76b8db6ca5f9fecf8ac6b1a0e
C100 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_mt_28j\records\premises_j.tsv | b4c60afd52d0f8da6fedf0a1b61a8be867341435b57ae10416174b50d7eb5225
```
