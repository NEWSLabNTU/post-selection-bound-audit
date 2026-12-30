# 30K 第三项　MTR 开发 06 首笔用途件职责核对 [C10]
Tier 1 - 本机行政核对。误读分工会把登记签名当作单笔许可，可按所引原文纠正。[C10][C32]
Action: none

**结论**　在本岗原登记文稿、首笔申请、批复、分工和所列读取程序中，未见将机器用途件的制作或转交专属指定给原登记岗、原软件作者或另一特定岗的条款。已有明确限制的是谁决定用途、谁保管日志和谁执行。统筹可在工程职责内组织本笔原文的机器化与核交，沿原保管流程交给 118 受托执行岗。此为对既有分工的适用意见，不新增签批人或转授读取权。[C20][C21][C22][C23][C24][C25][C28][C29][C32][C39]

## 1　原件与权限

- 原登记候选 v2 第 85、397、401 行把 F3 所需许可与科学登记分开。候选稿自身未签。这里沿用原用途定义，不据候选稿认定后续签署状态，也不把候选稿摘要填入程序。无需原登记岗重签。[C12][C32][C33][C45]
- 原答第 10 行为“批准，仅限 06 这一笔判定”。结合问句、06H r2 第 5 行及 30J 批复第 5–6 行，限 241 原保管流程核齐后的开发 20261006、原 795 个不同窗口、01_s06_f3、minimum_usability_gate 一次。只回原定行政结果，不含评分、其他种子或第二次读取。原授权不另行委托，现场命令另核发。[C21][C22][C23][C24]
- 29H 第二节第 12 行、30J 接续第 5 行及 30I 第 20–22 行将权威日志、初始对账与接收交统筹，118 负责环境与受托执行。交接号不能代预约号。其他主线的授权分工不移植到本笔。[C28][C29][C31][C43][C10]

## 2　按原手续出具与转交

1. 由统筹保留原问答、对应申请与本笔批复，按既有正式格式在原域据原批办理，逐项核回用途、颗、原登记和许可边界。06H r2 第 12、18 行限定本笔批复只对应请求中 unlocks.minimum_usability_gate 的正式引用。申请 packet、文稿回执和旧稿均不能充当用途件。保留原请求其余独立引用的来源。[C21][C22][C23][C25][C30][C42]
2. 由原保管流程取得该正式件路径和实际字节摘要，供本笔最终请求引用，并在原受控渠道交核。access_io.py 第 25–26、37–54 行按引用核件，本用途在去重后只取一个名称。开发分支要求登记摘要匹配 PLAN_SHA、种子匹配 SEED、draft 不能为布尔真，继而交 check_split 核用途。第 109–111 行在预约前再调该检查。单改草稿标志无法证明授权。[C34][C35][C36][C37][C38][C39][C40][C41][C46]
3. 依 06H r2 第 19–20 行与 30I 第 29 行，授权时刻留在外部原凭据，独立 issue_pin 在先，再核本笔 site 和最终请求，按原保管程序形成 admission 后才取其规范字节摘要作 issue。两者均不可替代用途件引用。授权正文不进共用 SSH 记录，日志预约由实际入口产生，不预写。[C23][C26][C27][C47][C31][C41]

**证据边界**　所列 access_io.py 是消费端。第 14 行从 cl131.common 导入检查函数。本次未核该外部函数内部、正式生成器或实际签发实体，不能据外层字段反推完整格式或断言任意岗位均可签发。如需软件落地，确切待核的是同版用途件生成约定与该函数对签发来源的要求。登记岗没有据此补造票据或另立格式。[C34][C39][C44][C10]

## 3　第零步、前提与命令记录

按第七版双技能及 v4 核派发及相邻回执、所列行政材料与软件。派发填时摘要与回执一致，末行为 PASS。原申请在批复之前，申请中的未发状态与随后单批相容，未见相反原证。第 1 节依据原答、批复、职责与登记，第 2 节另据版本、保管交接和消费者。其他岗派发只作背景。[C10][C11][C15][C21][C22][C42]

本机仅做文证核对，无新增业务程序或执行验收。records/check_duty.py 按点名摘要及回执核对，运行前后摘要相同。首份输出为 records/check_duty.txt。命令底单 records/calls.txt 由本轮可见调用手录，词面扫描只覆盖该底单，不覆盖工具内部或其他会话。后续补记为首次运行前修正本机根定位、取摘要、执行该文证脚本、留存及读取输出、编写本件、取摘要与运行 gate_all.py。无接站、取旧票、实签、预约或数据访问。[C13][C14][C15][C10]

SUPERSEDED-OK ORIGINAL_DUTIES_30K.md 仅定位本次所核原文及对应范围 [C10]。
SUPERSEDED-OK CLAIMS_ORIGINAL_DUTIES_30K.txt 仅定位本次所核原文及对应范围 [C11]。
SUPERSEDED-OK MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md 仅定位本次所核原文及对应范围 [C12]。
SUPERSEDED-OK P06_AUTH_30J.md 仅定位本次所核原文及对应范围 [C22]。
SUPERSEDED-OK HANDOFF_FIRST_06H_r2.md 仅定位本次所核原文及对应范围 [C24]。
SUPERSEDED-OK HANDOFF_P06_CONTROL_I.md 仅定位本次所核原文及对应范围 [C29]。
SUPERSEDED-OK access_io.py 仅定位本次所核原文及对应范围 [C34]。
SUPERSEDED-OK P09_P06_APPOINTMENTS_29H.md 仅定位本次所核原文及对应范围 [C28]。
SUPERSEDED-OK P06_JOIN_30J.md 仅定位本次所核原文及对应范围 [C43]。
SUPERSEDED-OK OWNER_06_F3_30J.json 仅定位本次所核原文及对应范围 [C21]。
SUPERSEDED-OK OWNER_1308_20261226.txt 仅定位本次所核原文及对应范围 [C20]。
SUPERSEDED-OK check_duty.py 仅定位本次所核原文及对应范围 [C13]。
SUPERSEDED-OK calls.txt 仅定位本次所核原文及对应范围 [C14]。
SUPERSEDED-OK check_duty.txt 仅定位本次所核原文及对应范围 [C15]。

```claims
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORIGINAL_DUTIES_30K.md | ef6111a3e01847933ee6aee3a82b8ec74bf9f72c80c5eaf1ba5ceb73de3b9d68
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORIGINAL_DUTIES_30K.txt | e60a6faf920f8f12d3c8c3e1e236dc3347da83da9ba238fc8edd807cde71e48a
C12 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C13 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\duty_30k\records\check_duty.py | e609d14e5071d2e90d9922e9c68ece8e3d4bca9f7c5f0df869365c2b235be62d
C14 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\duty_30k\records\calls.txt | a78bf7707a941f4bd6be7d1fdb225c02d553f473351d3a5c5cb7688154ce5e4e
C15 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\duty_30k\records\check_duty.txt | 0da52b82856cfc0eabbabe8fb91a1344361491753bf245302f4d1419b9fc134a
C20 | line | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | 4 | contains "工程、排期、资源和验收你代批"
C21 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\OWNER_06_F3_30J.json | 10 | contains "批准，仅限 06 这一笔判定"
C22 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_AUTH_30J.md | 5 | contains "原答问句与申请同时绑定"
C23 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_AUTH_30J.md | 6 | contains "原授权不另行委托"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_FIRST_06H_r2.md | 5 | contains "原环境岗在统筹独占交口并核齐原条件后执行"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_FIRST_06H_r2.md | 18 | contains "本人批复只对应 unlocks.minimum_usability_gate 的正式引用"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_FIRST_06H_r2.md | 19 | contains "先有独立 issue_pin"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_FIRST_06H_r2.md | 20 | contains "与独立签发的 issue_pin 用途不同"
C28 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 12 | contains "负责权威本、初始对账和接收"
C29 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | 20 | contains "118 岗负责环境与受托执行"
C30 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | 26 | contains "最终请求须以本颗许可"
C31 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | 22 | contains "真实号只在原 open_access 的 reserved_before_open 取得"
C32 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 397 | contains "not a new training release or access permission"
C33 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 85 | contains "require separately authorized labels"
C34 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 26 | contains "json_verified(ref['path'], ref['sha256'])"
C35 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 42 | contains "dict.fromkeys(('minimum_usability_gate', purpose))"
C36 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 51 | contains "unlock['registration_sha256'] == PLAN_SHA"
C37 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 52 | contains "unlock.get('seed') == SEED"
C38 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 53 | contains "unlock.get('draft') is not True"
C39 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 54 | contains "check_split('dev', name, unlock)"
C40 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 110 | contains "check_split(request['split'], purpose, unlock)"
C41 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 111 | contains "reserved_before_open"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_FIRST_06H_r2.md | 12 | contains "packet 是申请"
C43 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_JOIN_30J.md | 5 | contains "日志原件由统筹独管"
C44 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 14 | contains "from cl131.common import check_split"
C45 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 401 | contains "unsigned."
C46 | line | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | 43 | contains "request['unlocks'][name]"
C47 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_CONTROL_I.md | 29 | contains "授权时刻留在外部原凭据"
```
