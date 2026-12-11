# REPORT CL149：种子 2 的最低可用性门（dev 第一次接触未来真值）

- 派发 `PROMPT_CL149_seed2_usability_gate.md`，SHA 实测 `d0117138a8d4869b49797b4bbda49aaf5fce154d096c5a323815a858f1277202`，与用户消息一致。2026-11-13，+08:00。
- 用户 11-13 的裁定（第一次停下后）：
  - 51 帧时间戳用甲，即 `timestamps_us[k] = actual_anchor_timestamp_us + round((ts[k] − ts[20]) × 10⁶)`，k = 0..50；
  - 场景与窗口的对应只取自 cache_v2 所用的带登记 SHA 的映射；
  - 报告掩码逐窗核对；
  - 把时间戳的做法登记为偏离；
  - `vehicle_id` 与 `date` 按既有规则从登记的 `vehicle_day` 拆分。
- 远程调用：#58（A1）、#59（A2）、#60（取回结果），都经记录包装器，只连了 241。

## 结论

**最低可用性门：通过。** 两项比较都可计算；日均差的均值都 < 0，双侧 95% 区间上界都 < 0。按派发，到此停下，不做任何后续步骤，等用户裁定。

| 比较 | vehicle-day 数 | 日均差的均值（mm） | 双侧 95% 区间上界（mm） | 可计算 | 通过 |
|---|---|---|---|---|---|
| Top-1 ADE：模型 − 常速度参照 | 40 | **−351.20** | **−283.56** | 是 | **是** |
| minADE@6：模型 − K=6 参照 | 40 | **−364.17** | **−319.55** | 是 | **是** |

- bootstrap：配对 vehicle-day、不分层、10,000 次、PCG64 种子 20261021、百分位法，上界取下标 9749（ceil(0.975·10000) − 1），由 `ego_scorer.minimum_usability_gate` 计算。

## 1. 允许输出的各项（派发 §5）

**覆盖**
- 评估名单 795 个窗口，即 dev 窗口名单中 recording 属于 matched 40 条的全部窗口；
- H5 有记录 795 个，覆盖缺口 0；
- 不在名单里的记录 0 个。

**共同子集**
- 795 个窗口、40 个 vehicle-day、40 条 recording；
- 被排除 0 个（两个参照都可用的有 795 个；参照不可用的原因计数为空；参照的速度对滞后都为 0 帧；没有零速度窗口）。

**共同子集上的日等权均值**（窗口 → recording → vehicle-day 三级聚合，由 `score` 计算）

| 量 | 值（mm） |
|---|---|
| 模型 Top-1 ADE | 309.16 |
| 常速度 ADE | 660.36 |
| 模型 minADE@6 | 121.00 |
| K=6 参照 minADE@6 | 485.18 |

**全部已评分窗口**（795 个，与共同子集相同）

| 量 | 值（mm） |
|---|---|
| 模型 Top-1 ADE | 309.16 |
| 模型 minADE@6 | 121.00 |
| 模型 FDE（最后一个有效评分帧） | 804.95 |

- 没有计算、打印或保存任何动作（删除、替换、D、H、W 等）的损失或收益。账本里 S0 以外的行没有用于计算。

## 2. 掩码核对（用户附加要求 2）

- `score` 逐窗比较两样东西：资格函数由场景 ego 的 51 帧 `state.valid` 算出的 30 帧评分掩码，与 H5 的 `center_gt_trajs_mask` 前 30 帧。结果 `mask_checks`：`checked` **795**，`all_equal` **True**，即 **795/795 个窗口相同**，没有不同的窗口。
- 资格函数给出的 30 帧评分掩码在 795 个窗口上全部有效（A1 已核），所以 `score` 没有抛出 `ScoringStopped`。

## 3. 阶段 A1（不读真值）

**入口脚本** `cl149_gate.py`（`3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8`），新文件，不改任何已有工具。它组装 `score` 的四个映射后直接调用 `score`，没有复制其中的公式。
- `eval_list`：登记的 dev 窗口名单（`dev_targets_ego.csv.gz`，`b8437ddb…`）中 recording 属于 matched 名单（`fcbe0c2d…`）的行。`vehicle_id`、`date` 由 matched 名单登记的 `vehicle_day` 按 `f1_city_facts.py`（`f2b1dd20…`）的既有规则 `date, vehicle = vehicle_day.split('_', 1)` 拆分；同时核对窗口名单的 `vehicle_day` 与 matched 名单一致。
- `h5_records` 的历史部分：`cache_v2` 中 S0 输入目标槽位（`track_index_to_predict = 0`，逐窗断言）的 `obj_trajs[0, :, 0:2]` 和 `obj_trajs_mask[0]`，与 `FIELD_MAP_REPORT.md` §3 的映射一致。
- `authority_windows`：
  - **场景与窗口的对应只取自 cache_v2 头部绑定的场景映射 `dev_scene_manifest.json`（SHA `31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75`）**，按（recording_id，锚点时间）取条目。逐窗核对 cache_v2 元数据记录的 `scene_sha256` 和 `scenario_id` 与该条目一致；场景文件读取时按该条目的 SHA 核对。入口还核对窗口名单和场景映射的 SHA 等于 cache_v2 头部记录的值。
  - 交给资格函数的场景只含 `metadata.sdc_id`，以及 ego 的 `type` 和 `state.valid[0:51]`，不含任何位置值。
  - 时间戳按裁定的甲做法生成。
- `model_outputs`：每个窗口账本分片中 `a_type == 0`（S0）那一行的 `traj[..., :2]` 和 `probs`，逐窗断言恰有 1 行 S0；分片先按 SHA 校验，并核对它绑定的缓存分片 SHA。

**测试**（`test_cl149_gate.py`，`a8efd905…`；只用合成数据）：结果 `test_cl149_gate.out.txt`（`94d0f165…`），**4/4 通过**。
1. 入口在合成输入上的结果，与在测试里用原始文件独立手工组装、再直接调用 `score` 的结果逐项相同（比较规范化 JSON）；
2. 没有解锁、`purpose` 不符、登记 SHA 不符，三种情况都在打开 H5 之前抛 `BlindRefused`，H5 路径始终没有被创建；
3. 账本分片中非 S0 的行全部填成 NaN（SHA 同步更新）后，入口的结果不变；
4. recording 不在 matched 名单里的窗口被排除并计数（合成数据中 1 个）。

**真实 dev 的预演**（#58，11:42:09–11:46:20；只用 CPU，`nice -n 19`；`A1_REHEARSAL.json`，`f0bb7b64…`）

| 核对项 | 结果 |
|---|---|
| matched 名单的 recording / vehicle-day | **40 / 40**；每个 vehicle-day 正好 1 条 recording |
| 评估名单的窗口数 | **795** |
| 其中 H5 有记录 | **795**，覆盖缺口 **0** |
| 不在 matched 名单而被排除的窗口 | 2,120（= 2,915 − 795） |
| 两个参照可用 / 不可用 | **795 / 0**，原因计数为空，只取决于历史 |
| 资格判定通过 | **795 / 795**，没有不通过 |
| 30 个评分时刻全部有效（由场景有效位算出） | 795 / 795 |
| 时间戳 51 个，且第 20 帧等于锚点 | 795 / 795 |
| 模型 S0 输出为有限值 | 795 / 795 |
| 评估身份列表的 SHA | `e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35` |

- 输入核对（#58）：
  - 账本 `HEADER.json` `26583fe3…`；cache_v2 `HEADER.json` `b3beef9b…`；
  - 窗口名单 `b8437ddb…`；场景映射 `31a32838…`；
  - 新 dev H5 全文 `sha256sum` 为 `ab698b23…34fa`（只算哈希，没有解析字段）；
  - 工具包 `tools_sha256 914a27ae…`；
  - `ego_scorer.py`、`reference_predictors.py`、资格模块和 matched 名单的副本 SHA 都与登记一致。
- A1 各项核对都通过，于是进入 A2。

## 4. 阶段 A2（读真值，算门）

- #59，11:46:52–11:49:36；只用 CPU，`nice -n 19`；用时 2:44，内存峰值 110 MB，`Exit status: 0`。
- 解锁：
  - 冻结稿复制到 241 后重算 SHA 为 `9bc95cf8…fd`，一致；
  - 只生成了一个解锁文件 `unlock_minimum_usability_gate.json`（`fe690129…`），`purpose minimum_usability_gate`，phrase 与登记 SHA 均按派发 §3；
  - 由 `cl131.scoring.H5Truth` 在打开 H5 之前调用 `check_split` 通过（`unlocked: True`）。
- 入口先核对评估身份列表的 SHA 等于 A1 的 `e20e418b…`，然后读 795 个窗口的 `center_gt_trajs` 和 `center_gt_trajs_mask`，调用 `score`。
- 结果：`GATE_RESULT.json`（`5d844bd8…`），内容是 `score` 的完整返回值，只含 S0 各量。日键 `(vehicle_id, date)` 在 JSON 中写成 `vehicle_id|date`，数值没有改动。逐窗 S0 结果为 `GATE_PER_WINDOW_S0.csv`（`c4f3fc93…`），列为 `score` 逐窗返回的各量。
- 访问记录：`DEV_TRUTH_ACCESS_LOG.md`。

## 5. 偏离（用户裁定登记）

- **51 帧时间戳用名义网格**：`timestamps_us[k] = actual_anchor_timestamp_us + round((ts[k] − ts[20]) × 10⁶)`。
  - `ts` 取自场景的 `metadata.ts`，场景文件的 SHA 在映射 `31a32838…` 中登记。`ts` 是名义上的 0.1 秒网格，所以这等于锚点 + (k − 20) × 100,000 µs。
  - 第 20 帧等于登记的实际锚点时间；**其余 50 帧不是实际时间，也无法用 `model_timestamps_sha256` 核验**，因为那是对 81 个实际时间算的 SHA。
  - **这些值不进入任何计算**：`ego_scorer.authority_mask` 只检查长度为 51、第 20 帧等于锚点；资格函数只检查长度（`eligibility_v1_0_1.py` 第 226 行）。30 帧评分掩码来自场景 ego 的 `state.valid`，与时间戳的取值无关。
- 没有其他偏离。

## 6. 约束遵守情况

- 只在 241 上用 CPU（`CUDA_VISIBLE_DEVICES` 置空）；每次连接先跑 `nvidia-smi` 并记录。GPU0 上是种子 3（PID 1086229）和另一个进程，GPU1 空闲，都没有碰。没有连接 243。
- **没有运行 `cl131.scoring` 的打分流程和 `cl131.predictor_quality`**：只用了 `scoring.H5Truth` 这个类读真值，这是派发 §3 允许的。
- 没有为其他用途生成解锁文件。真值只读两个字段、795 个窗口。
- 账本、缓存、H5、checkpoint 和已有工具都只读；读账本和 H5 用 `nice -n 19`。新文件只在 241 的 `/home/thsxw/cl131/cl149_gate/`（新目录）和本机 `T5\cl149_seed2_usability_gate\`。
- 没有 kill 或修改任何进程，没有用 sudo，没有删除任何文件，没有向已有终端发送输入；SSH 用密钥加 `BatchMode=yes`。没有读或列出 confirmation 和 sealed。
- 门的结果出来后没有重跑，没有换子集、参照或参数。

## 7. 第一次停下的记录（保留原文要点）

- 时点：A1 输入核对，没有读真值，没有连接服务器。
- 原因：`ego_scorer.authority_mask` 要求 51 帧时间戳的第 20 帧等于锚点的绝对微秒时间。场景元数据只有名义 `ts`；锚点名单只存 81 个实际时间戳的 SHA，没有存时间戳本身；CL101 `FIELD_MAP_REPORT.md` 第 90 行早把"`timestamps_us` 的权威来源"列为未确认。所以停下来问。
- 当时提出的选项：甲（名义网格）、乙（从 243 的 nuPlan DB 读实际值，并用 `model_timestamps_sha256` 核验）。用户裁定用甲。

## 8. 文件

见 `SHA256SUMS_CL149.txt`，包括：
- 派发文本、本报告、`DEV_TRUTH_ACCESS_LOG.md`；
- 入口脚本、测试、测试输出；
- 241 运行脚本 `s_a1.sh`（`5d711d65…`）、`s_a2.sh`（`da0d2776…`），部署包 `deploy_cl149.tar`（`7b3cb573…`）；
- `results/` 下的 `A1_REHEARSAL.json`、`GATE_RESULT.json`、`GATE_PER_WINDOW_S0.csv`、解锁文件副本和计时；
- #58–#60 的 SSH 记录。
