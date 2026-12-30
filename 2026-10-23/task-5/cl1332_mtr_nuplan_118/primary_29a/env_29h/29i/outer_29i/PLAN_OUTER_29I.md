# P06　包外四模块静态定位增量验收 [C5700][C5701]
Tier 1 - 错认软件来源会污染独立参考。只核静态候选和收件边界，实际发送另令 [C5730][C5731][C5732]。
Action: none
台北 2026-12-29 10:36。第 07 版 research-core、research-analysis 及核对纪律 v4 全文。目录 T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i。仅限本机普通源码和虚构对象，不接站，不取业务输入或凭证，不接真值、评分、服务、安装、发布或付费调用 [C27][C1800][C4038][C5730]。

## 0　第零步 [C5700][C5701][C5703][C5704]
先核相邻文证及填时后摘要，共用条款和本岗第 1 项的 17 件已核，未见抵触。双卷原证及独立余量判断照旧。只读指定历史检查程序原文，有主机、解释器及部分库的既有约束可复用。四个外部模块没有由这些原件唯一确定的部署字节 [C5733][C5734][C5755][C5756][C5757][C4063][C4460][C4461][C5737]。
请求 P06_OUTER_29I.sh ecac1d6bb6e00bc26b57cc259d5232e9f2d541f8fdccb12f31eeb6085da8539a [C5705]，接收程序 receive_outer.py 8b0f3879a437c52111953e6dc3da3ea955f5ddf8b38f65aaa5dbaa51ab00ab1f [C5706]。静核外壳，提取原请求正文仅给内存文件系统。固定本计划填时摘要及相邻回执后首次运行，输出 records/accept_outer.txt。预置 22 个内存布局与故障情形、7 个通道反例及 8 个帧反例 [C5730][C5747][C5749][C5752][C5753][C5754][C5758]。

## 1　验收计划 [C5707][C5731]
R1　accept_outer.py SHA-256 48044d394e3a10b553402fa93fa5fb000c7bc2cca3834edd9c4320450e34c6e3 [C5707]。正例沿原两个搜索根、四个模块与解释器。各有普通文件和包入口两种形式，合计 16 个候选。仅改一个根、添一次列举、添一次业务导入或改为读写，逐项应拒绝 [C5731][C5735][C5736][C5739][C5740][C5747][C5748]。
R2　accept_outer.py SHA-256 48044d394e3a10b553402fa93fa5fb000c7bc2cca3834edd9c4320450e34c6e3 [C5707]。正例分别为普通模块、包入口及嵌套包，均须唯一定位并核同一父包。只缺一件、添同名字节副本、添另一入口形式、移动子模块或把父包改成文件，均在读正文前拒绝 [C5731][C5736][C5738][C5742][C5743][C5749]。
R3　accept_outer.py SHA-256 48044d394e3a10b553402fa93fa5fb000c7bc2cca3834edd9c4320450e34c6e3 [C5707]。正例逐段用目录句柄且只读单链接常规源码。只改根、父级或末级为链接，改一个文件为特殊文件，改变一个硬链接数、文件身份或根身份造成冲突，分别拒绝，不取正文 [C5731][C5739][C5740][C5741][C5750]。
R4　accept_outer.py SHA-256 48044d394e3a10b553402fa93fa5fb000c7bc2cca3834edd9c4320450e34c6e3 [C5707]。正例只开四个文件一次，校验原位置、大小与逐字节摘要，包括空包入口和跨块文件。仅改长度、打开后身份、修订时间、目录、原缺位或读取权限，逐一拒绝，不交部分结果 [C5731][C5744][C5749][C5751]。
R5　accept_outer.py SHA-256 48044d394e3a10b553402fa93fa5fb000c7bc2cca3834edd9c4320450e34c6e3 [C5707]。同一虚构回执和完整双流须通过。只改元记录摘要、编号、原请求、请求记录、任一流或时窗则拒绝，防止异号混用 [C5731][C5745][C5752]。
R6　accept_outer.py SHA-256 48044d394e3a10b553402fa93fa5fb000c7bc2cca3834edd9c4320450e34c6e3 [C5707]。原帧只可出静态来源。仅换来源、删末件、换根类型、改父包归属、字节数、摘要格式、增加字段或改变退码，各自须拒绝。只随模拟通道重算受影响的外层摘要，防止自洽错帧冒充成功 [C5731][C5732][C5745][C5746][C5753]。

## 2　前提与扫描 [C1800][C5700]
第 0 节用原派单、相邻文证和行政记录。第 1 节用原搜索根、包外名单、见证程序及本轮新件。原部署清单、双卷和软件位置观察均不重验。扫描与原证随交接附，未对站端操作 [C5703][C5704][C4607][C3201][C5705][C5706][C5707][C5730]。
SUPERSEDED-OK runtime06.py 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4607]。
SUPERSEDED-OK witness.py 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C3201]。
SUPERSEDED-OK request_r2.sh 只按新单第 1 项指定的历史版本核既有声明，不运行 [C4416]。
```claims
C5700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96
C5701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NEXT_RUNTIME_PRIMARY_29I.txt | b6892363d3d72a8c12b93ac5d68296b3fcce51341115511f897504a50ec3f72b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4063 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C4438 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind_admin29i.txt | ccfe6a630607f4dc2787e9b465bc03013f94d0485e60e867337276109845085d
C4460 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_COMPONENTS_29I.md | a0027dae60e89beec915b34fc56154e6f505df6ce7c181379ecf8a2c5611a135
C4461 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt | 591937afcb76817e0c7f0c6b0ce799fd132aec7c0ae6a259c80680844f9495e6
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C4477 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C5703 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\step0_outer.py | da4ab8f48687a5496925987ba38e995eb011548aec20615172f94c9a78f5c8e3
C5704 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\step0_outer.txt | 77710b277f298f9cb93453ddb348fd94e3f51b6ef1f17382896ace9e373c95be
C5705 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\P06_OUTER_29I.sh | ecac1d6bb6e00bc26b57cc259d5232e9f2d541f8fdccb12f31eeb6085da8539a
C5706 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\receive_outer.py | 8b0f3879a437c52111953e6dc3da3ea955f5ddf8b38f65aaa5dbaa51ab00ab1f
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C5707 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\accept_outer.py | 48044d394e3a10b553402fa93fa5fb000c7bc2cca3834edd9c4320450e34c6e3
C5730 | line | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | 4 | contains "增量先固定计划"
C5731 | line | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | 5 | contains "只静态核候选位置、大小及软件字节身份"
C5732 | line | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | 5 | contains "不能用单次环境观察自签"
C5733 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\step0_outer.txt | 8 | contains "scope matches observed 17 expected 17"
C5734 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\records\step0_outer.txt | 73 | contains "RESULT: PASS"
C5735 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 15 | contains "cl131/formal_s20261007/code"
C5736 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 21 | contains "cl131.common"
C5737 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_COMPONENTS_29I.md | 18 | contains "未证明文件实址或字节"
C5738 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 38 | contains "PathFinder.find_spec"
C5739 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\P06_OUTER_29I.sh | 8 | contains "os.O_NOFOLLOW"
C5740 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\P06_OUTER_29I.sh | 9 | contains "os.O_RDONLY"
C5741 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\P06_OUTER_29I.sh | 54 | contains "s.st_nlink == 1"
C5742 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\P06_OUTER_29I.sh | 80 | contains "AMBIGUOUS"
C5743 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\P06_OUTER_29I.sh | 82 | contains "PARENT"
C5744 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\P06_OUTER_29I.sh | 104 | contains "revision(os.fstat(src))"
C5745 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\receive_outer.py | 38 | contains "def receive("
C5746 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\receive_outer.py | 80 | contains "STATIC_SOURCES_ONLY"
C5747 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\accept_outer.py | 120 | contains "R1 shell"
C5748 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\accept_outer.py | 148 | contains "R1 finite source candidates"
C5749 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\accept_outer.py | 240 | contains "'valid_nested','SOURCE_BYTES'"
C5750 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\accept_outer.py | 243 | contains "'link_parent','LINK'"
C5751 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\accept_outer.py | 246 | contains "'late','CHANGED'"
C5752 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\accept_outer.py | 264 | contains "'number',102,'channel'"
C5753 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\accept_outer.py | 272 | contains "'missing','incomplete'"
C5754 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 39 | contains "第一次运行前记下计划的摘要"
C5755 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | 132 | contains "home deficit bytes 5944422400"
C5756 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 60 | contains "newslab-server-241"
C5757 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\bind_admin29i.txt | 68 | contains "previous numpy version observed True"
C5758 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\accept_outer.py | 283 | contains "(22,7,8)"
```
