# Package 2: design addendum to FORMAL_GRID_CHAIN_DESIGN_V5, v2 (2026-11-14)

中文摘要：
- **本版回应设计复审第 1 轮（CODEX_REVIEW_ATTEMPT13，BLOCK）的 3 项阻断：**
  1. 历史的完整生命周期。仍只有一个写历史的模块，但它在第一段读回、传输失败、证据重读时都要被调用。同一次训练尝试只更新它自己的记录，不追加新尝试；只有经批准的新训练才追加。未解决的发射在第二段之前就阻断再训练。
  2. 补齐 C7 到 U 的证据接口。第 2a 包新增 U 输入包生成器，产出已批准的 skillformer_u_calibration_inputs_v1。第一段必须如实记录 checkpoint 存在与否及其 SHA，并保留完成回执。C7 只取回 artifacts v8 的 RETURNED_PATHS；checkpoint 和快照不取回，读快照仍需另行批准（D7）。
  3. 校准批次固定串行。生成器和 step2 检查对 u_calibration_2h 强制 max_parallel=1，申请 2 的直接拒绝。
- **吸收的非阻断意见：**
  - 不继承重跑链的单 run 名单、57,600 s 上限、重跑分类和预留规则；
  - COMPLETE 只表示监督完成，不表示 run 成功；
  - 命令行含 WORK 只作参考，保留现有的标记与归属检查；
  - 走查分开统计探测、时钟调用与动作调用；
  - 预算与规模前提不变，22–24 h 只是粗估。
- **不变的部分：** V1 的拆分、版本名和档分离（复审认可）；没有动代码，也不授权任何服务器动作。

Changes from v1 (PACKAGE2_DESIGN_ADDENDUM_V1.md, 9cd9298b..., kept unchanged):
- section 3.3 is replaced by sections 3.3 and 3.7-3.9;
- sections 3.1, 3.2, 3.5, 3.6 and 6 are amended;
- section 8 maps each review finding to its fix.
Sections 1, 2, 3.4, 4 and 7 stand as in v1, with the qualifications in section 8.

## 1. Basis and constraints
As in v1 section 1, plus these sources:
- **e_attempt_schema_v1 (approved):**
  - one attempt record per training attempt; `evidence_rereads_used` lives inside that attempt's stage-2 record;
  - absent history is refused, while an explicit empty history is valid;
  - duplicate attempt_id or request_sha256 is refused;
  - OPEN states belong to the last attempt only;
  - a transport failure leaves stage 2 empty.
- **compute_u_v4 (approved):** it reads the bundle `skillformer_u_calibration_inputs_v1` {plan, histories, rulings, runs{request, completion, returned, observed_checkpoint_sha256}}, with `returned` ⊆ artifacts v8 RETURNED_PATHS.
- **Stage v19 (approved):** the continuation record `skillformer_e_continuation_v1` {plan_sha256, segment, histories, rulings}; it requires every listed history to be requeue-eligible and the new attempt id to be fresh.
- **Amendment v6.1 (AMENDMENT_REQUEST.md):** "执行：串行" for the pre-U calibration batch.
- **D7 (DELEGATED_DECISIONS_V5):** reading snapshots needs a separate approval.

## 2. Version names
Unchanged from v1 section 2. Added below are one ledger module and one bundle builder (sections 3.7, 3.8):

| role | file |
|---|---|
| attempt ledger (single history producer) | attempt_ledger_v1 |
| U input bundle builder | build_u_inputs_v1 |

The profile is a separately reviewed derivation, not a runtime delegation. It inherits none of the following from the diag-rerun chain:
- the one-run roster, the 57,600 s cap, or `prepare_rerun_v1` eligibility;
- `classify_attempt_v1` classification;
- the reservation rules of `amended_state_v1`.
It shares only transport, wire, process helpers and scheduler admission, process-group and log code (V10.1 section 2).

## 3. Package 2a components
### 3.1 C5: common v25, profile `step2` (amended)
- **Identity:** as in v1. The plan row identity (plan schema, plan SHA, segment, run_id, roster fields, attention) is the same in every batch that carries the row: a continuation batch reuses the same plan file and SHA. Only the batch entry changes (`s2_<purpose>_<plan8>_b<n>`) and the attempt index k. The attempt ID is `s2_k<k>_<run_id>`.
- **Parallelism (fixes blocking 3):**
  - for purpose `u_calibration_2h`, both prepare_step2_v1 and the common v25 spec check require `max_parallel == 1`; a calibration spec with 2 is refused, and no calibration authorization may carry `edet_pair_parallel_authorized`;
  - a batch approval chooses windows and storage, never the parallelism of a calibration batch (v6.1 "执行：串行");
  - E and E-det parallelism stay with stage v19's E-det rule and the pending user decision (package 2b).
- **Launch admission (amends v1):** a row may enter a launch only if all three hold:
  - its ledger state has no pending launch (section 3.7);
  - its current history is requeue-eligible (eng_gates_v2.requeue_eligible, with the registered rulings);
  - the new attempt_id is fresh.
  The gate also keeps the executor rule: no other active occupancy may exist. An unresolved reservation or launch therefore blocks before any C7 acceptance exists.
- **Quota and coexistence:**
  - Quota is as in v1. The existing budget and scale prerequisites remain; the 22-24 h figure is an estimate, not their replacement.
  - Coexistence: other users' processes, quiet windows and newly appearing unassigned same-account processes never block (2026-11-13). What still applies:
    - VRAM capacity, our own process state and the other action gates;
    - the existing marker and ownership identification of our processes, including our marked children whose command lines omit WORK. A WORK-root command-line match is only an additional indicator.
  - Signals go only to positively identified owned processes.

### 3.2 C4b: pause terminal path (amended)
- **supervisor v16:** as in v1, and per run it also records:
  - **checkpoint observation (fixes blocking 2):** `checkpoint {present: bool, bytes|null, sha256|null}`. training/checkpoint.pt is hashed on the server in streaming fashion, as v15 does. Every terminal-classified run is observed, so stage 1 never reports "not looked at". Never-started runs carry `null` (no output directory is expected).
  - **prefix listing:** the names in training/prefix, as stage v19's failed-run check already observes them.
  - **completion receipt bytes:** for runs with a training/completion.json (at most 1 MiB), returned in the envelope as v15 does.
  - **pins of every product and recorder file** (path, size, SHA, truncation), as in v1.
- **Supervisory completion only:** the envelope outcome COMPLETE means the supervision ended, never that the runs succeeded. batch_status (ALL_RUNS_ENDED or PAUSED_AFTER_FAILURE) is mandatory.
- **accept v16:**
  - **For a COMPLETE run, it checks the completion receipt as v15 does:** schema v3, ACCEPTED_BY_PARENT_SUPERVISOR, attempt_id, request SHA, and binding of the checkpoint SHA to the observation and of the provenance SHA to its pin.
  - **It stores the stage-1 readback entry write-once:** the envelope, the summary, the completion receipt bytes, the checkpoint observations and the prefix listings.
  - **Then it calls the ledger's stage-1 transitions (section 3.7).** Release of occupancy is still conditional on authenticated terminal evidence and the existing process-clearance and zero-census checks. Stage 1 never authorizes gates or selection.

### 3.3 C7: evidence readback (replaces v1 3.3)
- **Precondition:** the batch's occupancy is released, and its stage-1 readback entry is registered. Each targeted row's current last attempt belongs to this batch and is in one of two states:
  - stage1 COMPLETE or FAILED with stage2 null, including a transport-failed record;
  - stage2 EVIDENCE_INCOMPLETE with evidence_rereads_used == 0. This is the reread.
  The action records which rows it targets and whether it is the first read or the reread.
- **Remote reader (a4_evidence_readback_v1), read-only:**
  - It returns ONLY files whose path is in artifacts v8 RETURNED_PATHS and is pinned by stage 1: the curve, failure record, rescale log and provenance, plus the recorder files steps.jsonl, diagnostics.jsonl and TRUNCATED.json. Each file is read by path, size and SHA.
  - It never returns checkpoint.pt, prefix checkpoints, snapshot_rolling.pt, snapshot_failure.pt or completion.json; the last was already returned in stage 1.
  - Checkpoints and snapshots stay on the server as SHA-pinned references; reading a snapshot needs its own approval (D7). Stage-1 recorder pins are pins, not blanket read authorization.
  - It works under per-file caps and a total wire cap computed from the pinned sizes and written into the action plan.
- **Local acceptor (accept_evidence_v1):**
  - Every returned file must hash to its stage-1 pin.
  - **COMPLETE run:** artifacts v8 complete_run_evidence(returned, spec, prereg, attempt_id, codec, checkpoint_sha256 = the stage-1 observed SHA). The provenance SHA must equal the stage-1 completion receipt's.
  - **FAILED run:** artifacts v8 failed_run_evidence(..., with_recorder=True, checkpoint = the stage-1 observation (SHA, or None when absent), prefix_names = the stage-1 listing).
  - **Projections:** gate_inputs and the failure projection are taken only from artifacts v8's verified result, its gate projection and its `failure` field, never from a history or a claim.
  - **Write-once evidence entry:** it stores the returned files, the verifier result and the action record.
  - **Ledger:** it then calls the ledger's stage-2 transition.

### 3.4 Executor v15, gate v25, runner v25, remote v17
- As in v1.
- The executor routes each readback outcome to the ledger: stage-1 success, stage-1 transport failure, evidence success and evidence transport failure.

### 3.5 Prepare tool (prepare_step2_v1, amended)
- **Outputs:** as in v1, plus:
  - an explicit empty history for every plan row, written once through the ledger (`register_plan`) when the plan is created;
  - `max_parallel = 1` enforced for calibration (section 3.1);
  - for a continuation batch, the continuation record:
    - `histories` holds the ledger's current history of each listed row, taken byte-identically from the current version, whose SHA is recorded in the record's cover file;
    - `rulings` holds the registered tier-B rulings of those rows.
- **Unlisted rows:** rows not listed are first attempts, and their ledger history must be the explicit empty one. A row with any attempt must be listed. Stage v19 checks consistency; the local ledger check is authoritative.
- **Requests:** each attempt's request is generated by this tool, and its SHA is the attempt's request_sha256. The request files are kept, pinned, for the U bundle.

### 3.6 Walk (amended)
- As in v1.
- Accounting: per action it counts exactly one injected action SSH call. The prerequisite read-only probe calls and clock calls are counted separately, and each must match the expected count.

### 3.7 History lifecycle: attempt_ledger_v1 (new; fixes blocking 1)
**Single producer.** Only attempt_ledger_v1 writes histories. Callers:
- prepare_step2_v1: `register_plan`;
- executor v15: `register_launch`, immediately before the launch action's single SSH call and after every pre-check passed; `launch_withdrawn`, only when its own action record proves that no launch SSH call was made;
- accept v16: `stage1`, `stage1_transport`;
- accept_evidence_v1: `stage2`, `stage2_transport`.

Ledger writes are serialized by the executor's single-occupancy rule (one action at a time).

**Storage (write-once, never edited):**
- Per row: `LEDGER/<plan8>/<run_id>/h<n>.json`. Each is a canonical skillformer_e_attempt_history_v1, version n, validated with eng_gates_v2.validate_history before it is written.
- Each version also has `t<n>.json`, a transition record `skillformer_attempt_ledger_transition_v1` with these fields:
  - run_id, n, previous_history_sha256 (null only for n = 0) and history_sha256;
  - event;
  - attempt_id and request_sha256;
  - the action entry and the SHA of its record;
  - pending_launch after the event.
- The current state is the highest n whose chain of previous SHAs is intact back to n = 0; a break refuses (stop and report).
- Action evidence (readback entries, evidence entries, transition records) is immutable. Only the current projection of the last attempt advances, through a new version.

**Row state = (current history, pending_launch | null).** Events and allowed transitions, for the row's current last attempt A, with attempt id a and request SHA r:

| event | precondition | effect on history | pending after |
|---|---|---|---|
| register_plan | no ledger for the row | h0 = explicit empty history | null |
| register_launch(a, r) | pending null; history requeue-eligible; a and r not in history | unchanged | {a, r, launch entry} |
| launch_withdrawn(a) | pending.a == a, and the launch action record shows zero launch SSH calls | unchanged | null |
| stage1(a, S) | pending.a == a | append attempt {a, r, stage1 S, stage2 null, transport false} | null |
| stage1_transport(a) | pending.a == a, or the last attempt is a with stage1 null and transport true | append (or keep) {a, r, stage1 null, transport true} | null |
| stage1(a, S) after a stage-1 transport | last attempt a: stage1 null, transport true | replace the last record: stage1 S, transport false | null |
| stage2(a, X), first read | last attempt a: stage1 COMPLETE or FAILED, stage2 null (transport true or false) | replace the last record: transport false, stage2 X with rereads 0, failure or gate_inputs from the verified result | null |
| stage2(a, X), reread | last attempt a: stage2 EVIDENCE_INCOMPLETE, rereads 0 | replace the last record: stage2 X with rereads 1, failure or gate_inputs as above | null |
| stage2_transport(a) | last attempt a: stage1 COMPLETE or FAILED, stage2 null | replace the last record: transport true (stage1 kept, stage2 null) | null |
| stage2_transport(a), during a reread | last attempt a: stage2 EVIDENCE_INCOMPLETE, rereads 0 | history unchanged (a stage-2 result is never overwritten by a transport failure); the transition is recorded | null |

Any other event is refused (stop and report). In detail:
- **No new attempt from a readback:** a replacement keeps attempt_id and request_sha256, so a reread or a repeated readback never creates a new attempt. A new attempt is appended only by `stage1` after `register_launch`, which requires an approved launch.
- **Never-started and UNKNOWN:** NEVER_STARTED and UNKNOWN keep stage2 null forever (STAGE2_ALLOWED). UNKNOWN is OPEN with no transition out in package 2a; it blocks retraining, and the row is reported to the user.
- **Reread exhaustion:** EVIDENCE_INCOMPLETE with rereads 1 is CLOSED (the schema's disposition); no further C7 targets the row, and training is never rerun for it.
- **Transport failures:** repeated transport failures are each a separately approved readback action. They never consume the reread, and they never create an attempt.
- **Pending launch:**
  - A pending launch is cleared only by that attempt's stage-1 outcome (`stage1` or `stage1_transport`), or by `launch_withdrawn` when provably no SSH call was made. A launch SSH call that was made but failed or timed out is not withdrawn; it stays pending until a readback.
  - A launch whose remote start cannot be evidenced stays pending, which blocks the row and the gate; the case is reported to the user, and nothing here clears it.
  - The gate's occupancy rule independently blocks any new launch while the batch occupancy is unreleased.
- **Requeue:** a new attempt (k+1) of a row is allowed only through the continuation record of a newly approved batch. The record carries the current history, plus the rulings, for these cases:
  - NEVER_STARTED (any of the three causes; not a retry);
  - a verified tier-A OOM, or a tier-B failure the user ruled REGISTERED_OOM, while within the registered single retry.
  The prior attempts stay in the history; the retry count is derived from it (schema).

### 3.8 U input bundle: build_u_inputs_v1 (new; fixes blocking 2)
The builder produces the approved `skillformer_u_calibration_inputs_v1` from C4b and C7 outputs only, with nothing filled in by hand:
- **plan:** {path, sha256} of the prepare tool's calibration plan.
- **histories:** one canonical file {run_id: current ledger history} covering all six rows. Each history must be the ledger's current version, with the chain verified.
- **rulings:** {path, sha256} of the registered tier-B ruling records (existing schema, from the user's verbatim reply), or null.
- **runs:** one entry for each row whose last attempt is COMPLETE_ACCEPTED or FAILED_ACCEPTED, and only for those rows (compute_u_v4 refuses evidence for other rows):
  - `request`: the prepare tool's request file of that attempt; its SHA must equal the attempt's request_sha256.
  - `completion`: for a COMPLETE attempt, the completion receipt bytes from the stage-1 entry; for a FAILED attempt, null.
  - `returned`: the files of the evidence entry that accepted the last stage-2 result, restricted to RETURNED_PATHS. The reread's entry is used when there was a reread.
  - `observed_checkpoint_sha256`: from the stage-1 observation, either the SHA or null when absent.

Each pin is {path, sha256} to a write-once file in the entries. The builder refuses whenever any of the following holds:
- an entry is missing;
- a SHA differs;
- a history is not current;
- an observation is missing;
- the evidence does not match the attempt.
compute_u_v4 then re-verifies everything independently (verify_row).

### 3.9 What 2a still does not do
- It does not read snapshots (D7).
- It does not resolve UNKNOWN or an unevidenced pending launch.
- It makes no gate or selection decision at stage 1.
- It does not process E (package 2b).

## 4. Package 2b
As in v1 section 4.

## 5. Engineering decisions proposed here (for review)
1. As in v1, items 1, 3 and 4. Item 4 now reads as amended in section 3.1.
2. **Single history producer:** attempt_ledger_v1 holds versioned write-once histories with transition records (section 3.7). compute_u_v4, eng_gates_v2 and the continuation record read only the ledger's current versions.
3. **Transport failures:** they never consume the evidence reread, and they never overwrite a stage-2 result.
4. **Stage-1 observations:** stage 1 always observes the checkpoint of every terminal-classified run; C7 returns only RETURNED_PATHS.
5. **Calibration parallelism:** max_parallel = 1 is fixed for calibration.
6. **Windows:** as in v1, item 5, set by the user at batch approval.

## 6. Tests (amended; all on 241)
v1 section 6, plus these design tests. The paused-row case is listed first, as review blocking 1 named it.

1. **Paused never-started row, then approved continuation:**
   - A batch pauses after a failure. A row is NOT_STARTED_PAUSED, and the ledger appends the attempt with stage2 null (NEVER_STARTED).
   - prepare builds a continuation batch for the same plan; the record carries the current history.
   - stage v19 check_continuation accepts it; register_launch takes k+1, and the old attempt stays.
2. **Blocking cases, each refusing both a new launch and a continuation listing:**
   - an UNKNOWN last attempt;
   - a stage-1 transport-failed last attempt;
   - a stage-2-pending last attempt (stage2 null);
   - a pending launch with no stage-1 outcome, including a launch SSH call that timed out (it cannot be withdrawn); a launch refused before its SSH call is withdrawn, and the row becomes launchable again;
   - an EVIDENCE_INCOMPLETE last attempt with rereads 0.
3. **EVIDENCE_INCOMPLETE, then a successful reread:** the same attempt_id and request SHA are kept with rereads 1; validate_history accepts; there is no duplicate attempt; the U bundle uses the reread entry.
4. **Exhausted reread:** EVIDENCE_INCOMPLETE twice gives rereads 1 and CLOSED. A third C7 is refused, and requeue is refused.
5. **Reread transport failure:** the history is unchanged and the transition is recorded.
6. **One eligible OOM retry with the prior history kept:**
   - tier A: a second retry is refused by the registered limit;
   - tier B: the retry is allowed only with a REGISTERED_OOM ruling, and NOT_OOM stays CLOSED.
7. **Ledger integrity:** each of the following refuses:
   - an edited h<n>;
   - a broken previous-SHA chain;
   - a second register_plan;
   - an event out of the table;
   - a stage-2 transition for another attempt_id.
8. **End to end to U:**
   - Real-producer synthetic outputs (run v17 fault worker, as run17fin) are taken through supervisor v16 envelopes, accept v16, C7 accept_evidence_v1, the ledger and build_u_inputs_v1, then into compute_u_v4's 2H arm.
   - The cases are:
     - all completed;
     - one FAILED attempt, both with the checkpoint absent and with it present;
     - one reread.
   - A missing completion receipt, a missing observation or a file outside RETURNED_PATHS must make the builder refuse; none may be hand-filled.
9. **Calibration parallelism:** a calibration spec with max_parallel 2 is refused by prepare and by the common v25 check.

## 7. What is not decided here
As in v1 section 7.

## 8. Review round 1 (CODEX_REVIEW_ATTEMPT13): finding to fix
| finding | fix |
|---|---|
| B1 history lifecycle | section 3.7 table and rules; 3.1 launch admission; 3.5 continuation and explicit empty histories; tests 1-7 |
| B2 C7 to U interface, checkpoint observation | 3.2 observations and receipt; 3.3 RETURNED_PATHS only, verified projections, D7; 3.8 bundle builder; test 8 |
| B3 calibration parallelism | 3.1, 3.5; test 9 |
| NB1 budget prerequisites | 3.1 quota |
| NB2 no inheritance through renaming; COMPLETE semantics; release conditions | section 2; 3.2 |
| NB3 marker and ownership checks; signals; walk accounting | 3.1 coexistence; 3.6 |
