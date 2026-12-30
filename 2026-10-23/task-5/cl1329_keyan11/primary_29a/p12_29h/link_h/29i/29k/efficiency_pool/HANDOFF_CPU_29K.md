# P12　29K 双进程配对与正交核回交接 [C3600][C3601]

Tier 1 - 本机人工数据上的等值与成本核对。误用小样本速度会影响调度。未接站、占卡、开实物或更改在途程序 [C3600][C3615][C3625]。
Action: none

**结论**　两组人工例的全数抽次与上轮串行逐项相符。含端点例双进程更慢，空支持例略快。两例不足以证明稳定加速，保留串行原件和现行安排。可审的是本目录的独立实现及证据 [C3605][C3612][C3613][C3621][C3622]。

## P1　第零步与验收范围 [C3600][C3601][C3607][C3608]

先在前项 efficiency_join 新增第零步程序和[记录](../efficiency_join/records/zero_cpu_k.txt)，检查派单相邻文证存在、末行、填后摘要及实件摘要。两份既有交接和相邻文证也相符。正交候选尚未实接本岗联调，上轮宽块只走求逆路径，未发现与续办理由相反的原证。按第 07 版和 v4 接续。读取派单后只在新目录 efficiency_pool 组装和验收 [C3202][C3519][C3603][C3604][C3605][C3606][C3608][C3625]。

[验收计划](PLAN_CPU_29K.md)、[计划回执](CLAIMS_PLAN_CPU_29K.txt) 和[文证记录](records/gate_plan_cpu.txt) 先于运行。三项一次执行，均限五十八秒、采样树 RSS 五百一十二 MiB。数值库单线程环境在新解释器启动前设定，子进程亦核环境。未独立测库内线程活动。各程序及原输出路径和摘要见末表 [C3613][C3614][C3615][C3616][C3617][C3618][C3619][C3620][C3621][C3622]。

## P2　程序接点与本进程回核 [C3602][C3609][C3610][C3611][C3612][C3613]

1. 入口为 [paired_pool.py](paired_pool.py) 的 paired(cell, rows, ids, meter=字典)。按 [verify_cpu.py](verify_cpu.py) 中 initialize 的目录优先级在新解释器装载本目录 plane_29d.py、pool_parts.py、paired_pool.py。复用联调目录原 reduce_29g.py、原块定义、轴规则、精确工具和固定上端。入口须由主进程保护调用，布局只属一次调用。Windows 用 spawn 方式启动两个工作进程。出具的副本限人工例，最多三十二个轴位置和十二块，未改正式导入绑定 [C3233][C3248][C3286][C3573][C3579][C3611][C3612][C3613][C3614]。
2. [组装差分](records/build_pool.txt) 核到两版的块定义和数值求解候选相符。正交计算需要 Gram，故同一不可变问题的一次 execute 复用矩阵和下界。初始、重启及 W 起点沿原次序。每个非空任务在同一工作进程执行两步，再由 consume 从原次数重建两题，accept 从原列重建缩放列及证书，独立核可行解和下端。回件仅有任务键、Part 和路径标记。证书、方向和工作证据不进入跨进程通道或文件 [C3578][C3579][C3602][C3609][C3610][C3611][C3613][C3620]。
3. [三窗手例](records/cpu_proof.txt) 用二、一、零次数。零初值、重启及两次 W 提交共四份正交证明，各九十帧。逐帧还原方向、核单位界和零次数遮罩，重算原列内积、加权修正及下端，十三字段逐项与串行相符。两步实际优选的可行权重、重启状态和独立接受也相符。单改修正量、方向或复用次数均被识别。未把本次结果用于重判先前超限 [C3578][C3579][C3605][C3614][C3620]。

## P3　逐抽核对与用时 [C3580][C3612][C3613][C3614][C3621][C3622]

一个调用只服务一个格和世界，每次重新建立工作进程及回件字典。布局内以块序号和完整局部次数元组为键，块号含颗号和分组的对应关系。先收齐四块点权重，再分派剩余不同键，每人最多一件在途。按原抽号及块序重新取值，保留重复抽、空块点权重、统计和同值次序。接收端逐项核键、质量、重复与完整覆盖。独立枚举的不同键数与实际任务数一致 [C3233][C3580][C3612][C3613][C3614][C3621][C3622]。

|人工例|串行纳秒|双进程纳秒|全例纳秒|采样树峰值字节|不同任务 / 块请求|原件 [C3615]|
|---|---:|---:|---:|---:|---:|---|
|正交手例及异常|未分计|未启动|1016000000|32907264|不适用|[手例](records/cpu_proof.txt) [C3620]|
|两窗可定义|1504192500|1692599800|5922000000|93626368|12 / 8004|[完整端点](records/cpu_defined.txt) [C3621]|
|另加不可用位置|1665558500|1610068700|4656000000|93663232|28 / 8004|[空支持](records/cpu_empty.txt) [C3622]|

每组使用同一份新人工行和只读原抽号，先测双进程，待工作进程实退，再测上次联调串行。双进程耗时含创建、传输、回核、退出、还原及所需端点。全例还含解释器启动、串行和逐项比对。采样树为验收解释器加其子进程，外层计量器不计，采样后休眠十毫秒。采样可漏瞬时尖峰，RSS 求和可重复计共享页。两例分别采样二百一十六和一百九十六次。两人回件分别为四与八、十二与十六，均退出零。两组比较同时改变了正交内核和调度，不能分离并行本身的收益 [C3614][C3615][C3620][C3621][C3622]。

每例三颗共四块。两例各核全部两千抽的点权重、逐块返回、左端次序及统计，串行对照一致。可定义例七项端点全部一致，含最低六十抽原序、固定权重候选六十一个和正数计数。另一例按轴号直数七十四次空支持，双方均不出端点。工作进程异常用本机替身通道注入一次负计数，接收方识别失败。另核重件、漏件、错误块号、次数置换、错误质量、改变一个上端和删一抽均可识别。未实杀工作进程，未测试现场整格、全宽异构块、进程崩溃后的恢复或跨平台表现 [C3613][C3614][C3620][C3621][C3622]。

## P4　前提与命令扫描 [C3479][C3623][C3624][C3625][C3626]

[本会话本轮采集](records/session_cpu.json)、[逐项底单](records/premises_cpu.tsv) 和[破坏性命令扫描原件](records/audit_cpu.txt) 随交。截点内二十八条命令和七次新增，未命中远端或破坏性命令。扫描不含解释器、子进程内部和截点后动作。手补为组装器的两份派生件、三个隔离验收进程、两组各两个本机工作进程、采集器后摘要、采集记录、扫描及底单、计划与交接文证工具、交接稿及回执。限额清理只针对本次派生子进程，三组均未触发预算上限。没有应到未到的具名输入，没有站端命令、SSH 行段或现场读数 [C3295][C3296][C3609][C3610][C3613][C3615][C3616][C3620][C3621][C3622][C3623][C3624][C3625][C3626]。

SUPERSEDED-OK plane_29d.py 上轮联调为串行原件，正交候选是输入，本目录另版接入同块复用。三件分目录绑定，互不替代 [C3578][C3602][C3611]。

```claims
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3233 | sha | T5\cl1329_keyan11\primary_29a\block_29g\blocks_29g.py | f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4
C3248 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C3286 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
C3295 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C3296 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C3519 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3573 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_exact_band_k\band_k.py | b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659
C3578 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\plane_29d.py | 686508b0dd134109879aadfaa65a8340c3c07321d6c885f622d3f36855464bd2
C3579 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\reduce_29g.py | b283eaf49b70d0a3200b73e97508e983181b5f8fad5af0b8c96e55ab1beea85f
C3580 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\paired_h.py | eadb285d49669a17c8a59525f114bc458cab9937674955bfce19b7a2f34423e2
C3600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_CPU_PLAN_29K.md | e8f50769d2b4f58bc16b031744bf06cb81ddfdd509961aa2f3edfeb50b8dcad8
C3601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_CPU_PLAN_29K.txt | 5651a9afc4cceac10e68cb2e8c9c0a55cf4771abaf111261297f71ed891d1f43
C3602 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_projection_k\plane_29d.py | a8791fe865c4a3e27586d922af867e190723dbda6f94809a855957a72baf4c24
C3603 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_projection_k\HANDOFF_P12_PROJECTION_PC.md | b99c09fe25ac955f831fdf9f1d80b8921e74bd6d18520dee071dd70ff57478b7
C3604 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_projection_k\CLAIMS_HANDOFF_P12_PROJECTION_PC.txt | 153f5e628cabf16bfb1d659d799f9660524c5692d2d45e0f683d1687ad01de5c
C3605 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\HANDOFF_JOIN_29K.md | 608376765ba165d097819e1a2f77039141b39a97b52ae65b0ba82dce69756710
C3606 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\CLAIMS_HANDOFF_JOIN_29K.txt | 058180febe7525ae1d716c95bb6f41d837d2d61764b801670d256169bb59f0c6
C3607 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\zero_cpu_k.py | 63d2800c961ea60b1fa4c0c6ec22406be657179a4bc3db946ab11064fc2a3e3a
C3608 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_join\records\zero_cpu_k.txt | ceb91eae69b962786296c66cc13357ee776fb67403d7c672fda6b51eee2988aa
C3609 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\build_pool.py | 35945ef055ec359c92c5397374e5cc5eca9f989ae4d780e84a0abeb9ac7460de
C3610 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\records\build_pool.txt | 08506d83fe1684e7d7a9e0b1c7e06ef51cdf0616b3567f572bf4623caed04d5a
C3611 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\plane_29d.py | 76d30b76a7593dbb38bc03bac84b554d1e018d870929d15250cad2ccfc352555
C3612 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\paired_pool.py | bb97fbd8f32572d2bc785a7bc6027c6ce909dba6cc8e911c00e06c3a01523dd1
C3613 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\pool_parts.py | f684b3a5b383d44fd2d9b5baa319b4e7adc4232f4d13b2f46ca0ced004f701e2
C3614 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\verify_cpu.py | 81cc73f75b694c3ae9838be8600afc09a7cb8825b87ccfaf722850f920fb7a0f
C3615 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\cap_cpu.py | 9112adfe1349e4879f3fda6da52d8298b696ed66374f3739dd2586024bb53c64
C3616 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\gate_cpu.py | 2fe436de7dfc992158ec960021830ce28fcb53cc73cc80a092533d5ec27c5382
C3617 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\PLAN_CPU_29K.md | 6c9c052c733fe79e395f37be5e9cd8690b3a15236fac5ec91400a40b916e7915
C3618 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\CLAIMS_PLAN_CPU_29K.txt | 49a50a84576faf0b09441381bb5a988338d197b8d8895d5d0eb471d59a4c56be
C3619 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\records\gate_plan_cpu.txt | 354c9c84f55a57a84ceabf09fdb0f2ff76cf63d6a9eca0407a1d147752cf585e
C3620 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\records\cpu_proof.txt | 28fc9bd41f1006401c9abff8277ec47710d67adadfe7e077c8535c57142d1536
C3621 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\records\cpu_defined.txt | fbd3feed638bcf432195d47a8af9fb27ba7be9c6fe0d2f87c1ec1cbaaf2f56b1
C3622 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\records\cpu_empty.txt | 46e559f61976f23f304d993efeaf59203cc0a32a56ad029f9799fd0876be3953
C3623 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\records\session_cpu.json | b175c00366a0caffcb303bef864e4d4d2adbd09c49905717584b9f061c307d5b
C3624 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\audit_cpu.py | 9ab5c160deeb80b1616011857458da08d5e485287637ea51ef9ec5beb2732df3
C3625 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\records\audit_cpu.txt | 0b3d978d16b5f42c1a9169ceaf7e363af2b93287a223228954164bc0673fe6b9
C3626 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\efficiency_pool\records\premises_cpu.tsv | 5bb1df4f6304e617e4c852d549575dc0f28b46926d6a252d30c1d3dd52de42f3
```
