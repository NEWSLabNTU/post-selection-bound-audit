# Package 2h: certify b2 stage 1 from the pending watchdog proof, design V3 (2026-11-17)

中文摘要：
- **V2 的复审结果：** BLOCK（CODEX_REVIEW_ATTEMPT51，GPT-6），两个阻断项。V3 的改法：
  - **第 1 条（续做时读错字段）：** 原始结果按实际阶段选取。
    - 从起始状态到账本六行写完（S0、P-R、P-E、P-L1…P-L6），r1 条目尚未改动，读 readback_result；
    - r1 改写之后（P-P1、DONE），读保存下来的 readback_result_as_returned，并要求 readback_result 与重新算出的认定结果逐字节相同；
    - P-L6 的下一步明确为 P1；
    - 每个中间状态都用当时真实存在的字段做测试。
  - **第 2 条（"占用挡住一切"的说法不对）：** 更正。冻结的冲突检查会豁免读回自己的目标；r1 为 UNRESOLVED 且 b2 仍占用时，r2 是允许的，而这正是 P-L6 之前的状态。V3 加一条明确的独占规程：
    - 从恢复开始到 DONE（或停下报告、由用户另行决定），不批准、不安排、不执行 r2、r3、C7 或任何其他 b2 动作；
    - 现在没有任何已安排的重试（无 cron，r2/r3 没有批准文件）；
    - 工具每次启动和续做时都检查：策略里没有除 b2、b2_bundle、b2_r1 以外的 b2 系列条目，没有 r2/r3 的批准文件，也没有它们的执行记录或认领目录；任何一项存在就拒绝；
    - 测试：中途出现 r2 条目、批准文件或认领时恢复拒绝；释放前 C7 和另一批发射都被拒绝。
- **非阻断意见：**
  - 第 2 条：R、E 两组按文件写；组内已存在的文件必须与预期逐字节相同，缺的补写，不同则停下；恢复记录是 R 组最后一个文件（修正"在一切写入之前"的错误措辞）；组内中断有测试；
  - 第 3 条：核验用磁盘上的原始 LOOK.json 和钉住的传输模块，不用脱敏后的展示；认定只在派生副本里改 watchdog 与 outcome，原始回复与 SUMMARY 不动；
  - 第 1、4、5 条：维持。

## 0. Round-2 table (CODEX_REVIEW_ATTEMPT51, BLOCK)
| item | V3 answer | section |
|---|---|---|
| B1 phase-dependent original result | readback_result in S0..P-L6; readback_result_as_returned in P-P1 and DONE, with readback_result there equal to X's recovered result; P-L6 → P1 | 2.2, 2.5 |
| B1 tests per state | every state of 2.5 built on a copy with exactly its fields and files; the tool resumes from each | 2.7 |
| B2 gate claim | corrected: own-target readbacks are exempt from the active-occupancy conflict; r2 is permitted while b2 is active and r1 is UNRESOLVED, i.e. through P-L6 | 2.4a |
| B2 exclusive procedure | operator rule plus a tool check at every start and resume: no other b2-series entry, approval, execution record or claim | 2.4a |
| B2 tests | an intervening r2 entry, approval file or claim folder → refuse; C7 and another launch refused before P2 | 2.7 |
| NB2 group boundary | file-level rule inside R and E; the record is R's last file; mid-group interruption tested | 2.3, 2.4, 2.5 |
| NB3 derived copy, original LOOK.json | the derived copy changes only watchdog and outcome; verification reads the on-disk LOOK.json and the pinned transport | 2.2 |

## 1. Facts (as V2)
The b2 batch completed. r1 returned an UNRESOLVED readback without a watchdog proof. The task root holds a complete canonical watchdog.json.pending (status NOT_NEEDED, b2 identity, SHA-256 77154ed8…) and no watchdog.json.

**Plausible cause:** the watchdog's receipt writer had a deadline of about 1 s (min(now + 1, hard - 0.5)) and did not complete the rename within it. The child suppresses its own exceptions, so an interruption during fsync or another caught writer error would leave the same visible state. The exact failure point is not established; only the completeness of the pending proof is.

## 2. Part A: recover_watchdog_pending_v1 (P2H/, local; no server writes)
### 2.1 Inputs
- the b2 launch plan and the r1 plan (E_B2/bindings; pinned by the policy entries);
- the live policy;
- the r1 record folder (SUMMARY.json, stdout.bin, stderr.bin);
- the look folder E_B2/TASKROOT_LOOK2_b2l2 (LOOK.json, stdout.txt, stderr.txt) as stored on disk, and its tool E_B2/taskroot_look_v2.py (SHA pinned in the tool);
- a fresh read-only probe folder (≤30 min, CLEAR inspection);
- the recovery folder E_B2/RECOVERY_R1/;
- --policy, --ledger-root, --entries-root, --bindings-root and --record-root (live by default; copies in tests).

### 2.2 Evidence authentication (all before any write, on every invocation)
- **Original result O, selected by phase (B1).** The phase is read from the r1 entry itself:
  - r1 has neither watchdog_pending_recovery nor readback_result_as_returned (states S0, P-R(i), P-R, P-E(i), P-E, P-L1..P-L6): O = r1.readback_result, whose outcome must be UNRESOLVED;
  - r1 has both keys (states P-P1, DONE): O = r1.readback_result_as_returned (outcome UNRESOLVED), and r1.readback_result and r1.watchdog_pending_recovery must equal X's P1 values exactly (2.4 step P1);
  - one key without the other is foreign and stops the tool.
- **r1 record:** chain s2ef runner.record_result(r1 record, r1 plan, r1 pin, SUMMARY, target_plan = b2 plan, marker = b2 entry's task_marker, launch_sha = b2 entry's launch_result.launch_sha256), exactly as gate reconcile and record-result call it. Its result must equal O byte for byte (canonical JSON). The wire is then the bytes of stdout.bin (pinned by the SUMMARY).
- **Look record (NB3: the original on-disk files, never a redacted rendering):**
  - LOOK.json: outcome COMPLETED, exit 0, read_only, one connection, no retry;
  - tool_sha256 = SHA(taskroot_look_v2.py) = the pinned SHA;
  - argv = the tool's transport.ssh_argv(the tool's REMOTE), recomputed by importing the pinned tool and its pinned transport module, compared with LOOK.json's argv as stored;
  - the REMOTE names exactly b2's task root;
  - stdout_sha256 = SHA(stdout.txt).
  
  Then parse stdout.txt:
  - the sha256sum line names exactly <b2 root>/watchdog.json.pending;
  - the bytes between "===CONTENT\n" and the echo's newline, plus the file's own final newline, form the pending bytes; their SHA must equal the sha256sum value, and they must be canonical JSON;
  - "===WDJSON\nABSENT".
- **Wire facts:**
  - watchdog None; state COMPLETE; terminal present with SHA = state.result_sha256;
  - census: no matches, unknown 0, unreadable 0. This is r1's authenticated marker census, re-validated by the acceptor.
- **Derived copy and acceptor (NB3).**
  - value' = a deep copy of the parsed wire with exactly two keys changed: watchdog = the parsed pending document, and outcome = state.status ("COMPLETE"). This is the rule remote v18f applies to a NOT_NEEDED/CLEARED watchdog with a terminal.
  - The tool asserts that value' and the wire differ in those two keys only.
  - accept v17f accept_readback(value', target, b2 plan, 0) must pass with verified.outcome COMPLETE. The run classes and saved completion bytes are the acceptor's.
  - stdout.bin, SUMMARY.json and O are never rewritten.
- **Fresh probe (supplementary, command lines only):** COMPLETED, exit 0, CLEAR inspection; no command line names b2's task root, its bundle root or its marker. It does not prove the absence of marker-carrying processes; r1's census does.
- **Exclusivity check (B2):** see 2.4a.

### 2.3 The recovery record (written once, immutable)
E_B2/RECOVERY_R1/WATCHDOG_PENDING_RECOVERY.json is the **last file of group R** (NB2; V2's "before any other write" was wrong). It is written with open("xb") and is a deterministic function of the inputs:
- pins of: r1 SUMMARY, stdout.bin, the r1 plan, the b2 plan, LOOK.json, the look stdout, the look tool;
- the pending bytes' SHA and their copy E_B2/RECOVERY_R1/WATCHDOG_PENDING.json;
- the derived-wire SHA; the recovered verified result and its SHA; the run completions' SHAs;
- the tool's own SHA;
- the user decision, as section title and quoted words.

It carries no timestamp and no progress field. On resume it must be byte-identical to a fresh recomputation. No policy entry references it before group R is complete, because P1 comes after R.

Per invocation, E_B2/RECOVERY_R1/RUN_<n>.json (write-once, n = 1, 2, …) records:
- the fresh probe label and its inspection SHA;
- the state found;
- the steps written.

RUN files are excluded from the state test of 2.5.

### 2.4 Writes, in this order (release last)
1. **R (files, in order):**
   - WATCHDOG_PENDING.json;
   - RETURNED/<run>/completion.json for the six runs in spec order (accept_runs' saved bytes);
   - WATCHDOG_PENDING_RECOVERY.json.
2. **E (files, in order):** in ENTRIES_S2/a4_s2e_b99548f5_b2_r1/, the stage-1 summary (accept.stage1_summary(verified, b2 plan, r1)), then the completions (accept.stage1_completions(E_B2/RECOVERY_R1, verified)). These are step2_entries_v1 write-once files, as in reconcile.
3. **L1..L6:** a ledger stage1 transition for each row in spec order, through the frozen attempt_ledger_v2, as gate ledger_step writes it:
   - transition {status: class, readback_entry: r1, summary_sha256: stage-1 SHA};
   - action record = stage-1 SHA.
4. **P1:** the r1 entry via writer v8 (configured as the gate), mode recover-watchdog-pending. It writes:
   - readback_result = dict(verified, evidence_sha256 = O's evidence_sha256);
   - readback_result_as_returned = O;
   - watchdog_pending_recovery = {record pin, "kind": "local recovery certification"}.
5. **P2 (final):** the b2 entry, same mode:
   - remote_occupancy RELEASED;
   - terminal_by_readback = {readback_entry: r1, summary_sha256: r1 SUMMARY SHA, **verified, "recovered_by": record pin}.

**File rule inside R and E (NB2).** Each group's files have a fixed order.
- A file already present must be byte-identical to X.
- A missing file is written with open("xb") and fsync.
- A present file that differs, or a file outside the group's list, stops the tool for a report.
- A present prefix of a group is accepted only if every present file equals X.
- A torn or truncated file counts as a differing file and stops the tool; no repair is attempted.

The "local recovery certification" wording marks the result as derived here, not as the server's reply.

### 2.4a What the frozen gates enforce during recovery, and the exclusive procedure (B2)
**Facts (corrected).**
- Another **launch** is refused while b2's occupancy is LAUNCHED (common conflict).
- **C7** is refused until P2. common evidence_target requires b2 RELEASED with terminal outcome COMPLETE, and the r1 entry READBACK_PASS with readback_result outcome COMPLETE.
- **Occupancy does not refuse b2's own readbacks.**
  - common v23:601-613, called by common v26f:561-566, exempts a readback's own target from the active-occupancy conflict.
  - common v26f check_readback_sequence (752-781) permits r2 while b2 is active and r1 is closed READBACK_PASS with outcome UNRESOLVED. That is the policy state in S0 through P-L6.
  - From P-P1 on, r1's outcome is COMPLETE and r2 is no longer eligible (line 780); after P2, b2 is not active.

So an r2 execution could change the state while R, E or L is partly written. The gates do not prevent that; the procedure below does.

**Exclusive procedure (operator rule).**
- From the tool's first invocation until DONE, or until a stop/report and an explicit user decision, no r2, r3, C7 or other b2-series action is approved, scheduled or run.
- No retries are scheduled today: no cron or monitor job exists, and E_B2/bindings holds no USER_APPROVAL_READBACK2.json or USER_APPROVAL_READBACK3.json. None will be written during recovery.
- If a stop leaves the state partial, the next decision is the user's.

**Tool check at every start and every resume (before any write).** The tool refuses if any of these exists:
- a policy entry whose name starts with "a4_s2e_b99548f5_b2", other than a4_s2e_b99548f5_b2, a4_s2e_b99548f5_b2_bundle and a4_s2e_b99548f5_b2_r1;
- a policy entry, other than those three, whose plan, target_plan or entry fields name b2;
- E_B2/bindings/USER_APPROVAL_READBACK2.json or USER_APPROVAL_READBACK3.json, or any USER_APPROVAL_* file naming a b2-series entry other than the three above;
- a folder named after such an entry in any of:
  - CHAIN_S2EF/EXECUTION_V16F, the method-record root of the v16f and v16g executors;
  - CHAIN_S2EF/EXECUTION_V16G;
  - CHAIN_S2EF/A4_ACTIONS, the gate's record root, where an ATTEMPT folder is the open claim;
- a writer pending or audit file with an unchanged policy (as 2.5).

These are the existing kinds of state check, extended to the b2 series; no locking framework is added.

### 2.5 State set and resume
Let X be the recomputed expected values (group files, entry files, ledger transitions, policy entries). R has eight files (2.4 step 1); E has n_E files, fixed by accept.stage1_completions.
| state | condition | next step |
|---|---|---|
| S0 | no group-R file; no stage-1 entry; six rows pending for b2; r1 entry original (no recovery keys); b2 LAUNCHED, no terminal | R from its first file |
| P-R(i), 1 ≤ i ≤ 7 | the first i files of R present and equal to X; the rest as S0 | R from file i+1 |
| P-R | all eight R files equal to X; the rest as S0 | E |
| P-E(i), 1 ≤ i < n_E | + the first i E files equal to X | E from file i+1 |
| P-E | + all E files equal to X | L1 |
| P-Lk, k = 1..5 | + rows 1..k recorded with exactly X's stage1 transition, rows k+1..6 pending | L(k+1) |
| P-L6 | + all six rows recorded | P1 |
| P-P1 | + r1 entry = X's P1 entry | P2 |
| DONE | + b2 entry = X's P2 entry | nothing; report done |

In S0 through P-L6, O comes from r1.readback_result; in P-P1 and DONE, from r1.readback_result_as_returned (2.2).

Any other combination stops the tool for a report. That includes:
- a writer pending or audit file with the policy unchanged;
- a row with another stage1, or rows recorded out of spec order;
- r1 changed but rows missing;
- b2 released with r1 original;
- any group or entry file differing from X, or a file outside a group's list;
- any finding of the exclusivity check (2.4a).

Every invocation re-runs 2.2 in full against O, recomputes X, and only then checks the state.

### 2.6 C7 afterwards (as V2)
DONE is exactly what a gate reconcile of a COMPLETE r1 leaves (plus the recovery keys). C7 admission (evidence_target, check_evidence_admission) is unchanged, and the C7 plan is generated by bindings evidence as usual. COMPLETE here is the stage-1 terminal certification only; it decides no C7 engineering gate and no Q decision.

### 2.7 Tests (241 CPU; copies of the real r1 record, wire, look folder and tool, bindings, and a policy and ledger copy)
- **Accepted:**
  - DONE equals a reconcile reference: the gate's ledger_step("stage1", …) run on a second copy with the same verified result, compared byte for byte on the entry files and ledger transitions;
  - C7 admission passes for a C7 plan generated on the copy after DONE;
  - every pin in the policy entries resolves after DONE;
  - the derived copy differs from the wire in watchdog and outcome only; stdout.bin, SUMMARY.json and O are unchanged after DONE.
- **Every state of 2.5 (B1):**
  - For each of S0, P-R(i) for i = 1..7, P-R, P-E(i), P-E, P-L1..P-L6 and P-P1, a copy is built with exactly the fields and files present at that point. In particular, r1 has no readback_result_as_returned through P-L6.
  - The tool is started on it. It identifies the state, authenticates O from the field 2.2 selects, writes the remainder, and reaches a DONE equal to the uninterrupted reference.
  - A run on DONE writes nothing but a RUN record.
- **Mid-group (NB2):** a torn last file in R or E (truncated bytes) → stop; a differing completion.json → stop; an extra file in RETURNED → stop.
- **Exclusivity (B2):** on copies in S0, P-E and P-L3:
  - a policy entry a4_s2e_b99548f5_b2_r2 (LOCKED_NOT_STARTED) → refuse;
  - USER_APPROVAL_READBACK2.json present → refuse;
  - an A4_ACTIONS/a4_s2e_b99548f5_b2_r2/ATTEMPT1 claim folder → refuse;
  - an EXECUTION_V16F/a4_s2e_b99548f5_b2_r2 folder → refuse;
  - an entry a4_s2e_b99548f5_b2_e1 → refuse.
- **Gate behaviour before release (B2):** on a copy in P-L6:
  - the frozen common evidence_target refuses a C7 plan (b2 not RELEASED);
  - the frozen common conflict refuses a launch plan for another batch (b2 occupancy LAUNCHED);
  - check_readback_sequence permits r2 init there, which documents why the operator rule is needed; after P1 on the same copy, it refuses r2 (r1 COMPLETE).
- **Refusals (as V2, plus P-P1 consistency):**
  - pending bytes edited;
  - the look stdout edited (digest mismatch);
  - LOOK.json argv or root differing;
  - the look tool SHA differing;
  - a non-canonical pending proof;
  - a proof for another marker or plan;
  - status other than NOT_NEEDED/CLEARED;
  - written_monotonic outside the budget;
  - r1 SUMMARY or stdout edited;
  - a different launch acknowledgement SHA;
  - state not COMPLETE; census not clear;
  - a probe naming b2;
  - in P-P1, r1.readback_result differing from X, or readback_result_as_returned differing from the record_result reproduction;
  - r1 with only one of the two recovery keys;
  - foreign states per 2.5.

## 3. Part B (unchanged from V1): a separate design round before the next batch launch; not approved here.

## 4. Scope and approvals (unchanged)
User decision "Yes, start 2h". Codex design and code reviews. Freeze and the real run each need the user's approval, and the run also needs a Codex per-action review. No server write; no contract or amendment change.
