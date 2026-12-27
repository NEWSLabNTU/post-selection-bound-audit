# CL1213｜施教授问题第 3 步　开发集分组方案 r2，复审后修订 [C01][C02]
Tier 1 - A misleading subgroup definition could create a spurious trend. Review before any analysis or amendment.
Action: none

科研（9） · 2026-12-14 21:46 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**拟议，尚未执行或登记。** 这是已有总体结果之后提出的探索性补充。目标是检验“周围车辆越多，单次换对象相对一次前向修正的优势是否增大”，并区分优势增加与两者胜负互换。不得把事后问题改称原始验证假设。开发集先做，锁定后再看 WOMD 和 nuPlan 留出。当前没有读取分数、样本、标签、缓存或新增访问 [C01][C02][C13][C16][N01]。

首版及复审请求已过文档检查，Codex 独立复审为 REVISE。采纳关于机会结构、支持集、跨集截断、区间及内存输出的意见。此修订是方案，未实测实际覆盖或趋势 [C17][C18][C19][C20][C21][N01]。

## 1　分组和配对

已核。开发集 CL259 的每颗 PER_WINDOW_s{seed}.csv 有 window_id 及两臂总收益。对同窗同种子 20261006、07、08，D = total|S|F0 − total|N6|F0 = ADE(N6) − ADE(S)，单位毫米。正值支持换对象。保留不出手、无可换入对象的窗口。禁止改用多对象、最优对象或只留换入成功窗。WOMD 对应用 scenario_id 和 S_F0_total_mm、N6_F0_total_mm [C02][C03][C04][N01]。

拟定主轴。只用锚点时刻、距自车中心不超过 30 米的有效非自车车辆数 K。30 米是局部交通范围的工程提议，无数据优化。开发端依照 WINDOWS.jsonl 与历史输入，合并 s0_obj_trajs、cand_obj_trajs 及各自掩码，第 20 帧位置之差取平面距离，按车辆标志筛选，按稳定对象 ID 去重。只数已选槽位会低估密集场景。先核候选池是否完整覆盖该邻域，有截断则称“输入可见车辆数”，不能外推为道路车流。类型、单位、覆盖或身份不能核实时暂停该跨集比较，不拿未来、真实误差或候选池长度 L 代替 [C02][C05][C06][C07][C15][N01]。

开发 K 未核清前不切档。掩码为真、零起索引第 20 帧、第 6 列车辆标志，剔除填充与 ego。重复对象身份冲突记未知。WOMD 用最终清单与 W2，context 和 outside 合并，核转换后类型、current_valid 与 current_distance。CL250 示例不证明正式目录已同口径。若截断范围不同，各集只单独描述 [C02][C05][C06][C07][C21][C22][C23][N01]。

拟定三档。先封存开发全集的键与输入量，按窗等权、每窗一次取 K 的经验逆分布 1/3 与 2/3 分位，即升序第 ceil(n/3)、ceil(2n/3) 个值。低档 K≤q1，中档 q1<K≤q2，高档 K>q2。同值同档。切点重合则退到一个切点的低高两档，取消中档趋势判断。若极端档为空或支持不足，只报覆盖，不试别的半径或切点。切点一经锁定，在另两集使用同一数值，不另取分位 [C01][C02][N01]。

拟定流程。先按输入做支持度表、核对三颗键集合一致并锁定映射摘要，再申请在开发集用现有配对分数。按键一对一合并，不按行序。重复键、缺臂、种子不齐、必需量非有限不静默删窗，受影响读数记不可估并核因。车辆覆盖未知不归入低档。先报每档窗、录制、车辆日数、可换入比例及速度构成 [C02][C03][C14][N01]。

## 2　点值、带与判断

拟定。每颗按档内窗到录制、录制到车辆日、车辆日到总体逐层等权，三颗等权并列各颗方向。沿用至少 30 窗且 5 个车辆日才展示的口径，不足只报计数。三颗共用窗口和日，不能将种子当成三倍样本。主对比 Δ = 高档均值 − 低档均值，保留各自支持集，另并列共同车辆日上的配对差，注明覆盖 [C03][C04][C14][N01]。

拟定描述带。主抽样框是各档原支持车辆日并集，整日有放回抽与并集日数相同的日，共 10000 次，PCG64 种子 20261214。每次三颗和各档共用各日抽中次数，按各档实际命中次数之和归一，日内保留录制与窗口结构。每次重算高减低。共同日对照在交集内先算同日高低差再按日等权，在交集单独按上述规则抽样。两端在交集均须各满足 30 窗与 5 日才展示，共同日不保证同录制 [C14][C21][N01]。

展示门槛按原样本判。抽样若有任一次该项分母为零，报该项带不可估和次数，不补抽。其余项不受牵连。取 2.5% 和 97.5% 分位数，按线性插值。只描述固定切点、既有拟合和这三颗系统下的样本波动，车辆和日期交叉依赖未充分处理。原登记的名义 98.75% 日带和双向聚类带及主表原样保留 [C09][C11][C14][C21][C24][N01]。

拟定读法。三档均可估、各档点值依次不降、Δ 带下界大于零且三颗 Δ 同正，称“开发集有上升迹象”。镜像规则描述下降。只有低档带全负且高档带全正才另称“观察到从修正占优到换对象占优的方向反转”。低档带全正、高档带全负则反向描述。逐颗报方向，两端边际带不作联合保证。其余逐项描述，不把区间含零写成无关系。趋势依据用差的带，不靠两组带是否相交。只有两档时最多描述高低差。未对多重比较校正，不作因果表述 [C01][C02][N01]。

原权重分解。对开发档内窗口用原权重 w = 1 / (档内车辆日数 × 该日档内录制数 × 该录制档内窗数)。报 p = Σw·1[L>0] 及 μ+ = Σw·D·1[L>0] / p。开发 L=0 时两臂回相同基线，故 p>0 时组均值为 p·μ+。p=0 仅报无机会，条件均值不可估。L>0 且 S 未行动仍保留真实 N6。先筛掉 L=0 再重建权重会改日和录制构成，只可作附加描述。条件收益固定同号时，机会比例本身可带来单调点序，不能单独造成严格反转。其他集须先证实无机会窗行为才沿用分解 [C03][C04][C09][C14][C21][N01]。

区分解释。低密度时可能根本没有换入机会。预列 L>0 子集、既有 L 档 1–26、27–52、≥53 和速度档 <0.5、0.5 至不足 5、≥5 m/s 的构成，分开看，不穷举交叉。若限制可换入后优势消失，报告机会结构的可能作用。若同日配对变化大，提示日期构成差异。路口定义未核、模态分散度属于模型输出，均不纳入本次主轴 [C02][C09][C14][N01]。

## 3　后续边界

拟定。先锁开发方案和版本，再通过负责人审批。在开发探索过后连同所有更动、输入量、切点、单位、重采样和解释规则补登记。WOMD 只需已有逐场景收益与历史输入，按场景等权，三颗共抽场景。WOMD 的小格展示门槛和场景带在该集使用前另定，不套车辆日门槛。留出前必须在获准流程内按 pop.keys 全序含 L=0 封存分组，扩签 CL1208 的用途和读者绑定，复现原登记并封存主表后，仍在同一父进程内用 loss[s][N6] 减 loss[s][S] 汇总，原主表顺序不动。不增加标签访问，本分析不另存逐窗误差。原流程 WINDOW_ERRORS_MAIN.npz 的留存仍待独立裁定。若不能满足，本补充分析留空 [C01][C02][C08][C10][C11][C12][C13][C16][C21][C22][C23][C24][N01]。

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
C17 | sha | T5\cl1213_autobot_complexity_dev_plan\PLAN_CL1213_AUTOBOT_SCENE_COMPLEXITY_STEP3.md | b755dcac6ba7e8402db1b53dd3aa35246bd24037f40b7a3be0234e4332b6cb56
C18 | sha | T5\cl1213_autobot_complexity_dev_plan\CLAIMS_PLAN_CL1213_AUTOBOT_SCENE_COMPLEXITY_STEP3.txt | dba71dc561735430f4dce475690e5b281d1593bca86c39d9a20e971b71d30605
C19 | sha | T5\cl1213_autobot_complexity_dev_plan\REQUEST_CL1213_CODEX_INDEPENDENT_REVIEW.md | f13ca142eced6aa94c1869f69fec7bd0dfa4c83b0d186d2a99673d04deca3492
C20 | sha | T5\cl1213_autobot_complexity_dev_plan\CLAIMS_REQUEST_CL1213_CODEX_INDEPENDENT_REVIEW.txt | 734015bef272470d10c3eabeb3d2b40b7eca7f8b5086e90f63badfdae6cb4121
C21 | sha | T5\cl1213_autobot_complexity_dev_plan\CODEX_REVIEW_EXTRACT_CL1213.txt | e2364d5c4e9e7ac5bce34f80a9630a15cd5b40893c70afaf8dff894906e19fe4
C22 | sha | T5\cl436_womd_reader_implementation\code\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
C23 | sha | T5\cl436_womd_reader_implementation\code\womdr\readings.py | b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd
C24 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_label.py | 73aee7e4b1a421a1a21fbfb54881e3a3ad3f57a2bce8e80c823e5ad7fbbebeb1
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
