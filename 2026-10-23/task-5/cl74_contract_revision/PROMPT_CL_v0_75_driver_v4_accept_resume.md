# 执行任务 CL v0.75：串行驱动 v4（应有集合核验 + 残留接受）→ 第 8 批验收 → 从第 9 批续跑（分阶段，逐阶段批准）

你是 CL63/v0.72/v0.73 的执行会话，续用。依据 `D:\Codex\2026-10-23\task-5\cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_APPROVED.md`（**修订版 12:00**；先通读，§2–§6、§10 为执行依据）。阶段 A 报告须登记本次实际读取的该文件完整 SHA-256 与"修订版 12:00"字样，消除版本歧义。

**本提示只授权阶段 A（本地实施与测试）。阶段 B、C 各需用户另粘一行批准（"批准 CL v0.75 阶段 B" / "批准 CL v0.75 阶段 C"）后才执行；没有那一行，交付报告后停。** 任何阶段内条件不满足即停并报告，不重试、不跳批、不修了再跑。不授权：重跑任何批、删除或改写任何产物、改限额/预占公式/外壳参数、改 writer/provenance 补丁/supervisor、关闭旧 1 GiB HELD、训练。安全约束沿用 v0.51 第 0 节；所有账本文件读取只用 `immutable=1`，状态以 RPC status 为准；停止规则不变。

## 阶段 A（本地）：驱动 v4 与测试
- 基线：`serial_driver.py` v3（7103dded…）、`d_parent.py`（1f6d777b…）、`dev_filter_confirm.py`（c2751410…）、验证器 v2.1（ba6e0e53…）、配置 22602f06…。
- `run_batch` 的 VERIFY 阶段新增（修订 §3）：
  - **S 与 E_recalc 的计算**：在 VERIFY 外壳内，用 `dev_filter_confirm.native_instance` 同一构造，对本批 `scene_manifest.json` 全部场景按 manifest 路径读取、逐场景核 SHA（不经 writer 的 `file_list.pkl`），经 `preprocess` 路径调用冻结 `trajectory_filter` 得 S = {(recording_id, actual_anchor_timestamp_us, track_id)}（VEHICLE）；同一遍里对每个场景计算 E_recalc——**先**从原始存储的 `metadata.object_summary` 得到 S，**再**对 tracks 的 position/valid 数组做深拷贝、用绑定 `get_object_summary` 算到独立的 summary 字典、以独立的 metadata 副本重跑过滤器；不得原地覆盖存储 summary 后再算两遍。输出 `expected_set.json`（S、E_recalc 与 S 的成员差异清单、逐字段数值差异统计、输入身份：manifest SHA、逐场景 SHA 核验结果、`base_dataset.py` SHA、配置项）。阶段 A 须在本地演练中实测这一全批检查的耗时与内存并写进报告，不沿用旧 VERIFY 时长。
  - **判据 1（成员身份，修订 §3.4(i)）**：任一锚点 E_recalc 与 S 的成员判定不同——无论数值差多小——→ 失败处置（下条），回执状态 MEMBERSHIP_MISMATCH。
  - **判据 1'（数值，修订 §3.4(ii)(iii)(iv)）**：比较器先要求两侧键集合相同；`type`、`object_id` 逐字相等；`track_length`、`valid_length`、`continuous_valid_length` 及其他整数字段精确相等；`moving_distance` 及其他浮点字段统一转 float64 后 `abs(a − b) <= 8 * numpy.spacing(max(abs(a), abs(b), 1.0))` 为容差内（命名"以 1 为最小参考尺度的 8-spacing 预设工程容差"），只登记；数组值先核形状相同再逐元素比较；缺键、类型不符、形状不符不得静默跳过或广播，一律阻断；NaN、±Inf 不进入容差分支，一律阻断并报告；其他键按类型套同一规则并在回执列出键名。成员相同但任一字段超出规则 → 核验状态 PENDING_REVIEW，走失败处置（自动接受与进入下一批均暂停）；核验状态与账本状态分别记录，关闭被拒时报告"PENDING_REVIEW + 未结清"。人工裁定后只能经 `accept_residual --ruling <REVIEW_RULINGS 记录>` 另行授权接受：裁定记录绑定 token、`0.h5`/`provenance.jsonl` SHA、tree_state、manifest SHA、规则版本，逐条列出被接受的差异（锚点、track_id、字段、存储值、现算值）、理由、分类、时间与裁定人（本机 `cl74_contract_revision\REVIEW_RULINGS.jsonl`，只追加）；重新验收仍完整报告全部差异，只放行精确匹配的条目（锚点、track_id、字段、存储值逐位相同，且新现算值与裁定中的现算值在容差内）；新差异仍 PENDING_REVIEW；成员不一致永不被数值裁定豁免。
  - **判据 2**：checker 的期望来源改为 S；H（checker identity 表的实际集合）必须等于 S（缺/多/重复/未映射 = 0）；不等 → 失败处置。
  - **失败处置（统一，修订 §3.2）**：任一判据不满足时 (1) 禁止进入下一批；(2) 按预占状态尝试 hold → close_held；(3) hold 或 close_held 被账本拒绝（如 actual > reserved）→ 保留未结清状态（ACTIVE/HELD）并记录账本返回原文，不得截断 actual、不得扩展、不得重试或续跑；(4) 驱动停止。
  - **D = S △ A 归类**（修订 §3.3）：类 I（正向）条件——track 为 ego；A 的 `target_exclusions_2s.csv.gz` 有该锚点 ego 的排除行且 `all_reasons_json` 仅含 `trajectory_filter_vehicle_moving_distance_lt_2m`；S 含该 ego；该锚点全部非 ego track 的 A 判定与 S 一致；该场景 ego 的 E_recalc 与 E_stored 成员判定一致。满足全部 → 通过并登记。类 II（锚点/窗口时间戳 SHA/track 身份对不上）、反向差异（A 含、S 不含；超出本次自动接受范围）、未归类 → 全部阻断（hold 路径）。回执登记 |S|、|A|、各类计数与逐条明细。
  - A 列表只用于生成 D 与期望计数，不再作为验收判据。
- `run_dev_batch`：语义不变，差异报告格式与训练批统一。
- 新增 `accept_residual` 入口（修订 §4）：参数 token、output_root、期望 tree_state_sha256、batch_id、scene_manifest；步骤——(1) 产物清单、大小、SHA（`0.h5`、`provenance.jsonl`）与 tree_state 核对，`files_modified_or_deleted` 为 false；(2) RPC status 为 CLOSED_RESIDUAL、actual 已计费、无在途；(3) 在**产物目录只读**（Landlock 写域只含控制目录）的外壳内做 S/E_recalc 计算 + checker + 验证器全量 VERIFY（第 8 批有样本 H5 → `compare=true`），报告写到控制目录；(4) VERIFY 后重算 tree_state，必须等于期望值；(5) 全部通过才写 ACCEPTANCE 记录（字段见修订 §4.2）到本机 `cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl`（只追加）与服务器 `P/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_<token>.json`。不调用任何账本写接口。若验证器 v2.1 不支持指定报告路径，只允许加输出路径参数并升为 v2.2（判据逐字不变，`compare=true` 路径回归一致）。
- 续跑检查：启动参数显式给出起始批 9；启动前核第 6、7 批 COMMITTED，并逐字段核对第 8 批 ACCEPTANCE 记录：绑定 token、`0.h5`/`provenance.jsonl` SHA、tree_state、验收规则版本、通过结果，与服务器产物与账本状态一致。
- 测试：既有三套测试全部重跑；新增用例——类 I 通过、类 II 阻断、反向差异阻断、未归类阻断、S ≠ H 阻断、E_recalc 与 S 成员不同即停（数值差 1 ulp 也停）、成员相同但数值超出规则 → PENDING_REVIEW 且不进下一批、整数字段差 1 → PENDING_REVIEW、近零浮点（|值| < 1）在容差内只登记、NaN/±Inf 阻断、缺键/类型不符/形状不符阻断、超额/hold 被拒时保留未结清状态且不进下一批、PENDING_REVIEW 与账本状态分别记录（关闭被拒时报"PENDING_REVIEW + 未结清"）、E_recalc 独立副本（故意改写存储 summary 的副本不影响 E_stored）、同一已裁定差异放行而变化后的差异仍阻断、成员不一致不被数值裁定豁免、残留接受通过、tree_state 不一致阻断、账本状态非 CLOSED_RESIDUAL 阻断、验收外壳对产物目录写入被拒、ACCEPTANCE 记录字段不一致时拒绝续跑。
- 阶段 A 报告必须带回：(1) `provenance.jsonl` 的逐条追加是否受写前 Quota 检查——读 provenance 补丁（8eb457b6…）第 117 行附近与 Quota 接线，给出结论与行号；(2) 若确需验证器 v2.2，只含输出路径变更的 diff 与 `compare=true` 回归结果；(3) 全批 S/E_recalc 检查的实测耗时与内存。
- 交付 `cl75_driver_v4\STAGE_A_REPORT.md`（改动文件清单与新 SHA、WRITE 路径文件 SHA 不变的证明、测试结果逐条、本地演练记录、上述三项证据）。**交付后停，等待"批准 CL v0.75 阶段 B"。**

## 阶段 B（一次 SSH；凭阶段 A 报告另批后执行）：部署、读取绑定 devkit、第 8 批验收
- 部署到 `P/code/task_CL75_h5_serial_v4/`（排除 `__pycache__`/`.pyc`，逐文件核 SHA），控制目录 `P/runtime/task_CL75_h5_serial/`；两者须不存在；部署失败即停，不续部署。
- 只读读取服务器 `convert_nuplan` 环境中绑定 nuplan-devkit 的五处并登记文件 SHA 与原文：`nuplan_scenario_queries.py`（`ego_pose` 查询与 `EgoState.build_from_rear_axle` 调用）；`ego_state.py`（`waypoint` 属性）；`waypoint.py`（`Waypoint.x/y` 的返回）；`car_footprint.py`（`build_from_rear_axle` 中中心的计算）；`vehicle_parameters.py`（`rear_axle_to_center` 的定义与 pacifica 参数）。**与修订 §2.5 的语义或 1.461 m 不符 → 停**，不做验收。
- 对第 8 批执行 `accept_residual`：token b7e7505aaaf54087aa1aa77c625496bf，output_root `P/data/h5/train-s02-batch-0008-autobot-full`，期望 tree_state 096c4181…（取 v0.72 BATCH_RECEIPT 中的完整值），scene_manifest 9f7c9ac3…。
- 交付 `cl75_driver_v4\STAGE_B_REPORT.md`（部署 SHA、devkit 五处原文与 SHA、验收各层结果、S/E_recalc/A/D 计数、VERIFY 结果、tree_state 前后值、ACCEPTANCE 记录或未通过的判据原文）。**交付后停，等待"批准 CL v0.75 阶段 C"。**

## 阶段 C（凭阶段 B 报告另批后执行）：从第 9 批续跑
- 只读预检：四闸干跑（在途含旧 HELD 与隔离账本未结合计；未来义务 = 第 9–20 批 + dev + 第 2–5 批 + 第 1 批）；生产账本非终态只有旧 HELD 973eb53b…；第 9–20、2–5、1 批与 dev 的产物目录不存在；配置中第 9 批起各批 `code_sha256` 为 v4。
- 启动：`start_new_session=True`，stdin `/dev/null`，日志在控制目录；确认 PPID=1 后断开；顺序 9–20 → dev → 2–5 → 1；每批流程 预占 → authorize → WRITE → 退出证明 → provenance 核验 → checker（期望 = S）→ VERIFY（含 S/E_recalc 计算与 D 归类）→ 两次快照 → commit → `progress.jsonl` 追加。
- 只读轮询每 30 min；每完成一批报一行（批次、状态、H5 字节、|S|、|A|、类 I 计数、WRITE/VERIFY 墙钟、int 形式条数）；任一判据不满足 → 按阶段 A 的统一失败处置（禁止进入下一批 → 尝试既定记账/关闭 → 被拒则保留未结清状态 → 停止），报判据与账本返回原文。
- 交付 `cl75_driver_v4\SERIAL_RUN_REPORT_v4.md`、`HANDOFF.json`、`evidence\`。时间一律服务器 CST 并标明时区。

## 不变事项
writer（74afc0e0…）、provenance 补丁（8eb457b6…）、supervisor v2（4c741ed7…）、外壳参数（MemoryMax 12 GiB、MemorySwapMax 0、TasksMax 64、tmpfs 2 GiB、FSIZE = 预占）、预占公式、账本接口、锚点清单、停止规则。
