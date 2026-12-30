# P09 开发首颗的软件差集与受托进程调用 [C8300][C8312][C8313]
Tier 1 - 误混两树或提前供给会影响归属，保留原件与旧停点，新增件仅在本机核对 [C7012][C8300][C8311]。
Action: none
台北 2026-12-30 11:13。**补充分析，非登记终点。** 开发首颗 20261006 的主机交付为九件候选，另列独立方一件引用。本次仅做进程内接线与空参数验收。未安装新增件，未接站、读取研究数据、发票、拟合、评分或取真值，留出继续等 CG(F0) [C8185][C8271][C8300][C8311][C8312][C8313][C8319][C8321][N01]。

## 0　第零步 [C8300][C8301][C8310]
核派单及相邻回执、填时摘要与末行通过。核本岗适用十八件和其中六对正文及回执，补核原两次软件交接与主机接入交接三对。沿第四版纪律、第七版双技能和已定分工，未见与本项相矛盾的原据 [C6978][C6979][C7012][C7013][C7014][C7015][C7693][C7694][C7875][C7876][C8120][C8121][C8185][C8186][C8271][C8272][C8300][C8301][C8310]。
原 30B 主机验证只证明空例中子端先装的时序，独立端三个服务也仍需各自真实管理方。本轮复用原证，没有再跑原主件、派生例或服务例，没有动首拒或改变原权限 [C8181][C8182][C8183][C8184][C8260][C8261][C8262][C8263][C8269][C8270][C8311][C8318][C8321]。

## 1　最小发布与真实调用 [C8312][C8313][C8314]
- 原 #12863 和 #12868 两帧及对应清单只作既存软件锚点。两树各二十项，同名同摘要十六项，live_q2.py 有不同来源，保持主机原名与独立别名 cl812_live_q2。差集与原成员按名字及摘要均无重发。两个安装时点沿原交接，不推断当前部署状态 [C7693][C7875][C7931][C7932][C7944][C7945][C7972][C8120][C8313][C8319]。
- 原受信装载方在外部核定 DELTA06.json 与 release06.py，准入后才在各自解释器内装入入口。host.software 按原文件名提供八份不可变字节。五份程序为 mount06.py、p09_load06.py、program_q7.py、link_q5.py、routes_q3.py。另三份 CATALOG_Q7.json、realbind.py 和 REVIEW.tsv 仅用于来源复核，旧开发入口不得导入。程序先核八份才编译装载模块，不扫描路径，不从目录取得准入 [C7932][C7972][C8060][C8061][C8092][C8097][C8131][C8132][C8312][C8313][C8314][C8319]。
- 独立方的 services30b.py 只列在 independent_only，主机不收这件。三个服务各由独立管理方在本方原图提供，不得改作主机角色或用同一操作方自证。本件不含独立岗并行办理的新增监护程序 [C8183][C8260][C8261][C8263][C8300][C8313][C8314][N01]。

### 1.1　原服务内调用 [C8312][C8314]
共用 live 字段逐项见 PORT06.txt。原软件持有人分别提供两安装帧及同次实测的根与两目录身份、批准与当前双目录、原清单和实载字节。运行时见证方提供 runtime、attest_loaded、attest_origins。主机树与独立树有同次合格交接的直接复用，保留既有身份、摘要、环境和通道检查 [C7932][C7949][C7972][C8092][C8312][C8314]。
1. 源进程调 source，另交 batch、custody、witness、lease。返回同一个对象的准备、核收和固定首颗交源调用。原批占用时才准备，完整计划独立复核后才接收，在真实交源事件才取本次进程、证明、占用、传输和发布实参。后续颗不继承本颗权限 [C8092][C8131][C8271][C8312][C8314][C8319]。
2. 持有进程调 holder，另交 control 和本域 lease。原对象按 admit、acquire、groups 顺序办理，独立软件追加和监督连接均为空。两域各自借用本域已验目录句柄及文件代次。源端需要独立追加件，不接监督通道 [C7972][C8092][C8131][C8312][C8314]。
3. 父子原受信文件顶层各调一次 supervisor，传原入口的 __name__、真实角色、该进程的 software、live 与延迟取参函数 supply。父进程用 __main__，子端用 __mp_main__ 并返回原恢复流程。各端在自身实际启动时才提供身份与三端专用连接。子端参数留给原 _boot，经固定颗号的原载入函数取用。不得把未来的子端连接、真退或归档作为父端启动前提 [C7945][C7972][C8131][C8132][C8263][C8269][C8312][C8314][C8319]。
仍须由获准原域实际提供受信启动及进程身份、上述软件与来源材料、两种独立见证、原持有人借用能力和本次三端通道。未实证任何主体已具备这些现场条件。没有增设准入票或产生新身份 [C8183][C8261][C8263][C8300][C8312][C8314][N01]。

## 2　验收计划和首证 [C8315][C8316][C8319][C8320]
七项计划逐行固定依据、脚本摘要、正例和单变反例。核对器在原 mount 模块定义后、原业务装载前拦截调用，只检查差集、同一对象、字段及字节传递、延迟供给和分支隔离。命令退出码为 0，脚本、差集、说明、范围、计划均与运行前相同 [C8311][C8312][C8315][C8316][C8318][C8319][C8320]。
十六个预定反例均在新增分派前被拒。其中两个核清单分域和用途，八个逐一改动一份字节，一个漏交复核表，五个变更角色承接或分支。清单反例由验收程序核定。空参数例不证明授权、业务调用或现场运行状态 [C8315][C8316][C8319][C8320][N01]。

## 3　前提文件及破坏性命令扫描 [C8317][C8318][C8321][C8322][C8323]
本岗 Codex 记录从本次收件到验收读回共十八条本机命令、四批新增文件，生成五十三行前提底单。完整原扫描见 audit30d.txt。未见删除、覆盖或远端命令，无本轮应有而缺失的本机验收件或新服务器读数 [C8317][C8318][C8321][C8322][C8323][N01]。
手工补核第 41 行和第 182 行只编译已核装载定义与新增入口，其余字节读取限普通软件、清单和本次核对件。扫描不递归展开导入和工具内部。尾段补列命令摘录、扫描程序、底单、扫描输出与外退、各自摘要和本交接及第六版文证工具的回执与记录 [C7943][C8312][C8315][C8317][C8318][C8321][C8322][C8323][N01]。

## 4　采用依据 [C8300][C8310]
SUPERSEDED-OK PARALLEL_PORTS_30D.md 本轮主机岗第一项及共同条款 [C8300]。
SUPERSEDED-OK CLAIMS_PARALLEL_PORTS_30D.txt 本轮相邻回执 [C8301]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 第四版执行纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版两技能发布表 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 既有工程协调范围 [C7014]。
SUPERSEDED-OK owner_primary29h.json 原角色分工 [C7015]。
SUPERSEDED-OK P09_ENGINEERING_29Q7.md 首颗接入原令 [C8185]。
SUPERSEDED-OK CLAIMS_P09_ENGINEERING_29Q7.txt 首颗原令回执 [C8186]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 保留原批准的开发单臂范围 [C8271]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt 原申请回执 [C8272]。
SUPERSEDED-OK services30b.py 独立岗既有程序只作分离交付引用 [C8260]。
SUPERSEDED-OK HANDOFF_30B.md 独立监督岗交接 [C8261]。
SUPERSEDED-OK CLAIMS_HANDOFF_30B.txt 独立岗相邻通过记录 [C8262]。
SUPERSEDED-OK PORT30B.txt 原服务实参与连接时点 [C8263]。
SUPERSEDED-OK HANDOFF_P09_SPAWN30B.md 复用已过的原子端先装证据 [C8269]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_SPAWN30B.txt 原子端交接相邻回执 [C8270]。
SUPERSEDED-OK HANDOFF_P09_CONNECT06.md 原宿主静态接点 [C8181]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_CONNECT06.txt 原宿主交接回执 [C8182]。
SUPERSEDED-OK HANDOFF_CL812_CHANNELS_Q7.md 独立岗原通道边界 [C8183]。
SUPERSEDED-OK CLAIMS_HANDOFF_CL812_CHANNELS_Q7.txt 原通道交接回执 [C8184]。
SUPERSEDED-OK HANDOFF_SW01.md 原主机软件安装归属 [C7693]。
SUPERSEDED-OK CLAIMS_HANDOFF_SW01.txt 主机安装行政交接回执 [C7694]。
SUPERSEDED-OK HANDOFF_SW02.md 原独立软件安装归属 [C7875]。
SUPERSEDED-OK CLAIMS_HANDOFF_SW02.txt 独立安装行政交接回执 [C7876]。
SUPERSEDED-OK MANIFEST_Q2.json 原主机索引保留，不重复发行 [C7931]。
SUPERSEDED-OK realbind.py 沿用原普通源码的字节对照，禁止导入执行 [C8060]。
SUPERSEDED-OK MODULES_Q2.sha256 独立树独有件与共有定义 [C7944]。
SUPERSEDED-OK REVIEW.tsv 沿用原代码复核表，仅作字节对照 [C8061]。
SUPERSEDED-OK HANDOFF_P09_PROGRAM_29Q7.md 主机装配原有证据 [C8120]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_PROGRAM_29Q7.txt 主机装配相邻通过记录 [C8121]。
SUPERSEDED-OK CATALOG_Q7.json 原静态来源对照字节 [C8097]。
SUPERSEDED-OK program_q7.py 原激活、批对象与持有方接口 [C8092]。
SUPERSEDED-OK link_q5.py 原双树连接与进程通道 [C7972]。
SUPERSEDED-OK host_q2.py 原树的角色核验与环境要求 [C7949]。
SUPERSEDED-OK routes_q3.py 原两树来源核对及模块别名 [C7932]。
SUPERSEDED-OK live_q2.py 独立树现用程序，保持其原模块身份 [C7945]。
SUPERSEDED-OK gate_all.py 原文证核对工具 [C7943]。
SUPERSEDED-OK p09_load06.py 原开发首颗入口 [C8131]。
SUPERSEDED-OK mount06.py 原同名装载模块 [C8132]。
SUPERSEDED-OK zero.txt 第零步摘要、回执及预期摘录 [C8310]。
SUPERSEDED-OK SCOPE30D.txt 本次增量范围 [C8311]。
SUPERSEDED-OK release06.py 准入后由原进程调用的主机封装 [C8312]。
SUPERSEDED-OK DELTA06.json 本机最小发布差集与既存锚点 [C8313]。
SUPERSEDED-OK PORT06.txt 外部实参及调用时点 [C8314]。
SUPERSEDED-OK accept30d.py 本轮空参数核对程序 [C8315]。
SUPERSEDED-OK PLAN30D.tsv 先定逐项正反验收计划 [C8316]。
SUPERSEDED-OK scan30d.py 本轮扫描工具 [C8317]。
SUPERSEDED-OK commands30d.json 本轮真实工具调用摘录 [C8318]。
SUPERSEDED-OK checks30d.txt 首次验收原输出 [C8319]。
SUPERSEDED-OK checks30d_rc.txt 同次外退和实跑后摘要，补充验收输出 [C8320]。
SUPERSEDED-OK audit30d.txt 扫描完整原输出 [C8321]。
SUPERSEDED-OK audit30d_rc.txt 同次扫描外退及摘要，补充扫描输出 [C8322]。
SUPERSEDED-OK premises30d.tsv 前提、背景及工具逐件底单 [C8323]。

```claims
C8300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PARALLEL_PORTS_30D.md | 5ac34154d9ed0e189717122d6ef3ccf85102249b9043ca99eb94a915445249c4
C8301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PARALLEL_PORTS_30D.txt | 3e3ee0cb95342d1a697f16ec08b93f393599748aedeafe167ed17fb991cc99bd
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8185 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_ENGINEERING_29Q7.md | d7ead3dae4308415cd5a2a042ce7d5f64dbbfad7efb61ba059cbad63527c6fbc
C8186 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_ENGINEERING_29Q7.txt | 6b4802e2aedcab0fcff6f26c11917f84060ebccbd66b7343f9ce4d9f41d0a646
C8271 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C8272 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C8260 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\services30b.py | aa858a4fe41ef40a1b55c7a5626a749a547b819b8a76085661993b224e4b6995
C8261 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\HANDOFF_30B.md | 54c5d68610ad5aa2e16b9ab2b85aa19470fd5d0c362b25cc8cfbf3ef2a5283bb
C8262 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\CLAIMS_HANDOFF_30B.txt | e81314ba0b5e03f560cf1e54f2e3271e4a66da588abb16a95d5d617a876f3281
C8263 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\PORT30B.txt | 46656f9874d77ee723969a68c2f0df6048d1575223c427141a2ed77a54384c4f
C8269 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\HANDOFF_P09_SPAWN30B.md | 8bc9d6b2d9d101e0924d4f2d055c03f11a55dc197732afd0edc88e3e862a2949
C8270 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\CLAIMS_HANDOFF_P09_SPAWN30B.txt | cd9696d14c456131c20ebd4791211f0990d30e9ea5dd8acab83b3cfeee80e050
C8181 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\HANDOFF_P09_CONNECT06.md | b647f203baabb55dd842fdd1b4598f6ac4cc9e49d69041ebaeb0c518fbaa9ee3
C8182 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\CLAIMS_HANDOFF_P09_CONNECT06.txt | 084306f495ad0c2443d9e06c45131398b2232aa01158383720eb4e69b962b256
C8183 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\HANDOFF_CL812_CHANNELS_Q7.md | 5448325fec8786c0096a6b267809e44880679dea66287fa6f651b35faf0bad5e
C8184 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\CLAIMS_HANDOFF_CL812_CHANNELS_Q7.txt | f130a3a3cac457584903afc436a3230809d0da40c0feae887166148e95f13546
C7693 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\HANDOFF_SW01.md | ba6aea5b50ad4e725fd14f463e5fbb363ccc0c19f06f5f700e5aab43a9a49d1b
C7694 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\CLAIMS_HANDOFF_SW01.txt | dcd75fbffbbab0ef17054be4aeff8cfb455f7e0511e9afc40674e644d13a2da7
C7875 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\HANDOFF_SW02.md | 7c788a306aa1608c460e3a2634feca07019085caa9ba92ef75e7394db72bffce
C7876 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\CLAIMS_HANDOFF_SW02.txt | 6b3a5764155b7f2b216adc08fd490fa9f843bced6571d69cc03a8f94a9f01522
C7931 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\MANIFEST_Q2.json | 47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542
C8060 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\cl449\realbind.py | 4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48
C7944 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\MODULES_Q2.sha256 | 09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f
C8061 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\REVIEW.tsv | 3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0
C8120 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\HANDOFF_P09_PROGRAM_29Q7.md | a34397aae6972ed16d5cbc989b9a94e4e4a93b01cb51f63bcbaff03566a40f14
C8121 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\CLAIMS_HANDOFF_P09_PROGRAM_29Q7.txt | c4c1a305497d791d78e9ae2b88dee9ec75954cee33b128b3151f7e642422d534
C8097 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\CATALOG_Q7.json | ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55
C8092 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\program_q7.py | 4bcb21fae0382c2a85c4a49a2d05b6353f439628ee5ac495b9f6e74548dfc068
C7972 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\link_q5.py | 4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a
C7949 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C7932 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\routes_q3.py | de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec
C7945 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C7943 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C8131 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\p09_load06.py | 5fc838af2109bf27bfa0d5ecfbff74494dbe446ae0f3f33015fcd3b2ddb25a80
C8132 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\mount06.py | 26578f752db82c652fe10a24623586ce7d8303ac2c795e693119a2f796e96656
C8310 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\records\zero.txt | b3c93a3e27d4215bad58ac96a3c11c4c76fa1224ccba15d51948fb6efe586082
C8311 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\SCOPE30D.txt | ca6e9ba806c05a4d6538223d47b341d47ff9d62f7cc67d4b160739e02fc522b5
C8312 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\release06.py | 7353cb447668d348270b340a0d7150d0fb1ecbf5c0265cef6d8da2c056453e32
C8313 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\DELTA06.json | 1f4d09bb613dd71af6647f69a0a7c2d802ef7f98d272661ad8fecf1e843886fa
C8314 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\PORT06.txt | 5e2eea53077223178b0b05107f3a7be7dae0a8d18aed7cceb71c68f391ce9b22
C8315 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\accept30d.py | fcf2ee85af469c028ec92f6a089f6cc3485133c70e81e9043ef4d5c1c07d453f
C8316 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\PLAN30D.tsv | 70b7b8c370b02073191fe3e420d6312f34aa44a6af5fd076bf48ec0a13d2de2b
C8317 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\scan30d.py | db5ba0fb23c22a8febf55bb7a43ac8d1c91085669fa3c78a07dc83d03a959261
C8318 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\records\commands30d.json | 19f80293457c4d4588922c726660b8ef833b6af3bd6d61a9dcf70ff9c2f39d07
C8319 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\records\checks30d.txt | 18c614d267562c48b39dc5cbfeeb68421ac5dbd67462e7d39693c7f7dd2ef95c
C8320 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\records\checks30d_rc.txt | 120860ecfc94ac2ff6df35b410e103740ae4e85a4e0931a48374cc648f9ae8f5
C8321 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\records\audit30d.txt | 0bd265dca2bf6e3ddc4e2de7addd73d9f5c86b4c064c9e22b3f4a42bb0f07111
C8322 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\records\audit30d_rc.txt | e2a41d5cf56d7508ecf132878ed970242087d05b5b1f6bb7b46529be4bbfbd3b
C8323 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\records\premises30d.tsv | a9dd4bc72cc28a938881f28dc263970d44c031073f75df2a2f00edab4c920021
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗对验证边界、工程接法与未证现场条件的判断。
```
