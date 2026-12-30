# P12　30H NDPNet 单次余量与交还 [C5700][C5701]
Tier 1 - 原环境岗量，统筹独核，未作准入 [C5720][C5723]。
Action: none
台北 2026-12-30 12:21。第 12890 号内外实退，原共用短口已于 12:17:02 在本会话交还 [C5734][C5735][C5736][C5747]。

## 第 0 步　受理和时窗 [C5700][C5701][C5702][C5703]
按第七版双技能和 v4。相邻回执实有、末行 PASS、填时摘要和两份原摘要均核符。只接修订版，本次新号申请与旧时段分开，原计划引证仍供复用。原岗受理、只读、自身资源和留空要求与原脚本、上次演练无相反实证。未查进程或核其他作业 [C5720][C5721][C5722][C5724][C5725][C5758][C7012][C7013][C7014][C7015][C7190][C7191][C7179][C7180][C7193][C7194]。
台北 12:14:54 交口，发前按原单核十六件及两项计划标识。仅列原包装器编号，末号 12889，下一号 12890 未占。本单在本会话未见已发、在途或撤回。旧时窗未用。指令、首句、请求、包装器与接收器分别固定，原请求与包装器事后摘要相合 [C5704][C5705][C5726][C5727][C5728][C5729][C5730][C5731][C5732][C5733][C5745][C5746]。

## 1　原回执和可用量 [C5706][C5707][C5708]
- 台北 12:16:16 至 12:16:18，原包装器及 SSH 均退出 0，错误流空。采样截至 12:16:18.491425。外层 stdout.txt 摘要 9c868a1456f9e6792a11a00f1aa7d662579e3239fddf1339e848a6a5e9a59cc1 [C5709][C5711][C5712][C5734][C5735][C5736][C5739][C5752][C5757]。
- 控制侧 raw_sha256 沿接收器的 projection_sha256，内层字段原值取 records/receive_30h.txt 第 42 行。有效额度、承诺与政策留空。三项计费为 inactive_report，外部约束未知 [C3733][C3734][C3735][C5737][C5738][C5742][C7107][C6443]。
- 可用内存 60018995200 字节，约 55.897 GiB，CPU 配额 24000000 微核，亲和集合 24 核，PID 余量 337765。home 余 193683042304 字节与 231134661 个节点，分配单位 4096 字节 [C5740][C5741][C5756][C5711]。
- 按原预算系统另留 8 GiB，增加一格 32 GiB 后余 17069322240 字节，增加两格则差 17290416128 字节。均未扣除其他未体现增长。统筹按同代承诺、实际工作集、任务槽和增量复核，原时限不动 [C3740][C3741][C7096][C7097][C5743][C5744][C5724]。

## 2　验收计划 [C7105][C7111][C7108]
原程序、计划和预期不变，复用已留的两正十反。本次只核原请求一次的回执和量。脚本路径与摘要见末表，原输出 records/before_30h.txt 与 records/receive_30h.txt [C3732][C3733][C3739][C5758][C5704][C5705][C5707][C5708]。

|性质和脚本 [C7111]|预期及来源 [C7105]|须过 [C7108]|单字段须拒 [C7108]|
|---|---|---|---|
|分配单位 test.py [C7111]|正且相同 [C3732]|普通帧 [C7108]|只变末次单位 [C3732]|
|同卷余量 test.py [C7111]|同柄极小值 [C3732]|普通帧 [C7108]|只改余量 [C3736]|
|计费 test.py [C7111]|未知留空 [C3732]|项目未决帧 [C7108]|只填策略 [C3737]|
|原口 test.py [C7111]|同号同代 [C3733]|原号一致 [C7108]|只换编号 [C3738]|

## 3　前提文件和破坏性命令扫描 [C5713][C5714]
附 records/scan_30h.txt 原件，来源本会话第 35730 至 35888 行。调用 22、编辑 8、命令 24，分类交叠，未解析为零。八个命中事件为同一原口请求及命令、查阅模板和选行、扫描文字。未见删除或信号。原命令在底单第 25 行及 records/issued_30h.json。按原稿由 T5 送绝对路径，首句帮助丢弃，包装器按设计在本机留存并追加索引，未读索引 [C5748][C5749][C5750][C5751][C5721][C5728][C5706][C7106][C7189]。
原件在 T5/cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241，meta.json 第 1 至 10 行、request.txt 第 1 至 252 行、stdout.txt 第 1 行共 1096 字节、stderr.txt 空。LF 请求与 CRLF 存档分别核回。底单逐行标前提、节号、背景、工具。交接及文证门、摘要核回、扫描自身另列工具。并行保管工程另附底单。本单未据缺件作判断 [C5709][C5710][C5711][C5712][C5750][C5753][C5754][C5755][C5714]。

SUPERSEDED-OK OBSERVE_P12_ND_30H_r2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5700]。
SUPERSEDED-OK CLAIMS_OBSERVE_P12_ND_30H_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5701]。
SUPERSEDED-OK zero_30h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5702]。
SUPERSEDED-OK zero_30h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5703]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK P12_HOME_OBSERVE_29O_r2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7190]。
SUPERSEDED-OK CLAIMS_P12_HOME_OBSERVE_29O_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7191]。
SUPERSEDED-OK HANDOFF_PORT_118.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7179]。
SUPERSEDED-OK CLAIMS_HANDOFF_PORT_118.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7180]。
SUPERSEDED-OK PRIMARY_RUNWAY_29Q.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7193]。
SUPERSEDED-OK CLAIMS_PRIMARY_RUNWAY_29Q.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7194]。
SUPERSEDED-OK before_30h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5704]。
SUPERSEDED-OK before_30h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5705]。
SUPERSEDED-OK issued_30h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5706]。
SUPERSEDED-OK receive_30h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5707]。
SUPERSEDED-OK receive_30h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5708]。
SUPERSEDED-OK meta.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5709]。
SUPERSEDED-OK stdout.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5711]。
SUPERSEDED-OK stderr.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5712]。
SUPERSEDED-OK receive.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7107]。
SUPERSEDED-OK resource_o.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6443]。
SUPERSEDED-OK P12_BUDGET_29N.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7096]。
SUPERSEDED-OK CLAIMS_P12_BUDGET_29N.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7097]。
SUPERSEDED-OK PLAN.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7105]。
SUPERSEDED-OK test.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7111]。
SUPERSEDED-OK first.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7108]。
SUPERSEDED-OK scan_30h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5713]。
SUPERSEDED-OK scan_30h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5714]。
SUPERSEDED-OK combined_29p.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C7106]。
SUPERSEDED-OK ssh_log.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7189]。
SUPERSEDED-OK request.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5710]。

```claims
C5700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30H_r2.md | 7b193548bd70c6355d0e20dfb8b75db860530b9ca3b731fd662ce6855e60cb94
C5701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OBSERVE_P12_ND_30H_r2.txt | c0b6cb09aed9f75ed26e5069c284645c27390e3f0d19a26c3b824b94ac704462
C5720 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30H_r2.md | 5 | contains "一小时内单独执行"
C5723 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30H_r2.md | 8 | contains "成功即先回实量"
C5734 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 15 | contains "wrapper return observed= 0"
C5735 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 31 | contains "actual ssh return observed= 0"
C5736 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 39 | contains "'n': 12890"
C5747 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30h.txt | 37 | contains "RETURNED 35800"
C5702 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_30h.py | b8f1317150e9f882d0957829f801e05e433a38fea27ab90c94103a0f46a05daf
C5703 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_30h.txt | c1e1935c15115ac6031093d6459a99c60b5a3799bc64833c1cabcc679b161446
C5721 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30H_r2.md | 6 | contains "combined_29p.sh"
C5722 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30H_r2.md | 7 | contains "不明计费保留未知"
C5724 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30H_r2.md | 42 | contains "不改变任务时限"
C5725 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_30h.txt | 4 | contains "RESULT: PASS"
C5758 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30h.txt | 152 | contains "2 accepted, 10 rejected"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7190 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_HOME_OBSERVE_29O_r2.md | d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40
C7191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_HOME_OBSERVE_29O_r2.txt | fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723
C7179 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\HANDOFF_PORT_118.md | 29c841fa97505df540a4ea5bdd876c7dc7d56fb9794a9f89ceb813127a99fe68
C7180 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\CLAIMS_HANDOFF_PORT_118.txt | 24588058e14a8e8b4508167faaee852f030dcb0bc466959c9c40a18f12d85cfd
C7193 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_RUNWAY_29Q.md | 7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e
C7194 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_RUNWAY_29Q.txt | 96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84
C5704 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\before_30h.py | bcbba6c22fc29d1c5f1e5a5ce0f2a1c037a445f2e37841ecb631f3b7a421e7bc
C5705 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30h.txt | 9b302d1ce3a476678a4e93c9a0aac919765309de49994e290d769fdf63dea884
C5726 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_30h.txt | 72 | contains "04:14:54.402Z"
C5727 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30h.txt | 58 | contains "bound files observed= 16"
C5728 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30h.txt | 151 | contains "nvidia-smi --help"
C5729 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30h.txt | 153 | contains "12888, 12889"
C5730 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30h.txt | 478 | contains "next observed= 12890"
C5731 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30h.txt | 481 | contains "only two plan references"
C5732 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30h.txt | 482 | contains "prior submit in session observed= []"
C5733 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30h.txt | 484 | contains "clock from signed window observed= True"
C5745 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 51 | contains "post C7106 observed"
C5746 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 53 | contains "post C7189 observed"
C5706 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\issued_30h.json | 5108a1dbecb3e8b8261a6d4d475d3e28217e26e2184d1dde05c9cea436a2c497
C5707 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_30h.py | 8d408342eb6ba5d6b7e352ca74de73a209d07ea5397284e545ae5496566718d3
C5708 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | eddf14399e0949606d4175937cf51b58ce43bce2407d37c065a2351962fd5f3a
C5709 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12890_10.4.42.241\meta.json | 29c5a13081a7f2dae2fc6a57103d03ffa369522f73227ef1e55932fd613c4a3d
C5711 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12890_10.4.42.241\stdout.txt | 9c868a1456f9e6792a11a00f1aa7d662579e3239fddf1339e848a6a5e9a59cc1
C5712 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12890_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C5739 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 45 | contains "12:16:18.491425"
C5752 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 28 | contains "error bytes observed= 0"
C5757 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 41 | contains "receiver outer observed= 9c868a14"
C3733 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9 | contains "raw_sha256"
C3734 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 45 | contains "projection_sha256=sha(raw)"
C3735 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 12 | contains "Control.raw_sha256"
C5737 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 42 | contains "receiver inner observed= ad8d93e9"
C5738 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 43 | contains "sample_only"
C5742 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 48 | contains "inactive_report"
C7107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c
C6443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40
C5740 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 46 | contains "24000000 24 337765 60018995200"
C5741 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 47 | contains "193683042304 231134661 4096"
C5756 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 56 | contains "GiB sample 55.897"
C3740 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 5 | contains "32 GiB"
C3741 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 6 | contains "8 GiB"
C7096 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C7097 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_BUDGET_29N.txt | f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7
C5743 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 49 | contains "17069322240"
C5744 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 50 | contains "-17290416128"
C7105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312
C7111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\test.py | 5f0fba71a87241dd44b96b04b8b3d3026ee3b93abdc222ec8e87616ef3fb6274
C7108 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b
C3732 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 8 | contains "Expect two accepts and ten rejects"
C3739 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 18 | contains "2 accepted, 10 rejected"
C3736 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 14 | contains "synthetic rejected bad_room room"
C3737 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 15 | contains "synthetic rejected bad_policy volume"
C3738 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 17 | contains "synthetic rejected bad_number transport"
C5713 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_30h.py | d87904e0343ad1d0c095ff93b893bf92332f061cd733c9688f849b749fa317ee
C5714 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30h.txt | 96ea7db639e6db3360b598c475dc7e13173bf136a291986654a9f8f279a62230
C5748 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30h.txt | 67 | contains "SUMMARY 35730 35888"
C5749 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30h.txt | 68 | contains "FLAG lexical occurrences only"
C5750 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30h.txt | 70 | contains "meta 1-10, request 1-252"
C5751 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30h.txt | 25 | contains "shell 35777"
C7106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C5710 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12890_10.4.42.241\request.txt | a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134
C5753 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 24 | contains "request copy CRLF SHA"
C5754 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 25 | contains "LF original SHA"
C5755 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30h.txt | 21 | contains "lines 1 bytes 1096"
```
