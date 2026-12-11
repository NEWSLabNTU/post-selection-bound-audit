# CL v0.67：训练前门槛盘点（纯本地只读核查）

日期：2026-10-27（Asia/Shanghai）
任务依据：`PROMPT_CL_v0_67_training_gate_inventory.md`（SHA256 `14fcb71d8ffe15e7dbb8138bcbd8c363d632f14f3b0c205d37ebad8edf5d369c`）
执行边界：只读本地文件；未连接服务器；未运行模型、转换或训练；未修改任何既有文件。本报告只登记"登记文件在哪、写了什么、缺什么"，不提方案，不下"可以训练 / 不能训练"的结论。

## 0. 汇总

| 门槛（协议 v1.2 第 290 行第 4 条） | 状态 | 一句话 |
|---|---|---|
| 2.1 7a 数据计数与共同步长登记 | **部分** | 八个候选步长的锚点清单、目标数、预算表与 s*=2 s 决定记录均已找到并带哈希；逐窗 N / L / A 与分位数**未找到**任何产出，只有工具与输入契约。 |
| 2.2 候选历史信息审计 | **部分** | 三份绑定源码与 ScenarioNet 转换器已逐行核对（见 2.2）；**没有找到**登记该审计结论的文件，2026-10-21 状态表仍把它列为待办。 |
| 2.3 训练配置冻结 | **部分** | 代码 commit、worker patch 内容与 patch 后哈希、dev 评估窗口（15 s / ≤20）与 ego +0.1…+3.0 s 评分掩码入口已登记；AutoBot 超参数、常速度 / 简单多模态参照定义、导入策略、checkpoint 与输出目录规则只有"草案 / 禁止猜测"条目，**未找到**冻结登记；+0.1…+3.0 s 评分（ADE）实现**未找到**。 |
| 2.4 STAT-INFERENCE | **部分** | 统计实现、独立有限方差零效应 2,000 外层正式合成门、复核线 0.0646201915、元数据依赖审计均有文件与哈希；规范要求的其余 4 个情景与 3 个非零效应的正式规模结果**未找到**；开发侧跨日依赖诊断**未找到**，状态文件明写"真实依赖门关闭"。 |

状态词定义：**已核** = 找到登记文件并引用到行 / 字段；**未找到** = 按文件名、关键词在本地相关目录检索无结果；**无法判断** = 有材料但无法从本地文件确定。

## 1. 依据核对

| 项 | 结果 |
|---|---|
| `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` | SHA256 `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`，与 PROMPT 与 `FROZEN_SHA256SUMS_V1_2.txt` 一致；301 行。 |
| 同目录 `STAT_INFERENCE_REGISTRATION_V1.md` | SHA256 `a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca`，一致；235 行。 |
| 协议"第 8 节第 4 条" | 实际位于第 290 行："4. 完成7a数据计数与共同步长登记、候选历史信息审计、训练配置和STAT-INFERENCE。任一未通过不得训练。" |
| 已通读章节 | 2.2（55–61 行）、2.3（63–69）、3.3（141–152）、4.1（156–162）、6（233–257）、7（259–283）、8（285–294）。 |

下文路径缩写：`NL` = `D:\Codex\NewsLab RTX5090\数据集`；`RE` = `NL\research_execution_2026-10-23`；`PR` = `NL\pretraining_readiness_2026-10-21`；`H5P` = `NL\h5_prep_2026-10-26_v0_1\H5_start_checklist_and_reviews_20261026_v0_1\h5_prep_20261026_v0_1`。协议行号均指 v1.2 文件。

## 2.1 7a 数据计数与共同步长登记（协议第 117、181 行）

协议第 181 行原文："只对获批train/development数据登记逐窗N、L=max(N−K,0)、A=K×L、有效recording/day及分位数。confirmation仍关闭。"

### 2.1.1 逐窗 N、L、A、有效 recording/day 与分位数

| 子问题 | 状态 | 证据 |
|---|---|---|
| 逐窗 N 的登记文件 | **未找到** | 在 `RE`、`NL\research_execution_2026-10-24`、`H5P` 下检索 `swap-throughput-v1`、`seven_a_tools`、`window_manifest`、`N_w`、`L=max`、`per_window`、`逐窗`：无任何产出文件。 |
| L、A、合法窗 / recording / day、分位数 | **未找到** | 同上。唯一相关的是工具与契约（下一行），工具未被喂入数据。 |
| 7a 工具与输入契约 | 已核（工具存在，数据未产生） | `PR\code\seven_a_tools.py`（SHA `b895a37136231f4ad37d57b1e810c4b6e902b51b6964ef87e49c6ca9fa382d40`）第 18 行 `MODEL_K = {"wayformer": 31, "autobot": 14}`；`PR\SEVENA_INPUT_CONTRACT.md`（`f0c3ff2617fd555c3dad37ff41497c403bc556375eb3b90b523e5bbbb5b0981f`）第 16 行要求列 `N` = "原生 Top-K 截断之前、历史至少一帧有效的非目标候选数"，第 23–25 行定义 `L=max(N-K,0)`、`A=K×L`、分位数输出；`PR\window_manifest_template.csv`（`f4f7f0f5…bd1`）只有表头 `model,window_id,vehicle_day,recording_id,city,split,eligible,N,exclusion_reason`。 |
| 当时状态 | 已核 | `PR\READINESS_STATUS.md`（`2939dd68b8c518aca12746e8881a6550bb369c25625bd5112c04aaa6cd91bce4`）第 29 行："7a 正式计数 \| 工具已备、数据未产生 \| pilot 后的窗口清单；候选历史信息审计"。`PR\VERIFICATION_REPORT.md` 第 7 行：`test_seven_a_tools.py` 3/3 通过。 |

实际存在的是**锚点级**计数（不是逐窗 N）：

| 集合 | 登记文件 | 覆盖 | 内容 | 哈希 |
|---|---|---|---|---|
| train_pool_v2 | `RE\task_A\outputs\full_v1_0_2_final\stride_counts.json` | 564/564 recording（`REPORT.md` 第 13 行；`run_result.json` 字段 `completed_recording_count: 564`） | 每个步长的 `epoch_grid_candidates`、`single_shard_81_frame_coverage`、`eligible_anchors_pre_cap`、`eligible_anchors_post_cap`、`exact_vehicle_targets_post_cap`、`mapping_status_counts`、`manifest_sha256`。2 s：748,470 / 610,809 / 606,918 / 69,149 / 705,826。 | `stride_counts.json` `889bf0e664fa94c1055474fdebca14782967a3dfff1d7fcebefe56219a41f01b`；目录 `SHA256SUMS.txt` `5f9da7f70abc6f9f1a238cc2149fd08d8b68d23a689178671a7817844be76cc8`；`REPORT.md` `0f3269f6db53eebe356fbcfaee1f135f1cedea21ad8406b411370a3b184d2d76` |
| train 2 s 名单 | `RE\task_A\outputs\full_v1_0_2_final\train_anchors_stride_02s_cap500.csv.gz` | 69,149 行 | 列：`vehicle_day, recording_id, anchor_id, nominal_grid_timestamp_us, actual_anchor_timestamp_us, actual_anchor_token, member_path, eligible_vehicle_target_count, eligible_vehicle_track_ids_json, cache_key, cache_namespace_sha256, model_timestamps_sha256` | `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3` |
| development_v2_full | `RE\task_B\outputs\dev_anchors.csv` | 146 recording / 1,572 shard（`TASK_B_REPORT_2026-10-23.md` 第 7 行） | 2,915 行；`TASK_B_REPORT` 第 13 行："146 个 recording 均有锚点，每 recording 15–20 个"；`outputs\count_summary.json` 给出各阶段计数与排除原因 | `dev_anchors.csv` `fbd23945ec9d103de62f61174c8f7a61fdd9ea5dd26aab8d122a4798b1c61890`；`count_summary.json` `4c1a4f5e18126371082e7bcd618b54e7574dd4be695ca7aa74b48cbde63dbcf9`；报告 `8bda42c2dbb5bfcad630bfb5be6b19e26ea6f402f8762b56dd4d153ae477d10f`（`task_B\PACKAGE_SHA256SUMS.txt`） |
| development_v2_matched | 未找到单独名单 | — | 协议第 68 行规定 matched "不另建另一套窗口"，故无单独登记并不违反协议；但也没有找到"从 full 窗口中标出 matched 预选 recording"的登记。 | — |

有效 recording / day 的分位数：两份名单都**没有**附带按 vehicle-day 或 recording 的汇总 / 分位数文件。本次只读复算（仅作核对，不是登记值）：train 2 s 名单 139 个 vehicle-day、136 个达到 500、最小 302、564 个 recording；dev 名单 146 个 recording、每个 15–20、40 个 vehicle-day。研究日志摘录 `H5P\sources\journal_h5_relevant_excerpts.md`（`d0540aa3547f6547c9ef028bf4b33e57b51d4334448b4ae819a48b07cc58f726`，UTF-16 128945–129192 段）记有"139 个 vehicle-day 中 136 个触顶 500"，与复算一致。

**缺哪一列**：相对协议第 181 行，缺的是整列 N、L、A 及其分位数、合法窗口 / recording / day 计数；现有登记只有锚点数、目标数与目标 ID 清单。

### 2.1.2 共同训练步长

| 子问题 | 状态 | 证据 |
|---|---|---|
| 八个候选是否各自独立计算 | 已核 | `RE\task_A\REPORT.md` 第 46–55 行表格列出 2/4/6/8/10/12/16/20 s 各自的格点、81 帧覆盖、封顶前后锚点、精确目标数、上界、名单文件与 SHA；第 40 行："各步长从未封顶的 2 秒映射/资格缓存按该步长的 epoch 相位格点独立派生，再独立去重并执行 Cap500；没有从已封顶 2 秒名单抽稀。" 八份名单哈希见 `outputs\full_v1_0_2_final\SHA256SUMS.txt`。 |
| 每个候选是否同时核了两模型缓存上限、阶段峰值与 4 TB 余量 | 已核（按历史 df 快照） | `RE\task_E\v0_3\BUDGET_TABLE.csv`（`15af752825423f907e978cfe2d7f2d975ffbbbb0b2736d6f404dadbe6e5c5a55`）八行，列含 `autobot_h5_body_estimated_bytes`、`wayformer_h5_body_estimated_bytes`、`autobot_active_stage_estimated_bytes`、`wayformer_active_with_retained_autobot_dev_estimated_bytes`、`sequential_lifecycle_priced_component_peak_estimated_bytes`、`historical_snapshot_projected_free_after_peak_bytes`、`historical_snapshot_would_meet_4tb_floor`、`budget_feasible_candidate`、`dynamic_launch_gate=RECHECK_FRESH_DF_AND_LEDGER`。2 s 行：AutoBot 485,218,810,355 B，Wayformer 1,072,207,782,779 B，峰值 1,978,498,384,655 B，峰值后余量 6,452,489,059,569 B，`budget_feasible_candidate=true`；八个候选该列均为 `true`。`v0_3\REPORT.md`（`2331ad25a0b59f7a6b44c304d158ccd1d6558cd0486d08bf8cf26b9f1affaca7`）第 5 行："the first budget-feasible candidate is 2 seconds"；第 28 行：空闲空间依据是 2026-10-23T16:49:00Z 的快照 8,430,987,444,224 B，"historical arithmetic, not a current verification"。`v0_6\REPORT.md`（`9d3751641bb6ad50be4427d28e811b22f6a03a7991e563c4993a73485d218e16`）第 7–9 行：H5 预算八个候选 PASS；共享场景层 2 s 估计 428,559,217,408 B 对 900,000,000,000 B 上限 PASS（点估计）；动态闸 PENDING。 |
| s* 的选择记录 | 已核 | `RE\task_E\v0_7\DECISION_RECORD.md`（`7237dedebcae29d10a6c9a851b1cdb4a1608758ed3a68e91e1562b95db0b20b8`）第 3 行："已选择并固定 `s*=2 秒`；仅记录决定，不授权正式转换。"第 7 行："按 V1.2 登记的'在 `{2,4,6,8,10,12,16,20}` 中取第一个可行值'规则，用户已明确选择 `s*=2 秒`。"第 25–27 行：启动前仍需新鲜 `df` 与实时账本。同目录 `MINIMUM_ERRATUM.md`（`cc064c396924a58a63b07024f74728b31c1ba3a9ce83982fa6f93966d297f34d`）第 13 行同义。`H5P\sources\dataset_update_20261025.txt`（`49e79f4a0d87168b237740b2b488af0e3dbd59e2e8231dc5af08b0881cd22898`）第一节："s*=2秒于10/23定案"。 |
| 是否只算了 2 s 一个候选 | 否 | 见上：八个候选均有独立名单与预算行。 |
| 步长勘误的冻结状态 | 无法判断是否已正式冻结 | `PR\PROTOCOL_ERRATUM_STRIDE_V1_DRAFT.md`（`542c21104acf0031dbb124c33965c7e56f82d073dcbbf90bc3ae324f823fb08f`）第 4 行状态 `DRAFT_FOR_REVIEW`；第 50 行写明"用户审核通过后，应将其作为不可变勘误绑定到 v1.2，生成自身 SHA256"。本地未找到带"已批准 / 冻结"状态的勘误版本；Task A 实际按该草案的"各候选独立派生"规则执行（`REPORT.md` 第 40 行）。另有 Task A 新增的"训练锚点至少一个合格目标"条件，单列于 `RE\task_A\docs\ERRATUM_2026-10-23_AT_LEAST_ONE_TARGET.md`（`59779de2c9a1265bbea146c69d4e0be96874b85f748b9572bbf7d54b4da54066`），第 3 行明写协议 §2.2 "没有写出"该条件。 |

### 2.1.3 K 的登记值（按原文抄录）

| 来源 | 原文 |
|---|---|
| 协议第 135–136 行 | "AutoBot：`K=14` 个非目标 agent（配置总槽位15，含目标）。" "Wayformer：`K=31` 个非目标 agent（配置总槽位32，含目标）。" 第 139 行："K 的含义始终是'非目标上下文 agent 数'，不得把含目标槽位数和非目标数混写。" |
| `PR\TRAINING_CONFIG_DRAFT.md`（`d225fbfc94fb0d0f8bbcfe59f4030730b9a7bcf66778b1cbfa33d6887b1e7b86`）第 11 行 | "\| 非目标 agent K \| Wayformer 31；AutoBot 14 \| 协议 v1.2；mini 张量总槽位分别 32/15 含目标 \|" |
| `PR\SEVENA_INPUT_CONTRACT.md` 第 22 行；`seven_a_tools.py` 第 18 行 | "Wayformer `K=31`，AutoBot `K=14`。"；`MODEL_K = {"wayformer": 31, "autobot": 14}` |
| 实际配置 | `RE\task_E\v0_1\autobot_pilot_config.json`（`1542ed0a0f1f359facff91656f06c7a524bc015e86f9d598bf7c66bb86113bc9`）`"max_num_agents": 15`；`wayformer_pilot_config.json`（`51ab5b0d6c5f198374c02f061caeda0e21b0880673c4cd2811b0c408edaf3a95`）`"max_num_agents": 32`；`RE\native_h5_baseline\autobot_native_config.json`（`7887689970d738f5efbb03dd4ef53f6d99a78d0122dbb639810a9518ee92bf10`）`"max_num_agents": 15`。 |
| `RE\stage2_semantics_preparation_v0_1\README.md`（`31e1adaf1e847ec7fa5b431c8172ac82a2e3a6c6617ce185aae3b208f60b2a4e`）第 42–43、66 行 | "AutoBot `max_num_agents = 15`""Wayformer `max_num_agents = 32`""原生预算是包含中心对象的总 K；代码没有'中心不计预算'的单独分支。" |

登记文件之间的关系原文是"配置总槽位 15/32 含目标，非目标 K=14/31"；本报告不另作推断。

## 2.2 候选历史信息审计（协议第 160 行）

协议第 160 行原文："候选池只使用模型原生截断之前、历史中至少一帧有效的非目标对象；不凭未来轨迹、标签、城市或模型损失过滤候选。当前帧无效对象沿用原生距离处理并单独计数。7a需追溯到转换器：若轨迹是否被保留依赖未来长度/未来类别等信息，不能仅在下游宣称'候选只用历史'；必须修正并另行冻结。原生S0必须属于同一历史候选集合。"

本地绑定副本：`RE\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py`，SHA256 `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`（与 `RE\task_E\v0_10\SOURCE_REVIEW.json` 的 `patched_expected_sha256.lf` 一致）。`RE\task_C\code\anchor_81_adapter.py` SHA256 `96e58bc6dfe763e1cc7248b102b98a2611af11a254264979bab3958139b60076`；`anchor_backward_velocity_adapter.py` SHA256 `d1f1f2fb269384ff6dd8eec9b7f577f984f62192f5cb98ea663c61f103b3d7b7`（`RE\task_C\SHA256SUMS.txt`）。

### 2.2.1 `trajectory_filter` 对目标的保留条件（`base_dataset.py` 第 993–1033 行）

| 行 | 条件 | 用到的量 | 来自未来帧？ |
|---|---|---|---|
| 1004 | `if type not in ['VEHICLE','PEDESTRIAN','CYCLIST']: continue` | `object_summary[k]['type']` | 否（类型不随时间） |
| 1005–1006 | `valid_ratio = v['valid_length']/v['track_length']`；`< 0.5` 则 `continue` | `valid_length`、`track_length` | **是**。二者由 MetaDrive `ScenarioDescription.get_object_summary`（`RE\task_D_v0_48_streaming_feasibility\sources\metadrive\scenario\scenario_description.py`，SHA `f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf`）第 367 行 `valid_length = int(sum(state_dict["valid"]))`、第 379 行 `TRACK_LENGTH: int(len(track))` 在整段轨迹上计算；训练场景为 81 帧 = 21 历史（含锚点）+ 60 未来（`RE\task_A\outputs\full_v1_0_2_final\run_result.json` 字段 `window_config.training_past_frames_including_anchor: 21`、`training_future_frames: 60`）。 |
| 1007–1008 | `moving_distance < 2.0 and type=='VEHICLE'` 则 `continue` | `moving_distance` | **是**。`scenario_description.py` 第 363–366 行：对全部有效点（含未来帧）相邻距离累加。 |
| 1009–1010 | `is_valid_at_m = validity[current_idx]>0`；无效则 `continue` | 锚点帧（索引 20）的 validity | 否（当前帧） |
| 1017–1020 | `future_mask = validity[current_idx+1:]`；`future_mask[-1]=0`；`idx_of_first_zero = …` | 未来帧 validity（未来有效长度） | 读取了未来帧，但该值在绑定版本中**没有**参与任何 `continue` 或返回（第 1024–1029 行相关代码被注释）。`RE\task_A\docs\PRODUCTION_CALL_AUDIT.md`（`a31c6cb595d6515c668e11b5db4dfcfe47b5844427efea0140e247f1ce7b5796`）第 19 行与 `task_A\code\eligibility_v1_0_1.py`（`0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945`）第 170 行 `"future_mask_behavior": "read_by_production_filter_but_not_an_active_exclusion_in_bound_source"` 记录了同一事实。 |
| 1031 | 通过者写入 `tracks_to_preidct[k]`，`difficulty: 0` | — | — |

未来位移：没有单独的"未来位移"条件；未来位移只通过 `moving_distance`（全窗累计）间接进入。

### 2.2.2 转换器对非目标 track 的保留

| 对象 | 状态 | 证据 |
|---|---|---|
| ScenarioNet nuPlan 转换器 | 已核：不按未来信息丢弃 track | 服务器绑定版本：`RE\task_D\server_readonly_pretraining_evidence\v0_1\REMOTE_READONLY_EVIDENCE.md`（`0d8fb600510e2d7dc8235e5df2c89cbc7a43e60813ecb11d8fc5f890cfed4c8f`）第 49–50 行：ScenarioNet commit `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170`，`scenarionet/converter/nuplan/utils.py` SHA `70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e`。本地副本 `NL\writer_adapter_2026-10-22\vendor\ScenarioNet\scenarionet\converter\nuplan\utils.py` 原始 SHA `013f7902477f0c9b601dfd6fe1e8102ae158734fc53a041eebb04f72c4cbbffe`，CRLF→LF 规范后 SHA 恰为 `70a31a49…e11e`。`extract_traffic`（第 391–477 行）：第 396–401 行收集全部帧出现过的全部 track token；第 403–418 行为每个 token 建 81 帧数组；唯一删除分支第 425–428、443–444 行：`get_traffic_obj_type` 返回 `None` 时 `tracks_to_remove`（`type.py` 第 17–31 行：VEHICLE / TRAFFIC_CONE / PEDESTRIAN / BICYCLE / BARRIER 有映射，其余返回 `None`）。没有按有效长度、历史或未来帧的删除。`convert_nuplan_scenario`（第 480–529 行）第 513 行直接 `result[SD.TRACKS] = extract_traffic(...)`，之后无 track 过滤。 |
| Task C `anchor_81_adapter.py`（`96e58bc6…`） | 已核：不丢弃 track | 第 60 行 docstring："There is intentionally no target/agent filter in this function."第 97 行 `converted = convert_nuplan_scenario(scenario, "v1.1")`；第 100–104 行 `SD.update_summaries`、`sanity_check`、返回；无 track 删除。 |
| Task C `anchor_backward_velocity_adapter.py`（`d1f1f2fb…`） | 已核：只改 ego 速度 | 第 35–39 行：调用 `scenarionet.converter.nuplan.utils.convert_nuplan_scenario` 后 `apply_backward_ego_velocity`；第 8–33 行只改写 `tracks[sdc_id]["state"]["velocity"]` 与 metadata，不增删 track。 |
| 写出入口 `RE\task_C\code\production_entry.py`（`550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae`） | 已核 | 第 111 行调用 `build_converted_anchor`；第 127 行写入 `"target_filtering": "NONE_IN_CONVERSION_ENTRY_DOWNSTREAM_UNITRAJ_ONLY"`。 |

### 2.2.3 原生 agent 选择是否只用历史帧（`base_dataset.py`）

| 行 | 内容 | 判断 |
|---|---|---|
| 364–365 | `obj_trajs_past = obj_trajs_full[:, :current_time_index + 1]`；`obj_trajs_future = obj_trajs_full[:, current_time_index + 1:]` | 历史 / 未来在 `process` 中切开 |
| 380–383 | `get_agent_data(..., obj_trajs_past=obj_trajs_past, obj_trajs_future=obj_trajs_future, ...)` | — |
| 544–549 | `obj_trajs = transform_trajs_to_center_coords(obj_trajs=obj_trajs_past, ...)` | 排序用的数组只来自 `obj_trajs_past` |
| 600–606 | `valid_past_mask = np.logical_not(obj_trajs_past[:, :, -1].sum(axis=-1) == 0)`，并用它筛 `obj_trajs_mask / obj_trajs_data / obj_trajs_future_state / obj_trajs_future_mask` | 剔除"历史窗内全无效"的对象；对应协议第 160 行"历史中至少一帧有效" |
| 620–624 | `max_num_agents = self.config['max_num_agents']`；`object_dist_to_center = np.linalg.norm(obj_trajs_data[:, :, -1, 0:2], axis=-1)`；`object_dist_to_center[obj_trajs_mask[..., -1] == 0] = 1e10`；`topk_idxs = np.argsort(object_dist_to_center, axis=-1)[:, :max_num_agents]` | 距离取历史数组最后一帧（即锚点帧）；当前帧无效者置 1e10 排在最后而非删除；排序只用历史 / 当前帧 |
| 629–634 | 同一 `topk_idxs` 同步 gather 未来数组 | 未来数组被同步截取，但不参与排序 |

结论性事实（只引用源码）：原生 Top-K 选择的排序量仅来自 `obj_trajs_past` 的末帧；未来数组不进入排序。`RE\stage2_semantics_preparation_v0_1\README.md` 第 52–56 行记载了同一顺序。

### 2.2.4 是否已有登记文件记录该审计的结论

**未找到**。检索 `候选历史`、`历史信息审计`、`信息边界审计`、`history-only candidate` 于 `RE`、`research_execution_2026-10-24`、`H5P`（排除 archive_snapshot / legacy 备份）：无结果。最近的相关陈述只是局部的：

- `PR\READINESS_STATUS.md` 第 29 行把"候选历史信息审计"列为 7a 正式计数的待办；第 40 行"完成 7a 计数和候选信息边界审计"仍是建议路径。
- `RE\task_A\docs\PRODUCTION_CALL_AUDIT.md` 第 5 行："其他 track 不因目标资格扫描而从正式转换场景删除；它们仍可作为上下文 agent。"第 19 行关于 `future_mask` 不生效。该文件只审目标资格，不涉及协议第 160 行要求的"追溯到转换器"的候选保留结论，也未提及 `valid_length / track_length`、`moving_distance` 使用未来帧这一事实。
- `RE\task_A\code\eligibility_v1_0_1.py` 第 147–148 行注释："`scenario` is not reduced: callers may continue to use every non-target track as context in the production conversion path."
- `RE\stage2_semantics_preparation_v0_1\README.md` 第 3 行状态 `PREPARED_NOT_RUN / NOT_ACCEPTANCE / LOCAL_ONLY`；第 2 节描述截断顺序，第 4 节列出未闭合门槛。

## 2.3 训练配置冻结（协议第 152 行）

协议第 152 行原文："模型和训练超参数、常速度/简单多模态参照的精确定义将在训练前另行冻结。模型导入策略（沿用占位模块脚本或按需导入）、checkpoint恢复与输出目录规则、commit和本地patch必须一并登记；不能把mini已跑通当作正式配置已锁定。本协议不授权现在训练。"

| 项 | 状态 | 路径 / SHA / 原文 |
|---|---|---|
| AutoBot 训练超参数（epoch / 步数、batch、学习率与调度、早停或固定步数、梯度裁剪等） | **未找到**冻结登记 | `PR\TRAINING_CONFIG_DRAFT.md`（`d225fbfc…b86`）第 3 行状态 `DRAFT_BLOCKED_ON_SOURCE_AUDIT_AND_PILOT`；第 30 行把"batch size、梯度累积、precision/TF32、optimizer、学习率、scheduler、warmup、epoch/step 停止标准"列入"尚不能冻结、禁止猜测"；第 19–20 行只有先验（Wayformer eval batch 512 OOM、128 可运行）。`RE\policy_design\TRAINING_BUDGET_AND_DETERMINISTIC_MOTION16_CANDIDATE_V3_2026-10-24.md`（`026d479f97acb6adee0b273a685b31136254911b666c70ef6beefaba630a3b28`）第 3 行 `DRAFT_NOT_APPROVED / NOT_EXECUTED`；第 8 行预算网格 `B_j=B_min·2^j` 的 `B_min`、档数、`B_max`"仍待…批准"；第 36–40 行列 5 项待决；第 42 行"任何GPU运行、正式训练或冻结均需另行批准"。`RE\policy_design\INTERNAL_MILESTONES_V3_2026-10-24.md`（`1a07fb9a1fb73fd2a8dbb444506f5c2ba7f1747e400165bd378d025cea24b08b`）第 15 行 10/28 节点"锁定 AutoBot 第一轮有限学习曲线预算候选"，是目标日期不是登记。梯度裁剪：任何文件均未提及。 |
| 常速度参照的精确定义（协议 §3.3 最低可用性参照） | **未找到** | `TRAINING_CONFIG_DRAFT.md` 第 33 行将"常速度与简单多模态最低可用性参照的精确定义和实现 hash"列入尚不能冻结。本地出现的"常速度"均为别的对象：`RE\policy_design\POLICY_INPUT_DATA_COST_MATRIX_CANDIDATE_2026-10-23.md` 第 11 行 `H_cv` 常速度启发式（协议 §4.4 的策略 family）；`TRAINING_BUDGET…V3` 第 26–30 行 CV `motion16`（选择器特征）。 |
| 简单多模态参照的精确定义 | **未找到** | 除协议第 147 行与 `TRAINING_CONFIG_DRAFT.md` 第 33 行外无任何文件提及。 |
| 模型导入策略（占位模块脚本或按需导入） | **未找到**冻结登记 | `TRAINING_CONFIG_DRAFT.md` 第 17 行："暂定沿用自写入口 + 非目标模型占位模块；必须记录偏差和零访问证据 \| S2B mini 已验证 Wayformer/AutoBot 路径占位访问 0"；第 38–44 行为"建议"。`PR\SERVER_RESUME_AND_CONFIG_LOCK_PLAN.md`（`367bfad2e8a6eac4711d7cb9555f5afcb2beef7445c3267a90b7ee69c909f4fd`）第 64、76 行计划产出 `ENTRYPOINT_DEVIATION_REGISTER.md`：全盘检索 `D:\Codex` 无此文件（同样未找到 `REPO_LOCK.json`、`RESOLVED_MODEL_CONFIG.json`、`CONFIG_LOCK_AUDIT.md`、`TIME_AND_IDENTITY_CONTRACT.md`、`CACHE_INFORMATION_BOUNDARY.md`）。 |
| checkpoint 恢复与输出目录规则 | **未找到**冻结登记 | `TRAINING_CONFIG_DRAFT.md` 第 18 行："必须保存 optimizer/scheduler/RNG/epoch/global_step；恢复连续性测试 \| mini 已通过工程冒烟"；第 42–43 行（不复用 Hydra 自动输出目录；每 20 步原子进度；SIGTERM 保存；只恢复同一 config/data/code hash）为建议。`SERVER_RESUME_AND_CONFIG_LOCK_PLAN.md` 第 65 行列为待核对项。 |
| 代码 commit | 已核 | UniTraj `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`：`RE\task_A\docs\USAGE.md`（`a78c56c3c08a68baa7762e08f2919b6f53f84433a775598849d790476d86202d`）第 7 行；`RE\task_A\outputs\full_v1_0_2_final\run_result.json`（`2090cb8345e9d9fc652bb810d1c20e66662af98fff0e57ea624ac4bb4ccc8579`）`production_bindings.unitraj_git_commit`；`REMOTE_READONLY_EVIDENCE.md` 第 51–52 行（"工作树无已报告修改"；`base_dataset.py` SHA `dbb15c61d89fbf167f6fd229a5b953cf485b6ac91a9e96eec02bf6fe19c91907`）；`eligibility_v1_0_1.py` 第 43–48 行 `EXPECTED_BINDINGS`。ScenarioNet `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170` + `utils.py` `70a31a49…e11e`：`REMOTE_READONLY_EVIDENCE.md` 第 49–50 行。MetaDrive `fe54b03327b14bcfc17a9a04b60c8abbee4d7ab1` + `scenario_description.py` `f4b440f4…acdf`：`run_result.json` `production_bindings`；`eligibility_v1_0_1.py` 第 46–47 行。 |
| 本地 patch：`UniTraj_dea7c744_worker_patch` 的内容是否登记 | 已核（内容与 patch 后哈希已登记；部署绑定按 10/26 清单仍列缺项） | 内容：`RE\task_E\v0_10\patches\base_dataset_explicit_workers.patch`（SHA `2464fb2d6412e2dc37157803db0e87ce5289eab1813ac4d525038eb099cef2f2`，见 `v0_10\SHA256SUMS.txt`）第 8–11 行：`- process_num = os.cpu_count()//2` → `+ process_num = int(self.config.get('load_data_workers', 0))` 并在 `< 1` 时 `raise ValueError`。登记：`RE\task_E\v0_10\SOURCE_REVIEW.json`（`4f96ba750b78bfb3942fb521f80470e2e6525b00d8ca9727fbd0021b7b5d3aa9`）字段 `unitraj_commit`、`upstream_lf_sha256_verified_for_same_commit: dbb15c61…`、`patched_expected_sha256.lf: c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`、`patch_scope: "one source line replaced …; no preprocessing fields changed"`、`production_source_modified_by_task_E: false`。本地 patch 后副本 `RE\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py` 实测 SHA 等于 `c190bd89…01d3`。服务器路径名 `…/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch` 出现在 `RE\task_CL_v0_50_memory_compare_resume\package\plan.json`（`c9247777267e35152667be13237d31ed1959e697e28197e18902ce22150c5cfe`）与 `RE\task_D_batch6_index_gate_native_v0_6\delivery\FINAL_CHAIN.json`（`78f5974ad23d88d69648e4afb024e9b26c2bef643c95e65f44187489614fa08b`）。研究日志摘录（`journal_h5_relevant_excerpts.md` 137930–138644 段）："④worker 补丁只改一处…补丁打到登记的 dea7c744 原文件后哈希与运行记录 c190bd89… 一致"。**但** `H5P\inputs\PIPELINE.csv`（`0d34fe93a6b2bb7b7f0b77fb388a4bc44854557090378e68d1f52b224339d8ef`）P3 行把"worker补丁完整hash"列为现场尚缺；`H5P\inputs\EVIDENCE_INDEX.csv`（`11ae654e08e618067ed5042a44dac6da924ff4edbe77e237a2301af3ad752a6f`）E15："不是当前worker补丁后完整hash；不可拿作全量部署绑定"。 |
| 完整的本地 patch 清单（跨 UniTraj / ScenarioNet / MetaDrive） | **未找到**单一清单 | ScenarioNet 侧的登记偏差是 Task C 适配器而非源码 patch（`anchor_backward_velocity_adapter.py` 第 2 行 "Registered deviation from ScenarioNet: causal backward ego velocity"；`RE\task_C\SOURCE_PROVENANCE.json` `1e6d0d58e4ece777872f0611d6c0e8af2280857fb0efc39eb5891cfe102237f6`）。`RE\archive_snapshot_2026-10-23\stage_peak_ledger_review_2026-10-22\` 下另有 `SCENARIONET_UTILS_BOUNDED.patch`、`BOUNDED_WRITER_REV3/4.patch`、`FORMAT_ADAPTERS_REV3/4.patch`，属早先 gate_s 写入层；是否仍在当前生产链中生效，本地文件**无法判断**。 |
| 评估链路：dev 评估窗口（15 s 网格、每 recording ≤20） | 已核 | `RE\task_B\TASK_B_REPORT_2026-10-23.md` 第 8 行"15 秒 Unix epoch 相位理论格点：34,250"，第 13 行"登记整数索引 Cap20 后正式名单：2,915 个；146 个 recording 均有锚点，每 recording 15–20 个"；名单 `dev_anchors.csv` `fbd23945…890`；只读复算一致。 |
| 评估链路：ego 目标 | 已核 | `TASK_B_REPORT` 第 10 行"`[-2,+3]` ego 评分资格：29,427"；`RE\task_B\repro\enumerate_dev_anchors.py`（`6d014c7f71e6dfd1e3a1018e75572f948fa1238fcfb6952e59777e45e43596d2`）第 144–151、188–192 行 ego 有效性；`eligibility_v1_0_1.py` 第 217–253 行 `ego_evaluation_eligibility`：51 帧、锚点索引 20、`future_mask = valid[anchor_idx + 1:]`（30 帧），第 224 行 "The returned mask is the scoring authority for +0.1..+3.0 seconds"。 |
| 评估链路：+0.1 至 +3.0 s 评分窗口的实现（对冻结模型算 Top-1 ADE 等） | **未找到** | 非归档目录内没有实现 30 帧评分的代码。UniTraj 原生 `RE\task_D_v0_48_streaming_feasibility\sources\unitraj\models\base_model\base_model.py`（`86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65`）第 243–247 行按 `center_gt_trajs_mask` 在全部 `future_len`（配置 60）上算 ADE，第 338 行 `f_steps = self.config["future_len"]`，没有 30 帧截取。`dataset_update_20261025.txt` 第一节："dev 2,915/2,915场景已于10/23完成…仍缺正式dev H5与评估读取路径"；`H5P\FINAL_CHECKLIST.zh.txt`（`403adf03dbf7c753a376d183815d2ac2e051d3c1e4d35561bd159478d78cc90a`）第 42 行"安排dev H5/eval时…"；`stage2…README.md` 第 21 行："未找到本次 AutoBot/Wayformer 冻结 eval 可直接绑定的已登记损失实现、配置和 hash"。 |

## 2.4 STAT-INFERENCE（协议第 281 行）

协议第 281 行原文："三项设计已批准；统计实现、合成验证、元数据/开发侧跨日依赖审查尚须完成并哈希。具体检查情景、2000次外层压力模拟、覆盖偏差复核线及失败规则见补登记第6节。合成验证不是理论保证，也不证明真实数据满足独立性。"

正式归档目录 `PR`，清单 `PR\MANIFEST.json`（`161f266eb675f121678d0ffbfe35068cb228e4e54bd30087a604f2869f856751`，`archive_status: copied_and_hash_verified`）与 `PR\SHA256SUMS.txt`（`988d4d49194a014652ad199c88008937e317f907a4feb8ecad5351ee93dd458d`）。

| 项 | 状态 | 完成记录与哈希 |
|---|---|---|
| 统计实现代码 | 已核 | `PR\code\stat_inference.py` SHA `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df`；`PR\code\test_stat_inference.py` `982673604598c1e48843adbb017c75d3ba3e7a330349dace51df611bd0451a20`；`PR\VERIFICATION_REPORT.md`（`6a8e9685a93a534bcd17b5d65725d4aa70c6aa55a3c58b646dc56530d97e7459`）第 6 行 9/9 通过，第 10 行列出覆盖的不变量。 |
| 2000 次外层压力模拟 | **部分** | 代码 `PR\code\synthetic_validation.py` `e4ff41a781f9d3ad0e2ba77015efad08e593f8c965fabfddb2ef39e63332ac6a`；规范 `PR\SYNTHETIC_DGP_SPEC.md`（`2d0a99ecd7aec1cd5872207d773f6dc5c0e6ba14282fa7164f2d45763d98f0ed`）第 7–11 行固定 5 个情景（`iid_normal`、`iid_heavy_tail`、`skew_shared_j0`、`sparse_swap`、`vehicle_date_dependence`）× 效应 {0, 0.005, 0.01, 0.02}、外层 2,000、内层 10,000。正式结果 `PR\synthetic_iid_null_formal.json`（`f42b3d99aa1ee9d457c2bacb925e844ec28d4b7ffe89fa34a87bdbbd298757ea`）只含 **一条**：`iid_normal`、`effect 0.0`、`outer 2000`、`bootstrap_replicates 10000`、`all_four_usable 2000`、`family_false_positive_rate 0.0305`、`mcse 0.0038451105`、`bootstrap_index_sha256 9161af3c87954a6b477de3df54f853ae1a08bcf4f027dae50210f45657074e70`、`formal_scale_completed true`、`independent_finite_variance_release_gate_passed true`。`PR\synthetic_benchmark.json`（`404ce631…`）仅 `outer 5`，`formal_scale_completed false`。其余 4 个情景与 3 个非零效应的正式规模结果：**未找到**。`VERIFICATION_REPORT.md` 第 25 行与 `READINESS_STATUS.md` 第 19 行均只声称"独立有限方差实现门通过"。 |
| 覆盖偏差复核线 | 已核 | `SYNTHETIC_DGP_SPEC.md` 第 12–13 行 `0.05 + 3*sqrt(0.05*0.95/2000) = 0.0646201915`；`VERIFICATION_REPORT.md` 第 21 行；`synthetic_iid_null_formal.json` 字段 `release_threshold 0.06462019151721345`；`MANIFEST.json` 字段 `formal_iid_null_gate.release_threshold`。与补登记第 216 行一致。 |
| 元数据跨日依赖审查 | 已核 | `PR\DEPENDENCY_AUDIT_REPORT.md` `747f2dd368370456aacbcc995eb85ff198ae35aaa6904cebaf3e910a1e1307e8`；`PR\dependency_audit.json` `dfc371aec1ff1fc9119ff5987b914073f27b0ad390844a713cf09f689343450a`（含五份 split CSV 的 SHA256）；代码 `PR\code\dependency_audit.py` `7c84d7d094f8f98e3c1da180a58cdb84981d748a1c591b48086881e1567158b6`。报告第 9–14 行表：confirmation 243 天 / 27 个车辆编号标识 / 86 个日期 / 连通块 150、92、1。 |
| 开发侧跨日依赖审查 | **未找到** | `DEPENDENCY_AUDIT_REPORT.md` 第 31 行："…在 development 结果上测量车辆标识/日期层面的相关性"为下一阶段；`READINESS_STATUS.md` 第 11 行"真实依赖门仍保持关闭"、第 28 行"STAT-INFERENCE 实现 \| 独立情形实现门通过、真实依赖门关闭"；`VERIFICATION_REPORT.md` 第 25 行同义。在 `RE`、`research_execution_2026-10-24`、`H5P` 中检索 `STAT-INFERENCE`、`stat_inference`、`studentized`：2026-10-21 之后无任何新记录。 |

### 协议第 283 行"该阶段要求"所指条目（按原文列出）

第 283 行："7a放行训练前须完成该阶段要求；7b还须冻结策略权重、分析代码、B*及确认资源预算。门未通过不得训练或开放确认研究。…"其"该阶段"承接第 281 行，第 281 行又指向补登记第 6 节。按原文，条目为：

1. 协议第 281 行："统计实现、合成验证、元数据/开发侧跨日依赖审查尚须完成并哈希。"
2. 协议第 281 行："具体检查情景、2000次外层压力模拟、覆盖偏差复核线及失败规则见补登记第6节。"
3. 补登记第 202 行（§6.2 第 1 条）："7a前固定A/B双分支、种子、指标、4参数family和公式；完成纯合成实现检查，明确依赖假设。"
4. 补登记第 203 行（§6.2 第 2 条）："7a继续只做训练/开发数据侧计数；登记B线40天full的合格日数、截断日数、候选动作标签量及复用车辆/日期规模，不读取确认DB。"
5. 补登记第 213 行（§6.3）："单元检查：手算均值之比、日等权、三种子不是集成、同日窗口不能跨重抽单位、0/NA/负收益、四比较family占位、分位数边界。"
6. 补登记第 214 行："覆盖压力检查：城市数固定为21/141/19/40/22，模拟日级异质、日内相关、偏态/重尾、稀疏swap、共享J0、跨日车辆/日期相关。用同一输出层统计代码。"
7. 补登记第 215 行："预定效应0、0.005、0.01、0.02，独立外层2000次模拟；各情景报告覆盖率/错误肯定率及二项蒙特卡洛误差。"
8. 补登记第 216 行："独立日、有限方差的基准情景若family错误覆盖率超过0.05 + 3×sqrt(0.05×0.95/2000) ≈ 0.06462，视为实现/近似方案需复核，不放行正式统计代码；这不是通过后得到理论保证。"
9. 补登记第 217 行："跨日依赖情景是失效压力测试，不以它要求独立日方法神奇保持有效；若开发/元数据提示类似依赖，须先另审更粗分组推断。"
10. 补登记第 218 行："合成实验不能证明真实选择器泛化，也不能证明真实数据满足独立性。不得依据真实确认效果改模拟参数或修补通过标准。"
11. 补登记第 220 行："本轮仅确定设计建议，未编写/执行上述模拟。STAT-INFERENCE门仍未通过；设计获批与实现验证获批要分开记录。"

对照 2.4 表：第 3 条中的"纯合成实现检查"与第 5 条（单元检查）有 `VERIFICATION_REPORT.md` 记录；第 6–7 条只找到 `iid_normal` / 效应 0 一个组合的正式规模结果；第 4 条（B 线 40 天 full 的合格日数、截断日数、候选动作标签量、复用车辆 / 日期规模）中只有"复用车辆 / 日期规模"有元数据审计，其余三项与逐窗 N/L/A 一样未找到产出。

## 3. 检索范围与未覆盖项

- 已检索目录：`D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界`、`NL\pretraining_readiness_2026-10-21`、`NL\research_execution_2026-10-23`（policy_design、task_A/B/C/D/E、stage2_semantics_preparation_v0_1、server_audits、native_h5_baseline 及各 task_C_v*/task_D_v*/task_CL_v* 目录的文件名与关键词）、`NL\research_execution_2026-10-24`、`NL\h5_prep_2026-10-26_v0_1`、`NL\writer_adapter_2026-10-22\vendor`，以及对 `D:\Codex` 全盘按文件名查找 `base_dataset.py`、两份适配器、`*dea7c744*`、`*worker_patch*` 与配置锁交付物。
- 未覆盖：`archive_snapshot_2026-10-23` 与 `legacy_48329_backup` 只按文件名列出，未逐文件读取；服务器上的文件（研究日志引用的 `/mnt/disk1/...` 路径）本次未访问；Google 文档原文只读取了 `H5P\sources` 内的摘录副本。
- 本报告的"只读复算"仅用于与登记值核对，不是新的登记。
