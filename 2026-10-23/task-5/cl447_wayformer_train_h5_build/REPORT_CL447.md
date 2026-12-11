# REPORT_CL447（阶段回报，到 pilot 为止）：在 243 上构建 Wayformer（K = 31）nuPlan 训练 H5

- 派发：`T5\cl446_round34_reading_and_wayformer_rulings\PROMPT_CL447_wayformer_train_h5_build_243.md`，SHA `94453374…117c`（开工时核对一致）。
- 依据：裁定 `RULINGS_2026-11-21_0030_…`（`b065cd2c…`，开工时核对一致），准备度报告 `cl122_wayformer_readiness\WAYFORMER_READINESS.md`（本机实测 `266310f7…35df`，全文读过），`REPORT_CL441.md`（`3587145f…`）。
- 时间均为服务器时间（UTC+08:00）。本回报写于 2026-11-21 12:45 前后；全量构建在 243 上后台继续。
- 未使用 workflow skill、子代理或多代理编排。

## 结论

1. **固定样本门通过**（11-21 01:30）：292 个训练身份与 A 逐一相等（缺 0、多 0、重复 0），A 期望的 7 个 ego 训练目标全部在，8/8 场景的 `metadata.sdc_id` 都解析到真实 ego 轨迹。
2. **1 批 pilot（第 0001 批）通过全部核验**（attempt 2，11-21 11:25）：
   - WRITE：H5 目标与 A 逐一相等，15,772/15,772；1,118/1,118 个 ego；1,416/1,416 SDC 映射；
   - EXPECT：H = S，D = S △ A 为空（类 I、类 II、反向、未分类都是 0）；
   - VERIFY：15,772 条记录全部经原生读取器 collate，dtype/shape 全部符合 Wayformer 参照；门样本 292 条与全量中同一对的记录逐位相等；
   - XCHECK（与 AutoBot 同批根对照）：group 名集合与顺序相同，每个 group 的（scenario_id, center_objects_id）相同；两模型中形状相同的全部字段（目标未来轨迹及掩码、中心位置、kalman_difficulty、map_center、track_index_to_predict 等 13 个）逐位相等；形状不同的 9 个字段只在智能体维（15→32）或地图维（256→384 条路、20→30 点）不同。
3. **外推不触碰空间约束**：实测 1,512,455 B/样本，20 批训练 H5 约 1.0675 TB；加 dev H5 估计约 0.050 TB，Wayformer train+dev 约 1.12 TB < 2.25 TB；`/mnt/disk1` 预计在建完后仍有约 5.4–5.5 TB 空闲 > 4.00 TB。
4. **全量构建已在后台运行**（11-21 10:44 启动，两条并行线自 12:41 起），按批续跑、每批同样走 WRITE → EXPECT → VERIFY → XCHECK。截至本回报，第 0002 批 WRITE 已完成并按 AutoBot 的 write_accept 规则接受（该批有 1 个类 I），第 0003 批 WRITE 进行中。
5. **没有触发任何"停下报告"的科学情形。** 过程中有三处工程错误，均已自行修复并记账（见第 9 节）。

## 1. 输入身份

### 1.1 第 0006 批

AutoBot 的 `train-s02-batch-0006-autobot-full-r2` 由 CL65 构建，其配置 `runtime/task_CL65_h5_batch0006_r2/stage1r2_config.json` 与 `plan_write.json` 写明：

| 项 | 值 |
|---|---|
| `scenario_root` | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/scenes/index`（REPORT_CL441 中的"副本 B"） |
| `dataset_mapping` | 同目录 `dataset_mapping.pkl`，SHA `7d11d015…2829` |
| `scene_manifest` | 同目录 `scene_manifest.json`，SHA `cef7a109…1360` |
| `conversion_binding` | 同目录 `conversion_binding.json`，SHA `2bb4283a…0869` |
| `a_targets` | `train_anchors_stride_02s_cap500.csv.gz`，SHA `355221cd…8fb3` |

副本 B 只有 `index/`；writer 按 mapping 的相对目录解析到场景文件，并逐个按 manifest 的 SHA 核对（`INDEX_RECOVERY_SOURCE.json` 记该批为 `task-c-index-only-v1`）。Wayformer 第 0006 批使用上表完全相同的绑定（`wf_config_v4.json` 中该批条目由 `build_wf_config.py` 直接从 CL65 配置复制，`source_config` 字段标明来源）。

### 1.2 其余 19 批

由 `runtime/task_CL75_h5_serial/serial_config_c2r_v4_1.json`（`0dc9a652…`，构建 `0003-r2` 并列出其余批次的 C-2R 配置）逐批复制：scene_manifest、dataset_mapping、scenario_root、conversion_binding（第 0001 批为 start_tokens `9bdb210e…`）、a_targets 的路径与 SHA。19 批中 18 批的 `dataset_mapping` SHA 与 REPORT_CL441 第 3 节在磁盘上读到的 `index/dataset_mapping.pkl` SHA 一致（第 0001 批对 `ddd3190c…`）。writer 在每批开工前再按这些 SHA 核对 manifest、mapping、A 表与每个场景文件。

## 2. 两个登记数的含义

| 数 | 含义 | 依据 |
|---|---|---|
| 705,826 | A 的训练目标数（20 批 `targets` 之和：19 批 664,226 + 第 0006 批 41,600），对应 69,149 个锚点（65,617 + 3,532） | C-2R 配置与 CL65 配置的 `targets`/`anchors` |
| 705,832 | AutoBot 实际建成的 20 根 H5 的记录数（`h5_trainorder` 20 个 `file_list.pkl` 长度之和，243 上实读） | ssh_log #855 |

差 6 条：第 0002、0003、0005、0008、0013、0019 批各比 A 多 1 条，即 AutoBot 构建中被接受的类 I（ego 轨迹，A 仅因 `trajectory_filter_vehicle_moving_distance_lt_2m` 排除；原生 writer 写入）。Wayformer 的合计将对 705,832（逐批对 AutoBot 根的实际记录数，由 XCHECK 的键集合相等保证），同时逐批对 A 的差只能是 AutoBot 已接受的同一类 I。第 0001 批：Wayformer 15,772 = AutoBot 15,772 = A 15,772。

## 3. 固定样本门

- 样本：`code/task_D_batch6_recovery_v0_5/inputs/by_sha/82844a6c…/sample.json`（8 个锚点、292 个目标；与 AutoBot 门所用为同一文件，SHA 与本机 v0.14 证据副本一致）。
- 检查器：未改动的 `corrected_target_gate.py`（`dee55254…`），即 AutoBot 门复核用的两段式检查。
- 结果（`runtime/gate-train-s02-batch-0001/attempt-2/BATCH_RECEIPT.json`，SHA `83e560b9…`）：

| 项 | 值 |
|---|---|
| targets expected / actual | 292 / 292 |
| missing / unexpected / duplicate / unmapped | 0 / 0 / 0 / 0 |
| ego 训练目标 expected / present | 7 / 7 |
| scene SDC 映射 expected / passed | 8 / 8 |
| provenance | 292 行，32 槽，全部 slot0 = center；292 条都有超过 15 个有效槽 |
| H5 | 441,647,341 B，SHA `63cc6309…bd0`；file_list `bcb45bdb…44bc` |
| 用时 | 657 s（预检 4.3 min，原生写 34 s，检查器 5 min） |

## 4. Pilot（第 0001 批）的实测与外推

### 4.1 实测

| 项 | attempt 2（通过） | attempt 1（WRITE/EXPECT 通过，VERIFY 因配置错误中止） |
|---|---|---|
| 锚点 / A 目标 / 记录 | 1,416 / 15,772 / 15,772 | 同 |
| `0.h5` 字节 | 23,854,441,378（SHA `a60b7cca…a267`） | 同字节数 |
| 每样本字节 | **1,512,455 B**（门为 1,512,491 B） | — |
| WRITE（含检查器） | 1,069 s | 5,121 s（当时机器负载约 35–43） |
| EXPECT / VERIFY / XCHECK | 588 s / 266 s / 414 s | 1,152 s / — / — |
| 整批用时 | 2,451 s，即 0.155 s/样本 | — |
| memory.peak（WRITE/EXPECT/VERIFY/XCHECK） | 12 GiB 上限 / 9.95 GB / 12 GiB 上限 / 1.15 GB；无 OOM、无 swap | — |
| 产物清单 SHA（sha256_manifest） | `68d5506b…de56` | — |

### 4.2 外推（按实测，非登记数）

- 训练 H5：705,832 × 1,512,455 B = **1,067,539,137,560 B（约 1.0675 TB）**；剩余 19 批约 1.0437 TB。
- 时间：按 attempt 2 的 0.155 s/样本，单线约 30.5 h；两线并行时约为一半（受机器负载影响，attempt 1 在高负载下 WRITE 慢约 4.8 倍）。
- dev H5（本任务不建）：按 AutoBot dev-v1 22,548,762,572 B × 本批实测比例（1,512,455 / 684,253）≈ 49.8 GB。
- 结论：未超空间约束（第 7 节），按原配置继续全量，未缩样、未改配置。

## 5. 每批结果（截至本回报）

| 批 | 状态 | 记录 | A 目标 | 字节 | 用时 s | file_list SHA | provenance SHA | 清单 SHA |
|---|---|---|---|---|---|---|---|---|
| 0001 | PASS（attempt 2） | 15,772 | 15,772 | 23,854,441,378 | 2,451 | `c19fa662…e6e4c` | `4dc53cf9…e008` | `68d5506b…de56` |
| 0002 | WRITE 完成并接受（1 个类 I），EXPECT 进行中 | — | 37,291 | — | — | — | — | — |
| 0003 | WRITE 进行中 | — | 37,193 | — | — | — | — | — |
| 0004–0020 | 排队 | — | — | — | — | — | — | — |

逐批的完整数据在服务器 `runtime/<batch>/attempt-N/BATCH_RECEIPT.json`，全量完成后补交终版回报（含 20 批合计与 705,832 / 705,826 的逐批对照）。

## 6. 与 AutoBot 构建的差异清单

| # | 差异 | 原因 |
|---|---|---|
| 1 | `max_num_agents` 15 → 32 | K（31 个非目标 + 目标） |
| 2 | `max_num_roads` 256 → 384 | 地图容量 |
| 3 | `max_points_per_lane` 20 → 30 | 地图容量 |
| 4 | `method.model_name` autobot → wayformer；数据集类 WayformerDataset（与 AutoBotDataset 同为 BaseDataset 的空子类） | 模型身份；base_dataset 只用 model_name 判断是否为 forecast/EMP，两者都不是 |
| 5 | provenance 槽数检查 15 → 32 | K |
| 6 | 每目标预占单位 684,254 B → 2,000,000 B（d_parent 公式其余不变） | K 与地图容量（实测每样本 1,512,455 B） |
| 7 | VERIFY 的 dtype/shape 参照记录：AutoBot 第 6 批样本 → Wayformer 门 H5 第 0 条（断言 obj_trajs 32×21×39、map_polylines 384×30×29）；§1.1 比较仅第 0001 批适用（门样本是该批子集），其余批 NOT_APPLICABLE（同 AutoBot 对无样本批的处理） | K 与地图容量决定记录形状 |

除上表外，采样、过滤、目标规则、读取顺序、命名（`batch_id + '_sample'`）、`remove_outliers=False`、past/future 长度、object_type 等全部沿用 W.CONFIG 与原生路径，逐字段核对见 `gate_report.json` 的 `config_diff_vs_autobot`（只有上表 1–4）。

不影响数据的工程差异（我自定）：不调用跨阶段账本，改用本地预算（第 7 节）；新增 XCHECK；writer 增加门模式；驱动可两线并行、失败批以新 attempt 号重建（不覆盖、不删除）。EXPECT 沿用未改动的 `expected_set.py`，其过滤实例使用 AutoBot 的冻结读配置；该过滤只依赖 past/future/采样间隔/only_ego/object_type 五个字段（judge_expected 逐项核对），Wayformer 配置中五者相同，pilot 中 H_wayformer = S 也印证了这一点。

## 7. 空间账（十进制字节）

| 时点 | `/mnt/disk1` 空闲 | Wayformer 已建（含门、失败批） | 备注 |
|---|---|---|---|
| 开工 11-21 00:51:55 | 6,630,548,021,248 | 0 | |
| 门后 01:32 | 6,630,026,084,352 | 0.442 GB | |
| pilot attempt 1 后 03:17 | 6,605,944,893,440 | 24.3 GB | attempt 1 产物 23.88 GB 保留作证据 |
| 全量启动 10:44 | 6,605,793,583,104 | 24.3 GB | |
| pilot 通过后 12:40 | 6,525,391,671,296 | 48.2 GB | 两线已在写第 0002、0003 批 |

- 每批开工前驱动检查：空闲 − 在建批未写满的预占 − 本批预占 ≥ 4.00e12；Wayformer 已建 + 在建预占 + 本批预占 + dev 预留 6.5e10 ≤ 2.25e12。全部写入 `runtime/space_ledger.jsonl`，每 5 批另读一次。
- 注意：驱动的"已建"只累计 PASS 批，未计入保留的失败产物（第 0001 批 attempt 1，23.88 GB）；按最坏情况把它加上，Wayformer 合计仍约 1.07 + 0.05 + 0.024 ≈ 1.14 TB。

## 8. 访问过的路径与"没有打开任何评估数据"的声明

只读访问（243）：`unitraj_av2_v1/code/` 下 CL62、CL65、CL72、CL75_v4、CL83_v4_1、task_D_batch6_recovery_v0_5（E 包与 inputs/by_sha 中的 sample/expected/gate_report/read_config）、task_C_cross_stage_ledger_v1_2；`runtime/` 下 CL62、CL65、CL75_h5_serial 的配置与计划文件；`data/h5/`、`data/h5_trainorder/` 中 20 个训练根的 `file_list.pkl`、`provenance.jsonl`、`0.h5`（XCHECK 读取）；训练场景 index 与 recordings（writer、EXPECT、检查器读取）；隔离 UniTraj 源码。写入只在 `/mnt/disk1/thsxw/cl447_wayformer_h5/`（新建）。

声明：没有打开、读取或复制任何 dev、confirmation、sealed 的场景、H5 或清单内容，没有读任何真值，没有触碰 WOMD 数据。需要说明的两点：(a) 目录列表中出现过若干 dev 相关文件和目录的**名字与大小**（如 AutoBot 代码目录里的 `dev_scene_manifest.json`、`dev_targets_ego.csv.gz`、`task_B_dev_manifest_*` 目录名），这些文件未读取、未取回（取回脚本显式排除 `dev_` 前缀）；(b) 取回本机的 AutoBot 构建配置（C-2/C-2R JSON）中含 dev-v1 条目的元数据（路径、SHA、锚点数），作为 AutoBot 配置的一部分随文件取回，未被使用。

## 9. 停下与修复记录（均为工程问题，无科学停点）

| 时间 | 问题 | 处理 |
|---|---|---|
| 00:51–01:18 | 驱动 v1 在空间门处自锁（非重入锁被同一线程二次获取），未写任何数据 | 改为重入锁（`wf_driver.py` → `f7db21c3…`）；对本任务自己的卡住进程 PID 2482205 发 SIGTERM（经 ssh_log 的 own-process 许可，先核对命令行与属主） |
| 01:18 前 | 停止脚本中 `tr '\0'` 被生成成字面 NUL 字节，核对条件不成立，未发信号 | 改用 `grep -qa` 核对 `/proc/<pid>/cmdline` |
| 03:17 | pilot attempt 1 的 VERIFY 中止：配置 v3 的门产物路径在本机 Git Bash 传参时被 MSYS 改写成 `C:/Program Files/Git/mnt/…` | 配置 v4 在 `MSYS_NO_PATHCONV=1` 下重建；第 0001 批以 attempt 2 全批重做并通过；attempt 1 产物保留 |

## 10. 代码与证据

本机 `D:\Codex\2026-10-23\task-5\cl447_wayformer_train_h5_build\`：

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `code/wf_native.py` | `cb660212…11db` | Wayformer CONFIG 与原生写路径 |
| `code/run_full_wayformer_h5.py` | `10f28c94…22a0` | 由 `run_full_autobot_h5.py`（`e7f999e0…`）派生 |
| `code/verify_full_h5_wf.py` | `4ee24535…055f` | 复用未改动的 `verify_full_h5.py`（`a379a0df…`）函数 |
| `code/wf_xcheck.py` | `583cee96…827a` | 与 AutoBot 同批根的跨模型核对 |
| `code/wf_driver.py` | `f7db21c3…952a` | 驱动（v2；v1 `d6953588…` 因自锁弃用，服务器上保留为 `wf_driver.v1_deadlock.py`） |
| `code/build_wf_config.py` | `86d30ea7…9d3c` | 由 AutoBot 配置生成 `wf_config_v4.json`（`b3b631b7…01a0`） |

未改动、按 SHA 绑定后调用的 AutoBot 代码：`d_parent.py`、`serial_driver.py`（judge_expected / train_write_accept / product_acceptance）、`v4_rules.py`、`expected_set.py`、`dev_filter_confirm.py`、`supervisor.py`、`verify_full_h5.py`、E 包 7 个文件、`cross_stage_ledger.py`（只用 `_tree_state` / `_processes_referencing`，无 RPC）。

证据：`evidence/`（门与第 0001 批的 BATCH_RECEIPT、计划、supervisor 回执、verification、xcheck、配置 v1–v4、空间账），`raw/`（每次 SSH 的原始输出），`remote/`（发出的全部脚本），`ref/`（只读取回的 AutoBot 代码与配置）。服务器上每次调用另存于 `cl131_post_seed2_tools\phase_b\ssh_log\`（本任务 #850–#994）。

## 11. 未完成

第 0002–0020 批的全量构建（后台进行中）；终版回报（20 批逐批表、合计对照、终版空间账）。训练顺序重写、入口改造、dev H5 不在本任务内。
