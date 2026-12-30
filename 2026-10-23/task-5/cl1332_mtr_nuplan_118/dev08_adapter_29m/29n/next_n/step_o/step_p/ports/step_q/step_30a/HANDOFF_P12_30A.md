# P12 30A 原环境岗资源回执与交口 [C3000][C3001]
Tier 1 - 本次资源观察只供统筹按当次预算独核，未获作业许可 [C3102][C3103]。
Action: none
台北 2026-12-30 10:45。本号 12873 已于原会话交还。现场仅此笔，回执沿用，不申请新测量 [C3116][C3110][C3131]。

## 第 0 步 [C3000][C3001][C7012][C7013]
依第七版 research-core、research-analysis 与核对纪律 v4 核相邻回执存在、末行 PASS、记录填后摘要和所给两件摘要均符。核本单十六份绑定文件，内含四组正文及回执。计划编号单列。原合成载明两正十反，旧命令的许可与资源量均未沿用。统筹指定原岗测量、统筹独核，原两演练保持，指派范围、凭据与命令均未见具体矛盾 [C3104][C3002][C3003][C3004][C3005][C3105][C3106][C7014][C7015][C7179][C7180][C7190][C7191][C7193][C7194][C7096][C7097][C3100][C3101][C3102][C3103]。
本会话台北 10:28:02 收实名交口，发前只列原口编号，末号 12872，未打开其他任务日志。按本次交口和既有记录未见本号已用、撤销或同单在途。一小时内只按 T5 原包装器以原绝对路径发送。首句只取设备工具帮助并丢弃，不查他人作业或研究数据 [C3109][C3107][C3108][C3005][C3100][C7106][C7189][C3006][C3128][C3131]。

## 1　实退、交还和可用量 [C3006][C3007][C3008]
- 台北 2026-12-30 10:29:45 至 10:29:47。号 12873，包装器退出 0、SSH 实退 0、错误流空。原窗口、命令、元记录和回显核合。10:29:55 本岗已在原会话报号交还 [C3111][C3112][C3115][C3116][C3117][C3121][C3110][C3127][C3009]。
- 原存 T5/cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241。meta.json 第 1 至 10 行，request.txt 第 1 至 252 行，stdout.txt 第 1 行共 1096 字节，stderr.txt 空。原发送为 combined_29p.sh 的 LF 字节，请求留档按 Windows CRLF 写入另核。命令原件在 records/issued_30a.json 及底单第 133 行 [C3009][C3010][C3011][C3012][C3142][C3143][C3144][C3145][C7106][C3113][C3114][C3006][C3128]。
- 外层原流摘要为 7be1fcc96666ae9bce58a4b9e54d1eb1951afff23111a887cfd2971b35143fbd [C3011][C3118]。控制的 raw_sha256 取原接收器的内层 projection_sha256，见 records/receive_30a.txt 第 42 行 receiver inner 原值 [C3119]。两者分别核真后绑定同一代。原帧采样结束 1798597787602500100 纳秒 [C3133][C3134][C3135][C7107][C3008][C3121]。
- CPU 为 24000000 微核、亲和 24 核、PID 余量 337771、可用内存 58150514688 字节。按系统另留 8 GiB、每格整树 32 GiB 的原预算，未扣待体现增长前，一格余 15200841728 字节，两格缺 19158896640 字节。当时两格无法同时满足该预算，一格还需核承诺、任务槽及实际需求 [C3122][C3140][C3141][C3125][C3126][C7096][C7097][C3103]。
- home 同柄数为 193689292800 字节、231134831 个节点、分配单位 4096 字节。三类均报 inactive_report，候选量同盘面。policy、effective_quota 与 commitments 均空，未知外部限额保留未知。有限投入由统筹在原锁内以同代凭据及当次预算调用 choose_29q，未作分配、承诺或入场判定 [C3120][C3123][C3124][C3011][C7107][C6443][C9207][C3102][C3103]。

## 2　验收计划与原证复用 [C7105][C7111][C7108]
沿原计划第八、九行，完整脚本路径和 SHA-256 见文末。手例两正十反的首次输出照用，未重跑。逐值实收由 receive_30a.py 完成，程序和原件前后摘要核回 [C3132][C3133][C3139][C4812][C4813][C3106][C3007][C3008][C3127]。

|性质及脚本 [C7111]|预期及来源 [C7105]|须过的用例 [C7108]|单字段须拒 [C7108]|
|---|---|---|---|
|分配单位 test.py [C7111]|正且同一 [C3132]|普通帧 [C7108]|末次单位变动 [C3132]|
|同卷余量 test.py [C7111]|同柄极小值相符 [C3132]|普通帧 [C7108]|单改余量 [C3136]|
|计费边界 test.py [C7111]|未知留空 [C3132]|项目未决帧 [C7108]|填入策略 [C3137]|
|原口身份 test.py [C7111]|同号同代 [C3133]|原号一致 [C7108]|换成他号 [C3138]|

## 3　前提文件与破坏性命令扫描 [C3013][C3014][C3015][C3016]
自用 Codex 扫描读取本会话第 32954 至 33522 行，原样附 records/scan_30a.txt。逐行标明工具、背景、前提与所支撑的陈述，另有 records/lex_30a.txt 的命中上下文。命令事件 82、调用 68、编辑 28，类别交叠，无未解析行。词命中分布于八个事件，含第 33387 行原口一次，其余为文稿、代码和扫描操作。该段未见删除或第二次接站 [C3129][C3130][C3128][C3131][C3016]。
原包装器按设计保存两流、请求与元记录并追加本机索引，未读索引。门按设计读取已引用文件。手补截止后本单自扫、词项核对、脚本及输出、本文、填时稿、回执和门的读回，均为工具。第 1 节预算入口为前提，第 2 节原合成为前提。交叉的 P06 单独记账。本单未见应有却缺的具名文件，不推断外部限额或扫描范围外状态 [C7189][C9207][C7105][C7111][C7108][C3013][C3014][C3015][C3016][C3124]。

SUPERSEDED-OK OBSERVE_P12_ND_DT_30A.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C3000]。
SUPERSEDED-OK CLAIMS_OBSERVE_P12_ND_DT_30A.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3001]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK zero_30a.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3002]。
SUPERSEDED-OK zero_30a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3003]。
SUPERSEDED-OK before_30a.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3004]。
SUPERSEDED-OK before_30a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3005]。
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
SUPERSEDED-OK issued_30a.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C3006]。
SUPERSEDED-OK receive_30a.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3007]。
SUPERSEDED-OK receive_30a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3008]。
SUPERSEDED-OK meta.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C3009]。
SUPERSEDED-OK request.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3010]。
SUPERSEDED-OK stdout.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3011]。
SUPERSEDED-OK stderr.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3012]。
SUPERSEDED-OK receive.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7107]。
SUPERSEDED-OK resource_o.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6443]。
SUPERSEDED-OK finite_29q.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9207]。
SUPERSEDED-OK PLAN.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7105]。
SUPERSEDED-OK test.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7111]。
SUPERSEDED-OK first.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7108]。
SUPERSEDED-OK ready_p12.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4812]。
SUPERSEDED-OK ready_p12.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4813]。
SUPERSEDED-OK scan_30a.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3013]。
SUPERSEDED-OK scan_30a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3014]。
SUPERSEDED-OK lex_30a.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3015]。
SUPERSEDED-OK lex_30a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3016]。

```claims
C3000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_DT_30A.md | cb22aa3350577e747e700f4a90ca2b2622658e8f38b1dbf47c9f153817e6f4ad
C3001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OBSERVE_P12_ND_DT_30A.txt | 97663058a7bb3e40b0f373fd3765b18a27f4f7b506fd94bd71eccc5d5a13932f
C3102 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_DT_30A.md | 7 | contains "不明计费保留未知"
C3103 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_DT_30A.md | 8 | contains "不含运行许可"
C3116 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 30 | contains "original number observed= 12873"
C3110 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\lex_30a.txt | 15 | contains "33393 2026-12-30T02:29:55.914Z assistant message"
C3131 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\scan_30a.txt | 185 | contains "#12873 on 2026-12-30"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3104 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\zero_30a.txt | 4 | contains "last observed= RESULT: PASS"
C3002 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\zero_30a.py | 275dc7c73893ea4fe90792a8ef165376fba10eb4a0c95625ab3d6764afa4081a
C3003 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\zero_30a.txt | c8c8e3fc62c9c3398fad4e62185383eea1385273531d277658c6f626056f8d92
C3004 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\before_30a.py | ed0031ae1fe664e4111cbb9d0f074e94eda6e185d1da850e2366fecdc1376a9b
C3005 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\before_30a.txt | ed88a85ab89b8bcc761e46b9d6b16425795e8780e8cbcbd66c8cf99d02334f1d
C3105 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\before_30a.txt | 53 | contains "bound files observed= 16 expected= 16"
C3106 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\before_30a.txt | 147 | contains "2 accepted, 10 rejected"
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
C3100 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_DT_30A.md | 5 | contains "实名交口后一小时内"
C3101 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_DT_30A.md | 6 | contains "combined_29p.sh"
C3109 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\lex_30a.txt | 8 | contains "33334 2026-12-30T02:28:02.382Z"
C3107 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\before_30a.txt | 148 | contains "12872]"
C3108 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\before_30a.txt | 470 | contains "observed= True expected= True"
C7106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C3006 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\issued_30a.json | 0ec5bacd737fad3b6ba727b00ba2494fb8750a6ba247f1305245159a7d621d1d
C3128 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\scan_30a.txt | 133 | contains "shell 33387"
C3007 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\receive_30a.py | 60ee5ca9770d2501b99da67f6e22603fd06b940c7de7b01e14cb48436bab26ad
C3008 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 8d63a7fbaa00432fd2305f0efb7f1219807c84f585c18271f0af2a0b59ec3717
C3111 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 14 | contains "request command observed="
C3112 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 15 | contains "wrapper return observed= 0 expected= 0"
C3115 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 28 | contains "error bytes observed= 0 expected= 0"
C3117 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 31 | contains "actual ssh return observed= 0"
C3121 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 45 | contains "Taipei wrapper interval 2026-12-30T10:29:45"
C3127 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 57 | contains "RESULT: PASS"
C3009 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12873_10.4.42.241\meta.json | be56e31ab72217de3f774bb56e64ce7416c9833fd8553da9540e1ed178f6134f
C3010 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12873_10.4.42.241\request.txt | a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134
C3011 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12873_10.4.42.241\stdout.txt | 7be1fcc96666ae9bce58a4b9e54d1eb1951afff23111a887cfd2971b35143fbd
C3012 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12873_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C3142 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 17 | contains "lines 10 bytes 393"
C3143 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 19 | contains "lines 252 bytes 11428"
C3144 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 21 | contains "lines 1 bytes 1096"
C3145 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 23 | contains "lines 0 bytes 0"
C3113 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 24 | contains "request copy CRLF SHA observed="
C3114 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 25 | contains "LF original SHA observed="
C3118 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 41 | contains "receiver outer observed="
C3119 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 42 | contains "receiver inner observed="
C3133 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9 | contains "raw_sha256"
C3134 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 45 | contains "projection_sha256=sha(raw)"
C3135 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 12 | contains "Control.raw_sha256"
C7107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c
C3122 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 46 | contains "24000000 24 337771 58150514688"
C3140 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 5 | contains "32 GiB"
C3141 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 6 | contains "8 GiB"
C3125 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 49 | contains "cells 1 RAM remaining bytes 15200841728"
C3126 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 50 | contains "cells 2 RAM remaining bytes -19158896640"
C3120 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 43 | contains "measurement only observed="
C3123 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 47 | contains "193689292800 231134831 4096"
C3124 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\receive_30a.txt | 48 | contains "None external UNKNOWN"
C6443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40
C9207 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\finite_29q.py | 881bdf616cf40131d3bf8fb5be2e1970e311475d61f21477e9152c182a8d46b9
C7105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312
C7111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\test.py | 5f0fba71a87241dd44b96b04b8b3d3026ee3b93abdc222ec8e87616ef3fb6274
C7108 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b
C3132 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 8 | contains "Expect two accepts and ten rejects"
C3139 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 18 | contains "2 accepted, 10 rejected"
C4812 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\ready_p12.py | 2ce9a54c5b44bf73e90deb74af5ae6052b2ad494e9c36da6e4fdfd904fa8e797
C4813 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\ready_p12.txt | 0436cdbf437e281cb304f552c9dfa5cd9260d542536b130eaff06caaeb969fd1
C3136 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 14 | contains "synthetic rejected bad_room room"
C3137 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 15 | contains "synthetic rejected bad_policy volume"
C3138 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 17 | contains "synthetic rejected bad_number transport"
C3013 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\scan_30a.py | 7b17bfa169d7c791749e289db0d7e2c76c7c108e62a384e0e103ff94404f1a57
C3014 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\scan_30a.txt | 64afa65e515e096ba63dadb324a271d710b84c4d6ebe794738141f639619ef75
C3015 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\lex_30a.py | 454a9d6d3d89164cd1475cadd11d69facbd5f4de3b12ec5253a2c47d0cd46e9b
C3016 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\lex_30a.txt | f77d8cd001069cd384e9d028f99c5599d0a1f19005676197e63a7a42b72084ca
C3129 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\scan_30a.txt | 182 | contains "SUMMARY 32954 33522"
C3130 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\scan_30a.txt | 183 | contains "FLAG lexical occurrences only"
```
