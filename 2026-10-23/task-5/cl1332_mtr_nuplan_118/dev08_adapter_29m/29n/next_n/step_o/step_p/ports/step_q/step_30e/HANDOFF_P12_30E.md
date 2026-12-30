# P12　30E 新作业开始后的资源帧与交口 [C3900][C3901]
Tier 1 - 供统筹复核 NDPNet 本轮并行预算，限同次测量。没有作业许可 [C3952][C3953]。
Action: none
台北 2026-12-30 11:16。第 12879 号已实退，短口已交还。原会话先报测量，后附本件 [C3960][C3966][C3967][C3977]。

## 第 0 步　派发、时窗与既有凭据 [C3900][C3901][C7012][C7013]
按第七版 research-core、research-analysis 及核对纪律 v4，先核相邻回执存在、末行 PASS、所记填时摘要、收到的两件摘要。核本单十六份绑定文件，含四组原件与回执。两个计划标识单列。第 44 行指向原手例，另据第 5、42 行授权本轮独立观察，旧号和旧时窗均未沿用。统筹指定环境原岗测量、统筹独核。核对该分工、只读范围、原程序、接收器及前次合成，未见与派发理由相反的原证。未查正在运行的作业 [C3902][C3903][C3904][C3905][C3950][C3951][C3952][C3954][C3955][C3956][C3986][C3987][C3988][C7014][C7015][C7179][C7180][C7190][C7191][C7193][C7194][C7096][C7097]。
本会话台北 11:12:40 接实名交口，统筹已告知前号实退。发前仅列原口编号，末号 12878，未开前号或他岗日志。依据交接、编号和本岗记录未见同笔在途、已用或撤回。在一小时内以 T5 为工作目录，按原包装器和绝对路径只送一次。第一句仅取帮助后丢弃，未用卡或读取其他账户、作业与研究输入 [C3959][C3957][C3989][C3990][C3958][C3950][C3905][C7106][C7189][C3906][C3978][C3981]。

## 1　实测和交还 [C3906][C3907][C3908]
- 台北 2026-12-30 11:14:02 至 11:14:03。第 12879 号，包装器退出 0，SSH 实退 0，错误流空。原时窗、命令、请求、元记录与终端回显均核合。11:14:23 在本会话报实量并交还 [C3961][C3962][C3965][C3966][C3967][C3971][C3976][C3977][C3960][C3909]。
- 原证目录 T5/cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241。meta.json 第 1 至 10 行，request.txt 第 1 至 252 行，stdout.txt 第 1 行共 1096 字节，stderr.txt 空。原命令在 records/issued_30e.json 与命令底单第 22 行。combined_29p.sh 的 LF 原件和 Windows CRLF 留档逐项分核 [C3909][C3910][C3911][C3912][C3982][C3983][C3984][C3985][C7106][C3963][C3964][C3906][C3978]。
- 外层原流摘要为 eb0776eb9e4aa0c7ee06d042e4d84d32862aa6c9664d8dafeddb078d5450e77b [C3911][C3968]。预算控制的 raw_sha256 取 receive.py 的 projection_sha256，内层原值在 records/receive_30e.txt 第 42 行。采样结束 1798600443837710465 纳秒。按这一代原号与原帧交统筹复核，保持既有任务时限 [C3969][C3991][C3733][C3734][C3735][C7107][C3908][C3987]。
- CPU 配额 24000000 微核，亲和集合 24 核，PID 余量 337765，可用内存 43167801344 字节。仅按新增一格原预算 32 GiB、系统另留 8 GiB 计，尚余 218128384 字节，约 0.203 GiB。此处未重复扣除已在读数中体现的占用。仍须扣减其他已承诺且尚未体现的增长，并复核当次实际需求和任务槽。未作准入判定 [C3972][C3975][C3740][C3741][C7096][C7097][C3953]。
- home 同一目录句柄可用 193688055808 字节和 231134696 个节点，分配单位 4096 字节。三类均为 inactive_report，候选量与盘面相同。policy、effective_quota、commitments 均空，外部约束未知。统筹可用同代原证在原锁内接 choose_29q，未代填承诺或分配额度 [C3970][C3973][C3974][C3911][C7107][C6443][C9207][C3952][C3953]。

## 2　验收计划与原证复用 [C7105][C7111][C7108]
沿原计划第八、九行，完整脚本路径和 SHA-256 见文末。手例两正十反的首次输出照用，未重跑。逐值实收由 receive_30e.py 完成，程序和原件前后摘要核回 [C3732][C3733][C3739][C4812][C4813][C3956][C3907][C3908][C3977]。

|性质及脚本 [C7111]|预期及来源 [C7105]|须过的用例 [C7108]|单字段须拒 [C7108]|
|---|---|---|---|
|分配单位 test.py [C7111]|正且同一 [C3732]|普通帧 [C7108]|末次单位变动 [C3732]|
|同卷余量 test.py [C7111]|同柄极小值相符 [C3732]|普通帧 [C7108]|单改余量 [C3736]|
|计费边界 test.py [C7111]|未知留空 [C3732]|项目未决帧 [C7108]|填入策略 [C3737]|
|原口身份 test.py [C7111]|同号同代 [C3733]|原号一致 [C7108]|换成他号 [C3738]|

## 3　前提文件与破坏性命令扫描 [C3913][C3914][C3915][C3916]
自用 Codex 扫描只读本会话第 34421 至 34495 行，逐件标明前提与陈述节号、背景、工具，原件随附 records/scan_30e.txt。命令事件 15、调用 10、编辑 5，类别交叠，无未解析行。四个词命中事件的上下文见 records/lex_30e.txt 和命令底单。第 34466 行是唯一原口命令，另三处为其调用、读回输出的筛选和扫描操作。该段未见删除或重复发送 [C3978][C3979][C3980][C3981][C3916]。
原包装器按设计保存本机请求、双流、元记录并追加本机索引，未读索引内容。文证门按原设计读取绑定依据。手补截点后自扫程序及输出、词项核验程序及输出、本文、填时稿和相邻回执及门的读回，均列工具。第 1 节预算接口和第 2 节原计划、验收脚本与合成为前提。未主张任何具名文件应到未到。覆盖范围限本会话，本次原号只收一帧 [C7189][C9207][C7105][C7111][C7108][C3913][C3914][C3915][C3916][C3981]。

SUPERSEDED-OK OBSERVE_P12_ND_30E.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C3900]。
SUPERSEDED-OK CLAIMS_OBSERVE_P12_ND_30E.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3901]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK zero_30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3902]。
SUPERSEDED-OK zero_30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3903]。
SUPERSEDED-OK before_30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3904]。
SUPERSEDED-OK before_30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3905]。
SUPERSEDED-OK OWNER_1308_20261226.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK HANDOFF_PORT_118.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7179]。
SUPERSEDED-OK CLAIMS_HANDOFF_PORT_118.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7180]。
SUPERSEDED-OK P12_HOME_OBSERVE_29O_r2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7190]。
SUPERSEDED-OK CLAIMS_P12_HOME_OBSERVE_29O_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7191]。
SUPERSEDED-OK PRIMARY_RUNWAY_29Q.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7193]。
SUPERSEDED-OK CLAIMS_PRIMARY_RUNWAY_29Q.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7194]。
SUPERSEDED-OK P12_BUDGET_29N.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7096]。
SUPERSEDED-OK CLAIMS_P12_BUDGET_29N.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7097]。
SUPERSEDED-OK combined_29p.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C7106]。
SUPERSEDED-OK ssh_log.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7189]。
SUPERSEDED-OK issued_30e.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C3906]。
SUPERSEDED-OK receive_30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3907]。
SUPERSEDED-OK receive_30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3908]。
SUPERSEDED-OK meta.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C3909]。
SUPERSEDED-OK request.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3910]。
SUPERSEDED-OK stdout.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3911]。
SUPERSEDED-OK stderr.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3912]。
SUPERSEDED-OK receive.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7107]。
SUPERSEDED-OK resource_o.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6443]。
SUPERSEDED-OK finite_29q.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9207]。
SUPERSEDED-OK PLAN.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7105]。
SUPERSEDED-OK test.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7111]。
SUPERSEDED-OK first.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7108]。
SUPERSEDED-OK ready_p12.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4812]。
SUPERSEDED-OK ready_p12.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4813]。
SUPERSEDED-OK scan_30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3913]。
SUPERSEDED-OK scan_30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3914]。
SUPERSEDED-OK lex_30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3915]。
SUPERSEDED-OK lex_30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3916]。

```claims
C3900 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30E.md | b604a681d8063a44fe852e20161603cce8aa936cbb1523e20c585b245713ad6c
C3901 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OBSERVE_P12_ND_30E.txt | 5569d9b0f07865a98e873521c82881acfeae09dd64e5d7bda360af65a0370d36
C3952 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30E.md | 7 | contains "不明计费保留未知"
C3953 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30E.md | 8 | contains "不含运行许可"
C3960 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\lex_30e.txt | 15 | contains "34479 2026-12-30T03:14:23.619Z assistant message"
C3966 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 30 | contains "original number observed= 12879"
C3967 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 31 | contains "actual ssh return observed= 0"
C3977 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 57 | contains "RESULT: PASS"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3902 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\zero_30e.py | 17e8a58a452a1839c4b90ba1f511962cfeb4ba7c22ca4d8e3f4a25e72dafdbdd
C3903 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\zero_30e.txt | 6074a3ef59bb2546772311819e54cb0132587d1e3be07fc35837bb9da1ae07f5
C3904 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\before_30e.py | 1163d36585e6f7124290fd8abfd5653233202ebe1ba42d81c9abda7ef45cb80c
C3905 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\before_30e.txt | dd445c710a86ac47007a7fc4cdf2729a64568def6358fc5e9988c822488fa3a8
C3950 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30E.md | 5 | contains "实名交口后一小时内"
C3951 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30E.md | 6 | contains "combined_29p.sh"
C3954 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\zero_30e.txt | 4 | contains "last observed= RESULT: PASS"
C3955 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\before_30e.txt | 53 | contains "bound files observed= 16 expected= 16"
C3956 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\before_30e.txt | 147 | contains "2 accepted, 10 rejected"
C3986 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30E.md | 44 | contains "P12Q-30A.P1-P3"
C3987 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30E.md | 42 | contains "新作业开始后的即时独立更新"
C3988 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\before_30e.txt | 470 | contains "new authority observed= True"
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7179 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\HANDOFF_PORT_118.md | 29c841fa97505df540a4ea5bdd876c7dc7d56fb9794a9f89ceb813127a99fe68
C7180 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\CLAIMS_HANDOFF_PORT_118.txt | 24588058e14a8e8b4508167faaee852f030dcb0bc466959c9c40a18f12d85cfd
C7190 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_HOME_OBSERVE_29O_r2.md | d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40
C7191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_HOME_OBSERVE_29O_r2.txt | fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723
C7193 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_RUNWAY_29Q.md | 7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e
C7194 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_RUNWAY_29Q.txt | 96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84
C7096 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C7097 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_BUDGET_29N.txt | f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7
C3959 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\lex_30e.txt | 4 | contains "34421 2026-12-30T03:12:40.568Z"
C3957 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\before_30e.txt | 148 | contains "12878]"
C3989 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\before_30e.txt | 472 | contains "next observed= 12879"
C3990 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\before_30e.txt | 473 | contains "not issued observed= False"
C3958 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\before_30e.txt | 474 | contains "clock from signed window observed= True"
C7106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C3906 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\issued_30e.json | 6e3004711d5552cb942d44ec7d9e840f71a876fa61a95fda60b5f37206f40708
C3978 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\scan_30e.txt | 22 | contains "shell 34466"
C3981 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\scan_30e.txt | 37 | contains "#12879 2026-12-30"
C3907 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\receive_30e.py | 851dc09a40adcc7ca4bc15e3274750ab1ff2603ef938547f0f13d723db61c5d1
C3908 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | d861cd3a17414ae1a606ae75d88c6ee615a55d83341b06d60f9524351ffee118
C3961 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 14 | contains "request command observed="
C3962 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 15 | contains "wrapper return observed= 0 expected= 0"
C3965 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 28 | contains "error bytes observed= 0 expected= 0"
C3971 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 45 | contains "Taipei wrapper interval 2026-12-30T11:14:02"
C3976 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 40 | contains "30E slot observed= True"
C3909 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12879_10.4.42.241\meta.json | 5c509dcd9183ab945037d6cfb1c9cab172ff0d3b46edbdaba96c99ca44ab8825
C3910 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12879_10.4.42.241\request.txt | a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134
C3911 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12879_10.4.42.241\stdout.txt | eb0776eb9e4aa0c7ee06d042e4d84d32862aa6c9664d8dafeddb078d5450e77b
C3912 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12879_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C3982 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 17 | contains "lines 10 bytes 393"
C3983 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 19 | contains "lines 252 bytes 11428"
C3984 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 21 | contains "lines 1 bytes 1096"
C3985 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 23 | contains "lines 0 bytes 0"
C3963 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 24 | contains "request copy CRLF SHA observed="
C3964 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 25 | contains "LF original SHA observed="
C3968 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 41 | contains "receiver outer observed="
C3969 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 42 | contains "receiver inner observed="
C3991 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 45 | contains "1798600443837710465"
C3733 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9 | contains "raw_sha256"
C3734 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 45 | contains "projection_sha256=sha(raw)"
C3735 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 12 | contains "Control.raw_sha256"
C7107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c
C3972 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 46 | contains "24000000 24 337765 43167801344"
C3975 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 49 | contains "cells 1 RAM remaining bytes 218128384"
C3740 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 5 | contains "32 GiB"
C3741 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 6 | contains "8 GiB"
C3970 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 43 | contains "measurement only observed="
C3973 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 47 | contains "193688055808 231134696 4096"
C3974 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\receive_30e.txt | 48 | contains "None external UNKNOWN"
C6443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40
C9207 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\finite_29q.py | 881bdf616cf40131d3bf8fb5be2e1970e311475d61f21477e9152c182a8d46b9
C7105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312
C7111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\test.py | 5f0fba71a87241dd44b96b04b8b3d3026ee3b93abdc222ec8e87616ef3fb6274
C7108 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b
C3732 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 8 | contains "Expect two accepts and ten rejects"
C3739 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 18 | contains "2 accepted, 10 rejected"
C4812 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\ready_p12.py | 2ce9a54c5b44bf73e90deb74af5ae6052b2ad494e9c36da6e4fdfd904fa8e797
C4813 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\ready_p12.txt | 0436cdbf437e281cb304f552c9dfa5cd9260d542536b130eaff06caaeb969fd1
C3736 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 14 | contains "synthetic rejected bad_room room"
C3737 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 15 | contains "synthetic rejected bad_policy volume"
C3738 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 17 | contains "synthetic rejected bad_number transport"
C3913 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\scan_30e.py | 0d2fa36f61b7dec3c19b5cb66ccb9b5a14c4775207d6e24fef5092dde01c0dfd
C3914 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\scan_30e.txt | 481f973a8506ded8b5aa9cc1b51f2de5689b928d88964a4546333ae986e743e0
C3915 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\lex_30e.py | b78ef1d1b14bca1cf993f74d5546278e3b361a548b299105697a8e8812251d68
C3916 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\lex_30e.txt | 5c254c2ac4fb5bcee5887f4b6cc31f41d467d9cdf2109ebaa947e253c90473e7
C3979 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\scan_30e.txt | 34 | contains "SUMMARY 34421 34495"
C3980 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\records\scan_30e.txt | 35 | contains "FLAG lexical occurrences only"
```
