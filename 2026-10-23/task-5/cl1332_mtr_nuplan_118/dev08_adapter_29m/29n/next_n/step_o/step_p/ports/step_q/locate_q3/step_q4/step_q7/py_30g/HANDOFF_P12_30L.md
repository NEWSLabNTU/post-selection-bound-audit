# P12　30L NDPNet 第十号资源读数交接 [C9400][C9401][C9443][C9447]
Tier 1 - 仅由原 118 环境岗实测，交统筹独核，未办理准入 [C9446][C9469]。
Action: none
台北 2026-12-30 14:28。第 12900 号一次实退，包装器及 SSH 均退 0，已于台北 14:22:20 在本会话报实量交还原短口 [C9460][C9464][C9465][C9483][C9413]。

## 第 0 步　受理与范围 [C9400][C9401][C9402][C9403]
- 沿第七版双技能和纪律 v4 先核相邻回执、末行、填时后正文及所记摘要。原分工、原口、脚本、预算和新即期测量的授权相符。第十号工程单为本机准备，此次站端一次只读依独立测量令。未见与此口相反的证据，不沿用第 12896 号额度或旧时窗 [C9440][C9441][C9442][C9443][C9444][C9445][C9404][C9405][C9406][C7012][C7013][C7014][C7015][C7190][C7191][C7193][C7194][C7179][C7180]。
- 统筹实名交口在台北 14:19:46，一小时内办理。发前核 19 件和两条计划标识。原包装器目录仅核编号，末号 12899，下一号 12900 未占。本岗未见同单已用、在途或撤回。按原包装器在 T5 以脚本绝对路径调用一次，原首句只作帮助检查。未查进程或触及业务输入 [C9407][C9408][C9448][C9449][C9451][C9452][C9453][C9454][C9455][C9456][C9457][C9458][C9459][C9494][C9495][C9496][C9478]。

## 第 1 节　原回执与时点量 [C9413][C9414][C9415][C9477]
- 台北 14:22:11 至 14:22:13，采样截至 14:22:13.395712。实退 0，错误流空。原请求、两流及元记录逐项相合。外层 stdout.txt SHA-256 为 61fec3e11a21c8dde9d1ee30d6c0d13dba2babad25942624f366a68eb8ebdb06。控制侧 raw_sha256 按原接收器取内层 projection_sha256，字段原值为 cc630f9e9d3601d08a7c29765e7661699a2fa30a75e30c3bc18254ff711b5401，见 records/receive_30l.txt 第 42 行 [C9416][C9417][C9418][C9419][C9461][C9462][C9463][C9464][C9466][C9470][C9467][C9468][C3733][C3734][C3735][C7107][C6443]。
- 可用内存 80874647552 字节，约 75.320 GiB。CPU 配额 24000000 微核，亲和集合 24 核，PID 余量 337765。home 余 192858288128 字节和 231124691 个节点，单位 4096 字节。三项计费均报 inactive_report。外部约束未知，有效额度、承诺和策略仍留空 [C9471][C9472][C9473][C9476][C9469][C9418]。
- 原预算系统另留 8 GiB，增加一格 32 GiB 后余 37924974592 字节，两格后余 3565236224 字节。均未扣其他未体现的增长。原岗和统筹依实际工作集、同代成本、任务槽和盘增量核当次受理，原时限不改 [C3740][C3741][C7096][C7097][C9474][C9475][C9446]。

## 第 2 节　验收计划与本机工具 [C7105][C7111][C7108]
原计划、程序、预期不变，复用两正十反。只核一次新帧和原口回执。发前、接收脚本及 records 下同名原输出见末表 [C3732][C3733][C3739][C9450][C9407][C9408][C9414][C9415]。

|性质及脚本 [C7111]|预期及来源 [C7105]|须过 [C7108]|单变须拒 [C7108]|
|---|---|---|---|
|分配单位 test.py [C7111]|正且相同 [C3732]|普通帧 [C7108]|只变末次单位 [C3732]|
|同卷余量 test.py [C7111]|同柄取小 [C3732]|普通帧 [C7108]|只改余量 [C3736]|
|计费 test.py [C7111]|未知留空 [C3732]|项目未决帧 [C7108]|只填策略 [C3737]|
|原口 test.py [C7111]|同号同代 [C3733]|原号一致 [C7108]|只换编号 [C3738]|

本机工具首错单列。发前程序尚未运行时，外层显示语句的正则因路径分隔符未转义而在解析时失败。records/scan_30l.txt 第 126 行留原错，diag_display_30l.py 仅取本次显示语句、当时列名和固定摘要。按 v4 E 留原因及差异于 records/display_30l_delta.txt，新版 records/display_30l_v2.js 只转义显示选择式。发前核查脚本和全部期望不变，只执行一次，未补发请求 [C9482][C9409][C9410][C9485][C9486][C9487][C9488][C9411][C9412][C9407][C9408][C9459][C7012]。

## 第 3 节　命令底单、前提和破坏性命令扫描 [C9433][C9434]
本会话 Codex 记录第 38266 至 38602 行，命令 49、调用 42、编辑 16，分类交叠，未解析零。九条词面事件中一次实际命令同时见于调用和 shell 记录，其余为文字引用、显示选择式和扫描说明，未见删除或发信号。第 67 行及 records/issued_30l.json 留原命令。原包装器按自身设计写本机记录并追加自有索引，未读索引 [C9478][C9479][C9480][C9481][C9484][C9489][C9413][C7106][C7189]。
原件在 T5/cl131_post_seed2_tools/phase_b/ssh_log/12900_10.4.42.241。meta.json 第 1 至 10 行、request.txt 第 1 至 252 行、stdout.txt 第 1 行共 1096 字节、stderr.txt 空。原请求 LF 与包装器 CRLF 存档分核。底单逐件标前提、背景和工具。扫描后手补扫描自身与读回、交接与相邻回执、原文证门及输出核回。门按自身设计读取引证和依赖。并行 P06 仅本机，另交 [C9490][C9491][C9492][C9493][C9461][C9462][C9416][C9417][C9418][C9419][C9434][C9421]。

SUPERSEDED-OK OBSERVE_P12_ND_30L.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C9400]。
SUPERSEDED-OK CLAIMS_OBSERVE_P12_ND_30L.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9401]。
SUPERSEDED-OK issued_30l.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C9413]。
SUPERSEDED-OK zero_30l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9402]。
SUPERSEDED-OK zero_30l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9403]。
SUPERSEDED-OK ND_AUTHORITY_30L.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C9404]。
SUPERSEDED-OK CLAIMS_ND_AUTHORITY_30L.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9405]。
SUPERSEDED-OK meta.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C9406]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK P12_HOME_OBSERVE_29O_r2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7190]。
SUPERSEDED-OK CLAIMS_P12_HOME_OBSERVE_29O_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7191]。
SUPERSEDED-OK PRIMARY_RUNWAY_29Q.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7193]。
SUPERSEDED-OK CLAIMS_PRIMARY_RUNWAY_29Q.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7194]。
SUPERSEDED-OK HANDOFF_PORT_118.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7179]。
SUPERSEDED-OK CLAIMS_HANDOFF_PORT_118.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7180]。
SUPERSEDED-OK before_30l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9407]。
SUPERSEDED-OK before_30l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9408]。
SUPERSEDED-OK receive_30l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9414]。
SUPERSEDED-OK receive_30l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9415]。
SUPERSEDED-OK request.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9417]。
SUPERSEDED-OK stdout.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9418]。
SUPERSEDED-OK stderr.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9419]。
SUPERSEDED-OK receive.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7107]。
SUPERSEDED-OK resource_o.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6443]。
SUPERSEDED-OK P12_BUDGET_29N.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7096]。
SUPERSEDED-OK CLAIMS_P12_BUDGET_29N.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7097]。
SUPERSEDED-OK PLAN.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7105]。
SUPERSEDED-OK test.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7111]。
SUPERSEDED-OK first.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7108]。
SUPERSEDED-OK diag_display_30l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9409]。
SUPERSEDED-OK diag_display_30l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9410]。
SUPERSEDED-OK display_30l_delta.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9411]。
SUPERSEDED-OK display_30l_v2.js 只引用本单指定原版及其对应角色，旧许可不沿用 [C9412]。
SUPERSEDED-OK scan_30l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9433]。
SUPERSEDED-OK scan_30l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9434]。
SUPERSEDED-OK combined_29p.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C7106]。
SUPERSEDED-OK ssh_log.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7189]。
SUPERSEDED-OK bind_30l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9421]。

```claims
C9400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30L.md | 382f741fe67955194e5ea148dcdb39c6487a44cd90729cd87c27a2a644372505
C9401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OBSERVE_P12_ND_30L.txt | 2cb1084548beefd6aefc7148b7ae7a6c3552aa3f8b7b05c50822ee13805db286
C9443 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30L.md | 5 | contains "第十号"
C9447 | line | T5\cl_mainline_coord_resume_20261226\takeover\ND_AUTHORITY_30L.md | 6 | contains "P12_ND_29Q10"
C9446 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30L.md | 8 | contains "这一口不含运行许可"
C9469 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 43 | contains "measurement only observed="
C9460 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 15 | contains "wrapper return observed= 0"
C9464 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 31 | contains "actual ssh return observed= 0"
C9465 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 39 | contains "metadata observed"
C9483 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | 127 | contains "RELEASE 12900"
C9413 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\issued_30l.json | cc9bf35e6811bb38d4b2ed64622fe52bcfb39e9edaab825351ece767e393c7f0
C9402 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_30l.py | df254fdf7328aed521b508acd8ed747baf39de12c047f536befcfb1b0c8e5304
C9403 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_30l.txt | 74f61dd8a1012d4517c30c050cf6fa912553638b0a72562c56b743cc130c6349
C9440 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_30l.txt | 4 | contains "RESULT: PASS"
C9441 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_30l.txt | 5 | contains "draft sha256 after fill"
C9442 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_30l.txt | 76 | contains "RESULT: PASS"
C9444 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30L.md | 6 | contains "combined_29p.sh"
C9445 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30L.md | 7 | contains "不明计费保留未知"
C9404 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_AUTHORITY_30L.md | ba134d1f07f98330bf3d739b09aa883acff8ee6dd24e4024a9b919fa662cf941
C9405 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_AUTHORITY_30L.txt | d1f21a2821f7b436e7b95da2a41f84de5004483acbf9abde4d8c064723182107
C9406 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12896_10.4.42.241\meta.json | 612e031dd247dc828e5278c547778060483dfccfcb4bc48fd2f630e239448d5b
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7190 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_HOME_OBSERVE_29O_r2.md | d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40
C7191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_HOME_OBSERVE_29O_r2.txt | fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723
C7193 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_RUNWAY_29Q.md | 7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e
C7194 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_RUNWAY_29Q.txt | 96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84
C7179 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\HANDOFF_PORT_118.md | 29c841fa97505df540a4ea5bdd876c7dc7d56fb9794a9f89ceb813127a99fe68
C7180 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\CLAIMS_HANDOFF_PORT_118.txt | 24588058e14a8e8b4508167faaee852f030dcb0bc466959c9c40a18f12d85cfd
C9407 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\before_30l.py | 745421d5f4679a2b4d709e5d4354c6bcd20d73d8fc7f0d6cca1e4ce9e9786589
C9408 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | ef2a75728d2c808a076eed463dd2a80590f6c4fffa687afa3114e2f3b778dd7b
C9448 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 67 | contains "bound files observed= 19"
C9449 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 167 | contains "nvidia-smi --help"
C9451 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 169 | contains "12899"
C9452 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 173 | contains "approved reader"
C9453 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 174 | contains "approved wrapper"
C9454 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 506 | contains "14:19:46.777000"
C9455 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 511 | contains "next observed= 12900"
C9456 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 514 | contains "unused observed= False"
C9457 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 516 | contains "prior submit in session observed= []"
C9458 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 518 | contains "clock from signed window observed= True"
C9459 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 522 | contains "RESULT: PASS"
C9494 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 487 | contains "38373"
C9495 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_30l.txt | 55 | contains "P12Q-30A.P1-P3"
C9496 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_30l.txt | 56 | contains "LOG.P1-local-only"
C9478 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | 67 | contains "combined_29p.sh --timeout 90"
C9414 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_30l.py | 211c9cf72f32d16e677b2f3459dbab4598c19053dc6f8aeb5a48b310925a4279
C9415 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | aa29d09407ceee883cc9b7a99c48255fbbe2b52a811eae09dc2bfb89ad523be2
C9477 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 59 | contains "RESULT: PASS"
C9416 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12900_10.4.42.241\meta.json | 9b56c9ec49d2362abafbf39917f257c2703cec59adc601dc1cf850e5cb8c3804
C9417 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12900_10.4.42.241\request.txt | a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134
C9418 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12900_10.4.42.241\stdout.txt | 61fec3e11a21c8dde9d1ee30d6c0d13dba2babad25942624f366a68eb8ebdb06
C9419 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12900_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C9461 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 24 | contains "request copy CRLF SHA"
C9462 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 25 | contains "LF original SHA"
C9463 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 28 | contains "error bytes observed= 0"
C9466 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 40 | contains "30L slot observed= True"
C9470 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 45 | contains "14:22:13.395712"
C9467 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 41 | contains "receiver outer observed="
C9468 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 42 | contains "receiver inner observed="
C3733 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9 | contains "raw_sha256"
C3734 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 45 | contains "projection_sha256=sha(raw)"
C3735 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 12 | contains "Control.raw_sha256"
C7107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c
C6443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40
C9471 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 46 | contains "24000000 24 337765 80874647552"
C9472 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 47 | contains "192858288128 231124691 4096"
C9473 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 48 | contains "None external UNKNOWN"
C9476 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 56 | contains "75.32038497924805"
C3740 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 5 | contains "32 GiB"
C3741 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 6 | contains "8 GiB"
C7096 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C7097 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_BUDGET_29N.txt | f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7
C9474 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 49 | contains "37924974592"
C9475 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 50 | contains "3565236224"
C7105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312
C7111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\test.py | 5f0fba71a87241dd44b96b04b8b3d3026ee3b93abdc222ec8e87616ef3fb6274
C7108 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b
C3732 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 8 | contains "Expect two accepts and ten rejects"
C3739 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 18 | contains "2 accepted, 10 rejected"
C9450 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_30l.txt | 168 | contains "2 accepted, 10 rejected"
C3736 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 14 | contains "synthetic rejected bad_room room"
C3737 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 15 | contains "synthetic rejected bad_policy volume"
C3738 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 17 | contains "synthetic rejected bad_number transport"
C9482 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | 126 | contains "SyntaxError: Invalid regular expression flags"
C9409 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\diag_display_30l.py | c684fdf7a328ce187a2dc9b29fa9146c446360d3e7adc36e385aee1835345c7e
C9410 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_display_30l.txt | 3e724ee4002dac205170a12bd509ce9b4dbdaf99d1cf90fc2360677d5af9e4f1
C9485 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_display_30l.txt | 2 | contains "RAW 38402"
C9486 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_display_30l.txt | 3 | contains "False"
C9487 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_display_30l.txt | 4 | contains "NAME LIST"
C9488 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_display_30l.txt | 5 | contains "SOURCE SHA"
C9411 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\display_30l_delta.txt | 5498239055dbe5a70bea5cbabd8bfffa9361ec407227deb95e2e5a2fa80bab12
C9412 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\display_30l_v2.js | cab9ed7742d1df94216782c165e778d429402ffbd928c4c906e6cf8efd60a972
C9433 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_30l.py | 7744fa6702863af36650d65387cfd6e650421e1acfe2df441d14a809c6c2d241
C9434 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | bbcdc5bd02d6ce80358d003b920eca3d02ac2d2304310979673eb2815d756ced
C9479 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | 122 | contains "SUMMARY 38266 38602"
C9480 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | 123 | contains "FLAG lexical occurrences only"
C9481 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | 125 | contains "SSH #12900"
C9484 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | 234 | contains "RESULT: PASS"
C9489 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 55 | contains "index.jsonl"
C7106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C9490 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 17 | contains "lines 10 bytes"
C9491 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 19 | contains "lines 252 bytes"
C9492 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 21 | contains "lines 1 bytes 1096"
C9493 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | 23 | contains "lines 0 bytes 0"
C9421 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 187eaf23df0c73d561ab39e6efa8111b21a53f3f547e5891f26c8da6398a6d9f
```
