# MTR nuPlan 开发 06、07 受托执行保管程序与软件接入 [C5100][C5101][C4400][C4401]
Tier 1 - 受托执行保管岗交统筹独核，原四笔权限、业务和现场均未动 [C5101][C5102][C5191]。
Action: none
台北 2026-12-30 12:33。两颗首门已有实际保管实现，原入口的 connect、bind 用本机虚构凭据验通。正式工单未签发，持有程序摘要不能代行本人贴签或独立批准 [C5016][C5017][C5176][C5185][C5174][C5183][C5102]。

## 第 0 步　派单与原件 [C5002][C5003][C5027][C5028]
按第七版双技能与核对纪律 v4，先核两份旧单相邻回执、末行 PASS、填时正文与收件摘要。统筹本次任命和认可范围见本会话原记录摘录。旧单的实发已结束，现场观察和可信来源分列。批准的两个投影与原锁和原角色一致，旧发行变换差异仍保留。旧版仅有替身保管方，本次补实现不改变原文。两颗共用版本与分别核销、独核与执行分工、现场和本机范围均未见相反原证 [C7012][C7013][C4400][C4401][C4600][C4601][C5000][C5001][C5100][C5101][C5102][C5103][C5105][C5106][C4424][C4425][C4622][C4623][C5107][C5108][C5109][C5145]。

## 1　直接供独核的原入口和字节 [C998][C994][C995][C5025]
- 01_s06_f3 用 keeper06.py，keeper_pin 为 a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a。原 WORKER_06B.in.json 与 link06_b.py 不动。取本目录 records/WORKER_06G.in.json 的 worker_template。records/REFERENCE_06G.in.json 是待补审稿。records/BUNDLE_06G.in.json 为给部署与导入复核的原规范字节，摘要 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b [C5016][C996][C994][C5034][C5035][C5036][C5110][C5173][C5180]。
- 03_s07_f3 用 keeper07.py，keeper_pin 为 baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1。沿原 WORKER_07B.in.json、link07_b.py，取 records/WORKER_07G.in.json 同字段。records/REFERENCE_07G.in.json 和 records/BUNDLE_07G.in.json 各为本颗独立件，后者摘要 14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a [C5017][C997][C995][C5037][C5038][C5039][C5111][C5182][C5189][C5190]。
- 保留原层级、控制目录及 LOCKS。两颗都从原工单执行启动探针，原 link.main 按本颗真实摘要装载保管程序。只在最后一次确认相符后才按原 f3、请求路径及请求摘要交参。G 稿只代填保管摘要。原 B 稿必须另保留给程序核回。余下三个替换和 worker_sha256 尚待独核最终字节，未生成可直接发送的命令 [C998][C994][C995][C996][C997][C5234][C5235][C5199][C5200][C5174][C5183][C5166][C5137]。
- 两个独立软件角色来自原 host_q2.py 和 official.whl。join_g.roles 接回原 independent 与 attach，逐颗使用 release 的 build、template、gate，分别对照原 IMPORT 和 BASE。Python 只用批准的同版安装锁，h5py 只取已准二十个扩展。每颗二十一个原模块、二十一个原生扩展含 NumPy 一个。其余五个实载扩展只沿用已验事实。CL131 的五个补充源仍归原同进程见证 [C4422][C8476][C1122][C1024][C4811][C8492][C9813][C8928][C5025][C879][C880][C888][C889][C882][C892][C884][C894][C7930][C5144][C5146][C5152][C5170][C5171][C5175][C5184]。

## 2　保管人接法和真正缺项 [C5016][C5017][C5101][C5102]
**可先给审核方的输入**　两颗各以 BUNDLE 原字节送版本部署与导入审核。原 reference 的 documents 已由独立发行原件补到四项，还缺部署和导入两项独立审核原文，以及 Wayformer 评分环境持有人提供的主机和三版本原文。这三项可同时办。相同来源可按真实覆盖复用。peer 比较只记录同异，不要求同机或同版本。部署和导入绑定值应取本颗 BUNDLE 摘要，须实审后才填 reviewed_before_entry、peer、三份原文摘要并独核最终 reference。未把本次中间件摘要作最终许可 [C5035][C5036][C5038][C5039][C5172][C5181][C5147][C5148][C5149][C5150][C5216][C5217][C5218][C5241][C881][C890][C883][C893]。
**保管文件**　控制目录下 custody 取本颗原 B 工单、reference.json、inner.json、admin_link.py、request_r2.sh、THREE_4.txt。inner.json 的原字节分别取 P06_REFERENCE_29H.json 与 INNER_707.json。request_r2.sh 只当历史软件锁。host_q2.py、official.whl、cl149_gate.py 按原字节给 documents，独立意见分别是 deployment.doc、imports.doc、wayformer.doc。投影文件为 PYTHON_30G.json、H5PY_F.in.json、PUBLICATION_6.json 与当次 site.json。原程序仍从控制层直接取原 BASE 和 RELEASE_4.json，根目录不换 [C5205][C5208][C5209][C5245][C5246][C5247][C5248][C5024][C887][C5046][C4416][C7697][C7696][C8476][C1024][C7936][C7937][C4422][C1122][C996][C997][C879][C888][C994][C995]。
**核签顺序**　独立签发方先给本步独有 issue_pin，作为尝试标识。以既有八件与单件安装原证、本步本号、已审导入及依赖映射交 route_7.site，审核方独核 site 原字节及其摘要。保管岗不得从实测自行生成批准。此前的行政保管材料摘要由 admin_link.project 独核，与工单的 keeper_pin 程序摘要分别使用 [C5206][C5151][C5219][C5220][C5221][C5222][C870][C7814][C7815][C952][C5213][C5046][C5165]。
**单据**　统筹对 custody/admission.json 逐字段鉴真，按保管程序的 _encode 序列化。限定 scope、issue_pin、owner_pin、desk_pin、keeper_pin、request、reference、site、station、prior。owner_pin、desk_pin 引用原权限与独立受理凭据，desk_pin 应取受理前已有的核验凭据，不能指向后生成的工单。station 取锁定当号。将该单原字节摘要作 issue，写入原 spec 和 @ISSUE@，再代 @REQUEST_SHA@ 及 @SPEC_SHA@。启动方独立核准最终 request、spec、worker、launch，保护控制根和导入根，独占原 attempt。启动探针再绑定实际父号和 START。此顺序无需预知启动摘要或让保管文件包含自身摘要。若不能保障独立核签和目录完整性，则不得调用，摘要形状本身不能证明持权 [C5201][C5249][C5202][C5239][C5240][C5203][C5204][C5250][C5251][C5252][C5126][C5127][C5129][C5231][C5232][C5233][C5165][C5013][C5010]。
**当次核**　06 前件为初次对账，prior 为空列表。07 的 prior 依序取 01_s06_f3 与 02_s06_score 的真实核销项，核两份 desk_receipt、站号递增和 issue_pin、request、start、worker、reference、site 六类身份各不复用。这只挡后颗受理。两笔评分 02_s06_score、04_s07_score 仍按原 prepare.candidate 和 desk，分别须本颗已核 F3、SETTLED 和本人专属许可。本次两个程序均只支持首门 [C5230][C5227][C5228][C5229][C5164][C5117][C5153][C5162][C5163][C5210][C5211][C5237][C5169][C916][C5102]。
当次受理还须实核独占和未用、日志与前件、可用卷和承诺、现场见证、实装和同进程模块身份。原 S03 匹配的 recording_id 与 vehicle_day 唯一性及 metadata.timestamps_us 的八十一个严格递增整数、索引二十对齐和全轴摘要均交同次组装原缓冲，在 A1 开读前核，不另查实物。任一不符保留原证停办 [C5154][C5155][C5242][C5214][C5215][C5244][C5238][C5223][C5224][C5225][C5226][C8308][C992][C993]。
**回读**　checkout 排他写 KEEPER_CLAIM.json，software 取四对投影，后颗另核 lineage07。keep_companion 原样留 KEEPER_RECORD.json 和 KEEPER_CONTEXT.json。原程序独占写 ENTRY.json 后，confirm 再核原件、双件和票据，留 KEEPER_CONFIRM.json 才回原二元组。均在原 attempt，故障后不回收占位、不重发。真实保护依赖外部受理方的持续保管与跨尝试核销 [C5138][C5140][C5139][C5141][C5142][C5143][C5204][C5212][C5122][C5123][C5124][C5159][C5168][C5016][C5017]。

## 3　验收计划和结果 [C5029][C5030][C5031][C5032][C5033]
原计划 PLAN_KEEP_G.md 及回执逐行给出六项性质、脚本与预期来源和单字段反例。首次运行前计划填时摘要 07eaf595390d4ac636aaf5e98e59e8430daa19f838480c07a44e7afcb72451d3。accept_keeper_g.py 仅一次，退出零，脚本前后摘要一致。原始输出 records/accept_keeper_g.txt，06 一正十四反、07 一正十七反，各另验本机实际排他首写与同名再写拒绝。均与预期相符。保管交接调用真实 connect 和 bind，进程、票据和审核方用虚构输入。未核 Linux 真实环境、现场存储、跨账户权限、实发或业务 [C5029][C5030][C5026][C5130][C5131][C5132][C5133][C5176][C5177][C5178][C5179][C5180][C5185][C5186][C5187][C5188][C5189][C5191][C5192][C5196][C5198]。

## 4　前提底单与破坏性命令扫描 [C5044][C5045]
附 records/scan_kg.txt 原样。来源为本会话 Codex 记录第 35444 至 36084 行。命令 86、调用 86、编辑 28，分类交叠，未解析为零。命中项来自独立资源单第 12890 号的一次请求及对应命令、选行、交接和扫描文本，时点与原件行范围详见该单底单。未见本次受托工程发站、删除或发信号 [C5193][C5194][C5195][C5197][C5713][C5714][C5715][C5716]。
前提与背景、工具分列并注明支撑节号。本岗控制目录限直层列名，命令见 keeper_basis_g.py 和 local_join_fields_g.py，原名见对应 records 输出。只对已点名范围报告未持有。程序按设计读取批准的字段映射及软件包成员。手补上单尾段 scan_g.py 及其输出、原两份交接和门记录为背景，本次扫描及输出、文证门填时、回执与摘要回读为工具。本令缺的是待签的行政和审核输入，不据此断言别处无件 [C5011][C5012][C5014][C5015][C5020][C5021][C5022][C5023][C5040][C5041][C5042][C5043][C5004][C5005][C5006][C5007][C5008][C5009][C5044][C5045][C5172][C5181]。

SUPERSEDED-OK P06_P09_SOFTWARE_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4400]。
SUPERSEDED-OK CLAIMS_P06_P09_SOFTWARE_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4401]。
SUPERSEDED-OK keeper06.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5016]。
SUPERSEDED-OK keeper07.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5017]。
SUPERSEDED-OK zero_joint_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5002]。
SUPERSEDED-OK zero_joint_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5003]。
SUPERSEDED-OK mandate_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5027]。
SUPERSEDED-OK mandate_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5028]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK P06_LOAD_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4600]。
SUPERSEDED-OK CLAIMS_P06_LOAD_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4601]。
SUPERSEDED-OK live_30g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5000]。
SUPERSEDED-OK live_30g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5001]。
SUPERSEDED-OK HANDOFF_PYTHON_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4424]。
SUPERSEDED-OK CLAIMS_HANDOFF_PYTHON_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4425]。
SUPERSEDED-OK HANDOFF_LOAD_12887.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4622]。
SUPERSEDED-OK CLAIMS_HANDOFF_LOAD_12887.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4623]。
SUPERSEDED-OK CONTACT_B.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C998]。
SUPERSEDED-OK link06_b.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C994]。
SUPERSEDED-OK link07_b.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C995]。
SUPERSEDED-OK join_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5025]。
SUPERSEDED-OK WORKER_06B.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C996]。
SUPERSEDED-OK WORKER_06G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5034]。
SUPERSEDED-OK REFERENCE_06G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5035]。
SUPERSEDED-OK BUNDLE_06G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5036]。
SUPERSEDED-OK WORKER_07B.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C997]。
SUPERSEDED-OK WORKER_07G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5037]。
SUPERSEDED-OK REFERENCE_07G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5038]。
SUPERSEDED-OK BUNDLE_07G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5039]。
SUPERSEDED-OK PYTHON_30G.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4422]。
SUPERSEDED-OK host_q2.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C8476]。
SUPERSEDED-OK H5PY_F.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C1122]。
SUPERSEDED-OK official.whl 只引用本单指定原版及其对应角色，旧许可不沿用 [C1024]。
SUPERSEDED-OK build_contact7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4811]。
SUPERSEDED-OK receive_f.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C8492]。
SUPERSEDED-OK release_q4.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9813]。
SUPERSEDED-OK CURRENT_O_NUMPY.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8928]。
SUPERSEDED-OK BASE_706.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C879]。
SUPERSEDED-OK IMPORT_706.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C880]。
SUPERSEDED-OK BASE_707.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C888]。
SUPERSEDED-OK IMPORT_707.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C889]。
SUPERSEDED-OK release_706.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C882]。
SUPERSEDED-OK release_707.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C892]。
SUPERSEDED-OK runtime_706.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C884]。
SUPERSEDED-OK runtime_707.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C894]。
SUPERSEDED-OK HANDOFF_P06_LINK_29Q6.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7930]。
SUPERSEDED-OK current_706.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C881]。
SUPERSEDED-OK current_707.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C890]。
SUPERSEDED-OK software_706.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C883]。
SUPERSEDED-OK software_707.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C893]。
SUPERSEDED-OK P06_REFERENCE_29H.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5024]。
SUPERSEDED-OK INNER_707.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C887]。
SUPERSEDED-OK admin_link.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5046]。
SUPERSEDED-OK request_r2.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C4416]。
SUPERSEDED-OK THREE_4.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7697]。
SUPERSEDED-OK RELEASE_4.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7696]。
SUPERSEDED-OK cl149_gate.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7936]。
SUPERSEDED-OK PUBLICATION_6.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7937]。
SUPERSEDED-OK route_7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C870]。
SUPERSEDED-OK HANDOFF_RB_12867.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7814]。
SUPERSEDED-OK CLAIMS_HANDOFF_RB_12867.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7815]。
SUPERSEDED-OK STATIC1_12874.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C952]。
SUPERSEDED-OK prepare.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5013]。
SUPERSEDED-OK witness.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5010]。
SUPERSEDED-OK desk.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C916]。
SUPERSEDED-OK HANDOFF_PREOPEN_30B.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8308]。
SUPERSEDED-OK before_06_b.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C992]。
SUPERSEDED-OK before_07_b.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C993]。
SUPERSEDED-OK PLAN_KEEP_G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5029]。
SUPERSEDED-OK CLAIMS_PLAN_KEEP_G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5030]。
SUPERSEDED-OK gate_PLAN_KEEP_G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5031]。
SUPERSEDED-OK accept_keeper_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5032]。
SUPERSEDED-OK accept_keeper_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5033]。
SUPERSEDED-OK scan_kg.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5044]。
SUPERSEDED-OK scan_kg.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5045]。
SUPERSEDED-OK scan_30h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5713]。
SUPERSEDED-OK scan_30h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5714]。
SUPERSEDED-OK HANDOFF_P12_30H.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5715]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12_30H.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5716]。
SUPERSEDED-OK keeper_basis_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5011]。
SUPERSEDED-OK keeper_basis_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5012]。
SUPERSEDED-OK keeper_scope_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5014]。
SUPERSEDED-OK keeper_scope_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5015]。
SUPERSEDED-OK local_join_fields_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5020]。
SUPERSEDED-OK local_join_fields_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5021]。
SUPERSEDED-OK source_inner_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5022]。
SUPERSEDED-OK source_inner_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5023]。
SUPERSEDED-OK accept_link06.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5040]。
SUPERSEDED-OK link06.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5041]。
SUPERSEDED-OK basis_current_o.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5042]。
SUPERSEDED-OK scan_current_o.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5043]。
SUPERSEDED-OK entry_basis_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5004]。
SUPERSEDED-OK entry_basis_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5005]。
SUPERSEDED-OK routes_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5006]。
SUPERSEDED-OK routes_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5007]。
SUPERSEDED-OK fields_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5008]。
SUPERSEDED-OK fields_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5009]。

```claims
C5100 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 2 | contains "正式认可软件基准 Python 投影"
C5101 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 4 | contains "职责直接指定你为 06 及 07 的受托执行保管岗"
C4400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16
C4401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_P09_SOFTWARE_30G.txt | dba921a302bcca24c3f8da2cbb1d982d3ea7f5a3b8e970664085bc59acc5bb5e
C5102 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 4 | contains "原贴签条件不变，不开业务"
C5191 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 136 | contains "No arm, enter, or scoring call"
C5016 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a
C5017 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper07.py | baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1
C5176 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 64 | contains "positive real connect and bind"
C5185 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 98 | contains "positive real connect and bind"
C5174 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 61 | contains "worker not issued observed= None"
C5183 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 95 | contains "worker not issued observed= None"
C5002 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_joint_g.py | b1e6a0b41754057060fb4a4a8cdbcb1b15301b77456f18aae43f50cab4e421c5
C5003 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_joint_g.txt | 2abe4c3c183577c886c99514c58e4522f9d5e8fa69fecc83bcc081973c48f45d
C5027 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\mandate_g.py | c2f9e32c02da351ad3e31e2eef8f80af41e9aef4c03b12a0bd09bcba46be29c6
C5028 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 2bd6ac6b3468c275abce2876895e134df47699d92c1723a32623191013125b46
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C4600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_LOAD_30G.md | 21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126
C4601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_LOAD_30G.txt | a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9
C5000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.txt | 94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce
C5001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.py | 99274f9f4bd8eabaa900095ad9d4cae72a09cd00f9d593746dd4cfd43a017b32
C5103 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.txt | 7 | contains "P06 independent current software pins"
C5105 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | 5 | contains "同版软件锁"
C5106 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | 8 | contains "无新接站"
C4424 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_PYTHON_30G.md | 1932ca1211a7ef28e90c9faeea0dfc7e75fa33b797288842c8c6fd363b93e4b5
C4425 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_PYTHON_30G.txt | 22ec4aeb2653b75e21b97c2e83f348bf70eb7ccc3fc130845e481b7453fa7f15
C4622 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_LOAD_12887.md | dc727735bf0be0605e17a679d6351f34a8327c48e91f40a3caaf5cb43d86a9ca
C4623 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_LOAD_12887.txt | bd3c61b60c40746cc7263cd7704e2db00e52f95fe370026bb1b1acd8a15a9493
C5107 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\keeper_scope_g.txt | 258 | contains "synthetic process"
C5108 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\keeper_scope_g.txt | 263 | contains "def checkout(t)"
C5109 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\keeper_scope_g.txt | 275 | contains "keeper06.py"
C5145 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\HANDOFF_PREOPEN_30B.md | 27 | contains "工单仍未签发"
C998 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\CONTACT_B.json | 4f7212251b8ea0c18805f2b624d40938949c6e95e4325b331c31f127e9d26fce
C994 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a
C995 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link07_b.py | f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59
C5025 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\join_g.py | 016e1417d984b5bca95908a04e423964056b83d809009be9ba783960e46fe8b0
C996 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\WORKER_06B.in.json | f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71
C5034 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\WORKER_06G.in.json | be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722
C5035 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_06G.in.json | 1dcfb141dc450f5f1e49f43bc4b5fc488d14f3ee23d49d785f745f0bf1687e09
C5036 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\BUNDLE_06G.in.json | 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b
C5110 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 171 | contains "keeper06.py"
C5173 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 59 | contains "06 independent worker pin"
C5180 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 88 | contains "positive 1 negative 14"
C997 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\WORKER_07B.in.json | 0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd
C5037 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\WORKER_07G.in.json | 281f955f256c446be8a1dda43d9d4e1f28e672ded8e4b896bd3ab16a02df338e
C5038 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_07G.in.json | 5771c6d8338a88e14ef5d26287bc784a2151c1d5c161f03de420ab5f6ec937aa
C5039 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\BUNDLE_07G.in.json | 14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a
C5111 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link07_b.py | 173 | contains "keeper07.py"
C5182 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 93 | contains "07 independent worker pin"
C5189 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 125 | contains "positive 1 negative 17"
C5190 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 126 | contains "separate references observed= True"
C5234 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 134 | contains "return ('f3', REQUEST"
C5235 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link07_b.py | 134 | contains "return ('f3', REQUEST"
C5199 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 60 | contains "@ISSUE@"
C5200 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 94 | contains "@SPEC_SHA@"
C5166 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 109 | contains "def _worker"
C5137 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\join_g.py | 279 | contains "keeper_pin=h"
C4422 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\PYTHON_30G.json | 8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c
C8476 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C1122 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\H5PY_F.in.json | 6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700
C1024 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\official.whl | 8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d
C4811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3
C8492 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f
C9813 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c
C8928 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\CURRENT_O_NUMPY.in.json | a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf
C879 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\BASE_706.in.json | 4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6
C880 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\IMPORT_706.in.json | a6ab80a14618882d01480baea2586f930f82bc63c0ad0e08bc46222f66436842
C888 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\BASE_707.in.json | 13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73
C889 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\IMPORT_707.in.json | ee189ce9cf8b2dd04074364730314cdd8320b2f2361278cd9a5444f60a34b432
C882 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\release_706.py | f9ecadff44a2bc5adeb32c2df9ae2a663375ab9ee089f6332d3537bb0afbd52d
C892 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\release_707.py | 9711e8c553841c0c369c7e6ef01526cb924da776d4616f09b3356d889697832f
C884 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_706.py | 62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6
C894 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_707.py | 2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f
C7930 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a
C5144 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_LOAD_12887.md | 4 | contains "二十五个实际加载"
C5146 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 124 | contains "required"
C5152 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_706.py | 137 | contains "checked['native']"
C5170 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 53 | contains "APPROVED_SAME_BUILD_LOCK"
C5171 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 54 | contains "release coverage observed= 20"
C5175 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 62 | contains "(21, 21)"
C5184 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 96 | contains "(21, 21)"
C5172 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 58 | contains "'deployment', 'imports', 'wayformer'"
C5181 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 92 | contains "'deployment', 'imports', 'wayformer'"
C5147 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 103 | contains "bundle=dict"
C5148 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | 103 | contains "bundle=dict"
C5149 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 105 | contains "binding"
C5150 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\software_706.py | 128 | contains "bundle ="
C5216 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 109 | contains "versions"
C5217 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 111 | contains "comparison"
C5218 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 107 | contains "reviewed_before_entry"
C5241 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 17 | contains "Wayformer"
C881 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592
C890 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868
C883 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\software_706.py | 5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65
C893 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\software_707.py | b313afe56ca1de86c260ac236c5fc87d0e980d402b911023a4569d14395739e7
C5205 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 150 | contains "custody/reference.json"
C5208 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 25 | contains "'inner': 'inner.json'"
C5209 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 28 | contains "wayformer.doc"
C5245 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 27 | contains "'python': 'host_q2.py'"
C5246 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 30 | contains "'site': 'site.json'"
C5247 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 29 | contains "H5PY_F.in.json"
C5248 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 26 | contains "THREE_4.txt"
C5024 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0
C887 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INNER_707.json | ea2a4bb922b40af397fbeb5d5233057a33c0cc2a891c857f88d6bc9413721bf7
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C7697 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\THREE_4.txt | 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0
C7696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\RELEASE_4.json | 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8
C7936 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\cl149_gate.py | 04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14
C7937 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\PUBLICATION_6.json | 87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a
C5206 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 144 | contains "before site review"
C5151 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 53 | contains "def site"
C5219 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 67 | contains "installation=installed_pin"
C5220 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 70 | contains "reviewed"
C5221 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 71 | contains "review=review_pin"
C5222 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 68 | contains "gate_reviewed"
C870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C7814 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\HANDOFF_RB_12867.md | 6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39
C7815 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\CLAIMS_HANDOFF_RB_12867.txt | c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de
C952 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\STATIC1_12874.json | 7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f
C5213 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 96 | contains "pin(keeper)"
C5165 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 2 | contains "External review"
C5201 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 98 | contains "owner_pin desk_pin keeper_pin"
C5249 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 48 | contains "def _encode"
C5202 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 130 | contains "issue = _sha(raw)"
C5239 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 113 | contains "@SPEC_SHA@"
C5240 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 114 | contains "@KEEPER_SHA@"
C5203 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 137 | contains "approved worker"
C5204 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 149 | contains "KEEPER_CLAIM.json"
C5250 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 145 | contains "scope=dict(SCOPE)"
C5251 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 148 | contains "claim = _encode"
C5252 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 151 | contains "a['reference']"
C5126 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 73 | contains "owner_checked"
C5127 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 75 | contains "final_bytes"
C5129 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 151 | contains "@WORKER_SHA@"
C5231 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 152 | contains "mkdir attempt"
C5232 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 78 | contains "launcher_pid=parent"
C5233 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 57 | contains "sha(request)"
C5013 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C5010 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C5230 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 157 | contains "custodian initial reconciliation"
C5227 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 15 | contains "04_s07_score"
C5228 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 131 | contains "reconciled primary/F3.json"
C5229 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 13 | contains "SETTLED"
C5164 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 61 | contains "'order'"
C5117 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link07_b.py | 152 | contains "keeper.lineage07"
C5153 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 107 | contains "02_s06_score"
C5162 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 102 | contains "'site'"
C5163 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 109 | contains "reconciled"
C5210 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper07.py | 203 | contains "prior sequence"
C5211 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper07.py | 204 | contains "prior identity"
C5237 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper07.py | 18 | contains "'03_s07_f3'"
C5169 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper07.py | 120 | contains "def checkout"
C916 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C5154 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 63 | contains "'reissue'"
C5155 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 62 | contains "'slot'"
C5242 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 92 | contains "reviewed['previous']"
C5214 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 103 | contains "station_log"
C5215 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 106 | contains "volumes"
C5244 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 64 | contains "external_witness"
C5238 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_706.py | 194 | contains "entry4.before_write"
C5223 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\HANDOFF_PREOPEN_30B.md | 17 | contains "recording_id"
C5224 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\HANDOFF_PREOPEN_30B.md | 18 | contains "metadata.timestamps_us"
C5225 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\HANDOFF_PREOPEN_30B.md | 27 | contains "_check_assembly"
C5226 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\HANDOFF_PREOPEN_30B.md | 28 | contains "未涉及其它号或评分入口的改造"
C8308 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\HANDOFF_PREOPEN_30B.md | feffcd9646887406f4253fd4bcbc767a1e5917967ea617e27780b14c5ddcfd3f
C992 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\before_06_b.py | a43f198f6fb943b4b63835aba60ee5d0fc677cd4504c61f1c75ba93372e7232a
C993 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\before_07_b.py | 96617badb8055d4f02940f646e013ac8cc630a665cd4a051a821ebec3b6ffa2a
C5138 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 120 | contains "def checkout"
C5140 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 174 | contains "def software"
C5139 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper07.py | 190 | contains "def lineage07"
C5141 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 190 | contains "def keep_companion"
C5142 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 211 | contains "def confirm"
C5143 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper07.py | 231 | contains "def confirm"
C5212 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper07.py | 239 | contains "KEEPER_CONFIRM.json"
C5122 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 91 | contains "persistent one-use lock"
C5123 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_706.py | 178 | contains "self.keep_companion"
C5124 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_706.py | 189 | contains "entry readback"
C5159 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 131 | contains "ack =="
C5168 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 70 | contains "def _save"
C5029 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\PLAN_KEEP_G.md | 07eaf595390d4ac636aaf5e98e59e8430daa19f838480c07a44e7afcb72451d3
C5030 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_PLAN_KEEP_G.txt | 27821f81aea2c449a27258560a9176641818018aebd168e731c89be79d4b533a
C5031 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\gate_PLAN_KEEP_G.txt | 57dba42d43c81ee403cbba4d7154987f3b227da32f610aa754278be1913ff15f
C5032 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_keeper_g.py | 327bb112befbac6208ac8a166b881189705c7e5085a9b40a2b1fe805b6ad0048
C5033 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 7a98e133a4d629875c2c108472e67a9331a455370f46a5ef752c6f0c11bc3a09
C5026 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_keeper_g.py | 327bb112befbac6208ac8a166b881189705c7e5085a9b40a2b1fe805b6ad0048
C5130 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_keeper_g.py | 177 | contains "positive real connect and bind"
C5131 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_keeper_g.py | 179 | contains "admission pins"
C5132 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_keeper_g.py | 183 | contains "prior receipt"
C5133 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_keeper_g.py | 191 | contains "disk occupied"
C5177 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 65 | contains "reject owner"
C5178 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 78 | contains "reject twice"
C5179 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 80 | contains "disk occupied observed= exclusive"
C5186 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 99 | contains "reject owner"
C5187 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 115 | contains "reject reused"
C5188 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 117 | contains "disk occupied observed= exclusive"
C5192 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 138 | contains "RESULT: PASS"
C5196 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_kg.txt | 204 | contains "shell 36047"
C5198 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 137 | contains "script after observed"
C5044 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_kg.py | 7347526849a215d4ce1f9529f5ab4ff1d20b3541b225a627b35df46a4931aea2
C5045 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_kg.txt | 5cd513815d8118c653460d7ad321446b1228319365472754ae39056cae6c2dcb
C5193 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_kg.txt | 217 | contains "SUMMARY 35444 36084"
C5194 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_kg.txt | 218 | contains "FLAG lexical occurrences only"
C5195 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_kg.txt | 220 | contains "SSH 30H #12890 only"
C5197 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_kg.txt | 105 | contains "shell 35777"
C5713 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_30h.py | d87904e0343ad1d0c095ff93b893bf92332f061cd733c9688f849b749fa317ee
C5714 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30h.txt | 96ea7db639e6db3360b598c475dc7e13173bf136a291986654a9f8f279a62230
C5715 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P12_30H.md | f48b1f3e4b6b6fb68f82610590fda25651f24c71436871fb0b9f4d35ed7186b6
C5716 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_P12_30H.txt | ba8e910b6dec1864d1cb706d1d7b5d71fb1215fad838f22700e2d4cc3a11a9c1
C5011 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper_basis_g.py | 5cb756914809af1de18552a500fb75c5c5015e8499ab431d6bc79124fa1e4baa
C5012 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\keeper_basis_g.txt | 82dff23344ab3d0e1d520f6f93ec855ec87bba42dc415ebd934f9f31b4bc513b
C5014 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper_scope_g.py | a34a310dd2445b4ce4cf4724b2b1ac36b76d3ffbe12c778b7d77b74a54b834a4
C5015 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\keeper_scope_g.txt | 95dba3f7e5f179507349a160329784f6350a17a8e96001cba2d84ff049738e2e
C5020 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\local_join_fields_g.py | ae9e474c208aa49551160c986b816477a665c5470823a21ebf89c7f0dca3462d
C5021 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\local_join_fields_g.txt | b0598b28c28f1cc528bcd9454b18ef31853aa6119bf00077c955087eddf666e3
C5022 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\source_inner_g.py | 49852cac40d43a64212d4182468fd20776c2bc06c6eea4441c8a5401dac65438
C5023 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\source_inner_g.txt | 09ad3ca244c63bc4783decc207af6a9bd7efda8be6be7f1d73bb30485fdf2f3c
C5040 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\accept_link06.py | a944b3525b0fdd45bcad280dd6113d188af9a56dcac40f69f096720b7e7eb84c
C5041 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\link06.py | 49f77acc8e01a0c559e1da3690b85dbc311c5989fcb9e987b42fcfd938977431
C5042 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\records\basis_current_o.txt | 31ef178531ea6cc0cc3ace3ce52d1f3959d4d3420d460c99706d16f4c668956b
C5043 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\records\scan_current_o.txt | 06f5078292ce2434722fca2b75d05b33a3e6fabc76c573ec4947c56523c0f10f
C5004 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\entry_basis_g.py | 05b5324b733ad6c9eaa558cb3cf63387d4a57e4cd05a9543a16b19c462a776e6
C5005 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\entry_basis_g.txt | 9ee5aada81ed374cde08753f470451622fee69343ab3e048599baefa2a87d106
C5006 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\routes_g.py | 3be9d09774bf7401f86ef465c4e096663a8f76afbbfecbbdb3c2b71fc272e984
C5007 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\routes_g.txt | e609ee36acca8008ae6188db2b5cd8574dadd0b001940faca6f4275e084d9624
C5008 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\fields_g.py | ec1b06c19f1aacf2c7ee8c4e752d1fc011e9b2fdee1a7e4af083b6ab62f6a77b
C5009 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fields_g.txt | 667940d44133c2f297708ad72d31133ba1d0129f9a5896809fae5e3a0304387f
```
