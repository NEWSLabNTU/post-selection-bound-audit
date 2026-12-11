# Wayformer nuPlan 正式拟合前绑定清单
Tier 1 - 绑定写错会让实际运行用错特征、日折、打分或变体；在任何拟合前重新核对原件可恢复。
Action: none

**仅供审核，不是放行。** 241 GPU1 排在 MTR WOMD 08 完训、AutoBot WOMD 多对象前向完成并释放之后。未启动拟合、未启用真实标签开关、未列读确认集或留出。原登记的 31 槽、列定义、五折、训练与阈值网格不变。[C01][C02]

## 1. 共用 31 槽特征与日折
- 241 CPU 实际构建 #6785 正常退出，包内七项摘要全通过。评估窗 2915，40 日、146 段录制；可替换窗 1915，替换特征矩阵 2484681×111、删除矩阵 59365×43；三颗共用。日折逐日集合与冻结表一致，机械核对通过。以下材料均在 `/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/`，MANIFEST 绑定整张特征表的各输出文件。[C20]
  - `features/MANIFEST.json`: `47ec83ae4e6a…`。 [C24]
  - `features/columns_v1_0.csv`: `576ee53028d1…`。 [C25]
  - `features/CHECKS.json`: `f88250b3512a…`。 [C26]
  - `folds.csv`: `7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf`[C03]。
- 来源：241 `/home/thsxw/cl788/full01_20261130_s05/full/cache/INDEX.json`，SHA-256 `7f5ba0c4f391…`；使用同一历史缓存，未读新真值。独立核对冻结日折表 SHA-256 `7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf`。[C01][C03][C04] [C27]

## 2. 三颗开发打分表
下表是各正式 `RECEIPT.json`（passed）所绑定的文件摘要；回执副本已逐份重算，保持 CL1001 已选主副本；本次没有打开打分数据行或另重算已承诺的评分。[C05][C06][C07][C08]

| 种子 | 主打分目录（241，位于 /home/thsxw/ 下） | ACTIONS.jsonl SHA-256 | WINDOWS.jsonl SHA-256 | RECEIPT.json SHA-256 |
|---|---|---|---|---|
| 20261006 | cl812_s06_production_01/real_score_06_01/primary/formal | `f6e08c354033…` | `9e9b73282f8d…` | `309dacb555fa5d74afb9ff09e86c362918c0d7b4ca81cf13f068d23f7c5ff4e2` [C05][C28][C29] |
| 20261007 | cl812_s07_rehearsal_01/real_score_07_01/primary/formal | `78f6377c23aa…` | `8d7296b7afe5…` | `f62f6ff59cef807e14943bc51287167e5019fdb047279e931be4e6fec0eb7b01` [C06][C30][C31] |
| 20261008 | cl812_s08_rehearsal_01/real_score_08_01/primary/formal | `1af0016abaf3…` | `bb08d95a68a8…` | `f18243b17c397b533c89ce79c17881eedf13837c5d3eae98a2f3c17d5f19aafc` [C07][C32][C33] |

CL1001 锁定 `delta_wf_mm_repr`，拟合按完整值 2.4881979157507845 mm 传给自己的入口，不用其他模型的 Δ 或显示值。[C09]

## 3. 入口与适配
候选源路径均在 `T5/wayformer_posttraining_ports/policy31/`；按预定同一 v1.2 入口做 own、V-add、V-loso，v1.1 单窗回执不是 v1.2 正式对照。[C10][C11][C12]

| 装配环节 | 文件 | SHA-256 |
|---|---|---|
| 无标签特征 | features_v1.py | `c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3` [C13] |
| 原生评分转接 | native_scores.py | `cbdd4d151618be45b154bc15ed6e935479939efc77869f7facab9262cfa3d384` [C14] |
| 三颗逐片转换 | convert.py | `031c4bd5cc435553be85546567f43679e14f4a9260bd789d2df0196ee20544ce` [C15] |
| 三片组装 | assemble.py | `abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1` [C16] |
| 正式候选（own/additive/loso_mean） | variants_v12/run_pipeline.py | `0a22d61979538dc3713236ea0f8855263175b27c1f5263e1ebfc824712c66186` [C17] |
| CL224 移植差异 | variants_v12/DIFF_CL224_V12_TO_WAYFORMER31.patch | `99cce92c2069168121f756db2caaf54c4aa87e1bb49f0b6d62ce034d125e5446` [C18] |
| CL224 源/产物清单 | variants_v12/SOURCE_MANIFEST_V12_VARIANTS.json | `be1ea6150deda22d4640849f8239d03e04f07ee9a537a9e01512ce4eefd73ddd` [C19] |

V-add 只把训练目标换成窗内加性投影；L=1 原样。V-loso 只在训练取另两颗对应动作原增益的均值。两支的选择、阈值和评估都用目标种子原始增益；两支只跑 G_direct，分别写诊断输出，各自的三份动作和三份选择必须与 own 的六个相应文件逐字节一致。保持同一开训环境、折表、数值 Δ 和登记参数。差异只涉及 31 槽常量、相关行定位和公共读表/报告接线；合成目标变换已核，未跑上述三个正式模式。[C10][C11][C12]

共同统计附属输入按原登记 `--matched` 和 `--stat-inference` 绑定至 CL224 的同名文件；原始打分接入使用现有 `score_store.py` 对回执及两张表核摘要。精确文件以末尾 C21–C23 为准；实际计算前还须就最终部署字节核对完整依赖。[C21][C22][C23]

## 4. 审核边界
本清单绑定原输入和候选入口；后续实跑仍需确切批准实际派发及设备，并绑定真实开发三片的 as-built 输出与解锁回执，在各自批准范围内取得。此次不打开打分值；没有真实三片数组、HEADER 或解锁摘要，不能拿原 CL231 或合成摘要填上。实际 fit 还要核对相同运行环境、报告/统计模块和独立输出目录。本件不申请放行，也不推断已分配卡时。[C02][C10][C12]

```claims
C01 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C02 | sha | cl704_wayformer_line_roadmap/NOTE_WAYFORMER_NUPLAN_POLICY_PLACEMENT_20261211.md | 0a082ccee31b4bdb1039d3c109ed9152744ebb280fb9a9ab08a524ffd20ac17c
C03 | sha | cl162_policy_pipeline_code/code/inputs/folds.csv | 7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf
C04 | sha | wayformer_posttraining_ports/policy31/bindings_20261211/prepare_wf31_features_241.sh | 9fb75f09e086da3fe5bbcdb93bb30c12b18135bd29a0a20b225a24a8d62307b4
C05 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/real_score_06_01/primary/formal/RECEIPT.json | 309dacb555fa5d74afb9ff09e86c362918c0d7b4ca81cf13f068d23f7c5ff4e2
C06 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/real_score_s07_01/collected/primary/formal/RECEIPT.json | f62f6ff59cef807e14943bc51287167e5019fdb047279e931be4e6fec0eb7b01
C07 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/real_score_s08_01/collected/primary/formal/RECEIPT.json | f18243b17c397b533c89ce79c17881eedf13837c5d3eae98a2f3c17d5f19aafc
C08 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01_prep/REAL_CONFIG.json | bdb955028810c61f8570f3569dacc2ad373dd19650587a2bdca934bd4d2bed12
C09 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/DELTA_WF.json | de864fdda84cf37d0a26027d393a39b78ed9cd83cd56395117c4e17c273a751e
C10 | sha | wayformer_posttraining_ports/policy31/SMOKE_RESULT.json | db5504271ff652abf859847ccfc7f9474f4747a1503a3f27ef32cf470fd1700f
C11 | sha | wayformer_posttraining_ports/policy31/variants_v12/PREFIT_V12_VARIANTS_20261211.md | 8724c6a3a498ee733e5b1d7bfaa9b3f414d803f190a604ebea5354b7b6098463
C12 | sha | cl224_policy_label_variants/FREEZE_RECORD_v1_2.md | 3d809ffc4090c783d286313cb9997bf626821af1ddd820c1936dc73ce95c0577
C13 | sha | wayformer_posttraining_ports/policy31/features_v1.py | c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3
C14 | sha | wayformer_posttraining_ports/policy31/native_scores.py | cbdd4d151618be45b154bc15ed6e935479939efc77869f7facab9262cfa3d384
C15 | sha | wayformer_posttraining_ports/policy31/convert.py | 031c4bd5cc435553be85546567f43679e14f4a9260bd789d2df0196ee20544ce
C16 | sha | wayformer_posttraining_ports/policy31/assemble.py | abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1
C17 | sha | wayformer_posttraining_ports/policy31/variants_v12/run_pipeline.py | 0a22d61979538dc3713236ea0f8855263175b27c1f5263e1ebfc824712c66186
C18 | sha | wayformer_posttraining_ports/policy31/variants_v12/DIFF_CL224_V12_TO_WAYFORMER31.patch | 99cce92c2069168121f756db2caaf54c4aa87e1bb49f0b6d62ce034d125e5446
C19 | sha | wayformer_posttraining_ports/policy31/variants_v12/SOURCE_MANIFEST_V12_VARIANTS.json | be1ea6150deda22d4640849f8239d03e04f07ee9a537a9e01512ce4eefd73ddd
C20 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6785_10.4.42.241/stdout.txt | 1069a40df0535c4d42e550ce69d6e4986d3959f957115214c27b94bf2d594494
C21 | sha | cl224_policy_label_variants/v1_2/code/inputs/development_v2_matched_recordings.csv | fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d
C22 | sha | cl224_policy_label_variants/v1_2/code/inputs/stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C23 | sha | wayformer_posttraining_ports/score_store.py | 0ca450462d6d7acf1e9bfa4cd26b067de2e483b700399f82184da3b7e8bcec85
C24 | line | cl131_post_seed2_tools/phase_b/ssh_log/6785_10.4.42.241/stdout.txt | 19 | contains "47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267"
C25 | line | cl131_post_seed2_tools/phase_b/ssh_log/6785_10.4.42.241/stdout.txt | 20 | contains "576ee53028d1a1a3017c202c1ca44e116a8c8f54e73cf875e807dbc65f3e658a"
C26 | line | cl131_post_seed2_tools/phase_b/ssh_log/6785_10.4.42.241/stdout.txt | 21 | contains "f88250b3512aa911f767d70fbce57ccf8a986a085be1d4038aa4632779b152ee"
C27 | line | wayformer_posttraining_ports/policy31/bindings_20261211/prepare_wf31_features_241.sh | 5 | contains "7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d"
C28 | line | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/real_score_06_01/primary/formal/RECEIPT.json | 1 | contains "f6e08c3540334ff473ca49c74188acfa69692ebef411137ba7dd3bd11857eda9"
C29 | line | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/real_score_06_01/primary/formal/RECEIPT.json | 1 | contains "9e9b73282f8d31b3785b9415e04252aa182645ea8933fe3408b254fb65a05fc8"
C30 | line | cl1001_wayformer_s07_s08_f3_scoring_prep/records/real_score_s07_01/collected/primary/formal/RECEIPT.json | 1 | contains "78f6377c23aa85447ee2b599a6e64d3e88639df317ff8d6f25ad872a5b966adc"
C31 | line | cl1001_wayformer_s07_s08_f3_scoring_prep/records/real_score_s07_01/collected/primary/formal/RECEIPT.json | 1 | contains "8d7296b7afe5deb31a45568f519ae45ff071968e444debd62a8101f28e7e43ec"
C32 | line | cl1001_wayformer_s07_s08_f3_scoring_prep/records/real_score_s08_01/collected/primary/formal/RECEIPT.json | 1 | contains "1af0016abaf36a52b3f604d722fca2c651449aab66b4c255b28eadc4d22fd9ca"
C33 | line | cl1001_wayformer_s07_s08_f3_scoring_prep/records/real_score_s08_01/collected/primary/formal/RECEIPT.json | 1 | contains "bb08d95a68a8e06fc0a01e32d563a67b06b1d98e0531912af5bfad0f1b37d3fa"
```
