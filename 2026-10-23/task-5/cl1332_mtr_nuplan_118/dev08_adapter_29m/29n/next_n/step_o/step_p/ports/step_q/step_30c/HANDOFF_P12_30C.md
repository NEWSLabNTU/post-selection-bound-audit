# P12 30C 原环境岗资源回执与交口 [C3600][C3601]
Tier 1 - 本次资源观察只供统筹按当次预算独核，未获作业许可 [C3702][C3703]。
Action: none
台北 2026-12-30 10:56。本号 12876 已于原会话交还。现场仅此笔，为修复后并行复核另出，不回填前号 [C3716][C3710][C3731]。

## 第 0 步 [C3600][C3601][C7012][C7013]
依第七版 research-core、research-analysis 与核对纪律 v4 核相邻回执存在、末行 PASS、记录填后摘要和所给两件摘要均符。核本单十六份绑定文件，内含四组正文及回执。原文 C7300 仍引用 P12Q-30A.P1-P3 的原验收计划。第 5 行独立批准修复后新号，仅沿用原程序和手例 [C3746][C3747][C3748]。原合成载明两正十反，旧命令的许可与资源量均未沿用。统筹指定原岗测量、统筹独核，原两演练保持，指派范围、凭据与命令均未见具体矛盾 [C3704][C3602][C3603][C3604][C3605][C3705][C3706][C7014][C7015][C7179][C7180][C7190][C7191][C7193][C7194][C7096][C7097][C3700][C3701][C3702][C3703]。
本会话台北 10:53:26 收实名交口，发前只列原口编号，末号 12875，未打开其他任务日志。按本次交口和既有记录未见本号已用、撤销或同单在途。一小时内只按 T5 原包装器以原绝对路径发送。首句只取设备工具帮助并丢弃，不查他人作业或研究数据 [C3709][C3707][C3708][C3605][C3700][C7106][C7189][C3606][C3728][C3731]。

## 1　实退、交还和可用量 [C3606][C3607][C3608]
- 台北 2026-12-30 10:54:50 至 10:54:51。号 12876，包装器退出 0、SSH 实退 0、错误流空。原窗口、命令、元记录和回显核合。10:55:21 本岗已在原会话报号交还 [C3711][C3712][C3715][C3716][C3717][C3721][C3710][C3727][C3609]。
- 原存 T5/cl131_post_seed2_tools/phase_b/ssh_log/12876_10.4.42.241。meta.json 第 1 至 10 行，request.txt 第 1 至 252 行，stdout.txt 第 1 行共 1096 字节，stderr.txt 空。原发送为 combined_29p.sh 的 LF 字节，请求留档按 Windows CRLF 写入另核。命令原件在 records/issued_30c.json 及底单第 31 行 [C3609][C3610][C3611][C3612][C3742][C3743][C3744][C3745][C7106][C3713][C3714][C3606][C3728]。
- 外层原流摘要为 bcf06c9c2e0e662c6ccc2d90adf91d6eb4457d6ed079b92cac5b5eec0ab50728 [C3611][C3718]。控制的 raw_sha256 取原接收器的内层 projection_sha256，见 records/receive_30c.txt 第 42 行 receiver inner 原值 [C3719]。两者分别核真后绑定同一代。原帧采样结束 1798599291833056649 纳秒 [C3733][C3734][C3735][C7107][C3608][C3721]。
- CPU 为 24000000 微核、亲和 24 核、PID 余量 337771、可用内存 58473353216 字节。按系统另留 8 GiB、每格整树 32 GiB 的原预算，未扣待体现增长前，一格余 15523680256 字节，两格缺 18836058112 字节。当时两格无法同时满足该预算，一格还需核承诺、任务槽及实际需求 [C3722][C3740][C3741][C3725][C3726][C7096][C7097][C3703]。
- home 同柄数为 193689026560 字节、231134820 个节点、分配单位 4096 字节。三类均报 inactive_report，候选量同盘面。policy、effective_quota 与 commitments 均空，未知外部限额保留未知。有限投入由统筹在原锁内以同代凭据及当次预算调用 choose_29q，未作分配、承诺或入场判定 [C3720][C3723][C3724][C3611][C7107][C6443][C9207][C3702][C3703]。

## 2　验收计划与原证复用 [C7105][C7111][C7108]
沿原计划第八、九行，完整脚本路径和 SHA-256 见文末。手例两正十反的首次输出照用，未重跑。逐值实收由 receive_30c.py 完成，程序和原件前后摘要核回 [C3732][C3733][C3739][C4812][C4813][C3706][C3607][C3608][C3727]。

|性质及脚本 [C7111]|预期及来源 [C7105]|须过的用例 [C7108]|单字段须拒 [C7108]|
|---|---|---|---|
|分配单位 test.py [C7111]|正且同一 [C3732]|普通帧 [C7108]|末次单位变动 [C3732]|
|同卷余量 test.py [C7111]|同柄极小值相符 [C3732]|普通帧 [C7108]|单改余量 [C3736]|
|计费边界 test.py [C7111]|未知留空 [C3732]|项目未决帧 [C7108]|填入策略 [C3737]|
|原口身份 test.py [C7111]|同号同代 [C3733]|原号一致 [C7108]|换成他号 [C3738]|

## 3　前提文件与破坏性命令扫描 [C3613][C3614][C3615][C3616]
自用 Codex 扫描读取本会话第 34055 至 34143 行，原样附 records/scan_30c.txt。逐行标明工具、背景、前提与所支撑的陈述，另有 records/lex_30c.txt 的命中上下文。命令事件 22、调用 10、编辑 6，类别交叠，无未解析行。词命中分布于五个事件，含第 34118 行原口一次，以及其调用、收件字段与扫描操作。该段未见删除或第二次接站 [C3729][C3730][C3728][C3731][C3616]。
原包装器按设计保存两流、请求与元记录并追加本机索引，未读索引。门按设计读取已引用文件。手补截止后本单自扫、词项核对、脚本及输出、本文、填时稿、回执和门的读回，均为工具。第 1 节预算入口为前提，第 2 节原合成为前提。前号 P06 实退原证在扫描底单按平行工作列为背景，亦是本单第零步未重叠的前提 [C3428][C3749]。交叉的 P06 单独记账。本单未见应有却缺的具名文件，不推断外部限额或扫描范围外状态 [C7189][C9207][C7105][C7111][C7108][C3613][C3614][C3615][C3616][C3724]。

SUPERSEDED-OK OBSERVE_P12_PAIR_30C.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C3600]。
SUPERSEDED-OK CLAIMS_OBSERVE_P12_PAIR_30C.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3601]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK zero_30c.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3602]。
SUPERSEDED-OK zero_30c.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3603]。
SUPERSEDED-OK before_30c.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3604]。
SUPERSEDED-OK before_30c.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3605]。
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
SUPERSEDED-OK issued_30c.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C3606]。
SUPERSEDED-OK receive_30c.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3607]。
SUPERSEDED-OK receive_30c.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3608]。
SUPERSEDED-OK meta.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C3609]。
SUPERSEDED-OK request.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3610]。
SUPERSEDED-OK stdout.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3611]。
SUPERSEDED-OK stderr.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3612]。
SUPERSEDED-OK receive.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7107]。
SUPERSEDED-OK resource_o.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6443]。
SUPERSEDED-OK finite_29q.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9207]。
SUPERSEDED-OK PLAN.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7105]。
SUPERSEDED-OK test.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7111]。
SUPERSEDED-OK first.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7108]。
SUPERSEDED-OK ready_p12.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4812]。
SUPERSEDED-OK ready_p12.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4813]。
SUPERSEDED-OK scan_30c.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3613]。
SUPERSEDED-OK scan_30c.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3614]。
SUPERSEDED-OK lex_30c.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3615]。
SUPERSEDED-OK lex_30c.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3616]。
SUPERSEDED-OK rc_id30.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3428]。

```claims
C3600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_PAIR_30C.md | f3139ece5e1fe478034c435d867229e0b30b93c6ff9028b6e9a17c40df40c160
C3601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OBSERVE_P12_PAIR_30C.txt | 850b254af5a579bfa6ce57b6c12809216976789cb930743c0d86490a03cec585
C3702 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_PAIR_30C.md | 7 | contains "不明计费保留未知"
C3703 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_PAIR_30C.md | 8 | contains "不含运行许可"
C3716 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 30 | contains "original number observed= 12876"
C3710 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\lex_30c.txt | 13 | contains "34131 2026-12-30T02:55:21.701Z assistant message"
C3731 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\scan_30c.txt | 45 | contains "#12876 2026-12-30"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3746 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_PAIR_30C.md | 44 | contains "P12Q-30A.P1-P3"
C3747 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_PAIR_30C.md | 5 | contains "修复后新号"
C3748 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\before_30c.txt | 470 | contains "new authority observed= True"
C3704 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\zero_30c.txt | 4 | contains "last observed= RESULT: PASS"
C3602 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\zero_30c.py | df4cbd7976826dd978c1e98fc80582222c36a0f1fca94ae19e251bfbcb906e14
C3603 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\zero_30c.txt | f35cb39de26ed451fd9be272e639a53cbd4de87c49c290b024b827cc7c6c9e4f
C3604 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\before_30c.py | ab1e357daa2b9b85353dd6549dab804609e2acdee7b783c4c1c07ae04340ac37
C3605 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\before_30c.txt | 67c1e2245fd89c3471af081260efa2c4616b51b06955be97ed0fa6b363c362ed
C3705 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\before_30c.txt | 53 | contains "bound files observed= 16 expected= 16"
C3706 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\before_30c.txt | 147 | contains "2 accepted, 10 rejected"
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
C3700 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_PAIR_30C.md | 5 | contains "实名交口后一小时内"
C3701 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_PAIR_30C.md | 6 | contains "combined_29p.sh"
C3709 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\lex_30c.txt | 4 | contains "34077 2026-12-30T02:53:26.894Z"
C3707 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\before_30c.txt | 148 | contains "12875]"
C3708 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\before_30c.txt | 477 | contains "observed= True expected= True"
C7106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C3606 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\issued_30c.json | 3db5565028396e4f5e10f03f75579dbe7392fabbac58dcbc528a897b79cfd0f5
C3728 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\scan_30c.txt | 31 | contains "shell 34118"
C3607 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\receive_30c.py | 38863ce16fcf177b28c12514152446e5b7dbfbc4b952a640fbdba0c2471e74a2
C3608 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | e84c1076693b630247cf524cece7bb80c3a21fedbd5068373a181f1d38a4eefc
C3711 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 14 | contains "request command observed="
C3712 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 15 | contains "wrapper return observed= 0 expected= 0"
C3715 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 28 | contains "error bytes observed= 0 expected= 0"
C3717 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 31 | contains "actual ssh return observed= 0"
C3721 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 45 | contains "Taipei wrapper interval 2026-12-30T10:54:50"
C3727 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 57 | contains "RESULT: PASS"
C3609 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12876_10.4.42.241\meta.json | 2bbf95a1c2e8a10482d603441fde01c72e2ec7685d3bef9ecbfe8008fd1703bc
C3610 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12876_10.4.42.241\request.txt | a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134
C3611 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12876_10.4.42.241\stdout.txt | bcf06c9c2e0e662c6ccc2d90adf91d6eb4457d6ed079b92cac5b5eec0ab50728
C3612 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12876_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C3742 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 17 | contains "lines 10 bytes 393"
C3743 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 19 | contains "lines 252 bytes 11428"
C3744 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 21 | contains "lines 1 bytes 1096"
C3745 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 23 | contains "lines 0 bytes 0"
C3713 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 24 | contains "request copy CRLF SHA observed="
C3714 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 25 | contains "LF original SHA observed="
C3718 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 41 | contains "receiver outer observed="
C3719 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 42 | contains "receiver inner observed="
C3733 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9 | contains "raw_sha256"
C3734 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 45 | contains "projection_sha256=sha(raw)"
C3735 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 12 | contains "Control.raw_sha256"
C7107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c
C3722 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 46 | contains "24000000 24 337771 58473353216"
C3740 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 5 | contains "32 GiB"
C3741 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 6 | contains "8 GiB"
C3725 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 49 | contains "cells 1 RAM remaining bytes 15523680256"
C3726 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 50 | contains "cells 2 RAM remaining bytes -18836058112"
C3720 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 43 | contains "measurement only observed="
C3723 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 47 | contains "193689026560 231134820 4096"
C3724 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\receive_30c.txt | 48 | contains "None external UNKNOWN"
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
C3613 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\scan_30c.py | ed5db6f0dc76a2121eb2913aa450a1b845dfacfeb5157f0d871d39a271c1407c
C3614 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\scan_30c.txt | 92aac16c8c0e91676766b3c83cbcb2a90654af6171fc793e3b43b69593bee3eb
C3615 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\lex_30c.py | 03e2af44dcc743feb848c507b5f13a2ecc28e8086b6f896dcb1e26cbb87e2828
C3616 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\lex_30c.txt | f95874915f418d1efdb7f364070ca64c17fe9acea7488285911442e0cf5e26c8
C3729 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\scan_30c.txt | 42 | contains "SUMMARY 34055 34143"
C3730 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\scan_30c.txt | 43 | contains "FLAG lexical occurrences only"
C3428 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | b217387d0e6908323416b6cb05671182a3fed9cb2fa48f7aaa75afbf15145832
C3749 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\rc_id30.txt | 120 | contains "RECEIVED 12875"
```
