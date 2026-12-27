# CL1209｜AutoBot 场景复杂度与单次换对象、一次前向修正的差异 [N01]
Tier 1 - Inventory only. Incorrect field identification would invalidate a later comparison. Rebind before any analysis.
Action: none

科研（9） · 2026-12-14 21:08 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]
范围仅为施教授问题的第 1、2 步 [N01]。已核指代码、配置、清单和交付记录能证明的结构。没有读取标签、逐窗或逐场景分数、分组结果数值、受保护清单或缓存。未做分组、试算、开闸或登记。服务器文件是否至今完好仍待获准后核验 [C10][C11][N01]。

## 哪些配对量已经具备

已核。主问题按单次 S(F0) 相对 N6(F0) 定义。差值为 S 相对同一基线的总收益减 N6 总收益，等于 N6 的 ADE 减 S 的 ADE，单位毫米。正值利于换对象，负值利于一次前向修正。保留未出手窗口，单独报告可换入性。不能把多对象 S_k、事后最佳对象、C-med 或 C-eval 代入主问题 [C01][C02][C06][C07][C10][C20][C21][N01]。

| 集合 | 文件及字段 | 能否直接配对 |
|---|---|---|
| nuPlan 开发集 | T5 下 cl259_direction_prior_selection_controls/results/real/out/PER_WINDOW_s{seed}.csv。取 window_id、total&#124;S&#124;F0、total&#124;N6&#124;F0。另有 act&#124;S&#124;F0。种子分别 20261006、20261007、20261008。CL259 写出见 cl259_run.py 531–540、648–656，CL1005 读取见 263 行 [C01][C02][C03] | 已核三份本地文件存在，按同种子同窗相减。CL1005 同名表的 total&#124;S_2、total&#124;S_3、total&#124;S_5 另属多对象 [C01][C02][C03] |
| WOMD | 241 的 /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/{seed}/ARM_GAINS.csv。取 scenario_id、fold、replaceable、S_F0_total_mm、N6_F0_total_mm。另有两臂 increment_mm 列。FINAL_IDS.json 决定顺序。arms.py 116–133、readings.py 177、wmo_label.py 59–75 [C06][C07][C09][C10] | 已核正式写出和后续正式入口按序消费，主比较 W2。可直接配对，无需再次打开 WOMD 真值。CL1178 的 /home/thsxw/cl131/cl1005_multiobj/womd/formal/root/SCENE_TOTALS_MAIN.csv 只另给 scenario_id、S_{k}_total_mm_{seed} [C09][C10][C11][C12][C23] |
| nuPlan 留出集既有 | T5 下 cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/ 的 contrasts_theta.json.indexed、speed.json、difficulty.json。join_entry.py 323–331、458–483，join_registered.py 56–63、345–404、422–445 [C16][C17][C26] | 已核上述出口为汇总，未找到可重分组的逐窗配对存档。speed 的 bands → 速度档 → 各系统或 average → S - N6。difficulty 的 P_diff → 系统 → cells 或 margins → 格子 → S - N6。没有据此推断方向 [C16][C17][C25][C26][N01] |
| nuPlan 留出集待签 | 现有多对象入口 ho_label.py 129–140、296–317 将各臂逐窗 ADE 写入 241 私有 formal/root/WINDOW_ERRORS_MAIN.npz，S_{seed}、N6_{seed}、S_{k}_{seed}，数组不带键，按 pop.keys 原序。MAIN_SEAL.json 绑定。仅是代码结构 [C19][C20][C21] | 尚未运行。将来在同一次获批访问内按预先固定的分组，用内存 N6 减 S，按原键序与分析单位聚合。组表改动后必须重新审入口和签字单。无需为此开全部动作误差开关 [C20][C21][C22][C24][N01] |

## 可选解释量与来源

| 变量和建议定义 | 已核来源 | 边界或推断 |
|---|---|---|
| 对象总数 N、换入池规模 L、能否换入 | 开发集 /home/thsxw/cl131/policy_pipeline_v1_0/features/eval_windows.csv 的 window_id、N_w、L_w、replaceable、vehicle_day、recording_id。WOMD /mnt/evo/thsxw/cl436_a_dev35_02/inputs/census/stage0/windows.jsonl 的 context_occupancy、L、context、outside。留出 v0_L.npz 的 keys、L 与 common.npz 键序绑定 [C03][C04][C08][C13][C16][C19] | 推断。L 兼具选择机会含义，不能替代车辆密度。L 为零时无法换入，须区分机会变化与同等机会下方法相对收益 [N01] |
| 自车锚点速度 | 开发集同表 ego_speed_t0_mps。WOMD /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv 的 scenario_id、v0、L_w。留出 v0_L.npz 的 v0_mps。旧速度档边界 0.5 和 5 m/s [C04][C08][C14][C16][C19][C25][C28] | 推断。适合作控制量，速度大小本身不能代表场景复杂程度 [N01] |
| 周边有效车辆数、近车数和最近距离 | 开发集 formal_s20261007/cache_v2 的 WINDOWS.jsonl 定位历史分片。s0_obj_trajs、cand_obj_trajs 与各自 _mask，锚点帧 20，有效行第 6 列车辆、第 0–1 列平面位置，剔除 ego、去重。WOMD 同一 stage0 的 context 和 outside 用 object_type、current_valid、current_distance。留出缓存 WINDOWS.jsonl 及 slot_ids、cand_ids 和历史张量由子进程使用 [C03][C04][C05][C13][C29] | 推断。优先考虑固定邻域内车辆数，距离半径先在开发集固定。留出类型编码和覆盖范围须在允许的流程内核齐。不能只数模型已经选中的对象 [N01] |
| 交互密度 | 同上历史张量，按最近有效时刻位置与速度估计相对闭合速度或短时直线外推最近距离。WOMD 用 cache/WINDOWS.jsonl 的 npz_file 定位，需核定统一速度来源和时间步 [C04][C05][C08][C15][C29] | 推断。只用历史，禁止拿真实未来的靠近程度、最小误差或出手收益定义交互 [N01] |
| 路口 | 历史缓存地图 w_map_polylines 与 w_map_polylines_mask 可定位地图几何。未核到跨集合可比的路口标志 [C29][N01] | 推断。现阶段不纳入主候选，不用转向或车速代替路口 [N01] |
| 预测模态分散度 | 每种子原始动作账本，开发集 formal_s{seed}/ledger，WOMD formal_v1/phase_b_r3/ledger_{seed}，留出由 cfg.ledgers 绑定。以 a_type 确定 S0，取 traj、probs，在共同前 30 帧计算模态间预测位置的概率加权离散度 [C03][C08][C14][C15][C18][C27] | 推断。由输入经模型得到，只作为预测侧辅助量，和纯场景变量分开。不看真实误差，不用事后最优模态 [N01] |

已核的重复分析风险。旧 difficulty 把 P_diff 五分位与 L 的 1–26、27–52、53 以上交叉，只覆盖可替换窗。另一个 actual_J 分支依赖误差，排除。既有 P_diff 的拟合来源不能直接视为纯输入。旧速度档与 L 档仅供识别已有覆盖，未定为新增分析分组 [C17][C25][N01]。

后续为结果产生后提出的探索性补充分析。先在开发集设计和锁定，再将组定义及聚合程序绑定到留出一次读取。不得把已有结果之后提出的问题描述为原始验证假设。WOMD 只需已存的场景总收益与无标签输入。当前停在文件结构清点 [C22][C24][N01]。

```claims
C01 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_run.py | f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291
C02 | sha | T5\cl1005_multi_object_autobot_dev\code\cl1005_run.py | c986f6b56516047e960abb3b079ffd61010df0a91d00599d8bd40113d85f6b28
C03 | sha | T5\cl1005_multi_object_autobot_dev\code\config_real.json | 54eca2883270d60e3b919d96b026219fd2dbcd5b6d62a81eb5b2b0fc8ed12cd3
C04 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C05 | sha | T5\cl156_policy_stage_registration\REPORT_CL156.md | 771d7d1c535dd9fa5541b7853a4358a3619a1e57f1aa157173c1b8268af5573e
C06 | sha | T5\cl436_womd_reader_implementation\code\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
C07 | sha | T5\cl436_womd_reader_implementation\code\womdr\readings.py | b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd
C08 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\issued_20261206\config.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C09 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_build_config.py | 157270b1ba034faadc2a855ff150e60b07b47cfd7f210d11b7ccf716d98ff841
C10 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 60711482a0bf1425452b24aecbd4159a756d823b0278e89eb07cd4159e51107a
C11 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\FILES.txt | d18fa8d97d151659b3eccdd8c0aa8567c73ab4ff28b4887849f3c86388b83abd
C12 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\RUN.json | ae192adb2a9ec412051d9aac07a43d73b1a953b14e869e738ca8ddcf06ee45a3
C13 | sha | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a
C14 | sha | T5\cl436_womd_reader_implementation\code\womdr\item12.py | 56e932bf1e9819927932d522b62db07b00cafbddd052cfad710c9951934cdc21
C15 | sha | T5\cl436_womd_reader_implementation\code\womdr\inputs.py | 9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_entry.py | a7ada609a47539c7a81753bad55889052fc9669e280a27dad9a9e3542e33fbf3
C17 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C18 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_labels.py | 421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425
C19 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_common.py | f3d6c0d5fa915f66c881dd671d3697b759a699796f79b26f08870afe7603408b
C20 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_label.py | 73aee7e4b1a421a1a21fbfb54881e3a3ad3f57a2bce8e80c823e5ad7fbbebeb1
C21 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_core.py | cb7279aa0fae83d1271e92048dd74911dfe4994f01df1cfb88d89e20268b5cb0
C22 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\DISPATCH_CL1183_MULTIOBJ_HELDOUT_LABEL_FREE_PREP.md | 697fc48ce8a478c0bc860790f77d0abc9b285650ad746f1ce9129200b01b0374
C23 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\EXIT | ea320390106466de7c33ddac8d4f26a45c8983820546a55933189a90898782d2
C24 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C25 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_stats.py | fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1
C26 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H_02.txt | db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5
C27 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C28 | sha | T5\cl436_womd_reader_implementation\code\womdr\preflight.py | 91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f
C29 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_child.py | 3d58f6b58b725033baa2989f91cf5f6970fd6a254660a521fb5655407299025e
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
