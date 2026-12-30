# P06 30A　CL149 单件安装实退与环境交接 [C3200][C3201]
Tier 1 - 环境岗只交单件静态安装原证，正式核收由版本岗另办 [C3301][C3302]。
Action: none
台北 2026-12-30 11:00。第 12874 号原件已报。新建软件一件，禁用范围与生产端定义待核状态不变 [C3358][C3226][C3345][C8150]。

## 第 0 步 [C3200][C3201]
依第七版 research-core、research-analysis 及核对纪律 v4 核相邻回执存在、末行 PASS、填时字节及所记摘要相同。二十三份绑定文件和四组文证均符，两个计划号单列。原八件回执只及八件。本次另存独立门，原版本岗明确静解包和手例范围，本岗只补实际安装程序的内存写回。未发现与原派发理由冲突的原证 [C7012][C7013][C7014][C7015][C3202][C3203][C3204][C3205][C3303][C3313][C7814][C7815][C7934][C7935][C8150][C8151][C8152][C8153][C3308][C3309][C8121][C8122]。
自拟计划首拒是第 12 行表头漏引注。原稿、拒件、首次退出均保留在 step_30a。台北 10:43:14 报未发送交口。统筹 10:44:36 确认原额未用并批更正，10:47:55 再明确在办项先退。另目录只补表头原引证，自动填时另记，两程序逐字保留。原计划只作首拒证据，此目录同名件取代其验收用途 [C3208][C3209][C3210][C3352][C3354][C3355][C3342][C3343][C3344][C3211][C3212][C3213][C3214][C3215][C3216][C3217][C3353][C3206][C3207][C3218][C3219]。

## 1　当次实退及版本岗接收 [C3300][C3301][C3302]
- 仅据原口目录编号、统筹交接及本岗原证，未见同号已用、在途或撤回。末号 12873。台北 2026-12-30 10:48:22 至 10:48:24 取得第 12874 号。现场接收器保留第一窗的原核验，实际受理按新窗另核，两次重交时点均覆盖本次起止。10:48:44 本笔报号归槽，此后同一独占口办身份单，在 10:50:50 交还。两笔实退先后分明 [C3222][C3223][C3320][C3321][C3322][C3328][C3343][C3344][C3345][C3346][C3433][C3434][C3348][C3349][C3351]。
- 原命令在 records/issued_149a.json 及命令底单第 149 行。原证 T5/cl131_post_seed2_tools/phase_b/ssh_log/12874_10.4.42.241。meta.json 第 1 至 10 行，request.txt 第 1 至 241 行，stdout.txt 第 1 至 4 行 227 字节，stderr.txt 空。请求为 LF 原件，留档按 Windows 换行另核。包装器及 SSH 均退 0，终端回显及原四行逐字核合 [C3224][C3225][C3226][C3227][C3228][C3229][C3230][C3323][C3324][C3325][C3326][C3327][C3329][C3330][C3331][C3332][C3333][C3337]。
- 同号输出和 EXPECTED_7.txt 一致，SHA-256 为 e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836 [C3229][C878]。新叶 p06_cl149_29q7_01 内只有 cl149_gate.py，8172 字节，按程序写后逐字读回、复核同一文件和新目录集合。未调用已装门，未取业务输入、标签或评分，未重装八件 [C877][C3301][C3305][C3306][C7936][C3229][C3331][C3358]。
- 交原版本岗按独立三锚调用 route_7.readback。请求、源码、发行文件分别见文末 C877、C7936、C7937，另给本号元记录、真实外退和双流。接收上限 STATIC1_ONLY，历史仍待证，授权位为假。本岗不代办该岗核收。匹配表的正式写出和场景绝对时间定义仍各须原端依据 [C870][C3334][C3335][C3336][C877][C7936][C7937][C897][C3224][C3227][C3229][C3230][C8150]。

## 2　计划与验收 [C3212][C3213][C3214]
共用本目录 rehearse_149a.py a8cb16c3110a77024659ee800385b15aa3b20e73e86f351404bf4150f2256662 执行原请求内嵌安装程序，手造系统模块，原载荷只按字节处理。receive_149a.py fcffd83b795fb5fcd687124add9ef15f0de0c729b5cabc25fa67758537763b4b 核本岗原流。长路径及原件摘要见文末，按首版先定后跑。原版本岗静态接收由该岗另办 [C3206][C3207][C877][C878][C870][C873][C876][C3302]。

|性质与脚本 [C3206][C3207]|预期与原据 [C3301][C3302]|须过 [C878]|仅改一项须拒 [C873]|
|---|---|---|---|
|主机与范围 [C3206]|原首句、隔离环境与原机身份 [C3311][C3304][C3301]|手造同机同账号原安装程序退出零 [C877]|仅改主机名退 71 [C3312][C877]|
|排他新建 [C3206]|只建一目录和一个软件文件 [C3305][C3301]|手造空叶原字节落位 [C7936]|仅改目标已占，退 74 不写文件 [C3312][C877]|
|逐字节回读 [C3206]|回读和原四行全符，双流分离 [C3306][C3310][C878]|完整回读，原输出逐字相同 [C877]|仅改读回首字节退 76，保留写出 [C3312][C877]|
|同批实退 [C3207]|原命令、窗口、号、主机、双摘要、内外退零和预期全文，错误流空 [C3300][C3302][C7189][C878]|原预期回传配本号 [C878][C897]|仅换回旧号须拒。既有反例引用原版本岗，严禁另发送反例 [C873][C876][C8150]|
本次实际用本目录同字节脚本，完整路径及摘要在文末。手造文件系统中运行请求内的安装程序，不运行负载。正例与三项单改分别退 0、71、74、76。原版本岗旧号反例和静态证据沿用。实收完整对照见 records/receive_149a.txt，结合实际见证，不以手例充现场 [C3218][C3219][C3220][C3221][C3314][C3315][C3316][C3317][C3318][C3319][C3307][C3226][C3333]。

## 3　前提文件和破坏性命令扫描 [C3440][C3441][C3442][C3443]
自用 Codex 会话扫描原件为 records/scan_id7.txt，词项上下文为 records/lex_id7.txt，均在 step_q7。第 33523 至 34054 行有 106 个命令事件、63 个调用和 37 个编辑，类别有交叠，无未解析行。逐件路径按前提及所支撑节号、背景、工具列出。命令底单第 149 与 174 行对应会话第 33903 与 33962 行，各只一次。前者为单件排他落位，后者为独立只读身份。其余命中是文字、参数、扫描和时窗核验的变量 mv。该段未见删除或第三笔现场动作 [C3440][C3441][C3442][C3443][C3337][C3338][C3339][C3340][C3341][C3347]。
原包装器按设计写本机请求、双流、元记录并追加索引，未读索引内容。文证门依其设计读绑定件。扫描后的词项读回、本文、相邻回执、门及摘要读回为手补工具。同一时段内的 P12 文证作背景。后续独立 30C 读数另有底单，不纳入本单。未主张扫描系统内部行为 [C7189][C3441][C3443][C3614][C3616]。
底单中第 4 节为共用审计及编辑工具，适用于本节。第 1 节另有原版本岗交接为前提。发前只列原口编号，不主张未授权路径下文件有无。无本笔具名应到未到件 [C8150][C3223][C3226][C3441]。

SUPERSEDED-OK P06_CL149_INSTALL_30A.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C3200]。
SUPERSEDED-OK CLAIMS_P06_CL149_INSTALL_30A.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3201]。
SUPERSEDED-OK receive_149a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3226]。
SUPERSEDED-OK HANDOFF_CL149_7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8150]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK zero_149a.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3202]。
SUPERSEDED-OK zero_149a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3203]。
SUPERSEDED-OK review_149a.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3204]。
SUPERSEDED-OK review_149a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3205]。
SUPERSEDED-OK HANDOFF_RB_12867.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7814]。
SUPERSEDED-OK CLAIMS_HANDOFF_RB_12867.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7815]。
SUPERSEDED-OK HANDOFF_CL149_6.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7934]。
SUPERSEDED-OK CLAIMS_HANDOFF_CL149_6.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7935]。
SUPERSEDED-OK CLAIMS_HANDOFF_CL149_7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8151]。
SUPERSEDED-OK P06_CLOSURE_29Q7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8152]。
SUPERSEDED-OK CLAIMS_P06_CLOSURE_29Q7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8153]。
SUPERSEDED-OK meta.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8121]。
SUPERSEDED-OK stdout.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8122]。
SUPERSEDED-OK PLAN_ENV149.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C3208]。
SUPERSEDED-OK CLAIMS_PLAN_ENV149.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3209]。
SUPERSEDED-OK gate_PLAN_ENV149.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3210]。
SUPERSEDED-OK reason.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3211]。
SUPERSEDED-OK prep_r2149.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3215]。
SUPERSEDED-OK prep_r2149.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3216]。
SUPERSEDED-OK plan.diff 只引用本单指定原版及其对应角色，旧许可不沿用 [C3217]。
SUPERSEDED-OK rehearse_149a.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3206]。
SUPERSEDED-OK receive_149a.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3207]。
SUPERSEDED-OK before_149a.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3222]。
SUPERSEDED-OK before_149a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3223]。
SUPERSEDED-OK index_id30.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3433]。
SUPERSEDED-OK index_id30.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3434]。
SUPERSEDED-OK issued_149a.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C3224]。
SUPERSEDED-OK request.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3228]。
SUPERSEDED-OK stderr.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3230]。
SUPERSEDED-OK EXPECTED_7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C878]。
SUPERSEDED-OK INSTALL_CL149_7.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C877]。
SUPERSEDED-OK cl149_gate.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7936]。
SUPERSEDED-OK route_7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C870]。
SUPERSEDED-OK PUBLICATION_6.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7937]。
SUPERSEDED-OK CONTACT_7.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C897]。
SUPERSEDED-OK PLAN_LINK7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C873]。
SUPERSEDED-OK verify_7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C876]。
SUPERSEDED-OK ssh_log.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7189]。
SUPERSEDED-OK rehearse_149a.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3221]。
SUPERSEDED-OK scan_id7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3440]。
SUPERSEDED-OK scan_id7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3441]。
SUPERSEDED-OK lex_id7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3442]。
SUPERSEDED-OK lex_id7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3443]。
SUPERSEDED-OK scan_30c.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3614]。
SUPERSEDED-OK lex_30c.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C3616]。

```claims
C3200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL149_INSTALL_30A.md | 9584d1df318e7a28eceb72cf368bbb8c6fc56ab034a9f3dd0e43125c4d826afc
C3201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CL149_INSTALL_30A.txt | 23b636899d57508a0869ef19b95cebadeef77c837fd68be38527a0f78114b59d
C3301 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL149_INSTALL_30A.md | 6 | contains "新建一个专目录及一个文件"
C3302 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL149_INSTALL_30A.md | 7 | contains "输出与原定全文一致"
C3358 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL149_INSTALL_30A.md | 4 | contains "现场只做 CL149 静态候选部署"
C3226 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\receive_149a.txt | 5ae8cdca241cf8052caedbb6088ae0920d2a040992eab9d64cd35a4cc2589bda
C3345 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | 36 | contains "33916 2026-12-30T02:48:44"
C8150 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\HANDOFF_CL149_7.md | b1be97780f61093f01aa143674f36f30e798aa74d15df19dc7efbe902fbf556d
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C3202 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\zero_149a.py | cc19b5a259cfb2a988e33333d46749a7123870f04ccffe6eb1e9db5c81722082
C3203 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\zero_149a.txt | 137ef417b7a00dda9eec9bc3f243af4e37de04139bb07ed29793049972d129ae
C3204 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\review_149a.py | 15c73861c535548c089724db7859b16751f21df708a4cf30b2ec250d386d0992
C3205 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\review_149a.txt | b00f26cd414fa280d741f6ec6ba5972bbbeb40d19b8e7c73fd69504661b46112
C3303 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\zero_149a.txt | 4 | contains "last observed= RESULT: PASS"
C3313 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\review_149a.txt | 78 | contains "bound files observed= 23 expected= 23"
C7814 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\HANDOFF_RB_12867.md | 6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39
C7815 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\CLAIMS_HANDOFF_RB_12867.txt | c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de
C7934 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\HANDOFF_CL149_6.md | 5c282dd766831a18eadb04d3ce5667003ffd4b9d54040dc7a28610744af49906
C7935 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\CLAIMS_HANDOFF_CL149_6.txt | edbd77abb39aa09c110e8d9c193e219f7ba24eed1bafeb10c69923bb29861709
C8151 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\CLAIMS_HANDOFF_CL149_7.txt | 9da8e507b5d831d4aefa5ede68fbc71395b6e9dd3a43f1e8e13385845e1a5ac5
C8152 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C8153 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
C3308 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\HANDOFF_CL149_7.md | 29 | contains "没有执行 shell"
C3309 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\PLAN_LINK7.md | 12 | contains "静解包"
C8121 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12873_10.4.42.241\meta.json | be56e31ab72217de3f774bb56e64ce7416c9833fd8553da9540e1ed178f6134f
C8122 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12873_10.4.42.241\stdout.txt | 7be1fcc96666ae9bce58a4b9e54d1eb1951afff23111a887cfd2971b35143fbd
C3208 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\PLAN_ENV149.md | 3c981803770eabf41f3645e514ab021406a8f6959c78c58a0546fa2d08c09d9a
C3209 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\CLAIMS_PLAN_ENV149.txt | 2c6b781c829f699fa71f45713095eadf6dd01f36048b5bd02240f874ad464dd3
C3210 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\gate_PLAN_ENV149.txt | be1629a1129934a6298a7f4f96ed6c61ec9adbcaca6da95c7ec0ccae50f623bc
C3352 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\PLAN_ENV149.md | 12 | contains "|性质与脚本|预期与原据|"
C3354 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\prep_r2149.txt | 44 | contains "first refusal observed= RESULT: REFUSE"
C3355 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\records\gate_PLAN_ENV149.txt | 7 | contains "line 12: expectation without claim tag"
C3342 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | 16 | contains "33743 2026-12-30T02:43:14"
C3343 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | 21 | contains "33771 2026-12-30T02:44:36"
C3344 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | 31 | contains "33887 2026-12-30T02:47:55"
C3211 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\reason.txt | 9aeb4534142fcf4ad9613094cd26c5ed32cfed1b4a820f9a25745344e099b43c
C3212 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\PLAN_ENV149.md | 106498f7b4f5711aec44cb45883d3c9b01e5d0453124ad69cf456a0865a75162
C3213 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\CLAIMS_PLAN_ENV149.txt | 70bb891f68d0f5516011a83122876330a5d011e51cc13d7fb687a594acd75f43
C3214 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\gate_PLAN_ENV149.txt | 8dbb29b9493d49c30c52404d00ae4fa65a9b06424c1f5fd417896bf20ec669a0
C3215 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\prep_r2149.py | 11c7e6542a5ebe032fc128291cf82f26b4fd6c231383cc58121d6d158c97f271
C3216 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\prep_r2149.txt | 696364a62b7c21e9026dfcafb7d4b6a959e9054388cbc0d05e1364114096c9ea
C3217 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\plan.diff | 51382e2979310ff958e4dd0ff1313e8c711d83c1fe90adac32cdfe12cfc2f31d
C3353 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\PLAN_ENV149.md | 12 | contains "性质与脚本 [C3206]"
C3206 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\rehearse_149a.py | a8cb16c3110a77024659ee800385b15aa3b20e73e86f351404bf4150f2256662
C3207 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a\receive_149a.py | fcffd83b795fb5fcd687124add9ef15f0de0c729b5cabc25fa67758537763b4b
C3218 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\rehearse_149a.py | a8cb16c3110a77024659ee800385b15aa3b20e73e86f351404bf4150f2256662
C3219 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\receive_149a.py | fcffd83b795fb5fcd687124add9ef15f0de0c729b5cabc25fa67758537763b4b
C3300 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL149_INSTALL_30A.md | 5 | contains "一小时内"
C3222 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\before_149a.py | 1a7822cf995b790610e840a202ce22c41e3c6dc1d46b49c6fca73e90f05aaa67
C3223 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\before_149a.txt | 8e0ff1e8cf42780ebc3137442fff5efa6629b8ebe92a2480e6eebb4b260c78d8
C3320 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\before_149a.txt | 46 | contains "12874 expected= 12874"
C3321 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\before_149a.txt | 47 | contains "12873 expected= 12873"
C3322 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\before_149a.txt | 50 | contains "window observed= True"
C3328 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\receive_149a.txt | 59 | contains "2026-12-30T10:48:22+08:00"
C3346 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | 42 | contains "33975 2026-12-30T02:50:50"
C3433 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\index_id30.py | 5ef4776e441a6c7a1b3c3e4c90d1427c408259dd6b4961ad6daa69eabff032a5
C3434 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\index_id30.txt | ed9b5f362726c38dfe4cb1bb9427a62b9cc7d7a74a8a53a7aba7c421512ce8c9
C3348 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\index_id30.txt | 46 | contains "renewed 33771 #12874 observed= True"
C3349 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\index_id30.txt | 48 | contains "renewed 33887 #12874 observed= True"
C3351 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\index_id30.txt | 51 | contains "serial handoff observed= True"
C3224 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\issued_149a.json | 2b5bc1c45d88fe8d7fe84347af5d8855bbaa903738595b24cc4f1b523f07fbe5
C3225 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\receive_149a.py | fcffd83b795fb5fcd687124add9ef15f0de0c729b5cabc25fa67758537763b4b
C3227 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12874_10.4.42.241\meta.json | de34b829e43d88e854c6ba1c388cc1244f7c944adca1e04036d3501c5a64dfde
C3228 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12874_10.4.42.241\request.txt | f2cbc46ac95e503f2825b345ef1982ba6c1c86b37e3acd2a6186bca696957fe5
C3229 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12874_10.4.42.241\stdout.txt | e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836
C3230 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12874_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C3323 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\receive_149a.txt | 50 | contains "external return observed= 0"
C3324 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\receive_149a.txt | 52 | contains "lines 10 bytes 393"
C3325 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\receive_149a.txt | 54 | contains "lines 241 bytes 16126"
C3326 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\receive_149a.txt | 56 | contains "lines 4 bytes 227"
C3327 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\receive_149a.txt | 58 | contains "lines 0 bytes 0"
C3329 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\receive_149a.txt | 63 | contains "inner return observed= 0"
C3330 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\receive_149a.txt | 69 | contains "stderr exactly empty"
C3331 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\receive_149a.txt | 70 | contains "stdout original expected bytes observed="
C3332 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\receive_149a.txt | 71 | contains "terminal including suffix observed="
C3333 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\receive_149a.txt | 91 | contains "RESULT: PASS"
C3337 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\scan_id7.txt | 149 | contains "shell 33903"
C878 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\EXPECTED_7.txt | e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836
C877 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh | 6ca67fdfbe35ec9df901677704e89c5823699c6914c32301e565b98e6ee5694e
C3305 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh | 74 | contains "os.mkdir"
C3306 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh | 106 | contains "got==b"
C7936 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\cl149_gate.py | 04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14
C870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C3334 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 37 | contains "def readback"
C3335 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 49 | contains "STATIC1_ONLY"
C3336 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 50 | contains "history="
C7937 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\PUBLICATION_6.json | 87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a
C897 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\CONTACT_7.json | 0b34af9cdd2d173a3459413991bbcf964082907416358dce3fb4efc2f01fbb44
C873 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\PLAN_LINK7.md | 561eaa564061a12897f5dc1aa188ff85e4b4fe140d1e790d663f0f7de96d9f4d
C876 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\verify_7.txt | bfb640a7ad0ab634b64a2fccd582ab54cc32e08a994f48ee51e2678c5cd269b1
C3311 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh | 1 | contains "nvidia-smi --help"
C3304 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh | 54 | contains "socket.gethostname()"
C3312 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh | 125 | contains "STOP %d"
C3310 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\EXPECTED_7.txt | 4 | contains "END MT241-Q7"
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C3220 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\rehearse_149a.py | a8cb16c3110a77024659ee800385b15aa3b20e73e86f351404bf4150f2256662
C3221 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\rehearse_149a.txt | 435ef198a7667f837aa1bc9218a04d0caf6cedd84b2634a2a0f774c2287ce8c8
C3314 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\rehearse_149a.txt | 53 | contains "ok rc observed= 0 expected= 0"
C3315 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\rehearse_149a.txt | 60 | contains "wrong_host rc observed= 71"
C3316 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\rehearse_149a.txt | 69 | contains "occupied rc observed= 74"
C3317 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\rehearse_149a.txt | 78 | contains "bad_byte rc observed= 76"
C3318 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30a_cl149_r2\records\rehearse_149a.txt | 88 | contains "RESULT: PASS"
C3319 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\verify_7.txt | 111 | contains "NEG old install number observed= number"
C3307 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\verify_7.txt | 168 | contains "PASS PC 07 synthetic only"
C3440 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\scan_id7.py | bc288d55fceb456e233ce90981d45d7c8f2fd0fe05c492c2ea6c4eb4879413ac
C3441 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\scan_id7.txt | b031d57ac6e62d3bd9bac2499f6334eb0a83abb8b1983b7a214425195ad3f30f
C3442 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\lex_id7.py | 3807a6d653c149c24b26666d602316407d6b032b205e856aacb8f23d922851a7
C3443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | b433605effdc7e69c27064a3812273a0b6cea08d2a15e19dcfacc0ef36184360
C3338 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\scan_id7.txt | 174 | contains "shell 33962"
C3339 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\scan_id7.txt | 210 | contains "SUMMARY 33523 34054"
C3340 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\scan_id7.txt | 211 | contains "FLAG lexical occurrences"
C3341 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\scan_id7.txt | 213 | contains "SSH MANUAL 2"
C3347 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\records\lex_id7.txt | 44 | contains "CONTEXT 34019"
C3614 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\scan_30c.txt | 92aac16c8c0e91676766b3c83cbcb2a90654af6171fc793e3b43b69593bee3eb
C3616 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\step_30c\records\lex_30c.txt | f95874915f418d1efdb7f364070ca64c17fe9acea7488285911442e0cf5e26c8
```
