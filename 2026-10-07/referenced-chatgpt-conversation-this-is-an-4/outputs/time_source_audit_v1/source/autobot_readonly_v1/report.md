# AutoBot 只读核查（autobot_readonly_v1）

只读代码分析。没有安装任何包，没有运行 UniTraj、ScenarioNet 或任何数据转换，没有训练或前向，没有使用 GPU，没有访问封存 recordings，没有下载数据集文件。下文凡标“按代码判断”的结论都没有经过运行验证。只写事实，不含关于 headroom 性质的判断。

## 需要先看的四点

1. **第 1 条的结论是“能”，不需要大改。** Top-K 截断发生在数据预处理（`base_dataset.get_agent_data`），不在模型里；AutoBot 的前向只用 5 个张量，可以在不改模型的前提下换入自定义 agent 集合。但没有现成的配置开关，需要写一个小的数据集子类或直接构造输入张量。
2. **第 2(a) 条：ScenarioNet 保留 nuPlan 的 `track_token`**（作为 `tracks` 字典的键），与 SF/WF 的 `tokens` 是同一批字符串。但 **UniTraj 预处理后的模型输入不保留邻居的 ID**（只保留目标对象的 ID），做 swap 时必须自己把 ID 与槽位的对应关系带出来。
3. **第 2(b) 条有一个实质性障碍：按默认流程转换出的场景与我们的 anchor 对不上。** 默认流程按 nuPlan 的 scenario tag 取场景，起点是被打标签的帧；我们的 anchor 是 15 秒网格上的帧。要对齐，必须绕过 `get_nuplan_scenarios`，自己按 anchor 构造场景再调用转换函数。
4. **`remove_outliers` 在这个 commit 的所有配置文件里都没有定义**，而预处理代码会读取它（第 5 条）。实际使用前必须显式设定。

## 0. 版本与来源

| 仓库 | 官方地址 | commit（完整哈希） | 提交时间 |
|---|---|---|---|
| UniTraj | `https://github.com/vita-epfl/UniTraj.git` | `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476` | 2025-12-10 |
| ScenarioNet | `https://github.com/metadriverse/scenarionet.git` | `d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170`（由短哈希 `d4acdb5` 解析） | 2026-03-09 |
| nuplan-devkit | `https://github.com/motional/nuplan-devkit.git` | `e9241677997dd86bfc0bcd44817ab04fe631405b`（由短哈希 `e924167` 解析） | 2025-08-27 |

- 三个仓库都直接从官方 GitHub 地址克隆，**没有使用第三方镜像**。服务器无法直连 GitHub，走的是 AutoDL 提供的 HTTP 代理（`/etc/network_turbo`）；代理只转发 TLS 连接，git 仍对 `github.com` 做证书校验。git 的对象哈希本身保证了检出内容与该 commit 一致。
- 克隆中途遇到过代理返回 503，重试后成功；每次访问的地址和时间记录在 `network_access.log`。
- 交叉核对：`unitraj_screen_v2/source/` 里此前保存的 5 个源文件，与本次检出的对应文件 SHA256 逐一相同（`base_dataset.py`、`common_utils.py`、ScenarioNet 的 `converter/utils.py`、`converter/nuplan/utils.py`、`converter/nuplan/type.py`）。
- 说明：UniTraj 仓库自带少量 nuScenes 示例数据（`unitraj/data_samples/`）和 EMP、MAE 的预训练权重，它们随 git 克隆一并落盘，属于仓库内容，不是另行下载的数据集。MetaDrive 没有克隆（ScenarioNet 只要求 `metadrive-simulator>=0.4.1.2`，未固定版本）。
- 仓库位置：`/root/autodl-tmp/autobot_readonly_v1/repos/`。

---

## 1. 推理时能否传入自定义 agent 集合【最优先】

**能。**

### 截断在哪里

`unitraj/datasets/base_dataset.py::get_agent_data`（535–648 行）：

- 先丢掉过去 21 帧全无效的对象（`valid_past_mask`）。
- `object_dist_to_center` = 各对象在**最后一个历史帧（即当前帧）**到目标对象的平面距离；当前帧无效的对象距离记为 1e10。
- `topk_idxs = argsort(距离)[:, :max_num_agents]`，然后对 `obj_trajs_data / mask / pos / last_pos / future_state / future_mask` 逐一 `take_along_axis`，不足的用 0 补到 `max_num_agents`。
- `track_index_to_predict_new` 直接置 0：代码假定目标对象距离为 0、排序后必在第 0 位。

这一步在数据集构建时执行，结果写入 h5 缓存（`process_data_chunk`），推理时 dataloader 只读缓存。

### AutoBot 实际用到的输入

`unitraj/models/autobot/autobot.py::AutoBotEgo.forward`（约 385–405 行）只取：

- `obj_trajs[..., :2]`（x、y）和 `obj_trajs_mask`；
- `track_index_to_predict`（用来从 `obj_trajs` 里取出目标对象那一行作为 `ego_in`）；
- `map_polylines[..., :2]` 和 `map_polylines_mask`。

`forward` 末尾总会调用 `get_loss`，因此还需要 `center_gt_trajs`、`center_gt_trajs_mask`、`center_gt_final_valid_idx` 三个张量存在（推理时可给真值或占位值）。类型、尺寸、朝向、速度等其余 37 维虽然在 `obj_trajs` 里，但 AutoBot 不读（`k_attr=2`）。

### 三个可接入的位置

| 方式 | 接入点 | 需要改动 | 备注 |
|---|---|---|---|
| A. 场景层 | 在 `preprocess` 之前改 ScenarioDescription 的 `tracks` 字典，只留想要的 agent | 不改 UniTraj 代码，写场景文件或在内存里改 | Top-K 仍会在留下的集合内按当前距离排序；留下的数量 ≤ 15（含目标）时集合即确定 |
| B. 数据集层 | 子类化 `AutoBotDataset`，重写 `get_agent_data`，用自定义下标替换 `topk_idxs` | 新增一个子类；`datasets/__init__.py` 的注册表里加一项或直接实例化 | 需要把 `track_infos['object_id']` 传进去才能按 ID 选 |
| C. 张量层 | 推理时直接构造 `batch['input_dict']` | 不改仓库代码，自己写组装函数 | 最直接；需自己保证与训练时的预处理一致 |

三种方式都要注意 h5 缓存：缓存按“数据集名 + phase”存放，自定义集合要么用独立缓存目录，要么绕过缓存。

### 对归一化、mask、目标位置的影响（按代码判断）

- **归一化不受影响。** 坐标以目标对象当前帧的位置和朝向为原点（`transform_trajs_to_center_coords`），地图也以它为中心（另有 `center_offset_of_map`）。这些只取决于目标对象，与选哪些邻居无关。没有按数据统计的均值方差归一化。
- **mask**：每个 agent、每帧一个有效位；补位槽 mask 全 0。自定义集合只要按同样规则给 mask 即可。
- **目标对象的位置**：必须满足 `track_index_to_predict` 指向目标所在槽（原流程恒为 0）。注意模型内部是把 `ego_in` 与**全部** `obj_trajs` 拼接（`_forward` 中 `torch.cat((ego_tensor.unsqueeze(2), _agents_tensor), dim=2)`），所以目标对象会出现两次：第 0 个 token 和 `obj_trajs` 里它自己的那一槽。自定义集合应保持这一点，即目标对象仍在 `obj_trajs` 中。
- **槽位顺序**：社交注意力（`social_attn_fn`）在 agent 维上没有位置编码，时间维才有（`PositionalEncoding`）。按代码判断，除目标槽外其余槽位的顺序在精确算术下不影响输出。
- **槽位数量**：模型参数里没有与 `max_num_agents` 绑定的形状，agent 数只通过张量形状进入。按代码判断可以喂入不同数量的 agent，但训练时始终是 15 槽。
- `postprocess` 中的 `get_kalman_difficulty`、`get_trajectory_type` 用到 `obj_trajs[0]`，同样假定目标在第 0 槽。
- 若启用 `remove_outliers`，它在截断之后再改 mask（第 5 条）。

## 2. agent 身份与窗口对齐【最优先】

### (a) agent ID

- **保留。** `scenarionet/converter/nuplan/utils.py::extract_traffic`（391–478 行）以 `obj.track_token` 作为 `tracks` 字典的键，并写入 `metadata.object_id` 与 `metadata.nuplan_id`；ego 的键固定为字符串 `"ego"`。
- SF/WF 管线的 `tokens` 是 `str(track_token)`（`extract_agent_feature` 中的 `agent.track_token`），来自同一张 nuPlan 表，所以**同一帧范围内两边可按 token 一一对应**。
- UniTraj 侧：`preprocess` 把键放进 `track_infos['object_id']`，但 `process` 的输出只保留 `center_objects_id`（目标对象）。**经过 `get_agent_data` 后，各槽位对应哪个 token 没有被保存**，需要在自定义组装时把 `topk_idxs`（或自选下标）与 `object_id` 的对应关系一并输出。
- 两边集合的差别（会导致“对应”不是全集相等）：
  - ScenarioNet 收录场景所有帧（含未来帧）中出现过的对象；类型为车辆、行人、自行车、锥桶、路障，其他类型（`get_traffic_obj_type` 返回 None）被整条删除。
  - UniTraj 只要求过去 21 帧里至少一帧有效；SF/WF 要求 2 秒历史基本完整，且只有车辆、行人、自行车，并有 100 条上限。所以 UniTraj 的候选集合更大，SF/WF 的 token 应是它的子集（需实测）。

### (b) 采样频率、场景切分、时间索引

- **频率**：10 Hz。`get_nuplan_scenarios` 设 `scenario_builder.scenario_mapping.subsample_ratio_override=0.5`（DB 为 20 Hz），`convert_nuplan_scenario` 开头断言间隔为 0.1 秒。
- **场景切分**：`scenario_filter=all_scenarios`，即 nuPlan 的**带标签场景**；`expand_scenarios=false`，`remove_invalid_goals=true`，`timestamp_threshold_s=10`（同类型场景的起始时间至少相隔 10 秒）。每个场景的时长和偏移来自 `nuplan_scenario_mapping.yaml`（例如多数类型是 `[15.0, -3.0]`：从标签帧前 3 秒起取 15 秒）；未知类型默认 20 秒、偏移 0。场景 ID = `scenario.scenario_name` = 起始 lidar token（即被打标签的那一帧的 token），输出文件名由它生成。
- **UniTraj 的时间索引**：取场景的第 `starting_frame` 到 `starting_frame + past_len + future_len` 帧（默认 0 到 81），当前帧下标 = `past_len − 1` = 20。即 **当前时刻 = 场景首帧 + (starting_frame + 20) × 0.1 秒**。`starting_frame` 是按数据集（目录）配置的列表，不能按场景设置。
- 一个要留意的实现细节：轨迹帧数不足时，`np.pad(all_state, ((ending_frame − len, 0), (0, 0)))` 是在**前面**补零，会把整条轨迹向后错位。

**怎样把我们的 anchor 对应上**：默认流程的场景起点是标签帧，与 15 秒网格 anchor 无关，直接用默认转换结果无法对齐。可行的做法（按代码判断）是仿照 `data_size_learning_curve_v1/data.py` 第 83 行直接构造 `NuPlanScenario`：`initial_lidar_token` 取 anchor 前 2.0 秒的那一帧，并给一个非空的 `ScenarioExtractionInfo`（时长 ≥ (past_len + future_len) × 0.1 秒、偏移 0、`subsample_ratio=0.5`），再调用 `convert_nuplan_scenario(scenario, version)`。此时 `starting_frame=0` 下第 20 帧就是 anchor。注意 `convert_nuplan_scenario` 会读 `scenario._scenario_extraction_info.__dict__`，所以不能像现有管线那样传 `None`。

**可能对不上的 anchor**：

- 历史帧数差异：SF/WF 用 anchor 之前的 20 帧（−2.0 … −0.1 秒，不含当前帧）；UniTraj 用 21 帧（−2.0 … 0.0 秒，含当前帧）。
- 距 DB 分片起点不足 2.0 秒的 anchor（我们的网格从首帧 +2 秒开始，处在边界上）。
- 距分片终点不足 `future_len` 的 anchor：我们的规则只保证 3 秒未来；若 `future_len` 保持 60（6 秒），靠近末尾的 anchor 没有完整未来，且会触发上面的前补零错位。
- nuPlan 场景按“每隔一行 lidar_pc”取帧，SF/WF 按时间范围取样；DB 中若有丢帧或间隔不匀，两种取法可能落在不同的帧上（此前筛查用过“最近网格误差 ≤ 30 ms”的口径）。
- 需要地图与路径信息：转换会调用 `get_route_roadblock_ids` 与 `extract_map_features`（半径 500 m）；路径修正失败只记日志不中断。

### (c) ego 作为唯一预测目标与坐标系

- **可以。** `only_train_on_ego: True` 时，`preprocess` 把 `tracks_to_predict` 设为只含 `sdc_track_index`（`sdc_id` 即 `"ego"`），类型记为 VEHICLE；`object_type` 配置需包含 `VEHICLE`（默认即是）。默认值是 `False`，此时由 `trajectory_filter` 选出场景内所有合格的车辆、行人、自行车作为目标。
- 坐标系差异：

| | SF/WF | ScenarioNet → UniTraj |
|---|---|---|
| 原点 | anchor 时刻 ego **后轴中心**（`rear_axle`） | 目标对象当前帧的位置；ego 的位置取 `state.waypoint`，按 devkit 代码其几何来自 `car_footprint`（**车体中心**） |
| 朝向 | 旋转使 ego 朝向为 **+y** | 旋转 `−heading`，使目标朝向为 **+x** |
| 场景级平移 | 无 | 先以场景第 0 帧 ego 位置为原点平移（`nuplan_to_metadrive_vector` 只做平移，不翻转坐标轴） |
| ego 速度 | 取自 `dynamic_car_state`（纵向速度、加速度、转向角、角速度） | 由相邻帧位置差 ÷ 0.1 得到；末帧复制前一帧 |
| 其他 agent | 位置、朝向、速度取自标注 | 同样取自标注（box 中心、`velocity`） |

- 原点一个在后轴、一个在车体中心，两者相差一段固定的纵向偏移；这一点是按代码读出的，需实测确认。

### (d) 以后做端到端认证时必须实测核对的项目

1. 按 anchor 自建场景后，UniTraj 第 20 帧的时间戳与 anchor 时间戳逐一相等。
2. 该帧 `tracks` 中的 token 集合与 SF/WF `tokens` 的包含关系；逐 token 的位置、朝向在统一坐标系下的差值。
3. 历史 21 帧与 SF/WF 20 帧在共同时刻上的逐帧一致性（是否同一批 lidar_pc 行）。
4. ego 参考点（后轴或车体中心）及由此带来的固定偏移；ego 速度两种来源的差异。
5. 自定义集合注入后，`track_index_to_predict`、目标重复槽、mask、补位与原流程逐元素一致（先用“自定义集合 = 原 Top-K”做恒等测试）。
6. 换入 agent 后槽位顺序是否影响输出（打乱顺序的数值差）。
7. 3 秒未来的两种对齐方式（第 4 条）下 Top-1 的选取是否一致。
8. 锥桶、路障在 Top-K 中的实际占比，以及它们的历史有效位是否如预期。
9. 靠近分片首尾的 anchor 的处理（前补零是否被触发）。
10. `remove_outliers` 的实际取值及其对 mask 的影响。
11. 确定性：同一输入重复前向、不同批组成下的输出差。
12. 完整磁盘转换 → 缓存 → dataloader 的端到端结果与内存内组装的结果一致（此前筛查只执行了函数体，未认证完整流水线）。

## 3. 训练数据能否按 log 名单选取

- **ScenarioNet 函数层支持白名单。** `get_nuplan_scenarios(data_root, map_root, logs=[...])` 把名单写进 `scenario_filter.log_names`；`logs=None` 时取 `data_root` 目录下全部文件。
- **命令行入口不支持传名单。** `convert_nuplan.py` 只有 `--raw_data_path`（目录）和 `--test`（固定转一个示例 log）。按名单选取的两种做法：建一个只含白名单 DB 的目录，或自己写脚本调用上述函数。
- **没有黑名单参数**，只能用白名单的补集实现。
- log 名是 **DB 分片文件名**（含 `_xxxxx_yyyyy` 后缀），而我们的排除单位是 recording 和 vehicle-day，需要先换算成分片文件名单。
- 转换结果的每个场景在 metadata 里带 `log_name`，`dataset_summary.pkl` 可用于事后核对或再过滤；ScenarioNet 另有 `filter.py`（含 `--id_filter` 按场景 ID 排除）、`split.py`（按序号和数量切分）、`merge.py`。
- **UniTraj 侧没有 log 级过滤**：`train_data_path`、`val_data_path` 是目录列表，`max_data_num` 只限制数量。所以排除必须在转换阶段或通过拆分成不同数据库目录来完成。不要求使用官方 split。

## 4. 预测时域

- 默认值在 `unitraj/configs/config.yaml`：`past_len: 21`（注释 2.1 秒）、`future_len: 60`（6 秒）、`trajectory_sample_interval: 1`。

**方式一：训练时改设 `future_len: 30`**

- 预处理的 `total_steps` 变为 51，场景只需 5.1 秒。
- AutoBot 输出头随之改变：`self.T = config['future_len']`，解码查询 `self.Q` 的形状是 `(T, 1, num_modes, hidden)`。用 60 训练的权重与 30 的模型形状不匹配，不能互相加载。
- `get_kalman_difficulty` 里 2/4/6 秒的下标是写死的（19、39、59），但有有效长度判断，3 秒时后两项为 −1。
- 模态概率按 3 秒的结果训练。

**方式二：保持 `future_len: 60` 训练，评估时截断到前 30 帧**

- 不改模型；评估时对 `predicted_trajectory[:, :, :30]` 与真值前 30 帧另算指标。
- 解码器在时间维上用了因果 mask（`generate_decoder_mask`），按代码判断前 30 步的输出不依赖后 30 个查询。
- 训练数据需要 6 秒未来；我们的窗口只保证 3 秒，训练集与评估窗口的时域要求不同。
- UniTraj 自带的 `log_info` 指标（minADE、minFDE、miss rate、brier_fde）按完整 `future_len` 计算，需要自己另写 3 秒口径。
- 模态概率是按 6 秒的结果训练的，用它选 3 秒的 Top-1 与方式一不等价。

另外，`PositionalEncoding` 的 `max_len = past_len`，`past_len` 也与权重形状绑定。

## 5. remove_outliers

- **取值：未定义。** 全仓库只有 `base_dataset.py` 第 439 行读取 `self.config['remove_outliers']`，`configs/` 下任何 yaml 都没有这个键。
- `train.py`、`evaluation.py` 在合并配置前调用了 `OmegaConf.set_struct(cfg, False)`。读取不存在的键时的行为取决于 OmegaConf 版本（较新的版本会抛异常）。而这段代码位于 `process_data_chunk` 的 `try/except` 内，异常会被吞掉并打印 Warning，该场景被跳过。本次没有运行，以上是按代码判断。实际使用时应显式设定（例如命令行加 `+remove_outliers=false`）。
- **生效位置：在 Top-K 截断之后。** 它在 `process` 中、`get_agent_data` 返回之后执行，只把“当前帧距最近车道点 ≥ 5 m”的非目标槽位的 `obj_trajs_mask` 置 0，不重新选择 agent。代码注释说明这是 FMAE/EMP 预处理里的过滤步骤；实现里用了 `.cuda()`。

## 6. AutoBot 的完整配置

`unitraj/configs/method/autobot.yaml`：

| 项 | 值 | 项 | 值 |
|---|---|---|---|
| model_name | autobot（类 `AutoBotEgo`） | max_num_agents | **15**（含目标对象） |
| num_modes | **6** | map_range | 100 |
| hidden_size | 128 | max_num_roads | 256 |
| num_encoder_layers | 2 | max_points_per_lane | 20 |
| num_decoder_layers | 2 | manually_split_lane | False |
| tx_hidden_size | 384 | max_epochs | 100 |
| tx_num_heads | 16 | learning_rate | 0.00075（Adam，eps 1e-4） |
| dropout | 0.1 | learning_rate_sched | [10, 20, 30, 40, 50]，multistep，γ=0.5 |
| entropy_weight | 40.0 | train_batch_size / eval_batch_size | 128 / 256 |
| kl_weight | 20.0 | grad_clip_norm | 5 |
| use_FDEADE_aux_loss | True | ewc_lambda | 2000 |

全局 `config.yaml` 中相关项：`object_type: ['VEHICLE']`、`only_train_on_ego: False`、`masked_attributes: ['z_axis', 'size']`、`center_offset_of_map: [30.0, 0.0]`、`seed: 42`、`line_type` 六类。

- **输出模态概率：是。** `predicted_probability` 形状 `[B, 6]`，softmax；`predicted_trajectory` 形状 `[B, 6, T, 5]`（μx、μy、σx、σy、ρ）。Top-1 可取概率最大的模态。
- 其他模型的 `max_num_agents`：Wayformer 32、MTR 64、SMART 64、MAE 15、Forecast-MAE 100、EMP 100。

## 7. 推理确定性

现状（`train.py`、`evaluation.py`）：

- 入口处 `torch.set_float32_matmul_precision('medium')`，这会降低 float32 矩阵乘法的精度要求（允许 TF32 一类的加速）。
- `set_seed` 设置了 torch、numpy、random 和 `pl.seed_everything`，但没有启用确定性算法。
- `datasets/common_utils.py::set_random_seed` 里有 `cudnn.deterministic=True`、`cudnn.benchmark=False`，但它是另一个函数，入口脚本没有调用。
- 没有任何地方设置 `torch.use_deterministic_algorithms`、`allow_tf32` 或 `CUBLAS_WORKSPACE_CONFIG`。

要与 SF/WF 现有设置对齐，需要改的地方（按代码判断）：把 `'medium'` 改为 `'highest'`；加 `torch.use_deterministic_algorithms(True)`、两个 `allow_tf32=False`、环境变量 `CUBLAS_WORKSPACE_CONFIG`；`pl.Trainer` 加 `deterministic=True`，或不经 Trainer、直接在 `eval()` + `inference_mode` 下调用模型。评估时 dropout 不生效。预处理里另有 `np.random.shuffle`（受种子控制）和 `remove_outliers` 的 GPU 距离计算。批组成对数值的影响需实测。

## 8. ScenarioNet 转换所需原始文件与静态物体

- **原始文件**：DB 文件和地图（环境变量 `NUPLAN_DATA_ROOT`、`NUPLAN_MAPS_ROOT`）。`documentation/nuplan.rst` 第 45–46 行写明三类数据（Sensor、Map、Split）中只用后两类，**不需要传感器数据**。
- **静态物体**：
  - 类型映射（`converter/nuplan/type.py`）：`TRAFFIC_CONE → MetaDriveType.TRAFFIC_CONE`，`BARRIER → MetaDriveType.TRAFFIC_BARRIER`；其他 nuPlan 类型返回 None，整条轨迹被删除。
  - 状态：在出现的帧上 `valid=1`，有位置、朝向（box 中心朝向）和长宽高；速度恒为 (0, 0)（devkit `static_object.py` 第 23 行）。所以历史是“有效”的，尺寸和朝向都有。
  - **在 UniTraj 中的类型编码**：`datasets/types.py` 的 `object_type` 只定义了 UNSET=0、VEHICLE=1、PEDESTRIAN=2、CYCLIST=3、OTHER=4，并包了一层默认值为 0 的 `defaultdict`。锥桶和路障不在其中，**编码为 0**，类型 one-hot 全零。它们仍留在 `obj_trajs` 里，会参与 Top-K 并占用槽位（此前筛查的 5 个窗口中已见到 type 0 被选入）。AutoBot 只读 x、y 和 mask，所以在模型输入里与其他 agent 没有区别。`trajectory_filter` 不会把它们选为预测目标。

## 9. 训练数据量与算力（只记录文档所写）

- 这个 commit 的 README 和配置文件**没有写** nuPlan 上训练用多少数据、需要多少算力，也没有训练时长或 GPU 数量的说明。
- 能找到的相关表述只有 issue #52（2025-05-10）：提问者引述论文“训练使用 10K 样本”，作者回复“Yes, that's correct”；同一 issue 中作者说明跨城市评估需要自己从 nuPlan 训练集切出按城市的子集。提问原文在本次抓取中被截断，10K 的确切范围没有核实。
- 配置默认值：`max_epochs: 100`、`train_batch_size: 128`。

## 10. 简单基线

- `models/` 下注册的模型只有 autobot、wayformer、MTR、MAE、forecast（Forecast-MAE）、EMP、SMART，**没有匀速模型或简单 MLP 基线**。
- 可作参照的只有 `datasets/common_utils.py` 里的 Kalman 滤波外推（`estimate_kalman_filter`），`get_kalman_difficulty` 用它计算每个样本在 2、4、6 秒的外推误差并作为“难度”记录。它是数据分析用的量，不是可训练或可评估的模型条目。

## 11. 公开 checkpoint

- README：没有 checkpoint 下载链接。
- Releases：0 个（GitHub API）。
- 仓库内自带权重只有 `models/emp/pretrained_weights/empd.ckpt`、`empm.ckpt` 和 `models/fmae/pretrained_weights/mae_pretrain.ckpt`，**没有 AutoBot 的权重**。
- Issues：#17“Pretrained checkpoints”（2024-08），作者回复因 Waymo 许可限制暂不能公开；#5（2024-04）作者称代码稳定后计划发布部分 checkpoint；另有 #70“SMART Checkpoint”、#73（MTR checkpoint 与配置的澄清）两个未关闭的 issue，本次未读正文。
- 检索范围：关键词 checkpoint（13 条）和 nuplan（2 条）；关键词 pretrained 的那次 API 请求返回内容无法解析，未重试。

## 12. 现有 184D 特征的兼容性审计

依据：`cross_backbone/features.py`、`legacy_core.py::future_features`、`dev_acquisition.py::present`、`skill_context_selector_v2/motion.py::predict` 及其 DESIGN 文档。四个问题：(a) 静态物体能否算出数值；(b) 历史不完整的候选能否算出；(c) 是否符合原语义、前端训练时是否见过；(d) 是否依赖 SF/WF 特有的预处理。

| 列 | 内容 | (a) 静态物体 | (b) 历史不完整 | (c) 语义与训练覆盖 | (d) 对 SF/WF 预处理的依赖 |
|---|---|---|---|---|---|
| 0–4 | 名次与数量：(o+1)/K、(i+1)/N、(i−o)/N、N/100、(N−K)/100 | 能 | 能 | 数值范围会变：AutoBot 的非目标槽为 14，纳入静态物体后 N 变大 | **强依赖**：名次是“历史最小距离”顺序，UniTraj 是“当前距离”；K、N 的定义不同 |
| 5–68 | 历史 16 维的配对（换出、换入、差、绝对差） | **不能**：`valid_rows` 要求类型 one-hot 恰有一位为 1，静态物体没有对应类别，会触发 `require(len(a) >= 2)` 失败 | 有效帧 < 2 时**不能**（同一断言）；≥ 2 帧可算，但均值类统计的含义变化 | “有效帧比例”“历史时长”两维在现有数据中恒为 1 和约 1.9 秒，selector 没见过其他取值；类别 one-hot 只有三类 | 依赖 20 帧、10 Hz、ego 朝向 +y 的坐标系；速度标量取自标注 |
| 69–84 | Top-K 的历史 16 维均值 | 同上（任一成员算不出则整项算不出） | 同上 | 同上 | 同上，且依赖 Top-K 的定义 |
| 85–87 | ego 末帧第 3、4、6 列（纵向速度、纵向加速度、角速度） | 不涉及 | 不涉及 | 符合原语义 | **依赖** SF/WF 的 ego 行；ScenarioNet 的 ego 没有加速度和角速度通道（角速度可由朝向差得到），速度是位置差分 |
| 88–119 | 当前 8 维的配对：x、y、vx、vy、sin/cos 朝向、是否在跟踪、是否车辆 | 能（速度 0，车辆标志 0） | 当前帧存在即可；当前帧不存在时现有代码用末两帧历史外推 | “未在跟踪”在现有数据中不到 1%；静态物体从未出现 | 依赖坐标系；“是否车辆”是二值，不能区分锥桶、路障 |
| 120–183 | donor 预测的未来 16 维配对：6 个时刻到 ego 的距离及变化、最小距离及时刻、最大接近量、末时刻横向偏移 | 取决于历史特征能否算出；非车辆走匀速回退分支（`motion.py::predict`：非“在跟踪的车辆”保留 CV 回退） | 取决于上游历史输入；不完整历史下前端的输入特征含义变化 | **前端没见过**：donor 只用“当前可见、未来 30 步完整的车辆”监督，训练数据是旧 Val100 日志；VAE 来自 ego 轨迹 | 依赖 20 帧历史时刻（`history_times`）、3 秒/30 帧时域、ego 匀速外推、坐标系（横向 = x） |

**需要新增处理规则的列**（只列出，不写规则）：

- 5–68、69–84：静态物体的类别表示与历史统计；有效帧 < 2 的候选；“有效帧比例”“历史时长”在不完整历史下的取值；21 帧与 20 帧的差异。
- 0–4：名次的定义（历史最小距离或当前距离）以及 K、N 的口径。
- 85–87：ego 加速度和角速度的来源。
- 88–119：静态物体的“是否车辆”“是否在跟踪”取值；坐标轴朝向的换算。
- 120–183：静态物体和不完整历史候选的未来描述（回退分支的适用性）；前端对未见类别的外推。

## 13. 环境兼容（只列出，未安装）

| 项 | UniTraj / ScenarioNet / devkit 的要求 | 服务器 `envs/confirmation`（`envs/skillformer` 相同） |
|---|---|---|
| Python | UniTraj README：`conda create -n unitraj python=3.9`；ScenarioNet `>=3.8`；devkit `>=3.9` | 3.9.25 |
| PyTorch | `torch`（未固定版本） | 2.7.1+cu118 |
| pytorch-lightning | 未固定版本 | 2.6.0 |
| hydra-core / omegaconf | 需要 | **缺失** |
| h5py | 需要（缓存格式） | **缺失** |
| scenarionet / metadrive-simulator | 需要（`metadrive-simulator>=0.4.1.2`） | **缺失** |
| wandb、easydict、timm、natten、av2、panda3d-simplepbr==0.10 | 需要 | **缺失**（panda3d 未检查） |
| einops、scikit-learn | 需要 | 0.8.2、1.6.1 |
| geopandas | ScenarioNet 要求 `<1.0` | 1.0.1（**不满足**） |
| numpy | ScenarioNet `>=1.23.0`；devkit 的 requirements 固定 `1.23.4` | 2.0.2 |
| shapely | 需要 | 2.0.7 |
| nuplan-devkit | 需要 | 已安装（版本号未暴露） |
| CUDA 扩展 | `setup.py develop` 会编译 MTR 的 knn 与 attention 两个 CUDA 扩展，需要编译器和 CUDA 工具链 | 未检查 |

GPU 驱动 595.71.05，RTX 4090。base conda（`/root/miniconda3`）没有安装 torch。

---

## 读取的文件清单

逐文件路径与 SHA256 见 `files_read.csv`。分三部分：

- 三个仓库中本次阅读的源码与文档（UniTraj 的 `base_dataset.py`、`common_utils.py`、`types.py`、`autobot.py`、`base_model.py`、`train.py`、`evaluation.py`、`utils/utils.py`、各 yaml、README、requirements、setup.py；ScenarioNet 的 `convert_nuplan.py`、`converter/nuplan/utils.py`、`type.py`、`converter/utils.py`、`split.py`、`filter.py`、`merge.py`、`setup.py`、`documentation/nuplan.rst`；devkit 的 `nuplan_scenario.py`、`nuplan_scenario_utils.py`、`nuplan_scenario_filter_utils.py`、`ego_state.py`、`static_object.py`、场景映射与过滤的 yaml）。
- 服务器上已有的材料：`unitraj_screen_v2` 的协议、注册、报告与源码快照；184D 相关的 `features.py`、`legacy_core.py`、`dev_acquisition.py`、`adapters.py`、`motion.py`、`motion_protocol.json`、`skill_context_selector_v2/DESIGN.md`。
- 联网访问记录：`network_access.log`（git 克隆与检出、GitHub API 的 releases 与 issues 查询）。

本目录文件：`report.md`、`files_read.csv`、`network_access.log`、`repos/`（三个仓库及重试脚本与日志）。
