# CL1218 | 密度与换对象相对一次前向修正的关系 · AutoBot nuPlan 开发集 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-14 22:19 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**探索性结论。** 这批数据不支持“简单场景修正更好，复杂场景换对象更好”。相邻档不单调，两端点值都偏向换对象，分档区间都跨零。只说明在这一输入轴上没分辨出稳定趋势，不能据此排除其他场景因素或宣称两法等效 [C01][C13][C14][C16][N01]。

## 已核　口径与结果

30 米内当前有效非自车车辆数 K，切点 4 和 9 在读开发分数前锁定。下表 E 是 F0 总误差 S − N6，负值有利于换对象。G 是主表 K6 总收益 S − N6，正值有利于换对象。单位毫米。三颗等权。两种带均为名义 98.75%，日带用原城市分层程序，二级带再抽日内完整录制段，始终保留段内同档全窗。带按各自统计量计算，不构成联合保证 [C01][C02][C03][C04][C05][C10][C13][C20][C21]。

| K | 窗／段／车辆日 | E | 日带 E | 二级带 E | G | 日带 G |
|---|---|---:|---|---|---:|---|
| 0–4 | 1100／144／40 | −2.782 | [−10.457, 4.894] | [−9.459, 6.210] | +2.782 | [−4.894, 10.457] [C13] |
| 5–9 | 910／137／39 | −0.147 | [−3.208, 2.914] | [−4.252, 4.184] | +0.147 | [−2.914, 3.208] [C13] |
| ≥10 | 905／128／38 | −3.244 | [−11.157, 4.668] | [−10.059, 2.688] | +3.244 | [−4.668, 11.157] [C13] |
| 全部 | 2915／146／40 | −2.501 | [−4.373, −0.630] | 分档补充不用于替代总体 | +2.501 | [0.630, 4.373] [C03][C13] |

**高减低**　E 差 −0.463 mm，配对二级带 [−10.810, 7.943]。06、07、08 各为 −2.832、−4.047、+5.491。共同 38 个车辆日内低档 925 窗、高档 905 窗，按日配对差 −0.385，日带 [−9.622, 8.852]。去掉非共同日未改变读法。二级抽样中各档和差的无支持抽次均为 0 [C10][C13][C14]。

## 已核　机会与构成

| K | 可换入窗数 | 原层级权重下 p | 有机会时 E，mm | L 为 0／1–26／27–52／≥53 的窗数 | 速度三档窗数 |
|---|---:|---:|---:|---|---|
| 0–4 | 667 | 78.72% | −3.534 | 433／394／164／109 | 223／275／602 [C13] |
| 5–9 | 883 | 97.74% | −0.150 | 27／306／293／284 | 297／239／374 [C13] |
| ≥10 | 905 | 100% | −3.244 | 0／137／361／407 | 446／184／275 [C13] |

速度分界为 0.5、5 m/s，等值归右。p 使用日、段、窗等权，不能直接用表中窗数相除。L 为 0 的窗逐种子差均为 0。各档 E 等于 p 乘条件均值。低、高两档有机会时的点值相近，中档接近零。不能由高密度下可换机会更多推断换对象相对收益更高。速度也随分档变化，本分析未识别因果效应 [C10][C13][C20][N01]。

按全体原权重，低中高对 E 的贡献为 −1.15028、+0.01638、−1.36759 mm，精确值相加得到总体。各档单独报告用档内重建权重，不能按窗数加权倒推总体。数值四舍五入，原精度和三颗逐档点值见 C13 [C10][C13]。

## 复现和边界

241 输入按 C21 得 C03。正式 WOMD 输入 5867 条，类型、距离、候选合并及身份检查通过，能按同规则计算。该检查未计算 WOMD 分档效应。开发分数使用 CL259 原文件 C06–C09，读既有分数，不读原始真值。总体三颗及其平均的点、带端点差均为 0，重抽索引匹配。Python 3.12.14、NumPy 2.3.5，PCG64，20261021，每种 10000 次。本机执行如下 [C01][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C21]。

```powershell
$env:OPENBLAS_NUM_THREADS=1
& "$env:USERPROFILE\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" -I -B cl1218_autobot_dev_scene_groups\dev_groups.py
```

本次分析在看到总体结果之后提出。其他集沿用同一固定切点，留出只拟并入多对象那一次，在内存汇总，补充登记与用途待负责人签字。未碰 WOMD 或留出逐场景两臂差，未增加访问 [C01][C10][C15][C16][C17][C18][C19][C20][N01]。

```claims
C01 | sha | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md | cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4
C02 | sha | T5\cl1218_autobot_dev_scene_groups\CLAIMS_LOCK_CL1218_DEV_GROUPS.txt | 6b7d891c1e3d7ee5b76847166bf9fec023a2affcd175cf4a9412fc04db346f43
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9008_10.4.42.241\stdout.txt | 81df57e03ddbc089b5c5a7cb581357d8a32fbe5034a39dabe7827d350b2a1852
C04 | sha | T5\cl224_policy_label_variants\v1_2\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C05 | sha | T5\cl894_preread_resolution_check\exec\preread_resolution.py | 55805c2e72b11ce01a4cd48d49d7e6536678b6dd542b378eda09fbe77eb11e5d
C06 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261006.csv | c8f7b5d6662fb666963ab8eaeb1c34429975c009136ef3ad60d7a4d154bd5b15
C07 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261007.csv | a6c09657bf82675dd78f80c88d6992e273c2baa5ba1063132a39b84f4d8bf025
C08 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\PER_WINDOW_s20261008.csv | 9f40002edc5b052acd06bd52d6d9477108cf9eed86279fedd3dc121613c5a6f5
C09 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\SUMMARY.json | 937d30047be19ca1a91f6667b22bad515cd0ce3e533841651dec1338ad50361b
C10 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.py | a230ca8f110837de19d22977dbd669c639bda0a749ce12e72e64df4638b5ed01
C11 | sha | T5\cl1218_autobot_dev_scene_groups\PLAN_CL1218_DEV_RUN.md | 73d715c8a4f41edf7b6b81da3f8372ca6cd7192929fdcfb82deafbf458e2f1b2
C12 | sha | T5\cl1218_autobot_dev_scene_groups\CLAIMS_PLAN_CL1218_DEV_RUN.txt | 531e6a13a8208a5bedc68521e9f1c5f0f18984256ad3efb904458e06de9687ae
C13 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.json | 9034d5637fb7ae53d6afc63ab88db27bba551b6df0b42f90ff4269009ff8dffb
C14 | sha | T5\cl1218_autobot_dev_scene_groups\run.txt | 7364c880b13d50e222cbf39a9841be5082e3e4a9be8eae6fbf08c6226c791b66
C15 | sha | T5\cl1208_multiobj_heldout_prelaunch\GATE_SIGN_CL1208_HELDOUT_MULTI_DRAFT.md | 1c09eee93da29f6ffdb4065e6be8971d9cdb009e8f2f0ba3fb7b2910ba7d4f27
C16 | sha | T5\cl1216_wf_issuer_metadata\OWNER_SCOPES_1216_1218.txt | 167934cfa5516c8a5a842b1d748afb0460b8bd2563e73f8998346eec72bed927
C17 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C18 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_stats.py | fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1
C19 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\DELIVERY_CL1178_MULTIOBJ_WOMD_FORMAL_RUN.md | 43266ac6611c17c1b4ca6de12a27fdc54f1ee0e8b94a1fdd1f43dd00aee619c8
C20 | sha | T5\cl1213_autobot_complexity_dev_plan\REVISED_CL1213_AUTOBOT_COMPLEXITY_STEP3_r3.md | 29a25b304dbb56cc8773477ef49fae35cf2c2fc44a823d44a8cdd44dd7993ba5
C21 | sha | T5\cl1218_autobot_dev_scene_groups\inputs.sh | 7a73f5f258e7443a6d7c9457ef2985409e4197fc185b85a637d4dc7303bf5a99
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
