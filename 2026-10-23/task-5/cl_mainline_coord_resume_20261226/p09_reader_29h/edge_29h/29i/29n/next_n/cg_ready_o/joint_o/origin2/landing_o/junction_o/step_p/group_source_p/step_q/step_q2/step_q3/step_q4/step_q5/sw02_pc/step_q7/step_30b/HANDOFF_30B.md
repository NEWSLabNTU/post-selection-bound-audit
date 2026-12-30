# P09 开发 CG 独立监督三端程序 30B [C3201][C3226]
Tier 1 - 本机程序增量，现场身份和运行另核。沿第七版 research-core、research-analysis 与纪律 v4 [C3203][C3204]。
Action: none

## 0 第零步及交付边界 [C3201][C3202]
原单摘要、相邻回执摘要、回执所记填时摘要及末行 PASS 核符。核共同依据、第二项六件及原批，未见与本岗分工矛盾的原证。只交独立侧增量。首证与原程序不改，旧时窗不续用。原主机装载另归程序岗，独立服务没有取得现场身份或运行权，留出仍等开发 CG(F0) [C3201][C3202][C3205][C3206][C3207][C3208][C3209][C3210][C3211][C3212][C3213][C3214][C3227][C3231]。

## 1 可接入的三个受托进程 [C3226][C3235]
services30b.py 共 17983 字节，SHA-256 aa858a4fe41ef40a1b55c7a5626a749a547b819b8a76085661993b224e4b6995。同件分别交三位原服务管理方，由各自受信宿主在独立的新进程装入已核字节，各只选 control(site)、observer(site)、vault(site) 之一。也可在已认证进程内用初始全局 trusted_activation 进入主程序。普通命令行无身份来源。PORT30B.txt 给出逐项传参、时序、读写边界及外部原证。无安装或站端命令 [C3226][C3235]。

- **接线。** 原 mount06 的父子入口继续走 link_q5.connect。客户端各取自己的 process 四元组。服务端按原模块图和各端实际身份核本进程，再取对端既有连接。父端先接，待原子占用并真实派生后才取子端。每个进程单颗独占，不在操作方进程内合并三个角色。服务方须由自身可信引导装入原库，不冒充原宿主四角色。现版沿用 check_roles 的不同 UID 核对，未增加账户数条件 [C3209][C3211][C3215][C3216][C3221][C3222][C3226][C3235]。
- **控制。** 按原 _Link 与 order2 顺序处理两端隔离、原历史、投影凭据、执行占用和各阶段请求。逐次核取窗序号，核实退与首锁，从控制方自己的事件重建账目，归档匹配后才向原控制账提交。原执行占用和文件持有方的授权仍各自办理 [C3216][C3217][C3220][C3223][C3224][C3225][C3226]。
- **观察。** 核原历史、父子隔离、投影、唯一移交、撤读及真退。取本方独立事件重建账目，按归档事件核持久不可改。两方都不从调用者的预期账复制结果 [C3216][C3217][C3225][C3226][C3235]。
- **保管。** 受托租约只容许原 joint_o 一次写入及整件读回。新程序核独立事件中的一次创建、一次读回、五项同件身份、写读摘要和句柄关闭，先经原域阻断再授，再调 cl812_live_q2.vault 走原同卷移交，核实真实撤读后才回复。退出和两账齐后走原核账及行政字节归档回读。保管方不重开私件 [C3215][C3216][C3218][C3219][C3220][C3226][C3235]。
- **失联。** 限时顺序收包，核内核对端、角色、规范字节、范围、随机数和阶段。每端每颗在独立受保护日志根排他新建一个 .once 文件，按条同步和核回，发布原域证据后才能发答。空包、重复、越序、超时或未确认均不能继续。异常关闭本次连接并走原域 hold。已发最后答复仍须等原监督确认闭合。进程被强制终止时，回调不能保证执行，必须由原域外部监护持续拒读并保留未决占用 [C3216][C3217][C3226][C3235]。

**尚缺的现场供给。** 访问管理员和原启动方须提供三处真实身份、出生和映像证明、已认证连接、独占日志根、持续监护及有效时限。原控制与观察方须独立供原占用、原账、实时撤回及事件读取发布。原保管方须供一次租约、写端排除、同卷受保护根、防再授、移交及不可改归档见证。site 是这些受信能力的注入约定，未得到已有服务实际提供这些方法的证明。软件属主、程序自身的事件摘要和本机检查均不能代替原权源 [C3209][C3211][C3217][C3222][C3226][C3235]。

## 2 验收、原输出与底单 [C3227][C3228][C3229]
PLAN30B.txt 4cc86d3ea10306236f0cd783f4f3720680302c831e013c29f92d6484d37c1461，check30b.py 834022a9cbd4d0a81faa576973622bbda24cb9799f60f86c5e13a9bcf4c8b4a6。新增首轮本机核验退出 0，错误流空。十九组正例接受、各改一项的十九个反例均按预期拒绝。核三端顺序、报文和失联判定、取窗序号、读回与撤权字段、退出判定、本机普通字节追加及回读。其中末三组只核源码调用次序。未运行三端、未生成服务身份或实票、未调用实际 Linux 通道、撤权或归档。未复跑旧样例、未接站、开研究件、读标签、拟合或评分 [C3226][C3227][C3228][C3229][C3231][C3232][C3233][C3234]。
records/inputs.txt 为本段 Codex 归一命令和前提底单，原输出 records/check30b.txt、err.txt、exit.txt 和 append.bin。扫描七组以及新增程序和检查程序的直接调用，未展开解释器、外部回调和动态加载的内部操作。检查只加载已核本机新增库，未调用部署入口。后续真实保管移交沿原不覆盖移动，未在本次执行。文证门按设计读取显式绑定。未新增任何站端命令 [C3219][C3226][C3228][C3230][C3231][C3232][C3233][C3234]。

```claims
C3201 | sha | cl_mainline_coord_resume_20261226/takeover/ENGINEERING_PREP_30B.md | b15fe7c166ef0deacb9513308c6442f218681a38ea9e9da34a9e7138d551dbd8
C3202 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_ENGINEERING_PREP_30B.txt | 00350c1da232144a260c961a9df6ef024281d03f2a64844348daa44b3f1fae9e
C3203 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3204 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3205 | sha | cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C3206 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C3207 | sha | cl_mainline_coord_resume_20261226/takeover/P09_ENGINEERING_29Q7.md | d7ead3dae4308415cd5a2a042ce7d5f64dbbfad7efb61ba059cbad63527c6fbc
C3208 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_ENGINEERING_29Q7.txt | 6b4802e2aedcab0fcff6f26c11917f84060ebccbd66b7343f9ce4d9f41d0a646
C3209 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/HANDOFF_P09_CONNECT06.md | b647f203baabb55dd842fdd1b4598f6ac4cc9e49d69041ebaeb0c518fbaa9ee3
C3210 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/CLAIMS_HANDOFF_P09_CONNECT06.txt | 084306f495ad0c2443d9e06c45131398b2232aa01158383720eb4e69b962b256
C3211 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/HANDOFF_CL812_CHANNELS_Q7.md | 5448325fec8786c0096a6b267809e44880679dea66287fa6f651b35faf0bad5e
C3212 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/CLAIMS_HANDOFF_CL812_CHANNELS_Q7.txt | f130a3a3cac457584903afc436a3230809d0da40c0feae887166148e95f13546
C3213 | sha | cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C3214 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C3215 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C3216 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C3217 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/INSTALL_READY2.txt | cf91276404edec5d41f250761d0bed3c1319bb1602fceb362ac3041603c66316
C3218 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/linux_q.py | 462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa
C3219 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C3220 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C3221 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/link_q5.py | 4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a
C3222 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/PORT_LINK_Q5.txt | 4b69c987a88afc370c2f09f93d9540ba862f9e1ed6e30cf8e8c5f207cf8e5814
C3223 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C3224 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/junction_o.py | 4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b
C3225 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/order2.py | 9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b
C3226 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/services30b.py | aa858a4fe41ef40a1b55c7a5626a749a547b819b8a76085661993b224e4b6995
C3227 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/SCOPE30B.txt | ba48022b03eff61fc9dc5c17093df09fb0890296547c6fb7fa440b004faf3188
C3228 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/check30b.py | 834022a9cbd4d0a81faa576973622bbda24cb9799f60f86c5e13a9bcf4c8b4a6
C3229 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/PLAN30B.txt | 4cc86d3ea10306236f0cd783f4f3720680302c831e013c29f92d6484d37c1461
C3230 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/records/inputs.txt | a829de59959392723f3b871bcb928a5f3dfcb368265fe8ab84ec18e3ed840e36
C3231 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/records/check30b.txt | 5553007d8370985ac149fa386594a8bd7ef0fce2731b5e8d43c0e1ca7d6c2b60
C3232 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/records/append.bin | dbea9325179efe46ea2add94f7b6b745ca983fabb208dc6d34aa064623d7ee23
C3233 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/records/err.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C3234 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/records/exit.txt | 5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9
C3235 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/PORT30B.txt | 46656f9874d77ee723969a68c2f0df6048d1575223c427141a2ed77a54384c4f
```
