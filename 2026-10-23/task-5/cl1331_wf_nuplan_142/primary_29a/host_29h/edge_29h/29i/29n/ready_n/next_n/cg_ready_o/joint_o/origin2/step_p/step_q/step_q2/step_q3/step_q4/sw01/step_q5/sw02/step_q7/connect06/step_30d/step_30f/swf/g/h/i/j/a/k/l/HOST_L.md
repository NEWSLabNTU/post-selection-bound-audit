# P09 开发首颗主机并发调度 30L [C9700][C9808][C9810]
Tier 1 - 原主机岗位的本机程序增量，权限、分工和科学口径不变 [C7012][C7014][C7015][C9700]。
Action: none
台北 2026-12-30 14:34。**补充分析，非登记终点。** [主机程序](schedule.py)和[接入说明](PORT_L.txt)供独立岗核对。原父进程派生前建立独立的本地接收口，派生后核同次身份，监督阻塞期间由同一父进程内的另一个线程处理两次联系。本机只验程序结构、内存格式与空数据并发，未启用服务或真实事件 [C9152][C9153][C9154][C9700][C9808][C9809][C9810][C9815][C9816]。

## 0　第零步与首错 [C9700][C9701][C9813]
派单与旁件的两项摘要、填时后记录与末行 PASS 相合。沿第七版双技能和第四版核对纪律。核对 40 件明列依据、其中 7 对正文回执。原批、受托分工、主机两客户端、独立审阅和原父进程调用顺序与本岗这一项未见矛盾。旧两客户端只发起连接，父进程原业务监听在子进程取得软件及限权前无法单独完成两次联系。只补这一处调度。未代作独立认证、受理或判断 [C6978][C6979][C7012][C7013][C7014][C7015][C8408][C8409][C8625][C8982][C8983][C9008][C9009][C9033][C9034][C9108][C9109][C9110][C9152][C9153][C9154][C9700][C9701][C9800][C9801][C9813][C9814][N01]。

编辑器在写入程序前因表达式中两处引号转义错误而报语法错。保留[原表达式](records/edit1.txt)、[首次输出](records/first.txt)、[字符原值](records/raw.txt)、[改后表达式](records/edit2.txt)和[差异](records/change.txt)。仅改格式串的引号后另版生成一次。首次未写入程序，未运行验收，未改预期 [C7012][C9802][C9803][C9804][C9805][C9806][C9807][C9812]。

## 1　原调用位置与分工 [C9006][C9110][C9808][C9810]
1. 仅供 CL812 在其原受托管理进程内按下式衔接。前三个字节对象依次为原管理程序、原接入程序和原首包客户端。原主文件、子程序、父端材料与独立岗实参均沿用。内部只转接控制对象，保留原观察者及两方互异检查，由原接入程序调用原管理程序一次。无新子进程目标，未改动原件 [C8755][C8821][C8822][C8967][C9006][C9029][C9110][C9111][C9112][C9302][C9304][C9305][C9609][C9808][C9810][C9815]。

```python
result = schedule.launch(manager_bytes, attachment=attachment_bytes,
    policy=policy_bytes, application=application, parent_material=parent_material,
    independent=independent, bind=bind, revoked=revoked)
```

2. 原控制方返回本次独占、当前有效和前项已结的 reserved 记录后，转接层核同值。先确认同次父角色和原管理根内的 launched 标记此前未占，再以原父号建立独立接收口并启动线程，随后才返回原父监督程序继续派生。原业务监听照旧独立使用。即使首包先排到，也须等原父进程以实际 member.pid 发布当次标记。读取只用父端原函数取该标记一次，核作用域、字节、身份和文件稳定性。两次联系均核同一内核对端及原子进程身份，每帧按原协议核凭据。保留原业务通道的后续 worker_pid 独立核对 [C8719][C8731][C8733][C8821][C8822][C8823][C9006][C9609][C9808][C9810][C9815]。
3. 首次身份核符后以 bind(pid=子号, ppid=父号) 取独立岗同一会话。方法为 exchange(contact, payload)，接收请求原字节，返回绑定该请求的应答原字节。首次联系编号 0 只取序号 0 的软件包及结束信号。第二次联系编号保持 1，序号从 1 递增，先查已装载、来源、单次输入，最后核 RETURN 和关闭。独立岗自行核身份和限权后才能受理第二次联系，逐项判定仍归独立岗。原离线拒绝保持，控制通道不转交描述符 [C9006][C9110][C9152][C9153][C9503][C9609][C9610][C9808][C9810]。
4. 共用撤回信号 revoked 由独立岗提供并监视。失联、超时、撤回或异常均阻断成功，收口和提交前核线程已结束。原父进程仍须独立核退出、回读、归档和终态。两路不得持同一把锁等待对方。调度线程无法强制打断外部阻塞回调或原父进程的阻塞等待，仍须原外层期限和失联监督。实际接入时要核父端有权观察并读这一笔原标记、同次身份和独立事件来源，回调要响应撤回。未核现场内核、实权、真实程序派生、全程收发或退出，本单未开这些入口 [C8733][C8823][C8967][C9006][C9152][C9700][C9808][C9810][N01]。

## 2　验收计划和实证 [C9802][C9809][C9815][C9816]
[原计划](records/plan.txt)、[核对脚本](check.py)及运行前摘要已留存。只复核用到的 8 份直接源码与本机增量，逐条观察值和预期见[原输出](records/check.txt)，[退出记录](records/check_rc.txt)为 0，程序和脚本前后摘要相同。原验收未重跑 [C9801][C9802][C9808][C9809][C9812][C9815][C9816]。
- 派生与提交顺序按原监督函数和原进程类核静态次序。原序通过，单改发布标记的内存副本被拒。另核主文件与子程序摘要、原管理入口唯一和无替换 [C8733][C8823][C8967][C9006][C9111][C9112][C9809][C9815]。
- 身份比对使用无业务含义的内存字段。相同元组通过，逐项改子号、用户号、组号、作用域或字节格式各被拒 [C8719][C9609][C9809][C9815]。
- 两次联系只核方法签名和内存帧分类。首包、第二次开头和结束识别符合原约定。错联系、错序号、错操作、重复首包、错颗号和应答错绑被拒 [C9110][C9152][C9609][C9610][C9809][C9815]。
- 空数据线程在主线程等待时独立推进并退出。重复启动、模拟失联后的完成、撤回后的完成和过期启动被拒。未建真实接收口，未作控制应答 [C9700][C9802][C9808][C9809][C9815][C9816]。

## 3　前提文件和破坏性命令扫描 [C9811][C9812][C9817][C9818][C9819]
附[底单](records/basisL.tsv)、[本会话命令](records/callsL.json)及[原样输出](records/audit.txt)。第零步至接入说明读回共 15 条本机命令、6 批新增，底单 68 行。未见破坏性或远端调用。检查脚本仅装载本机程序和原编解码定义，执行空线程与内存例。扫描单列的监听、读标记、收发和管理调用均为源码位置，本次未执行 [C9808][C9809][C9811][C9812][C9815][C9816][C9817][C9818][C9819]。
扫描不递归展开解释器、编辑器和工具内部。变量定义不表示读取。编辑器首错按第零节单列。尾段只新增扫描、底单、本文和文证门记录及相应摘要读回。门按原设计读取明列出处。无本次服务器命令、现场读数或应交未见的本机原件，未证条件见第 1 节 [C7012][C7943][C9700][C9803][C9804][C9805][C9806][C9807][C9811][C9812][C9817][C9818][C9819][N01]。

## 4　采用依据 [C7012][C9700]
SUPERSEDED-OK FLOW_30L.md 本单第 2 项主机部分与共同条款 [C9700]。
SUPERSEDED-OK CLAIMS_FLOW_30L.txt 与本次原单相邻的填时回执 [C9701]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本岗本次所用原件，依完整路径及摘要区分 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本岗本次所用原件，依完整路径及摘要区分 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本岗本次所用原件，依完整路径及摘要区分 [C7014]。
SUPERSEDED-OK owner_primary29h.json 本岗本次所用原件，依完整路径及摘要区分 [C7015]。
SUPERSEDED-OK ORIGINAL_DUTIES_30K.md 本岗本次所用原件，依完整路径及摘要区分 [C9033]。
SUPERSEDED-OK CLAIMS_ORIGINAL_DUTIES_30K.txt 本岗本次所用原件，依完整路径及摘要区分 [C9034]。
SUPERSEDED-OK HOST_K.md 本岗本次所用原件，依完整路径及摘要区分 [C9108]。
SUPERSEDED-OK CLAIMS_HOST_K.txt 本岗本次所用原件，依完整路径及摘要区分 [C9109]。
SUPERSEDED-OK PORT_K.txt 本岗本次所用原件，依完整路径及摘要区分 [C9110]。
SUPERSEDED-OK worker.py 原子程序逐字保留 [C9111]。
SUPERSEDED-OK cg06_main.py 原主文件逐字保留 [C9112]。
SUPERSEDED-OK pair30k.py 独立岗原离线方法签名及拒绝边界 [C9152]。
SUPERSEDED-OK K30.md 本岗本次所用原件，依完整路径及摘要区分 [C9153]。
SUPERSEDED-OK CLAIMS_K30.txt 本岗本次所用原件，依完整路径及摘要区分 [C9154]。
SUPERSEDED-OK P09_ATTACH_30J.md 本岗本次所用原件，依完整路径及摘要区分 [C8982]。
SUPERSEDED-OK CLAIMS_P09_ATTACH_30J.txt 本岗本次所用原件，依完整路径及摘要区分 [C8983]。
SUPERSEDED-OK owner_CG_real_29o.json 本岗本次所用原件，依完整路径及摘要区分 [C8625]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 本岗本次所用原件，依完整路径及摘要区分 [C8408]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt 本岗本次所用原件，依完整路径及摘要区分 [C8409]。
SUPERSEDED-OK attach30j.py 保留原管理调用和角色 [C9006]。
SUPERSEDED-OK A30.md 本岗本次所用原件，依完整路径及摘要区分 [C9008]。
SUPERSEDED-OK CLAIMS_A30.txt 本岗本次所用原件，依完整路径及摘要区分 [C9009]。
SUPERSEDED-OK edge.py 本岗本次所用原件，依完整路径及摘要区分 [C9029]。
SUPERSEDED-OK manager30i.py 本岗本次所用原件，依完整路径及摘要区分 [C8967]。
SUPERSEDED-OK PORT.txt 采用原独立接入目录下的接口说明 [C9302]。
SUPERSEDED-OK activation.py 本岗本次所用原件，依完整路径及摘要区分 [C9304]。
SUPERSEDED-OK entry_body.py 本岗本次所用原件，依完整路径及摘要区分 [C9305]。
SUPERSEDED-OK route06.py 本岗本次所用原件，依完整路径及摘要区分 [C8755]。
SUPERSEDED-OK gate_all.py 本岗本次所用原件，依完整路径及摘要区分 [C7943]。
SUPERSEDED-OK cg_supervisor_o.py 本岗本次所用原件，依完整路径及摘要区分 [C8719]。
SUPERSEDED-OK cl812_limits30h.py 本岗本次所用原件，依完整路径及摘要区分 [C8821]。
SUPERSEDED-OK host30h_l.py 本岗本次所用原件，依完整路径及摘要区分 [C8822]。
SUPERSEDED-OK parent30h_l.py 本岗本次所用原件，依完整路径及摘要区分 [C8823]。
SUPERSEDED-OK local29p.py 本岗本次所用原件，依完整路径及摘要区分 [C8731]。
SUPERSEDED-OK bounded_q.py 本岗本次所用原件，依完整路径及摘要区分 [C8733]。
SUPERSEDED-OK parent30k.py 本岗本次所用原件，依完整路径及摘要区分 [C9503]。
SUPERSEDED-OK policy.py 原编解码与首包客户端 [C9609]。
SUPERSEDED-OK events.py 原第二次联系客户端 [C9610]。
SUPERSEDED-OK refs.py 本岗本次所用原件，依完整路径及摘要区分 [C9800]。
SUPERSEDED-OK refs.json 本岗本次所用原件，依完整路径及摘要区分 [C9801]。
SUPERSEDED-OK plan.txt 本岗本次所用原件，依完整路径及摘要区分 [C9802]。
SUPERSEDED-OK edit1.txt 保留首错表达式 [C9803]。
SUPERSEDED-OK first.txt 保留编辑器首错 [C9804]。
SUPERSEDED-OK raw.txt 原字符与字符码 [C9805]。
SUPERSEDED-OK edit2.txt 仅改编辑器引号 [C9806]。
SUPERSEDED-OK change.txt 编辑器差异与说明 [C9807]。
SUPERSEDED-OK schedule.py 本单新增主机调度程序 [C9808]。
SUPERSEDED-OK check.py 本单仅核新增项的本机脚本 [C9809]。
SUPERSEDED-OK PORT_L.txt 本单交独立岗的实参和时序 [C9810]。
SUPERSEDED-OK scan.py 本岗本次所用原件，依完整路径及摘要区分 [C9811]。
SUPERSEDED-OK callsL.json 本岗本次所用原件，依完整路径及摘要区分 [C9812]。
SUPERSEDED-OK refs.txt 本岗本次所用原件，依完整路径及摘要区分 [C9813]。
SUPERSEDED-OK refs_rc.txt 本岗本次所用原件，依完整路径及摘要区分 [C9814]。
SUPERSEDED-OK check.txt 本单首次验收原文 [C9815]。
SUPERSEDED-OK check_rc.txt 本单同次退出与摘要 [C9816]。
SUPERSEDED-OK audit.txt 本单扫描原文 [C9817]。
SUPERSEDED-OK audit_rc.txt 本单同次扫描退出与摘要 [C9818]。
SUPERSEDED-OK basisL.tsv 本岗本次所用原件，依完整路径及摘要区分 [C9819]。

```claims
C9700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FLOW_30L.md | 4f68d808712822068083207e943212fd908748fa18666577cc453619020dac99
C9701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_FLOW_30L.txt | 551033bbd03dc977788f211898d04825860edbea4e8346c5f9c07fd00dd2ad47
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C9033 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORIGINAL_DUTIES_30K.md | ef6111a3e01847933ee6aee3a82b8ec74bf9f72c80c5eaf1ba5ceb73de3b9d68
C9034 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORIGINAL_DUTIES_30K.txt | e60a6faf920f8f12d3c8c3e1e236dc3347da83da9ba238fc8edd807cde71e48a
C9108 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\HOST_K.md | b1e851c19a00d4ab563ab7960846a38c4c987491cddf2c9dbbda114b9eb6650c
C9109 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\CLAIMS_HOST_K.txt | 8888c3d0ea0a0df9f225023c642cdb9cdfb4dbeb9faf9b9adceb68ae04bf8fdf
C9110 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\PORT_K.txt | 9bb8df7fbac4529faf69833d79085390088d060245b9716d3d9769f90cb1d318
C9111 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\worker.py | e1ec70ab0fc7b5f56bd3cbe9194b9c5fb00f4f8f40a683313e8c99592fa3bf34
C9112 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\cg06_main.py | d42961053ec7df5126279eeb670ec68cfe34f535214a4784f834909d9ffcf924
C9152 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\k\pair30k.py | e2c29720738810a85851a500c59e35b7c2a41217b2d6044ef5d4ef1a0f62e1e5
C9153 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\k\K30.md | 1974e389d977ed8c4fb19dd0fea218c44c33214f50e49d6dfc661e40ae8efb83
C9154 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\k\CLAIMS_K30.txt | 3394d729467845a82664909bd28f7aa0ca930b29107cfc6ca29028eb36ce666d
C8982 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_ATTACH_30J.md | 3164032fd3a14633d8c5cec22d68f1a6b771cf01a5b0cbed16328506e37ac499
C8983 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_ATTACH_30J.txt | 485a0308c85fb4e9e73b23847756602b4b0dbbd5c4c1b9a8a7d1fb67b6b8a272
C8625 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C8408 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C8409 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C9006 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\attach30j.py | fc638c1ab20309833d61969c351a1fdd223dbd7713466c6e61dfc45cc1130cff
C9008 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\A30.md | b9124a033d528808e2248247a85acbf5f657d54adbba3c7e66897df0033a58ad
C9009 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\CLAIMS_A30.txt | 16e2bd3869e79b5ebe15b774f8ef6d79b900a976b492f9a9b3c71012ccc73ede
C9029 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\edge.py | 4dcfc73761cc3118466b4ed240dd5b8ac307849e59dcd7b050a3b5115719bf24
C8967 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\manager30i.py | 9868201a2e12fc571a731b1e699fc13aaed56b8b9f0ee567c84fc20e94297960
C9302 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\PORT.txt | 9555bde3787c7c91427e925e0bc5301e2e4f150e25de7f695dd3080cff223e9a
C9304 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\activation.py | 375b58313039463586ce17b9d5bb7dc5d32edbed7844e1a6a3c4cba44aa2d131
C9305 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\entry_body.py | 3531a97259f83efbadff0b11aae2a46686d912c0d0086b789ce8a6b77c04038c
C8755 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\route06.py | 3903c4fbb5defb954898a18ae193d4129b8867dcb197c9498ce01f687506cff1
C7943 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C8719 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C8821 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\cl812_limits30h.py | cdb9efccbbfa5bee809f76470e4b25767daafc88ce53d0581b7e4d2edeaef5df
C8822 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\host30h_l.py | f4c221b80bc5eddd017c673183dcfea226b0bffd60ef27caa5cee843e93f2e28
C8823 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\parent30h_l.py | 7698bfdb5cddfc3e5250dd3994c5b8d5da27c4f6e6305254e49a1e23ebc2d1b4
C8731 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C8733 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\bounded_q.py | 12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3
C9503 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\h\limits\i\attach\parent30k.py | abfee44f49c6e426c97045c3430e549cb104cb30d0e3da93c8faef99f9f35666
C9609 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\policy.py | ae3f3b70f9c7c3e7dd23566eeddc1497a2aaa8bd1dbdcfd0b3dc95c37c4eeee8
C9610 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\events.py | 3b2d0de94f107cf3e752c9b180b6682ede90cd7b5e1c9837939700f48bd2470e
C9800 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\refs.py | 8596468d3feb0fc92d55057fbf3500a6d63cc15f234b0899cb3302b98f618e4d
C9801 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\refs.json | e38c29469bbfca351b8cb08bd26b0843b62f6dcc8459f818cf00444cad72c724
C9802 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\plan.txt | 3df1d63f621f35b410d131f9f9178177cf7c02c74a428f4db68bfeceaf927a1b
C9803 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\edit1.txt | d441b843043a59338c5c04f882113a7ac69b8ad19b6041549d80eab3c65d9d3b
C9804 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\first.txt | 197b97684b323bdb688e46dbd725976fee5ad9c366ff4ad3af1772605fd1efbd
C9805 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\raw.txt | 94071497998e74734ac5ac08dc39d337f8fc66cc609c7050a9e4f7f8c0c47f4c
C9806 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\edit2.txt | b15363ed87e02ce958d3a49dc27f9c568c0f8e0d52bf6fc3111960132210db59
C9807 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\change.txt | cf1a29d873def6c4629e11c684d2a702ca7d67ca2f9b756ee056467249da81dd
C9808 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\schedule.py | 3e5f78bfe249833f4f77d67676fe577e746d297251e7c8123b837a26568f25e0
C9809 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\check.py | e97c7487782ebba37c20c8fb5d0aca193a38caf0811d0abecd72516337879c15
C9810 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\PORT_L.txt | 0964b979b304459dbe577e5e1dac33b27cdde31a730baeadba4562be91a46666
C9811 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\scan.py | 7b49f64791f17dee5a2e45a887dbe81f3593cfb2ec7493631fb6e4ff3e155d07
C9812 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\callsL.json | 3ff59d7d8cfa0556c06e6eaa1add7ae75f3ffcef764b644ebe9d3e9c2c91e9af
C9813 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\refs.txt | 338a2ecad6fa8758534d3d44a254456eba3eec6954288f14e391655933d0d4df
C9814 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\refs_rc.txt | 228055e3020146dffb06c3bbf29c4d456556d37bd005f72a2ac75e781166be19
C9815 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\check.txt | 284382e972b497060a308b18b321f7b0315053d1af26727fcb631e2ab50d9ad0
C9816 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\check_rc.txt | 609548a8baddc3f75d4884df2e7f03440a286fdf4586e529278bffa10e12fc0b
C9817 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\audit.txt | b9f3b7a65e6a0aa875f52d917dd8b508fea7a44125cb77d1cdd6059381b42c33
C9818 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\audit_rc.txt | 38f98cacfc4cf82fd4f68adb501b9870b52cd706ac5ea674fb98f1080d139316
C9819 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\i\j\a\k\l\records\basisL.tsv | b2618bb7d887040302708b3013ebca012e7ee2c20d53e0f45fd6bce1a326c972
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗对验证边界、工程接法与未证现场条件的判断。
```
