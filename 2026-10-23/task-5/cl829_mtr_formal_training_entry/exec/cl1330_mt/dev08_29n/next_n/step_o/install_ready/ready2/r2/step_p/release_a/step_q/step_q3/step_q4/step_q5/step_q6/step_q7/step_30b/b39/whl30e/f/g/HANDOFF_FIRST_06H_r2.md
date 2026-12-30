# P06 首笔请批交接 [C1210][C1235]
Tier 1 - 仅核本机受托软件及待批输入。真实许可归本人，统筹独核，原环境岗依另令实办 [C1210][C7014][C7015]。
Action: none

**可交本人单批的范围**　请批准 MTR nuPlan 开发集 20261006 的 01_s06_f3 仅一次最低可用性判定，限原登记的 795 个不同窗口、原 minimum_usability_gate 用途，原环境岗在统筹独占交口并核齐原条件后执行。仅按原准范围回交行政结果。没有授权评分、另一颗、开发 08 或重复读取。本件只拟请批文字，不作批复 [C1210][C7015][C916][C1215][C1216][C3322][C9050][C1235]。

## 0　接令核证 [C1210][C1211]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。已先核派发和相邻回执存在、摘要、末行和填后摘要，核第三项所引原行政件及前件。原指挥权和本人后答分别限定工程代批、原环境岗、共用日志和本人逐笔许可，未见与本次分工相反的实据 [C7012][C7014][C7015][C1213][C1214][C1217][C1218]。
原件所述保管身份已由本次工单和同版源码补足，旧空模板仍是原岗实际重建时的输入，二者用途相容。原已核软件投影只证明软件版本。首笔此前无须有判定结果或退出凭据。本次没有签发、占号、接站、打开业务材料、评分或新增现场授权 [C8627][C1219][C1220][C1221][C8605][C8632][C8633][C8546][C1234][C1238]。

## 1　现有实参和可用入口 [C1222][C1235]
- 本目录 ASK_06_H.json，SHA-256 69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb。状态 PC_UNISSUED。调用 packet, material = apply06_h.prepare(fetch)，其中 fetch 只按 T5 相对路径返回绑定普通原件的 bytes。packet 是申请，material 是保管方可接的内存对象。只交 packet 和软件定位，不外传实物。程序 apply06_h.py 摘要 e148d77003f99721b6ec28de2573aab6c7a300505a3fbbb9b8480040674bf0b9 [C1235][C1222][C1234]。
- material['freeze_kwargs'] 现有 keeper06 为原岗源码原字节，keeper_pin 为 a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a，reviewed_runtime 是 DEPLOY_06_G.json 中的 runtime，规范摘要 a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5。issue、request_sha256 都是空。另有 request_template、spec_template、worker_order、deployment、reference_draft 供原域复核，保管程序未导入或执行。统筹对本次部署和导入另核 [C1248][C1219][C1221][C1182][C1181][C1200][C8627][C1215][C1222][C1234][C1210]。
- WORKER_06G.in.json be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722 已与原 WORKER_06B.in.json f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71 核回，仅变更保管摘要字段和工作文本内原占位。keeper06.py 第 109 至 117 行仍从 custody/WORKER_06B.in.json 核原版并重建。不能覆盖该件或将工单摘要当作最终 worker_sha256。原 worker06_g.py 字节未改 [C8627][C996][C1219][C8631][C1234]。
- software 映射给出十二个直接入口文件和十一个已有保管文件的原件位置与摘要。静态部署映射已接，保管目录中的 deployment.doc、imports.doc、wayformer.doc、site.json 仍空。前两件交统筹独核，部署候选摘要 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b。对照只需原授权的 Wayformer 评分环境主机及三版本出处，不要求一致，不能拿解释器软件锁代替。审定后独立持有 reference.json 的字节和摘要。site.json 依本次号产生 [C1185][C1181][C1182][C1219][C1222][C1234][C881][C870][C9050][C1210]。

## 2　按原先后关系填值 [C3322][C3323][C1219]
1. 原首笔请求保留 B10、RANK 等既有引用。仅六个替换位置。本人批复只对应 unlocks.minimum_usability_gate 的正式引用。a1.sha256 与 groups.sha256 取同一全量版本经原程序核实的两项摘要，不能以身份摘要替代。destination 和 backup 由原双卷规则确定，log 由统筹共用日志保管位置给定。本岗未跟读这些引用。首笔只须初始对账，临发核原独占、无冲突未用、新鲜资源和原历史行政条件 [C1215][C1216][C281][C916][C5046][C3323][C7015][C1221]。
2. 批复后据原签发给出本人回执、授权时点、独占时段和逐笔凭据，先有独立 issue_pin，再用其作 attempt 核本颗 site。保管端的 admission 有十个字段，本次只定 scope、keeper_pin 和空 prior。剩余七项为 issue_pin、owner_pin、desk_pin、request、reference、site、station。request 为最终请求独核摘要。keeper_pin 在此处是代码版本；行政预检另核保管记录本身，不得混用。station 必须来自实际保管，不由申请件预领 [C1219][C870][C5046][C3323][C1210][C1234][C1235]。
3. 原岗核齐 admission.json 规范原字节后取其 SHA-256 为 issue。它与独立签发的 issue_pin 用途不同。按该笔已审运行表和请求固定两个实参，再由原 worker06_g.freeze(fetch, **kw) 依次产生规格与工作文本，由统筹对原字节用 compare 复核。kw 取上述 freeze_kwargs 的副本并只在原授权后填 issue 和 request_sha256。最终启动器和新绑定另核，不将其摘要回填进形成 issue 的原文。本次未调用这两个实笔函数 [C1219][C8631][C3206][C3220][C994][C1222][C1230][C1234]。
4. 启动后才可能形成 START、同进程 ENTRY、保管回签、真实退出、判定和双份核销。均不作为向本人请批的前置。本单无真实号、授权时点、请求或其派生摘要，空位逐项见申请和原输出 [C1219][C994][C916][C3322][C1234][C1235]。
5. 07 独立沿 F3_LINK_G.json 的 03_s07_f3 本颗来源。其前序仍为 02_s06_score，另依本颗原入口、保管工单和独立批准。本次只验既有后颗定位、先决与首笔不混用，未核另一工单字节，不占首笔或借用本笔 keeper_pin [C1210][C1185][C995][C870][C3322][C1234]。

## 3　验收计划、前提和命令扫描 [C7012][C1231]
- PLAN_APPLY_06H.md 9c8d30f250379ed29dbf25cc2b87bdebe55936545c340c4c8e1a53326bfb4ff8，核对程序 check06_h.py 0d2be4389ca19e2b86026ebd5119bf0a62d42313aca54a64c009dcf232d39d03，先定且前后不变。相邻回执和原门输出随附。本机首次增量退出零，原记录 records/apply06_h.txt 9825b9045cdf74dc900e5c22d9337e15025a868a5024024786e121aec3073d1d。共七十一行观察与预期，含原件、程序、三组新增约束及写出，不是独立试验数。第 36 至 42 行核保管字节及工单，第 43 至 51 行核接入，第 52 至 62 行核权限和分颗，第 71 行核写出。八个单字段反例均按计划拒绝。未重跑旧套，未核真实授权、现场或事后产物 [C1230][C1231][C1232][C1233][C1234][C1236][C1238]。
- Codex 本会话原命令和增量访问底单见 records/calls_06h.json、records/trace_06h.txt、records/premises_06h.tsv。第 140 至 167 项展开操作，原生输入第 49544 至 49734 行内二十七条，底单六十二行，含工具、背景与对应第零至二节及本节的前提。五处匹配均为本机新日志 Tee-Object。无本岗服务器命令或 SSH 读时。预先核名只看两处明确文件，原输出第 103、104 行记录保管软件在程序层，记录层无此散件。实际需要的原版已核到，无应交未写本机件 [C1217][C1218][C1221][C1236][C1237][C1238][C1239]。
- 第 168 项起手补为独占新增本会话调用表和扫描程序、读本会话及上述记录、写扫描和前提、核摘要、交接成文和同门核证。末段还引用既有首颗原审核、第二颗入口、原映射和规格说明，其用途为上文部署审核、后颗先决与填值顺序。原门与绑定程序按设计读取所列文证，不追踪系统库内部访问。附件原样保留 [C881][C995][C870][C3220][C05][C1117][C1236][C1237][C1238][C1239]。

## 4　文证订正与尾段 [C1240][C1241][C1242]
此件另名取代首稿 HANDOFF_FIRST_06H.md 的交接用途，保留首次拒绝。原回执第 56 至 58 行及原输出第 63 至 69 行只有第 13 行运行表子对象缺同版字节依据一项，原退出一。原值诊断只打印原行及原记录。按本线同类引用订正口径，原文第 13 行增加运行表本体的同一行引证，其他实参及原判断不变 [C1240][C1241][C1242][C1243][C1244][C1245]。
将原部署候选的 runtime 按原 worker06_g.enc 取规范字节，另存 RUNTIME_06H.json。与原规格中的 expected_runtime 逐字相同，摘要与原来源、申请和验收第 45 行观察及预期一致。本件不再运行原申请验收，不将引用文件当作独立部署审核或新增批准 [C1246][C1247][C1248][C8631][C1182][C1200][C8605][C1234][C1235]。
续补第 174 至 178 项为首稿写入、核摘要及首次同门记录。第 179 至 182 项为原值诊断并存原文。第 183 至 188 项为说明、规范字节及本机出处记录，引用工具只读前述原件及本阶段留证，内存只调用组装器的编码函数。之后另写本件并以同一门产生相邻回执及独立原始记录，核各自摘要。没有尝试重发、正式运行或改动首稿和验收 [C05][C1117][C1240][C1241][C1242][C1243][C1244][C1245][C1246][C1247][C1248]。

SUPERSEDED-OK gate_all.py 第七版既定本机文证门 [C05]。
SUPERSEDED-OK prepare.py 原填值顺序，实际字节沿本次锁 [C281]。
SUPERSEDED-OK route_7.py 原现场映射及前序核对 [C870]。
SUPERSEDED-OK current_706.py 首颗原字段定义 [C881]。
SUPERSEDED-OK desk.py 逐步核销规则 [C916]。
SUPERSEDED-OK link06_b.py 首颗未发接点 [C994]。
SUPERSEDED-OK link07_b.py 另一颗未发接点 [C995]。
SUPERSEDED-OK WORKER_06B.in.json 首颗空授权模板 [C996]。
SUPERSEDED-OK ticket_f.py 原文证门调用器原字节另存 [C1117]。
SUPERSEDED-OK IMPORT_06_G.in.json 新首颗未签投影 [C1181]。
SUPERSEDED-OK DEPLOY_06_G.json 首颗部署内容，供独核 [C1182]。
SUPERSEDED-OK F3_LINK_G.json 已接合的两个独立入口 [C1185]。
SUPERSEDED-OK SPEC_06_G.in 仅本次相应软件增量、前提和本机交接凭据，旧稿保留 [C1200]。
SUPERSEDED-OK MTR_WF_ENGINEERING_30H.md 本次第三项生效单 [C1210]。
SUPERSEDED-OK CLAIMS_MTR_WF_ENGINEERING_30H.txt 本单相邻回执 [C1211]。
SUPERSEDED-OK zero_30h.py 先核派发、工单及已有交接 [C1213]。
SUPERSEDED-OK zero_30h.txt 本单首核原文 [C1214]。
SUPERSEDED-OK 01_s06_f3.request.in 首颗未签请求原模板，不解引用内含实物 [C1215]。
SUPERSEDED-OK 01_s06_f3.bindings.in 仅首颗原替换定义 [C1216]。
SUPERSEDED-OK inputs_30h.py 本次行政前件位置核定 [C1217]。
SUPERSEDED-OK inputs_h.txt 本次位置和原件观察 [C1218]。
SUPERSEDED-OK keeper06.py 环境岗点名的首项保管程序，只核原文 [C1219]。
SUPERSEDED-OK origin30h.py 本次保管文件出处工具 [C1220]。
SUPERSEDED-OK origin30h.txt 本次保管版本对位原文 [C1221]。
SUPERSEDED-OK apply06_h.py 本次未签申请生成程序 [C1222]。
SUPERSEDED-OK check06_h.py 只验本次接合增量 [C1230]。
SUPERSEDED-OK PLAN_APPLY_06H.md 首笔未签申请的本次验收计划 [C1231]。
SUPERSEDED-OK CLAIMS_PLAN_APPLY_06H.txt 申请计划凭据 [C1232]。
SUPERSEDED-OK plan_ax_h.txt 申请计划原门记录 [C1233]。
SUPERSEDED-OK apply06_h.txt 本次新增接合首次原始输出 [C1234]。
SUPERSEDED-OK ASK_06_H.json 仅供本人核批的首笔申请 [C1235]。
SUPERSEDED-OK calls_06h.json 本次本机展开操作表 [C1236]。
SUPERSEDED-OK trace_06h.py 本会话本单扫描工具 [C1237]。
SUPERSEDED-OK trace_06h.txt 本单原样扫描输出 [C1238]。
SUPERSEDED-OK premises_06h.tsv 本单前提底单 [C1239]。
SUPERSEDED-OK HANDOFF_FIRST_06H.md 只保留首次被拒的交接稿，正文由本件取代 [C1240]。
SUPERSEDED-OK CLAIMS_HANDOFF_FIRST_06H.txt 原首拒回执，未通过 [C1241]。
SUPERSEDED-OK handoff_06h.txt 首拒文证门原始记录 [C1242]。
SUPERSEDED-OK diagnose_doc06h.py 原值诊断工具 [C1243]。
SUPERSEDED-OK diagnose_doc06h.txt 首拒原值定位 [C1244]。
SUPERSEDED-OK why_binding_06h.txt 先存订正说明 [C1245]。
SUPERSEDED-OK cite_runtime_h.py 仅取既有规范字节，不动验收程序 [C1246]。
SUPERSEDED-OK cite_runtime_h.txt 原运行表与引用恢复核定 [C1247]。
SUPERSEDED-OK RUNTIME_06H.json 原运行表规范字节，限软件核对 [C1248]。
SUPERSEDED-OK 01_s06_f3.in 原首项规格及空位，工人程序使用新版 [C3206]。
SUPERSEDED-OK HANDOFF_START_RECORD_PC26.md 仅沿控制包和规格编码 [C3220]。
SUPERSEDED-OK BINDINGS_0607.in.json 原清单首行，未用作签发 [C3322]。
SUPERSEDED-OK PREFLIGHT_241.in.json 区分现场行政记录与程序摘要 [C3323]。
SUPERSEDED-OK admin_link.py 原环境审核依赖 [C5046]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单沿用第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 原委托与授权边界 [C7014]。
SUPERSEDED-OK owner_primary29h.json 本人保留逐笔审批 [C7015]。
SUPERSEDED-OK live_30g.txt 只沿用统筹软件核证 [C8546]。
SUPERSEDED-OK SOURCE_06_G.json 上一版未签软件出处 [C8605]。
SUPERSEDED-OK WORKER_06G.in.json 本次已交保管程序摘要的未发工单 [C8627]。
SUPERSEDED-OK worker06_g.py 只沿用原组装器 [C8631]。
SUPERSEDED-OK HANDOFF_F3_30G.md 前稿交接仍作来源 [C8632]。
SUPERSEDED-OK CLAIMS_HANDOFF_F3_30G.txt 对应前稿文证 [C8633]。
SUPERSEDED-OK HANDOFF_118_LINK_29OP.md 原保管程序职责和取值来源 [C9050]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C281 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C881 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592
C916 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C994 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a
C995 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link07_b.py | f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59
C996 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\WORKER_06B.in.json | f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71
C1117 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\ticket_f.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C1181 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\IMPORT_06_G.in.json | 35a1a875ec4f4c0d1f132a962cc99eeaafb924e7418b35487e6755056a10a9d2
C1182 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\DEPLOY_06_G.json | 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b
C1185 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\F3_LINK_G.json | 962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897
C1200 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\SPEC_06_G.in | 9a95eafd51d98b9dd156e01fad515bfc6f1a871835149fad3fdcec9351400b24
C1210 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70
C1211 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WF_ENGINEERING_30H.txt | a211d46bd91d72401f7b222b473ffeac7c25bca3e05c2219d3a1e4e3c072e9fc
C1213 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\zero_30h.py | c05c0d909973a5fd74222d38bb22e661d1213cc3f5d623fc8a614dd9a53ef8d8
C1214 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\zero_30h.txt | a7787c5e500a3edea585d23698c9c1b99fa175c06a3ca6d092a0a77a8d23a989
C1215 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.request.in | 2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6
C1216 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.bindings.in | 9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff
C1217 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\inputs_30h.py | 820a78dff84e9bc1bc4bdfb5fece22ca6dc6ad1ab9b850b1f08d87223fec7ea6
C1218 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\inputs_h.txt | f1aeb2475ad8be5ac8428927efeb62999a6bb504858d11fb7ee7078bae31f568
C1219 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a
C1220 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\origin30h.py | 6bb020f7ef0f11451fe4ce6df2eb9ba80319e67941fafaabdab90d400f9034c9
C1221 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\origin30h.txt | 3f3ff61e2cdf50d14413e1cfc810d2df8bf0647f5df540287e852220239a0c65
C1222 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\apply06_h.py | e148d77003f99721b6ec28de2573aab6c7a300505a3fbbb9b8480040674bf0b9
C1230 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\check06_h.py | 0d2be4389ca19e2b86026ebd5119bf0a62d42313aca54a64c009dcf232d39d03
C1231 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\PLAN_APPLY_06H.md | 9c8d30f250379ed29dbf25cc2b87bdebe55936545c340c4c8e1a53326bfb4ff8
C1232 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_PLAN_APPLY_06H.txt | c3f6d190f11de69825e61dbd7cb7eaf006f22c7698ccc532e807c88e88787b12
C1233 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\plan_ax_h.txt | 9fb413f0a775d13166fbce7b7eec7bfa1d9d056edd60973f3cd4c0713df2e6a5
C1234 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\apply06_h.txt | 9825b9045cdf74dc900e5c22d9337e15025a868a5024024786e121aec3073d1d
C1235 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\ASK_06_H.json | 69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb
C1236 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\calls_06h.json | 3b737fad97bc724d1350815c5e50db1a8d2eafd75e195b84ec1d03c4ca6ff4b9
C1237 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\trace_06h.py | 6de2ec98c1d6163edebd3842b326dff00909e29a0627ed61055810ffb6df5a4b
C1238 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\trace_06h.txt | c83dae86070a6d180f6521e6ef0dc64b94b11630bcb2c2385c6ca3bd8dc91148
C1239 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\premises_06h.tsv | 21eb7950edbefd74e5119d8f05c16be51b6217a4b220ef970a8e2c7ba51932d0
C1240 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_FIRST_06H.md | 242194cf945d2c8b524ce45057d7a0adb6f3a4f0b1b3159c175128dddeea4d83
C1241 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_FIRST_06H.txt | a8e636ecf05ab54b37751dbdf63bd310da8b9d715e7390b4ea8b9875a84bf997
C1242 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\handoff_06h.txt | e97d95099c565f44e4ea409f84eecc14c7be4533547a5c32bcbed219d02969f3
C1243 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\diagnose_doc06h.py | f50e5c780597d569ee3b71fac2bdd47dfc494ff34ce72c68d2e3884109d0121a
C1244 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\diagnose_doc06h.txt | 2879f14013f39b5e57650617a9d2f7b5b4e52a26d560bd97617b42b00b20c2c6
C1245 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\why_binding_06h.txt | d9eea613024e1a4b1f295687d5192b14d1938e928948cac1b4ae2625aedb7644
C1246 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\cite_runtime_h.py | c78caee70e538c14c2d51a94102b829ca5012d10a1ab08450041fd9697baa6f6
C1247 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\cite_runtime_h.txt | a3d6c3e8084f74fb80db458feb31eb5445bf544bb52c2c87e2fee6623e976857
C1248 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\RUNTIME_06H.json | a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C3220 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\HANDOFF_START_RECORD_PC26.md | 1b2b1e991e227c6bb3abb4fca81cd1f946b6a20edf45c1843e49ad49ee8777e3
C3322 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8546 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.txt | 94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce
C8605 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\SOURCE_06_G.json | e2c9146cfa14e9a525d88d05afad6a0918913aaf4c2f3194194859e3cb7fc7c8
C8627 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\WORKER_06G.in.json | be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722
C8631 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef
C8632 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_F3_30G.md | 1e1f8c8d575f5f32c6dd45a51932d3b8dcff2756ab2065ee4e2d0c74ed00c8fa
C8633 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_F3_30G.txt | d10b951944817dea87d580731455f71f04990c97becf9114dcc5a8f4e89e82d1
C9050 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\HANDOFF_118_LINK_29OP.md | 73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608
```
