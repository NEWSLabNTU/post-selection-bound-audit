# MTR nuPlan 开发 06、07 首门保管程序与软件接入验收计划 [C4400][C4401][C5100][C5101]
Tier 1 - 保管岗只备本机程序，统筹独核，贴签条件和业务停点不变 [C5101][C5102]。
Action: none
台北 2026-12-30 12:27。按原第七版两技能及核对纪律 v4，只验本次增量 [C7012][C7013][C5104][C5106]。

## 第 0 步和分工 [C5002][C5003][C5027][C5028]
原软件单、装载单及其回执均实有，末行 PASS，所记填时摘要、正文及回执摘要与收件一致。相邻回执先核。原同版锁与两项软件独核相合，二十五个实载保留原证，原角色只取已准部分。未把原现场令沿用为接入许可 [C4400][C4401][C4600][C4601][C5000][C5001][C5103][C5105][C5106][C4424][C4425][C4622][C4623][C5144][C5146]。
旧件已留首门及未填工单，原回调是手例。本岗持有的控制文件名与既有交班未给可核的两颗实际保管程序。新任命明确执行保管与程序独核分工，仍须外部保护控制目录并逐笔验最终字节。本项与既有未签状态、后颗另核前两笔要求未见矛盾 [C5011][C5012][C5014][C5015][C5107][C5108][C5109][C8308][C8309][C5145][C5165][C5127][C5153][C5101][C5102]。

## 1　冻结增量与验收 [C5025][C5026]
同目录 accept_keeper_g.py 的 SHA-256 为 327bb112befbac6208ac8a166b881189705c7e5085a9b40a2b1fe805b6ad0048。下表均用此脚本。新件 keeper06.py、keeper07.py、join_g.py 的完整位置与摘要在末表。只写 records/accept_keeper_g.txt、两组待审输入及本机排他写入手例。先核计划及回执，再核原件 [C5026][C5016][C5017][C5025][C5130][C5131][C5132][C5133]。
原 link 的 connect 与 bind 接本次回调。虚构尝试、签发与文证、站点审核、进程和存储，Windows 仅按 POSIX 路径模拟原入口字符串。软件按已核原件，不执行包、门、历史命令或业务。不开读、不运行原工作进程。单字段变体只在手例中，随该字段重算其容器摘要 [C994][C995][C5123][C5112][C5113][C5114][C5130][C5102][C5106]。

|性质及脚本 [C5026]|预期与来源 [C5101]|通过例 [C5130]|单改应拒 [C5131]|
|---|---|---|---|
|角色和委托 [C5026]|工单钉住对应保管程序且受托前有独立权限依据 [C5110][C5111][C5126][C5137]|两颗原模版与本颗摘要 [C996][C997]|分别改票中保管摘要、清空本人凭据摘要 [C5131]|
|启动 [C5026]|独立核最终字节与现场启动记录相符 [C5127][C5129][C5157][C5158]|虚构启动同一父进程 [C5130]|分别改启动摘要、工单末字节 [C5131]|
|软件 [C5026]|同版两角色、独立发布与本颗部署摘要 [C5103][C5146][C5147][C5148][C5150][C5160][C5161]|两颗原装配，留空独立决定 [C5134][C5135][C5136]|分别改解释器投影字节、导入意见原文 [C5026]|
|排他 [C5026]|单次领取及独占写后回读 [C5122][C5128][C5154][C5168]|两颗分别首次建记录和回读 [C5133]|分别只占用领取位置、重复领取、本机同名再写 [C5133][C5026]|
|交参 [C5026]|同票先收两件再收原入口和一次确认 [C5115][C5116][C5123][C5124][C5125][C5156][C5159]|双件回读与原文均相同 [C5130]|分别单变回调阶段、补件字节、进程号、入口字节、留存件字节或确认次数 [C5026]|
|后颗前序 [C5026]|两份前序已核销，号递增且各身份未复用 [C5117][C5118][C5119][C5120][C5121][C5153][C5163]|两份不同虚构凭证 [C5130]|分别单改首份核销位、第二号或第二份尝试摘要 [C5132]|

## 2　前提及扫描范围 [C5004][C5005][C5006][C5007][C5008][C5009][C5020][C5021][C5022][C5023]
前提为两颗原入口、工单、软件投影与行政绑定，具体输入按 join_g.py 固定表逐件核。既有受托选择、原索引和本机手例分别为背景和工具。与正式交接同附本会话扫描原件及逐件底单。另项资源测量单独留证 [C998][C994][C995][C996][C997][C5016][C5017][C5025][C5026][C5715][C5716]。

SUPERSEDED-OK P06_P09_SOFTWARE_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4400]。
SUPERSEDED-OK CLAIMS_P06_P09_SOFTWARE_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4401]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK zero_joint_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5002]。
SUPERSEDED-OK zero_joint_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5003]。
SUPERSEDED-OK mandate_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5027]。
SUPERSEDED-OK mandate_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5028]。
SUPERSEDED-OK P06_LOAD_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4600]。
SUPERSEDED-OK CLAIMS_P06_LOAD_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4601]。
SUPERSEDED-OK live_30g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5000]。
SUPERSEDED-OK live_30g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5001]。
SUPERSEDED-OK HANDOFF_PYTHON_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4424]。
SUPERSEDED-OK CLAIMS_HANDOFF_PYTHON_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4425]。
SUPERSEDED-OK HANDOFF_LOAD_12887.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4622]。
SUPERSEDED-OK CLAIMS_HANDOFF_LOAD_12887.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4623]。
SUPERSEDED-OK keeper_basis_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5011]。
SUPERSEDED-OK keeper_basis_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5012]。
SUPERSEDED-OK keeper_scope_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5014]。
SUPERSEDED-OK keeper_scope_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5015]。
SUPERSEDED-OK HANDOFF_PREOPEN_30B.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8308]。
SUPERSEDED-OK CLAIMS_HANDOFF_PREOPEN_30B.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8309]。
SUPERSEDED-OK join_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5025]。
SUPERSEDED-OK accept_keeper_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5026]。
SUPERSEDED-OK keeper06.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5016]。
SUPERSEDED-OK keeper07.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5017]。
SUPERSEDED-OK link06_b.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C994]。
SUPERSEDED-OK link07_b.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C995]。
SUPERSEDED-OK WORKER_06B.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C996]。
SUPERSEDED-OK WORKER_07B.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C997]。
SUPERSEDED-OK entry_basis_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5004]。
SUPERSEDED-OK entry_basis_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5005]。
SUPERSEDED-OK routes_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5006]。
SUPERSEDED-OK routes_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5007]。
SUPERSEDED-OK fields_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5008]。
SUPERSEDED-OK fields_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5009]。
SUPERSEDED-OK local_join_fields_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5020]。
SUPERSEDED-OK local_join_fields_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5021]。
SUPERSEDED-OK source_inner_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5022]。
SUPERSEDED-OK source_inner_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5023]。
SUPERSEDED-OK CONTACT_B.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C998]。
SUPERSEDED-OK HANDOFF_P12_30H.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5715]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12_30H.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5716]。

```claims
C4400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16
C4401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_P09_SOFTWARE_30G.txt | dba921a302bcca24c3f8da2cbb1d982d3ea7f5a3b8e970664085bc59acc5bb5e
C5100 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 2 | contains "正式认可软件基准 Python 投影"
C5101 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 4 | contains "职责直接指定你为 06 及 07 的受托执行保管岗"
C5102 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 4 | contains "原贴签条件不变，不开业务"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C5104 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | 4 | contains "只验新增"
C5106 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | 8 | contains "无新接站"
C5002 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_joint_g.py | b1e6a0b41754057060fb4a4a8cdbcb1b15301b77456f18aae43f50cab4e421c5
C5003 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_joint_g.txt | 2abe4c3c183577c886c99514c58e4522f9d5e8fa69fecc83bcc081973c48f45d
C5027 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\mandate_g.py | c2f9e32c02da351ad3e31e2eef8f80af41e9aef4c03b12a0bd09bcba46be29c6
C5028 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 2bd6ac6b3468c275abce2876895e134df47699d92c1723a32623191013125b46
C4600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_LOAD_30G.md | 21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126
C4601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_LOAD_30G.txt | a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9
C5000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.txt | 94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce
C5001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.py | 99274f9f4bd8eabaa900095ad9d4cae72a09cd00f9d593746dd4cfd43a017b32
C5103 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.txt | 7 | contains "P06 independent current software pins"
C5105 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | 5 | contains "同版软件锁"
C4424 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_PYTHON_30G.md | 1932ca1211a7ef28e90c9faeea0dfc7e75fa33b797288842c8c6fd363b93e4b5
C4425 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_PYTHON_30G.txt | 22ec4aeb2653b75e21b97c2e83f348bf70eb7ccc3fc130845e481b7453fa7f15
C4622 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_LOAD_12887.md | dc727735bf0be0605e17a679d6351f34a8327c48e91f40a3caaf5cb43d86a9ca
C4623 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_LOAD_12887.txt | bd3c61b60c40746cc7263cd7704e2db00e52f95fe370026bb1b1acd8a15a9493
C5144 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_LOAD_12887.md | 4 | contains "二十五个实际加载"
C5146 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\receive_f.py | 124 | contains "required"
C5011 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper_basis_g.py | 5cb756914809af1de18552a500fb75c5c5015e8499ab431d6bc79124fa1e4baa
C5012 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\keeper_basis_g.txt | 82dff23344ab3d0e1d520f6f93ec855ec87bba42dc415ebd934f9f31b4bc513b
C5014 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper_scope_g.py | a34a310dd2445b4ce4cf4724b2b1ac36b76d3ffbe12c778b7d77b74a54b834a4
C5015 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\keeper_scope_g.txt | 95dba3f7e5f179507349a160329784f6350a17a8e96001cba2d84ff049738e2e
C5107 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\keeper_scope_g.txt | 258 | contains "synthetic process"
C5108 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\keeper_scope_g.txt | 263 | contains "def checkout(t)"
C5109 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\keeper_scope_g.txt | 275 | contains "keeper06.py"
C8308 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\HANDOFF_PREOPEN_30B.md | feffcd9646887406f4253fd4bcbc767a1e5917967ea617e27780b14c5ddcfd3f
C8309 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\CLAIMS_HANDOFF_PREOPEN_30B.txt | 3fb918ac6e22153d6cc63110f5ffc9836256e6c1d8fb3a7c4a82e1a80161e092
C5145 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\HANDOFF_PREOPEN_30B.md | 27 | contains "工单仍未签发"
C5165 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 2 | contains "External review"
C5127 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 75 | contains "final_bytes"
C5153 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 107 | contains "02_s06_score"
C5025 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\join_g.py | 016e1417d984b5bca95908a04e423964056b83d809009be9ba783960e46fe8b0
C5026 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_keeper_g.py | 327bb112befbac6208ac8a166b881189705c7e5085a9b40a2b1fe805b6ad0048
C5016 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a
C5017 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper07.py | baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1
C5130 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_keeper_g.py | 177 | contains "positive real connect and bind"
C5131 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_keeper_g.py | 179 | contains "admission pins"
C5132 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_keeper_g.py | 183 | contains "prior receipt"
C5133 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_keeper_g.py | 191 | contains "disk occupied"
C994 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a
C995 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link07_b.py | f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59
C5123 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_706.py | 178 | contains "self.keep_companion"
C5112 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 74 | contains "issue_pin"
C5113 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 147 | contains "keeper.checkout"
C5114 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 149 | contains "keeper.software"
C5110 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 171 | contains "keeper06.py"
C5111 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link07_b.py | 173 | contains "keeper07.py"
C5126 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 73 | contains "owner_checked"
C5137 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\join_g.py | 279 | contains "keeper_pin=h"
C996 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\WORKER_06B.in.json | f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71
C997 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\WORKER_07B.in.json | 0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd
C5129 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 151 | contains "@WORKER_SHA@"
C5157 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 83 | contains "issued['worker']"
C5158 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 84 | contains "issued['start']"
C5147 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 103 | contains "bundle=dict"
C5148 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | 103 | contains "bundle=dict"
C5150 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\software_706.py | 128 | contains "bundle ="
C5160 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 75 | contains "sha(buf)"
C5161 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\release_706.py | 147 | contains "set(proof)"
C5134 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\join_g.py | 219 | contains "contact.independent"
C5135 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\join_g.py | 260 | contains "== 20"
C5136 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\join_g.py | 268 | contains "bundle = cur.encode"
C5122 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 91 | contains "persistent one-use lock"
C5128 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 42 | contains "target.open('xb')"
C5154 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 63 | contains "'reissue'"
C5168 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 70 | contains "def _save"
C5115 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 157 | contains "keeper.keep_companion"
C5116 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 130 | contains "keeper.confirm"
C5124 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_706.py | 189 | contains "entry readback"
C5125 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\software_706.py | 305 | contains "companion readback"
C5156 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\runtime_706.py | 162 | contains "row['entry']"
C5159 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link06_b.py | 131 | contains "ack =="
C5117 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\link07_b.py | 152 | contains "keeper.lineage07"
C5118 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 106 | contains "prior count"
C5119 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 112 | contains "sequence"
C5120 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 113 | contains "reused identity"
C5121 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 90 | contains "two original desk reconciliations"
C5163 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 109 | contains "reconciled"
C5004 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\entry_basis_g.py | 05b5324b733ad6c9eaa558cb3cf63387d4a57e4cd05a9543a16b19c462a776e6
C5005 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\entry_basis_g.txt | 9ee5aada81ed374cde08753f470451622fee69343ab3e048599baefa2a87d106
C5006 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\routes_g.py | 3be9d09774bf7401f86ef465c4e096663a8f76afbbfecbbdb3c2b71fc272e984
C5007 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\routes_g.txt | e609ee36acca8008ae6188db2b5cd8574dadd0b001940faca6f4275e084d9624
C5008 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\fields_g.py | ec1b06c19f1aacf2c7ee8c4e752d1fc011e9b2fdee1a7e4af083b6ab62f6a77b
C5009 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fields_g.txt | 667940d44133c2f297708ad72d31133ba1d0129f9a5896809fae5e3a0304387f
C5020 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\local_join_fields_g.py | ae9e474c208aa49551160c986b816477a665c5470823a21ebf89c7f0dca3462d
C5021 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\local_join_fields_g.txt | b0598b28c28f1cc528bcd9454b18ef31853aa6119bf00077c955087eddf666e3
C5022 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\source_inner_g.py | 49852cac40d43a64212d4182468fd20776c2bc06c6eea4441c8a5401dac65438
C5023 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\source_inner_g.txt | 09ad3ca244c63bc4783decc207af6a9bd7efda8be6be7f1d73bb30485fdf2f3c
C998 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\CONTACT_B.json | 4f7212251b8ea0c18805f2b624d40938949c6e95e4325b331c31f127e9d26fce
C5715 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P12_30H.md | f48b1f3e4b6b6fb68f82610590fda25651f24c71436871fb0b9f4d35ed7186b6
C5716 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_P12_30H.txt | ba8e910b6dec1864d1cb706d1d7b5d71fb1215fad838f22700e2d4cc3a11a9c1
```
