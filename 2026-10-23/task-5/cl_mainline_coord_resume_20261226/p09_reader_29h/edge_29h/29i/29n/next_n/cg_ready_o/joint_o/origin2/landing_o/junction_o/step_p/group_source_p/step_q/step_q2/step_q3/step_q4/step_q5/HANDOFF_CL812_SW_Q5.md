# P09 开发盲拟合独立软件安装候审件 [C2937][C2948]
Tier 1 - 第七版 research-core、research-analysis 与纪律 v4。仅限本机准备。误用会混淆安装和运行身份 [C2903][C2906][C2937]。
Action: none

## 0 第零步与修订交还 [C2901][C2902][C2937][C2938]
29Q4 第三项及 29Q5 第二项的派单与相邻回执均核对原摘要、回执所记摘要和末行 PASS。主机 SW01 交接和本机获准三件相符。未见派单理由与本岗原证矛盾。续令只解除 Q4 引用停点。更早的独立服务报告拒收仍保留，未用作安装依据 [C2901][C2902][C2909][C2910][C2911][C2936][C2937][C2938][C2939][C2940][C2941][C2942][C2943]。
SUPERSEDED-OK HANDOFF_INSTALL_CL812_Q4.md 原稿只用于证明第 35 行的修订差异。以 r2 为准 [C2907][C2909][C2936]。
SUPERSEDED-OK CLAIMS_HANDOFF_INSTALL_CL812_Q4.txt 第一份拒收回执只用于保留两处缺引用的原始记录 [C2908][C2910][C2936]。
r2 唯一字节增量是第 35 行增加 C2829、C2830，分别指原核对程序、原计划。原文件和首次拒收回执未改。r2 的相邻回执记录 PASS，未复跑旧例 [C2909][C2910][C2932][C2933][C2934][C2935][C2936]。

## 1 唯一软件请求与访问表 [C2914][C2948]
原号 #12863 的元记录第 1 至 10 行给出退出码 0。标准错误为空，标准输出第 1 行为唯一 SOFTWARE_ONLY，原字节连同末尾 LF 已装入候审件。原根 [2065,36447877]、software [2065,36447878]，软件属主 UID 1000090。未读取该号其他日志。此处只确认主机原装记录，未作现场新观察 [C2937][C2939][C2940][C2941][C2942][C2943][C2944][C2947]。
唯一拟送件为同目录 install_oversight_once.sh，40605 字节，SHA-256 2e5e440cc215ab6c20de45c0e7efc36743a4fd6c9629d00ba093b567d0908f1e。待统筹核准下述位置、受托人、额度、完整脚本和独占时段后另行发令。本件没有执行权。原号不得再发 [C2937][C2947][C2948][N01]。

供统筹核定的完整命令，从 T5 使用原包装器。命令中的地址取原号目标，脚本使用绝对路径。未调用 [C2914][C2942][C2948][N01]。

```powershell
python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script "D:/Codex/2026-10-23/task-5/cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/install_oversight_once.sh" --timeout 600
```

- 只读环境。静默查询设备序号。使用 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -X utf8 -，核主机名、实际及有效 UID、解释器文件和版本、原环境 site-packages 的 166 项分布元数据及 RECORD。依赖解释器、标准库、系统库与设备查询的正常系统读取，无业务加载 [C2914][C2915][C2930][C2931][C2944][C2948]。
- 只读原树。检查 /home/thsxw 及其原目录身份、/home/thsxw/wf_cg_dev_29o_a01 和其 software 的身份及权限。只列 software 直接成员，按 MANIFEST_Q2.json 回读原 20 个程序和清单共 170393 逻辑字节，原回执必须逐字节一致。十六共用模块只从此处取得。具体名称见 records/build5.txt。请求内另带受托 host_q2.py、routes_q3.py、install_independent_q4.py、主机清单供内存核验及安装用 [C2912][C2913][C2915][C2916][C2917][C2923][C2930][C2941][C2947][C2948]。
- 唯一写入。提议在同一已核父目录排他新建 /home/thsxw/wf_cg_dev_29o_a01/oversight，模式 0700。选择同级目录以便复用父目录身份，尚待批准。只新建 MODULES_Q2.sha256、local29p.py、bounded_q.py、linux_q.py、live_q2.py，创建模式 0600，依次 1599、9665、3123、8383、8445 字节。共新增一个目录和五个文件，31215 逻辑字节。磁盘实际分配与临时开销由现场另核。逐件同步回读并核两份清单。原树无写入，不建管理或私有目录，不改权限 [C2918][C2919][C2920][C2921][C2922][C2923][C2930][C2947][C2948][N01]。
- 仅接受实际退出 0、空标准错误及唯一 CL812_SOFTWARE_ONLY 原字节。由受托方保存独立目录身份、两清单、原回执摘要、五件与共用项绑定。原口另存本机新号行政记录。任何失败保留原状，不清理、补发或续写。另次只读 verify 沿 r2，须单独批准，不在本请求内 [C2909][C2914][C2923][C2930][C2939][C2948]。

## 2 独立身份从何取得 [C2924][C2925][C2926][C2927]
统筹和原软件所有者须确认新根可独占、父路径不可换、软件交付不可被操作方改写、同一受托人具备两树的软件核读与创建权。尚缺本件专用派令与真实核回。原安装号只证明软件属主，不能据此认定该 UID 是独立监督者 [C2909][C2914][C2927][C2937][C2939][C2941][N01]。
原控制方指定独立监督服务，241 访问管理员提供独立核定的操作方、监督方与 control、vault、observer 身份表和有效隔离凭据。原服务管理方须提供进程启动身份、可执行件来源、各对端 PID、UID、GID 与受保护通道。每进程独立取得有限超时、不可继承的预连接 Linux AF_UNIX SOCK_SEQPACKET。由 Channels 对照外部身份表核本进程真实及有效 UID 和 SO_PEERCRED，不从待验连接反推名单。还须核挂载、描述符泄露、替换与其他读取途径 [C2926][C2927][C2928][C2929]。
账户数量是实现选择。当前 check_roles 要求五个不同 UID 和三个不同对端 PID。只凭已见的一个 UID 不能满足，也不能认定现场只有该账号。若原管理方仅能给同一身份，须先有等效隔离实证和另审适配，保持原检查。以上不妨碍单独审软件安装 [C2924][C2925][C2926][C2927][C2937][C2941]。
受信启动器和独立环境见证方另交不可替换的加载器、两处来源及进程实载证明。保留主机 live_q2 与独立 cl812_live_q2，均不加搜索路径。父进程只进一次 sup.parent，子进程在反序列化前由受信 __mp_main__ 装好模块图，loader(seed) 再接 routes_q3.child_fields。原控制方按次签发和占用。保管方负责同件撤读与防再授，观察方见证真实退出、独立账和归档。后验事件随实际作业产生。未取得这些运行凭据或启动业务 [C2914][C2916][C2922][C2926][C2927][C2928][C2929][C2937][N01]。

## 3 本机增量、前提及扫描 [C2944][C2945][C2946][C2947]
PLAN5.txt 56dd0252dfdad9837113452e7ef0f7f024f605ec3c7149461f1b835318cb8723，build5.py 64dab5545524df4b56450936337d0d6642f6d1ac757bfe56fc0d334fc20e6a7e。仅核当次元记录与原双流、解包后的九项、命令封装和脚本落盘一致性。三组正例及只改退出码、独立入口、结束符的三个反例均符合预期。首次本机生成退出 0。未执行送审脚本或模拟真实安装。环境核验、现场两树核回、身份、装载、撤读、退出与归档都未在本轮实测 [C2944][C2945][C2947][C2948]。
前提及 Codex 归一命令底单见 records/premises5.txt 和前段 records/ledgerIssue.txt。前段所列单独请求文稿为预定项，29Q5 到达后由本件合并交付。扫描记录见 records/build5.txt 及 records/auditIssue.txt，覆盖本段六组和前段七组、生成程序及远端片段直接调用。扫描不展开解释器、动态调用和系统内部。安装库、主机软件与路由另核源码。尾段只读核摘要、工具规则和文稿门按显式绑定读取。无新接站、研究输入、实物、权限变更、评分、签发或删除 [C2915][C2916][C2923][C2934][C2935][C2936][C2944][C2946][C2947][N01]。

```claims
C2901 | sha | cl_mainline_coord_resume_20261226/takeover/JOIN_AND_ISSUE_29Q4_r2.md | 705e7e738491f79a0fadd573c05c9602c3d0eceb1bb743a84780d3db2bb64fb3
C2902 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_JOIN_AND_ISSUE_29Q4_r2.txt | 2630368c107fe5fd2e72543a049cfe0f9d8a4c74c7045459117fcc3dab899cc1
C2903 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2906 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2907 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/HANDOFF_INSTALL_CL812_Q4.md | 9c79a604f497d4f0a002b9190e6021c15625848be3d13a9b5895938022825938
C2908 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/CLAIMS_HANDOFF_INSTALL_CL812_Q4.txt | 7e98ca190acb66ed320bc27435da608ef2548ec155c537548df3e1dd500cd69d
C2909 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/HANDOFF_INSTALL_CL812_Q4_r2.md | fd9d51deca61f7d84fa96861e2b7bc792d9ee73dde37d761c3e8d19f7fd46fbe
C2910 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/CLAIMS_HANDOFF_INSTALL_CL812_Q4_r2.txt | b31d98884f4862b4e6c2adac0efdfa1fa81c3263000ba235743a1d5c837e0c41
C2911 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/issue_12863/ORDER.txt | a19cca4e4940e13734e2e4d35b2dd9d38332a9434acbfdbb01261c387b132fad
C2912 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/HANDOFF_HOST_29Q3.md | 85ff0816fe7a3cadd4bbf56a72e2385cdd6120afcd073210e7fb5c7c7f28ba71
C2913 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/CLAIMS_HANDOFF_HOST_29Q3.txt | 4ad5ebde3820ce5f607130c5237240e7c7f8cbcda5f4e1b1e0ad6e50651fba68
C2914 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/PORT_HOST_Q3.txt | dc213393ad1c680ddebfecedfba3343befcf550cc55e7b5b791c1dfc108a8828
C2915 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C2916 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/routes_q3.py | de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec
C2917 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/MANIFEST_Q2.json | 47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542
C2918 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/MODULES_Q2.sha256 | 09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f
C2919 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C2920 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/bounded_q.py | 12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3
C2921 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/linux_q.py | 462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa
C2922 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C2923 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/install_independent_q4.py | 8a8df1ed116e162fd35918a660d960abf42862f5c846c6b024a6fbd81e0bb673
C2924 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C2925 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C2926 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C2927 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/INSTALL_READY2.txt | cf91276404edec5d41f250761d0bed3c1319bb1602fceb362ac3041603c66316
C2928 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/HANDOFF_LIVE_CL812_29Q.md | 38e32b3a6031b9cd3a58e3f43c6947e0ddc07584bee20665b1a0921d5617c29b
C2929 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/CLAIMS_HANDOFF_LIVE_CL812_29Q.txt | 7f1e12420b103de9a8e3d1e916be6a90c845ff36a78e4da42042670d51498301
C2930 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/issue_12863/remote_body.py | 8f1de47f679da16d8aaea2d1d7f9739d63ae7eaea86684747ecea9cf7d00c99c
C2931 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/issue_12863/make_request.py | 3be6b462fa54c7887aa5a86815caee66b505d073d360fe98545ec8fe84e5ad00
C2932 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/check_install_q4.py | 7b961f6477768db095d43a9676c9deb7be6a57ff64a61eec43e9aa7afabf4011
C2933 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/PLAN_INSTALL_Q4.txt | 29a53b0cda5dfa5e5d99b77e2e938ca85d92cd5416b4d186e31b4dd2ab522a07
C2934 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/issue_12863/records/ledgerIssue.txt | fedd8dbf194187e267dbb464c5570b21e89c19c4d2bf87231830c0de22dd233c
C2935 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/issue_12863/auditIssue.py | 14ed22b4acf89f8170a66dcc90bd06cb416fcdfac841df1a2b4a7707d49a0f21
C2936 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/issue_12863/records/auditIssue.txt | c86625ef6ecbc1ef7340e50d169745be62ce5d0605396acef083a252ed20d8b2
C2937 | sha | cl_mainline_coord_resume_20261226/takeover/P12_SIDE_AND_P09_LINK_29Q5.md | d4b199c562217ef1bc6b746a920f2a5afad3018560e81b9be93b96baaa6b1fcd
C2938 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_SIDE_AND_P09_LINK_29Q5.txt | 367f6e037a84d9c840b3f7fc3669f03ac1e791f1a45a61ee51744abfd8ecf727
C2939 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/HANDOFF_SW01.md | ba6aea5b50ad4e725fd14f463e5fbb363ccc0c19f06f5f700e5aab43a9a49d1b
C2940 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/CLAIMS_HANDOFF_SW01.txt | dcd75fbffbbab0ef17054be4aeff8cfb455f7e0511e9afc40674e644d13a2da7
C2941 | sha | cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stdout.txt | 077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38
C2942 | sha | cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/meta.json | 48ed97e81f6f5aacc22dd668ec5fcb5c44b0d8313de4144c6c8d2a0acd8a839e
C2943 | sha | cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2944 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/build5.py | 64dab5545524df4b56450936337d0d6642f6d1ac757bfe56fc0d334fc20e6a7e
C2945 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/PLAN5.txt | 56dd0252dfdad9837113452e7ef0f7f024f605ec3c7149461f1b835318cb8723
C2946 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/records/premises5.txt | 8e4184cdb784897e9e622175a204c4164b55090179c5c0fb671a5d1a1df92d6c
C2947 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/records/build5.txt | b96f79603f2953735e65761a522039bf425fd3cdbaac0175c9167ffe3cee0e41
C2948 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/install_oversight_once.sh | 2e5e440cc215ab6c20de45c0e7efc36743a4fd6c9629d00ba093b567d0908f1e
N01 | nocode | 本岗说明本机交付范围、位置建议和待补授权，未取得现场运行权。
```
