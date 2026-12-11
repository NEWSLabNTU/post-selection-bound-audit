# CL v0.75 阶段 A 报告：串行驱动 v4 与测试（本地）

## 0. 依据、范围与结论状态

**依据文件**（本次实际读取，SHA-256 完整值）：

| 文件 | SHA-256 | 备注 |
|---|---|---|
| `cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_APPROVED.md` | `b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005` | 首行标注 **修订版 12:00**；同目录 `…_DRAFT.md` 与之逐字节相同（SHA 相同） |
| `cl74_contract_revision\PROMPT_CL_v0_75_driver_v4_accept_resume.md` | `9d228c986df01444b5e97de15115ffadd5b0b927b5c568012bf5c18d735a9481` | 更新版，本次按此执行 |

**范围**
- 只做阶段 A：在本地实现驱动 v4，并完成测试与演练。
- 未连服务器，未部署，未执行阶段 B、C。
- 未改动任何既有文件：v3 驱动、v2.1 验证器、stage0 与 r2 代码、writer、provenance 补丁、supervisor 均原样。
- 新文件全部在 `cl75_driver_v4\` 下。
- 本地演练用到的 WSL `/var/tmp` 与临时目录均为本机演练草稿，已清理。

**用户追加要求的落实**：“先生成并绑定 S、再调用 checker”的顺序，在 worker 实现中强制执行（§3.1），在流程测试中覆盖（§4.2）。

**结论状态**：新增测试与三套既有测试全部 PASS（明细见 §4）。交付后停，等待“批准 CL v0.75 阶段 B”。

---

## 1. 改动文件清单与 SHA

**新增或改动（部署集）**

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `serial_driver.py`（v4，`cl75-serial-v4`） | `567968a686765a4173adb3b8790b2ba998790c137edfbf161379917ecbcdfdd4` | 由 v3（`7103dded…`，原样保留）改出，见 §3 |
| `expected_set.py`（新） | `99d29000aa949bea1eeae9c390687d0066cce1cbe7fb19af2a8e2484a08f0568` | EXPECT / ACCEPT_EXPECT 外壳内的 worker：S、E_recalc、绑定 S 后调用 checker |
| `v4_rules.py`（新） | `a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b` | §3.4(ii) 比较器、成员比较、§3.3 D 归类、§3.4(iv) 裁定匹配（纯函数） |
| `verify_full_h5.py`（v2.2） | `a379a0df8cab35e55349d0c0a9ea12d9e2db5384afd5122731984a881d4ee3dd` | 只增加输出路径参数，见 §6(2) |
| `inputs\a_ego_exclusions.json`（派生输入） | `069876ae391810d09f870e395c4d6a3ddc20057494f9c11a6162c590e464d979` | A 名单中 ego 未入选的 17,341 个锚点，各附 A 的 ego 排除行；由 `inputs\build_a_ego_exclusions.py`（`a9247261…`）从 `355221cd…` 与 `c68bc38a…` 只读派生，原因集合只有一种：`["trajectory_filter_vehicle_moving_distance_lt_2m"]` |

**未改动（部署集中原样沿用）**

| 文件 | SHA-256 |
|---|---|
| `dev_filter_confirm.py` | `c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0` |
| `d_parent.py` | `1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03` |
| `run_full_autobot_h5.py` | `e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f` |
| `base_dataset_provenance.py` | `8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6` |
| `shared_budget.py` | `69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4` |
| `ledger_client.py` | `b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805` |
| `supervisor.py`（v2） | `4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f` |

**本地工具与配置（不部署，或部署前另核）**

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `local_ledgers.py` | `5bbefd804630fb17317ac8af953d51f242658328df33f39a9a78a9e49fc2ed85` | 本机只追加登记：`ACCEPTANCE_LEDGER.jsonl` / `REVIEW_RULINGS.jsonl`；重复 token 或 ruling_id 拒绝，既有字节不动 |
| `config\SERIAL_CONFIG_TEMPLATE_v4.json` | `c6da553cd141501562fd165ae1cbc1fc17c14f8ac9e0d9a1881594558a75271e` | 由 v0.72 绑定配置（`22602f06…`）派生，经驱动自身 `load_config` 校验通过；状态为 TEMPLATE_STAGE_A |
| `config\build_config_v4.py` | `d473cfa7766ed6d3710366375e6d1ef290ab1a61a9bc39d34d33c7d0b74f996c` | 模板生成器 |

**测试与演练脚本（`tests\`）**

| 文件 | SHA-256 |
|---|---|
| `test_v4_rules.py` | `78deaaa1…` |
| `test_expected_set_worker.py` | `55b7eeca…` |
| `test_serial_driver_v4.py` | `1104b1e6…` |
| `test_verify_v2_2.py` | `4d8a2bed…` |
| `test_accept_shell_landlock_wsl.py` | `980625de…` |
| `test_local_and_config.py` | `f93b0f0f…` |
| `rehearsal_env.py` | `e4055fb5…` |
| `rehearse_full_batch.py` | `a9371342…` |

**配置模板相对 v0.72 的改动，只有这些**
- schema 改为 `cl75-serial-config-v4`；
- 代码目录改为 `P/code/task_CL75_h5_serial_v4`（原代码目录下的输入路径同步改指），控制目录改为 `P/runtime/task_CL75_h5_serial`；
- `code_sha256` 换为上表 11 个文件；
- 新增绑定：已批准修订版 SHA、规则版本 `cl74-v0.74-rev1200-b1022060`、checker SHA `dee55254…`、MetaDrive SHA `f4b440f4…`、`a_ego_exclusions`；
- 新增 `resume`：
  - 起始批固定为第 9 批；
  - 第 6 批 r2 的 COMMITTED 回执 `a4e760c5…`，token `c8f9bda2…`；
  - 第 7 批的 COMMITTED 回执 `2cf74cfa…`，token `12840f22…`；
  - 第 8 批 ACCEPTANCE 记录路径：`P/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_b7e7505a….json`；
- 新增 `acceptance`：第 8 批 token `b7e7505a…`，close_held 回执 `85ae617f…`（v0.72 第 8 批 BATCH_RECEIPT），期望 tree_state `096c41814e9b7b49ee30a7cede055bfd5adf2575dccccadd13c8cfbf2765a5da`。

各批的 `sequence` 绑定（含 18 个 `file_list` SHA）与 v0.72 逐字段相同，只有输入目录名不同（测试 `test_config_template_and_write_path_unchanged`）。

## 2. WRITE 路径文件 SHA 不变的证明 — 已核

- **部署集中的 WRITE 路径文件**：`run_full_autobot_h5.py`、`base_dataset_provenance.py`、`supervisor.py`、`d_parent.py`（WRITE plan 构造）、`shared_budget.py`、`ledger_client.py`。v4 模板 `code_sha256` 中的值与 v0.72 部署清单（PAYLOAD_MANIFEST）及 stage0 / r2 原件逐一相同（见 §1 表；测试断言逐项相等）。
- **服务器上的 writer W、checker 与 UniTraj 源码**：模板中的 `e_dir`、`e_sha256`（W `74afc0e0…`、checker `dee55254…` 等 7 个）、`unitraj_root`、`unitraj_source_sha256`（base_dataset `c190bd89…`、autobot_dataset `620f04d3…`）、`provenance_base_dataset`（`8eb457b6…`）、`read_config`、外壳参数（`memory_max_bytes` 12 GiB、`tmpfs_bytes` 2 GiB、`rlimit_as_bytes`、`wall_seconds`），均与 v0.72 绑定配置相同。测试断言逐键相等。
- **WRITE plan 构造**：v4 对 WRITE 角色直接调用未改动的 `d_parent.build_plan`，因此 FSIZE = 预占、写域 = 产物目录，与 v3 相同。

## 3. v4 实现要点（对照修订 §3、§4、§6）

### 3.1 训练批流程与“先生成并绑定 S、再调用 checker”

`run_train_batch` 是 `d_parent.run_batch` 的逐步拷贝，`d_parent` 本身不改。步骤依次为：
1. 四闸 → 预占一次 → `authorize_write(0, R)` 一次；
2. **WRITE**：路径不变。WRITE 内部 checker 的期望仍来自 A；若它只以 `RuntimeError: checker exited 1` 失败，按 `train_write_accept` 接受。条件为：supervisor 记 worker 退出 1、无 stop_reason、无 `gate_report_error`、checker 代码 `dee55254`、provenance PASS、全部场景经受护读取、A 期望计数与登记相符。其他失败一律停；
3. 退出证明；
4. **EXPECT 外壳**：第三外壳方式，supervisor v2 为 PID 1；写域为产物目录，与 VERIFY 相同；FSIZE = R。worker `expected_set.py` 在同一进程内按以下顺序执行：
   - (1) 按 manifest 路径逐场景核 SHA，原生 `read_scenario` 读取，不经 `file_list.pkl`；
   - (2) **E_stored**：对场景的深拷贝（保留原始存储的 `object_summary`）走 `preprocess` → 冻结 `trajectory_filter`，取 VEHICLE 集合；
   - (3) **E_recalc**：另取场景深拷贝，配独立的 metadata 副本；其 summary 用绑定的 `get_object_summary` 由深拷贝的 tracks 计算，再走同一路径；存储 summary 的摘要在前后各算一次，必须相同；
   - (4) 逐 track 做 §3.4(ii) 字段比较，并记录 §3.3 的身份事实；
   - (5) **把 S 写成 checker 输入并计算 SHA**：A 格式的 `expected_targets.csv.gz`（确定性 gzip）、每锚点带 `start_token` 的 `expected_sample.json`，以及在 `checker_plan_s.json` 中绑定这两者的 SHA。identities 与 0.h5 绑定取自 WRITE 时的 `checker_plan.json`；
   - (6) **然后**以该 plan 调用绑定的 checker（`dee55254`，代码不改），其期望来源即为 S；
   - (7) 写出 `expected_set.json`。其中包含 S、E_recalc 与 S 的差异、字段统计、输入身份、checker 的输入（字节与 SHA）与输出，以及四个时间点：`s_scan_done ≤ s_inputs_bound ≤ checker_started ≤ checker_ended`；
5. 退出证明 → **判定** `judge_expected`（见 3.2）；
6. **VERIFY**：验证器 v2.2，检查不变 → 退出证明 → product checks；
7. 两次快照 → commit → `progress.jsonl`。

checker 期望改为 S 的实现方式：S 样本的每个锚点都带 `start_token`，因此 checker 走 `EXISTING_FROZEN_START_TOKEN` 身份路径（与第 1 批相同），不再读 conversion binding。conversion binding 原本那几项核对（start_token、窗口时间戳 SHA、锚点 token）改由 worker 逐锚点核对，并在 §3.3 中按类 II 判定。checker 代码未改。

### 3.2 判定 `judge_expected`

各状态按以下优先级报出：

| 状态 | 条件 |
|---|---|
| `EXPECT_INVALID` | 输入身份不符，具体任一项：schema、plan SHA、规则版本、修订版 SHA、manifest / A / 身份绑定、base_dataset `c190bd89`、MetaDrive SHA、dev_filter_confirm / v4_rules / worker SHA、过滤器配置（past_len 21、future_len 60、interval 1、only_train_on_ego False、object_type ['VEHICLE']）；或场景未全数读取；或存储 summary 被改动；或出现 preprocess 异常 / 过滤器未调用 |
| `ORDER_VIOLATION` | checker 在 S 写出并绑定之前启动 |
| `MEMBERSHIP_MISMATCH` | 任一锚点 E_recalc ≠ E_stored（§3.4(i)）；任何裁定都不豁免 |
| `PENDING_REVIEW` | 任一字段超出 §3.4(ii) 规则，或 track 集合不同；只有 `accept-residual --ruling` 可放行精确匹配的条目 |
| `S_NE_H` | 绑定核对：checker 消费的 plan / targets / sample SHA 等于 worker 写出并绑定的 SHA，且样本内容即 S；checker 的 PASS 与计数；H（identity 表实际 ≥ 1 的身份）与 S 比较：缺 / 多 / 重复 / 未映射均为 0 |
| `D_BLOCKED` | §3.3：类 II、反向差异或未归类任一非 0；类 I 通过并登记 |

### 3.3 失败处置（§3.2）与状态分记

任一判据不满足时：
1. 抛出 Stop，下一批不进行；
2. hold → close_held；
3. 账本拒绝时，`ledger_errors` 记录异常类型、代码与原文；不截断 actual、不扩展、不重试。

回执分别记录：
- `verification_status`；
- `ledger_state`：取自 RPC status；
- `ledger_unsettled`；
- `status_label`：例如 `PENDING_REVIEW + 未结清`、`PENDING_REVIEW + CLOSED_RESIDUAL`、`PASS + COMMITTED`。

### 3.4 `accept-residual`（§4）

**参数**：`batch_id token output_root 期望tree_state manifest_SHA [--ruling <file>]`。参数必须与配置中的 acceptance 目标逐项一致，否则退出。

**账本接口**：只能通过 `StatusOnly` 代理访问账本，代理只暴露 `status()`。静态测试确认该函数中不出现 reserve / authorize_write / commit / hold / close_held / extend 调用。

**三层核验**：
- (a) **文件**：close_held 记录的 token / state / `files_modified_or_deleted false` / 残余 tree_state 等于期望值；当前产物的 tree_state 等于残余记录；计算 0.h5 与 provenance.jsonl 的 SHA；
- (b) **计费与退出**：RPC 状态为 CLOSED_RESIDUAL，actual 等于已计费残余，task / output 一致；退出证明模式为 `PID_START_IDENTITY_EXITED`；无进程引用产物；
- (c) **修订规则**：ACCEPT_EXPECT（S / E_recalc + checker，期望为 S）与 ACCEPT_VERIFY（v2.2，`report_path` 指向验收目录，第 8 批 `compare=true`）两个外壳。两者写域只有控制目录下 `acceptance/<token>/run-*`，产物目录只读。

**收尾**：最后重算产物身份，必须与开始时相同，tree_state 必须等于期望值。全部通过才以 `xb` 写 `acceptance/ACCEPTANCE_<token>.json`。记录字段：
- token、artifact_id、batch_id、0.h5 / provenance SHA、tree_state；
- S 文件 SHA、各类计数、验证报告 SHA；
- 裁定时间（服务器钟，CST）、规则版本、修订版名称 / 标签 / SHA；
- 驱动版本、配置 SHA、ruling_id。

记录同时打印到 stdout，供本机 `local_ledgers.py acceptance` 追加进本机登记。

### 3.5 续跑检查与 dev

**续跑**：起始批必须为第 9 批，且由启动参数显式给出（配置与 `start_problems` 双重限制）。启动前核对：
- 第 6 批 r2 与第 7 批：账本 COMMITTED，回执 SHA 绑定，产物 tree_state 与内容清单等于回执；
- 第 8 批：ACCEPTANCE 记录逐字段核对（schema、result PASS、token、batch、output_root、规则版本、修订版 SHA），并当场重算 tree_state、0.h5 / provenance SHA；账本 CLOSED_RESIDUAL，actual、task、output 与记录一致；
- 第 9 批及之后：无产物目录，无 COMMITTED 回执。

**dev**：判定语义与 v3 逐行相同。只新增两处：统一格式的 `difference_report`（键与训练批相同：expected_source / S_count / A_count / counts / details / passed），以及失败时的账本状态分记。

## 4. 测试结果（逐条；原始输出在 `evidence\local_tests\`）

### 4.1 `test_v4_rules.py`：18/18 PASS

| 用例 | 结果 |
|---|---|
| 全等 | PASS |
| 1 ulp 只登记（within_tolerance） | PASS |
| 8-spacing 边界：恰在容差内通过；再多 1 ulp 即 exceeds | PASS |
| 近零浮点（abs < 1）以尺度 1 计，容差 1.7763568394002505e-15 | PASS |
| 整数字段差 1 → int_mismatch | PASS |
| NaN / +Inf / −Inf → nonfinite | PASS |
| 缺键 / int 与 float 类型不符 / 形状不符（含同元素数不同形状，不广播）/ dtype 种类不符 / 不规则数组 | PASS |
| `type` / `object_id` 逐字 | PASS |
| 数组逐元素 | PASS |
| 阈值处 1 ulp：成员不同但数值在容差内 | PASS |
| 类 I 通过 | PASS |
| 类 I 各条件不满足 → 未归类：其他排除原因、无排除行、同锚点非 ego 不一致、E_recalc 丢 ego | PASS |
| 类 II：锚点不在 A、A id 不在场景、时间戳 SHA 不符、A 锚点不在 manifest | PASS |
| 反向差异 | PASS |
| 非 ego 正向差异 → 未归类 | PASS |
| 裁定只放行精确匹配；存储值不同或现算值变化 → 仍待审 | PASS |
| 浮点裁定：现算值在容差内放行，超出则不放行 | PASS |
| 裁定绑定 / 规则版本 / 分类 / 不可裁定类型（nonfinite）均拒绝 | PASS |

### 4.2 `test_serial_driver_v4.py`：19/19 PASS

真实账本代码、真实 d_parent / shared_budget，加伪外壳。

| 用例 | 结果与要点 |
|---|---|
| **流程：先生成并绑定 S、再调用 checker（第 9–11 批）** | PASS。步骤顺序逐一断言：reserve → authorize → WRITE → 退出证明 → **EXPECT（S → 绑定 → checker）** → 退出证明 → **expected_set_judgement** → VERIFY → 退出证明 → product checks → 两次快照 → commit；外壳顺序为 WRITE、EXPECT、VERIFY；`s_inputs_bound ≤ checker_started`；状态 `PASS + COMMITTED` |
| checker 在 S 绑定前启动 → `ORDER_VIOLATION` | PASS。停在第 9 批，第 10 批未预占 |
| checker 消费的是 A 而非 S → `S_NE_H`（“checker consumed the S targets”） | PASS |
| 类 I 通过并登记（class_I_count = 1 进入 progress） | PASS |
| 类 II / 反向 / 未归类 / 类 I 原因不符 → `D_BLOCKED`；S ≠ H → `S_NE_H` | PASS。均不进入下一批 |
| E_recalc 与 S 成员不同，数值差在容差内（1 ulp）→ `MEMBERSHIP_MISMATCH` | PASS |
| 成员相同、整数字段差 1 → `PENDING_REVIEW`，不进入下一批，`PENDING_REVIEW + CLOSED_RESIDUAL` | PASS |
| PENDING_REVIEW 且 close_held 被拒（进程引用）→ 账本 HELD，`PENDING_REVIEW + 未结清`，账本原文 “process still references HELD output root …” | PASS |
| 超额：0.h5 逻辑大小 > R → hold 被拒，“invalid held-byte checkpoint”（STATE_REJECTED）→ 保持 ACTIVE、未结清，无 close_held、无 extend，下一批未预占 | PASS |
| WRITE 只以 checker exit 1 失败 → 接受后按 S 判定 COMMITTED；WRITE 其他失败 → 停，且不进入 EXPECT | PASS |
| 残留接受通过 → ACCEPTANCE 写出，字段完整；无任何账本写调用；两个验收外壳写域只有 `acceptance/<token>/run-*`；产物 tree_state 不变；随后从第 9 批续跑通过 | PASS |
| 残留接受：产物在 close_held 后多出文件 → tree_state 不一致，拒绝（不写记录）；期望 tree_state 参数不符 → 退出 | PASS |
| 残留接受：账本状态 HELD（非 CLOSED_RESIDUAL）→ 拒绝 | PASS |
| 裁定：无裁定时 `PENDING_REVIEW` 拒绝；精确裁定放行（`numeric_released_by_ruling = 1`）；数值变化后同一裁定 → 仍拒绝 | PASS |
| 成员不一致 + 裁定 → 仍拒绝（`MEMBERSHIP_MISMATCH`） | PASS |
| 续跑拒绝：起始批为第 10 或第 7 批；ACCEPTANCE 的 result / 0.h5 SHA / 规则版本 / token 被改；第 7 批账本非 COMMITTED；ACCEPTANCE 记录缺失 → 均退出码 3，第 9 批未预占 | PASS |
| 全序列：第 9–20 批 → dev → 第 2–5 批 → 第 1 批，18 批全部 COMMITTED；dev 的 `difference_report` 与训练批同键；dev 判定（FILTER_CONFIRMED 1 + NO_CENTER_OBJECTS_FILTER_CONFIRMED 1）与 v3 相同；第 1 批 §1.1 为 NOT_APPLICABLE | PASS |
| 配置拒绝：规则版本 / 修订版 SHA / 续跑起点 / code_sha256 缺文件 / 批次身份绑定不唯一 | PASS |
| 静态检查：v4 四个代码文件无 remove / unlink / rmtree / truncate / rename / kill；`accept_residual` 中无账本写调用，账本句柄仅为 StatusOnly | PASS |

### 4.3 `test_expected_set_worker.py`：7/7 PASS

真实 `expected_set.py` 运行在真实场景内容上（见 §5.1），每份输出都交真实的 `judge_expected` 判定。

| 用例 | 结果与要点 |
|---|---|
| S 绑定先于 checker | PASS。时间点 scan ≤ bound ≤ checker_start；替身 checker 运行时 `expected_set.json` 尚不存在，且已逐一核对它拿到的输入 SHA。第一次 A 为空 → `D_BLOCKED`；第二次 A = S 且锚点 0 的 ego 排除原因为移动距离 → `PASS`，类 I = 1 |
| E_recalc 独立副本 | PASS。某车辆存储 summary 改为 1.5 m（位置给出 ≥ 2.5 m）：E_stored 不含、E_recalc 含；另一车辆存储改为 2.5 m（位置 < 1.5 m）：E_stored 含、E_recalc 不含。存储 summary 摘要前后相同 → `MEMBERSHIP_MISMATCH`（并含 `PENDING_REVIEW`） |
| 1 ulp 只登记 | PASS。within_tolerance 1 条，差 7.105e-15，无 out-of-rule |
| 整数字段 +1（行人的 continuous_valid_length）→ `PENDING_REVIEW` | PASS |
| NaN 与缺键 → nonfinite + key_set_mismatch → `PENDING_REVIEW` | PASS |
| H ≠ S（替身 checker 丢一个 ego）→ `S_NE_H` | PASS |
| manifest 中场景 SHA 不符 → `EXPECT_INVALID` | PASS |

### 4.4 其余新增测试

| 测试 | 结果 |
|---|---|
| `test_verify_v2_2.py` | PASS，见 §6(2) |
| `test_accept_shell_landlock_wsl.py` | PASS，见 §5.3 |
| `test_local_and_config.py`（3/3） | PASS。两个登记只追加：既有字节保持为前缀，重复键、非 PASS 记录、别的规则版本、无效裁定均拒绝且登记不变；模板与 WRITE 路径 SHA 证明见 §2 |

### 4.5 既有三套测试重跑（输出在 `evidence\local_tests\regression\`）

| 套件 | 文件 | 结果 |
|---|---|---|
| CL63（v3 驱动等，未改） | `test_serial_driver.py` / `test_dev_filter_confirm.py` / `test_dev_inputs_and_config.py` / `test_verify_v2_1.py` | 全部 PASS |
| v0.66 | `batches_1_5\tests\test_batch1_and_config_1_5.py` | PASS |
| r2 | `stage1r2\code\tests\test_supervisor_v2.py` | PASS |

## 5. 本地演练记录

### 5.1 worker 真实代码演练

**真实代码**：
- 绑定的 UniTraj `base_dataset.py`（`c190bd89`）、`autobot_dataset.py`（`620f04d3`）、`common_utils.py`、`types.py`；
- MetaDrive `scenario_description.py`（`f4b440f4`）与 `type.py`；
- ScenarioNet `common_utils.py`；
- 部署版 `dev_filter_confirm.py`、E 包（W `74afc0e0`，用于 CONFIG）；
- torch（本机 2.8.0+cpu）。

**场景**：本机早期 mini 导出的 6 个真实 ScenarioNet nuPlan 场景，大小 2.1–4.5 MB，含真实地图与全部 agent（第一个场景 66 个 track）。它们只有 51 帧（5 s），preprocess 会在前面补齐，导致第 20 帧无效、S 为空。因此演练专用地把每条轨迹按末速度外推 30 帧补到 81 帧，再按转换器 `update_summaries` 的做法用绑定函数重算存储 summary。地图与 agent 不变。

**替身（只在本机）**：h5py、omegaconf、hydra（模块级装饰器）、MetaDrive 文件读取函数（同为 `pickle.load` + `ScenarioDescription(data)`）、`metadrive.utils.math`、`unitraj.utils.visualization`；另外 checker 用替身，它核验收到的 S 输入，并报告 H = S（或按测试注入差异）。

**观测（6 个场景，未修改）**：
- 原始导出的存储 summary 与现算值有 3 条差 ≤ 3.55e-15，记为 within_tolerance，只登记；
- 补齐后 S = 56 个三元组。

### 5.2 全批 S / E_recalc 耗时与内存演练（3,617 场景，即第 8 批的场景数）

**做法**：6 个已补齐的真实场景各复制成独立文件，共 3,617 个，每个有唯一 scenario_id。worker 在子进程中运行，父进程每 0.25 s 用 psutil 采样一次。

**结果**（`evidence\rehearsal\full_batch_timing.json`）：

| 量 | 值 |
|---|---|
| 场景读取 / 失败 | 3,617 / 0 |
| S 三元组 | 33,767（第 8 批实际 S 为 33,590，量级相同） |
| 比较 track 数 | 171,243 |
| 成员不一致 / out-of-rule | 0 / 0 |
| 扫描（S + E_recalc + 字段比较） | 1,126.2 s，即每场景 0.311 s |
| import（含 torch） | 4.4 s |
| S 写出与绑定 | 0.145 s |
| worker 总计 / 墙钟 | 1,131.5 s / 1,132.4 s |
| CPU | user 943.9 s，system 74.2 s（单线程；OMP / MKL / OPENBLAS = 1） |
| 峰值 RSS / 峰值工作集 | 289,984,512 B / 311,574,528 B |
| `expected_set.json` | 9,335,059 B |

**前两次尝试作废，已如实保留**：
- `rehearse_full_batch.attempt1_INVALID_…`：用硬链接，6 个导出名重复，worker 正确拒绝了其余场景，实际只扫了 6 个；
- `…attempt2_INVALID_…`：演练脚本在改 id 之前取名。

两次都被演练守卫或场景计数发现，没有用来出数。

**口径限制（不是服务器实测）**：
- Windows 主机，3,617 个文件刚写出，大概率在页缓存中；
- checker 为替身，不哈希 23 GB 的 0.h5，也不重读场景；
- 服务器上 torch 等的 import 内存更大。

### 5.3 验收外壳写域（WSL Landlock）

**环境**：WSL Ubuntu 22.04，内核 6.18.33.2，Landlock ABI 7；不含 systemd-run（WSL 无 user bus）。

**做法**：真实 supervisor v2（`4c741ed7`），unshare 后运行；外壳段由 v4 驱动的 `shell_section` 生成，即 ACCEPT_EXPECT 实际使用的配置。

**结果**：
- 对产物目录的写入全部 PermissionError：新建、追加、截断、mkdir、rename、unlink 六种；
- 读产物正常；
- 写验收目录成功；
- 产物目录列表与 SHA 前后相同；
- 回执写在验收目录；
- 可写规则只有 `/tmp`、`/dev/shm`（命名空间私有）、验收目录、`/dev/null`。

**演练中的一个观测**：supervisor 会在 `/tmp` 挂私有 tmpfs，所以放在 `/tmp` 下的目录在外壳内不可见，首次运行因此报 FileNotFoundError；测试树改放 `/var/tmp` 后通过。服务器上的控制目录与产物目录在 `P/` 下，不受此影响。

## 6. 三项必带证据

### (1) `provenance.jsonl` 的逐条追加是否受写前 Quota 检查 — 已核：**不受写前检查；只受滞后的扫描检查**

**写入路径（不经 Quota）**：
- provenance 补丁 `base_dataset_provenance.py`（`8eb457b6`）第 117 行：`provenance = open(os.path.join(self.cache_path, 'provenance.jsonl'), 'x', encoding='utf-8')`。这是普通的缓冲文本文件，不是 `BoundedFile`，也不经 `quota.write_new`；
- 第 152 行：每条记录调用 `_cl61_write_line(provenance, …)`；第 1137–1144 行中只有 `handle.write(json.dumps(...) + '\n')`，追加前没有任何 Quota 调用；
- 第 156 行：`provenance.close()`。

**Quota 怎样看到它（只在事后）**：
- 同一循环里的 H5 写入经过 Quota。W 的 `native_write` 在第 425 行把被导入模块的 `h5py` 换成 `guarded_file`（第 418–423 行，`BoundedFile`）。run_full 第 85–88 行把 provenance 副本注册为 `unitraj.datasets.base_dataset`（第 87 行），因此补丁第 119 行的 `h5py.File(hdf5_path, 'w')` 拿到的就是受护文件；
- `BoundedFile.write`（W 第 386–389 行）每次写前调用 `quota.check`。`check` 扫描产物目录全部文件的 `st_size`（W 第 347–354 行），会把 provenance.jsonl **已落盘的部分**计入“全部文件逻辑和”和“非 0.h5 文件和”；
- provenance 各行在该记录的 H5 写入之后才追加（补丁第 142–146 行在前，第 152 行在后）；Python 文本缓冲（默认 8,192 B）中未落盘的部分扫描不到；
- 最后一次 H5 写入之后追加和 close 时落盘的部分，由 run_full 第 272 行 `quota.write_new(output / 'native.log', …)` 的写前、写后两次 `check`（W 第 371、376 行）覆盖。

**结论**：provenance 的增长受滞后检查：下一次 H5 写或下一次 `write_new` 时，超限即 RuntimeError → worker 退出 1 → hold。不存在“每次追加前”的 Quota 判定。内核级只有 `RLIMIT_FSIZE = R` 的逐文件兜底（supervisor L254）。

### (2) 验证器 v2.2 — 确需

v2.1 把报告固定写到 `output / 'verification.json'`（第 262 行）。验收要求产物目录只读、报告写到控制目录，所以确需改动。

**diff**（全部改动；`test_verify_v2_2.py` 逐行断言）：

```
3a4,5
> v2.2 (CL v0.75): optional plan.verify.report_path (residual acceptance writes the report outside the read-only
> product dir); every check and the report content are unchanged.
25c27
< VERSION = 'v2.1'
---
> VERSION = 'v2.2'
262c264,265
<     with open(output / 'verification.json', 'xb') as handle:
---
>     report = Path(plan['report_path']) if plan.get('report_path') else output / 'verification.json'  # v2.2
>     with open(report, 'xb') as handle:
```

**回归**：v2.1 与 v2.2 在 v2.1 测试的全部夹具上，`verification.json` 除 `version` 外逐字段相同，退出码相同：

| 夹具 | compare | 结果 |
|---|---|---|
| 带留存比较的 PASS | true | PASS |
| 串行路径 PASS | true | PASS |
| 样本记录不等 | true | FAIL |
| 签名失败 | true | FAIL |
| dev 类产物 | false | PASS |

**report_path**：报告只落在指定路径；产物目录不产生报告；内容与默认路径相同；已存在的报告不会被覆盖（`xb` → FileExistsError）。

### (3) 全批 S / E_recalc 检查的实测耗时与内存

**本地实测**（§5.2，3,617 场景）：扫描 1,126 s（0.311 s / 场景），总计 1,132 s，峰值 RSS 290 MB。

**已有的服务器数据点（非本阶段测得）**：
- v0.73 只读外壳：单场景，2–3 次 preprocess + summary，外壳 19.2 s（含 import）；worker `ru_maxrss` 850,364 KiB；scope `memory.peak` 1,069,047,808；
- 第 8 批 WRITE 内 checker：`checker_plan.json` mtime 02:02:30 → `checker.stdout.json` mtime 02:11:11（服务器 CST），约 521 s；EXPECT 中 checker 再跑一遍，量级相同。

**全批服务器实测**：阶段 B 第 8 批 `accept-residual` 的 ACCEPT_EXPECT 外壳就是同一个全批检查（3,617 场景），回执中会记 `ru_maxrss`、`memory.peak` 与 `expected_set.json` 的 `timing`。外壳墙钟上限沿用 `wall_seconds` 21,600 s。

## 7. 观测事实与待阶段 B 核对的事项

- **产物文件数**：训练批的产物目录会有 16 个文件（WRITE 12 + VERIFY 2 + EXPECT 2），正好等于上限 N = 16（`d_parent.MAX_FILES`，合同 §2）。若再多出任何文件，product checks 会判失败。
- **checker 的期望改为 S 之后**：身份路径由 `HASH_BOUND_C_CONVERSION_ROWS` 变为 `EXISTING_FROZEN_START_TOKEN`。conversion binding 的三项核对由 worker 承担，判为类 II（§3.1）。这一实现选择请审查方在批准阶段 B 时知悉。
- **每个训练批多出的时间**：EXPECT 外壳（全批 S 扫描 + 第二次 checker）。本地扫描约 19 min，服务器上 checker 约 9 min；服务器实际值待测。
- **裁定文件**：`accept-residual --ruling` 需要服务器上可读的裁定文件。本阶段未产生任何裁定，`REVIEW_RULINGS.jsonl` 与 `ACCEPTANCE_LEDGER.jsonl` 均未创建。
- **§2.5 的成立条件**：绑定 devkit 五处的读取属阶段 B，本阶段未做。
- **配置模板**：其中的服务器路径（v0.72 回执、r2 回执、ACCEPTANCE 记录）只按本地取回件的 SHA 绑定。阶段 B 部署前需按阶段 B 的预检再核，驱动在使用时也会再核 SHA。

---

**交付后停。等待“批准 CL v0.75 阶段 B”。**
