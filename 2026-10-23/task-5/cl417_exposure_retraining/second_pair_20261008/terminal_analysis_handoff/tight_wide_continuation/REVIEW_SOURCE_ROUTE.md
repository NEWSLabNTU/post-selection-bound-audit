# CL417 来源依赖把关与建议授权范围
Tier 1 - 错误的坐标来源会使跨录制距离失去意义；在读取前纠正来源路线。
Action: none

本件是来源审阅和待负责人决定的范围，不是新增访问已获批准或未审读程序的执行放行。使用当前 research-core 与 ENVIRONMENT 所列 v5 文稿核验；不新增测试、检查器或防护。[N01]

## 判断

接受交付关于“来源缺口仍在、普查和剔窗未计算”的结论；报告摘要与用户给定值一致。但不建议照原提议直接批量打开场景 pickle 来取绝对位置。已查原转换代码把位置平移到场景起始 ego 的局部坐标，CL133 的一致性比较不能证明该坐标已经恢复到城市绝对平面。[C01][C02][C03][C04][C05][C06][N01]

审查方修正：我上一轮追查到 CL133 的历史锚帧，却未把更上游的场景平移追到底；本轮最初“批准容器投影即可”的建议因此不完整。现在先用现有代码和已有单窗原生读取记录纠正来源，避免为不能直接解决问题的批量反序列化花费一次访问。[C03][C04][C05][C06][C07][N01]

## 三列把关

| 项目 | 来源 file:line / 原始回执 | 结果 |
|---|---|---|
| 实际成员及场景覆盖 | #5779 stdout、request；#5781 stdout、request | 训练溯源中 69,149 个场景、564 条录制；20 份场景清单行数之和独立相加为 69,149，原运行核对实际成员场景全部有清单映射。两臂保留清单为 529,498、526,206 条实际样本。场景数与训练样本数分开记录。[C02][C08][N01] |
| 容器存在性 | #5782 request、stdout | 原运行逐路径 lstat：训练 69,149、dev 2,915 为常规文件。这证明存在性；场景内容尚未打开，不把它写作本轮逐件内容摘要验证。[C09][N01] |
| dev 与评分切片 | #5780 request、stdout | 冻结身份投影和首对两臂逐窗评分均按绑定摘要读取核对；评分切片可沿用，普查不需要重新评分。[C10][N01] |
| 首次报错 | #5778 stderr；#5779 request | 无表头五列索引被当作带表头解析，随后改为显式列名重读；原失败保留，属于已解决的读取格式问题，不产生新的科研前提。[C11][C12][N01] |
| 传输身份 | #5778 至 #5783 的 meta 与保存双流；ssh_log.py | 本轮核对双流摘要一致。请求文件为 Windows CRLF 保存，按包装器实际字符串的 LF 字节核对请求摘要一致；不要求修改包装器。[C13][N01] |
| 原场景坐标 | anchor_81_adapter.py:97；anchor_backward_velocity_adapter.py:37；scenarionet_nuplan_utils_241copy.py:511、513 | 登记适配调用标准转换；标准转换以首帧 ego waypoint 为场景中心，再生成轨迹。已查 metadata 写入段没有保存此中心。因此不能把场景 position 的 x/y 直接当作绝对地图坐标。[C03][C04][C05][C14][C15][C16][N01] |
| CL133 的证明范围 | accept_cl133.py:104、112、217 | 先加载整个场景，再比较场景锚点与 H5 中心状态；两边一致仍可同时处于场景局部坐标。该回执不承担跨录制绝对坐标认证。[C06][C17][C18][N01] |
| 可复用的原生来源路径 | raw_history_route/SOURCE_BINDING.json；READBACK.json；nuplan_scenario_queries.py:559、584 | 已有同一 dev 场景的单窗历史原生读取先例；SDK 按指定 lidar token 联接 ego_pose，能提供锚点原生状态，使用 waypoint 口径保持与转换器一致。先例证明路线可行，不代替本次全量源覆盖。[C07][C19][C20][C21][N01] |

## 四部分建议

**决定与方法。** 建议授权一次 CL417 专用、在 243 就地完成的纯历史锚点投影：按已核实际训练场景和 dev 窗，沿各批 C-bound／conversion_binding 以及 Task A/B 的 member_path、actual_anchor_token 和 actual_anchor_timestamp_us，定向读取原 nuPlan DB 的登记锚点 ego 状态。直接取得与原转换器一致的绝对 ego waypoint x/y；时间沿实际 lidar 锚 token，不用名义网格，不把 rear-axle 原值冒充 waypoint。保留身份、有效性及原城市/米制参考系凭据。后接原两档普查和首对剔窗分析，不改变冻结方法。[C02][C08][C09][C19][C20][C21][C22][N01]

定向读取的现有实现依据为 SDK 的 get_ego_state_for_lidarpc_token_from_db；它的选择条件是指定 token，返回由对应 ego_pose 构建的 EgoState。全量调用适配属于执行方工程工作，实际脚本与输入绑定在访问前按既有流程记载。本建议不要求重跑单窗演示，也不调用演示脚本中的对象、历史序列或静态地图全量提取。[C20][C21][N01]

**理由。** 已有纯历史投影缺少本项所需的绝对位置；场景坐标已经局部化。原生锚 token 选择直接取得需要的历史姿态，避免先加载整批含未来字段的场景再寻找原点。完成后可回答冻结的共同观测问题并用已有评分补齐敏感性，工作直接产生登记结果。[C03][C05][C07][C20][C22][N01]

**主要风险及改变判断的证据。** 现场须按绑定 member_path 核实原 DB 对本次总体可用，以及锚 token、时间、ego 参考点和城市地图平面对应成立。单窗先例不能保证全部录制仍在。若缺整个来源，报告具体缺件；完整来源下的个别未认证或缺字段按冻结三态处理。若已存在完整、有生产血缘的绝对锚点表，就不再读原 DB。不得把相对坐标或缺失源算成零命中。[C07][C19][C20][C22][N01]

**备选。** 直接接收已有完整纯历史绝对锚点表；目前本线材料未定位到这样的全量表。不建议把原 pickle 批量投影作为默认备选。[C01][N01]

## 待批准的确切数据边界

- 对象限实际原训练名单关联的 69,149 个场景锚点和冻结 2,915 个 dev 窗，经既有身份去重；三份名单成员和 dev 分块沿本轮已核证据。[C02][C08][C09][N01]
- DB 候选根来自已有单窗原生读取绑定：243 的 `/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2`，具体文件由既有清单 member_path 决定。该根的全量当前可用性由执行方现场核实；不扩展到未登记录制或留出。[C07][C19][C24][N01]
- 限指定锚 token 的 ego 状态及其时间、身份和坐标解释必需的元数据。既有 SDK 如为构建 EgoState 取同锚朝向、速度、加速度，这些是同一历史时刻的内部字段，不进入普查输出。不得查询锚后状态、其他对象轨迹、标签、模型输出或运行完整场景转换。[C20][C21][N01]
- 原坐标留在 243 本任务目录；回取安全键、三态命中、覆盖和统计。CPU、有界读取；不占 GPU。既有 check_split、用途与访问记录照用，不增加新检查器。[C22][N01]
- 有效纯历史投影生成后，直接完成 tight/wide 普查并用首对现有评分切片算 e、e_X、e_Y、c 和覆盖；原终局、P6 原件及已关闭评分用途不改。[C10][C22][C23][N01]

为什么须由负责人决定：冻结设计 §4 原文为“启用带真值的源须另获授权”；上一接续件也明确不授权原始数据库读取。本件建议的 DB 定向历史投影是新的来源访问范围，不能把其他任务的单窗授权搬到本次全量普查。这里申请的是这一次具体来源权限，不是让负责人裁定代码工程选择。[C22][C23][N01]

阅读范围：已读交付全文、相关现场请求逻辑及回执、冻结 §4、原适配器和坐标转换段、CL133 相关比较段、已有原生查询函数与来源绑定。未读原场景或原始 DB；没有连接服务器。现存完整原生查询适配尚未作为本次全量执行程序提交，本件不声称其已通过放行。[N01]

```claims
C01 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\executor_delivery\SOURCE_DEPENDENCY_CL770_TIGHT_WIDE.md | 62371728e08b55e9f26b92818413025d47742d8a65f04cadc2e027cadaaef95d
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5779_10.4.42.243\stdout.txt | 69d51a787267f80ff08852fdeebe392fd32b688c13efbc784d04433fdcd587fd
C03 | sha | T5\task_D_v0_27_production_contract\operations\production_bundle\C\anchor_81_adapter.py | 96e58bc6dfe763e1cc7248b102b98a2611af11a254264979bab3958139b60076
C04 | sha | T5\task_D_v0_27_production_contract\operations\production_bundle\C\anchor_backward_velocity_adapter.py | d1f1f2fb269384ff6dd8eec9b7f577f984f62192f5cb98ea663c61f103b3d7b7
C05 | sha | T5\cl179_ego_preprocessing_parity\evidence\scenarionet_nuplan_utils_241copy.py | 70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e
C06 | sha | T5\cl133_dev_to_241_and_783\tools\accept_cl133.py | a938822c611b738ad7a4a2b9693a730aefcd777fe6438b208e9aa2ebca6d7155
C07 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\raw_history_route\SOURCE_BINDING.json | e27bcf7f48e92dd1c517ad97b4aece77e46b4ff05f2d117402da4772b9a6c58a
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5781_10.4.42.243\stdout.txt | c2d85b14ae939cc7c05b3af639c8accfbc3fd4cb770098e1e1defef819ab0afc
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5782_10.4.42.243\stdout.txt | 3085c4bac46fd74f6268b990cbd15089578f5c66457a100a76f3ddf03072cf8b
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5780_10.4.42.241\stdout.txt | 6a0432a6764f98c6ebdba3833b3d992cbb880f1ceaa059b12569e9886ab687c3
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5778_10.4.42.243\stderr.txt | 3 | contains "KeyError"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5779_10.4.42.243\request.txt | 19 | contains "fieldnames=columns"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 46 | contains "text.encode()"
C14 | line | T5\task_D_v0_27_production_contract\operations\production_bundle\C\anchor_81_adapter.py | 97 | contains "convert_nuplan_scenario"
C15 | line | T5\task_D_v0_27_production_contract\operations\production_bundle\C\anchor_backward_velocity_adapter.py | 37 | contains "_standard_convert"
C16 | line | T5\cl179_ego_preprocessing_parity\evidence\scenarionet_nuplan_utils_241copy.py | 511 | contains "scenario_center"
C17 | line | T5\cl133_dev_to_241_and_783\tools\accept_cl133.py | 104 | contains "pickle.loads"
C18 | line | T5\cl133_dev_to_241_and_783\tools\accept_cl133.py | 217 | contains "np.float32(cw[0])"
C19 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\raw_history_route\READBACK.json | 1ec9ef20d7f0850a9d3e669ded766c2106f7b965b6f7193f04e471a7274a400f
C20 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\raw_history_route\inspected_code\nuplan_scenario_queries.py | f3430350de5c4392b053106e994f79c1d50bb0c9db39b056dd8bb51fb17b8a71
C21 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\raw_history_route\inspected_code\nuplan_scenario_queries.py | 584 | contains "WHERE lp.token"
C22 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C23 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\CONTINUE_CL770_TIGHT_WIDE.md | 058014a34f4b3e3f01b489c081265233f8ce55fd1428143ca84c0cd7c95f32ec
C24 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\raw_history_route\extract_fixed_history_map_243.sh | b15bb06baaaee0dde689ffcddee25f08ba469056da797df2e432c2a0beb9c2e5
N01 | nocode | 来源判断、拟议权限及执行方责任；不声明未提供的全量适配已经实现、已签或执行。
```
