# P09 开发首颗主机与独立限权入口 30H [C8801][C8825][C8859]
Tier 1 - 本机工程交接，实际启动和业务访问仍由原岗按原授权办理 [C8408][C8625][C8801]。
Action: none
台北 2026-12-30 13:02。**补充分析，非登记终点。** 只交首颗 20261006 的本机接法。采用 [CALL_L.txt](CALL_L.txt)，SHA-256 ffcf58ec66b63f1aa406c360ab1aa1819e30402fe6dbafb9ca5d38f6ce008b85。父子两端使用 CL812 的限权配套版，来源端与持有端继续使用原受托对象。五组增量核对已过，未安装、接站、开业务输入、拟合、评分、封存或派生实际作业 [C8801][C8821][C8822][C8823][C8824][C8859][C8881][C8882][C8885]。

## 0　第零步及原依据 [C8801][C8802]
统筹原单与相邻回执逐字摘要、填时后绑定及末行 PASS 相符。核第一、二项、共同条款与主机角色，复核原申请、原答与两个安装交接，未见相抵证据。独立岗初版与限权版各自核正文、回执及程序。沿第七版双技能和第四版纪律。工程准用等效权限隔离，负责人原要求的逐颗实证、独立监督、撤读和分账均保留，账户数不作新增条件 [C6978][C6979][C7012][C7013][C7014][C7015][C8408][C8409][C8625][C8623][C8624][C8801][C8802][C8814][C8820][C8825][C8826]。
主机 #12885 的九件和独立方 #12886 的软件状态只沿原交接。装载基准仍取 SW01、SW02 的原安装回执和同次身份，软件属主不代表业务权限。两套 live_q2 按原根和各自摘要装载，原树无改动。30H 三件新程序尚未实装。保留原通道和已用锁，不另开旧监督或重取批次 [C8522][C8523][C8539][C8540][C8616][C8617][C7931][C7932][C7949][C7972][C8092][C8312][C8313][C8714][C8715][C8716][C8725][C8730][C8734][C8824][C8825]。

## 1　实际调用、对象出处与隔离 [C8859][C8824]
- 受托文件以原隔离解释器进入。每个角色在装载业务模块前执行 [CALL_L.txt](CALL_L.txt) 顶部一段。唯一顶层调用为 `limits.run06(__name__, role=role, protected=protected, reads=reads, spools=spools, route_bytes=route_bytes, image=image, live=live, **own)`。四角色仅持自己的参数。原 CALL.txt 与原 host30h.py 留作比对。当前只配 cl812_limits30h.py、host30h_l.py、parent30h_l.py 和原 route06.py，原程序不得与新版并启 [C8755][C8852][C8854][C8859][C8821][C8822][C8823][C8824]。
- 装载由原持有人供九件字节、原安装回执、两套规则认可的根与实际身份、清单及两套内存软件。原程序仍逐件核验，保留实载与来源见证、原目录核查与父端路径恢复。新分支到 routes_q3.bind 取得 host、peer、child_fields 后转独立父子入口，不构造旧版三通道、不编辑旧守卫。原 realbind 和 REVIEW 只取软件常量，按原目录核对 [C8181][C8182][C8312][C8313][C8314][C8092][C8097][C8060][C8061][C7949][C7972][C7932][C8755][C8822][C8859]。
- 来源和持有端各自在限权入口内调用原 source06 或 holder06，取本次返回的对象继续，禁止再直接调用一次。有原保留批次即沿原事件接续。三票核齐时独立父端用已注册模块的 review06 核 canonical plan，只把审核字节回交原源端，原源端唯一 commit，独立 accepted 按原记录查证。仅在实际子进程身份和独立事件已核时交首颗。持有端仅经原专口提供 admit、acquire、groups，正式解锁和租约仍在持有人原域 [C8131][C8132][C8717][C8721][C8722][C8723][C8724][C8725][C8728][C8730][C8731][C8732][C8755][C8821][C8822][C8859]。
- CL812 保有父端、不可重用的占用、审计与保管。父端供三票、前序、真实 control 和 observer、当前子端身份、四处受保护根及原预算。子端仅由原 Member 按名调用 boot06，传入颗号。其 supply 只取本颗绑定、同代来源证明和专属通道。原 child_fields 将 provider 和 witness 封进 _Original，Development 接 original，再将 dev 交 worker06。原 journal、authority 及限读游标保持。完整键表与角色传入时序见调用文本 [C7932][C8718][C8719][C8725][C8726][C8727][C8729][C8733][C8810][C8811][C8813][C8822][C8823][C8824][C8859]。
- 独立父端凭同一匿名描述符逐字回读一次，验原格式后撤读、排他落名、关闭，再核身份并记首锁。子端只获该次回读的内存字节。独立端凭实际退出及原见证对账，后续只核对象元数据。失败保留占用，无第二次写入或读取。原拟合与旧具名写口均未在本机启动 [C8626][C8720][C8730][C8732][C8811][C8812][C8823][C8824][C8881]。
- 同次须由受托方核真实根和设备身份、Linux 自限能力、角色读目录与各自独占工作区、独立事件源、不可重授和撤回状态。四根由原岗给定，顺序为 admin、private、watch、archive。限权入口只约束该批进程。若操作者还可经相同身份另开无限制进程，须由原管理者实际排除该能力或交原独立保管边界。未见此项实证，不能凭本机验收放行，不能自行追加目录、伪造事件或使用固定成功回调 [C8408][C8623][C8801][C8821][C8823][C8824][C8825][N01]。

## 2　验收计划、首错与修订 [C8850][C8866][C8868]
- 首个辅助变量未赋值使 PowerShell 参数绑定失败，保留首错。统筹解除后仅恢复三个已指名路径，原命令同文退出 0。文字排版时另有一次 JavaScript 字符串引号解析错误，在产生文件前已停止，修正情况独列 [C8851][C8853][C8860][C8872]。
- 原计划及首版检查保留。首版直接将子端供应字段比到末层，忽略中间构造，退出 1。经统筹准修后逐层核入参、入构造器和原返回键，原覆盖不删。原诊断、原因、第二版与差异均保留。原主机和限权主机仅配对的父端摘要不同，限权父端增加按已装策略核目录拒读 [C8855][C8856][C8857][C8858][C8861][C8862][C8863][C8873][C8874][C8875][C8876][C8821][C8822][C8823]。
- 第二版各层签名比对已符，手例在第四组将读取方法误作迭代器传入 next，退出 1。原值诊断证实为夹具类型误用。修订只保留并复用同一个迭代器及更新计划引用，原期望不动。另版一次完成 [C8864][C8865][C8866][C8867][C8868][C8877][C8878][C8879][C8880][C8881][C8882]。
- [第三版检查](check3.py) 和 [计划](PLAN3.tsv) 事前固定摘要。两版调用逐层核齐，未变的交付、关账和回读函数核同源后只用限权配套版完成手例。原入口签名和配套摘要、同代移交、十一字段对应八字段、唯一回读、匿名操作顺序五组正例通过。改路由字节、改代次、少一次 lookup、改回传字节、改匿名回读字节五类分别按预期拒绝。退码 0，程序与计划前后摘要相同。仅本机普通源码和自造内存手例，未测内核执行、真实派生、受托通道可达性或实际文件保管 [C8866][C8868][C8881][C8882][N01]。

## 3　前提文件与破坏性命令扫描 [C8871][C8872][C8887]
附[底单](records/base30h.tsv)、[调用记录](records/calls30h.json)和[扫描原文](records/audit.txt)。同轮 66 条本机命令含并行工程参照核对及 16 批新增，保留第 32、42、58 条非零。未发现破坏或远端执行命令。手核轨迹中的动态编译限定在已核程序定义，pickle 只作本进程自造函数名往返，匿名写只经内存替身。本次无新 SSH。未递归审查系统库，JavaScript 用于整编存档及新增，扫描后仅执行扫描收尾、摘要及两页文证的新增和原门核回。原始异常均留原处 [C7943][C8851][C8860][C8866][C8871][C8872][C8873][C8877][C8885][C8886][C8887]。

## 4　采用依据 [C8801][C8824]
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本岗本次所用原件，依完整路径及摘要区分 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本岗本次所用原件，依完整路径及摘要区分 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本岗本次所用原件，依完整路径及摘要区分 [C7014]。
SUPERSEDED-OK owner_primary29h.json 本岗本次所用原件，依完整路径及摘要区分 [C7015]。
SUPERSEDED-OK owner_CG_real_29o.json 本岗本次所用原件，依完整路径及摘要区分 [C8625]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 本岗本次所用原件，依完整路径及摘要区分 [C8408]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt 本岗本次所用原件，依完整路径及摘要区分 [C8409]。
SUPERSEDED-OK PRIMARY_HANDOFF_BOUNDARIES_29O.md 本岗本次所用原件，依完整路径及摘要区分 [C8623]。
SUPERSEDED-OK CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt 本岗本次所用原件，依完整路径及摘要区分 [C8624]。
SUPERSEDED-OK PORT_CG_30G_r2.md 原受托来源接法继续有效，监督入口改用本轮限权版 [C8616]。
SUPERSEDED-OK CLAIMS_PORT_CG_30G_r2.txt 本岗本次所用原件，依完整路径及摘要区分 [C8617]。
SUPERSEDED-OK SW06_30F.md 本岗本次所用原件，依完整路径及摘要区分 [C8522]。
SUPERSEDED-OK CLAIMS_SW06_30F.txt 本岗本次所用原件，依完整路径及摘要区分 [C8523]。
SUPERSEDED-OK SWG12886.md 本岗本次所用原件，依完整路径及摘要区分 [C8539]。
SUPERSEDED-OK CLAIMS_SWG12886.txt 本岗本次所用原件，依完整路径及摘要区分 [C8540]。
SUPERSEDED-OK worker.py 只取匿名同描述符机制，不调用原拟合 [C8626]。
SUPERSEDED-OK MTR_WF_ENGINEERING_30H.md 本岗本次所用原件，依完整路径及摘要区分 [C8801]。
SUPERSEDED-OK CLAIMS_MTR_WF_ENGINEERING_30H.txt 本岗本次所用原件，依完整路径及摘要区分 [C8802]。
SUPERSEDED-OK route06.py 本岗本次所用原件，依完整路径及摘要区分 [C8755]。
SUPERSEDED-OK HANDOFF_P09_CONNECT06.md 本岗本次所用原件，依完整路径及摘要区分 [C8181]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_CONNECT06.txt 本岗本次所用原件，依完整路径及摘要区分 [C8182]。
SUPERSEDED-OK MANIFEST_Q2.json 原装载清单，沿用安装代次 [C7931]。
SUPERSEDED-OK host_q2.py 本岗本次所用原件，依完整路径及摘要区分 [C7949]。
SUPERSEDED-OK gate_all.py 本次唯一文证门 [C7943]。
SUPERSEDED-OK DELTA06.json 本岗本次所用原件，依完整路径及摘要区分 [C8313]。
SUPERSEDED-OK PORT06.txt 本岗本次所用原件，依完整路径及摘要区分 [C8314]。
SUPERSEDED-OK release06.py 本岗本次所用原件，依完整路径及摘要区分 [C8312]。
SUPERSEDED-OK mount06.py 本岗本次所用原件，依完整路径及摘要区分 [C8132]。
SUPERSEDED-OK p09_load06.py 本岗本次所用原件，依完整路径及摘要区分 [C8131]。
SUPERSEDED-OK program_q7.py 本岗本次所用原件，依完整路径及摘要区分 [C8092]。
SUPERSEDED-OK link_q5.py 本岗本次所用原件，依完整路径及摘要区分 [C7972]。
SUPERSEDED-OK routes_q3.py 本岗本次所用原件，依完整路径及摘要区分 [C7932]。
SUPERSEDED-OK CATALOG_Q7.json 本岗本次所用原件，依完整路径及摘要区分 [C8097]。
SUPERSEDED-OK realbind.py 原软件常量仅供装载器静态取值 [C8060]。
SUPERSEDED-OK REVIEW.tsv 本岗本次所用原件，依完整路径及摘要区分 [C8061]。
SUPERSEDED-OK once06.py 只核旧独立入口边界，不再次启动 [C8714]。
SUPERSEDED-OK watch30d.py 本岗本次所用原件，依完整路径及摘要区分 [C8715]。
SUPERSEDED-OK services30b.py 本岗本次所用原件，依完整路径及摘要区分 [C8716]。
SUPERSEDED-OK source_batch.py 本岗本次所用原件，依完整路径及摘要区分 [C8717]。
SUPERSEDED-OK custody2.py 本岗本次所用原件，依完整路径及摘要区分 [C8718]。
SUPERSEDED-OK cg_supervisor_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8719]。
SUPERSEDED-OK joint_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8720]。
SUPERSEDED-OK junction_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8721]。
SUPERSEDED-OK order2.py 本岗本次所用原件，依完整路径及摘要区分 [C8722]。
SUPERSEDED-OK transfer_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8723]。
SUPERSEDED-OK origin_ready.py 本岗本次所用原件，依完整路径及摘要区分 [C8724]。
SUPERSEDED-OK live_q2.py 原主机和独立方同名模块按实际根和不同摘要分开使用 [C8725][C8730]。
SUPERSEDED-OK holder_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8726]。
SUPERSEDED-OK native_dev_q.py 本岗本次所用原件，依完整路径及摘要区分 [C8727]。
SUPERSEDED-OK guard131_q2.py 本岗本次所用原件，依完整路径及摘要区分 [C8728]。
SUPERSEDED-OK reader_ready.py 本岗本次所用原件，依完整路径及摘要区分 [C8729]。
SUPERSEDED-OK local29p.py 本岗本次所用原件，依完整路径及摘要区分 [C8731]。
SUPERSEDED-OK linux_q.py 本岗本次所用原件，依完整路径及摘要区分 [C8732]。
SUPERSEDED-OK bounded_q.py 本岗本次所用原件，依完整路径及摘要区分 [C8733]。
SUPERSEDED-OK MODULES_Q2.sha256 本岗本次所用原件，依完整路径及摘要区分 [C8734]。
SUPERSEDED-OK child_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8810]。
SUPERSEDED-OK launch_ready.py 本岗本次所用原件，依完整路径及摘要区分 [C8811]。
SUPERSEDED-OK cg_single.py 本岗本次所用原件，依完整路径及摘要区分 [C8812]。
SUPERSEDED-OK native_dev_p.py 本岗本次所用原件，依完整路径及摘要区分 [C8813]。
SUPERSEDED-OK H30.md 原独立端的分工说明，限权变动另按新版 [C8814]。
SUPERSEDED-OK PORT30H.txt 原角色参数说明，限权顶层采用新件 [C8815]。
SUPERSEDED-OK parent30h.py 保留旧版比对，运行候选只配限权父端 [C8816]。
SUPERSEDED-OK CLAIMS_H30.txt 本岗本次所用原件，依完整路径及摘要区分 [C8820]。
SUPERSEDED-OK cl812_limits30h.py 限权流程的统一受托入口 [C8821]。
SUPERSEDED-OK host30h_l.py 与限权父端共同采用的主机件 [C8822]。
SUPERSEDED-OK parent30h_l.py 与限权主机件共同采用的独立父端 [C8823]。
SUPERSEDED-OK PORT_LIMITS.txt 独立方正式调用约定 [C8824]。
SUPERSEDED-OK LIMITS30H.md 本岗本次所用原件，依完整路径及摘要区分 [C8825]。
SUPERSEDED-OK CLAIMS_LIMITS30H.txt 本岗本次所用原件，依完整路径及摘要区分 [C8826]。
SUPERSEDED-OK SCOPE.txt 本岗本次所用原件，依完整路径及摘要区分 [C8850]。
SUPERSEDED-OK stop30h.json 本岗本次所用原件，依完整路径及摘要区分 [C8851]。
SUPERSEDED-OK host30h.py 本岗原主机实现作为逐字差异基线，不同限权版同时启动 [C8852]。
SUPERSEDED-OK resume.txt 本岗本次所用原件，依完整路径及摘要区分 [C8853]。
SUPERSEDED-OK CALL.txt 仅留作原约定与首检原证，实际候选调用见本次限权接法 [C8854]。
SUPERSEDED-OK check.py 首检非零退出保留 [C8855]。
SUPERSEDED-OK PLAN.tsv 保留首次验收计划作为范围依据 [C8856]。
SUPERSEDED-OK diag.py 本岗本次所用原件，依完整路径及摘要区分 [C8857]。
SUPERSEDED-OK reason.txt 本岗本次所用原件，依完整路径及摘要区分 [C8858]。
SUPERSEDED-OK CALL_L.txt 本次唯一采用的调用文本，替换原调用方法 [C8859]。
SUPERSEDED-OK format.txt 本岗本次所用原件，依完整路径及摘要区分 [C8860]。
SUPERSEDED-OK check2.py 保留第二次检查及其夹具错误 [C8861]。
SUPERSEDED-OK check.diff 本岗本次所用原件，依完整路径及摘要区分 [C8862]。
SUPERSEDED-OK PLAN2.tsv 保留逐层检查计划 [C8863]。
SUPERSEDED-OK diag2.py 本岗本次所用原件，依完整路径及摘要区分 [C8864]。
SUPERSEDED-OK reason3.txt 本岗本次所用原件，依完整路径及摘要区分 [C8865]。
SUPERSEDED-OK check3.py 采用此版完整比较与手例 [C8866]。
SUPERSEDED-OK check3.diff 本岗本次所用原件，依完整路径及摘要区分 [C8867]。
SUPERSEDED-OK PLAN3.tsv 第三版只同步本机检查脚本身份，保留所有比较 [C8868]。
SUPERSEDED-OK scan.py 本岗本次所用原件，依完整路径及摘要区分 [C8871]。
SUPERSEDED-OK calls30h.json 本岗本次所用原件，依完整路径及摘要区分 [C8872]。
SUPERSEDED-OK check.txt 仅存第一次拒绝原文 [C8873]。
SUPERSEDED-OK check_rc.txt 首次拒绝的退出与时点 [C8874]。
SUPERSEDED-OK diag.txt 本岗本次所用原件，依完整路径及摘要区分 [C8875]。
SUPERSEDED-OK diag_rc.txt 本岗本次所用原件，依完整路径及摘要区分 [C8876]。
SUPERSEDED-OK check2.txt 保留第二次测试助手报错原文 [C8877]。
SUPERSEDED-OK check2_rc.txt 第二次检查非零时刻与原件 [C8878]。
SUPERSEDED-OK diag2.txt 本岗本次所用原件，依完整路径及摘要区分 [C8879]。
SUPERSEDED-OK diag2_rc.txt 本岗本次所用原件，依完整路径及摘要区分 [C8880]。
SUPERSEDED-OK check3.txt 本次实际通过的五组输出，与退码并列 [C8881]。
SUPERSEDED-OK check3_rc.txt 同次时点、原输出摘要及实退，与检查输出互补 [C8882]。
SUPERSEDED-OK audit.txt 本岗本次所用原件，依完整路径及摘要区分 [C8885]。
SUPERSEDED-OK audit_rc.txt 本岗本次所用原件，依完整路径及摘要区分 [C8886]。
SUPERSEDED-OK base30h.tsv 本岗本次所用原件，依完整路径及摘要区分 [C8887]。

```claims
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8625 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C8408 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C8409 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C8623 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C8624 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C8616 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\PORT_CG_30G_r2.md | 3f9384221759d837ce7939e3489dfe181aad4ffd7cd206b9a8983e2faebb199b
C8617 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\CLAIMS_PORT_CG_30G_r2.txt | 11cbe1b638c9ecb9bd0b230857448d195c6862194bf729ae6fe05483a6862e6f
C8522 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\SW06_30F.md | ca18a382f3952bc904d28661438e996d0df1c46c2258684afdae6d62af3a9e1e
C8523 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\CLAIMS_SW06_30F.txt | 061c39c328260160e65e08e148f1be5e2a37ce8170fc74e8865412f6d12c9a72
C8539 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\issue\SWG12886.md | 129aa6159a1e4fb087054763a153996d1640d2dfe1d075945ebc8c2e155a0be6
C8540 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\issue\CLAIMS_SWG12886.txt | 693abc03ef7b50678af639be6e5dbdbc20082313794f5fcdb35180b952beb5de
C8626 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C8801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70
C8802 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WF_ENGINEERING_30H.txt | a211d46bd91d72401f7b222b473ffeac7c25bca3e05c2219d3a1e4e3c072e9fc
C8755 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\route06.py | 3903c4fbb5defb954898a18ae193d4129b8867dcb197c9498ce01f687506cff1
C8181 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\HANDOFF_P09_CONNECT06.md | b647f203baabb55dd842fdd1b4598f6ac4cc9e49d69041ebaeb0c518fbaa9ee3
C8182 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\CLAIMS_HANDOFF_P09_CONNECT06.txt | 084306f495ad0c2443d9e06c45131398b2232aa01158383720eb4e69b962b256
C7931 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\MANIFEST_Q2.json | 47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542
C7949 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C7943 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C8313 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\DELTA06.json | 1f4d09bb613dd71af6647f69a0a7c2d802ef7f98d272661ad8fecf1e843886fa
C8314 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\PORT06.txt | 5e2eea53077223178b0b05107f3a7be7dae0a8d18aed7cceb71c68f391ce9b22
C8312 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\release06.py | 7353cb447668d348270b340a0d7150d0fb1ecbf5c0265cef6d8da2c056453e32
C8132 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\mount06.py | 26578f752db82c652fe10a24623586ce7d8303ac2c795e693119a2f796e96656
C8131 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\p09_load06.py | 5fc838af2109bf27bfa0d5ecfbff74494dbe446ae0f3f33015fcd3b2ddb25a80
C8092 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\program_q7.py | 4bcb21fae0382c2a85c4a49a2d05b6353f439628ee5ac495b9f6e74548dfc068
C7972 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\link_q5.py | 4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a
C7932 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\routes_q3.py | de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec
C8097 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\CATALOG_Q7.json | ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55
C8060 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\cl449\realbind.py | 4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48
C8061 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\REVIEW.tsv | 3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0
C8714 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\f\once06.py | 2fea1666a9f51e28463e617949b755ee0caba084fba73759d2c523b1a38ea65b
C8715 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\watch30d.py | 45c0401c1e82ed7509584002aae91091009ca841f7fb83028c4d9a971b0deeef
C8716 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\services30b.py | aa858a4fe41ef40a1b55c7a5626a749a547b819b8a76085661993b224e4b6995
C8717 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\source_batch.py | 11d986dafe67467751b269399d5b97c3c1552a8f0fb0b4bede6773514e383a60
C8718 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C8719 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C8720 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C8721 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\junction_o.py | 4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b
C8722 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\order2.py | 9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b
C8723 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\transfer_o.py | af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019
C8724 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C8725 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\live_q2.py | 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d
C8726 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C8727 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\native_dev_q.py | 98a08261b26be3489194770341597eec0aee7acf7d32562c3f0419714ebf58a1
C8728 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\guard131_q2.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C8729 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C8730 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C8731 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C8732 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\linux_q.py | 462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa
C8733 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\bounded_q.py | 12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3
C8734 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\MODULES_Q2.sha256 | 09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f
C8810 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\child_o.py | 3e716f2f3196689fe3bbf69330f983092a1f7746d1dfa6e2a940ecf756c5cd29
C8811 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\launch_ready.py | 391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e
C8812 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\cg_single.py | 7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6
C8813 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\native_dev_p.py | 04383d93aa2924f201d492951fe4c1d8b8b3abe8a3350a919044f05f04558d45
C8814 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\H30.md | 27cde915fba720e4ac6dc8d5b126fa865cedad9b9750e80d136ad2b7182be24c
C8815 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\PORT30H.txt | 513444e0d1ad18d033d1cdcc26e15e444e2cfe121a7792bf4bd27f7b2b0aef07
C8816 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\parent30h.py | 8ac6ab434c74f0a8c22394a4baa033d6367736a33a19cbab2fc7e67f237b16fc
C8820 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\CLAIMS_H30.txt | 2c78eaf1b153c98d4542610a3a0b0153491e23f9f9f5bf273633c85c8e826688
C8821 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\cl812_limits30h.py | cdb9efccbbfa5bee809f76470e4b25767daafc88ce53d0581b7e4d2edeaef5df
C8822 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\host30h_l.py | f4c221b80bc5eddd017c673183dcfea226b0bffd60ef27caa5cee843e93f2e28
C8823 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\parent30h_l.py | 7698bfdb5cddfc3e5250dd3994c5b8d5da27c4f6e6305254e49a1e23ebc2d1b4
C8824 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\PORT_LIMITS.txt | d4dde5fee5d92cca1061354358e5d3d86ce923a5a76f3889f64660c5f8355868
C8825 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\LIMITS30H.md | 6cd0e1fbbc28dea1626b535be2fe92ed10d628ef70eb3f03c58f11a501ea7171
C8826 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\CLAIMS_LIMITS30H.txt | b70b214ccd7c13188787b059d93bddec18acd936e423d9344692d57bf7d20620
C8850 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\SCOPE.txt | 28550617c5f9e4957419f6598c0feaa25c0aedb4a79977a8c7cedefc3ca325c3
C8851 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\stop30h.json | 690b0e6e608fa7a5814a258bf51d4af45f29e2fae60d01608b1b75548356a5cb
C8852 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\host30h.py | 202ce44fba1def5577315ed5473610527a9e863a7e4075ac21664fc7d9fa7cca
C8853 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\resume.txt | 5eab4fc396c1ba644eba2dc633dbe7243ff229f2a7f4608e741d332f44b20307
C8854 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\CALL.txt | 046b8b1a0cb20c8e3e5b568f6b9fac93315142cacf0e942c53005c18e2915226
C8855 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\check.py | dc14daa9f0e3846c555732385c38bfa39a0232fb6159e823a808ea9d553eb5f6
C8856 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\PLAN.tsv | 603c02fb7758572811fe270a9d443ffdb34db2d5c03824ebad4e434f33765987
C8857 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\diag.py | 94fc521e9ba903976fb8a6fb981bcd675cbfe1f8d1b201cb37d949d6a8fe11a0
C8858 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\reason.txt | b795141da080efb1363f278b0a3571ec87c1743799b466f2ecc368c0c5fb6360
C8859 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\CALL_L.txt | ffcf58ec66b63f1aa406c360ab1aa1819e30402fe6dbafb9ca5d38f6ce008b85
C8860 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\format.txt | bf6c482716630b980ae2f29b02f6305651edbfb3927d540e7c2c6a3b9b073de6
C8861 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\check2.py | c9b0c1e34f0c3e58fe1e46ee4919150cefe3b240cced121dec347652e76db930
C8862 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\check.diff | 22727ddaf8570559e4f928bf4a6cd15bac6163a48cde228b3852778a68701b62
C8863 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\PLAN2.tsv | 6c9df969efca63b70e7b02341cf5d27f916f2934427252505e66a8f5f503151f
C8864 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\diag2.py | 50ce0a0e3e4a0331ad784d602800056826d7667971b5c92c94c0959793244f89
C8865 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\reason3.txt | c238668d5817b3b79eaff6baca2578cf6210f0f8ec3f00311736710b68e936a2
C8866 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\check3.py | 02eeaa4e464e3e1ced5cf66f579be32ecadf7bd8e43a36aca03e5ad1855b3679
C8867 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\check3.diff | 5c26c3252eceb0344395989a3ba0b07a63ce2500ee6e05966775518ada00e412
C8868 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\PLAN3.tsv | bd9e3d7ff8e9477ebe5a8557dece2566bc3f96eae7bc5301e7dcef3ed2b52b3b
C8871 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\scan.py | 5f49cfae683bd42d4941135aadc598530ae34720bdaa208926bf4a4dbae6cbe2
C8872 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\calls30h.json | 2b46fc55301775aca07da908132fa584c6a609f1cf73849795e51686ed41a1c5
C8873 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\check.txt | 8e461cf7842a04cca4152cc2c34290f805d339ce326cae73e101d6ac8b072e3b
C8874 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\check_rc.txt | 1ebfdaa38215a4d9b23a1a1631c1fcf1a6e2b4732505a8599137a5ef732c67b4
C8875 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\diag.txt | 0c7a2a63fa8d80b6c07ae94d4351e22a457ae7f9da40f3759f91db028fab2593
C8876 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\diag_rc.txt | 916e0b2e811705ddd6fb57b996e1bf92e045fcea3038ed081d9f2245061d74db
C8877 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\check2.txt | e6297609b2127700dd729523e5a1b7415f01fe6ea3d511a95bb51f178687de3a
C8878 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\check2_rc.txt | 8449a7db2e60057846daa1c4374faa7f9facd23d495c7d5123d2cbac581eeb98
C8879 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\diag2.txt | 92968de16825adaca55cf83e4c2e5edce1041528b70ee7ecdef0253626a7b4d4
C8880 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\diag2_rc.txt | 032b7d5e3941cd312daec688585cf865308efc1be3c83b87ca14132acbf4042d
C8881 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\check3.txt | 0b3677235ef8997aa9b1e2d6253a491c4f2de5078ff98bcd8ce194b6467de190
C8882 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\check3_rc.txt | d5c96eb65e2bd5be0f0d522e446d04a9f709436d7207e6c6dc767e1ca178487b
C8885 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\audit.txt | c42b04b87af6fa143f72108fe4eaa2a9127bc8e465e457a21d8690579074c5ee
C8886 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\audit_rc.txt | f2c0719257d44b299655b6572ef2a832101f0f54d4c582e555c7e3a0fb2ceeeb
C8887 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\records\base30h.tsv | cc9318664e229bc252680e99ea417c6fe726e6f89115112306a93f9d1123320f
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗对验证边界、工程接法与未证现场条件的判断。
```
