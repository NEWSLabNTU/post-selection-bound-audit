# CL770 接续：已批准的 DB 历史锚点读取、tight/wide 普查与剔窗分析
Tier 3 - 原始 DB 来源访问不可撤回；限定到登记历史锚点，保留访问和生产记录，分析可用既有切片重算。
Action: truth-read cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/real_window/raw_history_route/inspected_code/nuplan_scenario_queries.py

收件：交付 SOURCE_DEPENDENCY_CL770_TIGHT_WIDE.md 的当前执行会话。编制时间：2026-12-05 13:10。按当前 research-core（本机摘要前缀 2c40ce9e8df2）和 ENVIRONMENT 中 v5 文稿规则提交。[C01][C02][N01]

## 已获批准，直接接续

负责人在本聊天明确批准：“批准上述限定的 DB 历史锚点读取范围。请调用 research-core，给我可以直接转给执行方的接续说明，沿用冻结方法和现有评分结果，完成 tight/wide 普查与剔窗分析，不增加无关测试、检查器或防护。”本件落实这项批准，一轮连续完成读取、普查、剔窗聚合和交付；正常成功路径不在这些步骤之间再请批。[N01]

本件覆盖旧接续件中“原始数据库尚未授权，需交回来源依赖”的限制；其余冻结方法、成员、支持和写域继续沿用。审查方纠正此前来源建议：原场景位置已经平移，不能直接抽取 pickle 的 x/y 当作跨录制绝对坐标。本次走登记 token 的原生 DB 路线，不重跑完整场景转换或单窗演示脚本。[C03][C04][C05][N01]

科学目的：补齐训练与 dev 的历史锚点邻近普查，并回答剔除核实邻近窗后首对点值如何变化。沿用冻结设计 §3、§4；两对主分析原件及已有终局不改。本件不是新实验或新方法登记。[C05][C06][N01]

## 输入、范围与现场接续

来源链沿本轮已经核过的成员、锚点与转换绑定，先查看有无原件反驳本件依据，再确认本次点名源的当前可读性。已有有效证据直接复用，不重做上一轮逐场景容器存在性普查。[C01][C03][N01]

| 输入 | 确切定位与用途 |
|---|---|
| 训练总体与三名单 | 243 的 `/mnt/disk1/thsxw/cl417_exposure/p1/SAMPLE_PROVENANCE_INDEX.tsv.gz`；原池 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/frozen/frozen_h_manifest.jsonl`；两臂 `/mnt/disk1/thsxw/cl417_exposure/mx/inputs/frozen/frozen_h_manifest.jsonl`、`/mnt/disk1/thsxw/cl417_exposure/my/inputs/frozen/frozen_h_manifest.jsonl`。沿 P1_P2_RESULT.json 的 per_root、#5779、#5781 已绑定摘要和成员，不重造名单。[C01][C07] |
| dev 锚点及身份 | 243 的 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json` 与 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_B_dev_manifest_2026-10-23_v3/run_v1/dev_anchors.csv`；沿 Task A/B、各批 C-bound/conversion_binding 的 member_path、actual_anchor_token、actual_anchor_timestamp_us。冻结 dev 分块沿原 analysis_inputs 与 terminal_bindings。[C01][C08] |
| 已批准 DB 源 | 243 的 `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2`，具体 DB 由上述 member_path 限定。覆盖已绑定的 69,149 个训练场景锚点和 2,915 个 dev 窗；实际去重按冻结规则，不把训练样本数当锚点数。[C01][C03][N01] |
| 已有评分 | 241 的 `/home/thsxw/cl131/cl770_first_pair_20261007/formal_output/first_pair_index.json`、`compute_input/decision_inputs/analysis_inputs.json`，及原首对 `formal_output/first/M_X/reconcile/slice/window_metrics.json`、`formal_output/first/M_Y/reconcile/slice/window_metrics.json`。沿 #5780 已核摘要和 terminal_bindings 的血缘读取，不重新评分。[C01][C08][C09][N01] |

本机依据均在 T5 下；T5 为 `D:\Codex\2026-10-23\task-5`。全文路径与摘要以末尾 claims 绑定。服务器当前可用性由执行方在同轮现场确认；本件不声称审查方重新连接过服务器。[C10][N01]

## 历史锚点投影

1. 沿既有 check_split、用途与访问日志，访问前记录本次来源、字段、split、用途、范围、实际调用脚本及摘要；时间取紧邻读钟。全量适配由执行方完成并在既有记录中绑定，无需另写工程派发、测试套件或准备报告。[C05][N01]
2. 使用已审阅 SDK 函数 get_ego_state_for_lidarpc_token_from_db，按指定 DB 和登记 lidar 锚 token 定向读取；使用与原转换器一致的 EgoState.waypoint 绝对 x/y。SDK 的关联时间取 lidar_pc timestamp，绑定实际锚时；不得将 rear-axle 原值直接冒充 waypoint，或用名义时间网格替代实际锚时。[C11][C12][C13][N01]
3. 授权字段限该历史锚点的 ego 姿态、有效性、绝对时间、安全身份及坐标解释所需元数据；SDK 构建 EgoState 所取同一时刻朝向、速度、加速度允许内部使用，不进入普查结果。不得查询锚后状态、其他对象轨迹、未来标签或留出，也不打开场景 pickle、训练/评分 H5。原始坐标及含坐标中间件留在 243 本任务输出目录，回取安全键、状态、覆盖、汇总及无坐标的血缘凭据。[C03][C05][C11][N01]
4. 依据生产来源确认安全键构成、锚帧映射、城市米制平面、绝对时钟原点与单位，以及录制内时间单调性。已认证的源直接复用。完整总体来源内个别字段或认证缺失沿冻结三态处理；缺整份源或总体覆盖不全则报具体缺件，不把来源缺失算零命中。[C05][N01]

读取器是已绑定的 SDK 函数；本件未提供独立的全量命令行驱动。执行方负责名单连接、批量调用及普通工程修正，记录实际脚本和调用，不扩大上述数据权限或改科学定义。原示例同时含对象和地图提取，不能整支照跑。[C03][C11][N01]

## 冻结普查与剔窗方法

- tight：距离 ≤100 m 且绝对时间差 ≤10 s；wide：距离 ≤300 m 且绝对时间差 ≤60 s。两项同时满足、包含等号、按存储精度比较，在同一认证城市米制地图平面内计算；两档并列，tight 命中为 wide 的子集。跨午夜仍按绝对时间搜索并标记不同日期标签。[C05]
- 对每个 dev 窗、每档，分别对原实际训练名单、M_X 保留名单、M_Y 保留名单求 m0、mX、mY。先确认实际成员归属，再按场景与同一历史锚帧去重并保留三名单归属。存在核实命中即为 1；无核实命中但仍有可能匹配的未决候选为不可判定；其余为 0。[C05]
- 车日有任一窗为 1 则为命中；否则有不可判定则为不可判定；其余为 0。按档、名单及 X/Y/其余块列三态窗数、日数、分母和占比。车日分母 16/10/14，窗分母为块内全部设计评估窗；另报不同命中训练录制数及 X 块 mX=1、Y 块 mY=1 残余命中。[C05]
- 每档取 m0=1 的安全窗键集合，含其余对照日；不可判定标志本身不造成剔除。对首对种子 20261007 原配对支持的两臂删除同一集合，三指标 J、H、Hdel 分别报告 e、e_X、e_Y、c 的 mm 点值及覆盖。[C05][C14][N01]
- 沿原窗→录制均值→日均值→有效日块内等权重算；e 沿冻结等块对比，c 取同样剔窗的其余日。空录制退出、空日 NA，任一目标块无有效日则 e 为 NA，相应不可算点值标原因。报告剔前支持、剔窗数、剩余窗/录制/车日和空日。不增带、SE、显著性检验或终局规则。[C05][C14][N01]

聚合复用已绑定 reporting.py 的剔窗段及原 d5.daily_tables、reports_module.point、support_coverage、point_support。接入这段即可，不必重跑全份主分析。普查命中由历史来源决定，已有评分只用于后续剔窗聚合，不用于选命中或阈值。命中数、两档差和 c−δ 不触发停止、降级或程度分级。[C05][C14][C15][N01]

SUPERSEDED-OK reporting.py reporting_helpers.py 是导入的支持模块，不是替代版本；复用当前已交付聚合实现。

## 一次交齐结果

243 就地输出 `/mnt/disk1/thsxw/cl417_exposure/tight_wide_01`；241 聚合输出沿 `/home/thsxw/cl131/cl770_first_pair_20261007/results/tight_wide_01`。复用本任务已有目录的归属，保留已产生原件。PC 交付写入本件相邻 executor_delivery。输出包含：[C04][N01]

1. 无坐标的来源/覆盖索引、实际读取脚本与调用、访问及生产原始回执、现场历史投影的精确路径和摘要；坐标留在 243。[C05][N01]
2. 两档三名单三态表、匹配训练录制数、残余命中和供剔窗使用的安全键集合。[C05]
3. 两档首对 J/H/Hdel 的 e、e_X、e_Y、c 全精度数据及 mm 展示值、剔前剔后支持与 NA 原因。[C05]
4. 终局报告新增附录和交付索引：保留两对主分析及旧 P6 原件，按原 P6 流程覆盖本次写入收尾；结果正文说明历史锚点命中是候选邻近。只做本轮既定科研分析，不重跑训练、前向、F3 或评分。[C04][C05][C06][N01]

完成上述交付后停在结果复审。工程连接、格式或调用问题在本范围内自行处理并保留记录；不增加无关测试、检查器、防护代码或新的签认轮次。需要实际改变来源权限、冻结方法或总体时才交回具体差异；来源齐全便连续完成普查和剔窗。[N01]

本件阅读闭合：来源报告与审阅记录、前次接续、冻结 §3/§4 及收尾约束、SDK 指定锚点查询和现有剔窗消费段。未读取原 DB、场景或真实标签；现场完整源覆盖与全量适配为执行方本轮工作。沿用既有设计，不另外生成科研假设、概率或控制实验。[C03][C05][C11][C14][N01]

下列 READ 根按正文点名清单、代码、回执和字段限制，不是整根数据授权。已有环境和 SDK 依赖沿原现场记录复用；新增本次访问记录允许写既有用途日志，不启用已关闭评分用途。[N01]

```access
READ | pc | T5\cl417_exposure_retraining
READ | pc | T5\cl770_cl417_eval_implementation
READ | pc | T5\cl410_rulings_1539_freeze_exposure
READ | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\raw_history_route
READ | pc | T5\cl131_post_seed2_tools\phase_b
WRITE | pc | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
READ | 243 | /mnt/disk1/thsxw/cl417_exposure
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/code
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/runtime
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet
READ | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2
WRITE | 243 | /mnt/disk1/thsxw/cl417_exposure/tight_wide_01
RUN | 243 | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\raw_history_route\inspected_code\nuplan_scenario_queries.py
READ | 241 | /home/thsxw/cl131/cl770_first_pair_20261007
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
WRITE | 241 | /home/thsxw/cl131/cl770_first_pair_20261007/results/tight_wide_01
RUN | 241 | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\amendment01\reporting.py
```

```claims
C01 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\SOURCE_DEPENDENCY_CL770_TIGHT_WIDE.md | 62371728e08b55e9f26b92818413025d47742d8a65f04cadc2e027cadaaef95d
C02 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C03 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\REVIEW_SOURCE_ROUTE.md | d40f8a02745ffbe34c8f8667395c74cf91f34e0d95ba1f81eed9999a9bc6f14e
C04 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\CONTINUE_CL770_TIGHT_WIDE.md | 058014a34f4b3e3f01b489c081265233f8ce55fd1428143ca84c0cd7c95f32ec
C05 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C06 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\TERMINAL_DELIVERY.json | aae08f57de6d93ea0c9c64f0ed77874efe80b806128ddaed2e28faa7cb8c9776
C07 | sha | T5\cl417_exposure_retraining\lists\P1_P2_RESULT.json | 3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d
C08 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_bindings.json | d85c2dea784677d9c70691dfbab557603cce6ffa474c5a5d42a8edef3449404c
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5780_10.4.42.241\stdout.txt | 6a0432a6764f98c6ebdba3833b3d992cbb880f1ceaa059b12569e9886ab687c3
C10 | server | 登记锚 token 对应的全量 DB 当前可读性及现有环境和输出目录归属 | executor verifies in step 1
C11 | exec | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\raw_history_route\inspected_code\nuplan_scenario_queries.py | f3430350de5c4392b053106e994f79c1d50bb0c9db39b056dd8bb51fb17b8a71
C12 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\raw_history_route\inspected_code\nuplan_scenario_queries.py | 584 | contains "WHERE lp.token"
C13 | line | T5\cl179_ego_preprocessing_parity\evidence\scenarionet_nuplan_utils_241copy.py | 511 | contains "scenario_center"
C14 | line | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\amendment01\reporting.py | 52 | contains "points"
C15 | exec | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\amendment01\reporting.py | 79998131a54b01ba8f60f234014c0777baf4b633da324a0450c283756dca5f25
N01 | nocode | 负责人当前明确授权、冻结科学约束及执行责任；并非断言未提供的全量适配已实现或已运行。
```
