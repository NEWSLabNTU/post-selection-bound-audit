# 精度查因停报与逐岗交接续记　12 月 28 日 [C13][C3354][C3355][C3356]

Tier 1 - 本件替代此前交接中精度尚在值守和本机验证在办的时点，其余状态按前件 [C1800][C3354][C3355][C3356][C3379]。
Action: none
台北 2026-12-28 02:14。原 118 岗、原 Wayformer 岗分线。七项原答不变。无附带评分、真值、豁免、登记或受限转交 [C13][C27][C1800][C3079][C3080][C3081][C3082][C3083]。

## 1　MTR nuPlan 08 查因 [C2461][C2462][C3076][C3166]

精度在 02:07:06 结束。三个工人均退零，整步、外层与远程回执为 3，本机包装返回 1。原审结是 criteria_stop。02:06:25 已启动的干预与精度确有约 40 秒交叠，先于本次停报。没有据此撤销既有任务。既有 B01、P01 两处原停点完整保留 [C2905][C3229][C3336][C3351][C3356][C3357][C3360][C3361]。

台北 02:12:49.566 至 02:12:50.161，原岗单次核同批审结和其锚定的原汇总。原单先保留因附表另名引发的提示，再将其与被引计划并核。原请求不变。只收原生判定四项、身份及退出。原岗与统筹各自核过原件。此次只读核对的内外退出均为零，不能改变原计算未过的结论 [C3356][C3358][C3365][C3366][C3367][C3368][C3373][C3374][C3377][C3378][C3383][C3384][C3385][C3386]。

| 原判定 | 结果 | 可以说明什么 |
|---|---|---|
| D1 | 通过 | 单精度在有效键上复现原坐标差与首选是否相同的判定 [C2461][C3221][C3361][C3383] |
| D2 | 未过 | 双精度的坐标、首选、保留编号和控制构成联合条件。此次没有分项失败码，不能由这项推断哪一条失败 [C2461][C3076][C3361][C3383] |
| D3 | 未过 | 解码器地图折线的选择在双精度换序后仍有变化。不能把这一项当成编码器近邻变更的直接证据 [C2461][C2462][C3076][C3361][C3383] |
| D4 | 通过 | 换序前后各自的单、双精度差中位数均在规定范围内，不据此推导最大差 [C2461][C3361][C3383] |

原四项没有全过，不能认定仅由单精度舍入经折线选择放大。原验收拒绝未通过的父件。精度结果及其他两个独立分支均保留，近邻合判没有派发。若负责人另准以完整的未过件继续原查因，仍要原干预正常结束、三支逐件同源同键、控制齐、判法不变、独立许可。不能把原退出三改成零 [C13][C2461][C2462][C3076][C3083][C3166][C3321][C3356][C3361][C3383][C3386]。

## 2　其他各岗按原表，另核本机落件限制 [C3354][C3355][C3346][C3347][C3379][C3380]

Wayformer WOMD 原日志目录的现有权限允许其他已认证用户删目录本身、创建子项，属性中无直接删去任意子项的许可。未实际尝试删除。原岗按要求停在本级。没有已泄露的证据。普通索引仅保留行政字段是否兼容仍未证，无原目录改权或实收 [C3341][C3342][C3346][C3379][C3380][C3381]。
独立无关样件六对象的 Windows 实测已收。五件由保留句柄逐件读回，模拟子进程退出零，三项拒绝符合预期。这个结果不解除原目录停点，不授权模拟物进入正式流程 [C3346][C3347][C3379][C3382]。

## 3　第零步、前提与扫描 [C1800][C3354][C3355]

前表共八十五份引证，核收及本次具体证据分列。D01 补核首稿遇同源文件提示，独核系计划与其附表，两件俱保留并用。操作只由原岗经原登记入口执行。统筹自己的扫描在原 394 条之后续 124 条，含 104 条命令与 20 条文件变更，关键词零，四个非零为几何采认、干预单两稿及交接首稿的文证或访问初核，均另件更正。两段均不覆盖其他会话或受调程序内部。底单为本会话工具记录。续扫描提取时首次未识分页结构，对照实际字段区分页首与续页；另一次内存预览将未拼接引证的草稿当成全文，未触原件。截点后另核本机候选、现场回执、本次续记及登记，未直接接站 [C1800][C3290][C3291][C3292][C3354][C3355][C3362][C3363][C3364][C3374][C3377][C3378]。

第一个续记稿提示以下五处同源后件，均须与各自原件同时引用。首稿和提示保留，实际读单及原判据均未改变 [C3354][C3361][C3364][C3374][C3386]。
SUPERSEDED-OK own_g28.jsonl 第一段工具底单，末段另有独立底单，不覆盖前段 [C3290][C3362]。
SUPERSEDED-OK scan_g28.py 首段扫描程序，绑定的范围与末段不同 [C3291][C3363]。
SUPERSEDED-OK scan_g28.txt 首段输出，末段不含前段记录 [C3292][C3364]。
SUPERSEDED-OK dev08_cause28_r2_D01.txt 原计算受理及退出，后件是原判据的独立只读回执，不取代原计算 [C3356][C3383]。
SUPERSEDED-OK PLAN_FLAGS.txt 原计划，后件第一行注明是摘要附表，二者并用 [C3366][C3367]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2461 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_B10_CAUSE.md | 8b57812aff49ed1850e4bbde1c179a37f431f22d36a11d164a18a002f2b0f693
C2462 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\ACCEPTANCE_PLAN_NEIGHBOURS.md | 9158ee71e1fb35dd4e1e4d05b5105a2990115c1f04ccca5aa94cf259fa4ce8f5
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2905 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\REPORT_DEV08_T01_P01_B01.md | 0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7
C3076 | sha | T5\cl1332_mtr_nuplan_118\pc_b01_scope_1228\scope02\REPORT_B01_SCOPE_02.md | 936b5a0db9244843970ca23f538025a00708f5cddefe53200373fa370faaf08e
C3079 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_oldfour28.json | 9b64fad55d3b78f57c985f11c4c62bcf8244a422444e26fe84ea91c1ace876cb
C3080 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_twohold28.json | 30d0dbf900e0f47b3f2fefd47029fb0fc0ed38f0aeb62e4da7af2c901a8d2db4
C3081 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_wfsummary28.json | 765f2a1ecf5b89f8205ea831f60e6abdd94a7730c1b02e1bf9a25dbf27287292
C3082 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_devhq28.json | 27720475f9cb23b59ac567240a274667db236a368c236dcfed8c95be8b09215e
C3083 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_08_B01_P01_28.json | 50b8d2bf94bd5314688fbff9758a6117454bb7475ee8b726add5dd2504846412
C3166 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228\PLAN_CHECK28.txt | 40db528a4ce8f0b6b2f66707580d5158b7f630ccfeada3f08a4a7297307260cf
C3221 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2\REQ_D01.sh | 54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec
C3229 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_CAUSE28_NEW_ROOT_20261228.md | 12debdb500a6a17f2aedeb49aa68fa56c865ca982a4464cac090cabba16585ed
C3290 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\own_g28.jsonl | 258a32d8a8a8f638c2033cce6bbd95af9ea8ab7271f6bf8a174a61a93f011baf
C3291 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_g28.py | 4cc366b1efb14fb2978cb40c29aa681ca80e6d710e84c4bc436cfea63bfd6973
C3292 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_g28.txt | 0176d26fa5a1b3714358b1068a4633f27ad5899c7b3059b5e255a52379e91333
C3321 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_reconcile01\PENDING_F01.sh | 0a16afbb3a6ebd1ebabfb80db19d1e80ffe103e2d997dbbe310fc6eb2d38eeb1
C3336 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_FORWARD08_20261228_r3.md | 5d01105a1c3594e575859edea6e6667c61b2e490f25d95e8378b125d7f1eedcc
C3341 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\HANDOFF_WF241_CUSTODY_PC_1228.md | 2be3c68f45f27860752fb762da1396b565729a047d6879f2502cc630b39d4b7d
C3342 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\CLAIMS_HANDOFF_WF241_CUSTODY_PC_1228.txt | 3ae35dd82a77db94bdd1b410373204a42088e51d1962f7f8b0ac8146f3f60da5
C3346 | sha | T5\cl_mainline_coord_resume_20261226\takeover\WF241_LOCAL_CUSTODY_TEST_20261228.md | d1374d3f0dff7b40e3a4bc658c5a25ad834a502c6ef1c46de09eb97c119fe655
C3347 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_WF241_LOCAL_CUSTODY_TEST_20261228.txt | ec465fcf11bc5be2ebb6e693cc314d7430a0521e55830f874c44110272caac03
C3351 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_f_begin28_27.txt | d720aeec23a958c38e4edd6102d2b493beae73de4ed582155817ac134f187c2c
C3354 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ACTIVE_GAPS_HANDOVER_R2_20261228.md | 4df92e7cf400804ed2c3fb2c9e020fbc3743dcc9bfdc1ae243805b945fb93dc3
C3355 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ACTIVE_GAPS_HANDOVER_R2_20261228.txt | 66437ed16b693765f694f0c59404e6cf9bdb28146c91393c0b57b49e99fbd622
C3356 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_r2_D01.txt | 902e4e7618d9c35882a8540d00b8cbc940dbe4f41803c936ef3802deda4cd46a
C3357 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_r2\records\receive_D01_r2.txt | beb632a459b02205fd5a0ad799806011916a3f0f8ca64e3d47b340d62aa813e8
C3358 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_D01_VERDICT_ONLY_PC_20261228.md | aa3e2abb9d4b8ffb3230e074634e6d8c61819ffdb84a5b152fe74e31cb0668f7
C3360 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_precision_stop28_27.py | f3c9c95b1f401a87e328c41946ae75583abc7e646a3abc7a7af06d9253401020
C3361 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_precision_stop28_27.txt | 2f3df80869fd75f78d41ae1947a8c47eec0dc41f3a5fa0b7ad02962e98e4192a
C3362 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\own_g28_tail.jsonl | 28421afbd47867d3059f58201155d28aa4fe085090e1ec965d52fe51fb727faa
C3363 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_g28_tail.py | f46f99183995fb475054e8e9019c31dc098844be7ea5039af05bfcfce4cf5bae
C3364 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_g28_tail.txt | bf31ae89165410064dd60ef3c20273bcd27cc4b44a5223ddfe30d0fa1af29745
C3365 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_verdict01\READ_D01_FLAGS.sh | 247a73c51d1ea743ae1c5bcf1afc33259bb43f87699dd53b7c22ac915e6ebd6b
C3366 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_verdict01\PLAN_FLAGS.txt | 7fc050d66ea969547161f72150dbe87e83fec6c7ceb209ade1625822188973b3
C3367 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_verdict01\PLAN_FLAGS_PINS.txt | 1cf101c071889b4a4761c66664642590911790a5f39fbdfa79915578e8a8a5c5
C3368 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_verdict01\records\test_flags.txt | 44c582896403b721ac6946221fbc112c60dca0a33ae1dc0c39a69bcb701f88fd
C3373 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_d_flags28_27.py | b45b54a32419eb6a78d41c9b0c66b29431281a916ac93dd4993ba5c24ec9f886
C3374 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_d_flags28_27.txt | 57aeea92d6fc80504c4ae1ee0fe8dcb136dd162bca6586ae3b16f06261d12739
C3377 | sha | T5\cl_mainline_coord_resume_20261226\takeover\READ_118_D01_RULES_20261228_r2.md | 1cc46c2b9a61040173745190a86458767224a0b6c042c65a05dcc7cef15bca05
C3378 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_READ_118_D01_RULES_20261228_r2.txt | 4b321fd12d1e4f62363cbbd52cd9c37c97e06ef4dc8496a25c21aa7586be96e3
C3379 | sha | T5\cl1328_wf_origin\custody_probe39\HANDOFF_WF241_LOCAL_CUSTODY_1228.md | 661b4a74b9eded021b5f006cd2933b6564fbf9bd9b179f63d511b6dc14f0f06a
C3380 | sha | T5\cl1328_wf_origin\custody_probe39\CLAIMS_HANDOFF_WF241_LOCAL_CUSTODY_1228.txt | fedac32288d67a2dde3a0b4f10e79b1dabc09348a62dd76216341047f435d699
C3381 | sha | T5\cl1328_wf_origin\custody_probe39\records\parent.txt | a38b861b5b2dc43a8d24f72d960015773bd15ab5a2de7ddb8a534e091eba5fe1
C3382 | sha | T5\cl1328_wf_origin\custody_probe39\records\handles.txt | c3e3e36fae993a13fe52047498eb80112f5f1375170ff449a7582982824b7e11
C3383 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\dev08_cause28_r2_D01_flags01.txt | 707a0fe982e210c32310c42a9ae1e41eaa0bfbf712504cd4fa877a1724e354ea
C3384 | sha | T5\cl1332_mtr_nuplan_118\run_dev08_118_pc01\b01_diagnostic_1228_verdict01\records\receive_flags.txt | db0c4d9e1cc17877a70e1546e7462f0dad13ee3036b0b4a4f035308148152ddd
C3385 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_d_stop_final28_27.py | bff0a1beb59ccb3699e7d097d678f190820be3b16d50c9e69e016e19047a0b88
C3386 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_d_stop_final28_27.txt | 871d96626d943d1e1654337891d3d22dab59871b531ee8906cf82c46a250f483
```
