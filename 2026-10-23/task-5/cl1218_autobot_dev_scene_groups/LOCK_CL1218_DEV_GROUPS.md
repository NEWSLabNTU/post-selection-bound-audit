# CL1218 | 施教授问题 · 开发分组预设与数值锁定 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-14 22:14 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

本页是事后提出的探索性分析。已有总体结果。分组和判断在按档读取既有开发分数前写定，不变更任何正式登记。仅作开发探索，WOMD 未接两臂分数，留出未读取 [C01][C02][C15][N01]。

## 已核输入与固定切点

预先规定 30 米、按窗等权经验逆分布、等值归低侧。241 第 9008 次回执含开发输入映射和 WOMD 结构核对。开发 2915 窗按第 972、1944 个 K 取到 4 与 9。即低档 0–4、中档 5–9、高档 ≥10，依次 1100、910、905 窗。三集共用，另两集不重新取分位。K 取锚点帧 20，在自车平面坐标中心 30 米内含边界，当前有效的非自车车辆数，合并槽位与候选，排除填充和 ego，重复 ID 或对象不全即拒绝。描述输入可见邻车，不代表实际道路流量 [C01][C02][C04][C05][C10][C11][C12][C13][C14][C15]。

WOMD 已核正式配置的输入摘要。5867 条 Stage A 记录的 context 和 outside 合并后覆盖 N，逐场景 ID 唯一且不含 sdc，current_valid 与距离缺失规则相符，类型含 VEHICLE。写出端使用同一帧、自车原点与平面距离。因而同一阈值和数车规则可算。仅核输入结构，不据此宣称传感覆盖相同。将来须与最终名单相交 [C03][C06][C07][C08][C09][C12][C13]。

## 比较量和方向

锁定 F0 总误差差 E=error(S)−error(N6)，毫米，负值支持换对象。原 CL259 的 total 是相对共同基线的总收益，K6 主表 G=total(S)−total(N6)，正值支持换对象。因此 E=−G，直接把两列相减当作误差会反号。两列和带同时给，G 带为 E 两端倒序取负。原主表 K6 用全部开发窗逐种子和均值重放点、带、重抽索引，容差按 CL894 的 1e−9 mm。禁止另换比较臂或指标 [C01][C16][C17][C18][C19][C20][C21][C22][C23]。

## 抽样和解释

按 window_id 一对一，三颗同窗，加入全部无机会和不出手窗。每档依次录制内窗等权、车辆日内录制等权、车辆日等权，三颗等权。每档至少 30 窗且 5 日。各档分别重建权重，另以全体权重分解贡献对回主结果。按原权重报可换入占比 p，L>0 条件均值及 L、速度构成。若 L=0 有非零差就停止核因。不得用机会率代替复杂度 [C02][C13][C19][C20][C23][N01]。

第一列带逐档沿用主程序，五城市层内按车辆日整块重抽，段内保留全窗，PCG64 种子 20261021、10000 次，绝对学生化统计量的 98.75% 分位。另报二级重抽带，按原城层内重抽车辆日，抽中日内再有放回抽原数量的完整录制段，全窗保留，种子与档共用抽签，缺档的日、段按该次实际支持集重新归一。使用同种子和次数、等尾 98.75% 线性分位，属补充描述带。绝不按窗重抽。任一无支持抽次使相应带不可估，不重抽补足。主方法本身只重抽日，另列二级带避免误标 [C01][C02][C20][C21][C22][C23][N01]。

主对比取各档支持集的高减低，差的带用上述同步二级抽签。另列共同车辆日内配对高减低及主程序日带。以 E 下降为换对象相对优势增强，要求三档均可估、点值依次不增、差带上界小于零且三颗高减低同负。反向用镜像规则。方向反转另须低高档主日带在零两侧且各不含零。其余仅作描述。不作因果或多重比较保证 [C01][C02][C13][C22][N01]。

```claims
C01 | sha | T5\cl1216_wf_issuer_metadata\OWNER_SCOPES_1216_1218.txt | 167934cfa5516c8a5a842b1d748afb0460b8bd2563e73f8998346eec72bed927
C02 | sha | T5\cl1213_autobot_complexity_dev_plan\REVISED_CL1213_AUTOBOT_COMPLEXITY_STEP3_r3.md | 29a25b304dbb56cc8773477ef49fae35cf2c2fc44a823d44a8cdd44dd7993ba5
C03 | sha | T5\cl1209_autobot_complexity_inventory\INVENTORY_CL1209_AUTOBOT_COMPLEXITY_r2.md | 70f3b9b27bf81648b4ad49cc8d1e262e42b9431006372c84f83bbd38dfc23836
C04 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C05 | sha | T5\cl156_policy_stage_registration\REPORT_CL156.md | 771d7d1c535dd9fa5541b7853a4358a3619a1e57f1aa157173c1b8268af5573e
C06 | sha | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a
C07 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C08 | sha | T5\cl436_womd_reader_implementation\code\womdr\census.py | aaa31d297b64d1b306852f1ee4e8e5d8da7f06b5f561acc4759e66ccf75384e7
C09 | sha | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C10 | sha | T5\cl131_post_seed2_tools\tools\cl131\cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C11 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C12 | sha | T5\cl1218_autobot_dev_scene_groups\inputs.sh | 7a73f5f258e7443a6d7c9457ef2985409e4197fc185b85a637d4dc7303bf5a99
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9008_10.4.42.241\stdout.txt | 81df57e03ddbc089b5c5a7cb581357d8a32fbe5034a39dabe7827d350b2a1852
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9008_10.4.42.241\meta.json | 54270d2572000a9b83a0df35369b3146444c0a45c2eb7d353bda0a1b3abd1b2a
C15 | sha | T5\cl1218_autobot_dev_scene_groups\PRE_CL1218_INPUT_r2.md | 011c0fed1e318a15984ecf73384c07dafb024e0537db29a7ec90baa0e998af54
C16 | sha | T5\cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md | bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254
C17 | sha | T5\cl259_direction_prior_selection_controls\code\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C18 | sha | T5\cl259_direction_prior_selection_controls\code\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C19 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_run.py | f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291
C20 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60
C21 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\report.py | 96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa
C22 | sha | T5\cl224_policy_label_variants\v1_2\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
C23 | sha | T5\cl894_preread_resolution_check\exec\preread_resolution.py | 55805c2e72b11ce01a4cd48d49d7e6536678b6dd542b378eda09fbe77eb11e5d
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
