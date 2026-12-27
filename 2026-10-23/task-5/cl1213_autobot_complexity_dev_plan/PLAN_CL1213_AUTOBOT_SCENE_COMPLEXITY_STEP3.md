# CL1213｜施教授问题第 3 步　开发集分组方案，征求复审 [C01][C02]
Tier 1 - A misleading subgroup definition could create a spurious trend. Review before any analysis or amendment.
Action: none

科研（9） · 2026-12-14 21:41 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**拟议，尚未执行或登记。** 这是已有总体结果之后提出的探索性补充。目标是检验“周围车辆越多，单次换对象相对一次前向修正的优势是否增大”，并区分优势增加与两者胜负互换。不得把事后问题改称原始验证假设。开发集先做，锁定后再看 WOMD 和 nuPlan 留出。当前没有读取分数、样本、标签、缓存或新增访问 [C01][C02][C13][C16][N01]。

## 1　分组和配对

已核。开发集 CL259 的每颗 PER_WINDOW_s{seed}.csv 有 window_id 及两臂总收益。对同窗同种子 20261006、07、08，D = total|S|F0 − total|N6|F0 = ADE(N6) − ADE(S)，单位毫米。正值支持换对象。保留不出手、无可换入对象的窗口。禁止改用多对象、最优对象或只留换入成功窗。WOMD 对应用 scenario_id 和 S_F0_total_mm、N6_F0_total_mm [C02][C03][C04][N01]。

拟定主轴。只用锚点时刻、距自车中心不超过 30 米的有效非自车车辆数 K。30 米是局部交通范围的工程提议，无数据优化。开发端依照 WINDOWS.jsonl 与历史输入，合并 s0_obj_trajs、cand_obj_trajs 及各自掩码，第 20 帧位置之差取平面距离，按车辆标志筛选，按稳定对象 ID 去重。只数已选槽位会低估密集场景。先核候选池是否完整覆盖该邻域，有截断则称“输入可见车辆数”，不能外推为道路车流。类型、单位、覆盖或身份不能核实时暂停该跨集比较，不拿未来、真实误差或候选池长度 L 代替 [C02][C05][C06][C07][C15][N01]。

拟定三档。先封存开发全集的键与输入量，按窗等权、每窗一次取 K 的经验逆分布 1/3 与 2/3 分位，即升序第 ceil(n/3)、ceil(2n/3) 个值。低档 K≤q1，中档 q1<K≤q2，高档 K>q2。同值同档。切点重合则退到一个切点的低高两档，取消中档趋势判断。若极端档为空或支持不足，只报覆盖，不试别的半径或切点。切点一经锁定，在另两集使用同一数值，不另取分位 [C01][C02][N01]。

拟定流程。先按输入做支持度表、核对三颗键集合一致并锁定映射摘要，再申请在开发集用现有配对分数。按键一对一合并，不按行序。重复键、缺臂、种子不齐、必需量非有限不静默删窗，受影响读数记不可估并核因。车辆覆盖未知不归入低档。先报每档窗、录制、车辆日数、可换入比例及速度构成 [C02][C03][C14][N01]。

## 2　点值、带与判断

拟定。每颗按档内窗到录制、录制到车辆日、车辆日到总体逐层等权，三颗等权并列各颗方向。沿用至少 30 窗且 5 个车辆日才展示的口径，不足只报计数。三颗共用窗口和日，不能将种子当成三倍样本。主对比 Δ = 高档均值 − 低档均值，保留各自支持集，另并列共同车辆日上的配对差，注明覆盖 [C03][C04][C14][N01]。

拟定带。以车辆日为整簇，抽回与原集合等量的日，重复 10000 次，固定分析用 PCG64 种子 20261214。每次三颗、各组和两臂共用日权重，重算点值和 Δ，报 2.5% 与 97.5% 分位数的描述性区间。任一抽样项无支持则该项带记不可估，列无支持次数，不悄悄补抽。车辆或日期重叠会削弱独立性，不能宣称校准的显著性。若旧登记要求对应的联合日带，复审时优先复用原算法，冻结前写定，禁止看结果换算法 [C09][C14][N01]。

拟定读法。三档均可估、各档点值依次不降、Δ 带下界大于零且三颗 Δ 同正，称“开发集有上升迹象”。镜像规则描述下降。只有低档带全负且高档带全正才另称“观察到方向反转”，同时报各颗值。其余逐项描述，不把区间含零写成无关系。趋势依据用差的带，不靠两组带是否相交。只有两档时最多描述高低差。未对多重比较校正，不作因果表述 [C01][C02][N01]。

区分解释。低密度时可能根本没有换入机会。预列 L>0 子集、既有 L 档 1–26、27–52、≥53 和速度档 <0.5、0.5 至不足 5、≥5 m/s 的构成，分开看，不穷举交叉。若限制可换入后优势消失，报告机会结构的可能作用。若同日配对变化大，提示日期构成差异。路口定义未核、模态分散度属于模型输出，均不纳入本次主轴 [C02][C09][C14][N01]。

## 3　后续边界

拟定。先锁开发方案和版本，再通过负责人审批。在开发探索过后连同所有更动、输入量、切点、单位、重采样和解释规则补登记。WOMD 只需已有逐场景收益与历史输入，按场景配对，不套 nuPlan 的车辆日口径。留出前必须在获准流程内封存分组，扩签 CL1208 的用途和读者绑定，将三颗分组汇总放在多对象那一次内存读取里，原主表顺序不动。不增加标签访问，不另存逐窗误差。若不能满足，本补充分析留空 [C01][C02][C08][C10][C11][C12][C13][C16][N01]。

```claims
C01 | sha | T5\cl1212_mtr07_exact_restore\OWNER_CL1212_POSITION.txt | 62371a3ad2df395e8602db15a50f866778d3ed52047b4599d83461e536900117
C02 | sha | T5\cl1209_autobot_complexity_inventory\INVENTORY_CL1209_AUTOBOT_COMPLEXITY_r2.md | 70f3b9b27bf81648b4ad49cc8d1e262e42b9431006372c84f83bbd38dfc23836
C03 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_run.py | f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291
C04 | sha | T5\cl1005_multi_object_autobot_dev\code\cl1005_run.py | c986f6b56516047e960abb3b079ffd61010df0a91d00599d8bd40113d85f6b28
C05 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C06 | sha | T5\cl156_policy_stage_registration\REPORT_CL156.md | 771d7d1c535dd9fa5541b7853a4358a3619a1e57f1aa157173c1b8268af5573e
C07 | sha | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_entry.py | a7ada609a47539c7a81753bad55889052fc9669e280a27dad9a9e3542e33fbf3
C09 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C10 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_common.py | f3d6c0d5fa915f66c881dd671d3697b759a699796f79b26f08870afe7603408b
C11 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_core.py | cb7279aa0fae83d1271e92048dd74911dfe4994f01df1cfb88d89e20268b5cb0
C12 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\DISPATCH_CL1183_MULTIOBJ_HELDOUT_LABEL_FREE_PREP.md | 697fc48ce8a478c0bc860790f77d0abc9b285650ad746f1ce9129200b01b0374
C13 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C14 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_stats.py | fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1
C15 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_child.py | 3d58f6b58b725033baa2989f91cf5f6970fd6a254660a521fb5655407299025e
C16 | sha | T5\cl1208_multiobj_heldout_prelaunch\GATE_SIGN_CL1208_HELDOUT_MULTI_DRAFT.md | 1c09eee93da29f6ffdb4065e6be8971d9cdb009e8f2f0ba3fb7b2910ba7d4f27
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
