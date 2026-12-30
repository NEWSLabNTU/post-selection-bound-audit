# P09 开发首颗在本机子进程中的预装顺序 [C8200][C8227]
Tier 1 - 启动时序与程序来源影响后续进程归属，本次只核本机空数据边界 [C8200][C8221]。
Action: none
台北 2026-12-30 10:59。**补充分析，非登记终点。** 本机子进程在反序列化目标对象前已装入所需原符号，原启动函数随后成功调用首颗载入器，空端返回。三例均符合事前计划，核对程序退出码为 0 [C8224][C8227][C8228][C8229]。

## 0　第零步 [C8200][C8201][C8220]
核派单及其相邻回执，填时后摘要与收件相同，末行通过。本岗适用的十件原据逐一对照，含前单和双方交接三对正文与回执。沿第四版纪律和第七版双技能，未见与本轮工程范围相冲突的原据 [C6978][C6979][C7012][C7013][C7014][C7015][C8181][C8182][C8183][C8184][C8185][C8186][C8200][C8201][C8220]。
只承接第二项原主机岗，复用静态交接，未重跑原主件或原有替身。未接站、查其他进程、开业务输入、生成授权、签发、评分或取真值。留出仍等 CG(F0) [C8181][C8183][C8200][C8221][C8226][C8235][N01]。

## 1　实测与最小接法 [C8211][C8212][C8222][C8227]
本机 WSL 隔离解释器运行一颗空数据手例 20261006。测试父端按独立监督程序的构造式，将原 _boot 和模块级 loader06 组合后交给原 bounded_q.Member。原 begin、join 和 finish 只派生并收回本例自己的子进程，观察标记仅在父进程内存中保留 [C8210][C8212][C8213][C8214][C8215][C8216][C8221][C8222][C8223][C8229]。
正例父进程 11、子进程 13。子进程在 spawn.prepare 内完成预装，随后在 spawn._main 观察到 _pickle.load，再依次解析 bounded_q.Member、cl812_live_q2._boot、p09_load06.loader06。三次解析时符号均已登记，原 _boot 经原 loader06 只取一次空参数，子进程退出码为 0 [C8211][C8212][C8216][C8217][C8222][C8227][C8229]。
只把子端载入器字节换为另一个已核程序，原 mount 以 wrong adapter 拒绝发布，未进入目标反序列化。子进程 18 的退出码 43 是测试程序捕获该指定拒绝后约定的标记。只略过子端预装的对照，子进程 23 在解析首个类型时找不到 bounded_q，原进程退出码为 1。两项均未到达空端。正例和错来源例各自保留了 WSL 本机代理提示，缺预装例的原始异常栈也已保留 [C8211][C8222][C8223][C8224][C8227][C8230][C8231][C8232][C8233][C8234]。
接入时由既有受信宿主核定入口，父端在文件主分支调用 supervisor_entry，子端在同一文件的 __mp_main__ 分支调用该入口并返回给 spawn，角色由当次真实受托服务提供。等到 _boot 内才首次装入会错过目标解析。两端各自就地取得已验程序、角色输入和独立通道，派生只传原模块级载入函数及首颗号 [C8181][C8183][C8211][C8212][C8215][C8216][C8229][C8233][C8234][N01]。
本例只在独立的本机测试解释器内包裹原 mount，摘要和发布检查均由原函数完成。替换点为 _current 的业务激活、父端业务预约与落盘、数据供给及最终 worker。保留原定义与 Linux 条件检查，未运行真实角色激活、监督预约、源接收或拟合。实际保管环境仍须提供本次独立身份、装载及来源见证和各自通道。本证没有证明现场部署、账户分离或业务完成 [C8181][C8183][C8200][C8211][C8212][C8214][C8215][C8216][C8217][C8221][C8222][N01]。

## 2　验收计划与原输出 [C8224][C8227][C8228]
计划逐项列出脚本与摘要、依据、必须通过的手例和单项变化的反例。在第一次运行前固定计划及两程序，完成后摘要相同。三个独立本机解释器各运行一例，只验证新增边界，保留每例的原始双流和父端观察。未以外层检查程序的成功替代反例的真实退出码 [C8221][C8222][C8223][C8224][C8226][C8227][C8228][C8229][C8230][C8231][C8232][C8233][C8234]。

## 3　前提文件及破坏性命令扫描 [C8225][C8226][C8235][C8236][C8237]
从本岗 Codex 本轮原始工具调用摘录至三例读回，扫描十四条命令、两批新增文件，底单四十二行。保留完整命令前缀、调用、原样扫描输出和独立退出记录。两处命中为第 218 行本机测试入口及第 34 行本机 WSL 子进程调用。编译限于所列已核普通代码，输出按新文件排他创建。未见删除、覆盖或远端命令，没有应有而缺失的本机验收件 [C8222][C8223][C8225][C8226][C8235][C8236][C8237][N01]。
扫描不递归展开导入、系统内部或文证生成器。尾段手工补列命令摘录、扫描程序、前提底单、扫描原输出与外退、相应摘要核取、本交接及第六版工具的相邻回执和退出记录。没有站点命令或服务器读数 [C8218][C8225][C8226][C8235][C8236][C8237][N01]。

## 4　采用依据 [C8200][C8220]
SUPERSEDED-OK ENGINEERING_PREP_30B.md 主机岗本轮派单，采用第二项及共同条款 [C8200]。
SUPERSEDED-OK CLAIMS_ENGINEERING_PREP_30B.txt 派单相邻通过回执 [C8201]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 采用第四版执行纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版双技能发布表 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 既有工程协调分工 [C7014]。
SUPERSEDED-OK owner_primary29h.json 主机和独立监督分岗原据 [C7015]。
SUPERSEDED-OK P09_ENGINEERING_29Q7.md 开发首颗既有范围 [C8185]。
SUPERSEDED-OK CLAIMS_P09_ENGINEERING_29Q7.txt 前单回执 [C8186]。
SUPERSEDED-OK HANDOFF_P09_CONNECT06.md 沿用已交静态入口与职责边界 [C8181]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_CONNECT06.txt 静态交接原回执 [C8182]。
SUPERSEDED-OK HANDOFF_CL812_CHANNELS_Q7.md 原独立监督岗接点与限制 [C8183]。
SUPERSEDED-OK CLAIMS_HANDOFF_CL812_CHANNELS_Q7.txt 独立监督交接回执 [C8184]。
SUPERSEDED-OK cg_supervisor_o.py 只用原定义、颗号与格式 [C8210]。
SUPERSEDED-OK mount06.py 原装载入口及摘要校验 [C8211]。
SUPERSEDED-OK p09_load06.py 原装载函数和单次取用 [C8212]。
SUPERSEDED-OK local29p.py 原进程依赖定义，观察标记仅入内存 [C8213]。
SUPERSEDED-OK bounded_q.py 原父进程派生与真退观察 [C8214]。
SUPERSEDED-OK linux_q.py 原系统运行条件与启动表达式 [C8215]。
SUPERSEDED-OK live_q2.py 取独立监督目录的原启动函数 [C8216]。
SUPERSEDED-OK routes_q3.py 监督模块别名与来源区分 [C8217]。
SUPERSEDED-OK gate_all.py 采用原第六版文证工具 [C8218]。
SUPERSEDED-OK zero.txt 本轮第零步原始输出摘录 [C8220]。
SUPERSEDED-OK SCOPE30B.txt 空数据替身范围与停止条件 [C8221]。
SUPERSEDED-OK spawn30b.py 一次本机派生的程序文件 [C8222]。
SUPERSEDED-OK accept30b.py 本机三例核对器 [C8223]。
SUPERSEDED-OK PLAN30B.tsv 首跑前的验收计划 [C8224]。
SUPERSEDED-OK scan30b.py 本次扫描工具 [C8225]。
SUPERSEDED-OK commands30b.json 本轮工具调用摘录 [C8226]。
SUPERSEDED-OK test30b.txt 本次全部预期与观察 [C8227]。
SUPERSEDED-OK test30b_rc.txt 同次真实外退及运行后摘要，与核对输出并存 [C8228]。
SUPERSEDED-OK good.out 正例原标准输出 [C8229]。
SUPERSEDED-OK good.err 正例原错误流 [C8230]。
SUPERSEDED-OK wrong.out 错来源独立原标准输出 [C8231]。
SUPERSEDED-OK wrong.err 错来源独立原错误流，内容同正例提示，各自保留 [C8232]。
SUPERSEDED-OK late.out 缺预装独立原标准输出 [C8233]。
SUPERSEDED-OK late.err 缺预装原始反序列化异常栈 [C8234]。
SUPERSEDED-OK audit30b.txt 本次扫描完整原输出 [C8235]。
SUPERSEDED-OK audit30b_rc.txt 同次扫描外退及运行后摘要，与原输出并存 [C8236]。
SUPERSEDED-OK premises30b.tsv 本次扫描底单 [C8237]。

```claims
C8200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ENGINEERING_PREP_30B.md | b15fe7c166ef0deacb9513308c6442f218681a38ea9e9da34a9e7138d551dbd8
C8201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ENGINEERING_PREP_30B.txt | 00350c1da232144a260c961a9df6ef024281d03f2a64844348daa44b3f1fae9e
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8185 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_ENGINEERING_29Q7.md | d7ead3dae4308415cd5a2a042ce7d5f64dbbfad7efb61ba059cbad63527c6fbc
C8186 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_ENGINEERING_29Q7.txt | 6b4802e2aedcab0fcff6f26c11917f84060ebccbd66b7343f9ce4d9f41d0a646
C8181 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\HANDOFF_P09_CONNECT06.md | b647f203baabb55dd842fdd1b4598f6ac4cc9e49d69041ebaeb0c518fbaa9ee3
C8182 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\CLAIMS_HANDOFF_P09_CONNECT06.txt | 084306f495ad0c2443d9e06c45131398b2232aa01158383720eb4e69b962b256
C8183 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\HANDOFF_CL812_CHANNELS_Q7.md | 5448325fec8786c0096a6b267809e44880679dea66287fa6f651b35faf0bad5e
C8184 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\CLAIMS_HANDOFF_CL812_CHANNELS_Q7.txt | f130a3a3cac457584903afc436a3230809d0da40c0feae887166148e95f13546
C8210 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C8211 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\mount06.py | 26578f752db82c652fe10a24623586ce7d8303ac2c795e693119a2f796e96656
C8212 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\p09_load06.py | 5fc838af2109bf27bfa0d5ecfbff74494dbe446ae0f3f33015fcd3b2ddb25a80
C8213 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C8214 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\bounded_q.py | 12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3
C8215 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\linux_q.py | 462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa
C8216 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C8217 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\routes_q3.py | de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec
C8218 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C8220 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\zero.txt | c27fbf22516fdd862b9a8f3990d441b1cbc9ceef72eeabd5f8c3b2c3878723a1
C8221 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\SCOPE30B.txt | 58c6c73981748d6d853b1c928b95d245b6d5bbf156ccf26383117e055fb2b298
C8222 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\spawn30b.py | 168266ce11e055d5a451e34f5d7496bc41adbdbd6945c73da197d46fbb01c0b8
C8223 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\accept30b.py | 48614a8245e8e7eb70f6e37bfd03b2baab9b2a9d706a262c2cd045516135d016
C8224 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\PLAN30B.tsv | 481a22324f7a9fff2b67224ab8fdc806f3cbc4f6ff9bc37d12a46c75309ce4d0
C8225 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\scan30b.py | ef09e7ba68f2c524d758a7d0c748ae81c48e37d67dfd5673093f8c5d6626464c
C8226 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\commands30b.json | 7bef421435357eb64b7b4d7274543f4fb18250c208fb3ef0259e65ea7fecbcde
C8227 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\test30b.txt | 2fe91b4b7017eb6d49023144ad1c041c69978a1d5649d89374858bd088ee8527
C8228 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\test30b_rc.txt | 6d15326e7d3495f7085b310c00b446c4642d759922193df8fbb32dd1545bd38f
C8229 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\good.out | 771dbb446eaa5ec9a089f5d4a92c0c04baa7890e26b11adfcc529a49cd34d747
C8230 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\good.err | b280c454d6f559e56eb3f5ed39f3ba084b8d1744a3ff7fe016b21ff86dea1aca
C8231 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\wrong.out | e88633f64fd6dfd126f2e9fe80791d4a3169fc5a0edbf6a902d600db0096f3f2
C8232 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\wrong.err | b280c454d6f559e56eb3f5ed39f3ba084b8d1744a3ff7fe016b21ff86dea1aca
C8233 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\late.out | b31826f5a56f8fbd02b0f7472f0e3a1e5107fcf6fb09e5b3ba4c4d8d19d9c87e
C8234 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\late.err | b00391bccaeff96ff40124599ac0101fb095446870670072bb6acb7c823ec8af
C8235 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\audit30b.txt | da7a6771b4949dd3b2e3c088772d774119d33304da779a91c163e6a81481e34c
C8236 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\audit30b_rc.txt | 1509c980a20168224db136fb7ac3d75c7e605516a2e858989b0591145761bfda
C8237 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\spawn30b\records\premises30b.tsv | 26adc3ecd68d6352c86734a12a0fdc8d7c80c3bfc25b94512b615112cb8135b0
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗对验证边界、工程接法与未证现场条件的判断。
```
