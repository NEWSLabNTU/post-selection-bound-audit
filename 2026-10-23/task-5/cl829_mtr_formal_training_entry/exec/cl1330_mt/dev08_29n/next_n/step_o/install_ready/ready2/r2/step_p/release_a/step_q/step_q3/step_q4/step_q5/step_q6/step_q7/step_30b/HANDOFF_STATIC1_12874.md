# MTR 版本岗 CL149 原号单件独立核回 [C8155][C8156]
Tier 1 - 混用安装凭据会影响版本审核，保留原请求、四份原行政记录和独立核回 [C8155]。
Action: none

**只收静态安装**　#12874，STATIC1_ONLY。本目录 STATIC1_12874.json，SHA-256 7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f [C952]。主机软件在原号执行当时的回读相符。该记录不证明历史发行和进程装载，authorization 为假。仅供原审核方核对后续软件身份 [C870][C951][C8155]。

## 0　接单及矛盾核对 [C8155][C8156]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。第四版核对纪律沿用。已核安装原单及工程接续单的相邻回执、末行和填时后摘要。单件分开落位，原八件另有原证，环境岗执行后交还，版本岗只核同号本机原记录。各项与原单分工、交还及存档相合，未见支持相反事实的文件。未接站、重发、执行门或加载研究材料，未动旧件 [C7012][C930][C931][C932][C933][C937][C938][C939][C940][C941][C7814][C950][C951]。

## 1　验收计划与独核结论 [C947][C948]
- 本机 PLAN_RETURN74.md 6d153075e4807df641b15a140a808e7c591b490c8ccf98decd8ff7195b514853 [C947]，相邻回执及原门通过，三行含正常与单改拒例。沿原已验手例，未编辑原流。return74.py 4c533a8b1325ad831b50bf8f3c7b744843ccf6d37a12e4cca3b3ec1d95f1c664 [C946] 在命令底单第 39 项调用 route_7.readback 一次。本机退出零，原始 records/return74.txt 六十二行，含六十行观察与预期，包含文件身份和前后复核 [C870][C873][C874][C876][C948][C949][C951][C975][C976]。
- 台北二〇二六年十二月三十日 10:55:35 查原记录，原号时段 10:48:22 至 10:48:24。meta.json 第 1 至 10 行，内退零。外退零由原环境岗经统筹在本会话实名交还，摘录 records/returned_74.txt。外退未从内退或包装器末句推算 [C942][C950][C951][C7189]。
- 原命令据安装单第 5 行，从 T5 用 python -B cl131_post_seed2_tools/phase_b/ssh_log.py 和该行指定主机，经 --script 指向本单 C877 原绝对路径，--timeout 90。元记录证明主机、发送摘要与内退，发起端参数只述原单。request.txt 第 1 至 241 行，原口用 Windows 文本存档。本机从原 LF 请求推得的文本存档逐字相同，实际发送摘要与原 LF 一致，未改原件 [C8155][C7189][C877][C942][C943][C946][C951][C976]。
- 源、发布与请求按原单三项独立锁。stdout.txt 第 1 至 4 行与原定全文相同，stderr.txt 为空无行，两摘要与元记录一致。核对只及声明中的静态单件。后续每颗的独立审核、真实尝试、装载及原授权仍分开办理，未使用其它号 [C7936][C7937][C877][C878][C942][C944][C945][C951][C952][C870][C897]。

## 5　前提与破坏性命令扫描 [C974][C975][C976][C977]
本号用同批分节底单的第 0、1 节。首次扫描覆盖本会话本单第 1 至 61 项和同线程工具输入。原样随附 records/calls_b.json、scan_b.txt、premises_b.tsv，核回输出第 39 项，四件路径及行数附原扫描。另一项首错第 56 项保留，未参与本号结论。未发现新远端命令。扫描自己、后续文证与收尾由同批续段及下句补列 [C974][C975][C976][C977][C963][C1000][C1001][C1002][C1003]。
本稿、相邻 CLAIMS、records/handoff74.txt 为收尾文件。门前后摘要、门及其读取绑定项目由原文证工具记录。未做操作系统级追踪，工具运行库、既有技能及门内部按自身设计访问不逐列。本号四份行政件齐，无应有未见项。无新现场开销 [C05][C936][C941][C976]。

SUPERSEDED-OK gate_all.py 第七版既定本机文证门 [C05]。
SUPERSEDED-OK route_7.py 30A 指定的静态核对原函数 [C870]。
SUPERSEDED-OK PLAN_LINK7.md 原合成验收计划，只复用相关部分 [C873]。
SUPERSEDED-OK CLAIMS_PLAN_LINK7.txt 对应原计划回执 [C874]。
SUPERSEDED-OK verify_7.txt 原已验合成记录，不复跑 [C876]。
SUPERSEDED-OK INSTALL_CL149_7.sh 本号授权的原 LF 请求，仅作字节核回 [C877]。
SUPERSEDED-OK EXPECTED_7.txt 本号原预定标准输出 [C878]。
SUPERSEDED-OK CONTACT_7.json 原未发两颗接点说明 [C897]。
SUPERSEDED-OK ENGINEERING_PREP_30B.md 本次仅第一项 [C930]。
SUPERSEDED-OK CLAIMS_ENGINEERING_PREP_30B.txt 本次第一项原单回执 [C931]。
SUPERSEDED-OK ticket_b.py 本机原文证入口 [C936]。
SUPERSEDED-OK intake_74.py 本次接单核对 [C938]。
SUPERSEDED-OK intake_74.txt 本次接单核对原证 [C939]。
SUPERSEDED-OK record_74.py 只取本号原态 [C940]。
SUPERSEDED-OK record_74.txt 本号存档证据 [C941]。
SUPERSEDED-OK meta.json 本号交还的元记录 [C942]。
SUPERSEDED-OK request.txt 本号交还的原请求存档 [C943]。
SUPERSEDED-OK stdout.txt 本号交还的行政正文 [C944]。
SUPERSEDED-OK stderr.txt 本号交还的空错误流 [C945]。
SUPERSEDED-OK return74.py 本次静态验收程序 [C946]。
SUPERSEDED-OK PLAN_RETURN74.md 独立验收计划 [C947]。
SUPERSEDED-OK CLAIMS_PLAN_RETURN74.txt 计划相邻回执 [C948]。
SUPERSEDED-OK gate74.txt 计划原门输出 [C949]。
SUPERSEDED-OK returned_74.txt 仅本会话原号交还摘录 [C950]。
SUPERSEDED-OK return74.txt 本机独核输出 [C951]。
SUPERSEDED-OK STATIC1_12874.json 仅本号回核的安装引用 [C952]。
SUPERSEDED-OK verify_b.txt 原首次输出，仅作异常证据 [C963]。
SUPERSEDED-OK scan_b.py 首段扫描器 [C974]。
SUPERSEDED-OK calls_b.json 本单原始命令记录 [C975]。
SUPERSEDED-OK scan_b.txt 首段原扫描 [C976]。
SUPERSEDED-OK premises_b.tsv 首段前提底单 [C977]。
SUPERSEDED-OK scan39.py 续段扫描器 [C1000]。
SUPERSEDED-OK calls39.json 批准后原命令记录 [C1001]。
SUPERSEDED-OK scan39.txt 续段原扫描 [C1002]。
SUPERSEDED-OK premises39.tsv 续段前提底单 [C1003]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单沿用第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单第七版发行依据 [C7013]。
SUPERSEDED-OK ssh_log.py 仅限原行政记录格式和双退区分 [C7189]。
SUPERSEDED-OK HANDOFF_RB_12867.md 既有八件只认静态回执 [C7814]。
SUPERSEDED-OK cl149_gate.py 本单指定待审源码，保留原字节 [C7936]。
SUPERSEDED-OK PUBLICATION_6.json 指定待审声明，不据此认定授权 [C7937]。
SUPERSEDED-OK P06_CL149_INSTALL_30A.md 本号仅第七行原版本岗核回 [C8155]。
SUPERSEDED-OK CLAIMS_P06_CL149_INSTALL_30A.txt 本号相邻回执 [C8156]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C873 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\PLAN_LINK7.md | 561eaa564061a12897f5dc1aa188ff85e4b4fe140d1e790d663f0f7de96d9f4d
C874 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\CLAIMS_PLAN_LINK7.txt | e58052d672a051285362d26b1c914d5e648e06ddfa5bbea9040fa47446d43407
C876 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\verify_7.txt | bfb640a7ad0ab634b64a2fccd582ab54cc32e08a994f48ee51e2678c5cd269b1
C877 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh | 6ca67fdfbe35ec9df901677704e89c5823699c6914c32301e565b98e6ee5694e
C878 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\EXPECTED_7.txt | e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836
C897 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\CONTACT_7.json | 0b34af9cdd2d173a3459413991bbcf964082907416358dce3fb4efc2f01fbb44
C930 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ENGINEERING_PREP_30B.md | b15fe7c166ef0deacb9513308c6442f218681a38ea9e9da34a9e7138d551dbd8
C931 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ENGINEERING_PREP_30B.txt | 00350c1da232144a260c961a9df6ef024281d03f2a64844348daa44b3f1fae9e
C932 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\intake_30b.py | b3b1ff79cdfca1c2293278109d32db772b74c0715871b53b2e2e5a1ec590809f
C933 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\intake_30b.txt | 907b6db522c905048f894f188dacdb6cdd35ac9e51f5d09d891f9b86c15415d0
C936 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\ticket_b.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C937 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\basis_b.txt | 83d5e4d7d7d13a26bbaf53d70aa58f9d39859d124c7b534831acf4e7edbbb062
C938 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\intake_74.py | 5a2981914fe130e2f38ce9678ce4af688dfdf0227134daf0faf185bf65b0fc79
C939 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\intake_74.txt | 70c7eb8b9967c9d6ead728f50d2510aadcec1f70096afa365eca548b05c72bfa
C940 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\record_74.py | fa190616842acd3c95b8917be33e4e84d293f6a4cc12e25d940a575c553e1cf2
C941 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\record_74.txt | 0fd457c76b34d9e7a0623b2971c05fd598ab0a6c27723b14680e1fc7e80c1a2d
C942 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12874_10.4.42.241\meta.json | de34b829e43d88e854c6ba1c388cc1244f7c944adca1e04036d3501c5a64dfde
C943 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12874_10.4.42.241\request.txt | f2cbc46ac95e503f2825b345ef1982ba6c1c86b37e3acd2a6186bca696957fe5
C944 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12874_10.4.42.241\stdout.txt | e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836
C945 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12874_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C946 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\return74.py | 4c533a8b1325ad831b50bf8f3c7b744843ccf6d37a12e4cca3b3ec1d95f1c664
C947 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\PLAN_RETURN74.md | 6d153075e4807df641b15a140a808e7c591b490c8ccf98decd8ff7195b514853
C948 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\CLAIMS_PLAN_RETURN74.txt | 9fe131ebf1f30b46fc7a9947417205154b4dcac0ed7d6cbf9967cbabe7b2253c
C949 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\gate74.txt | 5493a8f07ec4b29a1e72e35721d078016b502a3c0cba9d30739ddeda72b94426
C950 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\returned_74.txt | fc9baffb129c2cfa488db250bca9c80061b5bb585ba2322a064e9c0f7fa59bd2
C951 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\return74.txt | ac3f0981a3a97b9a321c30202a76e5047e74fc51cb5dd84bc28377488d32bc5c
C952 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\STATIC1_12874.json | 7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f
C963 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\verify_b.txt | 8dd7d479ca80f501bfcc02126d8249378b55acf699d09a7ecce226d607eecbd5
C974 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\scan_b.py | 13a954a4d158b08f313ab2cd965af120da8f053ddfd7b004a9ee8f0601029124
C975 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\calls_b.json | 2ac6071139b3d01311d065212a417d913af2349f4123b911e3ba32024a12c3a8
C976 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\scan_b.txt | dd62b5da1229629b68055f56b41f0d5e2ffffa738c005bed898f7b3a0faf917f
C977 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\records\premises_b.tsv | c147ef033be64f948873ba54e1289bd4c87f221264786974f7fee90a9363dc84
C1000 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\scan39.py | 8d2e63dbdb2883dbb98b08330da4e761c3d006764e36c292832ff93533be1ee9
C1001 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\calls39.json | 85852566b6ba16b6328c2f847d627e1f2ac7267e05d36851639385f039aa8fd3
C1002 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\scan39.txt | b639d52855e1c765c0aa9b62255a8f6327535f999f74a9b1a373a7aed0f92580
C1003 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\records\premises39.tsv | e27574d282099b13984e19435e0cfaaaa34a16eee5cf4eeebdda41dbda037b29
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7814 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\HANDOFF_RB_12867.md | 6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39
C7936 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\cl149_gate.py | 04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14
C7937 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\PUBLICATION_6.json | 87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a
C8155 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL149_INSTALL_30A.md | 9584d1df318e7a28eceb72cf368bbb8c6fc56ab034a9f3dd0e43125c4d826afc
C8156 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CL149_INSTALL_30A.txt | 23b636899d57508a0869ef19b95cebadeef77c837fd68be38527a0f78114b59d
```
