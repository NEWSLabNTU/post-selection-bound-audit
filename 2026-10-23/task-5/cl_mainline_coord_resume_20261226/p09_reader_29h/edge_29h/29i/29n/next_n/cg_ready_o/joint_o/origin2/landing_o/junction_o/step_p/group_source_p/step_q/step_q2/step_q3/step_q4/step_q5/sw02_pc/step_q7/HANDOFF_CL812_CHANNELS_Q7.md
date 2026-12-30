# 29Q7 独立监督的受托接点与最小缺项 [C3101][C3112]
Tier 1 - 只核本机原件。沿第七版 research-core、research-analysis 与纪律 v4 [C3103][C3104]。
Action: none

## 0 第零步和结论 [C3101][C3102]
原单及相邻回执摘要、所记原文摘要、末行 PASS 均符。本岗未见理由与原证矛盾。只接第二项。原范围仍为开发 CG(F0) 逐颗办理，留出等待，评分另批。已装的两个软件目录和本岗任命不能证明运行主体。原岗及独立回执一致，监督目录设备、文件号、属主是 [2065,36447904,1000090] [C3101][C3102][C3105][C3106][C3107][C3108][C3109][C3110][C3111][C3112][C3113][C3114][C3115]。

**第一处缺件在原域受信启动器。** 已准材料没有提供可调用的服务提供方来认证进程出生、独立交付每进程的身份表和真实三端连接。link_q5.py 第 85 至 126 行消费这些输入，开头明确不取得凭据。软件原件可接至该处，未建立真实连接。无授权依据认定现场另有或没有等效主体 [C3112][C3122][C3123][C3131][C3132]。

给原管理员的最小请求为「请指明 241 原域获准的独立监督启动入口与责任人，确认谁能在父子进程各自启动时独立交付控制、观察、保管三端的身份绑定和专用连接，并确认保管方具有写端不能恢复的同件撤读及独立归档权。」无需提供密钥、预造 PID 或提前出具退出结果 [C3122][C3123][C3131][C3132]。

## 1 已有调用与缺失的外部提供方 [C3116][C3119][C3131]
- **原软件所有者、环境与来源见证方。** 取当前两树已认证字节、首装原帧、批准与实测位置、独立清单及四独有件。host_q2.activate 第 279 至 312 行接受分离的角色身份，原件由受信方交付，运行角色无需直接打开软件树。按角色分别核 attest_loaded 和 attest_origins，保留 live_q2、cl812_live_q2 两个不同装入身份。装好两树不等于部署 link_q5 或受信加载器 [C3112][C3116][C3117][C3118][C3131][C3132]。
- **原域服务管理方与监督启动器。** 父子各在新解释器独立调用一次 link_q5.connect，process 为 (operator_uid, supervisor_uid, credential_pins, sockets)。后两项按 control、vault、observer 对应，每个身份值为 (pid,uid,gid)。外部服务按当次进程出生、映像、角色、阶段和范围认证双方。由 peer.channels 生成同一模块图的 custody2.Channels，核监督实际及有效 UID、不可继承且具有有限正超时的 Linux AF_UNIX SOCK_SEQPACKET 和 SO_PEERCRED。不能由端点自报预期值。holder 与 source 的 process 均为 None [C3119][C3122][C3123][C3131][C3132]。
- **监督父子。** 取 connect 返回的 h、peer、channels、child_fields。父端只进 peer.parent 一次。父端通过 accepted 确认原批，核三份绑定与前序，按单颗占用后派生唯一工作者。子端受信装载钩子须在恢复目标前完成装载和别名绑定，独立取得自己的通道。随后由可导入的 loader(seed) 调 child_fields 交给原 _boot。凭据、套接字及快照不作派生参数。子进程限当前一颗，源端经原证只交一次 [C3118][C3119][C3126][C3128][C3130][C3131][C3134][C3135]。
- **控制方和观察方。** 两方先各交 source_history，核同批原历史及三票，在父子各自做 isolation。父端不得持有快照，子端只准本颗。观察方先核 projection，控制方原账原子 reserve。观察方在交付前核 one_transfer。控制方逐阶段核 fit、open、fetch、audit、put、seal、close 和 commit。双方须从各自受保护事件按 entry 独立重建 account。原协议 CG_DEV_ONLY_2 绑定 scope、nonce、调用 PID 和请求字节摘要。持久化与失联拒绝重授须由服务端负责，客户端的字段检查不能生成事件 [C3122][C3123][C3133][C3134][C3135]。
- **保管方。** 批准 one_write_readback 后，原工作者按 joint_o 第 88 至 107 行排他写入并整件读回。原保管服务须先阻断写端和操作者、确认句柄关闭、独立核同件身份，才可按 peer.vault 的 withdraw_first 接 linux_q.withdraw。local29p 第 198 至 242 行执行同卷不覆盖移交及同步，不能关闭他方既有句柄或证明不可再授。失联也要保持拒读。观察方随后以独立事件核 check_withdrawal 和实际退出，无须再开原件 [C3119][C3122][C3123][C3126][C3127][C3129]。
- **终收。** 父端实等退出并核封存回执，控制和观察对账后，保管方以 archive_once 独立持久化匹配的行政字节并核回，观察方核 check_archive，控制方再 commit，父端核 closed 及 finish。首锁、真退、独立对账和归档随实际事件出具，未闭合不能接下一颗 [C3119][C3122][C3126][C3127][C3128][C3129][C3133]。

## 2 权限边界与可替代性 [C3120][C3121]
现版 custody2 第 27 至 57 行要求操作、监督、控制、保管、观察五个不同正 UID，三对端 PID 各异。五 UID 是此版实现选择。原材料既未证实这组身份，也未给可替代的独立服务及强制隔离原证。同一操作者多开进程、目录属主或自行声明身份都不足以接入。等效方案需来自原有获准主体并独立核准适配，保留既有守卫 [C3110][C3112][C3120][C3121][C3122][C3123]。
241 访问管理员须确认现有受保护路径的有效通行边界。原 0700 父目录下，仅凭普通属主权限不能证明分离角色可达。监督端须能核 admin 与 private 根身份，读写受控行政标志，工作者只在租约内写读本件。保管端在现有实现也会调用 _plan 核两根，且须能对私件所在目录与同卷保管目录执行排他移交和目录同步，并独占归档。根设备及文件号核对不提供这些权限。操作者不得改写监督、观察或保管证据。本件不申请放宽目录模式或改变用户 [C3117][C3123][C3126][C3127][C3129][C3132][C3133]。

## 3 前提、原输出与扫描 [C3136][C3137][C3138][C3139]
仅作静态原证核对。PLAN7.txt 与 audit7.py 先定后跑，核 35 件和其中八对相邻回执，索引原函数行号与参数，退出 0。原输出 records/audit7.txt，前提与 Codex 归一命令 records/inputs7.txt。扫描九组及审计程序直接调用，未展开解释器和文稿门内部。文稿门按设计读取显式绑定。未添加运行程序、重做样例或安装，未接站、开研究输入、取真实凭据、签发或改权 [C3124][C3125][C3136][C3137][C3138][C3139]。

```claims
C3101 | sha | cl_mainline_coord_resume_20261226/takeover/P09_ENGINEERING_29Q7.md | d7ead3dae4308415cd5a2a042ce7d5f64dbbfad7efb61ba059cbad63527c6fbc
C3102 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_ENGINEERING_29Q7.txt | 6b4802e2aedcab0fcff6f26c11917f84060ebccbd66b7343f9ce4d9f41d0a646
C3103 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3104 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3105 | sha | cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C3106 | sha | cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C3107 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C3108 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/HANDOFF_SW01.md | ba6aea5b50ad4e725fd14f463e5fbb363ccc0c19f06f5f700e5aab43a9a49d1b
C3109 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/CLAIMS_HANDOFF_SW01.txt | dcd75fbffbbab0ef17054be4aeff8cfb455f7e0511e9afc40674e644d13a2da7
C3110 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/HANDOFF_SW02.md | 7c788a306aa1608c460e3a2634feca07019085caa9ba92ef75e7394db72bffce
C3111 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/CLAIMS_HANDOFF_SW02.txt | 6b3a5764155b7f2b216adc08fd490fa9f843bced6571d69cc03a8f94a9f01522
C3112 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/HANDOFF_P09_LINK_29Q5.md | 2ba7e8f51a08fd078f677b4a1299e1f54f5cde826ac1c3fd97352d06905beec6
C3113 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/CLAIMS_HANDOFF_P09_LINK_29Q5.txt | f59b0366d3c7a1e18131981b6081ad374f2130f0bf6b4e30d2942b76e30af2b3
C3114 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/HANDOFF_CL812_PC_12868.md | fbaedea88ff96fa2f2cd747acbc0e1f5723ccf3e5de444e2dc06e3f166ff9843
C3115 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/CLAIMS_HANDOFF_CL812_PC_12868.txt | c8ec3d87c67e128dc48ccc8f8d3074db8b95872deb5af2c47358834b67cc9bf0
C3116 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/PORT_HOST_Q3.txt | dc213393ad1c680ddebfecedfba3343befcf550cc55e7b5b791c1dfc108a8828
C3117 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C3118 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/routes_q3.py | de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec
C3119 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C3120 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C3121 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C3122 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C3123 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/INSTALL_READY2.txt | cf91276404edec5d41f250761d0bed3c1319bb1602fceb362ac3041603c66316
C3124 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/HANDOFF_LIVE_CL812_29Q.md | 38e32b3a6031b9cd3a58e3f43c6947e0ddc07584bee20665b1a0921d5617c29b
C3125 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/CLAIMS_HANDOFF_LIVE_CL812_29Q.txt | 7f1e12420b103de9a8e3d1e916be6a90c845ff36a78e4da42042670d51498301
C3126 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/linux_q.py | 462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa
C3127 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C3128 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/bounded_q.py | 12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3
C3129 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C3130 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C3131 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/link_q5.py | 4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a
C3132 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/PORT_LINK_Q5.txt | 4b69c987a88afc370c2f09f93d9540ba862f9e1ed6e30cf8e8c5f207cf8e5814
C3133 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C3134 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/junction_o.py | 4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b
C3135 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/order2.py | 9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b
C3136 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/audit7.py | 562fecfd700d455dcb14ac23e3ee72b5426e244476ea44466f2b14bd56839419
C3137 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/PLAN7.txt | 5bec32c168df576c38a976f0982c59bd95b23de1df7cccb0028449441c8edfea
C3138 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/records/inputs7.txt | aca46124e48105a6c494b60d2bca4830ffd4c578b93d216f25467195a9505c26
C3139 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/records/audit7.txt | a01b69ce2c9e43f7272d51b9592861e626925b956a5a01d0a7d6cec835432856
```
