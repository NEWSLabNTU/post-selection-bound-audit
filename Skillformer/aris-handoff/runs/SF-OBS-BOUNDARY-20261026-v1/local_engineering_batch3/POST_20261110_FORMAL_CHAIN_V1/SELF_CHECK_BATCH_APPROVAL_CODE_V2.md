# Self-check before code review round 2: batch approval (amendment v5.2, design v4)

Author: Claude Opus 5.5, 2026-11-11. Same-family self-check, not a review. Round 1: `CODEX_REVIEW_BATCH_APPROVAL_CODE_ATTEMPT1/RESPONSE_TEXT.md` (BLOCK, 2 items, 2 notes). Self-check V1 still describes everything that did not change.

中文摘要：
- **第 1 项（固定截止时间约束动作到期）：**
  - `validate_approval` 对批次成员要求动作的本地到期不晚于本次重新算出的批次有效期；
  - 执行器算出到期后立即核对，放不进有效期就在任何 gate 步骤之前拒绝；动作上限和运行授权投影都不变。
  - 回归（真实执行器、gate、runner；SSH 注入并计数），启动和 readback 两种动作各测两种情况：
    - E：执行器自身的检查拒绝；
    - R：测试补丁只对执行器和 gate 解除批次上限，由 runner 里真实的 `validate_approval` 拒绝。
  - 四种组合的动作 SSH 都是 0 次。
- **第 2 项（REPORT_USER 之后不再有远程调用）：**
  - 包装器对 readback 要求 amended_state 恰好给出 AWAIT_READBACK(该 launch, i)，这样就复用了现有的顺序规则和前序规则；
  - 批次成员的监控也要求 amended_state 正在等待本任务的 readback。
  - 回归 `seq`：
    - r1 以非传输类失败关闭时，r2 的探针、时钟和监控 SSH 都是 0 次；
    - r1 之前就调 r3，被拒；
    - UNRESOLVED、RUNNING_BY_READBACK 和已证实的传输失败，仍放行各 1 次。
- **两条非阻断意见：**
  - 代码清单补上原站点进程（RERUN_V1 命名空间）的 4 个文件，测试也在那个命名空间里探测，现在是 45 个 Python 文件；
  - 设计版本注释改为 v4。
- 测试：本地 approval 6/6、calls 13/13；服务器回归见文末。

## 1. Item 1: the batch deadline bounds every action's expiry

| Where | Change |
|---|---|
| common `validate_approval` | for a member: `expiry <= instant(record["batch_valid_until_utc"])` (the view's freshly derived validity: window end, reply + 7 d, fixed `until_utc`), after the window-end check; used by the executor's precheck, the gate at init/open and the runner before SSH |
| executor (`derive_executor_v14.py` appended swap) | right after `local_expiry` is derived: `guarded("batch_validity", local_expiry <= batch_valid_until_utc)`. It refuses before the approval precheck and before any gate step. The action limits, the margins, the clock conversion and the launch's run-authorization projection are unchanged, so no shorter approval is ever constructed. |

**Regression** (walk `deadline`, policy copies, a batch with `until_utc` = prepare + 25 min, still valid at every step):

| Case | Action | Refused by | Action SSH |
|---|---|---|---|
| L_E | item 2 launch (needs about 20 h) | executor step `batch_validity` (before init) | 0 |
| L_R | the same, with the executor's and the gate's batch bound lifted by a declared test patch | the runner's real `validate_approval`: "approval expiry is after the batch validity" | 0 |
| R1_E | item 2 readback 1 (about 36 min), after a synthetic launch registration as in walk_rerun_v3 | executor `batch_validity` | 0 |
| R1_R | the same, with the patch as in L_R | the runner's real `validate_approval` | 0 |

Each case had its own wrapper slots, its own real VPN check (wdv1–wdv4) and the real gate (child process in E; in-process in R, so that the patch reaches it). Evidence: `RERUN_V1_241/test-evidence/wb_wb3/DEADLINE_L_*.json` and `wb_wb4/DEADLINE_R1_*.json`.

## 2. Item 2: REPORT_USER ends the batch's remote calls

| Where | Change |
|---|---|
| wrapper `turn`, readbacks | In addition to the old checks: `amended.decide(policy, record_root)` must give `AWAIT_READBACK` for this launch with `readback_index == i`. This reuses amended_state's sequence accounting and the gate's `predecessor_eligible`, through amended_state's own rule. |
| monitor `authorize`, members only | `amended.decide` (live policy: the chain's record root; a copy: `<bindings>/A4_ACTIONS`) must give `AWAIT_READBACK` for this task. Otherwise: "monitoring has ended". The single-approval path is unchanged. |

**Regression** (walk `seq` on wb5; item 2's launch went through the real chain to LAUNCH_UNKNOWN; policy variants; injected tools count calls):

| Case | amended_state | r2 probe / clock / monitor calls |
|---|---|---|
| r1 READBACK_FAILED, stderr a traceback (phase other) | REPORT_USER | 0 / 0 / 0 |
| no r1, an r3 call | AWAIT_READBACK 1 | r3 probe and clock refused (0 / 0); the monitor is allowed (it awaits r1) |
| r1 UNRESOLVED | AWAIT_READBACK 2 | 1 / 1 / 1 |
| r1 RUNNING_BY_READBACK | AWAIT_READBACK 2 | 1 / 1 / 1 |
| r1 READBACK_FAILED, ssh connect timeout (transport_connect) | AWAIT_READBACK 2 | 1 / 1 / 1 |

Evidence: `wb_wb5/SEQ.json`. The wb5 progression (`PREPARE`, `LAUNCH2`, `LFAIL`) was repeated under the fixed code, with the same outcome as wb2. The turn check refused the Q item with 0 SSH.

## 3. Notes

- **Inventory.** It now includes the original-site namespace:
  - `RERUN_V1/classify_attempt_v1.py`, which the 241 classifier requires to be byte-equal before it calls it;
  - `RERUN_V1/a4_detached_supervisor_v15.py` and `RERUN_V1/a4_remote_stage_v17r.py`, the classifier's in-function imports there;
  - `POST_20261106_SHARED_GPU_V1/a4_action_wire_v3.py`, the wire that namespace resolves.

  `test_inventory` runs a second fresh interpreter in `RERUN_V1`. It covers `chain_for(original)` and those imports, and requires the union to equal the inventory (45 Python files and 2 other files).
- **Version comments.** They now say design v4.
- **Unchanged disclosures.** The turn check is beyond the design text. The walk fixtures are synthetic, as listed. The batch suites run locally. The real mixed-site verification is still required.
