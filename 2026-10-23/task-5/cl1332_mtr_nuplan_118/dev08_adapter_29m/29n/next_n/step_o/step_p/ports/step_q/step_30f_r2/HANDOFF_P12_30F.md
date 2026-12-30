# P12　30F NDPNet 现场余量和短口交还 [C4200][C4201]
Tier 1 - 环境岗单次只读，交统筹复核，未办作业准入 [C4252][C4253]。
Action: none
台北 2026-12-30 11:40。第 12882 号原口实退，已在本会话交还。原第 12879 号仅作对照 [C4295][C4296][C4326][C4312][C4314][C4330]。

## 第 0 步　派发与发前 [C4200][C4201][C4202][C4203]
第七版 research-core、research-analysis 和核对纪律 v4。先核相邻回执实有、末行 PASS、所记填时摘要及两件原摘要。第 44 行沿用旧验收计划。第 5、42 行另批新作业开始后的独立一帧，原手例复用。新旧角色均为环境岗量、统筹独核。前次原号已交还，未从其他进程核作业状态。分工、原口、只读范围和先前演练未见与派发理由相反的原证 [C4250][C4251][C4252][C4254][C4255][C4256][C4257][C4273][C4277][C4278][C3917][C3918][C7012][C7013][C7014][C7015][C7190][C7191][C7179][C7180][C7193][C7194]。
台北 11:34:09 接实名交口，发前助手首拒后 11:35:29 报停交还。11:35:54 统筹同号重新交口并限定修复。沿最早一小时时窗核回十六件、四对绑定回执及两个计划标识，另核前次交接。只列原口编号，末号 12881，下一号未用。本会话本单无已发、在途或撤回证据。原口与专属口按交接分开。发前及运行后原请求与包装器摘要相符 [C4258][C4265][C4268][C4271][C4274][C4275][C4276][C4279][C4280][C4281][C4282][C4283][C4284][C4285][C4215][C4309][C4310][C4250][C4299]。

## 1　实测和预算接入 [C4216][C4217][C4218]
- 台北 2026-12-30 11:37:02 至 11:37:04，包装器退出 0、SSH 实退 0、错误流空。11:37:14 原会话报量并交还。采样结束 1798601824390213234 纳秒。外层原流摘要 fc4e89316fc97c384f41c2a9268c977b38a9f8dccb454984c570fdc714d25735 [C4221][C4295][C4286][C4296][C4294][C4297][C4298][C4299][C4300][C4303][C4326]。
- 控制输入 raw_sha256 取原接收器 projection_sha256，对应本目录 records/receive_30f.txt 第 42 行。内层原值以该行和第 45 行的同代采样时点交接。政策、有效额度和承诺均空，计费适用性三项均为 inactive_report。外部约束未知 [C3733][C3734][C3735][C4301][C4302][C4303][C4306][C7107][C6443][C4218]。
- 第 12882 号可用内存 78292377600 字节，约 72.915 GiB。CPU 配额 24000000 微核，亲和集合 24 核，PID 余量 337765。home 可用 193687629824 字节及 231134694 个节点，分配单位 4096 字节 [C4304][C4305][C4321][C4218]。
- 相比同主机、同账户、同目录第 12879 号，六项中内存增加 35124576256 字节、home 余量减少 425984 字节和两个节点，另外三项不变。时间严格更晚，仅报告差值，不推断进程归因 [C3911][C4221][C4312][C4313][C4314][C4315][C4316][C4317][C4318][C4319][C4320]。
- 只按原预算新增一格 NDPNet 32 GiB、系统另留 8 GiB，余 35342704640 字节，约 32.915 GiB。两格同预算情形余 982966272 字节，约 0.915 GiB。均未扣除承诺中尚未反映的增长。统筹仍须根据实际工作集、同代任务槽、增量和其他承诺独核，原时限不变 [C3740][C3741][C7096][C7097][C4307][C4308][C4253][C4254]。

## 2　发前助手首错与修订 [C4204][C4205][C4206]
- 首证在相邻 step_30f/records/before_30f.txt 第 18、26 行与 terminal_before_30f.txt。本机发前助手第十五个引用 C7096 字串比对退出 1，尚未读到实际预算文件。原值诊断见同目录 diag_pre30f.txt 第 19、81、149、160 行。派发和上次模板原值相同，本岗生成助手时整段替换阶段名，连带将第 92 行摘要中两处 30e 写为 30f [C4259][C4260][C4261][C4262][C4263][C4264][C4323][C3904][C4207][C4208]。
- 按同号续令在 step_30f_r2 只恢复该字段，原记录不动。原因与反向逐字节复核在旧目录 records/amend_f.txt，差异在本目录 records/before.diff。零步原输出原样带入。新版 before_30f_r2.py 完整复核一次，预算原件、派发引证与独立预期均合。现场命令、脚本、验收预期不变，首拒未发生站端请求 [C4266][C4267][C4268][C4269][C4270][C4281][C4285][C4311][C4323][C4324][C4325][C4209][C4210][C4211][C4212][C4213][C4215]。

## 3　验收计划与原件 [C7105][C7111][C7108]
沿原计划第八、九行和原脚本 test.py，完整路径及 SHA-256 在文末。原始两正十反复用，不重跑。读数核回使用 receive_30f.py，复用原接收器，新增同一目录前后六项差额，未改原值或判据 [C3732][C3733][C3739][C4273][C4217][C4218][C4313][C4322]。

|性质和脚本 [C7111]|预期及来源 [C7105]|须过 [C7108]|单字段须拒 [C7108]|
|---|---|---|---|
|分配单位 test.py [C7111]|正且相同 [C3732]|普通帧 [C7108]|只变末次单位 [C3732]|
|同卷余量 test.py [C7111]|同柄极小值 [C3732]|普通帧 [C7108]|只改余量 [C3736]|
|计费 test.py [C7111]|未知留空 [C3732]|项目未决帧 [C7108]|只填策略 [C3737]|
|原口 test.py [C7111]|同号同代 [C3733]|原号一致 [C7108]|只换编号 [C3738]|

## 4　前提文件与破坏性命令扫描 [C4223][C4224]
原样附本目录 records/scan_30f.txt，来源为本会话 Codex 记录第 34850 至 35034 行。命令事件 36、调用 20、编辑 10，分类交叠，无未解析行。底单逐项列前提及节号、背景、工具。六个命中事件分别为前份交接引注、发前查重文本、一次原口调用与其命令、扫描编制和选行。未见删除、发信号或额外请求 [C4327][C4328][C4332][C4333][C4334][C4325][C4335][C4336][C4331]。
原命令见 records/issued_30f.json 与底单第 63 行。T5 根目录按绝对路径送原 combined_29p.sh 一次。首句只取帮助并丢弃。包装器按设计在本机写出并追加索引，未读索引内容。T5/cl131_post_seed2_tools/phase_b/ssh_log/12882_10.4.42.241 内 meta.json 第 1 至 10 行、request.txt 第 1 至 252 行、stdout.txt 第 1 行共 1096 字节、stderr.txt 空。LF 原件和 CRLF 请求副本分别核合。前次仅用旧记录原流一行及交接。本次未查其他作业或研究数据 [C4251][C4252][C4272][C7106][C7189][C4216][C4219][C4220][C4221][C4222][C4287][C4288][C4289][C4290][C4291][C4292][C4293][C4325][C4329][C4330]。
手补扫描程序与输出、本文及填时、相邻回执、固定文证门及摘要读回为工具。原门按设计核所列依据，未以本次计量声明具名文件缺失。两份同名原流分属前后两次，仅作第 1 节同口径对照 [C3911][C4221][C4330][C4331][C4224]。

SUPERSEDED-OK OBSERVE_P12_ND_30F.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4200]。
SUPERSEDED-OK CLAIMS_OBSERVE_P12_ND_30F.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4201]。
SUPERSEDED-OK zero_30f.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4202]。
SUPERSEDED-OK zero_30f.txt 同一原证在新目录保留逐字副本 [C4203][C4213]。
SUPERSEDED-OK HANDOFF_P12_30E.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C3917]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12_30E.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3918]。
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
SUPERSEDED-OK before_30f_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4215]。
SUPERSEDED-OK issued_30f.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4216]。
SUPERSEDED-OK receive_30f.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4217]。
SUPERSEDED-OK receive_30f.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4218]。
SUPERSEDED-OK stdout.txt 两号同名原流分别给出前次对照与本次现场实证 [C3911][C4221]。
SUPERSEDED-OK receive.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7107]。
SUPERSEDED-OK resource_o.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6443]。
SUPERSEDED-OK P12_BUDGET_29N.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7096]。
SUPERSEDED-OK CLAIMS_P12_BUDGET_29N.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7097]。
SUPERSEDED-OK before_30f.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4204]。
SUPERSEDED-OK before_30f.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4205]。
SUPERSEDED-OK terminal_before_30f.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4206]。
SUPERSEDED-OK before_30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3904]。
SUPERSEDED-OK diag_pre30f.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4207]。
SUPERSEDED-OK diag_pre30f.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4208]。
SUPERSEDED-OK amend_f.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4209]。
SUPERSEDED-OK amend_f.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4210]。
SUPERSEDED-OK before_30f_r2.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4211]。
SUPERSEDED-OK before.diff 只引用本单指定原版及其对应角色，旧许可不沿用 [C4212]。
SUPERSEDED-OK PLAN.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7105]。
SUPERSEDED-OK test.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7111]。
SUPERSEDED-OK first.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7108]。
SUPERSEDED-OK scan_30f.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4223]。
SUPERSEDED-OK scan_30f.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4224]。
SUPERSEDED-OK combined_29p.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C7106]。
SUPERSEDED-OK ssh_log.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7189]。
SUPERSEDED-OK meta.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4219]。
SUPERSEDED-OK request.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4220]。
SUPERSEDED-OK stderr.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4222]。

```claims
C4200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30F.md | d2c39bcb66edd811ae476e6dd77afa498dad2f37cd76cbfdd2521c1c8982a08c
C4201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OBSERVE_P12_ND_30F.txt | d3ccc808a8bf1966d3437683538fec0ee18454447a0428707a98100ea74d090a
C4252 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30F.md | 7 | contains "不明计费保留未知"
C4253 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30F.md | 8 | contains "这一口不含运行许可"
C4295 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 30 | contains "original number observed= 12882"
C4296 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 31 | contains "actual ssh return observed= 0"
C4326 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 66 | contains "RETURNED 34999 2026-12-30T03:37:14.043Z 12882"
C4312 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 59 | contains "new measurement strictly later observed= True"
C4314 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 61 | contains "old end ns"
C4330 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 85 | contains "Background local #12879"
C4202 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\zero_30f.py | d5fd6e7e5109feada2471396a8c3239da78e36e683275d25e453c8fdd49b2099
C4203 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\zero_30f.txt | 62ba67ac965194135de8121e1e736a975427e51b414daa2c116192bc1037e021
C4250 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30F.md | 5 | contains "交口后一小时内单独执行"
C4251 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30F.md | 6 | contains "唯一脚本是 combined_29p.sh"
C4254 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30F.md | 42 | contains "新作业开始后的即时独立更新"
C4255 | line | T5\cl_mainline_coord_resume_20261226\takeover\OBSERVE_P12_ND_30F.md | 44 | contains "P12Q-30A.P1-P3"
C4256 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\zero_30f.txt | 4 | contains "last observed= RESULT: PASS"
C4257 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\zero_30f.txt | 6 | contains "recorded SHA observed= True"
C4273 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 147 | contains "2 accepted, 10 rejected"
C4277 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 478 | contains "earlier receipt closed observed= True"
C4278 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 479 | contains "distinct call observed= True"
C3917 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\HANDOFF_P12_30E.md | c46ff80c772d94b45f75c444e47f37d42501e43a8ace9715621d6b25aac8e7b8
C3918 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\CLAIMS_HANDOFF_P12_30E.txt | 370e865d33acfbfc71793ee59e24a8ef592421d961ee9767fb096d849ebccab3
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
C4258 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\zero_30f.txt | 72 | contains "HANDOFF 34897 2026-12-30T03:34:09.350Z"
C4265 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\diag_pre30f.txt | 161 | contains "RAW handback 34939"
C4268 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\amend_f.txt | 34 | contains "HANDOVER 34957 2026-12-30T03:35:54.383Z"
C4271 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 53 | contains "bound files observed= 16"
C4274 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 148 | contains "12879, 12880, 12881"
C4275 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 152 | contains "approved reader observed="
C4276 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 153 | contains "approved wrapper observed="
C4279 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 481 | contains "next observed= 12882"
C4280 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 484 | contains "only two plan references observed= True"
C4281 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 485 | contains "prior submit in session observed= []"
C4282 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 486 | contains "not issued observed= False"
C4283 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 487 | contains "clock from signed window observed= True"
C4284 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 488 | contains "dispatch root observed="
C4285 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 491 | contains "RESULT: PASS"
C4215 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | bb2784acf0447b1b3466dc3c5043bc37ef8b6ce99e46814ffe55c7728a4b0830
C4309 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 51 | contains "post C7106 observed="
C4310 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 53 | contains "post C7189 observed="
C4299 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 40 | contains "30F slot observed= True"
C4216 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\issued_30f.json | bbcc0194f33771ab4ff7b1f9610c99adc767d1f869adc465b52f692301b1b7b8
C4217 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\receive_30f.py | d0c165f4e7322d0d44196ea4e942930b62f45688be22988849eda0bfec603b54
C4218 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | a024afc07a38fa4bb256d194539e7c212515f73dc02dfb9c7b1e5fe70642b7c4
C4221 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12882_10.4.42.241\stdout.txt | fc4e89316fc97c384f41c2a9268c977b38a9f8dccb454984c570fdc714d25735
C4286 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 15 | contains "wrapper return observed= 0"
C4294 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 28 | contains "error bytes observed= 0"
C4297 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 32 | contains "terminal LF view observed="
C4298 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 39 | contains "2026-12-30T11:37:02+08:00"
C4300 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 41 | contains "receiver outer observed= fc4e89316fc97c38"
C4303 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 45 | contains "1798601824390213234"
C3733 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9 | contains "raw_sha256"
C3734 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 45 | contains "projection_sha256=sha(raw)"
C3735 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 12 | contains "Control.raw_sha256"
C4301 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 42 | contains "receiver inner observed= c4d404c4e0882d16"
C4302 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 43 | contains "measurement only observed="
C4306 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 48 | contains "None external UNKNOWN"
C7107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c
C6443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40
C4304 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 46 | contains "24000000 24 337765 78292377600"
C4305 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 47 | contains "193687629824 231134694 4096"
C4321 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 68 | contains "GiB sample 72.915"
C3911 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12879_10.4.42.241\stdout.txt | eb0776eb9e4aa0c7ee06d042e4d84d32862aa6c9664d8dafeddb078d5450e77b
C4313 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 60 | contains "scope host device account"
C4315 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 62 | contains "quota_microcores #12879"
C4316 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 63 | contains "affinity_count #12879"
C4317 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 64 | contains "pid_headroom #12879"
C4318 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 65 | contains "delta 35124576256"
C4319 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 66 | contains "delta -425984"
C4320 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 67 | contains "delta -2"
C3740 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 5 | contains "32 GiB"
C3741 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 6 | contains "8 GiB"
C7096 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C7097 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_BUDGET_29N.txt | f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7
C4307 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 49 | contains "35342704640 GiB 32.915"
C4308 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 50 | contains "982966272 GiB 0.915"
C4204 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\before_30f.py | b1096a4aca55247812d77a1ac3a871ae45712462e1e6b86d7d5fd56aa98c6bfc
C4205 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\before_30f.txt | b32931ed1e4f03fbdb876794865eac37f41a95c48645b80113871a3becd44006
C4206 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\terminal_before_30f.txt | 6949b7a39c66fe749b4f6052fff1f72793745f90d37fd306b961001421634cec
C4259 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\before_30f.txt | 18 | contains "30F C7096 observed= False"
C4260 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\before_30f.txt | 26 | contains "ValueError: 30F C7096"
C4261 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\diag_pre30f.txt | 19 | contains "60fe30ee6207a78d"
C4262 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\diag_pre30f.txt | 81 | contains "60fe30ee6207a78d"
C4263 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\diag_pre30f.txt | 149 | contains "60fe30fe6207a78d"
C4264 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\diag_pre30f.txt | 160 | contains "replaceAll('30e','30f')"
C4323 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 34 | contains "shell 34930"
C3904 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30e\before_30e.py | 1163d36585e6f7124290fd8abfd5653233202ebe1ba42d81c9abda7ef45cb80c
C4207 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\diag_pre30f.py | ecdd65805d9fc4ec1d7a1e2fd8d755cc46a81c128e3a130bc5a33fe0b17afb2e
C4208 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\diag_pre30f.txt | 31bd3ecb82ef0ccb96164e627ca57f1db19bcdfcee76c45a372af16bad90c96d
C4266 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\amend_f.txt | 19 | contains "only two substituted bytes observed= 2"
C4267 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\amend_f.txt | 20 | contains "Sole edit in new assistant line 92"
C4269 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 18 | contains "30F C7096 observed= True"
C4270 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 50 | contains "P12_BUDGET_29N.md observed= 60fe30ee"
C4311 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 55 | contains "post C7096 observed="
C4324 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 56 | contains "shell 34981"
C4325 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 63 | contains "shell 34991"
C4209 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\amend_f.py | 5bf71e79be4ffacb8944d6cb8db8a7cf6b0239be96b1600b199b90f7ad1ebbd3
C4210 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f\records\amend_f.txt | 24eb7ee4510646ae89dd755f000bf37547b6a164b6a24cf017dc6b1fd99f212f
C4211 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\before_30f_r2.py | 7c2dc5012a774c20a805120d58d618c0adb945d558cc12a153741c6b38f23957
C4212 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before.diff | 3b2396c0484247e564a862c30657a28b2c949b64a7d977b939ed68c3f996e9c5
C4213 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\zero_30f.txt | 62ba67ac965194135de8121e1e736a975427e51b414daa2c116192bc1037e021
C7105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312
C7111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\test.py | 5f0fba71a87241dd44b96b04b8b3d3026ee3b93abdc222ec8e87616ef3fb6274
C7108 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b
C3732 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 8 | contains "Expect two accepts and ten rejects"
C3739 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 18 | contains "2 accepted, 10 rejected"
C4322 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 71 | contains "RESULT: PASS"
C3736 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 14 | contains "synthetic rejected bad_room room"
C3737 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 15 | contains "synthetic rejected bad_policy volume"
C3738 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 17 | contains "synthetic rejected bad_number transport"
C4223 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\scan_30f.py | 224ea92c95de9df34bab7644721875179f7b676b3ffca3a55243d2c1f8410151
C4224 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 8fce94cb19088c8f61fe425f9cf18153d682c0a2046ec97fad00a83bcefc6ddd
C4327 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 81 | contains "SUMMARY 34850 35034"
C4328 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 82 | contains "FLAG lexical occurrences"
C4332 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 8 | contains "CONTEXT 34863"
C4333 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 28 | contains "CONTEXT 34920"
C4334 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 59 | contains "CONTEXT 34988"
C4335 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 75 | contains "CONTEXT 35027"
C4336 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 79 | contains "CONTEXT 35033"
C4331 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 152 | contains "after cutoff covered by hand"
C4272 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\before_30f_r2.txt | 146 | contains "nvidia-smi --help"
C7106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4219 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12882_10.4.42.241\meta.json | cb7caf0d6bdd1be09a3d60668517e63d2aaca89c4664b36b25df483a83fb430e
C4220 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12882_10.4.42.241\request.txt | a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134
C4222 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12882_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C4287 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 17 | contains "lines 10 bytes 393"
C4288 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 19 | contains "lines 252 bytes 11428"
C4289 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 21 | contains "lines 1 bytes 1096"
C4290 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 23 | contains "lines 0 bytes 0"
C4291 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 24 | contains "request copy CRLF SHA"
C4292 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 25 | contains "LF original SHA"
C4293 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\receive_30f.txt | 26 | contains "outer stream SHA"
C4329 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30f_r2\records\scan_30f.txt | 84 | contains "SSH only for 30F"
```
