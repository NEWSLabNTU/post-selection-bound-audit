# P06　路径分量与点名软件清单候选验收 [C5000][C5032][C5059]
Tier 1 - 路径判断错误会误建目录，名单错误会误认部署。保留首证并按原静态稿核增量 [C5174][C5175][C5153]。
Action: none
台北 2026-12-29 10:05。沿第 07 版 research-core、research-analysis 及 v4。目录 T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i。原两笔已收。只备独立候选、原普通源和内存单改反例。无再接站、写站、软件包解压、数据访问、预约、评分或外部花费 [C27][C1800][C5000][C5020][C5030][C5032][C5059][C5174]。

## 0　依据及第零步 [C5000][C5020][C5030][C5032]
三份原令及对应回执均已核。两卷原帧报缺，软件只定位 15 件，未见与依赖说明相抵的实据。只沿原令保留独立证据，不视为新发权限。用 d03 的第 1696 至 1720 行及原程序普通模板交叉定位，不取配置所指实物 [C5001][C5006][C5021][C5023][C5031][C5034][C5171][C5172][C5173][C5161][C5162][C5150][C5151][C5152][C5155][C5156][C3206]。
待审 P06_PATHS_MANIFEST_29I.sh SHA-256 b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50 [C5060]。本计划填时摘要与相邻回执在第一次核验前记录，输出 records/verify_paths_i.txt [C5061][C1800][C5174]。

## 1　验收项目，同目录 [C5061][C5174]
P1　verify_paths_i.py SHA-256 2d9de9e32ce9d3dd5c775a0a460408c0eb418c3043c71d5ef953b84d8629ec68 [C5061]。正例为两原父、首笔控制根与原部署根。只将控制根指往包根必须拒。沿原目录职责核来源 [C4807][C5153][C5154][C5157][C5158][C5159][C5167]。
P2　verify_paths_i.py SHA-256 2d9de9e32ce9d3dd5c775a0a460408c0eb418c3043c71d5ef953b84d8629ec68 [C5061]。正例为原清单和 24 件逐名逐摘要原序相符，成员与首笔模板同。只改首件摘要或只删清单各拒 [C5150][C5155][C5156][C5040][C3206][C5168]。
P3　verify_paths_i.py SHA-256 2d9de9e32ce9d3dd5c775a0a460408c0eb418c3043c71d5ef953b84d8629ec68 [C5061]。正例为原只读入口、原解释器、分量不跟链接、软件只比摘要。只将读取改为读写或只允许跟随链接各拒 [C5000][C5030][C5163][C5164][C5165][C5169]。
P4　verify_paths_i.py SHA-256 2d9de9e32ce9d3dd5c775a0a460408c0eb418c3043c71d5ef953b84d8629ec68 [C5061]。正例为三处与软件分别回状态，手工区分缺项、非目录、权限和其他错误。只去掉软件核对函数即拒 [C5160][C5161][C5162][C5166][C5170]。

## 2　前提与扫描 [C1800][C5000]
第 0 节据三份文证及两次原行政核回。第 1 节据原部署字串、原软件模板及原核算和入口。仅编译、核静态调用并给纯分类函数传人工异常对象，不执行现场入口或重验历史项目。命令底单和扫描随本轮交接 [C5006][C5023][C5034][C5059][C5040][C5041][C5042][C5043][C5044][C4807][C3206][C5060][C5061]。
SUPERSEDED-OK P06_ENV_29H.in.json 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4807]。
SUPERSEDED-OK 01_s06_f3.in 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C3206]。
SUPERSEDED-OK disks06.py 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4606]。
SUPERSEDED-OK d03_scoring_r3.sh 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C5040]。
SUPERSEDED-OK prepare.py 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C5041]。
SUPERSEDED-OK desk.py 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C5042]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C5043]。
SUPERSEDED-OK make_deploy_r2.py 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C5044]。
```claims
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C5000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESUME_PRIMARY_29I_r2.md | 28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180
C5001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESUME_PRIMARY_29I_r2.txt | 97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460
C5006 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_i.txt | cf5eaaeb03806e46e070782ccb5616cdaf60c9dd80c75d8920d6a133221a4a54
C5020 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DISKS_ORDER_29I_r6.md | ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887
C5021 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DISKS_ORDER_29I_r6.txt | a65c301a08e8df7706253ba90bb879826d5902dca980497942cc45e0ca0e33b1
C5023 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_d.txt | 2091a755fe2640e0c1576084196a4d9621472f8a4e096402631e06a58ed1fb04
C5030 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_SOFTWARE_ORDER_29I_r2.md | d5900fb74b21034a5b0372bd162e8bdfbe2d15f7e6f9bd29fee7cf6b9706783a
C5031 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_SOFTWARE_ORDER_29I_r2.txt | ef60cb614b821faeb7726971ff6c64e39a39726df0e8f00d2ee1343d72e1df6e
C5032 | sha | T5\cl_mainline_coord_resume_20261226\takeover\dep29i\records\dep.txt | 4ecf1ce002c233b7230a677d0af90e6931d23abbfbd2345dd2e534fea49f52b7
C5034 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_s.txt | cf1f141e4e28be2b2a4079c50a7553da45f0346c473a93ec43d30730d5f156ac
C4807 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\P06_ENV_29H.in.json | 0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C5040 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230
C5041 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C5042 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C5043 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C5044 | sha | T5\cl1332_mtr_nuplan_118\exec\site241\make_deploy_r2.py | bfeb0086f8dbeca7a9a140b90976f000277a23437242ceb7659219506deeed56
C4606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C5059 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_i.txt | df34fe1bc41ffd070a7d449d2efd4f8c18e5254b7d4c339948cc70563893d518
C5060 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_PATHS_MANIFEST_29I.sh | b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50
C5061 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\verify_paths_i.py | 2d9de9e32ce9d3dd5c775a0a460408c0eb418c3043c71d5ef953b84d8629ec68
C5150 | line | T5\cl_mainline_coord_resume_20261226\takeover\dep29i\records\dep.txt | 13 | contains "manifest and 24 observed 25 expected 25"
C5151 | line | T5\cl_mainline_coord_resume_20261226\takeover\dep29i\records\dep.txt | 19 | contains "candidate list only observed 15 expected 15"
C5152 | line | T5\cl_mainline_coord_resume_20261226\takeover\dep29i\records\dep.txt | 28 | contains "STATIC ONLY"
C5153 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 44 | contains "子目录保留给原入口新建"
C5154 | line | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 6 | contains "mkdir /home/thsxw/cl829_mtr_scoring/site_20261225/r3"
C5155 | line | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 1696 | contains "bundle_s06/candidate_01/S03_INPUTS.json"
C5156 | line | T5\cl1332_mtr_nuplan_118\exec\site241\remote\d03_scoring_r3.sh | 1720 | contains "bundle_s06/candidate_01/wfledger/storage.py"
C5157 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 152 | contains "mkdir attempt"
C5158 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 23 | contains "m['resolved']==PARENTS[k]"
C5159 | line | T5\cl1332_mtr_nuplan_118\exec\site241\make_deploy_r2.py | 23 | contains "mkdir %s"
C5160 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 103 | contains "except (FileNotFoundError, NotADirectoryError)"
C5161 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_i.txt | 68 | contains "home_parent_missing"
C5162 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_i.txt | 73 | contains "software position observation POSITIONS_ONLY"
C5163 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_PATHS_MANIFEST_29I.sh | 50 | contains "os.stat(name, dir_fd=parent, follow_symlinks=False)"
C5164 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_PATHS_MANIFEST_29I.sh | 97 | contains "os.O_RDONLY"
C5165 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_PATHS_MANIFEST_29I.sh | 110 | contains "h.hexdigest() == pin"
C5166 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_PATHS_MANIFEST_29I.sh | 137 | contains "location(bundle, package)"
C5167 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\verify_paths_i.py | 108 | contains "P1 fixed routes"
C5168 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\verify_paths_i.py | 110 | contains "P2 exact ordered file and SHA pairs"
C5169 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\verify_paths_i.py | 124 | contains "P3 read only + no links"
C5170 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\verify_paths_i.py | 134 | contains "P4 separate results"
C5171 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_s.txt | 75 | contains "RESULT: PASS"
C5172 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_d.txt | 92 | contains "RESULT: PASS"
C5173 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_i.txt | 62 | contains "RESULT: PASS"
C5174 | line | T5\cl_mainline_coord_resume_20261226\takeover\RESUME_PRIMARY_29I_r2.md | 10 | contains "增量先定验收计划"
C5175 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_SOFTWARE_ORDER_29I_r2.md | 5 | contains "不因存在判定整包部署或可启动"
```
