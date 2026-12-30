# 28D 甲　NM 清单、历史字段和替换资格的接法 [C6001][C572]

Tier 1 - 误配窗序或候选会改变分母。保留原件，按原域凭据复核。本件仅作开发集接口说明 [C6001][C203]。
Action: none
台北 2026-12-28 12:46。MTR nuPlan 开发集 118 原岗只核了本机文证及方法。写入本岗 range_a04_28d，供统筹与共用程序衔接，未取研究值，无站点、模型或读取额度消耗 [C6001][C6032][C6036][C6038]。

**结论**　可以复用原历史读取逻辑、评测窗身份和动作定义。限本岗核过的普通材料，未见能直接交作 A04 的全窗与可换窗汇总，也未核到有序实收、逐窗合法性和车日对应的获准历史凭据。实际资格保持未知。已列的输入和方法均不构成访问许可 [C6001][C572][C6034][C6036][C6038]。

## 0　范围和第零步 [C6001][C6002][C6032]

采用第 07 版 research-core 和 research-analysis，原摘要见第零步第 22–23 行。核对纪律 v4。派发及相邻回执、前单 NM 行、历史便条的末行和填时后摘要均核符。派发所列 30 项中核本行相关 9 项，其余见第零步第 29 行。授权沿 C13，原索引沿 C172 和 C203 第 8 行。便条只沿第 22–35、43–47 行的历史定义，适用范围从 28D 第 9、16 行及新答甲，仅 nuPlan 开发集。本行未见相反原证 [C13][C27][C172][C203][C204][C570][C571][C572][C1800][C6032]。

## 1　先签收哪一份窗序 [C6010][C6011][C6013]

- 原 241 构建端以采集记录 recording_id、实际锚点微秒 anchor_us、中心 center_id 为键，中心取 ego。window_id 用该键的规范字节摘要。以全选的原清单顺序为准，按索引连续、总数、唯一键、清单摘要和逐窗双摘要核对。原查核 A1、A3、A4、A6–A8 分管顺序、成员、八数组、清单、分窗摘要及程序身份，属验收口径。本次没有读取其原结果 [C6010][C6011][C6012][C6018][C6051][C6052]。
- 118 端窗口选择见原账程序第 77–88 行。第 247 行按动作数调度，第 393–401 行按选定清单还原窗序。特征程序第 322 行按窗标识的 UTF-8 字节排序。只认原序逐键同一、历史定义也相同的支持，不能凭同数、集合一致或另排序后直接拼表 [C6013][C6021][C6053][C6054][C6001]。
- MTR 构建第 196–204 行的单窗元数据含采集记录，未列车日。车日来自已接纳历史缓存的独立索引，原映射程序第 33–56 行还开预测分片，故本次不用。原缓存保管岗需给有来源约束的纯历史键与 vehicle_day 对应凭据，由原域核同键同序和非空映射。不得按记录名推日期 [C6010][C6018][C6019][C6055][C6056]。

## 2　历史专用接点 [C6014][C6015][C6020][C6021]

- 只考虑已物理分开的历史输入。开发构建第 91–96 行先开整场景再裁历史，不能沿此路取数。原 118 接点为 lines 和 load_history 第 54–71 行。按获准全清单、单窗清单摘要及历史分片双向摘要绑定，同一缓冲禁用 pickle，只取原槽和候选的历史四字段。单靠该函数缺成员白名单、根内路径和键序核对，须接原入口第 30–63、72–96 行对应约束且先有历史专用来源证明。不调 rank 或整套评分 [C6010][C6050][C6014][C6057][C6015][C6069]。
- 原字段为 obj_trajs、obj_trajs_mask、obj_trajs_pos、obj_trajs_last_pos，有 s0 与 cand 两组。21 帧含锚点，索引 0 至 20，名义间隔 100 毫秒，锚前两秒到当下。实际锚点微秒不证明逐帧实测间隔。有效位取布尔掩码，空槽、无效帧不入统计，自车在槽 0，须核自车锚点有效 [C6010][C6014][C6015][C6021][C6058]。
- 零基切片。锚点自车局部系，平面坐标 0:2 为米。相对航向的正弦、余弦在 33、34，恢复角用弧度。向量速度 35:37 为米每秒。沿便条第 24、65 行的 ego_speed_t0_mps，取槽 0 第 20 帧原生速度转双精度后的模，区分末两帧位置差分。原 37:39 是局部平面速度差分，首帧另有复制，不直接当作纵向峰值 [C570][C6015][C6020][C6021][C6059][C6061]。
- 沿便条第 27、66 行的 dist_last、dist_min。逐非自车对象先取末个有效点和全部有效点到固定锚点原点的距离，再各自在完整参与池内取最小。锚点无效时的排序哨兵不能当距离。缺值不补零。纵向绝对峰及最强减速、绝对横摆角速度峰、速度乘横摆角速度的绝对峰由共用程序事前统一时间差、跨界、缺帧及短史处理，不能由旧速度列还原 [C570][C6001][C6020][C6021][C6060]。

## 3　对象数和可换性分别取证 [C6001][C572]

- 入池按历史至少一帧有效，在距离截断之前。原始轨迹总数、截断后非空槽数都不足。原构建另一遍放开容量，取完整池减原槽，以 UTF-8 字节序列出槽外候选并核原槽字节。每窗以去重的有效原槽和槽外身份并集扣自车一次，核对 n_slots 减一加 n_candidates 以及含自车的 history_valid 减一。身份重叠或不齐须留作异常，不能靠去重消掉冲突。nuPlan 保留原计数，不套 WOMD 分档 [C6010][C6017][C6020][C6021][C6062][C6063][C6067][C6068][C572]。
- MTR 单独沿原入口、editor 的 enumerate_actions 和 check_identity。原槽连续且自车不动，槽外候选需满 32 槽、真实唯一且与在槽身份互斥。对实际占用的非中心槽 o 与真实候选 i，核 R(o,i) 移除、紧排、末槽加入后身份集合正确。至少一条合法替换才算可换，只有原样或删除不算。只有凭据完整且无合法替换才记不可换。特征表 replaceable 使用数量阈值，不能代替这项核证 [C6015][C6016][C6019][C6021][C6064][C6065][C6066]。

## 4　交接和底单 [C6001][C1800]

118 原岗尚需在原域核获准的纯历史来源、全清单签收及其同键成员和掩码。原构建与历史索引保管岗补采集记录和车日绑定。科研（11）按原单第 18–22 行承担共用实现与合成验收。统筹衔接读取入口和当次手续。全窗、实际可换窗和未知资格分清，按原对象数交叉核回。原速度三档以每秒 500 毫米与每秒 5 米分界，严格低于每秒 50 毫米另列。沿便条核有效及缺失、分位与极值、固定格点、速度档与纵向峰值档的二维计数、各量最高百分之一的采集记录与车日覆盖。只出汇总 [C570][C571][C572][C6001][C6010][C6014][C6018]。

计划与首核见 C6030–C6032。普通源码名录核 20 件，选定 12 件作静态依据，另核 3 件工具。原包明定的三个程序及 A8 构建程序共 4 处本机摘要一致，见 C6036 第 17–20 行。未验部署或实际输入。共用算法和正反例不由本岗重做 [C6030][C6031][C6032][C6033][C6034][C6035][C6036][C6001]。

本轮 Codex 从 28D 请求到扫描入口的工具扫描原样附 C6038，前提、背景、工具逐件见第 56–114 行。第 52、54 行的 19 处字样均来自构造扫描器的匹配词和说明，未执行破坏性操作。此后只读本轮底单、文证工具说明及本机草稿，写本说明、按原文证门核稿并回读摘要。无服务器命令、无现场时点。上述缺证均限授权范围，不作文件不存在的断言 [C6037][C6038][C1800]。

SUPERSEDED-OK entry.py 本行按输入原包登记，只作历史字段参照 [C6012][C6015][C6036]。
SUPERSEDED-OK editor.py 本行按原包成员身份规则，未选择部署版本 [C6012][C6016][C6036]。
SUPERSEDED-OK ledger_4090_r2.py 只引用原开发全选和原序输出的定义 [C6013][C6036]。
SUPERSEDED-OK features_v1.py 只认本岗开发策略的历史列定义，原便条用同名列 [C570][C6021]。

```claims
C6001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C6002 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C172 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_matrix28.json | 1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b
C203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_AUX_NUPLAN_DEV_INDEX_20261228.md | 9a54bd49a04d012526c36e33b6114721ef1e7b29d10de4c9ce230d22b0f045c7
C204 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_AUX_NUPLAN_DEV_INDEX_20261228.txt | 07e029c1c37a874dc38e6870f77377f180153b5b509731c28062e78ef1d8a389
C570 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C571 | sha | T5\cl_mainline_range_table_20261224\CLAIMS_NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.txt | dc63a752b72a89f0ca8b952ba2ab0a2ce7d8ddd7f3c1b76fe5dc7c01720eef67
C572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C6010 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\build_dev_inputs.py | 5287d048b3225b1b8057ac62f489ffeacab11444411948754f13a48fcac03599
C6011 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\check_all.py | 4591beac75a586009c691f1d4b783a63479a6c1f93d5947dd87d4b98c7e6a16d
C6012 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\make_package.py | 1af373d0ff2fb8b9d3b6bab9677f48980f4efd513c4658044486016a40950754
C6013 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\ledger_4090_r2.py | 6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e
C6014 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5
C6015 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\package_r1\label_free_entry\work\entry.py | 3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe
C6016 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\package_r1\label_free_entry\work\editor.py | 048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259
C6017 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\package_r1\label_free_entry\real_window\mtr_source_readback\run_raw_window.py | b08156c4c581188885fb8f5a3af037471e0b96eec3d69ac01fe785353878f96b
C6018 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C6019 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\index_mtr_ledger.py | f81198cc1dc11c0f6db8e229508e2a2c2e6be9c2757b30cc5cb2364d68eb379e
C6020 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\package_r1\label_free_entry\real_window\mtr_source_readback\bound_source\unitraj\datasets\base_dataset.py | c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
C6021 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_policy31_20261212\r1\runtime\policy31\features_v1.py | c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3
C6030 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\PLAN_NM28D.txt | c61439563d8cae2f275b0b4f01e0f813a0c97c96d2f5c2d8df91b6b0ec07d3ae
C6031 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\step0_nm28d.py | dfeb59d2d6bae17705d662ae14c792a66255a0a9491008b60315a0711f6b19d7
C6032 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\records\step0_nm28d.txt | 7683d68974fa2bce328a9405c4d9de76de74c9a38582952f8bd61a46aac92651
C6033 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\source_names28d.py | 703a2a94dd6770575587d8f4cefa113e74d4a523eb039c9dc8f3b65f30b1fc47
C6034 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\records\source_names28d.txt | 5256064cdb0d7e4d646ae4fc75d17d6034ff0817d3ba0eabe2dab350b013ce91
C6035 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\source_contract28d.py | ff3acf9188f7cf363171eafe10a4fcd340bbf635ba58e8185949bd8c8612c2e7
C6036 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\records\source_contract28d.txt | d807a71482980258f088d46d82ce1bb9a6de380bc3014eee32606fbc76a9fea1
C6037 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\scan_nm28d.py | 94bd0e795aa85b45e4dbb2884662818497e1c04b34b697dc7dedd659b6f1d538
C6038 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\records\scan_nm28d.txt | 14cfbad6ac6dabcf5558e6b48fcc1760f3a7fa73495cb40f0bdee54ebb5d282a
C6050 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\build_dev_inputs.py | 94 | contains "N.load_scene_bytes"
C6051 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\build_dev_inputs.py | 192 | contains "row['actual_anchor_timestamp_us']"
C6052 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\check_all.py | 16 | contains "in the registered order"
C6053 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\ledger_4090_r2.py | 393 | contains "ordered = [rows[r['window_id']] for r in chosen]"
C6054 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_policy31_20261212\r1\runtime\policy31\features_v1.py | 322 | contains "wids = sorted(rows, key=lambda s: s.encode('utf-8'))"
C6055 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\history.py | 220 | contains "key=window.key, vehicle_day=window.vehicle_day"
C6056 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\index_mtr_ledger.py | 45 | contains "with np.load(d / r['file'], allow_pickle=False) as z:"
C6057 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 66 | contains "sha(data) == item['sha256'] == row['history_sha256']"
C6058 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\package_r1\label_free_entry\work\entry.py | 27 | contains "'anchor_history_index': 20"
C6059 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_policy31_20261212\r1\runtime\policy31\features_v1.py | 345 | contains "'ego_speed_t0_mps'"
C6060 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_policy31_20261212\r1\runtime\policy31\features_v1.py | 125 | contains "d[-1], d.min()"
C6061 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\package_r1\label_free_entry\real_window\mtr_source_readback\bound_source\unitraj\datasets\base_dataset.py | 564 | contains "np.sin(obj_trajs"
C6062 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\package_r1\label_free_entry\real_window\mtr_source_readback\bound_source\unitraj\datasets\base_dataset.py | 601 | contains "valid_past_mask = np.logical_not"
C6063 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\build_dev_inputs.py | 147 | contains "sorted(set(pool) - set(native_ids)"
C6064 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\package_r1\label_free_entry\work\editor.py | 39 | contains "for o in range(1, nv) for i in range(len(cand_ids))"
C6065 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\package_r1\label_free_entry\work\editor.py | 72 | contains "if c == center_id or c in before:"
C6066 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_policy31_20261212\r1\runtime\policy31\features_v1.py | 399 | contains "'replaceable': int(int(m['N_w']) > K)"
C6067 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_policy31_20261212\r1\runtime\policy31\features_v1.py | 278 | contains "N_w=sum(x is not None for x in slots) - 1 + len(cands)"
C6068 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\build_dev_inputs.py | 156 | contains "int(trace['valid_past_mask'].sum())"
C6069 | line | T5\cl1332_mtr_nuplan_118\exec\score_gates\gate_evidence_mtr.py | 113 | contains "z['i_index'].tolist()"
```
