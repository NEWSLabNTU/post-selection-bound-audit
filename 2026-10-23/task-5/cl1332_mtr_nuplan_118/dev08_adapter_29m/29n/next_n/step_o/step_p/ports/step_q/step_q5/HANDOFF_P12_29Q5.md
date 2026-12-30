# P12 两格资源更新与交口 29Q5 [C9900][C9901]
Tier 1 - 供统筹按时点复核工程预算。此单只取环境，无业务放行 [C9919][C9920]。
Action: none
台北 2026-12-29 23:14。118 环境原岗已向统筹交还 241 短口 [C9942][C9943][C9941]。

## 第 0 步 [C9900][C9901][C7012][C7013]
按第七版 research-core、research-analysis 和核对纪律 v4，先核相邻回执存在、末行通过、所记填时摘要和两件原摘要相符。另核十六件，含四对正文及回执，原合成两正十反照用。统筹指定环境岗，本号只收量，原独核、资源审批与长期演练分开。补测和旧时点无冲突，逐项未见与派发理由矛盾的原证 [C9902][C9903][C9904][C9905][C9921][C7014][C7015][C7179][C7180][C7190][C7191][C7193][C7194][C7096][C7097][C7108][C9126][C9917][C9918][C9919][C9920]。
23:06:43 收到实名独占交口。仅列日志编号，末号 12865。依本会话交口、原令及本岗发前证据，未见同单在途、重复或撤回。系统审批后仅用原包装器一次，首句取设备工具帮助并丢弃输出，未取作业或研究数据 [C9942][C9917][C9905][C9922][C9923][C7189][C7106][C9906][C9938][C9941]。

## 1　原号与当次可用量 [C9906][C9907][C9908]
- 第 12866 号，台北 2026-12-29 23:07:39 至 23:07:41。包装器退出 0，SSH 实退 0，错误流空。23:07:46 本会话报号交还。元记录、主机、两流、原命令与终端回显均符 [C9909][C9910][C9911][C9912][C9924][C9925][C9926][C9930][C9952][C9943][C9908]。
- 原证 T5/cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241。meta.json 第 1 至 10 行，request.txt 第 1 至 252 行，stdout.txt 第 1 行共 1096 字节，stderr.txt 零字节。提交的是 combined_29p.sh 的 LF 原字节，留存请求按包装器写入的 CRLF 逐字核回。实际命令见 records/issued_q5.json 和命令底单第 84 行 [C9906][C9908][C9909][C9910][C9911][C9912][C7106][C7189][C9936][C9937][C9938][C9941][C9953]。
- 外层 stdout_sha256 为 be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b。内层 projection_sha256 对应控制的 raw_sha256，值为 a04aaef9ec5fc29f1eee6cf41ac20b9376b0d622aa2b1b8b80eda01f0db0f431。原帧采样末时 1798556861737118148 纳秒，分配单位 4096 字节。按原接收器分别认证，两摘要不得互换 [C9927][C9928][C9911][C9908][C7107][C9124][C9125][C9122][C9944][C9932][C9955]。
- CPU 配额 24000000 微核，亲和范围 24 核，PID 余量 337771，内存可用 96120487936 字节。按原预算系统净留 8 GiB，每格整树 32 GiB，一格后余 53170814976 字节，两格后余 18811076608 字节。尚须扣同域未体现增长并核净核数与任务槽 [C9931][C9934][C9935][C7096][C7097][C9142][C9907][C9908]。
- home 同柄可用 193706237952 字节与 231135653 个节点。用户、组、项目三类均报 inactive_report，候选同盘面。policy、effective_quota、commitments 仍空，外部额度未知。保留原计费边界 [C9911][C9929][C9932][C9933][C9954][C9134][C9135][C9136][C9137][C9919]。
- 统筹可沿原有限分支 finite_29q.py 的 choose_29q 接入。在原锁内给原接收器、同号原件与退出、独核的同代绑定、有效控制、全量承诺和净预算，复核两次实余。仅给原两格的无真值演练提供时点依据，本岗未代填未知、预订或启动 [C9207][C9255][C9944][C9315][C9241][C9920][C7107][C6443][C9908][C9914]。

## 2　验收计划及原证复用 [C7105][C7108][C7111]
原计划第八、九行及原脚本的完整路径和摘要列在文末。原验收两正十反，发前核原记录，本次无重跑或新增判据。实收逐项观察与期望见 records/receive_q5.txt，脚本前后摘要相符 [C9945][C9122][C9126][C9905][C9907][C9908]。

|性质及脚本 [C7111]|原口径 [C7105]|原正例 [C7108]|单字段反例 [C7108]|
|---|---|---|---|
|分配单位 test.py [C7111]|单一正单位 [C9945]|普通帧 [C9946]|单位变化拒绝 [C9948]|
|同卷实余 test.py [C7111]|两处数量须一致 [C7105]|普通帧 [C9946]|余量变化拒绝 [C9951]|
|未知保留 test.py [C7111]|未明不得给额度 [C7105]|未知帧 [C9947]|塞入额度拒绝 [C9949]|
|本次身份 test.py [C7111]|原号相符 [C7105]|普通帧 [C9946]|错号拒绝 [C9950]|

## 3　前提与破坏性命令扫描 [C9913][C9914][C9915][C9916]
自用 Codex 扫描和逐文件前提、背景、工具底单原样附 records/scan_q5.txt。仅本会话第 31731 至 32055 行，命令事件 42、调用 44、编辑 12，类别有交叠，无未解析行。八个词命中事件中，第 31989 和 31992 行对应同一获准调用与退出，其余是旧交接文字、字段检索或扫描说明。上下文附 records/lex_q5.txt。未见删除或第二笔站端命令 [C9939][C9940][C9938][C9941][C9916]。
原包装器按设计写请求、双流、元记录并追加本机索引，不读索引内容。绑定文证工具按原设计读取引用。交叉的 P06 本机件仅为背景。扫描不覆盖系统内部读写，截止后手补扫描读回、词命中脚本和输出、本文、填时副本、相邻回执与文证工具读回。另列第 1 节原预算入口为前提，第 2 节原计划和原脚本为复用依据。无应有却未见的具名本机文件主张 [C7189][C9914][C9916][C9207][C7105][C7111][C7108]。

SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK HANDOFF_PORT_118.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7179]。
SUPERSEDED-OK CLAIMS_HANDOFF_PORT_118.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7180]。
SUPERSEDED-OK P12_HOME_OBSERVE_29O_r2.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7190]。
SUPERSEDED-OK CLAIMS_P12_HOME_OBSERVE_29O_r2.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7191]。
SUPERSEDED-OK PRIMARY_RUNWAY_29Q.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7193]。
SUPERSEDED-OK CLAIMS_PRIMARY_RUNWAY_29Q.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7194]。
SUPERSEDED-OK P12_BUDGET_29N.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7096]。
SUPERSEDED-OK CLAIMS_P12_BUDGET_29N.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7097]。
SUPERSEDED-OK first.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7108]。
SUPERSEDED-OK ssh_log.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7189]。
SUPERSEDED-OK combined_29p.sh 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7106]。
SUPERSEDED-OK meta.json 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9909]。
SUPERSEDED-OK request.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9910]。
SUPERSEDED-OK stdout.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9911]。
SUPERSEDED-OK stderr.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9912]。
SUPERSEDED-OK receive.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7107]。
SUPERSEDED-OK resource_o.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C6443]。
SUPERSEDED-OK PLAN.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7105]。
SUPERSEDED-OK test.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7111]。

```claims
C9900 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_DT_29Q5.md | c788051af351a6d4d06fdb765b46c77c040d1db68520ca211b771f98f6777b93
C9901 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OBSERVE_P12_ND_DT_29Q5.txt | 31cad09126b980562f78249a5b7baeb862d9654882673db280d7274be17f6e73
C9919 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_DT_29Q5.md | 7 | contains "不明计费保留未知"
C9920 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_DT_29Q5.md | 8 | contains "资源额在当次受理时复核"
C9942 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\lex_q5.txt | 17 | contains "31949 2026-12-29T15:06:43.009Z"
C9943 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\lex_q5.txt | 24 | contains "31996 2026-12-29T15:07:46.754Z"
C9941 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\scan_q5.txt | 105 | contains "Wrapper #12866"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C9902 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\zero_q5.py | 1cd8042351eadc387e3dd400e4fbdf29849753f9e01367415852a030cbbfefec
C9903 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\zero_q5.txt | f02eef1cc5a7aa02c38b5e4392ea6a5d10aff6c4549054d31d8b71a35c458da4
C9904 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\before_q5.py | 8bf8a28f0656fab5815302a2d39c7923f3a175b7714001afdd6faecab583e033
C9905 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\before_q5.txt | d1c668d432992af08f338df71ed87ed3a38bbf5fcd15726a39775bd94fe2b6ee
C9921 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\before_q5.txt | 34 | contains "bound files observed= 16 expected= 16"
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
C7108 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b
C9126 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 18 | contains "2 accepted, 10 rejected"
C9917 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_DT_29Q5.md | 5 | contains "一小时内"
C9918 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_DT_29Q5.md | 6 | contains "唯一脚本"
C9922 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\before_q5.txt | 129 | contains "12865]"
C9923 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\before_q5.txt | 127 | contains "nvidia-smi --help"
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C9906 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\issued_q5.json | e74f63030bdb93ee9387923d1036fa8c9c46d4221d984323b5f0a2e34f437d20
C9938 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\scan_q5.txt | 84 | contains "--timeout 90"
C9907 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\receive_q5.py | 8d1848dac658847554292b1bcc628d3dd7b43f78a0b5fa4b47813681a7393597
C9908 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 44d68d474af2ba6e2179592838d69596f4a8f15f27ed3543fc30dadfd96b229f
C9909 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12866_10.4.42.241\meta.json | 711cc31c1fa8b436c18d10f28eb623b0cdabfdb29de94145ce8b77947e9c822e
C9910 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12866_10.4.42.241\request.txt | a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134
C9911 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12866_10.4.42.241\stdout.txt | be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b
C9912 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12866_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C9924 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 15 | contains "wrapper return observed= 0 expected= 0"
C9925 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 31 | contains "actual ssh return observed= 0 expected= 0"
C9926 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 28 | contains "error bytes observed= 0 expected= 0"
C9930 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 44 | contains "2026-12-29T23:07:39+08:00 2026-12-29T23:07:41+08:00"
C9952 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 30 | contains "original number observed= 12866 expected= 12866"
C9936 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 25 | contains "LF original SHA observed= 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104"
C9937 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 24 | contains "request copy CRLF SHA observed="
C9953 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 21 | contains "lines 1 bytes 1096"
C9927 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 40 | contains "receiver outer observed= be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b"
C9928 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 41 | contains "receiver inner observed= a04aaef9ec5fc29f1eee6cf41ac20b9376b0d622aa2b1b8b80eda01f0db0f431"
C7107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c
C9124 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 25 | contains "raw=wire(d["
C9125 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 45 | contains "projection_sha256=sha(raw)"
C9122 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9 | contains "Authenticate the stdout and the inner canonical projection separately"
C9944 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\finite_29q.py | 191 | contains "== control['raw_sha256']"
C9932 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 46 | contains "193706237952 231135653 4096"
C9955 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 44 | contains "1798556861737118148"
C9931 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 45 | contains "24000000 24 337771 96120487936"
C9934 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 48 | contains "53170814976 GiB 49.519"
C9935 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 49 | contains "18811076608 GiB 17.519"
C9142 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 6 | contains "不拿工作进程高水位"
C9929 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 42 | contains "measurement only observed="
C9933 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 47 | contains "None external UNKNOWN"
C9954 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\receive_q5.txt | 43 | contains "same room observed="
C9134 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 167 | contains "fd=io.open(HOME"
C9135 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 204 | contains "len(units)==4"
C9136 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 219 | contains "<=q_start<=q_end<=end"
C9137 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 223 | contains "policy=None"
C9207 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\finite_29q.py | 881bdf616cf40131d3bf8fb5be2e1970e311475d61f21477e9152c182a8d46b9
C9255 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\finite_29q.py | 178 | contains "def choose_29q"
C9315 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\finite_29q.py | 12 | contains "P12_29Q_SYNTHETIC_NO_TRUTH"
C9241 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_RUNWAY_29Q.md | 9 | contains "保持两次实余核对"
C6443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40
C9914 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\scan_q5.txt | 4cdd43f3bdc694cb0087dc2e5822471a6a11d5c8d759aea25ab412b65e624764
C7105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312
C7111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\test.py | 5f0fba71a87241dd44b96b04b8b3d3026ee3b93abdc222ec8e87616ef3fb6274
C9945 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 8 | contains "Expect two accepts and ten rejects"
C9946 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 6 | contains "accepted ordinary"
C9948 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 8 | contains "rejected unit"
C9951 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 14 | contains "rejected bad_room"
C9947 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 7 | contains "accepted unknown"
C9949 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 16 | contains "rejected bad_claim"
C9950 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 17 | contains "rejected bad_number"
C9913 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\scan_q5.py | 9ea6bb4e89cd4ed5c9941de83d908c9aeb52fc73d8e5868b7102588f4fc8921e
C9915 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\lex_q5.py | 46a5fe23d872728ec0c6539d6f3b905a1f6cfe3e27bc6f282430886081d9824c
C9916 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\lex_q5.txt | ecb1ef354af2cf182567db39cc0849844a582eed2c5948780da384862d67fd7c
C9939 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\scan_q5.txt | 102 | contains "31731 32055"
C9940 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_q5\records\scan_q5.txt | 103 | contains "FLAG lexical occurrences only"
```
