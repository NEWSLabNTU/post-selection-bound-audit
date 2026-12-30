# P09 独立三端监护交接 30D [C3301][C3321]
Tier 1 - 本机空进程工程核验。沿第七版两技能和第四版纪律 [C3303][C3304]。
Action: none

## 0 第零步及最小外部事实 [C3301][C3302]
派单摘要及相邻回执、回执所记填时摘要及末行 PASS 均符。核共同依据与第一项原件，未见与本岗分工和原证冲突。只补独立监督进程监护。原拒、已装软件与主机岗子端预装证据均保留，未复做。开发逐颗另核，留出仍等，未接站或取得实读权 [C3305][C3306][C3307][C3308][C3309][C3310][C3312][C3313][C3315][C3316][C3317][C3318][C3319][C3320][C3323][C3327]。

**只请原管理员确认一项。** 原域哪个已获准的受信管理入口可为本颗同时托管三个独立主体，并在任一端或监护自身失联时原子停交、阻断未结租约及再授？只需在原域指明该入口及归口，无须密钥、预报进程号或事后凭据。目前未持这项现场证明 [C3301][C3314][C3319][C3330]。

## 1 交付与实接顺序 [C3311][C3321][C3330]
新增 watch30d.py，SHA-256 45c0401c1e82ed7509584002aae91091009ca841f7fb83028c4d9a971b0deeef。同目录 PORT.txt 给出调用和生命周期。受信管理方以 supervise(manager, seconds=budget, grace=cleanup) 启动三端，各原服务宿主分别以 service(site, manager_socket, manager_pin, source) 调入原 services30b.py。source 核原摘要后才装入。管理端须持有当次真实进程柄，角色服务不能由操作方代启或自填身份 [C3311][C3314][C3321][C3330]。
- 管理方先关闭交付，逐个发起进程，不等待其他端启动完成。核齐真实出生和身份后交接原服务对象。三端均 ready 后发 go，全部 armed 并复核存活才由原管理器统一开放。父子业务通道与监护通道分开，子进程在真实派生时接入。原主机入口不重复启动 [C3311][C3314][C3315][C3317][C3321][C3330]。
- 原监督完成业务闭合、三端各自核账落盘并报告 drained 后才逐端退出。每次均须取得 bye 和真实退出码 0。选择保管、观察、控制的退出顺序以使控制端留至最后。监护进程成功退出不能代替业务验收 [C3311][C3314][C3321][C3330]。
- 发生早退、故障、超时或失联时先 block，再向全组发 stop，cut 中断在途交付。限时回收后只允许管理人依据本次启动柄处理仍未收回者，保留未决记录。管理器拒绝或收尾未证均继续挂起。Python 进程自身死亡或阻塞时仍须原域独立监护兜底 [C3314][C3321][C3330]。

**权限与实现。** 原要求为真实独立监督、原操作者不能改证、同件撤读且不可再授、独立记账和实际退出。既有受保护保管设施若能证明这些条件，可提供管理、停交和持久锁能力。原程序的五 UID、此版专用分组通道和退出排列属于实现选择。当前代码不放宽这些守卫，其他实现须另核等效性。未要求另建账户。本件新增监护层未部署，原身份验证、事件源和实际撤权仍按 30B 在原域交付 [C3301][C3311][C3314][C3319][C3321][C3330]。

## 2 新增验收、原输出及前提 [C3322][C3323][C3324][C3325]
计划 PLAN.txt 6dfd900166cc85a35b00a1c989176c46dea43be5bd2a6944bc1888e5f829c8e7，检查程序 checkd.py ff2c0ea73365b331728b9dbcb5fa108827dc9b1e9e017b4c2ed689770024c078。仅运行新增监护循环，按三个无业务编号槽位使用普通本机标记，未装入三端服务或模拟权限。五组各三个空进程，首轮检查程序退出码 0，错误流空。以下按槽位一、二、三列实际退出码，9 表示按测试约定响应停交 [C3321][C3322][C3324][C3325][C3327][C3328][C3329]。

| 仅改变第二槽 | 实退 | 监护观察 | 依据 [C3325][C3327] |
|---|---|---|---|
| 正常 | 0、0、0 | 三、二、一逐个确认退出 | [C3327] |
| 启动期提前正常退出 | 9、0、9 | 未开放，全部停交 | [C3327] |
| 开放后异常退出 | 9、23、9 | 全部停交，无正常终收 | [C3327] |
| 活进程报告故障 | 9、9、9 | 三槽均响应停交 | [C3327] |
| 退出中途故障 | 9、24、0 | 第三槽已退出，第一槽停止 | [C3327] |

四个故障例都先闭门再通知三槽，随后切断并留证。全部十五个自有进程有实际返回，无强制终止。没有实测 Linux 内核对端、现场管理器自身死亡、跨身份隔离、真实撤权及租约阻断。失联例以空端报告故障触发，未建立任何业务连接 [C3321][C3322][C3324][C3327][C3330]。
底单 records/i，原始观察 records/run，独立记录 records/rc、records/err。records 下编号 0 至 4 的目录保留各自标记和分流，运行记录逐项核空流和终态。Codex 归一六组命令与新增三个程序直接调用已扫描。检查程序的 Popen 仅建立自有空进程，terminate 只在逐柄核为本次未退出对象后方可用，本轮未触发。扫描不展开解释器和外部管理回调。文稿门按设计核明列绑定。无站端命令、真实授权、研究件、标签或旧封存访问 [C3321][C3322][C3324][C3326][C3327][C3328][C3329]。

```claims
C3301 | sha | cl_mainline_coord_resume_20261226/takeover/PARALLEL_PORTS_30D.md | 5ac34154d9ed0e189717122d6ef3ccf85102249b9043ca99eb94a915445249c4
C3302 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PARALLEL_PORTS_30D.txt | 3e3ee0cb95342d1a697f16ec08b93f393599748aedeafe167ed17fb991cc99bd
C3303 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3304 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3305 | sha | cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C3306 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C3307 | sha | cl_mainline_coord_resume_20261226/takeover/P09_ENGINEERING_29Q7.md | d7ead3dae4308415cd5a2a042ce7d5f64dbbfad7efb61ba059cbad63527c6fbc
C3308 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_ENGINEERING_29Q7.txt | 6b4802e2aedcab0fcff6f26c11917f84060ebccbd66b7343f9ce4d9f41d0a646
C3309 | sha | cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C3310 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C3311 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/services30b.py | aa858a4fe41ef40a1b55c7a5626a749a547b819b8a76085661993b224e4b6995
C3312 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/HANDOFF_30B.md | 54c5d68610ad5aa2e16b9ab2b85aa19470fd5d0c362b25cc8cfbf3ef2a5283bb
C3313 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/CLAIMS_HANDOFF_30B.txt | e81314ba0b5e03f560cf1e54f2e3271e4a66da588abb16a95d5d617a876f3281
C3314 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/PORT30B.txt | 46656f9874d77ee723969a68c2f0df6048d1575223c427141a2ed77a54384c4f
C3315 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/spawn30b/HANDOFF_P09_SPAWN30B.md | 8bc9d6b2d9d101e0924d4f2d055c03f11a55dc197732afd0edc88e3e862a2949
C3316 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/spawn30b/CLAIMS_HANDOFF_P09_SPAWN30B.txt | cd9696d14c456131c20ebd4791211f0990d30e9ea5dd8acab83b3cfeee80e050
C3317 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/HANDOFF_P09_CONNECT06.md | b647f203baabb55dd842fdd1b4598f6ac4cc9e49d69041ebaeb0c518fbaa9ee3
C3318 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/CLAIMS_HANDOFF_P09_CONNECT06.txt | 084306f495ad0c2443d9e06c45131398b2232aa01158383720eb4e69b962b256
C3319 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/HANDOFF_CL812_CHANNELS_Q7.md | 5448325fec8786c0096a6b267809e44880679dea66287fa6f651b35faf0bad5e
C3320 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/CLAIMS_HANDOFF_CL812_CHANNELS_Q7.txt | f130a3a3cac457584903afc436a3230809d0da40c0feae887166148e95f13546
C3321 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/watch30d.py | 45c0401c1e82ed7509584002aae91091009ca841f7fb83028c4d9a971b0deeef
C3322 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/blank.py | d3109926e01f44a4451718c4fe66e8cd7d4d5d5d88801f1b58789697d8765650
C3323 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/SCOPE.txt | 5be72edf7c47d51ed4f8f22d145847d8d729702b071f7fc9fd35aa585a7c067d
C3324 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/checkd.py | ff2c0ea73365b331728b9dbcb5fa108827dc9b1e9e017b4c2ed689770024c078
C3325 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/PLAN.txt | 6dfd900166cc85a35b00a1c989176c46dea43be5bd2a6944bc1888e5f829c8e7
C3326 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/records/i | 84015af8508951908b54cb36c0af9d7a68011d66b5bc98e9e1aff5126e31e2b0
C3327 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/records/run | 45516cc07a70d400cca241a6984d7b0a77c799428b40baa56e1f322419b608f4
C3328 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/records/err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C3329 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/records/rc | 5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9
C3330 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/PORT.txt | 0de7ca0a330c0163d6709a5e2700ee7077e19139b699489cc42c14f2ff01e702
```
