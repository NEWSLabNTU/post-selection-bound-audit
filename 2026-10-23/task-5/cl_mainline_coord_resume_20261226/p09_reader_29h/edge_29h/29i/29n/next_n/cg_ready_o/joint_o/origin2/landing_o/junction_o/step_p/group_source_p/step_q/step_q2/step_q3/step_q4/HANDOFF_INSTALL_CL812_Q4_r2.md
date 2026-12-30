# P09 29Q4 第三项独立侧分根安装 [C2801][C2828]
Tier 1 - 仅交软件专用的受托安装和独立核回调用。无现场授权，未执行任何安装 [C2809][C2833][N01]。
Action: none

## 0 第零步和既有停止 [C2801][C2802][C2803][C2806]
沿第七版两技能与纪律 v4。修订派单与旁证、主机修订交接、独立侧已通过的原二十件交接、原申请均按填时摘要与相邻 PASS 核符。未见本项理由与已有原证矛盾。仅交第三项新增安装工具。上单独立服务报告的文档门因五项同名前缀替代检查拒收，保留第一次拒绝及原稿，未再提交该报告。本件不为其补发回执，也未将未通过的端点草稿列为安装件 [C2807][C2808][C2809][C2810][C2811][C2812][C2813][C2826][C2836]。

## 1 两根和受托入口 [C2807][C2809][C2828]
安装库 install_independent_q4.py，SHA-256 8a8df1ed116e162fd35918a660d960abf42862f5c846c6b024a6fbd81e0bb673。仅由已核受托安装者作为独立工具装入。主机清单 47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542，主程序树为 /home/thsxw/wf_cg_dev_29o_a01/software。独立树绝对路径待外部批准。不能由软件自行选定。两根均使用软件所有者的实际观察与批准位置对照 [C2814][C2815][C2816][C2828][N01]。

独立树只新建原 MODULES_Q2.sha256 及 local29p.py、bounded_q.py、linux_q.py、live_q2.py。十六件共用模块从已核主机软件图取得，不复制或覆盖。主机入口保留 live_q2，独立入口由 routes_q3.bind 按 cl812_live_q2 装入。安装工具只核这两份不同的同名程序。独立清单 SHA-256 09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f，独立入口 SHA-256 b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632，主机入口 SHA-256 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d [C2809][C2815][C2817][C2818][C2819][C2820][C2821][C2822][C2828]。

原安装命令的解释器沿主机 PORT_HOST_Q3 第 A 节。安装方在该受托解释器内从独立来源核 host_q2、routes_q3 和本库的装入字节。index、receipt 分别为受信主机清单和真实成功安装回执原字节。approved 是批准的两根绝对路径元组，actual 是安装者另取的对应位置。parent_pin 由原域事先独立交付，依次为第二根父目录的设备号、文件号和属主 UID。software 是上述五个原名到原字节的字典。只有当受托方同时具备原软件核回和新根排他创建资格，才能进入下列安装调用 [C2809][C2814][C2815][C2828][N01]。

```python
installed = install_independent_q4.install(
    host_q2, routes_q3, index=index, receipt=receipt,
    approved=approved, actual=actual, parent_pin=parent_pin, software=software)
```

先核主机原安装回执和软件树、四件与清单、十六共用件。创建全新独立目录时排他写入五件，逐件同步和回读，按原接口再核两树。只在成功返回后由受托方独立保留 installed 原字节。任何失败保留原件，禁止清理重发、用核回冒充初装成功或复用半成品 [C2814][C2815][C2828]。

## 2 独立核回与最小缺项 [C2809][C2815][C2828]
另次只读核回仍由有权读取两处软件的原安装者提供，独立监督核权和交付记录。使用新鲜观察 actual 和独立留存的 installed。下列调用不创建文件，核主机原树和第二根身份、五件字节、共用清单与原回执相等后才返回 [C2814][C2815][C2828]。

```python
checked = install_independent_q4.verify(
    host_q2, routes_q3, index=index, receipt=receipt,
    approved=approved, actual=actual, installed=installed)
```

现场至少还需第二软件根及父目录独立绑定、主机真实安装身份与回执、具备两处软件核回能力的受托身份、不可替换的软件交付和实载见证。若无法合法同时核两树，本库停止，不借号、不放宽原守卫。主机程序确认与独立监督各归原岗。按原边界第 5 行，账户数是既有实现选择，当前 custody2 仍硬检五 UID。部署核收可独立准备，真实监督、有效撤读、独立账和归档仍须当次实证，不将后验结果用作当颗安装条件。运行入口沿原受托装载约定，唯一工作者和独立等待不变。此次不提供开发或留出评分能力 [C2809][C2810][C2812][C2823][C2824][C2825][N01]。

## 3 新增核对与底单 [C2829][C2830][C2836]
计划 SHA-256 29a53b0cda5dfa5e5d99b77e2e938ca85d92cd5416b4d186e31b4dd2ab522a07。检查程序 SHA-256 7b961f6477768db095d43a9676c9deb7be6a57ff64a61eec43e9aa7afabf4011。新增离线首跑 12 项观察符合计划，退出 0，错误流空，前后 30 件一致。核软件字典、错放同名件、纯路径判据和安装核回分支的源码。未执行 Linux 建目录、实际交付、实盘核回或受托启动。未重跑原验收，无接站、标签、工作件、签发、权限变更或删除 [C2829][C2830][C2831][C2832][C2833][C2834][C2835][C2838]。

本段 Codex 归一底单逐件区分前提与背景。扫描六组命令及新库和检查脚本直接调用，未覆盖解释器内部。文档门只按设计核显式绑定 [C2836][C2837][C2838]。

```claims
C2801 | sha | cl_mainline_coord_resume_20261226/takeover/JOIN_AND_ISSUE_29Q4_r2.md | 705e7e738491f79a0fadd573c05c9602c3d0eceb1bb743a84780d3db2bb64fb3
C2802 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_JOIN_AND_ISSUE_29Q4_r2.txt | 2630368c107fe5fd2e72543a049cfe0f9d8a4c74c7045459117fcc3dab899cc1
C2803 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2806 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2807 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/HANDOFF_HOST_29Q3.md | 85ff0816fe7a3cadd4bbf56a72e2385cdd6120afcd073210e7fb5c7c7f28ba71
C2808 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/CLAIMS_HANDOFF_HOST_29Q3.txt | 4ad5ebde3820ce5f607130c5237240e7c7f8cbcda5f4e1b1e0ad6e50651fba68
C2809 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/PORT_HOST_Q3.txt | dc213393ad1c680ddebfecedfba3343befcf550cc55e7b5b791c1dfc108a8828
C2810 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/HANDOFF_LIVE_CL812_29Q.md | 38e32b3a6031b9cd3a58e3f43c6947e0ddc07584bee20665b1a0921d5617c29b
C2811 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/CLAIMS_HANDOFF_LIVE_CL812_29Q.txt | 7f1e12420b103de9a8e3d1e916be6a90c845ff36a78e4da42042670d51498301
C2812 | sha | cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C2813 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C2814 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C2815 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/routes_q3.py | de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec
C2816 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/MANIFEST_Q2.json | 47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542
C2817 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/MODULES_Q2.sha256 | 09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f
C2818 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C2819 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/bounded_q.py | 12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3
C2820 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/linux_q.py | 462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa
C2821 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C2822 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/live_q2.py | 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d
C2823 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C2824 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C2825 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C2826 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/records/gate_first_tail.txt | d6437fb2c3aed96bdda553ab8a077a2399dae5137db4c4c60d084a52a5615a19
C2828 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/install_independent_q4.py | 8a8df1ed116e162fd35918a660d960abf42862f5c846c6b024a6fbd81e0bb673
C2829 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/check_install_q4.py | 7b961f6477768db095d43a9676c9deb7be6a57ff64a61eec43e9aa7afabf4011
C2830 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/PLAN_INSTALL_Q4.txt | 29a53b0cda5dfa5e5d99b77e2e938ca85d92cd5416b4d186e31b4dd2ab522a07
C2831 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/records/beforeInstall.txt | 63e8881069685d5f18b1d3b0b39ff8bef1a988d3e54404916c69961e13e54aec
C2832 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/records/afterInstall.txt | 63e8881069685d5f18b1d3b0b39ff8bef1a988d3e54404916c69961e13e54aec
C2833 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/records/installFirst.txt | 9951ab25911e1adae2e17e947ae0a391bb7549937628b889f2bf97fe2f6f7176
C2834 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/records/installErrors.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2835 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/records/statusInstall.txt | 13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354
C2836 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/records/ledgerInstall.txt | 9ef2ee9c9b32f13e15fe7c6057715d318e511c25edb4f75394f6eb5905e9d08e
C2837 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/auditInstall.py | e3a91da540977d439a2f33cf0f55fee81c7dce730b3d55395ee91b6548a73c7b
C2838 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/records/auditInstall.txt | 7917282c109d4a8751ea2c0ef5d2feb399ed97aab08c2b93e1921983385760b7
N01 | nocode | 当前没有可据以认定实装或实际核权完成的新现场证据。
```
