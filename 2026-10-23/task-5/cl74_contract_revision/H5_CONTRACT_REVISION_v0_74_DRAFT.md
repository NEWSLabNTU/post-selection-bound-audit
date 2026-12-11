# H5 执行合同修订 v0.74（修订版 12:00，按 §10 分阶段批准）
## 目标资格权威、应有集合核验、残留产物接受、计数与预算

状态：**修订版 12:00**（11:50 版再按用户 11:29 意见补 §3.4(iv) 人工裁定的使用、(ii) 容差命名与比较器边界语义、核验状态与账本状态分别记录；11:40 版再按用户 11:23 意见修正 §3.2 失败处置统一写法、§3.4 可执行规则与 PENDING_REVIEW、§6 阶段 A 必带证据与验证器措辞、§8.2 措辞、阶段 C 的 ACCEPTANCE 核对项）。审查方 11:15 受托批准的版本经用户 11:15 审查意见修正：删去 §2.5 的单向性定理、改正 §5.3/§8.9 的计费表述、改正 §5.3(4) 的超额处置、§3.4 增加成员身份判据、§10 改为分阶段批准（实施准备已批，部署与续跑各需按报告另批）。依据 v0.73 FINDINGS.md（服务器 CST 10:06–10:08 取证）与 FINDINGS_L.md（L2、L6，本地只读）。§2.5 的参考点语义引用公开 nuplan-devkit master 源码（标【公开源码】）；绑定版本的读取确认是 §2.5 登记最终成立的条件（§10 (b)）。

---

## 0. 适用范围与生效方式
- 适用于全量 AutoBot H5 的全部批次（第 6–20、2–5、1 批）与 dev 周期，统一规则；已完成批次（第 6、7 批）不自动作废，按 §7 补证。
- 本修订是对执行合同 v0.61（含 v0.62/v0.65/v0.66/v0.72 的附加条件）的增补与替换，只改 §9 之外列出的条目；账本语义、外壳、writer、验证器 v2.1 判据、预占公式、锚点清单、停止规则不变。
- 生效以 §10 的批准记录为准；执行链分三个阶段（驱动 v4 实施与测试 → 部署与第 8 批验收 → 从第 9 批续跑），每个阶段凭前一阶段的报告另行批准后才执行，任一条件不满足即停。

## 1. 事实依据（引用 v0.73 FINDINGS.md，均为已核）
- 冻结 `trajectory_filter`（`base_dataset.py` c190bd89…，第 993–1033 行）读取场景内**存储的** `object_summary`（`valid_length/track_length`、`moving_distance`）与 `trajs` 第 20 帧有效位；排除分支为 `type not in [VEHICLE, PEDESTRIAN, CYCLIST]`、`valid_ratio < 0.5`、`moving_distance < 2.0 and type=='VEHICLE'`、`validity[current_idx] > 0`（第 1004–1010 行），`current_idx = past_len − 1 = 20`。
- 第 8 批分歧锚点 `("2021.05.26.17.38.48_veh-47", 1622065746000411)`：ego 存储 `moving_distance` 2.1571641685245444 与绑定 `get_object_summary`（f4b440f4…）现算值逐位相同；过滤器选出的 11 个 VEHICLE 与 H5 实际目标集合逐一相同；A 对同一 ego 算得 1.746163617828528（来源 DB `ego_pose` 表 x,y，scan v1.0.1 第 220–224 行），84 个两边都有位移的 track 中 83 个差 ≤ 4.4e-16，只有 ego 不同。
- 两条链的函数体、81 帧集合（时间戳 SHA 4bd6a27f… 两侧相同）、dtype、位移定义、阈值与运算符均相同；唯一差异是 ego 的位置来源。
- 协议 V1.2 第 59 行："训练目标为通过冻结 UniTraj `trajectory_filter` 的全部 VEHICLE"；协议、STAT 补登记、Task A 文档中没有把 A 名单定为不可变约束或授权集合的条款。
- 第 8 批残留：token b7e7505a… CLOSED_RESIDUAL，reserved 29,266,132,992 B，actual 23,024,943,104 B（已计费），released 6,241,189,888 B；artifact b10cc092…，tree_state_sha256 096c4181…，files_modified_or_deleted false；`0.h5` SHA 1ed3a764…（22,983,657,144 B），`provenance.jsonl` d56943a1…。
- L2（FINDINGS_L.md）：第 8 批转换代码绑定一致（adapter 96e58bc6…、velocity adapter d1f1f2fb…、ScenarioNet nuplan/utils 70a31a49…、MetaDrive f4b440f4…）；生成顺序：校验 81 帧时间戳/token 摘要（= 登记值，= A 的 4bd6a27f…）→ 每帧 ego 取 `EgoState.waypoint.x,y`（nuplan/utils L368）、非 ego 取 `obj_state.center.x,y`（L355）→ 减第 0 帧 ego waypoint 平移（converter/utils L36–40，仅减法）、z 置 0、全程 float64（`np.zeros` 缺省，无 astype/float32）→ `SD.update_summaries` 在平移后计算 `object_summary`（MetaDrive L426–441，距离 = 有效帧 xy 相邻欧氏距离累加，L363–365）→ `to_dict`/`sanity_check` 不降精度。A 直接取 DB `ego_pose.x,y`（scan L224、L264）。两链唯一不同环节：ego 每帧取点。
- 参考点语义【公开源码：nuplan-devkit master】：`ego_pose` 行经 `EgoState.build_from_rear_axle(StateSE2(row["x"], row["y"], yaw), …)` 构造（`nuplan_scenario_queries.py`），即 DB `ego_pose` 为后轴位姿；`EgoState.waypoint` = `Waypoint(oriented_box=self.car_footprint, …)`，`Waypoint.x/y` = `oriented_box.center.x/y`，即车辆几何中心；`CarFootprint.build_from_rear_axle` 以 `translate_longitudinally(rear_axle_pose, rear_axle_to_center)` 得中心，`rear_axle_to_center = half_length − rear_length = (4.049 + 1.127)/2 − 1.127 = 1.461 m`（`get_pacifica_parameters`）。
- L6（FINDINGS_L.md）：账本 `actual` = 产物目录根及其下全部条目的 `st_blocks × 512` 之和（账本 L84–110，含目录项；符号链接即拒绝），只量 `output_root`；控制目录与 runtime tmpfs 不在任何预占计量内。writer `Quota.check`（W L345–367）写前判定：全部文件逻辑和 ≤ R、非 0.h5 文件逻辑和 ≤ 512 MiB、0.h5 ≤ R、当前分配量 + 按 4096 取整的增长 ≤ R，超限 RuntimeError → worker 退出 1 → hold 路径；不经 Quota 的写出：两份 supervisor 回执（写在 worker 结束后，仅受 FSIZE）与 VERIFY 的 `verification.json`。actual > reserved：`authorize_write`/`commit`/`close_held` 抛 ExtensionRequired，`hold` 抛 StateRejected，全部拒绝，无自动扩展；该笔保持 ACTIVE/HELD，全额计入阶段 reserved，按 `max(reserved − actual_written, 0)` 计入 inflight，不计入 committed；已落盘字节只经实测 free 反映；`extend` 只接受 ACTIVE，HELD 无扩展路径。四道闸（shared_budget L22–33）：实时 `free − inflight − next ≥ 4 TB`；完成 `free − inflight − future ≥ 4 TB`；阶段上限 `committed + reserved + fixed + future ≤ cap`、`committed + reserved + fixed + next ≤ cap`；free 为 `statvfs` 实测，inflight = 账本在途 + 配置常量 `external_inflight_bytes`，committed 只来自 artifacts 表。配置项 `allocation_quantum_bytes 4096`、`per_artifact_allocation_margin_bytes 65536` 只解析、未使用。8 次外壳 `memory.max` 12,884,901,888、`memory.swap.max` 0、swap 峰值/当前/events 全 0、oom_kill 0；代码未读 `cgroup.procs`，成员判定靠 d_parent 扫描 `/proc/<pid>/cgroup` 与 supervisor（PID 1）`os.kill(-1)`；合同 v0.61 草案第 70 行写 16 GiB，实际配置 12 GiB。

## 2. 目标成员资格的权威
- **2.1 定义。** 任一锚点的训练目标集合 = 冻结 `trajectory_filter`（c190bd89…）在 `preprocess` 调用路径与绑定配置（`past_len 21`、`future_len 60`、`object_type ['VEHICLE']`、`only_train_on_ego False`）下，作用于**已提交的冻结场景表示**（含其存储的 `object_summary`）所得的 VEHICLE 集合，记 **E_stored**。它是协议 §2.2 第 59 行的操作化定义。
- **2.2 E_recalc 的地位。** 从 position/valid 现算 summary 再判定（E_recalc）只是派生数据的一致性核查，不替代 E_stored；两者不一致时按 §3.4 处理，不得临时选用"恰好让产物通过"的一套。
- **2.3 A 的角色。** Task A 的锚点清单、split、来源与 Cap500 采样边界不变；`eligible_vehicle_track_ids_json` 与总数 705,826 降为**期望值**，不再作为验收判据。A 的 REPORT:57（"精确目标数 705,826"）与 USAGE:12（"不是对资格条件的另写近似"）对函数成立、对 ego 输入不成立：A 的 ego 位置取自 DB `ego_pose`，不是冻结场景表示中的 ego 轨迹——以勘误形式登记（§8.1）。
- **2.4 dev。** dev 的资格语义不变（已批准的 FILTER_CONFIRMED 机制调用的是同一冻结函数（v0.73 §1.4：部署的 `dev_filter_confirm.confirm_scene` 对该场景判 EGO_KEPT），语义为 E_stored）；dev 对潜在 summary 生成问题的暴露与训练批相同，按 §3.4 的同一分类处理，既不自动撤销既有验收，也不预先宣布不受影响。交叉引用：评估侧 ego 的"是否在 dev H5 中存在"以 E_stored 为准，A 的评估资格掩码（`eligibility_v1_0_1.py` 217–253）只用于未来帧有效性；两者的分叉（v0.68 登记草案 A5）另行裁定，不在本修订内。
- **2.5 差异机制（登记）。** ego 位移差异定位到 ego 每帧取点的环节：A 用 DB `ego_pose`（按公开源码为后轴位姿），冻结场景表示用 `EgoState.waypoint`（按公开源码为车辆几何中心，= 后轴沿航向前移 `rear_axle_to_center` = 1.461 m）。两者的逐帧步长关系为 Δc = Δr + d·Δu，这不蕴含路径长度单调增减，所以**不登记任何方向性定理**；只登记本案例的观测：A 1.746 m（排除）对 E_stored 2.157 m（入选），差 0.411 m，方向为"A 排除、E_stored 入选"。归类为"有记录的正常生成阶段差异"。本条最终成立的条件：验收 SSH 时读取服务器 `convert_nuplan` 环境中绑定 devkit 的五处并登记 SHA 与原文——`nuplan_scenario_queries.py`（`ego_pose` 查询与 `EgoState.build_from_rear_axle` 调用）、`ego_state.py`（`waypoint` 属性）、`waypoint.py`（`Waypoint.x/y` → `oriented_box.center`）、`car_footprint.py`（`build_from_rear_axle` 的 `translate_longitudinally`）、`vehicle_parameters.py`（`rear_axle_to_center` 与 pacifica 参数）；任一处与上述语义或 1.461 m 不符 → 本条改写，验收停。
- **2.6 登记的限制与总体边界。** 被 A 的"至少一个合格目标"条件剔除、而按 E_stored 会含 ego 的锚点不在冻结名单内；锚点清单冻结，不回补。由此，后续全部结论针对的总体是"已冻结的 A 采样锚点清单内、按 E_stored 定义的目标集合"，不宣称覆盖全部 E_stored 合格锚点；论文数据节如实登记此边界。

## 3. 每批核验（替换 checker 的期望来源）
- **3.1 应有集合 S 的计算。** 在 VERIFY 外壳内（第三外壳方式：systemd-run scope + unshare + supervisor；S 的计算本身不需要写域——常规批次沿用现有 VERIFY 外壳的写域，残留验收时写域只含控制目录，见 §4.4），用部署的 `dev_filter_confirm.native_instance`（c2751410…）同一构造，对本批 `scene_manifest.json` 列出的全部场景：按 manifest 路径读取并核 SHA（不经 writer 的 `file_list.pkl`），经 `preprocess` 路径调用冻结 `trajectory_filter`，得到 S = {(锚点, track_id)}（VEHICLE）。输入身份（manifest SHA、每场景 SHA 核验结果、函数文件 SHA、配置项）写入回执。
- **3.2 验收判据与失败处置（统一写法，§5.3(4) 与执行摘要同此）。** H5 实际身份集合 H（checker 的 identity 表）必须等于 S：缺 0、多 0、重复 0、未映射 0。任一判据不满足（本条、§3.3 阻断、§3.4 停止或待审、验证器不通过、超额）时：(1) 首先禁止进入下一批；(2) 按该笔预占的适用状态尝试既定记账/关闭流程（hold → close_held）；(3) 若 hold 或 close_held 被账本拒绝（如 actual > reserved），保留未结清状态（ACTIVE 或 HELD）并报告账本返回原文，不得为关闭而截断 actual、不得自动扩展、不得重试或续跑；(4) 驱动停止。残留验收（§4）失败时产物保持原 CLOSED_RESIDUAL 状态，不重新走 hold。
- **3.3 与 A 的差异 D = S △ A（双向列出，逐条归类）。**
  - 类 I（参考点，ego，正向）：track 为 ego；A 对该 ego 有排除行且原因仅为 `trajectory_filter_vehicle_moving_distance_lt_2m`；S 含该 ego；该锚点全部非 ego track 的 A 判定与 S 一致；该场景 ego 的 E_stored 与 E_recalc 成员判定一致（§3.4）。满足全部条件 → 归类通过，计数与明细登记。
  - 类 II（身份类）：锚点、窗口（时间戳 SHA）、track 身份对不上 → 阻断（hold）。
  - 反向差异（A 含、S 不含）：超出本次自动接受范围（§2.5 不排除其出现）→ 阻断，留待人工裁定。
  - 未归类 → 阻断。
  - 每批回执登记 |S|、|A|、各类计数与明细；差异明细进训练登记附件。
- **3.4 存储 summary 与现算的一致性，两个判据分开，均为可执行规则。**
  - 实现要求：E_stored 先由原始存储的 `metadata.object_summary` 得到；E_recalc 用场景数据的独立副本（深拷贝 tracks 的 position/valid 数组，输出到独立的 summary 字典，再以独立的 metadata 副本调用过滤器）计算，不得原地覆盖存储 summary 后再算两遍。这是全批（本批 manifest 的全部场景）检查，不只是 D 中的锚点；阶段 A 须实测其资源与耗时，不沿用旧 VERIFY 的时长。
  - (i) 成员身份判据：任一锚点的 E_recalc 与 E_stored 成员判定不同——无论数值差多小——即按 §3.2 的失败处置停止（状态记 MEMBERSHIP_MISMATCH），进入分类（有记录的正常生成阶段差异 / 特定输入触发的缺陷 / 广泛的生成错误，分类依据之一是 L2 的生成顺序）。
  - (ii) 数值判据（字段与比较规则固定）：先要求两侧键集合相同；`type`、`object_id` 逐字相等；`track_length`、`valid_length`、`continuous_valid_length` 及其他整数字段精确相等；`moving_distance` 及其他浮点字段统一转为 float64 后按 `abs(a − b) <= 8 * numpy.spacing(max(abs(a), abs(b), 1.0))` 判为"容差内"——此式登记为**以 1 为最小参考尺度的 8-spacing 预设工程容差**（对 |值| < 1 等于约 1.78e-15 的固定绝对容差），不是已证明的计算误差上界，且不改变资格判定（成员判据优先）；数组值先要求形状相同再逐元素比较；缺键、类型不符、形状不符不得静默跳过或广播，按阻断处理；NaN、±Inf 不进入容差通过分支，一律阻断并报告（object_summary 当前没有合法允许特殊值的字段；若将来有，须事先逐字段列明）；summary 中出现的其他键按其类型套用同一规则并在回执中列出键名。容差内差异只登记不停。
  - (iii) 成员相同但任一字段超出 (ii) 的规则：该批核验状态记 PENDING_REVIEW——自动接受与进入下一批均暂停；实现为按 §3.2 的失败处置走 hold → close_held 并停止；核验状态（PENDING_REVIEW）与账本状态（CLOSED_RESIDUAL 或未结清）分别记录——若关闭被拒，只能报告"PENDING_REVIEW + 未结清"，不具备 §4 的前提。人工裁定后，接受须经 §4 的残留接受路径并另行授权，不得由驱动自行接受。
  - (iv) 人工裁定的使用（避免重新验收时再次卡在同一处超差）：裁定记录绑定该产物的 token、`0.h5`/`provenance.jsonl` SHA、tree_state、场景 manifest SHA、规则版本，并逐条列出被接受的数值差异（锚点、track_id、字段、存储值、现算值）与接受理由、分类（§3.4(i) 的三类之一）、裁定时间与裁定人；登记在本机 `cl74_contract_revision\REVIEW_RULINGS.jsonl`（只追加）。重新验收时仍完整计算并报告全部差异，只对与裁定精确匹配的条目放行：锚点、track_id、字段、存储值逐位相同，且新的现算值与裁定中记录的现算值在 (ii) 的容差内（容许重算的末位不确定性）；任何新差异仍按 (iii) 处理；成员不一致（(i)）永不被数值差异裁定豁免。裁定不改原始数据、不覆盖原始报告、不放宽全局容差。
  - 不对全部场景做无条件逐位相等要求。

## 4. 残留产物接受路径（CLOSED_RESIDUAL → 训练登记）
- **4.1 三层前提，分别核验。** (a) 文件完整：产物目录清单、大小、SHA 与 close_held 时的 tree_state 一致，`files_modified_or_deleted` 为 false；(b) 计费与退出：账本状态 CLOSED_RESIDUAL，actual 已计费，无在途预占，退出证明成立；(c) 修订规则通过：§3.1–§3.4 全批核验 + 验证器 v2.1 全量 VERIFY（有样本 H5 的批次 `compare=true`，否则 `compare=false` 且 §1.1 记 NOT_APPLICABLE）；来自 PENDING_REVIEW 的产物须附 §3.4(iv) 的裁定记录，放行只及于精确匹配的已裁定数值差异。
- **4.2 接受只改第三层。** 通过后在训练登记（不是账本）追加一条 ACCEPTANCE 记录：token、artifact_id、batch_id、`0.h5` 与 `provenance.jsonl` 的 SHA、tree_state_sha256、S 文件 SHA、各类差异计数、验证器报告 SHA、裁定时间（服务器 CST）、裁定依据版本（本修订）。登记位置：本机 `D:\Codex\2026-10-23\task-5\cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl`（只追加）与服务器控制目录 `P/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_<token>.json`。不重新计费、不释放空间、不改原 FAIL/HOLD 记录，原 close_held 记录保留。
- **4.3 验收不过。** 产物保持 CLOSED_RESIDUAL 不动；重跑需另批。
- **4.4 第 8 批。** 按 4.1–4.3 执行；S 计算、checker 与验证器 VERIFY 均在产物目录只读的外壳内进行（Landlock 写域只含控制目录），报告写在控制目录；VERIFY 结束后重新计算产物目录 tree_state，必须仍等于 096c4181…，否则验收无效并停。

## 5. 计数与预算
- **5.1 已完成批次。** 登记实际目标数与实际字节（第 6 批 41,600、第 7 批 38,063；第 8 批验收通过则 33,590）；705,826 改写为"期望（A）/ 实际"对照表；7a 的 N/L/A、训练样本数、固定 epoch 的 steps 一律引用登记的实际数。
- **5.2 未写出批次。** 预占公式不变：R = A 登记目标数 × 684,254 B × 1.25 + 512 MiB（取整规则以 d_parent L24–29 `batch_reservation` 为准；观测：第 8 批预占 29,266,132,992 B 为 4096 的整数倍）；性质登记为"带估计余量的预占"，不是目标数保证。
- **5.3 预算节五项（依据 L6）：**
  (1) 预占与准入：四道闸以预占 R 计算（实时 `free − inflight − next ≥ 4 TB`、完成 `free − inflight − future ≥ 4 TB`、两道阶段上限）；free 为 `statvfs` 实测，inflight = 账本在途 `Σ max(reserved − actual_written, 0)` + 配置常量。实际占用超过 R 时会侵蚀登记的保留空间（4 TB 实时底线），现有检查不保证覆盖该超额；准入快照不等于共享盘的实时空间保证。
  (2) 写中约束，分三层写实：内核级——Landlock 可写域（产物目录、tmpfs 2 GiB、/dev/shm 64 MiB）与 RLIMIT_FSIZE = R（逐文件）；代码级（SHA 绑定的 writer）——`Quota.check` 在经 `quota.write_new` 写出的 9 个附属文件与经 `BoundedFile` 写出的 0.h5 的每次写前判定 全部文件逻辑和 ≤ R、非 0.h5 文件和 ≤ 512 MiB、0.h5 ≤ R、当前分配量 + 按 4 KiB 取整的增长 ≤ R，超限即 worker 退出 1 → hold；没有内核强制的产物目录总量上限。Quota 已核覆盖范围之外的产物目录写入：`provenance.jsonl`（直接 `open(…,'x')` 逐条追加，被后续 Quota 扫描看见，但每次追加前是否经 Quota 判定**未核**）、两份 supervisor 回执（worker 结束后写出）、VERIFY 的 `verification.json`——这些文件在产物目录内，**计量时已存在的都进入账本 actual**（L6.1 对账已把 `verification.json` 的分配变化计入），不是未计费写入。真正不在任何预占与计费内的只有控制目录（回执、plan、日志）；其规模 KB–MB 为已观测值，不是上界。
  (3) 代码级上界：附属文件中 `identities.json`（50·S）、`full_sample.json`、`checker.stdout.json` 有精确式（第 7、8 批逐字节核对相等）；`file_list.pkl` 只有结构式（随 Σ k_s² 增长）；`native.log`、`checker.stderr`、`gate_report.json` 为自由文本，无上界；经 Quota 的文件受 512 MiB 附属和约束（第 8 批实测附属合计约 41 MB）。观测值不作上界。FSIZE 不改：在已核的 Quota 覆盖范围内，R 覆盖主文件 + 附属和；未核路径（`provenance.jsonl` 逐条追加）与 Quota 之外的回执不在此保证内，全路径峰值 ≤ R 尚未证明；FSIZE 留作内核级逐文件兜底。
  (4) 事后检测与异常路径：commit/hold/close_held 按实测分配量（`st_blocks × 512`，只量产物目录）计费；actual > reserved 时 `authorize_write`/`commit`/`close_held` 抛 ExtensionRequired、`hold` 抛 StateRejected，全部拒绝、无自动扩展——即超额时正常的 hold → close_held 路径**不会成功**。处置：驱动停止并保留未结清状态（ACTIVE 或 HELD），不得跳到下一批；该笔全额计入阶段 reserved，按 `max(reserved − actual_written, 0)` 计入 inflight（本流程 authorize 时 actual=0 且无中途检查点，故等于全额），不计入 committed；已落盘字节只经实测 free 反映。ACTIVE 的 `extend` 须另批；HELD 当前无已核扩展路径；不得把 actual 截成 R 关闭。配置项 `allocation_quantum_bytes`、`per_artifact_allocation_margin_bytes` 未被使用，登记为无效配置。
  (5) 内存侧资源：scope 实际设置 `memory.max` 12,884,901,888、`memory.swap.max` 0（8 次外壳回执一致，swap 峰值/当前/events 全 0，oom_kill 0）；覆盖范围依据 cgroup 成员继承与 d_parent 的 `/proc/<pid>/cgroup` 扫描，代码未读 `cgroup.procs`；tmpfs/ /dev/shm 为命名空间私有挂载，释放以隔离作用域内无进程引用且无额外持久引用为准（回执 `namespace_empty_before_receipt` true、scope `not-found/inactive`）。合同 v0.61 第 70 行"16 GiB"为文本错误，实际 12 GiB（§8.7）。

## 6. 驱动改动清单（serial_driver v3 → v4）
- `run_batch`：VERIFY 阶段新增 S 计算（§3.1）与 D 归类（§3.3）；checker 的期望来源由 A 列表改为 S；A 列表只用于生成 D 与期望计数；回执新增字段（S 大小、各类计数、输入身份）。
- `run_dev_batch`：语义不变；差异报告格式与训练批统一。
- 新增 `accept_residual` 入口：只读核验 §4.1 三层 + 写训练登记 ACCEPTANCE 记录；不调用账本写接口；外壳写域只含控制目录；验证器 v2.1 的报告路径由驱动指定到控制目录——若 v2.1 不支持指定输出路径，允许对验证器做仅限输出路径参数的最小改动并升为 v2.2（判据逐字不变，`compare=true` 路径回归一致），新 SHA 登记。
- WRITE 路径不动（writer、provenance 补丁、supervisor 不改）。
- 测试：既有三套测试全部重跑；新增用例——类 I 差异通过、类 II 阻断、反向差异阻断、未归类阻断、S ≠ H 阻断、存储/现算 summary 成员不一致停、成员相同但数值超容差 → PENDING_REVIEW 且不进下一批、整数字段差 1 → PENDING_REVIEW、近零浮点在容差内、NaN/±Inf 阻断、缺键/类型不符/形状不符阻断、E_recalc 独立副本、同一已裁定差异放行而变化后的差异仍阻断、成员不一致不被数值裁定豁免、残留接受通过、tree_state 不一致阻断、账本状态非 CLOSED_RESIDUAL 阻断、ACCEPTANCE 字段不一致拒绝续跑。
- 改动后升版本、登记全部 SHA；部署前再做一次本地测试；部署失败即停。
- 阶段 A 报告必须带回：(1) `provenance.jsonl` 的逐条追加是否受写前 Quota 检查（读 provenance 补丁 8eb457b6… 第 117 行附近与 Quota 接线，给出结论与行号；这是阶段 B/C 决策所需证据，"未核"不等于风险消失）；(2) 若确需验证器 v2.2，仅输出路径变更的 diff 与回归结果；(3) 全批 S/E_recalc 检查的实测耗时与内存。
- 不改：writer、supervisor、账本、预占公式、外壳参数；验证器判据不改，输出路径例外按本节执行。

## 7. 已完成批次的补证
- 第 6、7 批各做一次只读全批 S 重算与 H 对照（§3.1–§3.4），不重写产物；结果作为登记附件。执行时点：串行全部跑完之后、训练启动与最终训练集合冻结之前；若串行期间出现相关新异常，再决定是否提前。
- 第 8 批的补证即 §4.4 的验收。

## 8. 登记项与勘误
- 8.1 Task A 勘误：ego 位置来源为 DB `ego_pose`（经 `lidar_pc.ego_pose_token`），与冻结场景表示中的 ego 轨迹不同源；A 的 ego 资格判定对冻结规则是期望而非精确；非 ego track 两者一致到 4.4e-16（本锚点观测）。
- 8.2 协议登记注记：训练目标总数由"705,826（A）"改为"期望 705,826 / 实际按批登记"；本修订是在任何模型训练及下游性能结果产生之前，依据数据生成与资格核验结果（资格差异、目标数、产物核验）对验收基准（A 名单）的修正，不改变协议 §2.2 的目标定义本身；登记日期 2026-10-28。
- 8.3 时间标签勘误：v0.72 报告的"服务器时间"为服务器时钟 UTC 显示；服务器时区 CST；本机钟快 235.35–236.17 s；服务器 NTP 未同步。
- 8.4 账本读取方式（操作选择，不是正确性证明）：生产账本状态以 RPC status 为准；文件读取只用 `immutable=1`（不再用 `mode=ro`），依据是 v0.60 观测到 `mode=ro` 改动 `-shm` 与 v0.73 本地演练观测到对无 `-wal/-shm` 的 WAL 库 `mode=ro` 会新建这两个文件；已知代价是 WAL 中最新行不可见；在途合计仍取 RPC 与文件读取中的较大者。
- 8.5 名称：`HELD_RESIDUAL_COMMIT` 是账本 artifacts 表 `source` 字段的值（close_held 写入），不是状态名；状态名为 CLOSED_RESIDUAL。
- 8.6 dev 的 FILTER_CONFIRMED 语义不变。
- 8.7 合同 v0.61 草案第 70 行内存上限"16 GiB"改为 12 GiB（实际配置 `memory_max_bytes` = 12,884,901,888）。
- 8.8 账本配置项 `allocation_quantum_bytes 4096`、`per_artifact_allocation_margin_bytes 65536` 只解析未使用，登记为无效配置，不改代码。
- 8.9 计费范围登记：产物目录内的全部条目（含 supervisor 回执、`verification.json`、`provenance.jsonl`）在计量时已存在的都进入账本 actual，与是否经 writer 的 Quota 无关；Quota 已核覆盖范围见 §5.3(2)；不在任何预占与计费内的只有控制目录（回执、plan、日志），其规模为已观测值（KB–MB），不是上界。
- 8.10 A 缓存只对被排除的 track 存位移，入选 track 无位移记录；暴露面统计只能覆盖 A 排除侧。

## 9. 本修订不改的事项
账本语义与接口；预占公式与四闸定义；外壳参数（MemoryMax 12 GiB、swap 0、TasksMax 64、tmpfs 2 GiB、FSIZE = R）；writer 与 provenance 补丁；验证器 v2.1 判据；锚点清单与 split；停止规则（任一判据不满足即停，不"修了再跑"）。

## 10. 审批记录
审批项：(a) §2.1–§2.4 资格权威与 A 的角色；(b) §2.5 机制登记措辞；(c) §3.1–§3.4 每批核验与归类判据；(d) §4 残留接受路径；(e) §5.1–§5.2 计数与预占性质；(f) §6 驱动改动清单；(g) §4.4 第 8 批验收执行（含【待验收 SSH】读取绑定 devkit）；(h) 续跑起始批 = 第 9 批；(i) §7 补证时点；(j) §5.3 预算节文本（FSIZE 不改）；(k) §8 登记项与勘误。

**批准记录**（2026-10-28 11:15 审查方受托批准；11:15 用户审查意见；11:40 按意见修订后的状态）：
- (a) 批准。(d) 路径设计批准；第 8 批是否接受取决于实际验收结果。(e) 批准。(i) 批准（时点如 §7）。
- (b) 按修订文本批准，**最终成立以验收 SSH 读取绑定 devkit 五处确认为条件**（§2.5）。
- (c) 按修订文本批准：只自动接受正向类 I；反向差异与未归类阻断留待人工裁定；E_stored 与 E_recalc 成员不同即停（§3.4）；超额时 hold/close 会失败的处置按 §5.3(4)。
- (f) 批准**实施准备**（驱动 v4 与测试）；测试报告另审，本项不是部署批准。
- (g) 条件批准验收方案：先核绑定语义，再按修订规则做全批 VERIFY；不满足即保留残留、不续跑；执行须凭阶段 A 报告另批。
- (h) 登记第 9 批为验收通过后的续跑起点；续跑本身凭阶段 B 报告另批。
- (j) 按修订后的预算文本批准（Quota 覆盖范围 / 账本计费范围 / 异常状态三处已改），FSIZE 不改。
- (k) 按修订后的 8.4、8.9 批准，其余勘误保留。

**执行链**（CL v0.75 只授权阶段 A；阶段 B、C 各凭前一阶段报告另行批准）：
- 阶段 A（本地）：实施 v4 与新测试；交付报告后停。
- 阶段 B（服务器，另批）：部署并逐文件核 SHA；读取绑定 devkit 五处并登记——与 §2.5 不符 → 停；第 8 批 `accept_residual`：§4.1 三层全部通过且 VERIFY 后 tree_state 仍为 096c4181… → 写 ACCEPTANCE 记录；任一不满足 → 停，产物不动。
- 阶段 C（服务器，另批）：四闸干跑通过、第 6/7 批 COMMITTED、第 8 批 ACCEPTANCE 记录存在且其绑定的 token、产物身份（`0.h5`/`provenance.jsonl` SHA、tree_state）、验收规则版本与通过结果逐项核对一致 → 以脱离 SSH 的方式从第 9 批启动驱动 v4（顺序 9–20 → dev → 2–5 → 1），每批判据按 §3；任一批失败按 §3.2 的统一处置（禁止进入下一批 → 尝试既定记账/关闭 → 被拒则保留未结清状态并报告 → 停止），不重试不跳批。
- 不授权：重跑任何批、删除任何产物、改限额、改 writer、训练。
