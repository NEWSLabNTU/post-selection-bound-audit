# A23 原岗交接 · 本机持柄防替换 [C8800][C8811][C8817]
Tier 1 - 仅增原岗本机保护接点及无业务观察，原件不改，仍受长期路径和原日志停点约束。[C8800][C8273][C8191]
Action: none

**当次可接。** 原空根及完整父链身份与上次记录相符，六柄从核源至撤回后末核均在持。七个检查点均核到六个目录拒绝删除共享，待删除数为零。无业务前台实退 0。最终释放完成，无在途。本单未实收。[C8817][C8818][C8813]
**保留 HOLD_PARENT。** 上级长期权限风险没有消失。原岗可在一次受托期间按下述程序保护同一组对象，不能把这次观察当作下次的独占、未用或准发凭据。[C8273][C8761][C8810][C8817][C8191]

## 第 0 步 [C8800][C8801][C7012]
最先核本单相邻回执、填时摘要和正文。再核同岗交接、原令与原条件单，连同直接父端令和原保管记录共七对，均核符。沿用已读第七版 research-core、research-analysis 与核对纪律 v4，原权限和首证不变。[C8800][C8801][C8273][C8274][C8191][C8192][C8281][C8282][C8700][C8701][C8187][C8188][C7198][C7199][C7012][C7013][C7014][C8823]
本单第 8 行允许在本岗既有空根做当次持柄增量。前单确认创建和关闭后重绑，也留下上级风险。新增程序限当次受控区间，原程序的长期判定原样保留。与原分工、前证和禁令未见实据矛盾。未读任何实件，未复用旧时段或共享日志。[C8800][C8273][C8754][C8811][C8820][C8823]

## 1. 受托入口的保护范围 [C8811][C8819]
window30d.py 第 51–83 行先核上次独立保存的行政原证与已核程序。[C8811][C8754] 第 85–129 行从卷根起逐项持有原目录句柄，后五件都按直接父柄和单个名字打开既有目录。全链禁删除共享，最后一级排他。真实根不建、不改、不列举，权限不变。[C8811][C8754][C8817][C8810]
第 136–211 行核实际授予访问、待删除、目录、非重解析、主体、六件物理身份与出生时刻、上级权限类别，根另核受保护单项访问表。原证固定后才可比对，正式入口还要与原保管人独立给出的祖先身份相符。首次比较不符则不进入接收。发生中断或末核不符不交付成功。[C8811][C8754][C20][C23][C8815]
第 228 行起的受托入口只在完整持柄段内调用一次原 held_q4.receive。[C8811][C7651]原口借同进程不可继承副柄，相对该柄受理。原父端等真实退出，验两退和限列结论，写原关账标记，再按同一祖先回核业务对象。内层撤副柄返回后外层再核全链，退出持柄段后才返回。失败留原证，不重发。[C8811][C7651][C7502][C36][C24][C21][C23][C8823]

## 2. 当次实证和未测边界 [C8813][C8817][C8818]
统筹可核 records/observe_d.txt 第 1–12 行。五级上级的共享参数均为 3，原根为 0。打开方式限已存对象。系统查询核到六柄均有穿越访问、均无删除权，已与上次记录比对，旧风险类别仍在。[C8817][C8811][C8761]
第 13–23 行核实副柄的同一性及撤回后仍持有全部原柄。第 24–31 行按取得、交接前、借柄、等退位置、关账位置、撤回后、释放前逐段核对。第 32–33 行记录六个目录柄和本进程主体查询柄登记七个、关闭七个。副柄由原借用函数另行关闭。[C8817][C7651][C8818]
真实观察只做无业务借还。等退和关账是空流程相应位置，未启动实际接收或模拟其业务成功。防替换依据是实际打开调用的共享参数、内核访问状态与同一对象核对。没有在真实目录请求删除权、试删或试改名。替换拒绝是内存反例，未测恶意同账户进程或句柄释放后的路径安全。[C8810][C8811][C8812][C8813][C8817][C8823]

## 3. 可接命令与独立事实 [C8819][C8601][C8191]
用 PORT_D.tsv 第 2–9 行。原认证宿主在装入时独立核 window30d.py，提供 __file__ 与 __a23_30d_host__，后者依序为统筹绑定、原岗绑定、实测运行时、LOCK_Q4.tsv 顺序八件原字节及独立固定的上次行政原证。原件由本岗留域。不给受理调用方传路径替换根或自选句柄的接口。[C8819][C8811][C7652][C7651][C36]
同进程单次入口为 `window30d.receive(*,decision,custody,submission,original_order,active_script,reader,request,image)`。仅 active_script 为核准的绝对路径字符串，其余为原字节。八项原位交接，未增第二套接收器。[C8819][C8811][C7651][C8823]
原监督器内部实参为 `[sys.executable,'-IB','-X','utf8','-c',boot(t['image'],len(img)),t['host'],'--script',t['script'],'--timeout','120']`。逐项与原表 actual_argv 和原程序语法树核符。只由原监督器在受托域调用，先记录消费才送镜像。旧共享写口继续停用，不以该参数表在外部直接执行。[C21][C8601][C8819][C8823][C7198]
**统筹临发提供**　实际恢复与本次独占时段、唯一未用及无在途、未撤销、有效时间，精确用途、版本及本笔固定决定。原独立实例只认首号，本轮未预占，未判当前余次。[C8191][C7198][C8187][C24][C36]
**原岗在受托进程提供**　当前原账户持件权、专属保管依据、受控祖先及唯一子名与本笔对应。真实主令牌、进程出生、实际运行时和装入原件在该次进程内核实。原证不能代替受托来源。两路独立绑定须同笔且有效期相容。[C8187][C24][C36][C8811][C8819]
**只在获准接收后形成**　真实退出与两流、原范围核退和关闭回核。仍只准原条件单第 8 行所列既有汇总，排除 base.T3，不放行下游。没有从行政原证推定本次业务结果。[C8191][C21][C22][C24][C36][C8819]

## 4. 验收计划与原证 [C7012][C8814]
PLAN_D.txt 先定性质、来源、正反例和脚本摘要。example_d.py 在内存逐级单改共享、删除权、穿越位、待删、对象号、出生时刻、重解析和打开方式，六级共 48 项均按预期拒绝。另核缺级、不同主体与权限类别、短包、状态与退出格式、中断和最后一刻变化。前台实退 0。[C8814][C8812][C8815][C8816][C8823]
仅在手例完成后运行一次 observe_d.py。前后摘要和原始结果见同名记录与前台记录。未建新根，不重跑旧验收，不触其他进程、真实凭据、业务号、受限输入或站点。原技能和文证工具按既有规则使用其固定依据。[C8813][C8817][C8818][C8820][C8823]

## 5. 前提文件与破坏性命令扫描 [C7012][C8821][C8822]
records/base_d.tsv 逐件列出 45 件前提、背景或工具及对应陈述和摘要。records/calls_d.json 记录本岗本单前 17 次 PowerShell 调用、前缀与实退，独占写正文由对应同摘要文件复原。无应有却缺失的本机验收件。临发与业务事实按第三节分开，没有服务器读数或网络调用。[C8820][C8821][C8823]
复用前次本岗扫描方式，新增 audit_d.py 与 records/audit_d.txt。核原程序版本顺序、原参数表达式及持柄段内的唯一原口。命令与三件新增程序的静态模式未命中破坏性操作、传输或列举，实际业务口仅作源码核对。扫描不覆盖操作系统内部或动态库。扫描实退 0。[C8764][C8822][C8823][C8824]
截止后工具补列为上述命令记录、底单、扫描程序及其运行和原证、外层记录、交接正文与相邻回执及原 commit_gate.py 和 handover_digest.py 核回。只处理本机文证，未再访问专属根。[C7012][C7013][C8820][C8821][C8822][C8823][C8824]

```claims
C20 | sha | T5\cl1328_wf_origin\custody_probe39\handles39.py | 83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a
C21 | sha | T5\cl1328_wf_origin\custody_pc41\supervisor41_final.py | 990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703
C22 | sha | T5\cl1328_wf_origin\custody_pc41\parent41_final.py | 57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070
C23 | sha | T5\cl1328_wf_origin\aux_parent_direct28\custody28.py | affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c
C24 | sha | T5\cl1328_wf_origin\aux_parent_direct28\direct28_final.py | 2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273
C36 | sha | T5\cl1328_wf_origin\aux_28i_parent\parent28i.py | f14e30a18b0b802b7444525a081350b41d3133963be2790d50daafd01d9757d3
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7198 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A23_PARENT_28I.md | fb7ba3bac196d94d2acd010229331db4dd71a3f8ff9b8b17236b5aecb3f12059
C7199 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A23_PARENT_28I.txt | a4d9d1bbd4bb45ad551c3801b2fe5fe0034bacaad8efc52642ea643bdc28ce8f
C7502 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\loader_q.py | e89276a9fb57a17f1ccb8914abb51626cf21e882a96ee3d7c0af747f37db5449
C7651 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\held_q4.py | a5056cdb467cb3419b58f86f7aba4bcfeab0c1b8f5e4ccb552a22e7d2cb2e8ff
C7652 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\LOCK_Q4.tsv | 29710eb886353bd6705510c754ae5574b9a17df570892dfbc5250f0c192f3e4f
C8187 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\HANDOFF_WF_Q7.md | 355c815d8a1b0cfe46887382d3454cb5f90a183c782a99b9dd35de9fddf93859
C8188 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\CLAIMS_HANDOFF_WF_Q7.txt | afa4e047024d85b7ab0caabbb53c057f3c78ab7f377c326525c5867706615c6b
C8191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228.md | 84b01d5b141ff3ddd7228d8bf1c467a9b4da8276bcb042d45f74134dfb8535e4
C8192 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228.txt | d512f438f9d4cade4bdfb6ae82aabdebc451bc40f28f6b506d1a99490ebf25b2
C8273 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\HANDOFF_WF_30B.md | 351f383f60f88324b39c9d4fe973a228fd48628113c3c98132c39152f4ad7ebb
C8274 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\CLAIMS_HANDOFF_WF_30B.txt | db477094d3c933b1502a2d2e9bb0cdf9cbfbae6b9f87efe0ee34c294a371e1cb
C8281 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_NEXT_29Q7.md | 9db761439fcf47f4a6c25e135e0c031294374426a0d6af38b0020c03a0c6ea41
C8282 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_NEXT_29Q7.txt | cccb9a09dfe81d22c6432de0bebb1e795ddc8662a443af06ab4a6743c76aa658
C8601 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\A23_FIXED_Q7.tsv | 9130a13e0743863566efef6970918d86bf342a2a5e7d5eeb3b98f69d99c118a9
C8700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ENGINEERING_PREP_30B.md | b15fe7c166ef0deacb9513308c6442f218681a38ea9e9da34a9e7138d551dbd8
C8701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ENGINEERING_PREP_30B.txt | 00350c1da232144a260c961a9df6ef024281d03f2a64844348daa44b3f1fae9e
C8754 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\anchor30b_r2.py | 254581b3b9235b51f2a4e45d1aeb57ab85f1ab06d6d972a29ce280f5cdfeb14d
C8761 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\records\outer_observe30b_r2.txt | 44eac2a777903debec166a6d4a262f10a45d003cb6e3a1388a042377b69e6bea
C8764 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\audit30.py | 7336a2de7a490b275b98a3625c29c6f487e6df22fb251483e2ae872212ff5e51
C8800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PARALLEL_PORTS_30D.md | 5ac34154d9ed0e189717122d6ef3ccf85102249b9043ca99eb94a915445249c4
C8801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PARALLEL_PORTS_30D.txt | 3e3ee0cb95342d1a697f16ec08b93f393599748aedeafe167ed17fb991cc99bd
C8810 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\SCOPE_D.txt | f7246de815286c20a4f366a13cd03615a4edd2ed648b55637922b4c57641248c
C8811 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\window30d.py | a77fe8d98ceaea20c263225ea8bbbc1ac6a022bd6ed1309a3aa5f7fb9e4c8ca1
C8812 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\example_d.py | 44244f8d6dcdea2be592a9d750968c1276b58696f9cb2c049a6b8e92914e6b9e
C8813 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\observe_d.py | eae08bb1afb0f69077edef5044b55f0ece382529c2aad8f9368c5b766fea6190
C8814 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\PLAN_D.txt | ce762a9b3c12515ad12f25dc011f2001e9a0ce0c5ed47e58279f5601123be901
C8815 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\records\example_d.txt | f06fc886ecbbe6bedd4b0730050857715530f248de4f72f04f42326a1af03a56
C8816 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\records\outer_example_d.txt | 6ca010568f6ad566e3899c121795aaf708815d2fc74fdbe32bf4d6d902e3a7b6
C8817 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\records\observe_d.txt | 04d96d4f7ea6dc5a678eb549367a8344ce0b925116581a4bc9e81a058b09ca0d
C8818 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\records\outer_observe_d.txt | 42aae34b050da50b486fd5376ddcd79659da15af23b2bd2c7ecdcdf3bd610c60
C8819 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\PORT_D.tsv | cd1250c0dfa010aec2155b8d360ab49c9471fac4fae20d342b97a7852eb0f55b
C8820 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\records\calls_d.json | 42b520c31c11f27bb40ca12803eb1f1ba40acb4a2358006e0903a0a38de23b04
C8821 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\records\base_d.tsv | 5a2d5124ba2bd393bf2808178474474f9f9b64ff1bd2797d497a500998ebbf63
C8822 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\audit_d.py | fe38d476063d9578f7caf623f75cb3b98a8b5ecdb4fecf16229a6d286909c4fd
C8823 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\records\audit_d.txt | 1a64e5944c17e85d8199bea01e55fe22b71d7f160d2fb96742f56453817a5207
C8824 | sha | T5\cl1328_wf_origin\aux_28i_parent\step_q\step_q4\step_q5\step_q7\step_30b\step_30d\records\outer_audit_d.txt | 7f5d787ea14796dbc28a45ed6008a61e25b0b2ff397c68ec25c1f15b7425f7a9
```
