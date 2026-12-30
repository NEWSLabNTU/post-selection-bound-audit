# 30I 续件　开发 06 和 07 独立对照页及程序收件计划 [C6300][C6301][C6202][C6258]
Tier 1 - 本机环境软件引用，只补齐独立对照和已核导入项 [C6350][C6351][C6254][C5901]。
Action: none
台北 2026-12-30 13:06。第 0 步按两技能第七版和核对纪律 v4。原审核两篇及本次对照均核相邻回执、末行 PASS、文内所记正文摘要和填时文件实算。新页给指定主机和三个软件版本，定位为独立期望值，与原空位及已核范围无冲突，无真实签发和站端操作 [C7012][C7013][C6200][C6201][C6202][C6203][C6204][C6205][C6300][C6301][C6302][C6303][C6350][C6351][C6214][C6215]。

## 增量验收 [C6308]
- 原件与原程序。peer_i2.py 918a2a65fee0316b77d8f33c5a46cd433b0c58b68463be72291f9ed5b77b2039 取本次指定对照页完整字节为 wayformer.doc，原位七件在两颗各自 current.prepare 进行首次完整接收，期望返回本稿摘要、原运行表、历史未独证与无授权。每颗只改对照正文末字节的一位，预期本机拒在 document，原程序拒在 document wayformer [C6308][C6300][C6350][C6351][C6353][C6354][C881][C890][C6214][C6215]。
- 对照字段。peer_i2.py 918a2a65fee0316b77d8f33c5a46cd433b0c58b68463be72291f9ed5b77b2039 从原页第 4 行取四值对照。按本颗运行表，本次静态比较四项应各自相同。依次只改 host、python、numpy 或 h5py 一项，期望原值转录检查拒在 peer。该检查只保证转录忠实，保留原程序仅比较同异的语义 [C6308][C6350][C6352][C5811][C5814][C5217][C6355]。
- 现场审核稿。peer_i2.py 918a2a65fee0316b77d8f33c5a46cd433b0c58b68463be72291f9ed5b77b2039 每颗以 H 原稿为底，九件来源不改，只把有原审的导入位填真，预期 OK。单改 gate_reviewed 为真应拒在 site boundary。控制清单仅调整原对照、引用和审核稿三个来源位，所有生成件逐字节回读。仍须由独立审核方在当次给定其余字段和审核原件 [C6308][C5810][C5813][C6254][C6356][C6357][C6218][C870]。

## 前提与扫描 [C7012][C6227]
前提为上述现成独立材料、新页及该页原回执。首段底单接本会话原记录，增量原文和脚本文证操作并入本次交接续扫。实际输入、预约、日志和签发不在此次验收范围 [C6227][C6300][C6301][C5901]。

SUPERSEDED-OK REF_WF_241.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6300]。
SUPERSEDED-OK CLAIMS_REF_WF_241.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6301]。
SUPERSEDED-OK P06_IMPORTS_30I.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6202]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK P06_DEPLOYMENT_30I.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6200]。
SUPERSEDED-OK CLAIMS_P06_DEPLOYMENT_30I.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6201]。
SUPERSEDED-OK CLAIMS_P06_IMPORTS_30I.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6203]。
SUPERSEDED-OK zero_30i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6204]。
SUPERSEDED-OK zero_30i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6205]。
SUPERSEDED-OK zero_peer_i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6302]。
SUPERSEDED-OK zero_peer_i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6303]。
SUPERSEDED-OK REFERENCE_06I.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6214]。
SUPERSEDED-OK REFERENCE_07I.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6215]。
SUPERSEDED-OK peer_i2.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6308]。
SUPERSEDED-OK current_706.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C881]。
SUPERSEDED-OK current_707.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C890]。
SUPERSEDED-OK RUNTIME_06H.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5811]。
SUPERSEDED-OK RUNTIME_07H.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5814]。
SUPERSEDED-OK SITE_REVIEW_06H.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5810]。
SUPERSEDED-OK SITE_REVIEW_07H.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5813]。
SUPERSEDED-OK CONTROL_06I.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C6218]。
SUPERSEDED-OK route_7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C870]。
SUPERSEDED-OK scan_control_i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6227]。

```claims
C6300 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\REF_WF_241.md | 4a232a2943ce605068a7ddef2e53863a5a6807436af0a0bbf638da52dd6bf52e
C6301 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\CLAIMS_REF_WF_241.txt | 60cb1190e0f15d6382125fdbed6d5adf2605da126f3ec1f31002fa521b8453b7
C6202 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_IMPORTS_30I.md | 2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660
C6258 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 135 | contains "peer 只认已有 Wayformer 参照原证"
C6350 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\REF_WF_241.md | 4 | contains "peer.host = newslab-server-241"
C6351 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\REF_WF_241.md | 13 | contains "所列凭据未证历史评分实际启动"
C6254 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_IMPORTS_30I.md | 6 | contains "同意原表 imports.reviewed_before_entry 取真"
C5901 | line | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 8 | contains "仅用对应任务已有授权的普通软件"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C6200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DEPLOYMENT_30I.md | 1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f
C6201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DEPLOYMENT_30I.txt | a24195c7b00dfa30dbec0e169afca1fc039a14d4a831ec819ec5e7d1c9075bc2
C6203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_IMPORTS_30I.txt | 9469cc0347ee3a3470ccaaa384d39c7d23acb067db5e09b1275a2a620c03b6a0
C6204 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_30i.py | 865d3b14ce2732133ba05d4192450e393a7ec537dd40bd5e2423bff39f46ce0d
C6205 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_30i.txt | e8cab6b7cfe1a276bb21459b82177d1f58af06f758a31077a14beb966930c762
C6302 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_peer_i.py | 952e7c4517bb1d01876f253c27907553adb1abb47ebf02344b1b653141d39fc2
C6303 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_peer_i.txt | 8420449750f8811aafe986e5455985e39c5bb62aeb3b11ffd57f588da11d395c
C6214 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_06I.in.json | 6d3f1e3d7b539fbf63c7072e1cf80976786270cd6bbdec00dac07ba0d8c6ab20
C6215 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_07I.in.json | 0420d1860c87c45684682ebc44a7e5b3501a28b8ad8280f2bab89b5e37b94eb6
C6308 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\peer_i2.py | 918a2a65fee0316b77d8f33c5a46cd433b0c58b68463be72291f9ed5b77b2039
C6353 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 75 | contains "document "
C6354 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | 75 | contains "document "
C881 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592
C890 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868
C6352 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\h\REF_WF_241.md | 11 | contains "版本原据"
C5811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RUNTIME_06H.json | a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5
C5814 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RUNTIME_07H.json | e6a959fdfa030c9b6d737366afd796f2751f86fcffe371ff107114602472feab
C5217 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 111 | contains "comparison"
C6355 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | 111 | contains "comparison="
C5810 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\SITE_REVIEW_06H.in.json | 7a671e964d71c99eb3f0c62f56be48b65ca58464246e474ceede0db7b3c9b70d
C5813 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\SITE_REVIEW_07H.in.json | 4dae838ad712b2ed105eda287c362729aefac275d81e2fdb3c9fcbaf6f25cc8e
C6356 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 70 | contains "encode(proof)==reviewed"
C6357 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 69 | contains "other_dependencies_covered_by_original_runner"
C6218 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\CONTROL_06I.tsv | c3a81df1903b0ef6cafacc2d7c170adcb61b41e48f2c9ce728497741cf5667b0
C870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C6227 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_control_i.txt | 47fea34629fc903660b7492154e572dd955c5a63961bc677bc4d108267b0246a
```
