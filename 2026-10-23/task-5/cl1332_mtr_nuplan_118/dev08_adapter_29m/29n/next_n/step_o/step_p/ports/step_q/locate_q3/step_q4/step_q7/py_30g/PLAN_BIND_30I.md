# 开发 06 及 07 软件审核原件归位计划 [C6200][C6202][C5900]
Tier 1 - 本机原岗向统筹交接两份软件审核引用，仅供装配 [C6200][C6202][C5901]。
Action: none
台北 2026-12-30 12:55。本项仅在新目录保存两份原件并为每颗各出一份待补对照的原引用稿。无新业务权限 [C6252][C6253][C5901]。

## 第 0 步 [C6204][C6205]
按第七版两技能和纪律 v4，原令和本次两份相邻回执都先核存在、末行 PASS、所记摘要和填时后正文摘要。两件第五行都按本颗分列，原审批限定软件范围，与环境岗已交审核表相符。原四份出处、历史未独证、对照空位与受托入口均沿用。未见冲突 [C7012][C5800][C5801][C6120][C6121][C6200][C6201][C6202][C6203][C6204][C6205][C6250][C6251][C6255][C5820][C5821]。

## 增量验收 [C6206]
- 原件身份。attach30i.py 6af2d24412b9512e4d4df6dd507bed923afb789b45735e98d46a29bceb4d2ffb 以两原文原始字节分别写部署、导入位，逐字节回读相等。每颗正例两位均取原文，反例依次只改一份原文末字节的一位，预期分别拒在 deployment.doc 和 imports.doc [C6206][C6252][C6253][C6200][C6202]。
- 逐颗绑定。attach30i.py 6af2d24412b9512e4d4df6dd507bed923afb789b45735e98d46a29bceb4d2ffb 对两颗分别取原稿的 scope、runtime、alias、native 按原规范编码，与本颗清单完全相等，运行表也按本颗取。正例部署和导入同取本颗清单原摘要，反例每次只换其中一个为另一颗摘要，分别拒在 deployment 与 imports.binding [C6206][C6250][C6251][C5035][C5036][C5038][C5039][C5811][C5814][C5147][C5149]。
- 审核边界。attach30i.py 6af2d24412b9512e4d4df6dd507bed923afb789b45735e98d46a29bceb4d2ffb 仅按原导入审核填真，保留原范围、历史与对照空位，其余字段逐字按原规范不变。正例两颗均应得到 OK，反例分别只改为假或只把本颗主机填到 peer.host，分别拒在 review 和 retained。原保管入口与既有验收不重复 [C6206][C6254][C6255][C5035][C5038][C5820][C5821][C5047][C5048]。

## 前提与扫描 [C6206][C7012]
原件、原稿与审核均按上述定位。计划、脚本、文证和生成件纳入本轮交接的本会话原始扫描，前段接上次底单。文证门按既有设计读取所引文件与自身依赖，本机独占另写，不接站或触碰实件 [C5818][C5819][C5901][C6206]。

SUPERSEDED-OK P06_DEPLOYMENT_30I.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6200]。
SUPERSEDED-OK P06_IMPORTS_30I.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6202]。
SUPERSEDED-OK zero_30i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6204]。
SUPERSEDED-OK zero_30i.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6205]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK MTR_WF_ENGINEERING_30H.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5800]。
SUPERSEDED-OK CLAIMS_MTR_WF_ENGINEERING_30H.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5801]。
SUPERSEDED-OK prep_control_h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6120]。
SUPERSEDED-OK prep_control_h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6121]。
SUPERSEDED-OK CLAIMS_P06_DEPLOYMENT_30I.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6201]。
SUPERSEDED-OK CLAIMS_P06_IMPORTS_30I.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6203]。
SUPERSEDED-OK HANDOFF_ENV_30H.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5820]。
SUPERSEDED-OK CLAIMS_HANDOFF_ENV_30H.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5821]。
SUPERSEDED-OK attach30i.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6206]。
SUPERSEDED-OK REFERENCE_06G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5035]。
SUPERSEDED-OK BUNDLE_06G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5036]。
SUPERSEDED-OK REFERENCE_07G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5038]。
SUPERSEDED-OK BUNDLE_07G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5039]。
SUPERSEDED-OK RUNTIME_06H.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5811]。
SUPERSEDED-OK RUNTIME_07H.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5814]。
SUPERSEDED-OK HANDOFF_KEEP_G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5047]。
SUPERSEDED-OK CLAIMS_HANDOFF_KEEP_G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5048]。
SUPERSEDED-OK scan_env_nm_h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5818]。
SUPERSEDED-OK scan_env_nm_h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5819]。

```claims
C6200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DEPLOYMENT_30I.md | 1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f
C6202 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_IMPORTS_30I.md | 2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660
C5900 | line | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 7 | contains "原环境岗优先交我可用的保管文件"
C5901 | line | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 8 | contains "仅用对应任务已有授权的普通软件"
C6252 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DEPLOYMENT_30I.md | 7 | contains "该原文供部署文件位"
C6253 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_IMPORTS_30I.md | 7 | contains "此原文供导入位"
C6204 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_30i.py | 865d3b14ce2732133ba05d4192450e393a7ec537dd40bd5e2423bff39f46ce0d
C6205 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_30i.txt | e8cab6b7cfe1a276bb21459b82177d1f58af06f758a31077a14beb966930c762
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70
C5801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WF_ENGINEERING_30H.txt | a211d46bd91d72401f7b222b473ffeac7c25bca3e05c2219d3a1e4e3c072e9fc
C6120 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\prep_control_h.py | 89e99c15b56b6fa0a59dee7e3221d32a4861434c3243960464010ac3fd69b4d8
C6121 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\prep_control_h.txt | ce1b55233ebef2fa787e357e542dc0011ddeeb12b57563a0e286b15044819b30
C6201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DEPLOYMENT_30I.txt | a24195c7b00dfa30dbec0e169afca1fc039a14d4a831ec819ec5e7d1c9075bc2
C6203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_IMPORTS_30I.txt | 9469cc0347ee3a3470ccaaa384d39c7d23acb067db5e09b1275a2a620c03b6a0
C6250 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DEPLOYMENT_30I.md | 5 | contains "06 的 binding"
C6251 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_IMPORTS_30I.md | 5 | contains "07 的 binding"
C6255 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DEPLOYMENT_30I.md | 6 | contains "原始安装历史未独证"
C5820 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_ENV_30H.md | dfb38553d458dfdad8e305a8d8e5793863bce57e0c7ed7e46cb3edfb8d8b776c
C5821 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_ENV_30H.txt | ef92b7ff1649e69ddb1b85104a99c86828f00839a2751ba0a34a025e3086fda8
C6206 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\attach30i.py | 6af2d24412b9512e4d4df6dd507bed923afb789b45735e98d46a29bceb4d2ffb
C5035 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_06G.in.json | 1dcfb141dc450f5f1e49f43bc4b5fc488d14f3ee23d49d785f745f0bf1687e09
C5036 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\BUNDLE_06G.in.json | 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b
C5038 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_07G.in.json | 5771c6d8338a88e14ef5d26287bc784a2151c1d5c161f03de420ab5f6ec937aa
C5039 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\BUNDLE_07G.in.json | 14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a
C5811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RUNTIME_06H.json | a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5
C5814 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RUNTIME_07H.json | e6a959fdfa030c9b6d737366afd796f2751f86fcffe371ff107114602472feab
C5147 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 103 | contains "bundle=dict"
C5149 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 105 | contains "binding"
C6254 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_IMPORTS_30I.md | 6 | contains "同意原表 imports.reviewed_before_entry 取真"
C5047 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_KEEP_G.md | b86897d4de40564b80b56dc8a5871d9455970d82935c2b0711806d84d5e5cb7f
C5048 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_KEEP_G.txt | 533bb5d8c071ca746e9f3ed576f99740e094fdd6608a04ae07a630ebb8cbb93a
C5818 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_env_nm_h.py | 954ea2242eaf2c7d2eb89026ec0e03dc80ec277720f268956f5b1eecb054e292
C5819 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 4f984612de8115db62be522bf64914d6bc630b6aaab0641a6fa6ca6290aa826b
```
