# P06　30E 解释器公开发行物与原安装锁不符的停报 [C4000][C4001][C4145][C4148]
Tier 1 - 只交环境岗原件及首拒，保留原锁和原停点 [C4100][C4110][C4120]。
Action: none
台北 2026-12-30 11:31。第 12875 号原测量沿用。公开构建已取得。解释器发行身份尚未核合，本次未出具可接收的角色投影 [C4111][C4154][C4116][C4145][C4147][C4151][C4152]。

## 第 0 步　范围与原证 [C4002][C4003][C7012][C7013]
按第七版 research-core、research-analysis 和核对纪律 v4。新单相邻回执存在，末行 PASS，所记填时摘要和收到的两件摘要均相符。本岗原单及共用十二件、已有普通依据十件，未下追其余角色的引用 [C4101][C4102][C4103][C4104][C4004][C4005][C7014][C7015]。
逐条核本岗理由。安装报告只给版本和原字节，旧头文件不能证明发行来源。原命令允许用发行仓库原物，统筹独核。原版本岗的本机修订未承担本岗解释器来源，N10 只沿旧稿。未见与分工或查证理由矛盾的依据。此次发现的是候选构建与安装锁之间的差异 [C4100][C4106][C4107][C4108][C4109][C4113][C4145][C8310][C8311][C8300][C8301][C8308][C8309][C7930][C9660][C9661]。

## 1　首拒与可复用的发行依据 [C4024][C4025][C4026][C4027][C4028]
- 本机 cf_build.py 第 258 行核 prior file 时退出 1。真实检查首次停止在 records/cf_build.txt 第 145 行，路径与实址相同，唯一不同的字段是 sha256。原始输出 SHA-256 为 1101ae7e4d3c54186155784077413447ba961241c0172fde81f69b951aa91009 [C4027][C4145][C4146][C4147][C4148][C4150][C4151][C4159]。
- 公开发行索引 https://api.anaconda.org/release/conda-forge/python/3.10.22 的主标签下有一项 Linux x86_64 构建，名称 python-3.10.22-h267e890_0_cpython.conda。发行方记录原件 records/conda_forge_3_10_22.json 和下载记录 records/get_archive.txt 均保存。只从原仓库收这一件，共 25334749 字节，原归档 SHA-256 为 819fa140a71ab005c448bf164eb182f91610b50f0bffca5b0b94cb6773c5e2f4 [C4115][C4116][C4117][C4128][C4129][C4132][C4133][C4134][C4016][C4017][C4018][C4019][C4020][C4021]。
- 包内两份原文另存 records/cf_index.json 与 records/cf_paths.json。核包名、版本、构建串、构建号、平台五项。bin/python 在包内直接指向 bin/python3.10。原 ELF 成员长 17275576 字节，字节摘要 abca5e6e… 与发行路径清单一致。成员自身声明二进制占位。完整声明及原 SHA 见首次输出第 103、123 行 [C4031][C4032][C4135][C4136][C4137][C4138][C4190][C4139][C4140][C4141][C4181][C4027]。
- 依计划在内存模拟一次二进制前缀替换，原占位 255 字节，原接收器锁定前缀 63 字节，替换前后长度不变。推算摘要 51546e8c…，旧模板及第 12875 号实测均为 181f1035…。完整两值在原输出第 135、145 行与 records/basis_py30e.txt 第 270 行。区分发行原字节、模拟安装值和实测三者。未获独立实证判明哪一步产生差异，不能据此判定现场安装异常或把实测回填为发行预期 [C4124][C4118][C4142][C4191][C4143][C4144][C4145][C4146][C4153][C4113][C4007][C8928][C4810][C8223][C8224]。
- 主机约定已核。首拒后第 259 行起的别名、补充锁、本号原流直比及写出均未执行。第 136 行是内存候选标识，不作文件或凭证。没有执行原 independent、build 或 compare，没有改变计划和原锁，未重试。此处涉及原安装锁，不按本机自检修正 [C4172][C4151][C4147][C4148][C4173][C4127][C4152][C4913][C4914][C4915][C4916][C610][C4416][C4810][C4811][C9813][C4929][C4930][C4931][C7012]。
- 最短缺件是独立方签认的同版构建锁，能把补丁版、原前缀下的别名、实址及安装后字节关联起来。另一条可核途径是由原构建或部署方提供这份发行物到该前缀的真实安装变换记录及输出身份，再由统筹独核。未定位具名出具人。不得用仅有版本号、模拟值或当次回传替代。装载、批准另核。本次未查其他构建或其他角色的软件 [C4107][C4108][C4109][C4120][C4144][C4145][C4110][C8300][C8310][C4023]。

## 2　N10 已持依据 [C9660][C9661]
沿原交接第 22 至 27 行。两表同版 CSV 生成程序、CL152 生成与 CL168 消费函数及具名保管人均未定位。ScoreFiles.collect 和 wfledger.scoring.score_ledger 会再计分。原提交分别锁 ACTIONS.jsonl、WINDOWS.jsonl，不能代替目标表。保留原交接列明的格式契约和最终接收所需独立凭据。本次未扩大查找或另作实验 [C4937][C4935][C4936][C3533][C4100]。

## 3　验收计划及首次实况 [C4011][C4012][C4024][C4025]
两计划均先核回执再用。原路径及完整脚本摘要随文末绑定。取件共用 get_cf30e.py，静态核对共用 cf_build.py，解码只用本机 unz_cf.cjs。接收手例一正三反，构建手例七正五反，含解码字节手例、未替换及单段替换分支。手例符合预期。真实取件相符，真实安装锁核对停在第 1 节。下表保留原定预期 [C4010][C4013][C4014][C4015][C4022][C4023][C4026][C4130][C4131][C4164][C4176][C4178][C4179][C4148]。

|性质和脚本 [C4010][C4023]|预期及来源 [C4100][C4109]|须过 [C4014][C4027]|只改单字段须拒 [C4014][C4027]|
|---|---|---|---|
|取件名 get_cf30e.py [C4010]|指定 linux-64 原名 [C4115]|同名 [C4164]|改名 [C4162]|
|主发行 get_cf30e.py [C4010]|主标签 [C4115]|原标签 [C4164]|替换标签 [C4163]|
|发行摘要 get_cf30e.py [C4010]|原发布摘要 [C4116]|完整摘要 [C4164]|损坏摘要 [C4130]|
|构建 cf_build.py [C4023]|索引五字段 [C4121]|同构建 [C4131]|改构建串 [C4165]|
|成员 cf_build.py [C4023]|清单与实际同型、同长、同摘要 [C4122]|手造同摘要 [C4131]|改摘要 [C4166]|
|别名 cf_build.py [C4023]|原终点 [C4123][C4913]|双跳同址 [C4180]|首跳越出 [C4167]|
|前缀 cf_build.py [C4023]|成员声明决定是否模拟 [C4124]|原样及补零 [C4178][C4179]|改文本模式 [C4168]|
|旧证 cf_build.py [C4023]|主机、版本、路径、摘要同值 [C4125][C4108]|手造同值 [C4131]|换测量摘要 [C4169]|

## 4　前提文件与破坏性命令扫描 [C4033][C4034]
本会话自用扫描脚本 scan_cf30.py，原样附 records/scan_cf30.txt 第 1 至 214 行。覆盖本会话第 34496 至 34849 行。命令事件 57、调用 44、编辑 19，类别交叠，无未解析行。按前提及陈述节号、背景、工具逐行列底单。脚本和解码器前后摘要均保留 [C4156][C4157][C4160][C4175][C4149][C4161][C4177][C4033][C4034]。
七处词项事件中两处是上一份交接和原号引用，两处是本机解码工具的版本及调用，一处是取公开发行件的代码，两处是扫描本身及选行。见原底单第 14、16、51、59、100、125 至 136 行。未见删除、发信号、重发、安装或执行下载件。公开查找仅定位，实际依据是两次公开 HTTPS 收件。未向外发送本站文件或数据 [C4182][C4183][C4184][C4185][C4186][C4187][C4188][C4158][C4170][C4171][C4174][C4010][C4006][C4008][C4009][C4022][C4023]。
本单无站端命令。第 12875 号原测量在台北 2026-12-30 10:50:28 至 10:50:30，原底单及日志范围沿旧交接第 12、13 行。本次复用已存 stdout.txt 第 1 行与 meta.json 第 1 至 10 行，仅提取解释器字段。前单第 12879 号已另交。手补扫描器及其输出、本文与门、填时稿、相邻回执和摘要读回为工具，门按设计核本文件列明的引证。未主张任何应到文件不存在，未执行的投影写出以首拒和代码顺序为据 [C4154][C4155][C4189][C8223][C8224][C4152][C4147][C4160][C4034]。

SUPERSEDED-OK DIRECT_30E.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4000]。
SUPERSEDED-OK CLAIMS_DIRECT_30E.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4001]。
SUPERSEDED-OK zero_py30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4002]。
SUPERSEDED-OK zero_py30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4003]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK basis_py30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4004]。
SUPERSEDED-OK basis_py30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4005]。
SUPERSEDED-OK OWNER_1308_20261226.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK P06_CLOSURE_29Q7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8310]。
SUPERSEDED-OK CLAIMS_P06_CLOSURE_29Q7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8311]。
SUPERSEDED-OK HANDOFF_ID7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8300]。
SUPERSEDED-OK CLAIMS_HANDOFF_ID7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8301]。
SUPERSEDED-OK HANDOFF_PREOPEN_30B.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8308]。
SUPERSEDED-OK CLAIMS_HANDOFF_PREOPEN_30B.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8309]。
SUPERSEDED-OK HANDOFF_P06_LINK_29Q6.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7930]。
SUPERSEDED-OK HANDOFF_N10_LINKS_29Q.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C9660]。
SUPERSEDED-OK CLAIMS_HANDOFF_N10_LINKS_29Q.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9661]。
SUPERSEDED-OK PLAN_CF_BUILD.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4024]。
SUPERSEDED-OK CLAIMS_PLAN_CF_BUILD.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4025]。
SUPERSEDED-OK gate_PLAN_CF_BUILD.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4026]。
SUPERSEDED-OK cf_build.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4027]。
SUPERSEDED-OK terminal_cf_build.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4028]。
SUPERSEDED-OK get_meta.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4016]。
SUPERSEDED-OK terminal_get_meta.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4017]。
SUPERSEDED-OK conda_forge_3_10_22.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4018]。
SUPERSEDED-OK get_archive.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4019]。
SUPERSEDED-OK terminal_get_archive.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4020]。
SUPERSEDED-OK python-3.10.22-h267e890_0_cpython.conda 只引用本单指定原版及其对应角色，旧许可不沿用 [C4021]。
SUPERSEDED-OK cf_index.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4031]。
SUPERSEDED-OK cf_paths.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4032]。
SUPERSEDED-OK tools_py30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4007]。
SUPERSEDED-OK CURRENT_O_NUMPY.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8928]。
SUPERSEDED-OK receive_id7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4810]。
SUPERSEDED-OK stdout.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8223]。
SUPERSEDED-OK meta.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8224]。
SUPERSEDED-OK deps241.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C610]。
SUPERSEDED-OK request_r2.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C4416]。
SUPERSEDED-OK build_contact7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4811]。
SUPERSEDED-OK release_q4.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9813]。
SUPERSEDED-OK cf_build.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4023]。
SUPERSEDED-OK PLAN_CF_FETCH.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4011]。
SUPERSEDED-OK CLAIMS_PLAN_CF_FETCH.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4012]。
SUPERSEDED-OK get_cf30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4010]。
SUPERSEDED-OK gate_PLAN_CF_FETCH.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4013]。
SUPERSEDED-OK get_fixture.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4014]。
SUPERSEDED-OK terminal_get_fixture.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4015]。
SUPERSEDED-OK unz_cf.cjs 只引用本单指定原版及其对应角色，旧许可不沿用 [C4022]。
SUPERSEDED-OK scan_cf30.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4033]。
SUPERSEDED-OK scan_cf30.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4034]。
SUPERSEDED-OK tools_py30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4006]。
SUPERSEDED-OK decoder_py30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4008]。
SUPERSEDED-OK decoder_py30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4009]。

```claims
C4000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DIRECT_30E.md | a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7
C4001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DIRECT_30E.txt | 40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d
C4145 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 145 | contains "prior file observed="
C4148 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 153 | contains "ValueError: prior file"
C4100 | line | T5\cl_mainline_coord_resume_20261226\takeover\DIRECT_30E.md | 5 | contains "公开 conda-forge 原发行记录和构建身份"
C4110 | line | T5\cl_mainline_coord_resume_20261226\takeover\DIRECT_30E.md | 5 | contains "无新增接站"
C4120 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 2 | contains "independently authorized"
C4111 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\basis_py30e.txt | 271 | contains "original issue observed= 12875"
C4154 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | 12 | contains "10:50:28 至 10:50:30"
C4116 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_archive.txt | 35 | contains "archive versus official release"
C4147 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 149 | contains "line 258, in run"
C4151 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 258 | contains "eq('prior file'"
C4152 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 271 | contains "PYTHON_CANDIDATE.json"
C4002 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\zero_py30e.py | 2f4d3d3c6823923d52e6b1bbc364e57e9734f50cf1279ad45780719076f64c07
C4003 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\zero_py30e.txt | 85229d7296a187ecf37b6c05e6ab29e8895ca65c616d1b4bd48d7ab2c77d715a
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C4101 | line | T5\cl_mainline_coord_resume_20261226\takeover\DIRECT_30E.md | 4 | contains "新程序先定验收"
C4102 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\zero_py30e.txt | 4 | contains "last observed= RESULT: PASS"
C4103 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\basis_py30e.txt | 45 | contains "original documents observed= 12"
C4104 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\basis_py30e.txt | 87 | contains "local sources observed= 10"
C4004 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\basis_py30e.py | 3212fe8581aa018f1c8543953b22390a425d3bee62ad3a11ac0ebc28de06d8fb
C4005 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\basis_py30e.txt | 6a4b3ac4d5dc27d9eb10328a9cf61af9c6cba3460a7a920d241d9e9413b91b47
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4106 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | 14 | contains "安装现场报告 Python 3.10.22"
C4107 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | 18 | contains "已批准的同版构建锁"
C4108 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | 20 | contains "不从观测倒填预期"
C4109 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 5 | contains "仓库原发行物"
C4113 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\tools_py30e.txt | 20 | contains "original python and alias"
C8310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C8311 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
C8300 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65
C8301 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\CLAIMS_HANDOFF_ID7.txt | 989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d
C8308 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\HANDOFF_PREOPEN_30B.md | feffcd9646887406f4253fd4bcbc767a1e5917967ea617e27780b14c5ddcfd3f
C8309 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\CLAIMS_HANDOFF_PREOPEN_30B.txt | 3fb918ac6e22153d6cc63110f5ffc9836256e6c1d8fb3a7c4a82e1a80161e092
C7930 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a
C9660 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\HANDOFF_N10_LINKS_29Q.md | 7c0654c01f1fa7a4887204369a0fc2159dacf86c2e00b862b0a9269a5cf5fa6d
C9661 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\CLAIMS_HANDOFF_N10_LINKS_29Q.txt | d51f80085e38b37dc8d3d96a429c99406ecf065f2f4be99f23493fc6d5d80fa3
C4024 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\PLAN_CF_BUILD.md | 6e126cb9b695f6c32749879e523badf12a3be7f30f0d6812f3db3c4814840c27
C4025 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\CLAIMS_PLAN_CF_BUILD.txt | b7af214321dd96765fbe47bbb2b3612170ad83538c3f9832e29b9807ad1cd615
C4026 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\gate_PLAN_CF_BUILD.txt | 31c71b9b3f879755918ebc55f7c067496b93faa626707e0983cd1036a2d86411
C4027 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 1101ae7e4d3c54186155784077413447ba961241c0172fde81f69b951aa91009
C4028 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\terminal_cf_build.txt | a7ac487c5b8fc7b65c449395ae34c971874e97c8a9bb77d37bbba1f53b3eb4d6
C4146 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 145 | contains "181f1035a41fb4dc"
C4150 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\terminal_cf_build.txt | 1 | contains "ValueError: prior file"
C4159 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 115 | contains "shell 34809"
C4115 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_meta.txt | 34 | contains "h267e890_0_cpython"
C4117 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_archive.txt | 26 | contains "bytes 25334749"
C4128 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_meta.txt | 22 | contains "api.anaconda.org/release/conda-forge/python"
C4129 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_archive.txt | 25 | contains "conda.anaconda.org/conda-forge/linux-64"
C4132 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 75 | contains "single release observed= 1 expected= 1"
C4133 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 76 | contains "linux-64/python-3.10.22-h267e890_0_cpython.conda"
C4134 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 79 | contains "25334749"
C4016 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_meta.txt | 5883706921c73b9748ef247ca17d74732dc6b4cd87ae5be84ea7895f6edb92c9
C4017 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\terminal_get_meta.txt | ef142b10fe3863abc25d463c4942f62363ac4039fa8c95e2b9f4307684d5baca
C4018 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\conda_forge_3_10_22.json | 699896580b60655309e18760fd48032cc0f8c049d8cee8f8adee7fdcf6eb154f
C4019 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_archive.txt | c4b8d42b4dfec46284c7926774eaa1dae4b78fda78f5107b7839ee96ca04c412
C4020 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\terminal_get_archive.txt | ac500be3860537c0b985a6cbdd41bbd5a8e2be94bbccfc32c862da12ff8fcfb7
C4021 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\python-3.10.22-h267e890_0_cpython.conda | 819fa140a71ab005c448bf164eb182f91610b50f0bffca5b0b94cb6773c5e2f4
C4031 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_index.json | d11776462d73e9c21c658b07882a0c5718b13710cfb7f990e79a8f6bec707265
C4032 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_paths.json | 2b1837c2beda0196b327a07c8cf3e28a5d40d4c2250c8b379026b32605262eb7
C4135 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 94 | contains "manifest version observed= 3.10.22"
C4136 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 95 | contains "manifest build observed= h267e890_0_cpython"
C4137 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 103 | contains "prefix_placeholder"
C4138 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 116 | contains "alias edge bin/python"
C4190 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 118 | contains "alias endpoint observed= bin/python3.10"
C4139 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 122 | contains "binary size observed= 17275576"
C4140 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 123 | contains "binary digest observed= abca5e6ea92e1fc7"
C4141 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 124 | contains "ELF x86_64 observed="
C4181 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 129 | contains "prefix mode observed= binary"
C4124 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 140 | contains "def material"
C4118 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 15 | contains "unitraj_cu128"
C4142 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 134 | contains "binary prefix fields occurrences 1 bytes 255 63"
C4191 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 132 | contains "size preserved observed= 17275576"
C4143 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 135 | contains "join SHA 51546e8c027debea"
C4144 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 135 | contains "BINARY_PREFIX_MODEL_ONLY"
C4153 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\basis_py30e.txt | 270 | contains "181f1035a41fb4dc"
C4007 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\tools_py30e.txt | ba9698a228834930ef486f9dde8d0c622544b8bfd57928367af9c59ad1c3e8c2
C8928 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\CURRENT_O_NUMPY.in.json | a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf
C4810 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1
C8223 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\stdout.txt | f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e
C8224 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\meta.json | 0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0
C4172 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 144 | contains "host contract observed="
C4173 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 136 | contains "external review pending"
C4127 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 270 | contains "match(ref,host,frame)"
C4913 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 13 | contains "bin/python3.10"
C4914 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 15 | contains "BINARY"
C4915 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 18 | contains "unitraj_cu128/bin/python"
C4916 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 19 | contains "EXE="
C610 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C4811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3
C9813 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c
C4929 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 17 | contains "def independent"
C4930 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 55 | contains "def compare"
C4931 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 86 | contains "def build"
C4023 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 15b8549a0dd7da8f16d0b6033ac712b9444d52554759f387976fcd9a89d954b3
C4937 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\HANDOFF_N10_LINKS_29Q.md | 22 | contains "不能作为已算"
C4935 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\HANDOFF_N10_LINKS_29Q.md | 23 | contains "ACTIONS.jsonl"
C4936 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\HANDOFF_N10_LINKS_29Q.md | 26 | contains "CL152 生成与 CL168 消费"
C3533 | line | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\HANDOFF_N10_LINKS_29Q.md | 27 | contains "四份目标表"
C4011 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\PLAN_CF_FETCH.md | 781ce11a4a5ba5195cf9f44a66cf71e62ca991ef17a5d9d3ddc03581c6650552
C4012 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\CLAIMS_PLAN_CF_FETCH.txt | f46dbb9a42d2bd34f40b205468bd84d3148503db01315663069327085fc67030
C4010 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\get_cf30e.py | 41f838640e7047efae1d7a2f9b62de92fb78b4952fd75e2b39370518d2318458
C4013 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\gate_PLAN_CF_FETCH.txt | 206bb29be82a97481942ef6bf77730e92e26608772a04c44182164a550a68d72
C4014 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_fixture.txt | 76e6c6e4fd7a053a8769251d1c20101b7ed1fea2cab42e723ec15056cc14c373
C4015 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\terminal_get_fixture.txt | 43d25da57aa8da07d06d93ef52d13f8a09acb27e571fe1bec6e94ce9a28e1dd4
C4022 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\unz_cf.cjs | fd4da0e9b333134241749f851e4155afaa32afa6b01cda8a48b48d3532d9c578
C4130 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_fixture.txt | 20 | contains "one-field negative sha256"
C4131 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 72 | contains "7 positives and 5 one-field negatives"
C4164 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_fixture.txt | 17 | contains "positive declaration"
C4176 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 25 | contains "codec stdout byte boundary"
C4178 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 60 | contains "binary-prefix-only fixture"
C4179 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 53 | contains "unmodified observed="
C4162 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_fixture.txt | 18 | contains "one-field negative basename"
C4163 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_fixture.txt | 19 | contains "one-field negative labels"
C4121 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 116 | contains "def package"
C4165 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 34 | contains "negative build"
C4122 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 121 | contains "def binary"
C4166 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 42 | contains "negative digest"
C4123 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 129 | contains "def chain"
C4180 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 48 | contains "aliases positive"
C4167 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 51 | contains "negative alias"
C4168 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 62 | contains "negative prefix field"
C4125 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 161 | contains "def match"
C4169 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 71 | contains "negative identity"
C4033 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\scan_cf30.py | f458b1cf0a028ee9c424fce8a3995d49e5e100c40d7deb7bb9b7b3b675902298
C4034 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | b48e61a3643968acaeb425f9b26ff8da9d7d185b3b7d22495c5867ce53c67e8e
C4156 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 138 | contains "SUMMARY 34496 34849"
C4157 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 139 | contains "FLAG lexical occurrences only"
C4160 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 212 | contains "Report and final gate after cutoff"
C4175 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 1 | contains "script before observed="
C4149 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 154 | contains "script after observed= 15b8549a0dd7da8f"
C4161 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\cf_build.txt | 115 | contains "decoder after observed="
C4177 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_archive.txt | 37 | contains "script after observed="
C4182 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 14 | contains "CONTEXT 34520"
C4183 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 16 | contains "CONTEXT 34526"
C4184 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 51 | contains "CONTEXT 34628"
C4185 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 59 | contains "CONTEXT 34647"
C4186 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 100 | contains "CONTEXT 34769"
C4187 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 125 | contains "CONTEXT 34842"
C4188 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 136 | contains "CONTEXT 34848"
C4158 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 141 | contains "public publisher lookup"
C4170 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 78 | contains "shell 34687"
C4171 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 86 | contains "shell 34716"
C4174 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 143 | contains "Static public inputs only"
C4006 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\tools_py30e.py | dc2f08acd5154c26e0cb4cdc9ff7ced8e39c68b0a1a59ee4710a53ce6562da23
C4008 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\decoder_py30e.py | ada6519c04a8d0ca1ebf7736864c1b750797179912afce9d65d0e9d340fef480
C4009 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\decoder_py30e.txt | 3d418076e942aab5dfc60fb72f4c13440549cf07b6efe3b019ee17be0a8f84f5
C4155 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | 13 | contains "meta.json 第 1 至 10 行"
C4189 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\scan_cf30.txt | 142 | contains "SSH background: local stored"
```
