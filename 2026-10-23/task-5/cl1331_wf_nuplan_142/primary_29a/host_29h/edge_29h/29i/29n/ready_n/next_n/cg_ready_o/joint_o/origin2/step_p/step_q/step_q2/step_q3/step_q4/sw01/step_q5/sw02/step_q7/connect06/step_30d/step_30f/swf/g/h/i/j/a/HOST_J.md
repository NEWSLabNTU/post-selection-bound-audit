# P09 开发首颗主机接入 30J [C9300][C9403][C9404]
Tier 1 - 仅本机普通软件接入，保留原授权、原职责和原条件 [C7012][C7014][C8625][C9300]。
Action: none
台北 2026-12-30 13:48。**补充分析，非登记终点。** 本岗已直接接入独立方的子事件函数，交[主机程序](edge.py)、[组装器](link.py)、[原岗调用页](PORT_HOST.txt)和[材料摘要](PINS.json)。尚缺原控制方在新子解释器内取当班软件策略和接通原始事件的受审客户端。未出具可实发的主文件、凭据或业务结论 [C8968][C9302][C9303][C9308][C9403][C9404][C9408][C9415][N01]。

## 0　第零步与授权 [C9300][C9301]
本单摘要、相邻回执摘要、填时摘要与末行 PASS 均符。按第七版两技能和第四版纪律核第 1 项与共用条款。主机职责、开发专批、安装记载和独立岗交接未见矛盾。先核 67 件和十对正文回执，新增两个普通程序与索引出处以及独立方交接和回执，共 71 个原据文件、十一对正文回执。仅据统筹和独立方普通记录确认三件软件安装的交还，不重开对方站端记录。受控读取、实际派生、归档和新批实签本轮均未执行 [C6978][C6979][C7012][C7013][C7014][C7015][C8408][C8409][C8625][C8850][C8851][C8906][C8907][C8914][C8915][C8935][C8936][C8965][C8966][C9300][C9301][C9308][C9309][C9400][C9401][C9405][C9407][C9411][C9412][C9413][C9414]。

## 1　可直接交接的程序和缺项 [C9403][C9404][C9408]
1. **原主文件只组装一次。** 原独立入口只把父材料交给父进程。新子解释器执行同一文件时，只在子分支装入单函数 `child_surface(pid, ppid, seed)`。本件按独立方 A30 第一节的直接分支，在本机用 `link.prepare` 将主机程序、独立接点和两阶段受审普通代码嵌入该函数。独立岗外核完整函数后用 `link.render` 调原 `manager30i.render`，不得再套一次独立包装。最终完整文件的绝对位置、设备、文件号、完整字节与不可替换性仍由独立保管方核。原父端独自掌握控制、观察、受理后实退和归档 [C8967][C8968][C8969][C9303][C9305][C9308][C9309][C9403][C9404][C9408]。
2. **限权前。** 原受托启动方提供只含普通软件和政策的 `packet(pid, ppid, seed)` 实现及外核摘要。返回七项，分别为原软件岗的 `software_owner` 返回、独立软件岗的 `independent` 交付、三件 `limits`、`runtime`、`protected`、`reads`、`spools`。主机核实三件、九件、两份安装原回执、当次两树身份与逐件字节。交给原入口的六键为 software、image、live、protected、reads、spools。软件持有岗的读回程序不进子端。客户端原文须由原控制方外核其限权前无业务能力，字段检查无法证明外部代码的行为。原四根、同身份隔离与当次操作系统限制均沿用 [C8908][C8909][C8910][C8911][C7931][C7932][C7949][C7972][C8092][C8313][C8734][C8821][C8824][C9304][C9307][C9403][C9415][N01]。
3. **限权后。** 原装载见证到达时，一次启用 `open_events`。核自身、父进程、颗号、原限权状态和同四根后才装事件模块，直接调 `attach30j.child_events`。原控制方的既有 opener 或 attest_loaded、attest_origins、child_inputs 三个原调用可择一接入。加载与来源两次实证都成立后，原目标才领本颗输入。原代理 provider 与 take，或原连接 holder 与 transfer，只取一组。移交目录再核本次子端工作区。原开发持有岗只把自己的三方法交原专口，原来源进程独留批次和一次发布，主机不取父端控制或私存 [C8719][C8721][C8723][C8725][C8726][C8730][C8755][C8815][C8821][C8822][C8823][C8910][C8911][C9302][C9303][C9305][C9308][C9403][C9408]。
4. **仍需原方交接。** 缺的最早普通原件是上面两阶段在获准子进程中能用的原客户端代码及各自独立核定摘要，或相同功能的原接口供接入。两阶段不要求新增服务或账号。派生只给颗号，父端内存对象无法据此交给新解释器。实际核发、同批三份新授权和唯一占用、真实批准计划与首颗绑定、来源证明与专用连接、当次持有人及合法解锁、实际核权和逐笔见证仍归各原岗。现有普通材料未证明谁能交付本次合法解锁，旧申请或软件属主不能补证。只需原域按权交接，不向本岗传私件。临场证据只在原时点产生。未另探旧权限、签包或实物 [C8625][C8908][C8910][C8970][C8971][C8972][C8968][C9300][C9308][C9408][C9415][N01]。

## 2　验收计划和实测边界 [C9402][C9406][C9413][C9414]
先固定计划和检查字节，原始输出及外退分存。只核新增。原件核对与新增验收均退出 0，脚本前后摘要相同。逐项观察值和预期见[前提记录](records/basis.txt)、[检查记录](records/check.txt)及两份外退记录 [C9400][C9402][C9406][C9411][C9412][C9413][C9414]。
- 原渲染程序用两种只含抛错函数的语法手例做内存组装，核单函数、原激活段、路由、安装记录、主机与独立方字节及完整正文。改一字节或错客户端摘要拒绝。手例的函数和主文件不保存作候选，检查记录中手例摘要不能用于核发 [C8967][C9303][C9304][C9305][C9402][C9406][C9413]。
- 原三件与九件通过，单件改动和软件包夹带业务字段拒绝。原双树按各索引比较。限权、两次实证与领取顺序按原源码静核。无守卫、重复启用、错误颗号、两路混用均拒绝。同工作区转交手例通过，重复转交或仅换文件号拒绝。未运行持有端、连接、实读、完整派生或授权成功路径，未声称已验证现场能力 [C7931][C8313][C8734][C8821][C9302][C9303][C9402][C9406][C9413][C9414][C9415][N01]。

## 3　前提文件与破坏性命令扫描 [C9409][C9410][C9416][C9418]
附[底单](records/basisA.tsv)、[本会话调用记录](records/callsA.json)和[扫描原文](records/audit.txt)。从该单第零步至接线和调用页形成共 28 条本机命令、五批新增文件。未见破坏或远端命令。命令中原变量声明不代表打开对应路径。手核编译段只载本机普通程序定义及原渲染器，生成的应用仅编译。其余输出为新增证据与材料索引。扫描后仅新增扫描件、本交接与门回执及本机摘要核对。工具内部、解释器依赖和编排器未递归展开，文证门按设计核显式前提。本轮无 SSH，无现场读数，未对外部缺件作不存在判断 [C7943][C9406][C9409][C9410][C9415][C9416][C9417][C9418][N01]。

## 4　采用依据 [C9300]
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本岗本次所用原件，依完整路径及摘要区分 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本岗本次所用原件，依完整路径及摘要区分 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本岗本次所用原件，依完整路径及摘要区分 [C7014]。
SUPERSEDED-OK owner_primary29h.json 本岗本次所用原件，依完整路径及摘要区分 [C7015]。
SUPERSEDED-OK p09_limits_30j.py 沿统筹原核验，仅核文件字节，不执行现场脚本 [C8935]。
SUPERSEDED-OK p09_limits_30j.txt 沿统筹已核的安装记录，本次无站端调取 [C8936]。
SUPERSEDED-OK J30.md 本岗本次所用原件，依完整路径及摘要区分 [C8965]。
SUPERSEDED-OK CLAIMS_J30.txt 本岗本次所用原件，依完整路径及摘要区分 [C8966]。
SUPERSEDED-OK P09_LIMITS_30J.md 本岗本次所用原件，依完整路径及摘要区分 [C8906]。
SUPERSEDED-OK CLAIMS_P09_LIMITS_30J.txt 本岗本次所用原件，依完整路径及摘要区分 [C8907]。
SUPERSEDED-OK owner_CG_real_29o.json 本岗本次所用原件，依完整路径及摘要区分 [C8625]。
SUPERSEDED-OK body30j.py 只核原程序身份，不重作原三份正文 [C8970]。
SUPERSEDED-OK DUTY_30J.md 本岗本次所用原件，依完整路径及摘要区分 [C8971]。
SUPERSEDED-OK CLAIMS_DUTY_30J.txt 本岗本次所用原件，依完整路径及摘要区分 [C8972]。
SUPERSEDED-OK manager30i.py 只调用原组装方法，不运行受托主文件 [C8967]。
SUPERSEDED-OK E30.md 本岗本次所用原件，依完整路径及摘要区分 [C8968]。
SUPERSEDED-OK CLAIMS_E30.txt 本岗本次所用原件，依完整路径及摘要区分 [C8969]。
SUPERSEDED-OK SOURCE_30I.md 本岗本次所用原件，依完整路径及摘要区分 [C8908]。
SUPERSEDED-OK CLAIMS_SOURCE_30I.txt 本岗本次所用原件，依完整路径及摘要区分 [C8909]。
SUPERSEDED-OK REQUEST.txt 本岗本次所用原件，依完整路径及摘要区分 [C8910]。
SUPERSEDED-OK receive06.py 仅复用原软件持有人和来源交接，未运行 [C8911]。
SUPERSEDED-OK I30_r2.md 本岗本次所用原件，依完整路径及摘要区分 [C8890]。
SUPERSEDED-OK CLAIMS_I30_r2.txt 本岗本次所用原件，依完整路径及摘要区分 [C8891]。
SUPERSEDED-OK P09_ACTUAL_30I.md 本岗本次所用原件，依完整路径及摘要区分 [C8850]。
SUPERSEDED-OK CLAIMS_P09_ACTUAL_30I.txt 本岗本次所用原件，依完整路径及摘要区分 [C8851]。
SUPERSEDED-OK SOURCE_DUTY_30J.md 本岗本次所用原件，依完整路径及摘要区分 [C8914]。
SUPERSEDED-OK CLAIMS_SOURCE_DUTY_30J.txt 本岗本次所用原件，依完整路径及摘要区分 [C8915]。
SUPERSEDED-OK P09_ATTACH_30J.md 只办第一项，保留原角色与工作范围 [C9300]。
SUPERSEDED-OK CLAIMS_P09_ATTACH_30J.txt 本岗本次所用原件，依完整路径及摘要区分 [C9301]。
SUPERSEDED-OK PORT.txt 本岗本次所用原件，依完整路径及摘要区分 [C9302]。
SUPERSEDED-OK attach30j.py 采用独立岗实际子事件接点，只包一层 [C9303]。
SUPERSEDED-OK activation.py 本岗本次所用原件，依完整路径及摘要区分 [C9304]。
SUPERSEDED-OK entry_body.py 本岗本次所用原件，依完整路径及摘要区分 [C9305]。
SUPERSEDED-OK scope.txt 本岗本次所用原件，依完整路径及摘要区分 [C9306]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 本岗本次所用原件，依完整路径及摘要区分 [C8408]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt 本岗本次所用原件，依完整路径及摘要区分 [C8409]。
SUPERSEDED-OK route06.py 本岗本次所用原件，依完整路径及摘要区分 [C8755]。
SUPERSEDED-OK MANIFEST_Q2.json 发布表和程序树中同字节副本，按完整来源分别核 [C7931][C9307]。
SUPERSEDED-OK host_q2.py 本岗本次所用原件，依完整路径及摘要区分 [C7949]。
SUPERSEDED-OK gate_all.py 本岗本次所用原件，依完整路径及摘要区分 [C7943]。
SUPERSEDED-OK DELTA06.json 本岗本次所用原件，依完整路径及摘要区分 [C8313]。
SUPERSEDED-OK release06.py 本岗本次所用原件，依完整路径及摘要区分 [C8312]。
SUPERSEDED-OK mount06.py 本岗本次所用原件，依完整路径及摘要区分 [C8132]。
SUPERSEDED-OK p09_load06.py 本岗本次所用原件，依完整路径及摘要区分 [C8131]。
SUPERSEDED-OK program_q7.py 本岗本次所用原件，依完整路径及摘要区分 [C8092]。
SUPERSEDED-OK link_q5.py 本岗本次所用原件，依完整路径及摘要区分 [C7972]。
SUPERSEDED-OK routes_q3.py 本岗本次所用原件，依完整路径及摘要区分 [C7932]。
SUPERSEDED-OK CATALOG_Q7.json 本岗本次所用原件，依完整路径及摘要区分 [C8097]。
SUPERSEDED-OK realbind.py 本岗本次所用原件，依完整路径及摘要区分 [C8060]。
SUPERSEDED-OK REVIEW.tsv 本岗本次所用原件，依完整路径及摘要区分 [C8061]。
SUPERSEDED-OK cg_supervisor_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8719]。
SUPERSEDED-OK joint_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8720]。
SUPERSEDED-OK junction_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8721]。
SUPERSEDED-OK live_q2.py 主机和独立岗同名文件按树及原摘要分开，不交叉装载 [C8725][C8730]。
SUPERSEDED-OK holder_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8726]。
SUPERSEDED-OK native_dev_q.py 本岗本次所用原件，依完整路径及摘要区分 [C8727]。
SUPERSEDED-OK guard131_q2.py 本岗本次所用原件，依完整路径及摘要区分 [C8728]。
SUPERSEDED-OK reader_ready.py 本岗本次所用原件，依完整路径及摘要区分 [C8729]。
SUPERSEDED-OK MODULES_Q2.sha256 本岗本次所用原件，依完整路径及摘要区分 [C8734]。
SUPERSEDED-OK child_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8810]。
SUPERSEDED-OK native_dev_p.py 本岗本次所用原件，依完整路径及摘要区分 [C8813]。
SUPERSEDED-OK PORT30H.txt 本岗本次所用原件，依完整路径及摘要区分 [C8815]。
SUPERSEDED-OK cl812_limits30h.py 本岗本次所用原件，依完整路径及摘要区分 [C8821]。
SUPERSEDED-OK host30h_l.py 本岗本次所用原件，依完整路径及摘要区分 [C8822]。
SUPERSEDED-OK parent30h_l.py 本岗本次所用原件，依完整路径及摘要区分 [C8823]。
SUPERSEDED-OK PORT_LIMITS.txt 本岗本次所用原件，依完整路径及摘要区分 [C8824]。
SUPERSEDED-OK transfer_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8723]。
SUPERSEDED-OK A30.md 采用已直接调用子事件的分支，保管仍归原岗 [C9308]。
SUPERSEDED-OK CLAIMS_A30.txt 本岗本次所用原件，依完整路径及摘要区分 [C9309]。
SUPERSEDED-OK evidence.py 本岗本次所用原件，依完整路径及摘要区分 [C9400]。
SUPERSEDED-OK evidence.json 本岗本次所用原件，依完整路径及摘要区分 [C9401]。
SUPERSEDED-OK plan.txt 新增验收的预定计划 [C9402]。
SUPERSEDED-OK edge.py 主机的材料与延迟接入程序 [C9403]。
SUPERSEDED-OK link.py 新增离线组装器，沿用原独立方渲染程序 [C9404]。
SUPERSEDED-OK extra.json 本岗本次所用原件，依完整路径及摘要区分 [C9405]。
SUPERSEDED-OK check.py 本岗本次所用原件，依完整路径及摘要区分 [C9406]。
SUPERSEDED-OK peer.json 本岗本次所用原件，依完整路径及摘要区分 [C9407]。
SUPERSEDED-OK PORT_HOST.txt 本岗本次所用原件，依完整路径及摘要区分 [C9408]。
SUPERSEDED-OK scan.py 本岗本次所用原件，依完整路径及摘要区分 [C9409]。
SUPERSEDED-OK callsA.json 本岗本次所用原件，依完整路径及摘要区分 [C9410]。
SUPERSEDED-OK basis.txt 首轮前提核对原输出，与外退记录互补 [C9411]。
SUPERSEDED-OK basis_rc.txt 本岗本次所用原件，依完整路径及摘要区分 [C9412]。
SUPERSEDED-OK check.txt 新增接线原输出，与外退记录互补 [C9413]。
SUPERSEDED-OK check_rc.txt 本岗本次所用原件，依完整路径及摘要区分 [C9414]。
SUPERSEDED-OK PINS.json 普通软件摘要表，不含实际访问凭据 [C9415]。
SUPERSEDED-OK audit.txt 仅本单的命令扫描，和外退记录互补 [C9416]。
SUPERSEDED-OK audit_rc.txt 本岗本次所用原件，依完整路径及摘要区分 [C9417]。
SUPERSEDED-OK basisA.tsv 本岗本次所用原件，依完整路径及摘要区分 [C9418]。

```claims
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8935 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\p09_limits_30j.py | d04bcc11a13f0c6be101ae164e8acaab6c035aa90a40d7dd8c02726409a30136
C8936 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\p09_limits_30j.txt | 9fc789ce8014158038f562c65501674f920f765c3b73604b8e3617a0104fb700
C8965 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\j\J30.md | d05ac3b121051d7acb2cf21326ccef985df96b6dc723918f31e0b89ebf17bd9d
C8966 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\j\CLAIMS_J30.txt | 2bafdf12a76eb075cb8998e3c7bdd13a3a29b0d920a1f93b97b52a82fe1767bf
C8906 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_LIMITS_30J.md | 0a3e9bc0bdc220cc19a965b54c2efc5c4531c4f2bef20595e44930be27b1f48a
C8907 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_LIMITS_30J.txt | eb816c24b841d886f1aaa978eedcd107111b731f4a7b4c99efc43a37d4fd527d
C8625 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C8970 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\body30j.py | d4fa42d98c5776d1da24713495f00ef856fa7dc37680a3362e18f5df6f1d3574
C8971 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\DUTY_30J.md | 62f6cad82a25dd20a23e3a23b609d2622593a31ba782581fe3ea6f7dab2bdd89
C8972 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\CLAIMS_DUTY_30J.txt | 9017a0e20ab2c04e779e07bdb1ea360665aa086970f2d8f9daa0edc619bfd2e2
C8967 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\manager30i.py | 9868201a2e12fc571a731b1e699fc13aaed56b8b9f0ee567c84fc20e94297960
C8968 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\E30.md | 99f2d1b2c03167072a0e79badf171aa870158528642fa403cbfbe723d700447d
C8969 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\CLAIMS_E30.txt | b57cdf49aef31bba6dae0c443bf1ecac416bc8c72301addc1d0acbe283f8ad28
C8908 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\SOURCE_30I.md | 575f8b76fc6714816da097be619250bb965c2d31492363dee86a479620258936
C8909 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\CLAIMS_SOURCE_30I.txt | ea369cd08f72519c214ebd07cc37bd88efd529396e4dd7240e591b4f1ab6083b
C8910 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\REQUEST.txt | b16f58556a4f019cb6d5cd351eda5fa50bc6a471ac69f28aa6ffd53da43706d3
C8911 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\receive06.py | 23318fbbf85780c78f15ff7c5e6ceedd145050490886e0d3a8e18ccb6c308e07
C8890 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\I30_r2.md | 0d896578387a052e8c46a4a7674e1fca8cfbf45de8c426a1e6a7cfcd7f3794b9
C8891 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\CLAIMS_I30_r2.txt | 00ec7976109a66ef927c72ad37ab8948a22acd3ea2da60e7cc24ce62353a5f29
C8850 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_ACTUAL_30I.md | 7524d40aadff3bac54c10e329205a759c9ccf429898811c442b6ee950f649c36
C8851 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_ACTUAL_30I.txt | a24d9fb12cd8deccfb6a2f4ed9f9baba6d8214acfe4a7190ee6629eb3aef50ca
C8914 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SOURCE_DUTY_30J.md | a950685b98fda44b12f6eef6aa21142e1f5f363fe80179ab92120f2956e82820
C8915 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_SOURCE_DUTY_30J.txt | 0ebc16090fc188e880a33549e467c3245fbca7435a89cb8983a05d1a17564692
C9300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_ATTACH_30J.md | 3164032fd3a14633d8c5cec22d68f1a6b771cf01a5b0cbed16328506e37ac499
C9301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_ATTACH_30J.txt | 485a0308c85fb4e9e73b23847756602b4b0dbbd5c4c1b9a8a7d1fb67b6b8a272
C9302 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\PORT.txt | 9555bde3787c7c91427e925e0bc5301e2e4f150e25de7f695dd3080cff223e9a
C9303 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\attach30j.py | fc638c1ab20309833d61969c351a1fdd223dbd7713466c6e61dfc45cc1130cff
C9304 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\activation.py | 375b58313039463586ce17b9d5bb7dc5d32edbed7844e1a6a3c4cba44aa2d131
C9305 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\entry_body.py | 3531a97259f83efbadff0b11aae2a46686d912c0d0086b789ce8a6b77c04038c
C9306 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\scope.txt | 58dda357d65c045e93e9ee9d59e8481cd281af2e410e23c4f700575e1fb0d595
C8408 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C8409 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C8755 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\route06.py | 3903c4fbb5defb954898a18ae193d4129b8867dcb197c9498ce01f687506cff1
C7931 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\MANIFEST_Q2.json | 47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542
C7949 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C7943 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C8313 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\DELTA06.json | 1f4d09bb613dd71af6647f69a0a7c2d802ef7f98d272661ad8fecf1e843886fa
C8312 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\release06.py | 7353cb447668d348270b340a0d7150d0fb1ecbf5c0265cef6d8da2c056453e32
C8132 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\mount06.py | 26578f752db82c652fe10a24623586ce7d8303ac2c795e693119a2f796e96656
C8131 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\p09_load06.py | 5fc838af2109bf27bfa0d5ecfbff74494dbe446ae0f3f33015fcd3b2ddb25a80
C8092 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\program_q7.py | 4bcb21fae0382c2a85c4a49a2d05b6353f439628ee5ac495b9f6e74548dfc068
C7972 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\link_q5.py | 4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a
C7932 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\routes_q3.py | de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec
C8097 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\CATALOG_Q7.json | ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55
C8060 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\cl449\realbind.py | 4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48
C8061 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\REVIEW.tsv | 3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0
C8719 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C8720 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C8721 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\junction_o.py | 4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b
C8725 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\live_q2.py | 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d
C8726 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C8727 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\native_dev_q.py | 98a08261b26be3489194770341597eec0aee7acf7d32562c3f0419714ebf58a1
C8728 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\guard131_q2.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C8729 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C8730 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C8734 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\MODULES_Q2.sha256 | 09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f
C8810 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\child_o.py | 3e716f2f3196689fe3bbf69330f983092a1f7746d1dfa6e2a940ecf756c5cd29
C8813 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\native_dev_p.py | 04383d93aa2924f201d492951fe4c1d8b8b3abe8a3350a919044f05f04558d45
C8815 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\PORT30H.txt | 513444e0d1ad18d033d1cdcc26e15e444e2cfe121a7792bf4bd27f7b2b0aef07
C8821 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\cl812_limits30h.py | cdb9efccbbfa5bee809f76470e4b25767daafc88ce53d0581b7e4d2edeaef5df
C8822 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\host30h_l.py | f4c221b80bc5eddd017c673183dcfea226b0bffd60ef27caa5cee843e93f2e28
C8823 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\parent30h_l.py | 7698bfdb5cddfc3e5250dd3994c5b8d5da27c4f6e6305254e49a1e23ebc2d1b4
C8824 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\PORT_LIMITS.txt | d4dde5fee5d92cca1061354358e5d3d86ce923a5a76f3889f64660c5f8355868
C8723 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\transfer_o.py | af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019
C9307 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\MANIFEST_Q2.json | 47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542
C9308 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\A30.md | b9124a033d528808e2248247a85acbf5f657d54adbba3c7e66897df0033a58ad
C9309 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\CLAIMS_A30.txt | 16e2bd3869e79b5ebe15b774f8ef6d79b900a976b492f9a9b3c71012ccc73ede
C9400 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\evidence.py | ca74ff18624d2c1650c1b94943a24f7fbfaf00821daef52fa948bbc209b28a06
C9401 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\evidence.json | d3f4f3b6587948decf327999ba5d135d731b736a9191da5b4989b98867138e5e
C9402 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\records\plan.txt | 3b7ca35f683a0a78fa02cc75fb16ca827f24fed04eb710a7652e4574bd776566
C9403 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\edge.py | 4dcfc73761cc3118466b4ed240dd5b8ac307849e59dcd7b050a3b5115719bf24
C9404 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\link.py | 8543881d63c0d21531f94c3da3d2186025e26a555d429c686b6dddddb8b93002
C9405 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\extra.json | bbc9a79dd3cbfa4c0a450abfca602cf7d6182b5a3126b7f161eb7972d15659a2
C9406 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\check.py | e52463ccfa44b9978788d3afac8155c0103246b1f04c16d7baac6adef2e44ab0
C9407 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\peer.json | 8aa18e0dcf67c09b34a158f9e65636a31a975dc65d44be6ebfd7294889bd2246
C9408 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\PORT_HOST.txt | a7a0e84055bf05b37f244bcd25175cd4718ac819e449f1a814bb66f75c42869b
C9409 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\scan.py | c9068fac6956f08f6f1bed77f3fe7488439b2ddcb61cfb6fdebfa14363535ed5
C9410 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\records\callsA.json | f7d5cbd1abebeab29fcc607b2a5a348251888cff604374dea16dbd92c9040f85
C9411 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\records\basis.txt | bcb3907207d2a82ea9e4a8b9737ea8edb4bad8fd6984c26bf5f19705c0abe0ca
C9412 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\records\basis_rc.txt | 4d4a53c88a72c42bc68700cd0eaffb6522c24c1411e91aba9630578bdcda4da0
C9413 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\records\check.txt | 8366c2b5e727fa48a41e98b9ea4f9b020267a1c6b9c8a1cec1a618bcd29bf4d9
C9414 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\records\check_rc.txt | f92fe22698caa5ed1b741fc628ad9b9866e81dff17261373184d85570e5a18ef
C9415 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\PINS.json | 6430a1752180bfdb7531c380e82fc6c6c1f3319432ff89021074640b536a1098
C9416 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\records\audit.txt | eaf3078c119d5903f9fe48d6504ea23f017a3918b50b49bc30eafc6f10e6125e
C9417 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\records\audit_rc.txt | 24ddfb2efcb00fcb9c9af8db7ee07b08cde61cf1a4c73aefd1112ae1b9ad5212
C9418 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\records\basisA.tsv | a436ed70c556d2b7d5b6943cdcc2cc53fcf2e8c1d797d9db248cec1a7e8e8cd3
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗对验证边界、工程接法与未证现场条件的判断。
```
