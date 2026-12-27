# CL1025：D2-A 替身演练停报与 D2-B 输入草单 [C01]

Tier 1 - 只动本任务替身；正式拟合不受影响。[N01]
Action: none

## 第 0 步和边界

派发摘要与相邻回执吻合，回执末行 PASS。Wayformer 已绑定的报告在写盘前剔除下划线字段，其中包括内部 `_days`，不能拿 P7 的点值倒推出日级分解。训练录制是否与 m0 逐项相同，尚未证明；本机 CPU 完成合成特征构造，不等于整条链已经跑通。[C01][C02][C03][C04][C05][C07][N01]

## 验收计划与停点

- 计划 r3 已在第二次演练前过闸；D-1 到 D-6 的标准没变。第一次因替身解包漏掉归档根层 `score_store.py`，在生成输入前停止；一次工程修复只补同包文件并另建合成根。第二次 31 槽合成特征通过机械核对，随后替身标签的生成器从 `cl1012_r1` 相对导入并不存在的同层 `features_v1`，没有生成替身标签，也没进入 D2 数值验收。[C06][C07][C08][C09][C10]
- 按纪律 v4 停在第二次演练失败处，不自行再试。下一次建议只把**替身生成**指向同包顶层已存在的 `policy31.labels.make_synthetic`，保持演练的读取路径为 `labels_r4`；两份代码声明同样的格式、替身标记和数组名字。不要改运行包、拟合入口、Delta、容差或 D2 聚合。[C10][C11][C14][N01]
- 暴露普查 E-1 至 E-3、盲终拟合和常数命中清单未完成。Wayformer 原生 F0 的计划在第 309 行，六概率按存储序，不能使用 MTR 的模态筛选。没有启动 241 作业或触碰拟合、标签、留出、正式分数、正式访问日志。[C12][N01]

## D2-B 输入草单（无访问、无执行权限）

- Wayformer Delta 锁：`T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\delta_wf_lock_real_01\DELTA_WF.json`，`de864fdda84cf37d0a26027d393a39b78ed9cd83cd56395117c4e17c273a751e`。[C13]
- 配置绑定的无标签特征清单为 `/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/MANIFEST.json`，`47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267`；折表同前缀 `folds.csv`，`7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf`。上述是绑定值，未在 241 另行回读。[C15]
- own 根预期为 `/home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base`。待拟合退出回执确认 returncode 为 0 后，按 CL1025 列 `actions/{P_del,G_direct}_s{20261006,20261007,20261008}.csv`、对应 `selection/*.json` 和 `report_P7.json` 的路径、大小、摘要。制作者分别是 `run_pipeline_r4.py:160,167–168,257`；现在不列内容，不填未取得的摘要。[C01][C05][C15][C16]
- 预留：`bound_launch_r4.py:105` 定了访问快照定位和摘要核对的接口；B 段需另写本次用途的预留，不沿用 CL1019。[C17][N01]
- 授权：`bound_launch_r4.py:92–102` 约束批准、阶段和配置身份；B 段的设计页、走查、证据和负责人签字由统筹另发。[C01][C17][N01]
- 解锁：`labels_r4.py:71,112–122` 在标签读取边界认实际表头与解锁；B 段须绑定新授权，不能把本演练的入口用于真值。[C11][N01]

## 前提、原始记录与未读

前提为派发及回执、CL966 底本、CL1019 所绑定的 Wayformer 适配代码及配置、D2 两次原始记录和验收计划。范围记录：命令只在本机读取派发点名的目录和单文件，写入 CL1025 指定目录，运行 commit_gate 和本机合成 CPU 脚本；无 SSH、删除、生产修改、GPU 作业或真值读取。旧验收计划及拒绝回执保留：首次 gate 的本机 T5 根环境变量未设置，补用已登记的变量并修正标题、表头的标签；未改标准。替身导入诊断 `records/D2_A01_DIAGNOSTIC.txt` 保留。未读正式 fits 内容、生产标签头或数组、正式打分值及留出清单。[C01][C06][C07][C08][C09][N01]

```claims
C01 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C02 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\CLAIMS_DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.txt | 7e1c854ec91ca5f9f80ae447a56ca010340b0e902a238f424394c3c8218dc23e
C03 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\report_r4.py | 418 | contains "Drop internal"
C04 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | 43 | contains "RP.strip_private"
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | 257 | contains "report_P7.json"
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\ACCEPTANCE_D2_A_r3.md | e16c43a85d716056e314453b96247074cfdffa5ef231e06b9646eb9010919f46
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A02_OUTPUT.txt | e5eb9efa04a94302f0334af541555201412a2f263bb834aee32c6f477dd9301b
C08 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CLAIMS_ACCEPTANCE_D2_A_r3.txt | regex ^RESULT: PASS$ | exactly 1
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\D2_A01_OUTPUT.txt | 9 | contains "No module named"
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | 192 | contains "from .features_v1 import"
C12 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 309 | contains "F0=36"
C13 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\delta_wf_lock_real_01\DELTA_WF.json | de864fdda84cf37d0a26027d393a39b78ed9cd83cd56395117c4e17c273a751e
C14 | line | T5\wayformer_posttraining_ports\policy31\labels.py | 185 | contains "from .features_v1 import"
C15 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json | d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0
C16 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | 168 | contains "oof_actions_sha256"
C17 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 105 | contains "require_reservation"
N01 | nocode | Scope, state, limits, proposal and evidence not claimed as scientific acceptance.
```

