# MTR WOMD 合并后交接与同源速度本机备审 [C563][C618]

Tier 1 - 误认速度或调换批次都会改变分层。保留既有首读和首跑证据，实取前先核准接入 [C560][C563][C618]。
Action: none
台北 2026-12-27 01:24。本件只交本机候选、首次小例和待核接点，未接站、未打开原造数或研究实物，未获实际 HELD 或任何表内数值 [C563][C618][C634]。

## 0　结论与第零步 [C563][C618]

同源速度三项及分段两项各一次小例通过，两个候选分别为本目录 speed27.py 和 segments01/segments.py [C606][C611][C624][C629]。
本批未交可独立实取的入口，无现场时段或本次实取凭据。具体入口、独占计次、独立认证与只出汇总的接收端仍需核准，之后先过两份原造数才能接正式汇总 [C560][C563][C618]。
原单及补单均先核旁证存在、文件摘要、填时后的正文摘要和末行通过，再核正文 [C563][C564][C602][C603][C618][C619][C620][C621]。
另核同源速度问答、二十一件本机来源和补充分段便条及相邻回执。只核便条本身，时序转述依该便条，不追索其引文 [C560][C604][C605][C600][C614][C615][C622][C623]。
对照原件，双速度定义分工明确，旧三份记录不提供拟合速度，原分层算法与本单相符，分段据新单取代此前待定处，未见推翻派发理由的实证 [C402][C403][C408][C453][C505][C600][C618]。

## 1　同源速度的最小边界 [C560][C563][C606]

原程序 ledger41 的第 148–178 行把输入清单与另外两份清单核齐，原序是 INPUT.windows 中 meta.window_id 的次序。index 同时含原序、来源位置、字典序和菜单，不能从它反解键或可换位 [C401]。
本候选不调用原程序的 roster、histories 或账本入口，不再取选择清单、场景、其他动作或轨迹列。第 62–150 行先核整份输入清单摘要，再只保留各窗键、相对成员名与成员摘要，其他值仅跨越结构 [C401][C606]。
原放行中钉住的输入清单摘要和原根绑定须由保管端预先从独立认证的首读许可交给 Parent。另从已验交接取窗数、index 与原序摘要，并核对每颗最终 F_acted 的 source、index、order_sha256 及可换位。候选只接收这些投影与同一不可变缓冲，不从输入自身生成许可 [C401][C18][C17][C453][C606]。
成员名依原键的 UTF8 摘要前二十四位构成。清单顺序、唯一键、数量、原序摘要、逐件名称及完整字节摘要都须相符。将来现场的绝对根、属主、普通文件、无链接、前后同件及只读核对归原保管入口，沿原 Files 第 69–90 行，不把成员名当作授权 [C401][C606]。
第 153–249 行核过整件 NPZ 才解析 ZIP 目录与两个本地头、NPY 头的类型、形状、布局和长度。支持普通存储与 DEFLATE，以及行主序和列主序。压缩流按需解压到目标字节，越过的字节不作数值解析，不解码整数组，不提取其他成员 [C606][C607][C611]。
原形状分别为 32×21×39 的小端单精度和 32×21 的布尔掩码。只取 s0_obj_trajs_mask 的自车第 20 帧一字节，再取 s0_obj_trajs 同处的第 35 和 36 列各四字节。有效位须真，双分量有限，先提升到双精度再取 hypot，单位米每秒 [C401][C403][C606]。
features 第 33 行的末两有效位置差用于另一特征，第 35 行的 v0 沿 cache_build。候选不调用原整段特征计算。小例用另设的两个位置验明若混用会改变两套分组 [C402][C403][C408][C607][C611]。
外折用原键加原前缀的完整 SHA256 整数模五，并与原口 C505 的计算复比。可换位取已准同流 F_acted.replaceable，逐颗同位，原 staged 第 208–214 行来自可换菜单，未用 S 是否出手或增益代替 [C402][C18][C17][C505][C606]。
沿 C505 第 77–101 行，逐折只用其他四折可换窗作训练，线性九切点，并列向右，在全窗评价。主分组为最低三层与其余七层，固定组严格小于每秒五厘米。缺折、缺训练支持、无效当前帧、无原序或支持证据时停止 [C15][C16][C336][C405][C406][C505][C606]。

## 2　接入顺序、次数及资源 [C563][C606]

候选 Flow.stage 依次接 planted、blank、formal。前二者分别限原机 cl1346_pre06_b01 下对应的 root，排除 a01 试算。每份只接 20261006 单颗，不构造 07 或 08。正式入口限 mtr_womd_first_read_run1 的原根及独立核准的放行件，按本号三颗登记顺序 [C331][C332][C74][C606]。
每批先由外层独立钉住 Case 的角色、根、放行摘要、同源 Parent、原行政凭据、设计与程序身份、退出及原交接。造数按 read54 第 29、59–88 行核 MADE 的原设计、程序绑定及各自放行身份，只用已认证的相符证明，不取造数真值。两份的设计证明归属和正式放行归属均不得靠现场现算的投影摘要自证 [C331][C332][C606]。
每份核三次免标签退出、无未结 HOLD、实际颗次和末次 EXIT 与 CHECK 成功、首末行准确、HANDED 验收通过且 judged 为 none 和 open 为空。最终记录名取原 receipts 的有效末版。上游须认证原证投影及次序，Case 指纹只核交来的是同一批 [C74][C18][C331][C606]。
首批通过身份核对才给同批的 acted 缓冲和 source。先核原序与可换支持，输入清单至多一次，每窗一个已核 NPZ，按原位取满即停。后两批禁止再给 source。只在三批同一输入、原序、index、根与可换支持都能独立核同的条件下，共用原域内存中的速度与支持 [C560][C606][C611]。
每批按颗把 F_statistics、F_acted、F_product 各末版整件只取一次。双流分别为无标签速度输入与原已准汇总缓冲，按原序见证连接，支持核对与完整归约共用已取的 F_acted 字节。三个角色合计五颗次，最多十五个上述记录缓冲，按批释放。首次清单加每窗一次为整批共用额，不按五颗次重复 [C18][C331][C505][C606]。
具体脚本和范围核准前禁止实接。将来 review 在原域用 pre06 单颗逐份完成原低速与借菜单检查，外层独立 confirm 两份同一脚本的通过凭据，任一缺失都不能进正式取件。正式三颗才用 three 接原共用补位核。错批、缺先验或异常使该实例停止，保留原证，不重开、不自补 [C329][C505][C606][C611]。
原始清单、各批独立身份、认证可换位、配对摘要、三份记录、实际通过回执和正式汇总均未实取。接口中的 source、acted、review、confirm 只是受托宿主的必要位置，本机只给替身。权限缺项、三批身份不一致或不能在同进程保持时即停，不扩到其他资料 [C560][C563][C606][C607][C618]。
按原 5858 窗规划，速度、外折和支持三列为 99586 字节，五套九切点另 360 字节。成员数值解码合计 52722 字节，实际读盘仍须计整件，清单、键、单个最大成员和原缓冲大小待原域核实 [C332][C606][C632]。
原同抽矩阵 234320000 字节，补位五百行双精度块 23432000 字节，三颗十七列约 2390064 字节，分段的百行索引与计数两块约 9372800 字节。建议在整件与清单等实占之外预留二 GiB 主存供库和临时量，单进程按批串行，不需显卡，不新增逐窗落盘。以上为规划，峰值和时长均未测 [C505][C606][C624][C631][C632]。

## 3　中高段单独增量 [C600][C618][C624]

旧两格是在看到逐层符号之后选界。按本次便条，MTR 首颗 06 开标签前本机已有分界文字，事先页第六项漏写数字，首读后才补明。分段配对带及具体报法依本次补充列为描述性附录，无新增判据 [C600][C618][C623]。
新增仅在 segments01。原岗把 C505 第 271–300 行使用的同序、按通过颗等权平均的逐窗 S 减带门整段修正交给 appendix，连同已核原序、index、名单、原层号与折、五套原切点、同一只读抽号、原 P10 汇总与原容差 [C505][C624]。
接点必须在同次受托进程保有 checked_rows 和 partition 的时候。C505 的最终字典没有逐窗差，不能靠它事后还原。宿主须在该处把同一逐窗差和原 P10 结果交给附录，在已验抽号处固定 SameBatch，不能由待核附录自己补凭据。现有分析件和前述速度候选均未修改 [C505][C606][C624][C632]。
使用从零起算的 v3–v6 与 v7–v9。逐折按原第七切点报告米每秒，并列进右层。两段不交不漏，合回其余七层。固定小于每秒五厘米的组不细分 [C600][C618][C624]。
每段只交窗数、组内每窗均值、同抽双侧百分之九十五带和带符号全窗贡献，量纲毫米。重复出现按次数计，每抽分母取该段当次窗数。空支持留缺，单个空抽保留原点但带留缺。贡献除全部窗数，按点和同抽核回余七层，禁止把组均值相加。原低层、固定分组、I、R 及其他原量不改 [C505][C624][C629]。
原 C505 的 middle_high 待定标记仅在输出说明中由本次独立附录取代，原文件与原返回物保留。只输出核准范围内的汇总及固定缺项类别，不出逐窗键、速度、增量、原值或错误正文 [C563][C600][C618][C624]。

## 4　前一交接收尾，仅沿用已核事实 [C563][C520][C528]

前次计划首稿因表头缺出处停，原拒件保留。另名 PLAN_PC27_r2 只补表头引证、说明取代关系，未改脚本、输入或预期。其后首次本机输出有 295 条观察与预期对照，其中 41 条为预设反例。后续助手混用了材料清单和正文引证两套编号，空路径的原命令和报错仅作停报证据，未补查、未换路、未复跑 [C563][C520][C521][C522][C523][C524][C527][C528]。
原行政交接以已收的上单为据。本号合并子程序的实际退出与合并验收分开记，前者成功、后者码二，沿用已收行政口径 [C563][C453][C507]。
原 check_extra42 先判错误，再判缺证书，再判保留项。仅凭码二不能知道具体栏目，当前实际类别仍未知 [C563][C453][C507][C529]。
若另获行政投影许可，原保管端只认本号已交的第 12741 号、三颗通过、对应原根、原放行摘要、joint/a01 与同次退出身份。EXIT_joint_01 的退出及流摘要不能单独认证整份 JOINT_step_01，须另有可信绑定。先核同号身份和时间、只读普通文件及无链接，证据不足即停 [C563][C507][C529]。
仅向 held27.project 交 binding、exit_rc、status、acceptance、out 的原域投影，要求 exit_rc 与 status 均为成功码、验收二及原末行。逐行白名单只回去重的栏目与固定类别，限小格、缺损失支持、投影区间未定义或补充表执行占比不可用。缺行、陌生行或冲突只停在 admin_unclassified，不返正文、文件名、行号、计数或数值。此项与速度件分开授权 [C507][C520][C522][C563]。
主表、补表、证书、统计、投影、分型、终点和退出等原交接件均无本轮取件权。分析流只拟接已批范围的三个 F 记录，不读逐动作账、标签、预测、F_gain 或 F_pick。原造数位置及验收次序见第二节，小例通过不等于两份原记录已经核验 [C563][C560][C331][C332][C505][C529]。
按原手册和 staged 第 138–149、174–214、348–360 行，全件按原末版摘要核过后从同一缓冲读头和小端双精度列。校验原 F 来源、种子、名单、单位、原序、index、可换位、各臂计数与三表 gate。容差取独立核准的原值，若该值不能与各颗头一致须停，不合并放宽 [C17][C18][C505]。
总量先逐窗减校准再作增量，W1 对 S、W4 对 N6，W2 对 S 总量减 N6 总量，原逐窗相等与容差复核保留。先在每窗按可用颗等权，再窗等权，两颗以上才报合并，单颗明列，无通过则留缺。登记二万抽按同一窗序，原统计头只见前两千抽的摘要，余下靠原确定性算法同序重建，尚无独立原全矩阵凭据 [C15][C17][C19][C453][C505][C528]。
两套分组分别报覆盖、四臂相对校准的组均值与带。D0 和 D1 为两组 S 减带门整段修正，I 在同抽内相减。各组占比乘组均值合回全窗差。回退臂只在低组把修正增量置零，R 为全窗 S 减该臂，核对低组 S 和余组 D1 的加权重构。两种分组若有分歧写依赖分组，D1 带含零不推出优势只在低层 [C15][C16][C329][C505]。
借菜单行用全窗及同一可换支持，两臂均按原生总量、原弃权处理，逐窗 S 减 Sdonor 后按原抽号求带，再从两臂原二进制数各自求和复核。原主表普通八列中只定位到全窗 S 的同层原点，须有原 MTR-F 的 S_S0_mm 未舍入表示才能独立对回。全窗借菜单及可换支持的两臂缺同层独立列，明确记未证，不用内部恒等或展示数代替 [C315][C505][C520][C528][C529]。
补位沿原共用 fallback 文件和已核 mtr_fallback 来源，仅正式三颗接口可接，原单颗造数不能虚补三颗。令 a 为 CG 实动，b 为 S 实动，c、g、s、d、n 分别为原 C、CG、S、借菜单及 N6 增量。四差依次为 (1−a)s、(1−a)(s−d)、(1−a)(s−n)、a(g−s)，同窗行为 (1−a)b(s−c)，开而零增量仍计 [C28][C337][C505][C522][C528]。
全窗和可换支持分开。逐颗逐折在可换且 CG 关闭的 O，以及其内 S 实动的 U 上留 nO、nU、sum_C_F0_O_mm、sum_C_F0_U_mm，先计带符号和再合折核对，空集与不可用分开。尚无独立逐折计数时明列缺证。第一差下界为正才按更正读同窗项，不能据补位差给挑窗能力定论 [C28][C337][C505][C528]。

## 5　验收计划、前提与操作扫描 [C563][C618][C635]

速度计划与回执见 PLAN_SPEED_PC 及相邻 CLAIMS，三行列检查脚本、摘要、来源、通过例和单字段反例。首次输出 124 条观察与预期对照，含 22 条预设反例。四种布局和压缩组合、整件先验、原序、同形换件、掩码与双分量、切点和两批先验均见原输出 [C607][C609][C610][C611][C612][C632]。
分段计划与回执见 segments01 下 PLAN_SEGMENTS_PC 及相邻 CLAIMS。首次输出 35 条对照，含 6 条预设反例。小例中段十七窗、高段十八窗，贡献各为带相反符号的三百零六除五十。四种重复抽号的带只用于验算，错层、错折、错抽号、错贡献、漏窗与错分母均按预期拒绝 [C625][C627][C628][C629][C630][C632]。
本批核回二十二件新增文件的字节摘要，候选、脚本及前次 C505 的前后摘要在两次首跑输出中。对照行含重复核同一性质的记录，不作独立科学检验计数 [C611][C629][C631][C632]。
前提底单 records/speed_premises.tsv 逐行列前提、背景、工具和支持节次。前批扫描与前提依原单第十二行原样沿用。补单第零步在本批记录目录，增量代码、便条核据、计划和首次输出另在 segments01。未对任何实际档案作存在性判断，不列目录找凭据 [C563][C620][C621][C623][C635]。
破坏性命令扫描附原件 records/scan_speed.txt，完整调用输入另附 records/speed_calls.tsv。来源仅本会话第 29201–29506 行的当批快照，四十一次调用，含补单。两处词面命中在第 29318 行释放 Python 局部变量和第 29428 行的小例英文注释，未见文件删除、外发或服务器命令，无本批 SSH 号 [C633][C634][C636]。
扫描不展开运行库、绑定文证程序的内部读取或快照后的命令。人工补记为读取本批扫描与摘要、编写本交接、按已钉文证工具填时核引证及读取相邻凭据，文证是否通过以相邻原回执为准 [C608][C626][C634][C635]。
到此只交本机备审。下一接点为统筹核准具体脚本、原域独立身份与次数、同进程受托接口和最小汇总范围，再按先原造数后正式的顺序另交。没有真实读数、实测耗时、科学结论或现场授权 [C560][C563][C618]。

SUPERSEDED-OK features.py 与 features_v1 同时受原程序绑定，分别辨明双速度的用途 [C402][C403][C408][C453]。
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md 原分组与对象保留，第六项依本次便条补明 [C15][C16][C600]。
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md 原读法继续有效，借菜单为另外一行 [C15][C315]。

```claims
C563 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_SPEED_SOURCE_PC_20261227_r2.md | e46131064c6865cab8abafde652634cd9a5b2ac7a7e55efa5368c9309d8ce9ba
C618 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SUPP_SPEED_SEGMENTS_PC_20261227.md | 32a4361c6470d766d3793fc7a824867101ce9e1be954a436bdd3bdfe79c57a0f
C560 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_SPEED_20261227.json | 4b593b62aa08e891fbcc9f23256d1ff482549d2fa9c1c3860dc1056a8a2fd080
C634 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\scan_speed.txt | 18d024fdf3177d11620855757c8763967f7ca4fa6e262716e3a8095a5087b541
C606 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\speed27.py | 40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0
C611 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\check_speed.txt | 254321b10bd096ebb5bd59947af014a34230f7b7d3d76e8b202e26be6a0ca519
C624 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\segments.py | 2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09
C629 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\records\check_segments.txt | 9f4a5d41b83f6ef431cff0dd01e6cc334d380b7baae82fc32cc09e30a684f0d7
C564 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_SPEED_SOURCE_PC_20261227_r2.txt | 0532c2b7ff9fb60121147d3c04500969853834791470a86eca05df15b33d2361
C602 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\step0_speed.py | 967d75969773b53050c0f43a230a5856a35e050c5ae94c2fbf72e6a0268dd446
C603 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\step0_speed.txt | f02a500f61406e4a11c233c6b1db76f799295f1b778e0bf14fb18320359bcd95
C619 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_SUPP_SPEED_SEGMENTS_PC_20261227.txt | 79f324344e42fc026d37233f29048fa83f9ccb0e3e8b09efe05107267fc5e471
C620 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\step0_segments.py | 01cff8035cc099d218befcb975ff06fde7b4d5b11b65f59a91ce617c16215d3b
C621 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\step0_segments.txt | ebe90024f4aa24a57fec40be095e705810001108860f89298ab4004c795ec257
C604 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\speed_sources.py | 84c0c105b264f7f9e44a69aad1c28e9aa308c2694a7ec048bc05111163a6e331
C605 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\speed_sources.txt | 302c6c6f68503dfd5ae1420321604e61ffaed17f74f9a23b2a482465ef5228cf
C600 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.md | 669e149db333ed828645131323c3c5a42ac302526b03716ac6144d6213c15e3d
C614 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.txt | 2b16b7e014794c80b3b5a586eeed176517ec5ff356311b4daebd9fb5772d49fa
C615 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_SEGMENTS_20261227.json | ae055be8b06688021fd719d229c3c3d81ea575b95c64f3f710a146122b808d85
C622 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\records\note27.py | ae6bd44dc9a6844cb553b2138eb7841ab8b5cece045b6b7aad0245679216e661
C623 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\records\note27.txt | 39820a43bed83eb31375c936fff36f32b0e2e5be9fc37dbf03a26470eb067817
C402 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\features.py | 3115ff914ab032334c8caa6374520de919efcea9e71f024ccddbad06a88fe82a
C403 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cache_build.py | 35bc4026e9151c855b86a97bd49a84f49e3b451970db47a9d303ece1b99c3f77
C408 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\features_v1.py | ab19a4a2452f44ae01894b53b8e0ca7aaf5820a5913651553ab1115395ee86e3
C453 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_postjoint_source27.txt | 6c8239187415d8727d0763a379c5d2d01c1fcb9463826aa2df69370eb1507de8
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C401 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\ledger41.py | 94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C607 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\check_speed.py | 3b7fc7169f2c43937956f0815574abb0d8370edd95d8853fa42cf61dcd80e88f
C15 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82
C16 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C336 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C405 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\analysis_core.py | 5028de3591189d8d30650ae8c21b05dcdca765c7ecb433ebab6e15df200b8f35
C406 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl243_core.py | ffe00148341ee8612e986268d5478116f0e4bbe630a3517702bbe8092921a8f6
C331 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\read54.py | 7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb
C332 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C329 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.md | e1f830ebff702ae8708097b10e9b4b8b418e616107bd2215b3920bb439d4fc12
C632 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\summary_speed.txt | e75c023a6438ece21bddc7f9047718a3bcd5e4c7f510e1b88afccf67c877a55f
C631 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\summary_speed.py | 106085c25906e55e52e31fd5166cf31804e0fe0b93e8d2233fd8e5b8b9a044c7
C520 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\PLAN_PC27_r2.md | c114ecba2a38a8cb2af856e291ba2fe51132f3b461dda58d41b79afc1b33c347
C528 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\records\evidence27.txt | 44d4a3721ffa2e447d8bce5a5600ddf5178a881c3cce12d7fbb0fae45005158d
C521 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\CLAIMS_PLAN_PC27_r2.txt | 957e9bc490508c51ff50241f1e1d804eabc4ea9e4686a79eb97a9aae9d3de867
C522 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\records\check27.txt | 81230991044c6e585e6f44ba280ded055d4ca3e3b509bc358d5c4db2692941dd
C523 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\records\header0.txt | 0c44f9f51491ee105b7bb147276faf58ffddf3d9c97cf1e9f3d696e7cafb92fc
C524 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\records\revise_header27.txt | deb3962de19921a9cde2513c747b87b2c4516ccfabd2f4291d61dd939b2a20bf
C527 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\records\lookup_stop27.txt | e018ecf84397ac9132b49f51b198ee481681124f2e02a4b47cda94c54c8deb62
C507 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\held27.py | c0e581eafe7404965722276309b9125f8b7bbc5b02aa4b150e4d43cc66052575
C529 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\records\bind27.txt | 7923f455123b2fdd5b3ae94346afe3342103e5e36cd1ad63c327af32f180736f
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C315 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md | b396f77a1e747ff8ef125e117463330f8709a9e5e8d9cd7edb02fafa835a6a6d
C28 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WOMD_FALLBACK_POSTJOINT_20261226_r2.md | afb6f0f802b2535aaad7eee2654c17f424d8e5b0c759f48ca7c4426d015e535c
C337 | sha | T5\cl_mainline_coord_resume_20261226\takeover\QUEUE_FALLBACK_SUPP02_20261226.md | 97e10e9848e224470c104097d1074736e6dae9c766bf7435ede5942959a9cb72
C635 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\speed_premises.tsv | a09b8dc2b26555ea900c46a1b50fd8d840d8cda0f47bfa7ff8928e5059a7dec2
C609 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\PLAN_SPEED_PC.md | 05b5c476a2b015b3d6e2ee2acb56698796d0ea5e225e7bfb0d6ae869e1b599bb
C610 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\CLAIMS_PLAN_SPEED_PC.txt | ac25e92b2942e4d26cf844b90f56176a2459b0f0c149bb7d18e8ae1df5a7e24c
C612 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\doc_speed_PLAN_SPEED_PC.txt | 89a92ed55361dca3ad096cbb4a29ac8ac100bf81e9ab51bf45eb3ea02c6e60be
C625 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\records\check_segments.py | 7851b4c89a54abf1e054a1d8b4bcfe667e29647ad5b77b93fb5fff2ce61a166f
C627 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\PLAN_SEGMENTS_PC.md | ea29c2925bb4104e7fdcb080ef8bbc872a7a721be540b4e868093dcdef7aa3ce
C628 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\CLAIMS_PLAN_SEGMENTS_PC.txt | fc5d83608d4536ca2ae1409ddf71e9c63513ed112c18d03999d0f14088602f17
C630 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\records\doc_speed_PLAN_SEGMENTS_PC.txt | 8bb28bd6d914c33eda50fca5e2f029672b2aa738da6933fa96f92df8fe4c3f98
C633 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\scan_speed.py | bc91253653a313a0f293449917bc72374eca9eaba434fb52827638db3083d016
C636 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\speed_calls.tsv | 896cbf1332ab904e9b3df8f5ee701c9b9d3874addb2a76fa89d0ba64d0f76911
C608 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\doc_speed.py | 47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c
C626 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\records\doc_speed.py | 40cb7207146e9b83cf6b318f33f3cc1b9378ade7f757ab1d2ae4cb5c034ba30f
```
