# P09 开发单臂本批三票、单颗隔离与原域出具责任 [C1901][C1912]
Tier 1 - 本机已具备核对及调用程序。实际批占用、权限和独立保管须由原域交证，本单未发现场令 [C1901][C1914][C1916]。
Action: none

## 0 结论与第零步 [C1901][C1902]

本单、时序单、申请第三版、本岗两份交接的回执填时摘要和末行 PASS 核符。按两技能第七版、纪律 v4 全文、负责人原答及统筹授权核对。原核收的十一项与八项衔接和本机记录一致。五个不同系统账户确为原客户端实现选择。未见本岗理由与原证冲突 [C1903][C1904][C1905][C1906][C1909][C1910][C1911][C1912][C1913][C1914][C1915][C1916][C1917][C1918][C1919][C1923][C1933][C1934][C1942][C1945]。

**决定为暂不进入现场。** 已有件能核票、在原域接收单颗、执行私件独占写回与验退。最早未证的是原域独立核三来源、软件及保护能力，再由受托保管人出具批级排他预记。环境行政回执不能代替这两笔。不能先取三颗资料再补占用，也不能先用空摘要凑齐 Plan。已核普通程序没有可单独替该保管人完成这两笔签认的入口 [C1912][C1920][C1921][C1922][C1923][C1927][C1930][N01]。

## 1 可直接复用与必须外给的项目 [C1921][C1922][C1923][C1924]

|阶段及实际负责方|原程序可复用部分|尚须由该方给出的原证或操作|
|---|---|---|
|受托装载者和原域保护管理员|origin_ready.references 只核普通软件和原来源声明。custody2.Channels 第 47 至 67 行验已交的本机连接。Root.checked 验目录身份 [C1923][C1926][C1930]|核实安装与装入、程序和原三颗来源对应、不可改的根及祖先、操作方不可修改监督和原账、无多余描述符或旁读。须有当次独立主体、进程代、受保护信道和权限实证。缺则停于无标签占用之前 [C1922][C1924][C1941]。|
|原来源保管人、独立见证人|native_s0.capture 第 206 至 209 行进入 _capture，先用 keeper.reserve_public_inputs，后用 document、shard、verified、attest。原程序计算实际承诺 [C1927]|先交批级排他事件。每颗原保管人按序从该批留存来源形成一份快照。独立见证依据预存名单、成员、分片及原始事件核 basis、generation、keys 和三项 pins，签认恰一次且未取目标、组表、旧封存。批占用、分颗代号和后续运行占用分开 [C1912][C1921][C1922][C1927]。|
|统筹登记方和独立审计方|order2.supervise 第 104 至 121 行接三份规范字节，分别向 control、observer 取 source_history。_history、_match 比对原序及全 Plan [C1921]|两方各交原始同批 checked、reserved、三笔 proofs、approved、preissue 和 bound。预授权和排他预记均不得依赖完整绑定，须核原件依赖。三份承诺经核准后才组齐三票。另核当颗有效、未撤回和前颗完整核收。不得向另一方抄账 [C1912][C1922][C1923]。|
|独立父端、受托启动者和原快照保管人|父端只收行政材料。order2.worker 第 124 至 140 行先核当颗 isolation、slot 与保留号，再核 one_transfer 后调用一次 receive_one。只接原 holder_o.bind 返回的本颗 Port [C1921][C1925][C1928]|保护装载者给 launch(seed) 的真实新子进程。两方核父端无任何快照、子端仅见本颗。原持有人给绑定该 PID 与号的一次内存转交。无法证明则停在转交前，禁止母进程先持全体再筛或重取原源 [C1922][C1924][C1926]。|
|原开发持有人及独立记账者|同一 Port.close_receipt 和 audit_source 核一笔实际见证，监督 _Port 第 43 至 62 行核十一项只记八项，调用仍沿单次 run_one [C1918][C1925][C1928][C1929][C1931][C1932]|原准入、原组表和受限字段、实际同一流、尝试与完成键序、描述符身份、中断和关闭须来自原 dev 和独立 proof。程序与双方合接首证不出具实际访问账 [C1919][C1928][C1929][C1934]。|
|独立私存服务和撤读见证人|joint_o 第 88 至 97 行用原 _once 和 _exact 实施独占写与整件读回。custody2 第 175 至 208 行向 vault 请求 withdraw_first 并向 observer 复核 [C1923][C1925][C1926]|存储保管人须能制止原操作者重开、重写或替换，收回全部相关读能力并持久首锁，故障亦不得补开。独立方用原对象、授权代、关闭证据及锁事件核实。客户程序本身无法代撤读，权限位、回执摘要和同账户自报均不充分 [C1924][C1941]。|
|独立监督、控制账、见证账和归档保管人|cg_supervisor_o.supervise 第 267 至 300 行等待真实子进程并核 PID 和退出。custody2 第 210 至 235 行按占用查两账并核归档回读，原父端最终记 closed [C1923][C1925][C1926]|真实启动与退码、各自独立重建的规范行政件、archive_once 实存回读、check_archive 不可改归档见证和最终未撤回均须当次原证。缺任一项不得转下颗 [C1922][C1924]。|

## 2 分权和替代边界 [C1901][C1923]

五账户不是负责人条件。原 custody2.check_roles 代码第 27 至 34 行确实检查不同用户，order2 也使用该客户类。此限制只描述该部署版本。本轮未增账户门槛、改权限、放松检查或将两个角色合并。若现场已有等强隔离，应由保护管理员交该方案下的受托装载入口、独立保管与操作不可互改的实际证明、唯一交接、可撤读和原锁、两账和独立归档证据。当前所核普通件不能证明有这一替代实端，不能宣称现版在同账户上可直接运行 [C1901][C1921][C1922][C1923][C1924][N01]。

原 control_adapter.sources 第 77 至 124 行能分读原批、工程登记和现行状态，origin_n.bind 返回核验函数。direct_n.attach 仍由外部给 peer、holder 等，旧接点核双方主体和持有状态。这三件只提供既有材料的读取、核验和接线，不能独立签发本批、实现单颗内存隔离、撤读、首锁或归档。本次只作程序能力对照，未加载旧用途或旧权限 [C1936][C1937][C1938][C1939][C1940]。

## 3 验收与前提 [C1901][C1943][C1944]

按本次指令只交原入口和缺项，未新增业务接点或重搭替身。复用已验的两段报文、合接及三票隔离核验原证。只做现有普通件版本及代码位置复核。Codex 归一命令、前提与原样扫描分别见 ledger_landing.txt、scan_landing.txt，含两技能安装摘要。扫描仅核本段命令及直接调用并索引原件，未见所查破坏性动作。未展开动态依赖或验现场服务。门按设计核普通绑定。没有接站、真实来源、签发、建号、拟合、评分、封存或另转 [C1914][C1916][C1919][C1933][C1934][C1935][C1943][C1944][C1945][N01]。

```claims
C1901 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C1902 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C1903 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1904 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1905 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C1906 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1909 | sha | cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1910 | sha | cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C1911 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C1912 | sha | cl_mainline_coord_resume_20261226/takeover/CG_DEV_SOURCE_ORDER_29O.md | ba8a9efdb53f55c45d7f5d88a6fe45aad05c4d59e4b8a371c1ae79e207090988
C1913 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_CG_DEV_SOURCE_ORDER_29O.txt | a874d62b8f46aa51a927f1c28e835ef7fbead9516950dc4ef74a5a918d256bf8
C1914 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/HANDOFF_CG_ORDER2.md | f9ef3aea457c0b5660bc361ebd2304184e9544c94a536be546159f86827526c6
C1915 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/CLAIMS_HANDOFF_CG_ORDER2.txt | 397fbc00ebcdf4bd73f2df23b01def639e1c15a1eee96d19794ace15f70f39e7
C1916 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/HANDOFF_CG_READY2.md | face87e796ed81040e4309bd69d49c86c99a82cce8817371f15c82af5f7658b4
C1917 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/CLAIMS_HANDOFF_CG_READY2.txt | 4e52a7c9fa42ee9c0b7dce68ca0e13d6d7dd1c9fcecd45258d6efd1494c3aa15
C1918 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/access2/HANDOFF_PORT_ACCESS2.md | 59e90265967c9699161ea97a292ee322ba28261a0a6fb94d147892fc88c84356
C1919 | sha | cl_mainline_coord_resume_20261226/takeover/records/check_pair_ports29o.txt | cc35cee1738d2ab8f924b93c4c86c94c6e040f9d58cebea9408b7274c16681fe
C1920 | sha | cl_mainline_coord_resume_20261226/takeover/records/check_env_12849.txt | 7b0bee5861fe50e06c6e1daa572f68e4fbe9b03863c803cce2281b4585fd7461
C1921 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/order2.py | 9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b
C1922 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/PORT_ORDER2.txt | 61cb3a52fb2c8c482d9e25db7eef3204ed8b1919466351f1048b45425d6cb77b
C1923 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C1924 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/INSTALL_READY2.txt | cf91276404edec5d41f250761d0bed3c1319bb1602fceb362ac3041603c66316
C1925 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C1926 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C1927 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/native_s0.py | a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094
C1928 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/access2/holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C1929 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/access2/PORT_ACCESS2.md | e17e9957a388a41f8467989fee4d9b55051fa95791e1a89ea347256069028b03
C1930 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C1931 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/launch_ready.py | 391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e
C1932 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C1933 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/records/result_ready2.txt | e5ccd4d7ecc9baf5887bb26a365cf4b737d2c0d26aadf35a42c037664141f8ee
C1934 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/access2/records/result_access2.txt | 9d73f09d61ddf069485f86b29fa92e72dc066ae5d1d1894480af2c5070023211
C1935 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/records/result_order.txt | ac50000d4b71016bc60129c0051413444f33419fdd901a59168be287da8efc28
C1936 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/HANDOFF_P09_CONTROL_ADAPTER.md | e489708d97b5b5fe30f99d596b7f1f1de7862fc6f86f1e4b66cb29ab0b3d4501
C1937 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/control_adapter.py | 6be700e4452c7a473fef06dfa68e9b452aa0fdcf50a2d86f6cab82b04b787eb8
C1938 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/PORTS.txt | dfcc78d30cc9f5647aeb68ddf80222511294ed51a5a6cd3723fc751e43790fbe
C1939 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/origin_n.py | 3d7ff9614c904d9f58f8a230c64cb69273c4e546d45574614e4ca46993c5dec8
C1940 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/direct_n.py | 978aa9346f7c7900a2f1b9fb3f6213dcc909e24908ef4a3bff4327e17d823ad5
C1941 | sha | wayformer_posttraining_ports/policy31/cl1206_7b/fit241/plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C1942 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C1943 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/records/ledger_landing.txt | e4090ae0ea26bfc9e5c09c6b7e2c7299dc48bd6d48e0acedec8725c990a89306
C1944 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/scan_landing.py | 825751c08a0ab8c48826b686b8191397cad69234482dd8d0361c117f48b5a7be
C1945 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/records/scan_landing.txt | 30ae8b21b2b51dccbb9a43d4e8ac1c9e47f28ec0e482023896bc2ec0b945e743
N01 | nocode | 未证仅指本岗点名普通件没有给出相应实端证据，不判断其他保管人是否持有。
```
