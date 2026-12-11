# Package 2f: batch-E launch fix and recovery from a proven non-start, design V3 (2026-11-16)

中文摘要（V3 新增）：
- **V2 的复审结果：** Codex 第 2 轮 BLOCK（CODEX_REVIEW_ATTEMPT41，GPT-6），只有一个阻断项。问题出在门的新撤回分支：它先提交策略，再逐行撤回账本里的待定发射。如果中途停下：
  - 门不能重跑，因为 record-result 已经关闭；
  - 恢复工具也不收这种状态，它只认旧版 remote v18 的 LAUNCH_UNKNOWN。
  
  结果会剩下待定行，等于在新分支上重现了 D3。
- **V3 的修法（第 3A 节）：** 新增一个独立的本地入口 `P2F/finish_proven_withdraw_v1.py`，专门补完"已记录、带证明的 v18f 拒绝"的撤回。它：
  - 用发射所属的执行链重新核验记录；
  - 要求策略条目处于已记录的释放并锁定状态，发射身份相同；
  - 只撤回这次发射仍待定的行；已完成的撤回只有在指向同一份记录结果时才接受；
  - 不写策略，不发 SSH，不需要读回。
  
  门和这个入口共用同一个撤回函数。它和旧 v18 那条按错误字符串判断的恢复路径完全分开。测试 T4c 在策略提交之后、各行撤回之间各中断一次，再通过这个入口续做，最后让新批次走通 init、open 和 register_launch。
- **非阻断意见的处理：**
  - 第 3 条：写明恢复工具续做的边界（第 3.4 节）。写入器留下审计文件或 pending 文件时，工具停下来报告，不覆盖任何证据。探测超过 30 分钟时，另写一个只写一次的续做记录钉住新探测，原恢复记录不改；
  - 第 4 条：释放占用和撤回账本分开。占用由证明决定（冻结行为不变）；撤回还要求 ledger_launch_registered 为 true。T4 的预期已相应改正；
  - 第 5、6 条：写入实现要求。

V2 摘要（保留）：
- **V1 的复审结果：** BLOCK（API_REVIEW_ATTEMPT16，fable-5.2）。V2 逐条回答三个阻断项和 11 条非阻断意见，依据都是冻结代码的原文（第 6 节对照表）。
- **用户已决定（2026-11-16）：** 回复"Yes, proceed with 2f"，批准三件事：做 2f 并在复审通过后冻结、用恢复工具恢复 b1、用新批次重发 Q1。之后又回复"复审改为由我发给codex"，所以从本包起改由 Codex 经用户转发复审。V1 非阻断第 1 条已由这次决定关闭。
- **B1 的关键事实：** 冻结账本已有 `launch_withdrawn` 这个事件，读账本的代码只检查事件名、键集合和链条，不检查撤回的理由；"SSH 调用数必须为 0"这条只写在写入方法里。所以 V2 不新增事件，也不加键：
  - 新模块 attempt_ledger_v2f 只增加一个写入方法 `launch_withdrawn_on_proof`，写出的仍是 `launch_withdrawn` 事件，证明记录的 SHA 放在已有的 action_record_sha256 字段；
  - 所有者记录不变（仍为 "attempt_ledger_v2"），文件格式逐字节不变；
  - 第 1.1 节列出了全部 13 个导入账本的模块，它们都不用改。
- **B2 的关键事实：**
  - 策略写入器 v8 的 `write_entry` 对 init 以外的任何模式都走同一条"只改目标条目"的路径，恢复工具用新的审计模式名 `recover-nonstart`；
  - 恢复后条目状态保持 LAUNCH_UNKNOWN（历史事实），占用改为 RELEASED_NEVER_STARTED，并钉住恢复记录。conflict、dependencies 和读回顺序检查只把 LAUNCHED、LAUNCH_UNKNOWN、RUNNING_BY_READBACK 当作活跃占用（common 的 ACTIVE），所以恢复后放行，b1 也不能再被读回；
  - 尝试 ID 会复用：common 第 614 行要求 attempt id 等于 s2_k(尝试数+1)，撤回后尝试数仍为 0，所以 b2 用的仍是 s2_k1_<行>。冻结设计里"无 SSH 撤回"本来就是这样复用的，V1 说"不复用"是错的；
  - 新增端到端测试：恢复之后，用 b2 形状的发射跑 init、open 和 register_launch。
- **B3 的关键事实：** supervisor v17 只读 launch.json 和 task_spec.json；控制文件由 stage v20（check_batch / check_continuation）和 entry v3 读取。V2 的测试 1 在 241 的 CPU 上做以下事情：
  - 真实的 remote v18f 写入测试任务根目录，并真实启动 supervisor v17 的 watchdog；
  - supervisor 再启动一个阶段垫片，垫片调用真实的 stage v20 check_batch 检查真实写入的控制文件，然后写 batch_state.json；
  - 由真实的 supervisor 写出 RUNNING，真实的 launch_ack 返回 LAUNCHED。
  
  只替换阶段入口这一个文件，不训练，不用 GPU。

## 0a. Round-2 table (CODEX_REVIEW_ATTEMPT41, BLOCK)
| item | V3 answer | section |
|---|---|---|
| B1 partial gate withdrawal has no callable path | new local entry point `P2F/finish_proven_withdraw_v1.py`, sharing one withdrawal function with gate v26f; it re-verifies through the launch's own chain; it is separate from the legacy v18 recovery | 3A |
| B1 test | T4c: interrupt after the policy commit and between row withdrawals; resume through the entry point; a fresh batch passes init, open and register_launch | 4 |
| NB1 documentation | the v2f docstring states that `launch_withdrawn` now has two writers: the frozen ssh-calls-0 method and the proof method, with their conditions | 1.1 |
| NB2 writer configuration | the tool sets `POLICY_ENTRY`, `AUDIT_SCHEMA` and `AUTHORIZATION_SWITCHES` exactly as the gate does (gate v26c lines 93-95) | 3.3 |
| NB3 resume limits | stated case by case; leftover writer audit or pending files stop the tool for an operator report; a stale probe is replaced through a write-once resume record; the recovery record is never changed | 3.4 |
| NB4 occupancy vs ledger | occupancy release follows the proof alone (frozen behaviour); ledger withdrawal also needs `ledger_launch_registered is True`; T4 is corrected | 2.2, 4 |
| NB5 remote | pairing and size checks kept; only failures before `write_files` is entered are pre-write refusals; a failed or timed-out absence check gives no proof and no withdrawal | 2.1 |
| NB6 T1 bundle | the test bundle's config lists the test bytes (shim and genuine-stage copy); it is not evidence about production bundle bytes; at the shim's exit the test asserts terminal cleanup and no descendants, not a training result | 4 |

## 0. Round-1 table (API_REVIEW_ATTEMPT16, BLOCK)
| item | V2 answer | section |
|---|---|---|
| B1 owner record | kept: LEDGER_VERSION stays "attempt_ledger_v2"; the format is unchanged, so LEDGER_OWNER.json stays valid | 1.1 |
| B1 frozen readers | no new event: v2f writes the existing `launch_withdrawn`; all 13 importers enumerated, none changes | 1.1 |
| B1 proof location | in `action_record_sha256` (the launch SUMMARY SHA from the gate, or the recovery record SHA from the tool); no new key | 1.1 |
| B2 writer mode | writer v8 `write_entry(..., mode="recover-nonstart", build)` (generic non-init path, lines 312-356) | 3.3 |
| B2 post-recovery entry | exact entry given; status LAUNCH_UNKNOWN kept, occupancy RELEASED_NEVER_STARTED, `nonstart_recovery` pin | 3.3 |
| B2 attempt id | reused (`s2_k1_<row>`), forced by common v26c line 614; V1 was wrong | 1.2 |
| B2 end-to-end test | T5 (recovery then b2 init/open/register) and T4b (gate path then b2) | 4 |
| B3 supervisor | T1 runs the real supervisor v17 as a real process on a real batch-E task root through RUNNING | 4 |
| NB1 scope | closed by the user's decision "Yes, proceed with 2f" (AMENDMENT_REQUEST.md, 2026-11-16) | 5 |
| NB2 resumability | the tool resumes from any partial state with the same recovery record | 3.4 |
| NB3 refusals | all four added | 3.2 |
| NB4 record verification | the tool calls the chain's `runner.record_result` for the launch and every readback | 3.2 |
| NB5 root present | T2c | 4 |
| NB6 four EXTRA controls | T1b | 4 |
| NB7 proof label | "PIDFD_PREFLIGHT" accepted knowingly; accept stays a name swap | 2.1 |
| NB8 gate condition | the new branch requires `ledger_launch_registered is True` | 2.2 |
| NB9 window check | moved inside the launch refusal path | 2.1 |
| NB10 probe | the tool reads a probe record; it makes no SSH call | 3.1 |
| NB11 line numbers | `def batch_controls` is line 170, the subtraction is line 171 | 1 |

## 1. Defects (unchanged from V1, line numbers fixed)
- **D1:** remote v18 `batch_controls` (def at line 170, the set subtraction at line 171) exempts only task_spec.json and continuation.json. Every batch-E launch carries task/gates.json, so every batch-E launch is refused at the `batch_controls(files)` call in `launch()`, before `base.write_files`.
- **D2:** `run()` maps every exception from `launch()` to LAUNCH_UNKNOWN with exit 0.
- **D3:** gate v26c record-result queues "withdraw" only when `transport_started is False`; ledger `launch_withdrawn` requires `launch_ssh_calls == 0`. A refused launch with a proof releases the occupancy but leaves the ledger launches pending.
- **D4:** b1 is LAUNCH_UNKNOWN; reconcile refuses UNRESOLVED; record-result is closed by `completed_action`.

### 1.1 Ledger coexistence (B1)
Facts in the frozen `P2B/attempt_ledger_v2.py`:
- `_check_transition` checks the key set (TRANSITION_KEYS), the schema, `event in EVENTS`, field shapes and the chain. It never looks at why a `launch_withdrawn` happened.
- `state()` derives `pending` only from the record's `pending_launch` field. A `launch_withdrawn` record has `pending_launch` null and leaves the history unchanged.
- The rule "ssh calls == 0" exists only in the writer method `launch_withdrawn` (`_require(type(launch_ssh_calls) is int and launch_ssh_calls == 0, ...)`).

Design:
- New module `P2F/attempt_ledger_v2f.py`, derived by script from the frozen v2. It keeps `LEDGER_VERSION = "attempt_ledger_v2"` (this names the on-disk format, which is unchanged), EVENTS, TRANSITION_KEYS, the owner record and every reader byte-for-byte. It adds one writer method:
  ```
  launch_withdrawn_on_proof(row, attempt_id, action_entry, action_record_sha256, proof, rulings=None)
  ```
  It requires:
  - `pending` is not None, `pending["attempt_id"] == attempt_id` and `pending["launch_entry"] == action_entry`, so only the launch's own entry withdraws its own pending launch;
  - `proof` exactly equals one of two shapes:
    - (a) the accepted remote never-started proof `{"schema": NEVER_STARTED_SCHEMA, "phase": "PIDFD_PREFLIGHT", "task_root_absent": true, "marker_child_spawned": false}`;
    - (b) a recovery record `{"schema": "skillformer_s2_nonstart_recovery_v1", ...}` whose canonical bytes hash to `action_record_sha256`. The record is read from its pinned path, and its `launch_entry`, `plan_sha256` and per-row `attempt_id` must match.
  
  It then calls the frozen `_write(row, history, "launch_withdrawn", ..., pending=None)` with `action_record_sha256` set to the summary SHA (a) or the recovery record SHA (b). The Q-lock freeze in `_write` still applies.
- The frozen `launch_withdrawn` (ssh_calls == 0) is unchanged in v2f.
- **Documentation (round-2 NB1):** the v2f module docstring states the semantics. A `launch_withdrawn` transition now has two writers:
  - the frozen method, when the launch made no SSH call (`action_record_sha256` = the launch summary SHA, summary `transport_started` false);
  - the proof method, when an SSH call was made but non-start is proven (`action_record_sha256` = the launch summary SHA carrying the remote proof, or the recovery record SHA).
  
  In both cases the attempt never entered the history. The frozen v2 docstring is not edited. The two writers are told apart by what `action_record_sha256` pins.
- Every module that imports `attempt_ledger_v2` was found by searching all of local_engineering_batch3 (tests, fixtures, walks and PRE_EDIT excluded):

  | module | role | change |
  |---|---|---|
  | P2B/attempt_ledger_v2.py | the ledger | none |
  | P2B/make_e_plan_v1.py | plan registration (register_plan) | none |
  | P2B/prepare_step2_v2.py (2b, frozen) | prepare | none |
  | P2E/prepare_step2_v2c.py (2e, frozen) | prepare (reads state/histories) | none |
  | P2B/q1_results_collect_v1.py | Q1 collector (reads histories) | none |
  | P2B/q_lock_registry_v1.py | Q lock (reads histories) | none |
  | CHAIN_S2E/a4_action_common_v26.py | frozen chain s2e | none (retired for batch E) |
  | CHAIN_S2EC/a4_action_common_v26c.py | frozen chain s2ec | none (retired after 2f freeze) |
  | CHAIN_S2N/a4_action_common_v27.py, P2C/prepare_enf_v1.py | E-nf (later) | none |
  | P2B_BUILD_PARTS/derive_attempt_ledger_v2.py, derive_common_v26.py, P2C_BUILD_PARTS/derive_chain_s2n.py | build scripts | none |

  The U inputs, the continuation records and the server-side stage v20 `check_continuation` read history files (h*.json via `current_history_bytes` or the snapshot), never transitions, and `launch_withdrawn` leaves the history bytes unchanged. Nothing outside the ledger module parses t*.json; a search for t-file reads found none.
- Only the gate v26f proven-withdraw step, the finisher (3A) and the recovery tool import v2f. Every other path keeps importing the frozen v2, which reads the new records as ordinary withdrawals. The test suite T3 reads v2f-written rows with the frozen v2, prepare v2c, the collector and the q-lock registry.

### 1.2 Attempt id after a withdrawal (B2)
- common v26c `check_ledger_admission` (line 614) requires `attempt_id == "s2_k%d_%s" % (len(history["attempts"]) + 1, rid)`, and prepare v2c generates the same (line 432).
- A withdrawn launch never enters the history, so the next launch of the row is again `s2_k1_<row>`. This is also what the frozen design does after an ssh-calls-0 withdrawal.
- `register_launch` compares the id and the request SHA only with history attempts, so the reuse is admitted. The b2 request SHA differs anyway, because the batch name changes the task root and paths.
- The b1 attempt stays recorded in the ledger transitions (t1 register_launch, t2 launch_withdrawn with the proof SHA), in the b1 policy entry and in the recovery record.
- On the server, b1 wrote nothing (task root absent), and b2 uses another task root and bundle root, so the reused id never collides with a file.
- V1's "the attempt id is never reused" is withdrawn.

## 2. Fixes in chain s2ef (derived from the frozen s2ec by script; frozen files untouched)
### 2.1 remote v18f (SSH payload file; the supervisor and the bundle are unchanged)
- `batch_controls`: `names = set(files) - ({"task_spec.json"} | EXTRA_CONTROLS)` with `EXTRA_CONTROLS = {"gates.json", "q_lock.json", "joint_identity_decision.json", "continuation.json"}`. The test asserts it equals common's EXTRA_CONTROLS. The pairing check on the remaining names is unchanged.
- `launch()` is split at `base.write_files`. Every check before it raises `PreWriteRefusal(ValueError)`:
  - the stage check, own_root and the root/bundle check;
  - the cutoff check, `verify_files`, `package` and `batch_controls`;
  - the size check, the role and codec roots, and `proc.before`.
- `run()`, for `task-launch` only:
  - the transport window check ("transport authorization window insufficient") moves into the same refusal path (NB9);
  - a `PreWriteRefusal` gives `outcome LAUNCH_REFUSED`, the error and exit 2, plus `never_started = preflight_nonstart(target, deadline)` when that returns a proof. That is the existing `proc.supported()` branch's shape.
  - If the root exists, the proof is None, and the result is LAUNCH_REFUSED without proof. The gate then keeps the occupancy LAUNCH_UNKNOWN (current behaviour, T2c).
  - Any exception after the first write keeps LAUNCH_UNKNOWN.
  - Readback actions are unchanged.
- **Implementation requirements (round-2 NB5):**
  - the pairing check and the size check are kept unchanged;
  - `PreWriteRefusal` is raised only by checks that run before `base.write_files` is entered. Implementation: a flag `entered_write` is set immediately before the call, and any exception with the flag set maps to LAUNCH_UNKNOWN, whatever its type;
  - if `preflight_nonstart` fails, raises or times out, the response carries no proof. The gate then neither releases nor withdraws.
- **Proof label (NB7):** the proof keeps phase "PIDFD_PREFLIGHT". It is produced by the same `preflight_nonstart` (root absent checked with O_NOFOLLOW; no marker child, because the only Popen in `launch()` comes after `write_files`). So accept v17f stays a name swap. The label names the check, not the moment.

### 2.2 gate v26f
Two separate decisions (round-2 NB4):
- **Occupancy (unchanged frozen line):** LAUNCH_REFUSED with a validated never_started proof sets `remote_occupancy` to RELEASED_NEVER_STARTED, whatever `ledger_launch_registered` says. A proof of absence establishes that nothing runs, even if no ledger launch was registered.
- **Ledger withdrawal (new):** record-result of a task-launch also queues ("proven_withdraw", plan, summary_pin, proof) when all of these hold:
  - status `LAUNCH_REFUSED`, with `evidence["launch_result"]["never_started"]` present (validated by accept v17f);
  - `summary["ledger_launch_registered"] is True` (NB8) and `summary["transport_started"] is True`.
  
  `ledger_step` hands it to the shared function `proven_withdraw(launch_plan, name, summary_pin, proof, ledger_root)` in common v26f (3A.3).
- The existing ssh-calls-0 "withdraw" branch is unchanged.
- Like the existing steps, the ledger step runs after the policy write. A failure there raises (stop and report). Record-result cannot be repeated (gate lines 196-197), so the remaining rows are finished by the finisher entry point (3A), never by the gate and never by the legacy recovery tool.

### 2.3 Name cascade (as in 2e)
- common v26f: CHAIN_FILES names the f files plus `P2F/attempt_ledger_v2f.py` and `P2F/finish_proven_withdraw_v1.py`, and it adds the shared function `proven_withdraw` (3A.3). Nothing else changes.
- gate v26f: the proven-withdraw step (2.2); otherwise name swaps.
- runner v26f: SOURCES names `a4_detached_remote_v18f`. Supervisor v17 imports `a4_action_remote_v7` from the bundle, not remote v18 (supervisor line 71), so the bundle is unchanged.
- accept v17f, accept_evidence v2f, executor v16f, bindings v2f: name swaps only.
- prepare v2c, supervisor v17 and stage v20 are unchanged. The bundle file set is unchanged (common `bundle_files`).

## 3A. Finisher `P2F/finish_proven_withdraw_v1.py` (round-2 B1; for chain s2ef launches recorded by gate v26f)
This entry point is only for a launch whose record-result already happened under gate v26f with a remote v18f never-started proof, and whose ledger withdrawals did not all complete. It is separate from the legacy recovery tool (section 3): it uses no error-string list, no readback and no probe, and it writes no policy.

### 3A.1 Inputs
- The bindings folder of the launch (LAUNCH_FINAL.json and its SHA).
- The live policy path (read only).
- The launch record folder (SUMMARY.json, stdout.bin).
- `--ledger-root` (default LEDGER_S2; copies in tests).

### 3A.2 Checks (any failure refuses; nothing is written before all pass)
- **Chain:** the launch plan's `chain_sha256` equals chain s2ef's (`c.chain_pins()` of common v26f, the same check `validate_plan` makes at common v26c line 400), so the record is re-verified by the chain that produced it.
- **Policy entry** (the recorded released and locked state):
  - schema, entry, plan pin and chain equal the launch plan's;
  - status LAUNCH_REFUSED, completed_action task-launch, remote_occupancy RELEASED_NEVER_STARTED;
  - execution_forbidden true and no true switch;
  - `launch_result.never_started` equal to the accepted proof shape;
  - result_summary_sha256 equal to SHA(SUMMARY.json).
- **Record:**
  - runner v26f `record_result(record, plan, plan_pin, summary, target_plan=..., marker=...)` reproduces the entry's recorded `launch_result` exactly, the proof included;
  - summary status LAUNCH_REFUSED, ledger_launch_registered true, transport_started true.
- **Ledger rows** (for each run of the launch, attempt id from the launch's requests):
  - pending with `attempt_id` equal and `launch_entry` equal to the entry → to withdraw;
  - no pending launch, with the last transition `launch_withdrawn`, the same `attempt_id`, `action_entry` equal to the entry and `action_record_sha256` equal to the summary SHA → already done (accepted only for this same recorded result);
  - anything else refuses (another attempt pending, a withdrawal pinning another record, a history attempt with this id, no ledger).

### 3A.3 Writes
- Only the rows still pending, through the same function the gate uses: `proven_withdraw` in common v26f. That function applies the row rules of 3A.2 and calls v2f `launch_withdrawn_on_proof(row, attempt_id, name, summary_sha, proof)`.
- Because both paths share the function, the gate is also safe to re-enter a row that is already withdrawn.
- No policy write, no audit, no SSH.
- It prints a canonical result listing the withdrawn and already-done rows. The operator console keeps it.

### 3A.4 Use
- It is a local engineering completion step, run after a reported gate stop.
- It is covered by the 2f decision, like the gate rule it completes.
- The next per-action review of the replacement launch sees its console.

## 3. Legacy recovery tool `P2F/recover_nonstart_v1.py` (local; for frozen-remote-v18 launches with the b1 evidence)
### 3.1 Inputs (all paths explicit; no SSH)
1. The bindings folder of the launch (LAUNCH_FINAL.json and its SHA) and the live policy path with its before-SHA.
2. The launch record folder A4_ACTIONS/<entry>/ATTEMPT1 (SUMMARY.json, stdout.bin).
3. Every readback record of the launch named in the policy (`<entry>_r1..r3`).
4. A probe record: the label of a fresh read-only probe (readonly_server_probe_v2), at most 30 min old, with its INSPECTION.json at CLEAR. The tool reads the files and makes no SSH call (NB10).
5. The user decision citation (AMENDMENT_REQUEST.md section and its SHA).

### 3.2 Checks (any failure refuses; nothing is written before all pass)
- **Policy entry of the launch:**
  - status LAUNCH_UNKNOWN, completed_action task-launch, remote_occupancy LAUNCH_UNKNOWN;
  - execution_forbidden true, no true switch, `terminal_by_readback` absent or None;
  - result_summary_sha256 equal to SHA(SUMMARY.json); no `nonstart_recovery` key, except on resume (3.4).
- **Launch record:**
  - `runner.record_result(record, plan, plan_pin, summary, target_plan=..., marker=...)` of chain s2ec reproduces the policy's recorded evidence (NB4);
  - summary transport_started true, ledger_launch_registered true, outcome LAUNCH_UNKNOWN;
  - the remote error is exactly one of the strings that frozen v18 raises only at the `batch_controls` call or the size check right after it (all before `write_files`): "step-2 batch control names differ", "step-2 batch controls are not one policy and one request per run", "detached batch control size differs".
- **Remote version:** the launch plan's runner SOURCES pin `a4_detached_remote_v18` with SHA a0f8f234… (the string list is v18-specific; NB3).
- **Readbacks:**
  - every `<entry>_r*` entry in the policy is READBACK_PASS, its plan's target is this launch (entry and plan SHA; NB3), and `runner.record_result` reproduces `readback_result.outcome == "UNRESOLVED"` with the remote reason task_root_absent;
  - none is open (OPEN_ONCE) or locked unused;
  - at least one exists.
- **Probe:**
  - CLEAR and at most 30 min old, from 241;
  - no process command line contains the launch entry name or the task root path. The marker is passed through the environment, so the command line is what a probe can see. The supervisor's command line contains the root (common line 917).
- **Ledger:** each row of the launch has `pending.attempt_id` equal to the plan's attempt id and `pending.launch_entry` equal to the entry; on resume it may instead already be withdrawn with this record's SHA (3.4).

### 3.3 Writes
1. **Recovery record** `E_B1/RECOVERY/NONSTART_RECOVERY.json` (write-once, canonical), schema skillformer_s2_nonstart_recovery_v1. It contains:
   - launch entry, plan SHA, summary SHA, stdout SHA, the remote error;
   - per readback: entry, summary SHA, outcome and reason;
   - probe label, INSPECTION SHA and time;
   - per row: run id and attempt id;
   - remote v18 SHA, tool SHA, user decision citation.
2. **Policy**, through writer v8 `write_entry(policy, audit, before_sha, "recover-nonstart", build)`:
   - The writer is loaded and configured exactly as gate v26c does it (lines 92-95): `c.load_exact(c.TOOLS / "update_execution_policy_gate_v8.py", c.GATE_WRITER_SHA, ...)`, `POLICY_ENTRY = <launch entry>`, `AUDIT_SCHEMA = c.AUDIT_SCHEMA`, `AUTHORIZATION_SWITCHES = c.ALL_AUTH` (round-2 NB2).
   - The writer's non-init path (lines 330-356) replaces only the target entry and audits the mode name.
   - `build(before)` re-checks 3.2 on `before` and returns `dict(before, remote_occupancy="RELEASED_NEVER_STARTED", nonstart_recovery={"path": <record>, "sha256": <sha>})`; status, completed_action, the summary pin and every other key stay as they are.
   - The audit goes to `E_B1/RECOVERY/AUDIT_recover-nonstart.json`.
   
   Released reading, confirmed in common v26c and v23:
   - `conflict` blocks only occupancies in ACTIVE = {LAUNCHED, LAUNCH_UNKNOWN, RUNNING_BY_READBACK};
   - `readback_target` and `check_readback_sequence` require ACTIVE, so b1 takes no further readback;
   - `evidence_target` requires RELEASED plus COMPLETE, so b1 takes no evidence readback;
   - `dependencies` does not read the launch entry.
   
   T5 checks each of these on the recovered entry, and also checks `read_policy` and the hourly monitor script.
3. **Ledger:** v2f `launch_withdrawn_on_proof(row, attempt_id, entry, record_sha, record)` for each pending row.

### 3.4 Resume, case by case (round-1 NB2, round-2 NB3)
Writer v8 refuses an existing audit path (line 315) and an existing pending path (line 341). It writes the audit and then the pending policy before it replaces the live policy (lines 351-353). So resume is limited to the cases below. Every other state stops for an operator report, and the tool never deletes, renames or overwrites a file.

| state found | action |
|---|---|
| R0: no record | full run (3.2 checks, record, policy, ledger) |
| R1: record exists; policy entry unchanged (LAUNCH_UNKNOWN, no `nonstart_recovery`); no recovery audit file and no `<policy>.gate-v8-recover-nonstart.pending` | The record is re-read and must equal what the current evidence rebuilds, except for the probe fields. The probe in the record is used if it is still at most 30 min old. Otherwise a new fresh probe is required and pinned in a write-once resume record `E_B1/RECOVERY/RESUME_<n>.json` (n = 1, 2, …; it holds the record SHA, the new probe label, its INSPECTION SHA and time). The policy write then uses the audit path `AUDIT_recover-nonstart_<n>.json` and `nonstart_recovery` pins the record plus the latest resume record. The recovery record itself is never changed. |
| R2: policy entry already has `nonstart_recovery` pinning this record (and the resume record, if any) | the policy step is skipped; the ledger step runs; no probe is needed, because non-start was fixed by the record and the occupancy is already released |
| R3: rows partly withdrawn | rows withdrawn with this record's SHA (last transition `launch_withdrawn`, same attempt and entry) are skipped; pending rows are withdrawn |
| S1: a recovery audit file exists but the policy SHA is still its before-SHA, or the writer's pending file exists | stop and report: the writer stopped between audit and replace. The operator compares the pending bytes with the audit's after-SHA and reports to the user. Nothing is cleaned up without the user's word. |
| S2: anything else (the entry changed otherwise, a row withdrawn with another SHA, a record that the evidence does not rebuild) | stop and report |

T5 covers R1 (fresh and stale probe), R2, R3, S1 and S2.

### 3.5 How it runs
1. A dry run on copies of the live policy and ledger (`--policy-copy` / `--ledger-root`), printing the planned entry and transitions.
2. The Codex per-action review of the dry-run output and the request record.
3. The real run. The user's 2f decision covers it.
4. The hourly monitor and the next probe confirm the state.

## 4. Tests (241 CPU, nice 10, 4 threads, after a probe; local walk)
- **T1** real remote and real supervisor on a real batch-E task root (B3):
  - A Q1 batch is generated by prepare v2c from copies of the real plan and ledger. The test root `a4_t2f_<pid>_<ms>` and the test bundle `a4_t2f_<pid>_<ms>_bundle` sit under the real WORK, as life2b does with a4_s2t_*.
  - The test bundle holds the real bundle files except the stage entry `a4_remote_stage_v20.py`. That entry is a shim: it imports the genuine stage v20 bytes (copied as `a4_remote_stage_v20_real.py`), runs the real `check_batch(spec)` on the written task root (continuation, q_lock, joint pins and entry v3 run_scope), writes the result to `batch/shim_check.json`, writes `batch/batch_state.json`, then waits for a stop file and exits 0.
  - remote v18f `launch()` runs unpatched with the test config (role and codec roots are the real ones, read-only). It writes the root, starts the real supervisor v17 watchdog with real Popen, the real supervisor starts the shim and writes RUNNING, and the real `launch_ack` returns LAUNCHED.
  - The test then writes the stop file and waits for the real supervisor and watchdog to reach a terminal state. It asserts the terminal cleanup state and that no descendant of the test marker remains, not a training result. It asserts the shim check passed, and removes only its own test roots.
  - RUNNING may appear only after the shim's real check_batch succeeded, because the shim writes batch_state.json only after it.
  - The test config's bundle_files list the test bytes (the shim and the genuine-stage copy) consistently. These are disclosed test substitutions and say nothing about production bundle bytes, which 2f does not change (round-2 NB6).
  - No training and no GPU. The processes are the test's own, under the test marker.
  - If the real supervisor needs something that 241's CPU path lacks, the test fails and reports it. Nothing is stubbed silently.
  - Regression: frozen v18 refuses the same payload with "step-2 batch control names differ".
- **T1b:** the same with all four EXTRA controls (a Q2b-shaped batch with q_lock.json, joint_identity_decision.json, continuation.json and gates.json; NB6), through check_batch and RUNNING.
- **T2** pre-write refusals:
  - (a) a corrupted control name, a bundle SHA and an expired cutoff each give LAUNCH_REFUSED, the proof and exit 2;
  - (b) a short transport window gives LAUNCH_REFUSED with the proof (NB9);
  - (c) the same refusal with the task root already present gives LAUNCH_REFUSED with no proof, and through the gate the occupancy stays LAUNCH_UNKNOWN with no withdrawal (NB5);
  - (d) a failure after `write_files` keeps LAUNCH_UNKNOWN.
- **T3** ledger v2f:
  - withdrawal on proof (a) and on a recovery record (b) clears the pending launch; the frozen v2, prepare v2c, the collector and the q-lock registry read the rows; `launchable` is true and the next id is s2_k1;
  - refusals: no pending launch, another attempt, another launch entry, a malformed proof, a record whose SHA differs, a record naming another plan, Q lock registered;
  - `launch_withdrawn` with ssh_calls 1 is still refused.
- **T4** gate v26f record-result on a policy copy (round-2 NB4):
  - LAUNCH_REFUSED with a proof plus ledger_launch_registered true gives RELEASED_NEVER_STARTED and the withdrawals;
  - with a proof and ledger_launch_registered false: RELEASED_NEVER_STARTED and no withdrawal;
  - without a proof (including a failed absence check): occupancy LAUNCH_UNKNOWN and no withdrawal.
- **T4b:** then a b2-shaped launch of the same rows (new entry) passes gate init and open (conflict, dependencies with copied upload PASS entries, `check_ledger_admission`) and `register_launch` (runner pre-SSH step, real code up to the SSH boundary).
- **T4c** interrupted gate withdrawal, resumed through the public entry point (round-2 B1). On a policy copy with 6 pending rows:
  - (i) the ledger step is made to fail after the policy commit, before any row (fault injected by a failing ledger root lock, i.e. a pre-existing `.lock` in the first row, removed after the stop);
  - (ii) it is made to fail after 3 of 6 rows (`.lock` in row 4).
  
  In each case:
  - the gate run raises;
  - re-running gate record-result is refused;
  - the legacy recovery tool refuses the state;
  - `finish_proven_withdraw_v1.py`, run as a fresh process from its CLI, withdraws exactly the remaining rows and reports the already-done ones;
  - a second run reports all done and writes nothing;
  - then a b2-shaped launch passes init, open and register_launch.
  
  Refusals:
  - the entry not RELEASED_NEVER_STARTED or not LAUNCH_REFUSED;
  - a summary whose SHA differs;
  - a plan of chain s2ec;
  - a row withdrawn with another record SHA;
  - a row pending for another attempt.
  
  No second launch call and no readback are used.
- **T5** recovery tool on copies of the real b1 records and live policy and ledger:
  - accepted, and the entry is exactly as in 3.3;
  - the checks in 3.3 read it as released; b2 passes init, open and register_launch (B2 end to end);
  - resume cases R1 (fresh probe; stale probe with a RESUME_1 record, the recovery record bytes unchanged), R2 and R3 succeed; S1 (a leftover writer pending file; an audit with an unchanged policy) and S2 stop without changing any file;
  - refusals: an edited summary; an error outside the list; a readback outcome other than UNRESOLVED; a reason other than task_root_absent; a readback whose target is another launch; a second readback with another outcome; an open readback; the entry not LAUNCH_UNKNOWN or with terminal_by_readback; a launch plan pinning another remote; a probe naming the entry; a stale or non-CLEAR probe.
- **T6:** fresh-process isolation and bundle-map equality for s2ef, as in 2e.
- **T7:** unchanged suites: 2b and 2e on unchanged bytes; frozen lists.
- **Walk W-2f** (local, policy copy to the SSH boundary):
  1. recovery dry run;
  2. b2 init, open and runner up to SSH;
  3. a gate record-result fed a recorded LAUNCH_REFUSED summary;
  4. the finisher on that result after an injected stop.

## 5. Scope and approvals
- The user decided on 2026-11-16: "Yes, proceed with 2f". That covers building and freezing 2f on a Codex code PASS, the recovery run on b1, and the relaunch of Q1 as a new batch. The record is AMENDMENT_REQUEST.md, section "2026-11-16 — 用户决定：批次 E 首次发射被拒后的修复与恢复（第 2f 包）".
- Reviews go to Codex through the user ("复审改为由我发给codex").
- Batch-E server actions remain under the delegation (USER_DELEGATION_20261116_V1.md with its change section). Each action still gets a fresh probe, inspection, VPN, clock and a Codex per-action review.
- Gate v26f applies the proven-withdraw rule to later launches automatically. That rule is part of the approved 2f.
- No contract, hypothesis or amendment changes. No training happens in this package.

## 6. Engineering decisions here
- The suffix "f" marks the fix line.
- The proof rule is narrow: a remote never-started proof, or a recovery record built from a pre-write error plus task_root_absent readbacks. An UNKNOWN without such evidence is never withdrawn.
