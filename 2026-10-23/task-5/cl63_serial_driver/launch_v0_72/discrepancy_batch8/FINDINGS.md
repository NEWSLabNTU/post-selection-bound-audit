# CL v0.73 第 8 批目标分歧只读核查

本文件只记录观测事实，每项标注 **已核 / 未找到 / 无法判断**，不提方案，也不下定性结论。

## 约定

**时间**
- 一律使用服务器时间，时区 **CST（Asia/Taipei，UTC+08:00）**，下文写作“服务器 CST”。
- 时区依据：本次 SSH 读到 `/etc/timezone` = `Asia/Taipei`，`date` = `2026-10-28T10:06:30 CST +0800`。
- 同一次读取还记录到：服务器 `timedatectl` 为 `NTP=no`、`NTPSynchronized=no`，`RTCTimeUSec` 比系统时间快 80 s。
- 时钟偏差：三次 SSH 推算的区间一致，本机时钟比服务器时钟快 235.35–236.17 s。
- 只有本机时间的事件，按该区间换算成服务器 CST，并标“≈”。

**缩写**
- `P` = `/mnt/disk1/thsxw/unitraj_av2_v1`。
- `RE` = `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23`。
- 锚点 = `("2021.05.26.17.38.48_veh-47", 1622065746000411)`，scenario_id `ee974e47c43b5421`。

## 0. 本次读取范围与方式

| 项 | 内容 |
|---|---|
| 服务器 | 一次只读 SSH：服务器 CST 2026-10-28 10:06:29–10:08:23，退出码 0，stderr 0 B，stdin SHA `b58075b6…`。脚本见 `evidence\server\` |
| 只读外壳（第三外壳的方式） | `systemd-run --user --scope --unit=h5-cl73-readonly-c5998452 -p MemoryMax=12884901888 -p MemorySwapMax=0 -p TasksMax=64 -p CPUQuota=100% -- unshare --user --map-root-user --mount --pid --fork --mount-proc -- python -B -I supervisor.py /dev/stdin`。supervisor.py 为部署的 `4c741ed7…`。计划经 stdin 传入（plan SHA `39a8e924…`）；`writable_dirs` 为空，没有产物目录 |
| 外壳实测 | Landlock ABI 4，可写规则只有 `/tmp`、`/dev/shm`（命名空间私有 tmpfs）和 `/dev/null`。worker 退出码 0，`ru_oublock` 0，`memory.peak` 1,069,047,808，oom/oom_kill 0，swap 0。退出证明：scope 为 `LoadState=not-found / ActiveState=inactive`，无成员进程，外层 PID 已退出 |
| worker | `worker_v073.py`（SHA `22f0de76…`，与外壳启动行记录的 worker 源码 SHA 相同），以 `python -B -I -c` 运行。实例用部署的 `dev_filter_confirm.native_instance`（`c2751410…`），与 dev 第三外壳同一构造 |
| 本地 | 只读 Task A 代码、缓存与文档，v0.72 已取回的 checker 输出，第 8 批 C 绑定的本地副本 |
| 服务器写入 | 我方脚本没有在服务器磁盘写任何文件。外壳期间 systemd 用户管理器建立并回收了一个 transient scope 单元。worker 的 matplotlib 字体缓存写在命名空间私有 tmpfs（`/tmp/work/mpl`），随命名空间消失 |
| 预检 | 部署代码、UniTraj 两文件、E 写入器、第 8 批 scene_manifest 与 dataset_mapping、该场景文件，共 8 个 SHA 全部一致，读取前后 stat 稳定 |
| 本地演练 | 外壳机制在 WSL Ubuntu 22.04 演练通过，worker 用合成场景演练通过（`evidence\server\rehearse_*`）。演练发现：对没有 `-wal/-shm` 的 WAL 库用 `mode=ro` 打开，会新建并留下这两个文件。因此本次生产账本文件改用 `mode=ro&immutable=1`（后果见 §3.3） |

---

## 1. 服务器侧

### 1.1 场景文件 — 已核

- **路径**：`P/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/scenes/recordings/000020/scenarios/sd_nuplan_v1.1_ee974e47c43b5421.pkl`。
  - 来自第 8 批 `scene_manifest.json`（`9f7c9ac3…`）。
  - `dataset_mapping.pkl`（`a668c94d…`）中的相对目录为 `../recordings/000020/scenarios`，规范化后与清单路径相同，且不含链接。
- **SHA**：`107a84ba222a294792b9addb50a3776e3f789924207db7142ec9f90f51f9bea0`，与清单一致。读前读后 inode、大小、mtime 相同。
- **读取函数**：`scenarionet.common_utils.read_scenario`，与写入器 native 路径相同。

### 1.2 场景中的 ego — 已核

| 字段 | 值 |
|---|---|
| `metadata.sdc_id` | `ego` |
| `metadata` 是否含 `tracks_to_predict` | 不含，因此 preprocess 走调用 `trajectory_filter` 的分支（base_dataset c190bd89 第 324–325 行） |
| `metadata.scenario_type` / `sample_rate` | `registered_anchor_81` / `0.1` |
| `metadata.ts` | 81 个值，0.0 到 8.0，步长 0.1；第 20 个（零起）为 `2.0` |
| ego `type` | `VEHICLE`；ego `metadata` 为 `nuplan_id 'ego'`、`nuplan_type 7`、`track_length 81` |
| `state.position` | dtype `float64`，shape `(81, 3)`。第 0 帧为 `(0.0, 0.0, 0.0)`，z 列全为 0.0；第 20 帧 `(-0.5286707158666104, -0.07923057256266475, 0.0)`；第 80 帧 `(-1.8384260861203074, -0.8990123374387622, 0.0)`。81 帧原值见 `evidence\server\worker_stdout.json` 的 `scene.ego.position` |
| `state.valid` | dtype `float64`，shape `(81,)`，81 帧全为 `1.0` |
| 其余 state 字段 | heading `float64 (81,)`；length/width/height `float64 (81,1)`；velocity `float64 (81,2)` |
| track 总数 | 94；`tracks` 与 `metadata.object_summary` 的键顺序相同（ego 在第 79 位，零起） |

### 1.3 MetaDrive `get_object_summary`（绑定版本）— 已核

服务器导入的模块为 `P/repos/MetaDrive/metadrive/scenario/scenario_description.py`，SHA `f4b440f4…`，与绑定一致；函数起于第 349 行。

| 量（ego） | 场景中存储的 `object_summary` | 用绑定函数重算 |
|---|---|---|
| `valid_length` | 81 | 81 |
| `track_length` | 81 | 81 |
| `moving_distance` | `2.1571641685245444`（hex `0x1.141df499f53dep+1`） | `2.1571641685245444`（hex `0x1.141df499f53dep+1`） |

补充：
- 对 position 的 float64 副本重算，结果相同（本身就是 float64）。
- 94 个 track 中，存储值与重算值有差的只有 2 个 PEDESTRIAN（`6860fdf18f095ce5`、`7c4e901314535940`），差 1 个末位（hex 尾数 `…e`/`…f`、`…b`/`…c`）。
- 本地按第 1.2 节的 81 帧原值累加相邻 xy 距离，结果为 `2.1571641685245444`。首尾两点的直线距离为 `2.0464685819710837`。

### 1.4 冻结 `trajectory_filter` 对 ego 的判定 — 已核

- **调用的代码**：服务器 `…/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py`，SHA `c190bd89…`。函数源码在第 993–1033 行，源码段 SHA `c73174f4…`，与本地 c190bd89 副本第 993–1033 行逐字节相同。
- **调用方式**：经 `preprocess` 调用，配置为 `past_len 21`、`future_len 60`、`trajectory_sample_interval 1`、`only_train_on_ego False`、`object_type ['VEHICLE']`。
- **输入**：`current_time_index` = 20（preprocess 第 315 行 `past_len - 1`），`trajs` 为 `float64 (94, 81, 10)`。逐行枚举顺序与 `track_infos.object_id` 相同。

**ego 的逐分支判定值**（按函数内顺序；ego 枚举位 79，对应 `trajs` 第 79 行，即 ego 本身）：

| 分支（行号） | 原文 | ego 值 | 结果 |
|---|---|---|---|
| 类型（1004） | `if type not in ['VEHICLE', 'PEDESTRIAN', 'CYCLIST']: continue` | `VEHICLE` | 不排除 |
| 有效比例（1005–1006） | `valid_ratio = v['valid_length']/v['track_length']`；`if valid_ratio < 0.5: continue` | 81/81 = `1.0`；运算符 `<` | 不排除 |
| 位移（1007–1008） | `if moving_distance < 2.0 and type=='VEHICLE': continue` | `2.1571641685245444`；运算符 `<`，阈值 `2.0` | 不排除 |
| 锚点帧有效（1009–1010） | `is_valid_at_m = validity[current_idx]>0`；`if not is_valid_at_m: continue` | `validity[20]` = `1.0`；运算符 `>` | 不排除 |

- **结果**：四个排除分支都没有命中，ego 入选（`tracks_to_preidct['ego']`）。
- **核对**：按分支重建的入选集合与冻结函数的实际返回相同。
- **dev 判定交叉核对**：部署的 `dev_filter_confirm.confirm_scene` 对同一场景判为 `EGO_KEPT`，过滤器返回 32 个。

### 1.5 全部 track 的过滤结果与 H5 实际目标集合 — 已核

- **过滤器返回**：32 个 track，其中 `object_type == 'VEHICLE'` 的 11 个：
  `092d1c6bdd9e55af, 284bdbc6cbf05217, 28b79f517ff85cc7, 3982f29eb959573f, 3f2302908540598f, 60d48229d7115902, 6e7219433a2c531d, ad6d399405f05f6e, bc86f41945965781, ego, f1edfe59df56529f`。
- **与 H5 实际目标对照**：checker 输出（v0.72 取回的 `checker.stdout.json`，`d4b65d10…`）的 `identity_count_table` 中，该锚点有 11 行，实际值都为 1，正是上面 11 个 id。
  - 期望值：10 个车辆 id 为 1，`ego` 为 0。
  - 结论层面的观测：过滤器的 VEHICLE 输出与 H5 实际集合逐一相同。
- 其余 21 个返回项为 PEDESTRIAN/CYCLIST 类，在模型 `object_type ['VEHICLE']` 一层不作为训练目标。逐 track 明细见 `evidence\local\per_track_scene_vs_A.json`。

---

## 2. 本地侧（A 链）

所用文件及 SHA：
- `RE\task_A\code\eligibility_v1_0_1.py`（`0de57301…`）
- `scan_training_candidates_v1_0_1.py`（`3f8d6b75…`）
- `scan_training_candidates_v1_0_2.py`（`c81c59b0…`）
- A 绑定的 base_dataset `dbb15c61…`（本地副本 `D:\Codex\2026-10-07\…\unitraj_source_review_v1\unitraj\unitraj\datasets\base_dataset.py`）
- MetaDrive `scenario_description.py` 本地副本（`f4b440f4…`）

### 2.1 A 对 ego 的资格计算 — 已核

**运行版本**：全量产物 `outputs\full_v1_0_2_final\` 的 `run_result.json` schema 为 `task-a-training-census-v1.0.2-run`。v1.0.2 第 22 行 `import scan_training_candidates_v1_0_1 as base`；第 201、203 行调用 `base.load_frame_payloads`、`base.scenario_for_window`；第 319 行导入 `training_target_eligibility`。也就是说，资格计算的代码就是下面列出的 v1.0.1 代码。

| 项 | A 的做法（引用行号） |
|---|---|
| 位置来源 | 表 `ego_pose`，字段 `x, y, z`；以 `lidar_pc.ego_pose_token` 关联（scan v1.0.1 第 220–224 行：`SELECT lp.token AS lp_token,ep.x,ep.y,ep.z FROM lidar_pc lp JOIN ego_pose ep ON ep.token=lp.ego_pose_token WHERE lp.token IN (…)`） |
| 帧集合 | lidar 通道 `MergedPointCloud` 的 `lidar_pc` 行，按 `timestamp,token` 排序（第 101–107 行）；名义格点 25 ms 内取最近观测（第 146 行，`HALF_US = 25_000`）；`raw = obs[idx - 40:idx + 121]`，即 161 行原生观测，间隔检查 `2*|gap-50000| > 50000` 为不合格（第 166–168 行）；`sampled = raw[::2]` 得 81 帧，要求 `sampled[20]` 为锚点（第 172–173 行）。每帧取对应 lidar_pc token 的 `ego_pose` |
| 轨迹构造 | `ego_pos = np.asarray([ego[t] for t in window["model_tokens"]], dtype=np.float64)`；ego `type "VEHICLE"`，`valid` 为 `np.ones(n, dtype=np.int8)`（第 264–265 行） |
| dtype | position `float64`，shape `(81, 3)`；valid `int8` |
| 位移定义 | `SD.get_object_summary(scenario["tracks"][object_id], object_id)`（eligibility 第 113–116 行）。MetaDrive 第 363–365 行：`valid_track = track[np.where(state_dict["valid"].astype(int))][..., :2]`；`distance = float(sum(np.linalg.norm(valid_track[i] - valid_track[i + 1]) for i in range(valid_track.shape[0] - 1)))`。即相邻有效点的 xy 欧氏距离累加 |
| 有效比例 | 同一 summary 的 `valid_length / track_length` |
| 过滤器与运算符 | `BaseDataset.trajectory_filter(proxy, data)`（eligibility 第 155 行），base_dataset `dbb15c61` 第 991–1031 行。该函数体与 c190bd89 第 993–1033 行逐行相同（diff 无输出），分支为：`type not in […]`；`valid_ratio < 0.5`（第 1004 行）；`moving_distance < 2.0 and type=='VEHICLE'`（第 1006 行）；`validity[current_idx]>0`（第 1007 行） |
| current_idx | `WINDOW_CONFIG["training_anchor_index"]` = 20（eligibility 第 136 行） |
| 模型类型筛选 | `record["object_type"] in selected_object_types`，取 `("VEHICLE",)`（第 158 行） |
| 诊断原因 | `audit_training_exclusions`（第 175–214 行）只做解释，使用同样的 `< 0.5` 与 `< 2.0`（第 193、195 行）；USAGE 第 12 行写明它不参与资格决定 |

### 2.2 A 缓存中该锚点的 ego 记录 — 已核

**`target_exclusions_2s.csv.gz`**（`c68bc38a…`）有该锚点 ego 的排除行，原样如下：

```
recording_id=2021.05.26.17.38.48_veh-47, actual_anchor_timestamp_us=1622065746000411, track_id=ego,
object_type=VEHICLE, all_reasons_json=["trajectory_filter_vehicle_moving_distance_lt_2m"],
valid_length=81, track_length=81, moving_distance_m=1.746163617828528, anchor_valid=1, future_valid_frames=60
```

`moving_distance_m` 由 scan v1.0.1 第 445 行以 `format(…, ".17g")` 写出。

**`eligibility_cache_2s.csv.gz`**（`1e9633ea…`）中该锚点的记录：
- 字段：`anchor_eligible=1`，`eligible_vehicle_target_count=10`，`eligible_vehicle_track_ids_json` 为 10 个 id，不含 `ego`；
- 标识：`source_row_index=9206`，`model_timestamps_sha256=4bd6a27f…`，`cache_key=6813f678…`；
- 该缓存本身不含位移或排除原因，位移只在排除明细文件中。

**A 缓存与场景的逐 track 对照**：该锚点 A 共 94 个 track（84 个排除行 + 10 个入选），id 集合与场景的 94 个相同。
- 84 个两边都有位移值的 track 中，83 个差值不超过 4.4e-16，valid_length、track_length 和判定分支逐一一致。
- 唯一差异是 `ego`：场景 `2.1571641685245444`，A `1.746163617828528`，差 `0.4110005506960164`。
- 目标成员资格不一致的 track 只有 `ego`。明细见 `evidence\local\per_track_scene_vs_A.json`。

### 2.3 两条链并列表 — 已核（差异逐项标出）

| 项 | A 链（`eligible_vehicle_track_ids_json`） | 写入链（H5 / checker 实际） | 相同？ |
|---|---|---|---|
| 位置来源 | nuPlan DB 表 `ego_pose` 的 `x,y,z`，经 `lidar_pc.ego_pose_token` 关联 81 个模型帧 token | C 转换写入的场景文件 `tracks['ego']['state']['position']`（第 0 帧为原点，z 全 0）。C 转换取用的上游表与字段**未核**（不在本任务读取范围） | **不同** |
| dtype | `float64 (81,3)` | `float64 (81,3)` | 相同 |
| 帧集合 | `MergedPointCloud` lidar_pc 序列以锚点为第 40 行，取 `[-40,+120]` 隔一取一的 81 帧；时间戳 SHA `4bd6a27f…` | 场景 `ts` 只给相对秒 0.0–8.0，不含绝对时间戳；C 绑定行 `expected_timestamps_sha256` 为 `4bd6a27f…`，与 A 相同。场景内的 ego 帧与 A 帧是否逐帧同源，**无法判断**（场景无绝对时间，本任务不读 DB） | 绑定值相同；逐帧同源无法判断 |
| 位移定义 | MetaDrive `get_object_summary`：有效点 xy 相邻欧氏距离累加 | 同一函数（f4b440f4），场景存储值与服务器重算值相同 | 相同 |
| 位移值 | `1.746163617828528` | `2.1571641685245444` | **不同**（差 0.4110005506960164） |
| 有效比例 | 81/81 = 1.0 | 81/81 = 1.0 | 相同 |
| 阈值与运算符 | `moving_distance < 2.0`（排除）；`valid_ratio < 0.5`；`validity[20] > 0` | 同（同一函数体） | 相同 |
| current_idx 有效性 | 第 20 帧有效（`anchor_valid=1`） | 第 20 帧 `valid` 为 1.0 | 相同 |
| 判定结果 | 位移分支排除（`trajectory_filter_vehicle_moving_distance_lt_2m`） | 四个分支都不命中，入选 | **不同** |

两条链除数值精度外**并非**逐项相同：“位置来源”一项不同，位移值的差（0.411 m）远大于浮点末位。按本任务要求，本文件不下“只是边界差”的结论。

---

## 3. 三项盘点

### 3.1 暴露面 — 部分已核，部分无法统计

脚本 `evidence\local\ego_exposure_count.py` 只读 A 的冻结产物，三个输入 SHA 都已核，结果在 `ego_exposure_count.json`。

**A 缓存只对被排除的 track 存位移**（scan v1.0.1 第 436–448 行只写 `diagnostic_exclusions`），入选的 ego 没有存储值。

| 范围 | 锚点 | ego 入选 A | ego 未入选 A（都有排除行，原因全为 `…moving_distance_lt_2m`） | 其中位移在 [1.8, 2.0) m | 在 [2.0, 2.2] m |
|---|---:|---:|---:|---:|---|
| 训练 2 秒名单（`355221cd…`） | 69,149 | 51,808 | 17,341 | **162**（全部被 A 判为不合格） | 无法统计：入选 ego 的位移未存 |
| 其中第 8 批 | 3,617 | 2,701 | 916 | 6 | 无法统计（同上） |

- 未入选 ego 的位移范围：训练名单为 0.0011203999350919366 – 1.9982974612197932 m，第 8 批为 0.0013046778950841509 – 1.9691414852243014 m。
- 本锚点 A 值为 1.746163617828528，不在 [1.8, 2.2] 内。
- 所以“ego 位移落在 [1.8, 2.2] m 的锚点数”只能统计到 A 判为不合格的 [1.8, 2.0) 部分，共 162 个；[2.0, 2.2] 部分无法统计。
- 写入链（C 场景）的 ego 位移，本任务只读了这一个场景，其余锚点**无法判断**。

### 3.2 条款检索 — 未找到

**检索范围与 SHA**：
- 协议 V1.2 `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`（`9e69eb48…`）
- STAT 补登记 `STAT_INFERENCE_REGISTRATION_V1.md`（`a7cbd822…`）
- Task A `REPORT.md`（`0f3269f6…`）、`docs\USAGE.md`（`a78c56c3…`）、`docs\ERRATUM_2026-10-23_AT_LEAST_ONE_TARGET.md`（`59779de2…`）

**检索词**：`eligible_vehicle_track_ids`、`705,826`/`705826`、不可变、immutable、authoritative、权威、授权集合、成员资格、目标集合、目标成员、`trajectory_filter`、target set、`target_track_ids`；另通读了协议 §1–§2.4 与上述三份 Task A 文件全文。

**结果：未找到**把 A 的目标成员资格（`eligible_vehicle_track_ids_json`，或 2 秒名单 705,826 个目标）规定为不可变约束或授权集合的条款。

相关原文如下，供对照（逐字摘录，不作解释）：

| 文件:行 | 原文 |
|---|---|
| 协议 V1.2:20, 22 | `## 1. 不可变数据边界`；“唯一数据边界为 `split_registration_v2`，禁止复用 v1 名单或临时增删 recording。” |
| 协议 V1.2:51 | “所有模型共享原始锚点清单；模型自身过滤造成的差异另表登记。……” |
| 协议 V1.2:59 | “3. 训练目标为通过冻结 UniTraj `trajectory_filter` 的全部 `VEHICLE`，不只训练 ego；每个目标重新建立其自身坐标系并执行模型原生 agent 选择。” |
| 协议 V1.2:61 | “5. Wayformer 与 AutoBot 使用相同原始训练锚点；每个模型生成其自己的原生缓存，……” |
| 协议 V1.2:75 | “……是否需要新登记，取决于是否要改变已冻结的数据/合格性规则，而不是遇到一个缺失窗口就自动改版。……” |
| STAT 补登记 | 对上述检索词无命中（只有统计设计相关的“冻结/名单”用法，如第 102、234 行，指 v2 名单与确认集，不涉及目标成员） |
| REPORT:48 | 2 秒行：`… | 69,149 | 705,826 | 1,580,936 | train_anchors_stride_02s_cap500.csv.gz | 355221cd… |` |
| REPORT:57 | “AutoBot 与 Wayformer 的目标资格配置相同，因此 2 秒名单对应的精确目标数对两模型均为 705,826；模型容量差异属于后续特征构造，不改变此处资格名单。” |
| REPORT:79 | “……namespace 相同只证明记录绑定到同一资格模块、配置、窗口和源版本身份，不构成对资格计算正确性的重新证明。……” |
| USAGE:12 | “模块不是对资格条件的另写近似：训练入口调用绑定版本的 `ScenarioDescription.get_object_summary()` 与 `BaseDataset.trajectory_filter()`。……” |
| USAGE:27 | “生效资格条件来自生产代码：支持类型；全 81 帧有效比例至少 0.5；VEHICLE 在有效点序列上的累计移动至少 2 m；第 20 帧（锚点）有效；……” |
| USAGE:29 | “AutoBot 与 Wayformer 在上述资格字段上相同，因此发布一套共同名单。……” |
| ERRATUM:3 | “……训练目标取通过现行 UniTraj `trajectory_filter` 的 VEHICLE……该节**没有**写出‘训练锚点须至少有一个合格目标’。” |
| ERRATUM:9 | “……随本任务生成的所有 `train_anchors_stride_*_cap500.csv.gz` 与 `eligibility_cache_2s.csv.gz` 均受此条件约束。……” |
| ERRATUM:21 | “目标自身资格与锚点条件是两层规则：前者逐个 VEHICLE 执行冻结 UniTraj `trajectory_filter`；……” |

**另核（可从文件确认）**：
- A 绑定的 base_dataset 为 `dbb15c61…`（eligibility 第 45 行，USAGE 第 8 行）；
- 写入链用的是 `c190bd89…`。
- 两者的 `trajectory_filter` 函数体逐行相同。全文 diff 只在 `load_data_workers` 一处（dbb15c61 第 65 行对 c190bd89 第 65–67 行）。

### 3.3 第 8 批残留产物现状 — 已核（账本 artifact 行见下）

**产物目录** `P/data/h5/train-s02-batch-0008-autobot-full/`：12 个文件，只列 stat，没有读 H5 内容。

| 文件 | 大小 B | mtime（服务器 CST） |
|---|---:|---|
| `0.h5` | 22,983,657,144 | 2026-10-28 01:55:53 |
| `checker.stderr` | 654 | 02:11:11 |
| `checker.stdout.json` | 4,932,638 | 02:11:11 |
| `checker_plan.json` | 1,484 | 02:02:30 |
| `file_list.pkl` | 15,399,640 | 01:55:53 |
| `full_sample.json` | 1,792,932 | 01:35:19 |
| `gate_report.json` | 1,268 | 02:11:11 |
| `identities.json` | 180,850 | 01:35:19 |
| `native.log` | 3,458,210 | 01:55:53 |
| `provenance.jsonl` | 15,471,682 | 01:55:53 |
| `supervisor_receipt.json` | 7,261 | 02:11:12 |
| `writer_identity.json` | 273 | 01:35:18 |

- 文件名、大小与 mtime 和 v0.72 最终取回（服务器 CST 08:51）逐一相同。

**SHA-256**（只对字节求哈希，不解析内容）：

| 文件 | SHA-256 | 备注 |
|---|---|---|
| `0.h5` | `1ed3a76415789c4c9e6076250f359c291c4a6f20c70e3a0e84342df97b208e68` | 读 92.5 s，读前后 stat 稳定 |
| `provenance.jsonl` | `d56943a1a20d47eeae0d468b12bc44c43c87a115e42e204702c9b5539498ad75` | 与 v0.72 取回值相同 |

**账本状态（RPC `status`，只读）**：token `b7e7505aaaf54087aa1aa77c625496bf` 的记录为：
- `state CLOSED_RESIDUAL`；
- `reserved_bytes 29,266,132,992`，`actual_written_bytes 23,024,943,104`；
- `task_id cl63-train-s02-batch-0008-autobot-full`，`output_root` 为上述目录。
- 全账本非终态记录只有旧 HELD `973eb53b…`，记录总数 2,014。

**账本 artifact 行（SQLite 文件）— 无法判断**
- 用 `mode=ro&immutable=1` 打开 `P/runtime/cross_stage_scheduler_v1/cross_stage_ledger.sqlite3` 的主文件，该 token 的 reservation 行、artifact 行和事件行都查不到。
- 文件时间：主文件 mtime 为服务器 CST 2026-10-26 09:11:26；`-wal` 为 4,148,872 B，mtime 为 2026-10-28 02:11:14.85，即 close_held 的时刻。
- `immutable=1` 不读 WAL，所以这几行是否只在 WAL 中，无法从文件判断。打开前后，主文件、`-wal`、`-shm` 的 stat 都没有变化。

**调度器返回的 artifact 记录**（v0.72 第 8 批 `BATCH_RECEIPT.json` 中 close_held 步骤的返回，取自调度器响应，不是本次读取）：
- `artifact_id b10cc092cc834d278c25f4f6de75e642`，`state CLOSED_RESIDUAL`；
- `committed_residual_bytes 23,024,943,104`，`released_unused_bytes 6,241,189,888`；
- 残留 12 个文件，`tree_state_sha256 096c4181…`，`files_modified_or_deleted false`。
- 按 `cross_stage_ledger.py`（`81af7620…`）第 545–549 行，该行写入 artifacts 表时 `sha256` 为 NULL，`source` 为 `HELD_RESIDUAL_COMMIT`（代码事实）。

---

## 4. 勘误：上次报告（`launch_v0_72\SERIAL_RUN_REPORT.md`）的时间标签

**错误所在**：
- 上次报告中标为“服务器时间 HH:MM”的值（如 16:43:56、17:35:06、“服务器时间 18:11”），都是服务器时钟按 **UTC** 显示的，不是服务器本地时区。服务器时区为 CST（UTC+08:00）。
- 标为“本机 UTC HH:MM”的值（如“本机 UTC 17:48”），来自本机时钟，与服务器时钟不是同一只钟，相差约 235.4–236.2 s。上次报告把两种钟的读数放在了同一条时间线上。

**统一换算为服务器 CST**：

| 上次报告写法 | 来源时钟 | 服务器 CST |
|---|---|---|
| 预检“本机 UTC 16:43:13–16:45:46” | 本机 | ≈ 2026-10-28 00:39:17–00:41:50 |
| 部署启动“本机 UTC 16:47:49–16:47:57” | 本机 | ≈ 00:43:53–00:44:01 |
| 驱动/第 7 批开始“服务器时间 10-27 16:43:56” | 服务器（UTC 显示） | 2026-10-28 00:43:56 |
| 第 7 批结束“17:35:06” | 服务器（UTC 显示） | 01:35:06 |
| 第 1 次轮询“本机 UTC 17:18” | 本机；服务器侧行时间可查 | 01:14:24（服务器行时间） |
| 第 2 次轮询起超时“本机 UTC 17:48” | 本机 | ≈ 01:44:24 |
| 第 8 批 WRITE 结束 / 失败 / 驱动停止“服务器时间 18:11:12 / 18:11:14” | 服务器（UTC 显示） | 02:11:12 / 02:11:14 |
| 第 15 次轮询“次日 00:21” | 本机 | ≈ 08:17:43 |
| 第 16 次轮询“本机 UTC 00:51” | 本机；服务器侧行时间可查 | 08:47:59（服务器行时间） |
| 最终取回“本机 UTC 00:55:26–00:55:28” | 本机；服务器行时间可查 | 08:51:31–08:51:32（服务器行时间） |

**两点补充**：
- 上次报告“服务器时钟比本机慢约 3 分 56 秒”与本次推算的 235.35–236.17 s 一致。
- 本次另外读到服务器 `NTPSynchronized=no`，所以两只钟哪只准，**无法判断**。

---

## 5. 未核与无法判断汇总

- **C 转换中 ego 位置的上游来源**（DB 表与字段）：未核，不在本任务读取范围。
- **场景 ego 帧与 A 帧是否逐帧同源**：无法判断，场景只有相对时间，本任务不读 DB。
- **A 链 81 帧 ego 原始坐标**：A 缓存只存位移，不含逐帧位置，本任务也不读 DB，所以无法逐帧对照。
- **写入链其余锚点的 ego 位移**：无法判断，只读了一个场景。
- **[2.0, 2.2] m 区间的锚点数**：无法统计，A 不存入选 track 的位移。
- **账本 artifact 行**：无法从 SQLite 主文件判断（`immutable=1` 不读 WAL）；调度器在 close_held 时返回的记录见 §3.3。
- **场景 `metadata.ego_vehicle_parameters`、`ego_velocity_convention`、`scenario_extraction_info` 的内容**：这些键存在，但 worker 只记录了标量字段，内容未取。
