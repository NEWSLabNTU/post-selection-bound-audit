# CL v0.81 P2：C-2 续跑配置与启动说明（草案）

状态：**DRAFT_NOT_FROZEN**。本地派生与本地测试；不部署、不启动、不连服务器。

时间约定：凡标"CST"的时间，均为服务器时间（UTC+08:00）。

**本文件中所有实时项均留空，标「待服务器预检」。** 四闸数字一律是**快照演练 / 夹具测试**，不是启动时的实时状态，不得写成"服务器四闸已通过"。

缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`V4` = `T5\cl75_driver_v4`。

## 1. 计划

| 项 | 值 |
|---|---|
| 计划 | `train-s02-batch-0002 → 0003 → 0004 → 0005 → 0001`，顺序固定 |
| 不含 | dev-v1。配置中没有任何把 dev 视为 PASS、ACCEPTED 或"已完成而跳过"的语义 |
| dev-v1 | `DEV_JUDGEMENT_FAILED + CLOSED_RESIDUAL`，残留 22,548,795,392 B 继续计入 committed（`HANDOFF.json` 第 283 行 `dev_residual`），待裁定 |
| 旧 HELD | `973eb53b…`（1,073,741,824 B）保留不动；它计入四闸的 reserved 与在途 |

## 2. 新配置与逐键对照

| 文件 | SHA-256 |
|---|---|
| 派生来源 `V4\stage_b\SERIAL_CONFIG_v4_BOUND.json`（= 服务器 `serial_config_v4.json`） | `0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3` |
| **新配置** `SERIAL_CONFIG_C2_DRAFT.json` | `3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02` |
| 逐键差异 `CONFIG_DIFF_C2.json` | `d44c8aef71f53652b046a5bef8300ba619838f539a03259e623d5b70c27b3f90` |
| 派生脚本 `build_c2_config.py` | 见 `CL81_REPORT.md` 文件清单 |

**派生时读取的本地证据**（SHA 均核对）
- `V4\HANDOFF.json` `9c20b9ec…`
- `V4\stage_c\evidence\receipt_reads\progress.jsonl.server` `074964ee…`
- `V4\SERIAL_RUN_REPORT_v4.md` `f283ea1c…`

第 9–20 批，HANDOFF 与 progress 的 token、回执 SHA、tree_state、committed_bytes 逐项一致；脚本断言。

| 键 | 旧 | 新 |
|---|---|---|
| `status` | `BOUND_FOR_STAGE_B` | `DRAFT_NOT_FROZEN` |
| `revision` | `CL v0.75 driver v4 (…b1022060…)` | `CL v0.81 P2 C-2 resume draft derived from serial_config_v4.json 0fb017ff…; driver v4 cannot run it unchanged …` |
| `resume.start` | `train-s02-batch-0009` | `train-s02-batch-0002` |
| `resume.prior_committed` | 第 6 批 r2、第 7 批（2 条） | 原 2 条不变，追加第 9–20 批 12 条 |
| `resume.stopped_pending_ruling` | （无） | 新增 dev-v1 一条，字段见下 |
| `c2` | （无） | 新增：`plan`、`start`、`through`、`order_source`、`not_in_plan`、`untouched`、`live_items_left_to_server_preflight`、`derived_from` |
| `sources` | 9 项 | 原 9 项不变，另加 4 项：本派生读取的 base 配置、HANDOFF、progress、报告 |
| 其余 34 个顶层键 | — | 逐键相同 |

追加到 `resume.prior_committed` 的 12 条，每条含：
- `receipt.path` = `P/runtime/task_CL75_h5_serial/<batch>/run-1793170699599229445/BATCH_RECEIPT.json`
- `receipt.sha256`
- `token`、`task_id`、`output_root`

新增的 `resume.stopped_pending_ruling`（dev-v1）字段：
- `token`、`task_id`、`output_root`
- 回执：路径与 `49df3b1b…`
- `outcome`、`ledger_state`
- `expected_tree_state_sha256` = `c9257f7b…`，取自 `stop.close_held.residual.tree_state_sha256`，见 P1(g)
- `committed_residual_bytes`
- `meaning`：not PASS, not ACCEPTED, not counted as done

**逐键相同的部分**
- `sequence`：= 驱动固定 `ORDER`，20 项，含 dev-v1 条目，但它不在计划区间内；
- `code_dir` / `code_sha256`：仍是 v4 的 11 个文件；
- `external_inflight_bytes`：42,422,243,329；
- `acceptance`；
- 合同 / 规则 / checker / 读取配置 / 外壳参数。

## 3. 起点、终点、顺序由哪些键与代码决定（`serial_driver.py` 567968a6）

| 决定项 | 代码 | 键 / 参数 |
|---|---|---|
| 顺序 | 第 43–44 行常量 `ORDER`（7…20、dev-v1、2…5、1） | `load_config` 第 136 行要求 `sequence` 的 batch_id 列表恰等于 `ORDER` |
| 起点 | argv[4]（第 1157 行）；第 1160–1161 行须在 `ORDER` 内且 start ≤ through | 第 146 行要求 `resume.start` == 常量 `RESUME_START`（第 45 行，= 第 9 批）；第 964 行要求 `seq[idx0]` == `resume.start` |
| 终点 | argv[5]，缺省 `ORDER[-1]`（第 1158 行） | — |
| 执行区间 | 第 1173 行 `idx0, idx_end`；第 1180–1185 行逐批执行，任何非 COMMITTED 即停 | — |
| 起点前各批 | 第 1019–1021 行：`seq[:idx0]` 每一批都须由 `resume.prior_committed`（第 967–990 行）或 `resume.accepted`（第 991–1018 行）覆盖 | `resume.prior_committed`、`resume.accepted` |
| 起点及以后 | 第 1022–1026 行：产物目录不得存在，不得已有 COMMITTED 回执 | 各批 `output_root` |
| 未来义务 | `future_obligations` 第 185–191 行，= `seq[idx+1:]` 各批预占 | C-2 下为第 3、4、5、1 批 |

**结论：v4 驱动不改代码不能执行 C-2。** 本地已测：

1. **派生配置（resume.start = 第 2 批）**
   - `load_config` → `SystemExit: resume start must be the registered train-s02-batch-0009`；
   - 在 WSL 中用真实驱动跑 `run … train-s02-batch-0002 train-s02-batch-0001`，结果相同，退出码 1，没有任何账本调用。
2. **只在测试中把 resume.start 放回第 9 批**
   - `load_config` 通过；
   - `start_problems` 第一条为 `start train-s02-batch-0002 is not the registered resume start train-s02-batch-0009`；
   - 并含 `dev-v1: earlier batch neither COMMITTED-checked nor ACCEPTED in the config`；
   - WSL 中真实驱动写出 `START_REFUSED_<run>.json`，退出码 3，账本请求只有 `status`。
3. **直接以 resume.start = 第 2 批调用 `start_problems`**
   - 除本机缺服务器文件造成的问题外，**唯一**的问题是上面 dev-v1 那一条。
   - 本机缺文件造成的 15 条：回执不可读、产物目录不存在、第 8 批 ACCEPTANCE 记录在服务器路径。

### 要执行 C-2 需要的代码改动（只列方案，待裁定；本任务不实现）

- **方案 1：v4.1 驱动**
  - (a) `RESUME_START` 改为接受第 2 批，或由配置给出并在启动时与审批行绑定；
  - (b) `start_problems` 新增 `resume.stopped_pending_ruling` 的核对：
    - 账本行 CLOSED_RESIDUAL；
    - `actual_written_bytes` = 计费残留；
    - task / 输出根一致；
    - 产物 `tree_state` = `c9257f7b…`；
    - 回执 SHA = `49df3b1b…`。

    该批算作"已核对、未通过、不计完成"。这是新增的续跑语义，须审阅。
  - 影响：`serial_driver.py` SHA 变，部署集与 `code_sha256` 随之变，需新部署。
- **方案 2：C-2 专用顺序**
  - 例如 `ORDER_C2 = 2,3,4,5,1`，序列中不含 dev；
  - 改动更大：`load_config` 的序列校验与 `future_obligations` 的口径都变。
- **两个方案共有的改动**
  - 预检脚本须改：现有 `remote_stage_c.decide()` 写死了第 9 批；
  - 本地已做 C-2 判据草案 `remote_decide_c2_draft.py`，见 §6。

## 4. 第 2–5、1 批的账本历史与输出根冲突（只按本地已有证据登记）

**来源**：`V4\stage_c\evidence\stdout.jsonl`（阶段 C 唯一一次 SSH 的输出）。
- `ledger_status` 行：RPC `status`，共 2,014 条预约；
- `server_clock` 为 **2026-10-28 14:49:06 CST**；
- `product_dirs` 与 `commit_tokens` 两行属同一次预检。

后续只有 `poll_020.json`（2026-10-29 09:07:41 CST）的非终态行与本批 token 列表。

| 批 | 账本中与该批相关的 autobot_h5 行 | 全量产物根（配置） | 是否同根 | 产物目录（14:49:06） | commit token |
|---|---|---|---|---|---|
| 第 1 批 | HELD `973eb53b…`，`…/data/h5/train-s02-batch-0001-autobot-sample-gate`，1,073,741,824 B，actual 0；另有 CLOSED_RESIDUAL `c7544df5…`，`…/data/h5/train-s02-batch-0001-autobot-sample-gate-recovery-v0-12`，actual 200,314,880 | `…/data/h5/train-s02-batch-0001-autobot-full` | **不同**：两个 sample-gate 根都不同于全量根 | 不存在 | ok |
| 第 2 批 | COMMITTED `a1c61922…`，`…/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/autobot_sample`，actual 537,100,288 | `…/data/h5/train-s02-batch-0002-autobot-full` | 不同 | 不存在 | ok |
| 第 3 批 | COMMITTED `53d5ef54…`，`…/train-s02-batch-0003/autobot_sample`，462,450,688 | `…/train-s02-batch-0003-autobot-full` | 不同 | 不存在 | ok |
| 第 4 批 | COMMITTED `4b45c73f…`，`…/train-s02-batch-0004/autobot_sample`，480,841,728 | `…/train-s02-batch-0004-autobot-full` | 不同 | 不存在 | ok |
| 第 5 批 | COMMITTED `7119e9b3…`，`…/train-s02-batch-0005/autobot_sample`，507,658,240 | `…/train-s02-batch-0005-autobot-full` | 不同 | 不存在 | ok |

**补充**
- 同一快照中，第 1 批另有 scenes 阶段 COMMITTED `3d00322a…`；第 2–5 批各有 64–74 条 scenes 阶段 COMMITTED 行。均不在 `data/h5`。
- 配置 `sequence[train-s02-batch-0001].note`（`0fb017ff…`）写明旧 HELD 的输出根不存在，且不是样本 H5。这是配置编写时的登记，不是新观测。
- 09:07:41 的 `poll_020` 只列出本次驱动的产物目录（dev-v1 与第 9–20 批），不能证明第 2–5、1 批目录此刻仍不存在。

**源码能证明的只是**：配置如何使用账本——起点前覆盖、起点后不存在产物与 COMMITTED 回执。它不能证明服务器当前状态。下列各项**待服务器预检**：
- 第 2–5、1 批产物目录现在不存在；
- 这五批没有 COMMITTED 回执；
- 账本非终态仍只有 `973eb53b…`；
- `c7544df5…` 仍为 CLOSED_RESIDUAL。

## 5. 四闸：沿用原公式与全部义务

### 公式

部署的 `shared_budget.evaluate`（`69d650f2…`），由阶段 C 的 `remote_stage_c.four_gates`（`4cebace2…`）原样调用。

- **在途** = RPC `inflight_unwritten_bytes`（含旧 HELD）+ max（配置外部在途 42,422,243,329，隔离账本 `immutable=1` 新读 ACTIVE+HELD 合计）。
- **next** = 第 2 批预占 R2。
- **future** = 计划内其后各批的预占，即第 3、4、5、1 批。

两种口径：
- A = 驱动口径；
- B = future 含 next。

判定：
- 实时：free − 在途 − next ≥ 4 TB；
- 完成：free − 在途 − future ≥ 4 TB；
- 每个阶段：committed + reserved + fixed + future ≤ cap，committed + reserved + fixed + next ≤ cap；
- `reserve_free_bytes` 必须恰为 4 TB。

**dev-v1 残留**是该阶段 committed 的一部分，继续计费。

### 预占（`d_parent.batch_reservation`，按 A 登记目标数）

| 批 | 目标数 | 预占 R |
|---|---:|---:|
| 第 2 批 | 37,291 | 32,432,517,120 |
| 第 3 批 | 37,193 | 32,348,696,576 |
| 第 4 批 | 33,900 | 29,532,135,424 |
| 第 5 批 | 34,286 | 29,862,289,408 |
| 第 1 批 | 15,772 | 14,026,940,416 |
| R2 之后合计 | | 105,770,061,824 |
| 五批合计 | | 138,202,578,944 |

### 实时项（全部待服务器预检）

| 项 | 值 |
|---|---|
| free（statvfs `f_bavail × f_frsize`，`project_root`） | 待服务器预检 |
| RPC `status`：各阶段 committed / reserved / fixed / cap、`inflight_unwritten_bytes`、`reserve_free_bytes`、全部预约 | 待服务器预检 |
| 隔离账本新读合计（先查 /proc 引用，再 `immutable=1`，读前读后 stat 不变） | 待服务器预检 |
| 外部在途取值 | 待服务器预检 |
| 四闸 A / B 结果 | 待服务器预检 |

### 快照演练（夹具；不是实时状态）

**输入**
- autobot_h5 阶段与预约列表：09:07:41 账本快照（`poll_020.json` `result.ledger`；`HANDOFF.json` `ledger_final`）。
  - committed 439,482,978,304、reserved 1,073,741,824、fixed 4,294,967,296、cap 1,100,000,000,000、在途 1,073,741,824。
- scenes / wayformer_h5 两个阶段：取 dev-v1 批开始时的记录（回执 `steps[0].result.stages`，2026-10-29 02:22 前后）。
- free：取 dev-v1 批开始时的 statvfs 7,700,769,947,648（回执 `steps[0].result.free`）。**已过时，仅作夹具。**
- 隔离新读：取阶段 C 预检值 40,333,881,345（`V4\stage_c\LAUNCH_NOTES.md` 第 49 行）。**仅作夹具。**

**读数**

| 量 | A（future = 第 3、4、5、1 批） | B（future 含第 2 批） | 界限 |
|---|---:|---:|---|
| 在途 | 43,495,985,153 | 43,495,985,153 | — |
| 实时：free − 在途 − next | 7,624,841,445,375 | 7,624,841,445,375 | ≥ 4,000,000,000,000 |
| 完成：free − 在途 − future | 7,551,503,900,671 | 7,519,071,383,551 | ≥ 4,000,000,000,000 |
| 阶段：committed + reserved + fixed + future | 550,621,749,248 | 583,054,266,368 | ≤ 1,100,000,000,000 |
| 阶段：committed + reserved + fixed + next | 477,284,204,544 | 477,284,204,544 | ≤ 1,100,000,000,000 |

- 结果：A、B 在夹具上均为 passed。
- 手算与 `shared_budget.evaluate` 的读数逐项相等，见 `evidence\test_c2_local.out.json` 的 `C_decide_c2_draft.snapshot_rehearsal`。
- **措辞**：快照演练 / 夹具测试通过。

**分支夹具**（均符合预期）

| 夹具 | 结果 |
|---|---|
| free 只让 B 不过 | 只停 `four_gates_B_including_next` |
| free = 4 TB | A、B 都停 |
| committed 推到使 base + next > cap | A、B 都停 |
| 新读值 = 配置值 − 1 | 取配置值（max 规则），通过 |

## 6. C-2 预检判据草案（`remote_decide_c2_draft.py`；本地夹具测试，未发往服务器）

### 判据（共 24 项）

- `nvidia_smi_rc0`
- `config_sha`：等于新配置 SHA
- `load_config`：用将要部署的驱动；v4 下必不过，见 §3
- `config_code_sha256_as_payload`
- `config_resume_start_is_batch2`
- `plan_is_c2_without_dev`：`ORDER[start..through]` 恰为 2、3、4、5、1，且不含 dev-v1
- `code_dir_exact`
- `control_dir_is_stage_c_end_state`：`poll_020` 控制目录 18 项 + C-2 配置；SHA 待服务器预检
- `ledger_status_rpc`
- `non_terminal_only_old_held`
- `dev_v1_closed_residual_as_billed`
- `batch8_closed_residual`
- `batches_9_20_committed_as_billed`
- `resume_start_problems_empty`
- `commit_tokens_all_ok`：5 批
- `product_dirs_absent`：5 批
- `batch1_full_root_differs_from_old_held_root`
- `isolation_no_reference_all_opened_unchanged`
- `isolation_fresh_not_above_configured`
- `bound_files_present_and_equal`
- `interpreter_present`
- `user_manager_running`
- `four_gates_A_driver` / `four_gates_B_including_next`

与阶段 C 的差别：去掉了"dev 2,915 个场景"一项（dev 不跑）。

### 测试 `tests\test_c2_local.py`

- 夹具全过；
- 17 个判据各有一个变体，每个只让对应判据失败；
- `plan`（through 改为第 5 批）、`start_9`、`batch1` 同根，三个静态变体；
- 四个闸门分支。

结果：**PASS（快照演练 / 夹具测试通过）**。

## 7. 本地演练与回归

| 测试 | 结果 | 证据 |
|---|---|---|
| `tests\test_c2_local.py`（A：v4 拒绝 C-2；B：现有 `decide()` 拒绝 C-2 观测；C：C-2 判据与四闸快照演练） | PASS | `evidence\test_c2_local.out.json` |
| `tests\rehearse_c2_wsl.py`（WSL；复用 `stage_b3\rehearse_stage_b3_wsl.setup` 与 `stage_c\rehearse_stage_c_wsl.FAKE`；真实 v4 驱动） | PASS：两例都拒绝 | `evidence\rehearse_c2_wsl.out.json` |
| `V4\stage_c\test_decide_c.py` 原样回归（工具未改；从 cl81 目录以 `python -B` 运行） | PASS | `evidence\regression_cl75_test_decide_c.out.json` |

B 部分的结果：现有 `remote_stage_c.decide()` 对 C-2 观测停在以下判据：
- `config_resume_start_is_batch9`
- `commit_tokens_all_ok`（写死 18 批）
- `product_dirs_absent`（写死 18 批）
- `dev_scenes_present_and_equal`
- `control_dir_is_b3_state`、`acceptance_record_sha`

因此现有预检工具不能原样复用。

## 8. 没有做的事

- 没有部署、没有启动、没有任何 SSH；
- 没有改 `V4` 下任何文件；
- 没有关闭旧 HELD，没有改 dev-v1 残留。

**下一步各自另批**：
- 驱动改动方案（§3）的裁定与实现；
- 服务器只读预检（§5、§6 的实时项）；
- C-2 部署与启动。
