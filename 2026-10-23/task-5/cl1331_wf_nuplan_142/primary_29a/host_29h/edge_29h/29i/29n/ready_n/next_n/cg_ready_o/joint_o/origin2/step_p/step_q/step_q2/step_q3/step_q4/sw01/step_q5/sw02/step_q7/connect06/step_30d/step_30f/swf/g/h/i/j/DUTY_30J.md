# P09 开发三份正文与原持有人交接 30J [C9100][C9203]
Tier 1 - 仅本机构造待核发的文字，原委托与开发专批边界不变 [C7012][C7014][C8625]。
Action: none
台北 2026-12-30 13:31。**补充分析，非登记终点。** 统筹可直接取 [06](DRAFT_20261006.txt)、[07](DRAFT_20261007.txt)、[08](DRAFT_20261008.txt) 三份未署正文与[生成程序](body30j.py)。首颗待核发，后两颗只按原顺序条件衔接。三份同批来源和首颗业务放行分别办理。本次未签、未占、未发 [C8408][C8625][C9100][C9203][C9207][C9208][C9209]。

## 0　第零步 [C9100][C9101]
原单和相邻回执逐字摘要、填时绑定及末行 PASS 核符。沿第七版两技能及第四版纪律，核本项与共同条款、原专批、委托、原受理交接及历史软件。共 50 件本机原据，四对回执，未见派单与原件相抵。早版和后续 B 版只有历史定位作用。原受理程序不变，未重跑之前的验收 [C6978][C6979][C7012][C7013][C7014][C7015][C8408][C8409][C8625][C8850][C8851][C8908][C8909][C8910][C8911][C9100][C9101][C9200][C9201][C9210][C9211]。

## 1　责任与实物缺口 [C7014][C7015][C8625][C9100]
- **现行责任。** 负责人原答批准开发 CG(F0) 专项。主线统筹持原答、唯一批次和正式核发。本岗为 Wayformer nuPlan 142 主机与写端，维持来源接收和原域交接。CL812 独立岗管监督锁、控制、私存和独立历史。原委托没有把旧业务解锁件交给主机操作者，也没有授予旧签件复用权 [C7014][C7015][C8408][C8625][C8850][C8908][C9100]。
- **历史责任。** 原申请第 5 至 7 行和负责人答复第 1 行指定原端执行、科研（10）保管桌面记录并直接对接原 Wayformer 执行端及主线总表独审。旧批只覆盖三个 a01。B 版预发记录第 13、29 行和第 119 至 124 行指向旧签发源 cl1330_wf241_cuda_issuer 的发件清单及来源记录。旧打包程序第 6、22 至 34、80 至 84 行从签发源取得并按对应系统逐件核对。这里仅引普通行政定位和软件，没有打开旧签件、投放包或私件 [C9142][C9144][C9145][C9151][C9152]。
- **解锁出处。** 历史 06 草稿归 CL812 准备链，07、08 归 CL1001 准备链。预发记录第 65 至 67 行给原索引，原投影程序第 82 至 97 行按登记与颗号计算预期。早版准备程序第 63 至 72 行也仅算摘要。B 版实际用件在原 241 受控目录的 authority 中按颗号对应，入口第 200 至 224 行从已核表取对应原件。原端登记路径和非草稿身份均须核查。旧版位置只能由旧受托端在获准范围内交接，草稿提供者身份不能证明今天持有实际解锁件 [C9131][C9132][C9133][C9134][C9135][C9136][C9138][C9139][C9140][C9141][C9144][C9148][C9150][C9151]。
- **缺的实体。** 旧签发目录、科研（10）桌面保管和受控执行原岗有据。当前仍缺能在开发原域交出这次合法解锁原字节及独立核准摘要的实际持有人。请统筹循科研（10）原桌面保管记录指回原 Wayformer 受控执行端与原签发方，确认谁能在本次批准内履行 control.granted 和 control.unlock。尚未证实旧原件现在是否可交、谁实际持有，也没有凭据证明旧许可可重用。仅凭目录名、安装属主或登记文字不能指定一个新的持有人。现场事件无需现在取 [C9144][C9145][C9148][C9151][C9152][C8625][C8725][C8728][C9100][N01]。
- **排他来源。** 原桌面预记、旧票及旧启动器的排他文件都绑定旧号。新批只用统筹正式单的三份授权和原保管控制在唯一 reserve_batch 事件产生的三份排他原字节。源端在独立预检后一次接入，见证方核原始占用。按序核来源、预记早于绑定的时点、六个摘要互异、双份历史一致。真实事件由当次原控制负责，现场尚未发生的证据留空。旧程序中没有可直接给本批使用的真实签发或代占步骤。生成程序不重建锁或代发票 [C8717][C8718][C8722][C8723][C8911][C9133][C9140][C9144][C9146][C9147][C9149][C9152][C9203][N01]。

## 2　统筹直接调用与增量验收 [C9203][C9204]
- 原程序正文见 body30j.py。前三参直接取 C8625、C8408、C8097 所指原字节，均按二进制原样传入。不传批次和号时得到本次三个空号版本。拟核发时在原控制链使用 `texts = body30j.bodies(decision, application, catalog, batch=batch, issues=(issue06, issue07, issue08))`。返回值按 06、07、08 排列，均为规范正文原字节。正文固定本颗原来源、同批三行、登记、范围、读数和前序条件，避开投影完成后才有的绑定摘要。核发身份、实际时间及核发行为由原控制链记录，不能凭输出即称签发 [C8625][C8408][C8097][C8724][C9100][C9203][C9207][C9208][C9209]。
- 统筹把三个最终正文逐字纳入同一正式核发，原保管方与独立岗核确实已批准且与正文相同。原控制得到真实三份排他原字节后，原域可调用 `rows = body30j.attach(batch, issues, approved_bodies, original_slots)`。只打包现有六个原件，供原 reserve_batch 原返回使用，不能另行调用第二次占用。原 source_batch 和受理端继续核真实来源及见证，只把前序摘要、绑定和候选交独立方。持有端仍按独立核定的请求取原解锁和登记，门和读数不变 [C8092][C8717][C8722][C8723][C8725][C8728][C8910][C8911][C9203]。
- [验收计划](records/plan.txt)及程序摘要在运行前固定。四对增量核对分别覆盖决定与申请、原三份来源及顺序、前序条件与新号、六原件配对。各改单个字段，依次改决定一字节、目录表一字节、第二颗旧号、重复一份排他原件，均按计划拒绝。正例用内存手例实核原件顺序，原软件仅执行普通引用提取。三份落盘文字均留空号，助手退零。既有实证不重测，不开旧数据 [C8060][C8061][C8097][C8724][C9202][C9203][C9204][C9207][C9208][C9209][C9212][C9213]。

## 3　前提文件与破坏性命令扫描 [C9205][C9206][C9216]
附[本轮底单](records/basisJ.tsv)、[命令原记录](records/callsJ.json)和[扫描原文](records/audit.txt)。本 Codex 会话该单共 23 条本机命令、三批新增。目录定位仅按名取本任务普通软件和行政文件，不作递归。第七条中带尖括号的文字是隐去文件末名的引号内替换串，已保留原命令人工核对。编译只用新增程序和原普通引用提取，排他新增三份未署正文。未见破坏或远端执行命令。未扫描系统依赖，JavaScript 仅用于记录和编排，后续仅新增扫描件、文证与核摘要、原门回执。本次无 SSH、预约、接站、实物或标签读取、拟合或封存。对未证实物不作目录探查或不存在推断 [C7943][C9204][C9205][C9206][C9214][C9215][C9216][N01]。

## 4　采用依据 [C9100]
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本岗本次所用原件，依完整路径及摘要区分 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本岗本次所用原件，依完整路径及摘要区分 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本岗本次所用原件，依完整路径及摘要区分 [C7014]。
SUPERSEDED-OK owner_primary29h.json 本岗本次所用原件，依完整路径及摘要区分 [C7015]。
SUPERSEDED-OK SOURCE_30I.md 沿原受理版本，本次只补正文和责任出处 [C8908]。
SUPERSEDED-OK CLAIMS_SOURCE_30I.txt 本岗本次所用原件，依完整路径及摘要区分 [C8909]。
SUPERSEDED-OK REQUEST.txt 本岗本次所用原件，依完整路径及摘要区分 [C8910]。
SUPERSEDED-OK receive06.py 已交的原受理程序，继续原调用 [C8911]。
SUPERSEDED-OK P09_ACTUAL_30I.md 本岗本次所用原件，依完整路径及摘要区分 [C8850]。
SUPERSEDED-OK CLAIMS_P09_ACTUAL_30I.txt 本岗本次所用原件，依完整路径及摘要区分 [C8851]。
SUPERSEDED-OK owner_CG_real_29o.json 本岗本次所用原件，依完整路径及摘要区分 [C8625]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 本岗本次所用原件，依完整路径及摘要区分 [C8408]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt 本岗本次所用原件，依完整路径及摘要区分 [C8409]。
SUPERSEDED-OK SOURCE_DUTY_30J.md 本次仅办第一项及共用条款 [C9100]。
SUPERSEDED-OK CLAIMS_SOURCE_DUTY_30J.txt 统筹本次相邻填时证 [C9101]。
SUPERSEDED-OK gate_all.py 本岗本次所用原件，依完整路径及摘要区分 [C7943]。
SUPERSEDED-OK program_q7.py 本岗本次所用原件，依完整路径及摘要区分 [C8092]。
SUPERSEDED-OK CATALOG_Q7.json 本岗本次所用原件，依完整路径及摘要区分 [C8097]。
SUPERSEDED-OK source_batch.py 本岗本次所用原件，依完整路径及摘要区分 [C8717]。
SUPERSEDED-OK order2.py 本岗本次所用原件，依完整路径及摘要区分 [C8722]。
SUPERSEDED-OK transfer_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8723]。
SUPERSEDED-OK live_q2.py 本岗本次所用原件，依完整路径及摘要区分 [C8725]。
SUPERSEDED-OK guard131_q2.py 本岗本次所用原件，依完整路径及摘要区分 [C8728]。
SUPERSEDED-OK realbind.py 本岗本次所用原件，依完整路径及摘要区分 [C8060]。
SUPERSEDED-OK REVIEW.tsv 本岗本次所用原件，依完整路径及摘要区分 [C8061]。
SUPERSEDED-OK custody2.py 本岗本次所用原件，依完整路径及摘要区分 [C8718]。
SUPERSEDED-OK origin_ready.py 本岗本次所用原件，依完整路径及摘要区分 [C8724]。
SUPERSEDED-OK sign.json 历史早版的结构参照，不作现行签件 [C9130]。
SUPERSEDED-OK worker.py 本岗本次所用原件，依完整路径及摘要区分 [C9131]。
SUPERSEDED-OK plan.md 本岗本次所用原件，依完整路径及摘要区分 [C9132]。
SUPERSEDED-OK launch241.py 早版两份同文，B 版另根另摘要，只核旧程序分工，均不执行 [C9133][C9135][C9140]。
SUPERSEDED-OK prepare241.py 本岗本次所用原件，依完整路径及摘要区分 [C9134]。
SUPERSEDED-OK PLAN241.md 本岗本次所用原件，依完整路径及摘要区分 [C9136]。
SUPERSEDED-OK REPORT_CL1206_FIRST_r3.md 本岗本次所用原件，依完整路径及摘要区分 [C9137]。
SUPERSEDED-OK build_pair.py 本岗本次所用原件，依完整路径及摘要区分 [C9138]。
SUPERSEDED-OK caller241.py 本岗本次所用原件，依完整路径及摘要区分 [C9139]。
SUPERSEDED-OK REPORT_PDIFF_CUDA_PREP.md 本岗本次所用原件，依完整路径及摘要区分 [C9141]。
SUPERSEDED-OK REQUEST_CL1308.md 早期拟议的桌面保管人，后以实际批答为准 [C9142]。
SUPERSEDED-OK REPORT_CL1330_WF.md 本岗本次所用原件，依完整路径及摘要区分 [C9143]。
SUPERSEDED-OK PRELAUNCH_CL1330.md 历史签发位置只取行政出处 [C9144]。
SUPERSEDED-OK build.py 本岗本次所用原件，依完整路径及摘要区分 [C9145]。
SUPERSEDED-OK admit_pc.py 本岗本次所用原件，依完整路径及摘要区分 [C9146]。
SUPERSEDED-OK dispatch.py 本岗本次所用原件，依完整路径及摘要区分 [C9147]。
SUPERSEDED-OK entry_r3.py 原受令端只用于证明按号核件的顺序 [C9148]。
SUPERSEDED-OK tail.py 本岗本次所用原件，依完整路径及摘要区分 [C9149]。
SUPERSEDED-OK project.py 本岗本次所用原件，依完整路径及摘要区分 [C9150]。
SUPERSEDED-OK REQUEST_WF241_CUDA.md 旧三号批准申请用于定位原岗 [C9151]。
SUPERSEDED-OK OWNER_WF241.md 旧批准只适用旧号 [C9152]。
SUPERSEDED-OK evidence.json 本岗本次所用原件，依完整路径及摘要区分 [C9200]。
SUPERSEDED-OK evidence.py 本岗本次所用原件，依完整路径及摘要区分 [C9201]。
SUPERSEDED-OK plan.txt 本岗本次所用原件，依完整路径及摘要区分 [C9202]。
SUPERSEDED-OK body30j.py 本次正文机械生成和原件配对，不负责核发 [C9203]。
SUPERSEDED-OK checkj.py 本岗本次所用原件，依完整路径及摘要区分 [C9204]。
SUPERSEDED-OK scan.py 本岗本次所用原件，依完整路径及摘要区分 [C9205]。
SUPERSEDED-OK callsJ.json 本岗本次所用原件，依完整路径及摘要区分 [C9206]。
SUPERSEDED-OK DRAFT_20261006.txt 首颗未署正文 [C9207]。
SUPERSEDED-OK DRAFT_20261007.txt 第二颗条件正文 [C9208]。
SUPERSEDED-OK DRAFT_20261008.txt 第三颗条件正文 [C9209]。
SUPERSEDED-OK basis.txt 本岗本次所用原件，依完整路径及摘要区分 [C9210]。
SUPERSEDED-OK basis_rc.txt 本岗本次所用原件，依完整路径及摘要区分 [C9211]。
SUPERSEDED-OK check.txt 本岗本次所用原件，依完整路径及摘要区分 [C9212]。
SUPERSEDED-OK check_rc.txt 本岗本次所用原件，依完整路径及摘要区分 [C9213]。
SUPERSEDED-OK audit.txt 本岗本次所用原件，依完整路径及摘要区分 [C9214]。
SUPERSEDED-OK audit_rc.txt 本岗本次所用原件，依完整路径及摘要区分 [C9215]。
SUPERSEDED-OK basisJ.tsv 本岗本次所用原件，依完整路径及摘要区分 [C9216]。

```claims
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8908 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\SOURCE_30I.md | 575f8b76fc6714816da097be619250bb965c2d31492363dee86a479620258936
C8909 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\CLAIMS_SOURCE_30I.txt | ea369cd08f72519c214ebd07cc37bd88efd529396e4dd7240e591b4f1ab6083b
C8910 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\REQUEST.txt | b16f58556a4f019cb6d5cd351eda5fa50bc6a471ac69f28aa6ffd53da43706d3
C8911 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\receive06.py | 23318fbbf85780c78f15ff7c5e6ceedd145050490886e0d3a8e18ccb6c308e07
C8850 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_ACTUAL_30I.md | 7524d40aadff3bac54c10e329205a759c9ccf429898811c442b6ee950f649c36
C8851 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_ACTUAL_30I.txt | a24d9fb12cd8deccfb6a2f4ed9f9baba6d8214acfe4a7190ee6629eb3aef50ca
C8625 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C8408 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C8409 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C9100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SOURCE_DUTY_30J.md | a950685b98fda44b12f6eef6aa21142e1f5f363fe80179ab92120f2956e82820
C9101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_SOURCE_DUTY_30J.txt | 0ebc16090fc188e880a33549e467c3245fbca7435a89cb8983a05d1a17564692
C7943 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C8092 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\program_q7.py | 4bcb21fae0382c2a85c4a49a2d05b6353f439628ee5ac495b9f6e74548dfc068
C8097 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\CATALOG_Q7.json | ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55
C8717 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\source_batch.py | 11d986dafe67467751b269399d5b97c3c1552a8f0fb0b4bede6773514e383a60
C8722 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\order2.py | 9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b
C8723 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\transfer_o.py | af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019
C8725 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\live_q2.py | 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d
C8728 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\guard131_q2.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C8060 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\cl449\realbind.py | 4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48
C8061 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\REVIEW.tsv | 3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0
C8718 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C8724 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C9130 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\sign.json | 9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9
C9131 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C9132 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C9133 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C9134 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\prepare241.py | 252835378f24e11c8f5b7caa8275cf9cd6414ee9da06dbeb61982cc53057fc65
C9135 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C9136 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\PLAN241.md | 818fcfe847d68c5fc10a3b350e969b51fba00869b472a914a8d3f82a89c5357b
C9137 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_FIRST_r3.md | f9f284d3fc131df76d9310a76b8e46f38ad5d6927f5e809775f2e01c9c3b41c4
C9138 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\build_pair.py | 5a85fd8e084f74ecca1e8ed4c472470902cc07827e2525dd4f227c7504d77a5d
C9139 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\caller241.py | 2b5f647d3e94fb47c15ad7d6184d9993ce9842bad8c5fb67c5db493a21971c50
C9140 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\launch241.py | 4b08d5532032c448417ca728af5d679aa95ca022f44f68ea793b71cac432bccf
C9141 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\REPORT_PDIFF_CUDA_PREP.md | b88b3351c2197b2cdf0ec584196879bc41a1a03df9fddee7517ce0fb8217d02b
C9142 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1308_local\REQUEST_CL1308.md | 109f2a60a990f8cfb6ea98c1046e1f7482200983e440cb1b9ba7bd507af15860
C9143 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\REPORT_CL1330_WF.md | 6524905b1b3f1632fab3f44c9e3cdaca817c10beb0e400267ab58f8c6f97aee4
C9144 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\PRELAUNCH_CL1330.md | 7c33b79c56e4b3b6e6f1a55db73fb61aa1d702534e2aaa59e0e3ba57d317ada6
C9145 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\build.py | 95d1651b6256e05f37384983392c41fc582c666a609bc21db2a89cd9ec314070
C9146 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\admit_pc.py | 2827f5568e417b1a3cfc285461cc0eda38d18294b031afb0baef146e754bcf15
C9147 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\dispatch.py | c18e597f6d81b01c2eec39702bfb768adc9a422539ea9aad30e09554068af717
C9148 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\entry_r3.py | f31dd855ce63cc8210b7a9694ff796464648bc00700a10ad3dd48dc6937c7c3a
C9149 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\tail.py | e6f42eb4ccc4db16576712164288b7769128f0fcc7e3a5b3eaf2ec2d12522ddf
C9150 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\project.py | c0baa99343468fad7086dd5bc248d2720fcfa4233864960313f0bd5554913e8c
C9151 | sha | T5\cl1330_keyan10\wf\REQUEST_WF241_CUDA.md | d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93
C9152 | sha | T5\cl1330_keyan10\wf\OWNER_WF241.md | a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22
C9200 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\evidence.json | 905ed0e71808f159949c69485de6dc2b1beb012d24aee784c067ae5ef30d5841
C9201 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\evidence.py | 04263bc508d4cf420cad8646aecf18189500c5a9a81f5059f7cabc04674a3cdf
C9202 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\records\plan.txt | 2528dc2acba450a9bc16474760615b218c0b609bf0f65880ecbce0d2c14cc0f3
C9203 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\body30j.py | d4fa42d98c5776d1da24713495f00ef856fa7dc37680a3362e18f5df6f1d3574
C9204 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\checkj.py | 5cd29ebdc84917c597a652a47c41eaa4d838ef443820cb48d1d84bf9053aea64
C9205 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\scan.py | 5aaca9001943c39bb85332a225daf2e8c4705ed38fa0d1cee6fa561d4c228562
C9206 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\records\callsJ.json | 7c3db9a01e376885584df29a57e879e0ee8f700b1ea13a0c295407f42d51f623
C9207 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\DRAFT_20261006.txt | 2b293ed55fe0d692946a056f3889227405b48d4a190251c2cc338b237cb98cd4
C9208 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\DRAFT_20261007.txt | 153d9ac57bb0756c59cfb9935cd5573dbc21d7ac768627b7a56fc0da838113ab
C9209 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\DRAFT_20261008.txt | ac5dfa25210db3fc75247cbb69fd3d08a3078a55ec5fa5346a4c4dcbb22480ec
C9210 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\records\basis.txt | 8e06708ff80e08e446353c9ae231d50fc9effc58b68414ae76ac3cc11ba7e3f5
C9211 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\records\basis_rc.txt | d45c240b6b48158e8310b21cfc57977366f9fb4277a9ee16e87668e73fbcb09d
C9212 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\records\check.txt | 9bab802adb01af2fa3e7fbd105dd1e72639126bcb4a0fd484799e491509902c8
C9213 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\records\check_rc.txt | 658154e1a30dcd6829f359e09fbe18b1cac85ee4f5ccc5a351a3bd8ad669b1a7
C9214 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\records\audit.txt | 32cec23a2770f6b663d969d15f200dbe4924b8bec08257ada5f69f0fbb003fa6
C9215 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\records\audit_rc.txt | ec978ed0e871d1c047d08c1c6907c4ed0486323619b2dc1d9858d87ab889aea8
C9216 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\records\basisJ.tsv | 13d9e74273baf0d9274ed203089fe689e9e3cb1f9ed70b6d900a6fd3a0a23121
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗对验证边界、工程接法与未证现场条件的判断。
```
