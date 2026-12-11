# CL v0.73（合并版）阶段 L 补做：L2 与 L6

## 范围与约定

- **依据**：`PROMPT_CL_v0_73_batch8_discrepancy_readonly.md`（合并版）。
- **本次只补做 L2、L6**，并判定是否需要 S3。全程本地只读，未连服务器，未改任何既有文件。
- **其余各项已在 `FINDINGS.md` 完成，本文件不重做**：
  - L1：§1.4、§2.1；
  - L3：§2.1–2.3；
  - L4：§3.1；
  - L5：§3.2；
  - S1：§1.1–1.5；
  - S2：§3.3。
- **标注**：每项为 已核 / 未找到 / 无法判断，并附文件、SHA 与行号。
- **缩写**：
  - `P` = `/mnt/disk1/thsxw/unitraj_av2_v1`（服务器）；
  - `RE` = `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23`；
  - `NL` = `D:\Codex\NewsLab RTX5090\数据集`；
  - `T5` = `D:\Codex\2026-10-23\task-5`。

---

## L2 场景表示的生成顺序

### L2.0 绑定的转换器与本地副本 — 已核

| 文件 | 绑定 SHA | 绑定来源 | 本地副本 |
|---|---|---|---|
| `anchor_81_adapter.py` | `96e58bc6dfe763e1cc7248b102b98a2611af11a254264979bab3958139b60076` | 第 8 批转换所用 recovery v0_5 的 `MACHINE_PLAN.json`（`9aa4e119…`，T5 `task_D_recovery_morning_snapshot_20261026\evidence\files\code\task_D_batch6_recovery_v0_5\inputs\`），字段 `/native_C/code_sha256`；其 `batch_ids` 含 `train-s02-batch-0008` | `RE\task_C\code\`、`T5\task_D_batch6_index_gate_native_v0_6\package\C\`，两处 SHA 一致 |
| `anchor_backward_velocity_adapter.py` | `d1f1f2fb269384ff6dd8eec9b7f577f984f62192f5cb98ea663c61f103b3d7b7` | 同上 | 同上 |
| ScenarioNet `scenarionet/converter/nuplan/utils.py` | 服务器登记 `70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e` | 第 8 批 `dispatch.result.json`（`d1514d83…`）中 `native_receipt.recordings[*].readonly_maps.sources`；T5 `cl67_training_gate_inventory\INVENTORY.json`（`88f32417…`）第 127 行 | `NL\writer_adapter_2026-10-22\vendor\ScenarioNet\…\nuplan\utils.py`：原始 `013f7902…`（CRLF），换成 LF 后为 `70a31a49…`，与登记值一致 |
| ScenarioNet `scenarionet/converter/utils.py` | **未找到**服务器登记值 | — | 同一 vendor 目录：原始 `1598ce90…`，LF 后 `0bf9952b11ea1f0294f851b7dbaccbc6badc47f71d40d57fa4e27cae1350c8f5` |
| MetaDrive `scenario_description.py` | `f4b440f4…` | v0.73 服务器读取核对 | `RE\task_D_v0_48_streaming_feasibility\sources\metadrive\scenario\` |
| nuplan-devkit `ego_state.py`、`car_footprint.py`、`vehicle_parameters.py` | — | — | **未找到**本地副本 |
| nuplan-devkit `nuplan_scenario.py`、`nuplan_scenario_queries.py` | **未找到**服务器（`convert_nuplan` 环境）登记值 | — | 只有另一主机（`/root/autodl-tmp/…`）的审计副本：`D:\Codex\2026-10-07\…\time_source_audit_v1\source\active_devkit\…`，SHA 分别为 `28cb9004…`、`f3430350…`。这两份不是绑定副本 |

### L2.1 生成步骤与先后（逐步引用行号）— 已核（带 † 的两步引用非绑定副本）

| 步 | 位置 | 内容 |
|---|---|---|
| 1 | adapter L72–81 | 以 `start_token`、`start_timestamp_us` 构造 `NuPlanScenario`，`subsample_ratio=0.5`，车辆参数为 `get_pacifica_parameters()` |
| 2 | adapter L82–96 | 要求 81 帧；`_digest(timestamps)` 等于登记的 `expected_timestamps_sha256`（L87），`_digest(tokens)` 等于 `expected_tokens_sha256`（L89）；第 20 帧为锚点时间与锚点 token（L91–94）。该锚点的登记值 `expected_timestamps_sha256 = 4bd6a27f…`，与 A 的 `model_timestamps_sha256` 相同（见 FINDINGS.md §2.3） |
| 3 | adapter L97 → velocity adapter L35–39 | 调用 ScenarioNet 标准 `convert_nuplan_scenario`，返回后只改 ego 速度（L8–33，按位置后向差分；**不改 position**） |
| 4 | nuplan/utils L509–511 | 平移中心 = `scenario.get_ego_state_at_iteration(0)` 的 `[state.waypoint.x, state.waypoint.y]`，即第 0 帧 ego waypoint |
| 5 | nuplan/utils L513 → L391–477 | `extract_traffic(scenario, center)`。数组用 `np.zeros(shape=…)` 创建（L407–413，未指定 dtype，numpy 缺省为 float64） |
| 5a 非 ego | L355、L434–435 | `nuplan_to_metadrive_vector([obj_state.center.x, obj_state.center.y], center)`，写入 `[x, y, 0.0]` |
| 5b ego | L368、L379–383、L447–457 | 每帧 `scenario.get_ego_state_at_iteration(i)`，取 `[state.waypoint.x, state.waypoint.y]` 后平移，写入 `[x, y, 0.0]`；`valid` 每帧置 1（L458） |
| 5c 平移函数 | converter/utils L36–40 | `vector = np.array(vector)`，然后 `vector -= np.asarray(nuplan_center)`：只做减法平移，不改 dtype |
| 5d ego 位姿来源 † | 非绑定副本 `nuplan_scenario.py` L256–258、`nuplan_scenario_queries.py` L568–598 | `get_ego_state_for_lidarpc_token_from_db`：`SELECT ep.x, … FROM ego_pose AS ep … ON lp.ego_pose_token = ep.token`，再 `EgoState.build_from_rear_axle(StateSE2(row["x"], row["y"], yaw), …)` |
| 6 | adapter L100 → MetaDrive L426–441 | `SD.update_summaries(converted)`：对每个 track 调 `get_object_summary`，写入 `metadata.object_summary` |
| 7 | adapter L101–102 | `to_dict()`、`sanity_check`。导出没有降精度：服务器读到的 position 为 float64（FINDINGS.md §1.2） |

### L2.2 对 L2 各问的回答

| 问 | 结果 | 依据 |
|---|---|---|
| position dtype 转换（如 float32） | **未找到**降精度 | L407 `np.zeros` 为 float64；L36–40 `np.array` 后减法；搜遍 nuplan/utils，无 `float32` 或 `astype`；服务器实读为 float64 |
| 坐标中心平移在哪一步 | 已核：第 4–5 步，写入 track 时即平移 | L509–513、L355、L368 |
| 平移与降精度的先后 | 无降精度，不存在先后 | 同上 |
| `object_summary` 在哪一步之后计算 | 已核：第 6 步，在平移、z 置 0、速度改写之后，用的是已平移的 float64 位置 | adapter L97 → L100 |
| `moving_distance` 定义 | 已核：有效帧的 xy 相邻欧氏距离累加，不是首尾位移。只取前两列（不含 z）。无效帧先被 `np.where(valid)` 剔除，剩余有效点按顺序相邻相连，因此会跨越无效帧 | MetaDrive L363–365 |
| `moving_distance` 的 dtype | 已核：`float(...)`，Python float，即 64 位 | MetaDrive L364、L380 |
| 平移是否影响距离 | 已核：平移对所有帧减同一向量，相邻差不变 | 代码结构（L36–40）；另有观测：该锚点 83 个非 ego track 两链位移差 ≤ 4.4e-16（FINDINGS.md §2.2） |

### L2.3 与 A 链逐步对照，及差异所在阶段

| 阶段 | A 链（eligibility / scan v1.0.1） | 转换链（第 8 批场景） | 相同？ |
|---|---|---|---|
| 帧集合 | `MergedPointCloud` lidar_pc，`raw[idx-40:idx+121][::2]`，时间戳摘要 `4bd6a27f…` | adapter L87 校验时间戳摘要等于登记值 `4bd6a27f…` | 相同（摘要一致） |
| 每帧 DB 行 | `lidar_pc` 经 `ego_pose_token` 关联 `ego_pose`（scan L220–224） | 非绑定副本：同样以 `lp.ego_pose_token = ep.token` 关联 `ego_pose`（queries L583）† | 关联方式相同；绑定副本**未找到** |
| **ego 取用的点** | 直接用 `ego_pose.x, y`（scan L224、L264） | `EgoState.waypoint.x, y`（nuplan/utils L368）。按非绑定副本，`EgoState` 由 `build_from_rear_axle(ego_pose)` 构造（queries L592–593）† | **不同（取点环节）** |
| 非 ego 取用的点 | `lidar_box.x, y`（scan L226–240） | `obj_state.center.x, y`（L355） | 观测：位移一致（≤ 4.4e-16） |
| 平移 | 无 | 减第 0 帧 ego waypoint（L509–511） | 不同，但距离不变 |
| z | 存了，但距离只取 xy | 置 0.0（L457） | 不影响距离 |
| dtype | float64（scan L264） | float64（L407） | 相同 |
| 位移函数 | `get_object_summary`（eligibility L113–116） | 同一函数（adapter L100 → MetaDrive L440） | 相同 |
| 位移值 | 1.746163617828528 | 2.1571641685245444 | 不同 |

**定位结论（只陈述代码路径事实）**：
- 两链从同一帧集合出发，经同一 `get_object_summary`、同为 float64，平移对距离不变，z 不参与距离。
- 两链唯一不同的环节是 ego 每帧取点：A 直接取 `ego_pose.x, y`，转换器取 `EgoState.waypoint.x, y`。
- 也就是说，ego 位移差位于 **ego 位姿 → `EgoState.waypoint` 这一生成环节（参考点所在环节）**。

**未找到 / 无法判断**：
- `waypoint` 相对 `ego_pose` 是哪个参考点（后轴还是车体中心），以及偏移量：nuplan-devkit 的 `ego_state.py`、`car_footprint.py`、`vehicle_parameters.py` 没有本地副本，转换环境中这三个文件也没有登记 SHA，**未找到**可引用的源码。
- 场景 `metadata.ego_vehicle_parameters` 存在（nuplan/utils L500），但 v0.73 的 worker 没取其内容，**无法判断**。
- 标 † 的两步只有另一主机的非绑定副本，是否与服务器 `convert_nuplan` 环境相同，**无法判断**。

### S3 是否执行 — 不执行（依据如下）

用户指示：S3 仅在 L2 仍不能把 ego 位移差定位到参考点或生成阶段时执行。

L2 已在绑定的转换器源码（96e58bc6 / d1f1f2fb / 70a31a49 / f4b440f4）中，把差异定位到一个环节：ego 位姿取点（`ego_pose.x, y` 对 `EgoState.waypoint.x, y`）。其余环节逐项相同或不改变距离：
- 帧集合：摘要相同；
- dtype：同为 float64；
- 位移函数：同一个；
- 平移：对距离不变；
- z：不参与距离。

这一定位依据的是代码路径与 83 个非 ego track 的一致观测，不是依据缓存中那一个位移标量。

因此本次跳过 S3，没有访问 nuPlan DB，也没有写调用脚本。尚未解决的只剩 `waypoint` 的参考点语义，即上面三项“未找到 / 无法判断”。

---

## L6 预算与异常路径

代码 SHA：
- 账本 `cross_stage_ledger.py`：`81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f`
- `d_parent.py`：`1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03`
- `shared_budget.py`：`69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4`
- `supervisor.py` v2：`4c741ed7…`
- `serial_driver.py`：`7103dded…`
- `run_full_autobot_h5.py`：`e7f999e0…`
- writer W `run_dynamic_autobot_sample.py`：`74afc0e0…`
- `native_h5_ledger_adapter.py`：`c70d0df0879d7b7d90347f4d670fb773a33d8f13e884fe31b1f772f0233a0031`
- 合同 `H5_EXECUTION_CONTRACT_v0_61_DRAFT.md`：`96ed5b5ca7bb15e3cfae1824e2aef52af825f9407a35c8b617f9436f37de486f`

### L6.1 账本 `actual` 的计量方式与范围 — 已核

**计量函数**：账本 `_tree_state(root)`（L84–110）。
- 遍历 `[root, *root.rglob("*")]`，即根目录项本身加其下全部条目；遇符号链接即拒绝（L91–92）。
- 每个条目计 `st_blocks × 512`，没有 `st_blocks` 时才退回 `st_size`（L94–95）。
- 目录项也计入分配量。`logical_file_bytes` 只累加普通文件的 `st_size`（L100–102）。
- `_tree_allocated_bytes`（L71–81）与 W 所用的 `native_h5_ledger_adapter.tree_allocated_bytes`（L12–22）是同一算法。

**谁调用、量哪里**：
- `d_parent.run_batch` 的 `tree_state` 参数传入的就是 `C._tree_state`（d_parent L331；串行驱动 L634、L636）。
- `commit` 的 `actual_allocated_bytes` = 第二次快照的 `actual_allocated_bytes`（d_parent L203–212）。
- `hold` 的 `actual_written_bytes` = 该时刻 `tree_state(output)` 的分配量（L222–223）。
- `close_held` 由账本自己再量两次（账本 L529–537）。

**范围**：只量产物目录 `output_root`。控制目录 `P/runtime/task_CL72_h5_serial/…`（回执、plan、外壳 stderr、驱动日志）和 runtime tmpfs 都不在任何预占的计量范围内：上述调用只传 `output`，未找到对控制目录的 reserve 或计量调用。

**配置项**：生产账本配置中的 `allocation_quantum_bytes 4096`、`per_artifact_allocation_margin_bytes 65536` 只被解析（L194–195、L230–232、L239），**未找到**在计量或判定中使用。

**三笔已计量值**：

| 值 B | 来源 | ÷512 | ÷4096 |
|---|---|---|---|
| 28,520,488,960 | 第 6 批第 1 次运行 hold 与 close_held 残余（stage1 `D_PARENT_RECEIPT.json` `c7ff87e4…`） | 整除 | 整除（6,963,010） |
| 28,520,534,016 | 第 6 批 r2 两次快照与 commit（stage1r2 `D_PARENT_RECEIPT.json` `a4e760c5…`） | 整除 | 整除（6,963,021） |
| 23,024,943,104 | 第 8 批 hold 与 close_held 残余（v0.72 第 8 批回执） | 整除 | 整除（5,621,324） |

- **512 整数倍的原因（已核）**：每个条目按 `st_blocks × 512` 计（账本 L95）。
- **另有观测（未核原因）**：三值以及各回执逐文件的 `allocated` 均为 4096 的整数倍。文件系统分配粒度本任务没有读取。

**“两次相差 45,056 B”的核实**：

| 量 | 第 1 次运行（残余） | r2 | 差 |
|---|---:|---:|---:|
| 分配量 `actual_allocated_bytes` | 28,520,488,960 | 28,520,534,016 | **45,056** |
| 逻辑量 `logical_file_bytes` | 28,520,448,708 | 28,520,494,594 | **45,886** |
| 条目 / 文件数 | 15 / 14 | 15 / 14 | — |

- **前提不成立**：两次的文件集**不是逐字节相同**，逻辑字节相差 45,886 B。
- **逐文件对比**：依据两次 VERIFY 外壳回执的 `product_listing`（stage1 `2f619c70…`，r2 `f92abb25…`；该清单在写入 `supervisor_receipt_verify.json` 之前生成，共 13 个文件）。
  - 大小与 SHA 都相同：`checker.stderr`、`full_sample.json`、`identities.json`、`native.log`、`provenance.jsonl`、`writer_identity.json`。
  - 大小相同但 SHA 不同：`checker.stdout.json`。
  - 大小相同但清单中无 SHA：`0.h5`（28,465,508,479 B，超过 256 MiB 哈希上限）。
  - 大小不同：`checker_plan.json` 1,484/1,493，`file_list.pkl` 22,365,978/22,365,981，`gate_report.json` 1,401/1,404，`supervisor_receipt.json` 7,100/7,345，`verification.json` 1,370/46,716。另外不在清单内的 `supervisor_receipt_verify.json` 为 6,065/6,345。
- **45,056 B 的来源（已核）**：13 个文件逐一比较分配量，只有 `verification.json` 不同，为 4,096 → 49,152（+45,056）；其余 12 个文件分配量相同。
- **对账**：两次总分配量减去清单合计，余量都是 12,288 B，即 `supervisor_receipt_verify.json` 与根目录项之和（分项未单独记录）。逻辑量的余量正好等于各自 `supervisor_receipt_verify.json` 的字节数（6,065 / 6,345）。

### L6.2 四道闸各自读取的量 — 已核（只列读取的量）

各量的来源：
- **free**：`os.statvfs(project_root)` 的 `f_bavail × f_frsize`，实测值（串行驱动 L618–620；d_parent L331 同式）。
- **inflight**：账本 `inflight_unwritten_bytes`，即 ACTIVE/HELD 行 `Σ max(reserved − actual_written, 0)`（账本 L361–365），加上配置常量 `external_inflight_bytes`（串行驱动 L604、L611–615）。
- **next**：本批预占 `batch_reservation(targets)`（d_parent L24–29、L161、L174）。
- **future**：配置中序列靠后各批预占之和（串行驱动 L165）。
- **committed**：账本按阶段 `Σ artifacts.actual_allocated_bytes`（账本 L351–353），经 status 传入（d_parent L170）。
- **reserved**：status 中该阶段 ACTIVE/HELD 行的 `reserved_bytes` 之和（d_parent L171；shared_budget L27）。
- **fixed、cap**：账本配置（d_parent L172）。

| 闸 | 判式（shared_budget） | 读取的量 |
|---|---|---|
| 实时 | L22：`free − inflight − next ≥ 4 TB` | free（实测）、inflight（账本 + 配置常量）、next（预占公式） |
| 完成 | L23：`free − inflight − future ≥ 4 TB` | free、inflight、future（配置） |
| 阶段上限（完成） | L32：`committed + reserved + fixed + future ≤ cap` | committed、reserved（账本）、fixed、cap、future |
| 阶段上限（本批） | L33：`committed + reserved + fixed + next ≤ cap` | committed、reserved、fixed、cap、next |

`reserve` 时账本自己另有两道检查：
- 项目门（L370–378）：`committed + reserved + fixed + additional ≤ cap`；
- 磁盘门（L380–391）：`free − unwritten − additional ≥ reserve_free`。这里的 unwritten 只是账本自身的在途量，不含外部常量。

### L6.3 actual > reserved 时 hold / commit 的分支 — 已核

| 调用 | 分支 | 状态变化 |
|---|---|---|
| `authorize_write` | L439–441：`actual > reserved` 或 `actual + next > reserved` 时抛 `ExtensionRequired` | 不更新（事务内抛出） |
| `commit` | L460–461：`actual > reserved` 时抛 `ExtensionRequired`，即**拒绝**，不接受、不自动扩展 | 预占保持 ACTIVE，无 artifact |
| d_parent 提交前 | L210–211：先自查 `allocated > reservation`，成立则 `Stop`，转入 L219–234 的 hold 路径，不会调用 commit | — |
| `hold` | L480–481：`actual > reserved`（或小于上次值）时抛 `StateRejected("invalid held-byte checkpoint")`，即**拒绝** | 预占保持 ACTIVE，`actual_written_bytes` 停在上次值（d_parent L184 授权时为 0）；d_parent 记 `FAILED_HOLD_OR_CLOSE_UNCONFIRMED`（L232–234） |
| `close_held` | L537–540：两次快照的残余 `actual > reserved` 时抛 `ExtensionRequired`，即**拒绝** | 保持 HELD |
| `extend` | L417：只接受 ACTIVE（`active_only=True`） | HELD 无扩展路径，**未找到**其他路径 |

**拒绝后在后续准入中如何计**（按代码读取的量，不作评价）：
- ACTIVE 或 HELD 的该笔：
  - 全额计入阶段 `reserved`（账本 L354–357；shared_budget L27）；
  - 按 `max(reserved − actual_written, 0)` 计入 inflight（L361–365）；
  - 不计入 `committed`，因为 committed 只来自 artifacts 表（L351–353）。
- 已落盘的字节只经实测 `free` 反映（账本 L367–368；注释 L444 原文：“Current df already includes actual bytes. Only not-yet-written reservation remains are subtracted.”）。
- 只有 `close_held` 成功后，残余才以 `HELD_RESIDUAL_COMMIT` 写入 artifacts（L545–549），计入 committed，并退出 reserved 和 inflight。第 8 批即此情形（FINDINGS.md §3.3）。

**writer 一侧的同类上限（W `Quota.check`，L345–367）**，在写入前判定：
- 全部文件逻辑和 `≤ logical_limit`（= 预占）；
- 非 `0.h5` 文件逻辑和 `≤ auxiliary_limit`（512 MiB，run_full L36、L233–234）；
- `0.h5` 逻辑长 `≤ h5_limit`（= 预占）；
- 当前分配量 + 按 4096 取整的增长 `≤ reservation`。

超限时 `RuntimeError`，worker 退出 1，外壳返回 1，驱动进入 hold 路径。

**外壳一侧**：`RLIMIT_FSIZE` = 预占（d_parent L273；第 8 批 `plan_write.json` 中 `rlimit_fsize_bytes 29,266,132,992`；supervisor L254）。

### L6.4 writer 完整写出路径创建的文件与尺寸 — 已核（部分无表达式）

**WRITE 外壳内产物目录的 12 个文件及创建者**：
- `0.h5`：W `native_write`，经 `BoundedFile` 的 h5py fileobj 写出（W L379–397、L418–423）；
- `provenance.jsonl`：provenance 版 base_dataset，直接 `open(…,'x')`（`8eb457b6` 第 117 行）；
- 9 个文件经 `quota.write_new`（run_full L251–313，下表）；
- `supervisor_receipt.json`：supervisor（L317–322）。

VERIFY 外壳另写 `verification.json` 和 `supervisor_receipt_verify.json`。

提示没有列出“9 个附属文件”的名单。本文件把 run_full 中经 `quota.write_new` 写出的 9 个文件作为附属文件；这是本文件的划分。

记号：S = 场景数，T = A 登记目标数，N = checker 身份表行数，E_A = A 中含 ego 的锚点数，E_N = 身份表中 ego 行数，R = H5 记录数，k_s = 场景 s 的记录数。

| 文件（写出行） | 尺寸决定因素 | 表达式与实测核对 |
|---|---|---|
| `writer_identity.json`（L251–253） | 固定 4 键：pid 与三个 64 位十六进制 SHA | 常数 + pid 位数。命名空间内 pid 为 2，实测各批 273 B |
| `full_sample.json`（L254；`full_sample` L129–151） | 每场景一行，含 A 行字段与 `eligible_vehicle_track_ids_json` 字符串 | 精确式：`Σ_s(304 + digits(n_s) + 21·n_s + 3 − 13·[ego∈s]) + 2(S−1) + H`，H 为空壳 `{"anchors": [], "batch_id": …}` 的长度。第 7 批算得 1,884,338、第 8 批 1,792,932，与实测**逐字节相等**。上界：n_s < 100 时为 `311·S + 21·T + 60`（第 8 批 1,830,316 ≥ 实测） |
| `identities.json`（L255） | 每场景 `["<recording_id>", <ts>]`；recording_id 26 字符，时间戳 16 位 | 精确式 `50·S`（第 6 批 r2 / 第 7 批 / 第 8 批实测 176,600 / 180,250 / 180,850，正是 50×3,532 / 3,605 / 3,617）。前提是 id 与时间戳定长 |
| `native.log`（L265–272） | UniTraj 原生路径的 stdout/stderr：进度行（base_dataset L120–121）与逐场景 `Warning`（L131–132）等自由文本 | **给不出表达式**：内容取决于原生代码打印。实测 3.46–5.32 MB |
| `file_list.pkl`（L274） | `process_data_chunk` 返回值：每条记录一项 `{kalman_difficulty: np.stack(该场景全部记录), h5_path}`（base_dataset L144–148），每项存的是整场景的 (k_s, 3) 数组 | 结构式 `Σ_records(c + len(group_name)) + Σ_s k_s²·3·itemsize`，其中 c 是每项的 pickle 开销。c 从代码**给不出**，因此没有数值上界；尺寸随 Σk_s² 增长，不只随 R 增长 |
| `checker_plan.json`（L282–284） | 固定结构 + 绑定路径与 SHA | 常数，取决于路径长度。实测 1,484（第 7、8 批）/ 1,493（r2） |
| `checker.stdout.json`（L290） | checker JSON：身份表 N 行（期望 ∪ 实际），ego 行 97 B、16 位 id 行 110 B；场景证据 S 行，每行 331 B | 精确式 `1227 + 97·E_N + 110·(N−E_N) + 2(N−1) + 331·S + 2(S−1)`。第 7 批 5,430,567、第 8 批 4,932,638，与实测**逐字节相等**。前提：计数为一位数、id 定长。头部 1,227 B 在两批中相同 |
| `checker.stderr`（L291） | checker 的警告输出（实测为一条 numpy DeprecationWarning，654 B） | **给不出表达式** |
| `gate_report.json`（L313） | 固定键回执 + 可选的 `checker` 子表 + `error` 字符串（L311，为异常文本） | **给不出严格上界**：error 文本长度不受代码限制。实测 1,268–1,404 B |

非附属文件：
- `0.h5` 受 `h5_limit` = 预占约束（W L361–362）；
- `provenance.jsonl` 每条记录一行，含 15 个槽位（run_full L203），计入 512 MiB 附属和；
- 两份 supervisor 回执在 worker 结束后写出，不经 `Quota`，只受 `RLIMIT_FSIZE` 约束。

### L6.5 外壳的 memory / swap 设置与观测 — 已核

**设置**：d_parent `shell_command`（L55–60）：

```
systemd-run --user --scope --unit=<unit> -p MemoryMax=<memory_max_bytes> -p MemorySwapMax=0 -p TasksMax=64 -p CPUQuota=100% -- unshare …
```

v0.72 配置 `memory_max_bytes` = 12,884,901,888。合同 v0.61 草案第 70 行写的是 16 GiB，实际配置为 12 GiB。

**读取方式**：
- supervisor 由 `/proc/self/cgroup` 的 `0::` 行定位自身 cgroup 目录（L124–128）；
- 读 `memory.max`、`memory.swap.max`、`pids.max`（L258）；
- 运行中每 0.5 s 读 `memory.current`、`memory.swap.current` 取最大值（L270–276）；
- 结束时读 `memory.peak`、`memory.events`、`memory.swap.current`、`memory.swap.peak`、`memory.swap.events`、`pids.peak`、`pids.events`（L306–308）。

**进程成员**：
- 外层 d_parent 退出证明的 `scope_processes`（L63–70）扫描 `/proc/<pid>/cgroup`，看是否含 `/<unit>.scope`；
- supervisor 作为 PID 1，用 `os.kill(-1, …)` 判定命名空间内是否还有进程（L190–195、L300）。
- 代码中**未找到**读取 `cgroup.procs` 之处（d_parent、supervisor、serial_driver、W 均无）。
- 各回执 `pids.peak` 为 6，`namespace_empty_before_receipt` 为 true。

**历次回执的观测值**（汇总见 `evidence\local\l6_cgroup_receipts.json`）：

| 外壳 | 回执 SHA | memory.max | memory.swap.max | memory.peak | swap 采样最大 / swap.peak / swap.current | oom / oom_kill | ru_maxrss KiB |
|---|---|---:|---:|---:|---|---|---:|
| 第 6 批第 1 次 WRITE | `9daf9618…` | 12884901888 | 0 | 12884901888 | 0 / 0 / 0 | 0 / 0 | 无此字段（v1） |
| 第 6 批第 1 次 VERIFY | `2f619c70…` | 12884901888 | 0 | 12884901888 | 0 / 0 / 0 | 0 / 0 | 无此字段（v1） |
| 第 6 批 r2 WRITE | `932789d9…` | 12884901888 | 0 | 12884901888 | 0 / 0 / 0 | 0 / 0 | 1,430,532 |
| 第 6 批 r2 VERIFY | `f92abb25…` | 12884901888 | 0 | 12884901888 | 0 / 0 / 0 | 0 / 0 | 883,432 |
| 第 7 批 WRITE | `c60af803…` | 12884901888 | 0 | 12884901888 | 0 / 0 / 0 | 0 / 0 | 1,432,484 |
| 第 7 批 VERIFY | `074460ff…` | 12884901888 | 0 | 12884901888 | 0 / 0 / 0 | 0 / 0 | 895,620 |
| 第 8 批 WRITE | `b6bb8c9c…` | 12884901888 | 0 | 12884901888 | 0 / 0 / 0 | 0 / 0 | 1,415,792 |
| v0.73 只读外壳 | （stdout 内） | 12884901888 | 0 | 1,069,047,808 | 0 / 0 / 0 | 0 / 0 | 850,364 |

- 所有回执 `memory.swap.events` 均为 `high 0 / max 0 / fail 0`。
- 7 个生产外壳的 `memory.peak` 都等于 `memory.max`。本文件只记录这一读数，不解释其组成。

---

## 本次新增的本地证据

- `evidence\local\l6_cgroup_receipts.json`：8 个外壳回执的 cgroup 字段汇总。由本地已取回的回执与 v0.73 stdout 提取，未连服务器。
