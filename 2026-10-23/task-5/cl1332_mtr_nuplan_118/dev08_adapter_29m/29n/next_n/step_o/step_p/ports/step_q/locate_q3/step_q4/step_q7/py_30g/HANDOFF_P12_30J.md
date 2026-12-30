# P12　30J NDPNet 单次余量与交还 [C6800][C6801]
Tier 1 - 原环境岗量，统筹独核，未作准入 [C6820][C6823]。
Action: none
台北 2026-12-30 13:30。第 12896 号内外实退，原共用短口已于 13:28:25 在本会话交还 [C6834][C6835][C6836][C6847]。

## 第 0 步　受理和时窗 [C6800][C6801][C6802][C6803]
按第七版双技能和 v4。相邻回执实有、末行 PASS、填时摘要和两份原摘要均核符。只接本单原版，本次第九号申请与旧时段分开，原计划引证仍供复用。原岗受理、只读、自身资源和留空要求与原脚本、上次演练无相反实证。未查进程或核其他作业 [C6820][C6821][C6822][C6824][C6825][C6858][C7012][C7013][C7014][C7015][C7190][C7191][C7179][C7180][C7193][C7194]。
台北 13:26:41 交口，发前按原单核十六件及两项计划标识。仅列原包装器编号，末号 12895，下一号 12896 未占。本单在本会话未见已发、在途或撤回。旧时窗未用。指令、首句、请求、包装器与接收器分别固定，原请求与包装器事后摘要相合 [C6805][C6806][C6826][C6827][C6828][C6829][C6830][C6831][C6832][C6833][C6845][C6846]。

## 1　原回执和可用量 [C6807][C6808][C6809]
- 台北 13:28:14 至 13:28:16，原包装器及 SSH 均退出 0，错误流空。采样截至 13:28:16.553298。外层 stdout.txt 摘要 d0f4b786752367625f4e6a5cc70bc94478279f9d36681f0e3a8b07710cbffaa0 [C6810][C6812][C6813][C6834][C6835][C6836][C6839][C6852][C6857]。
- 控制侧 raw_sha256 沿接收器的 projection_sha256，内层字段原值取 records/receive_30j.txt 第 42 行。有效额度、承诺与政策留空。三项计费为 inactive_report，外部约束未知 [C3733][C3734][C3735][C6837][C6838][C6842][C7107][C6443]。
- 可用内存 43875467264 字节，约 40.862 GiB，CPU 配额 24000000 微核，亲和集合 24 核，PID 余量 337765。home 余 193215156224 字节与 231133845 个节点，分配单位 4096 字节 [C6840][C6841][C6856][C6812]。
- 按原预算系统另留 8 GiB，增加一格 32 GiB 后余 925794304 字节，增加两格则差 33433944064 字节。均未扣除其他未体现增长。统筹按同代承诺、实际工作集、任务槽和增量复核，原时限不动 [C3740][C3741][C7096][C7097][C6843][C6844][C6824]。

## 2　验收计划 [C7105][C7111][C7108]
原程序、计划和预期不变，复用已留的两正十反。本次只核原请求一次的回执和量。脚本路径与摘要见末表，原输出 records/before_30j.txt 与 records/receive_30j.txt [C3732][C3733][C3739][C6858][C6805][C6806][C6808][C6809]。

|性质和脚本 [C7111]|预期及来源 [C7105]|须过 [C7108]|单字段须拒 [C7108]|
|---|---|---|---|
|分配单位 test.py [C7111]|正且相同 [C3732]|普通帧 [C7108]|只变末次单位 [C3732]|
|同卷余量 test.py [C7111]|同柄极小值 [C3732]|普通帧 [C7108]|只改余量 [C3736]|
|计费 test.py [C7111]|未知留空 [C3732]|项目未决帧 [C7108]|只填策略 [C3737]|
|原口 test.py [C7111]|同号同代 [C3733]|原号一致 [C7108]|只换编号 [C3738]|

## 3　前提文件和破坏性命令扫描 [C6814][C6815]
附 records/scan_30j.txt 原件，来源本会话第 37240 至 37330 行。调用 13、编辑 5、命令 15，分类交叠，未解析为零。四个命中事件为同一原口请求及命令、查阅模板和选行、扫描文字。未见删除或信号。原命令在底单第 24 行及 records/issued_30j.json。按原稿由 T5 送绝对路径，首句帮助丢弃，包装器按设计在本机留存并追加索引，未读索引 [C6848][C6849][C6850][C6851][C6821][C6828][C6807][C7106][C7189]。
原件在 T5/cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241，meta.json 第 1 至 10 行、request.txt 第 1 至 252 行、stdout.txt 第 1 行共 1096 字节、stderr.txt 空。LF 请求与 CRLF 存档分别核回。底单逐行标前提、节号、背景、工具。交接及文证门、摘要核回、扫描自身另列工具。并行保管工程另附底单。本单未据缺件作判断 [C6810][C6811][C6812][C6813][C6850][C6853][C6854][C6855][C6815]。

SUPERSEDED-OK OBSERVE_P12_ND_30J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6800]。
SUPERSEDED-OK CLAIMS_OBSERVE_P12_ND_30J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6801]。
SUPERSEDED-OK zero_slots_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6802]。
SUPERSEDED-OK zero_slots_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6803]。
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
SUPERSEDED-OK before_30j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6805]。
SUPERSEDED-OK before_30j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6806]。
SUPERSEDED-OK issued_30j.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6807]。
SUPERSEDED-OK receive_30j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6808]。
SUPERSEDED-OK receive_30j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6809]。
SUPERSEDED-OK meta.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6810]。
SUPERSEDED-OK stdout.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6812]。
SUPERSEDED-OK stderr.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6813]。
SUPERSEDED-OK receive.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7107]。
SUPERSEDED-OK resource_o.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6443]。
SUPERSEDED-OK P12_BUDGET_29N.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7096]。
SUPERSEDED-OK CLAIMS_P12_BUDGET_29N.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7097]。
SUPERSEDED-OK PLAN.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7105]。
SUPERSEDED-OK test.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7111]。
SUPERSEDED-OK first.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7108]。
SUPERSEDED-OK scan_30j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6814]。
SUPERSEDED-OK scan_30j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6815]。
SUPERSEDED-OK combined_29p.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C7106]。
SUPERSEDED-OK ssh_log.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7189]。
SUPERSEDED-OK request.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6811]。

```claims
C6800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30J.md | 6d4dad21557d52d4e3a4a59c0029b21faef2b3ed43668547044baf56aa1feeed
C6801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OBSERVE_P12_ND_30J.txt | 26b223363ae8821dbed12c9becde5357ddfdd04c69b8dbf8a3e25805b9c18e85
C6820 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30J.md | 5 | contains "第九号"
C6823 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30J.md | 8 | contains "核请求原摘要"
C6834 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 15 | contains "wrapper return observed= 0"
C6835 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 31 | contains "actual ssh return observed= 0"
C6836 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 45 | contains "13:28:16.553298"
C6847 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30j.txt | 47 | contains "05:28:25.936Z"
C6802 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_slots_j.py | eb78274927650799ee41a5874f75ca62c17316b2dc68bce7b5167fd36e35eb2e
C6803 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_slots_j.txt | 58d523fd20aa8dd51ed761b9bd240b1041c5ac10264831a2edec4b0be46a6540
C6821 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30J.md | 6 | contains "绝对路径"
C6822 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30J.md | 7 | contains "禁卡"
C6824 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30J.md | 42 | contains "新作业开始"
C6825 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_slots_j.txt | 4 | contains "RESULT: PASS"
C6858 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30j.txt | 152 | contains "2 accepted, 10 rejected"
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
C6805 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\before_30j.py | 19a0cafe0ca21c784ead2247999af961a33198ebc8eebd7f7b23df6b45da99ca
C6806 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30j.txt | 8a7b971d4b49727860f5e8f1e195a9c46562ee823a616f709dfbab8e5e6594fc
C6826 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30j.txt | 471 | contains "05:26:41.620Z"
C6827 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30j.txt | 58 | contains "bound files observed= 16"
C6828 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30j.txt | 151 | contains "nvidia-smi --help"
C6829 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30j.txt | 479 | contains "12895"
C6830 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30j.txt | 478 | contains "next observed= 12896"
C6831 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30j.txt | 482 | contains "only two plan references"
C6832 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30j.txt | 483 | contains "prior submit in session"
C6833 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30j.txt | 485 | contains "clock from signed window"
C6845 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 51 | contains "post C7106"
C6846 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 53 | contains "post C7189"
C6807 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\issued_30j.json | 165ab2be71ebecf90ffc803c0ddf79f72613e86353842debdd5b80b05fdbd056
C6808 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_30j.py | 166b9b2f65a0d3de1018cd3e9ade2c8437c9d7c271874848eea46e78407cf5ee
C6809 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 088f669f67189d4e57ba4d40dc1544a291ec6331ac61c52cf9d88aaf4bc3098c
C6810 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12896_10.4.42.241\meta.json | 612e031dd247dc828e5278c547778060483dfccfcb4bc48fd2f630e239448d5b
C6812 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12896_10.4.42.241\stdout.txt | d0f4b786752367625f4e6a5cc70bc94478279f9d36681f0e3a8b07710cbffaa0
C6813 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12896_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C6839 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 39 | contains "13:28:14"
C6852 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 28 | contains "error bytes observed= 0"
C6857 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 41 | contains "receiver outer observed= d0f4b786"
C3733 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9 | contains "raw_sha256"
C3734 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 45 | contains "projection_sha256=sha(raw)"
C3735 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 12 | contains "Control.raw_sha256"
C6837 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 42 | contains "receiver inner observed= 2d584d2f"
C6838 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 43 | contains "sample_only"
C6842 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 48 | contains "inactive_report"
C7107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c
C6443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40
C6840 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 46 | contains "24000000 24 337765 43875467264"
C6841 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 47 | contains "193215156224 231133845 4096"
C6856 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 56 | contains "GiB sample 40.862"
C3740 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 5 | contains "32 GiB"
C3741 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 6 | contains "8 GiB"
C7096 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C7097 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_BUDGET_29N.txt | f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7
C6843 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 49 | contains "925794304"
C6844 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 50 | contains "-33433944064"
C7105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312
C7111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\test.py | 5f0fba71a87241dd44b96b04b8b3d3026ee3b93abdc222ec8e87616ef3fb6274
C7108 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b
C3732 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 8 | contains "Expect two accepts and ten rejects"
C3739 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 18 | contains "2 accepted, 10 rejected"
C3736 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 14 | contains "synthetic rejected bad_room room"
C3737 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 15 | contains "synthetic rejected bad_policy volume"
C3738 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 17 | contains "synthetic rejected bad_number transport"
C6814 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_30j.py | c9cf1e7a20a6f74dd6944c5b8ca5e1df3c080ec301f56776e03529eb5c155c43
C6815 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30j.txt | de094d6a6052d9839cb2db4927d4515cb4203e916adbfdb62be5b1f13c8b09e3
C6848 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30j.txt | 43 | contains "SUMMARY 37240 37330"
C6849 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30j.txt | 44 | contains "FLAG lexical"
C6850 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30j.txt | 46 | contains "meta 1-10, request 1-252"
C6851 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30j.txt | 24 | contains "shell 37289"
C7106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C6811 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12896_10.4.42.241\request.txt | a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134
C6853 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 24 | contains "request copy CRLF SHA"
C6854 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 25 | contains "LF original SHA"
C6855 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30j.txt | 21 | contains "lines 1 bytes 1096"
```
