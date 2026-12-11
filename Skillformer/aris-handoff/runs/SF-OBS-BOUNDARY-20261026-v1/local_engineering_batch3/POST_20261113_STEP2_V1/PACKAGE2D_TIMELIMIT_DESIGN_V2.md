# Package 2d: implementation design for amendment v6.2 (time-limit extension), V2 (2026-11-15)

中文摘要（V2）：
- 设计复审第 1 轮（CODEX_REVIEW_ATTEMPT31）为 BLOCK，2 项阻断都已对照冻结代码核实，成立。
  - **B1：** compute_u_v4 的输出里没有视图或输入包的 SHA，"绑定"只是把几个文件放在一起，证明不了输出确实来自核验过的视图。
    - 修法：`bind` 在核验过的视图上重新执行冻结的 compute_u_v4，要求输出和报告逐字节相同（工具本来就是无时钟、可复现的）；
    - 另逐行核对 calibration_arm 里的最后一次尝试 ID 和重试数是否与视图一致。
  - **B2：** 延长资格原先只认行名和记录自身，任何计划里同名行的一次时限都能拿到例外。
    - 修法：例外钉死在批次 1 那一次原始失败上：计划 SHA、尝试 ID、请求 SHA、失败记录 SHA、第一段与证据条目及其摘要 SHA，全部写成代码常量；
    - 失败记录文件的 SHA 一旦固定，文件内容也就固定了，包括 phase=training。准备工具在生成批次前，会读取原始证据条目，逐字节重新核验；
    - 别的计划、别的尝试、新上限下的时限，都在训练准入之前就被拒绝。
- 非阻断意见 3–6 一并吸收：
  - 这三条只能用 36,000 秒，不能落到 6 小时那一档；
  - 视图之后接 compute_u_v4 的各种停止情形都要测，确认都不给出数值 U；
  - B 层裁定在视图中原样保留；
  - 后继尝试还不存在时，拒绝生成视图；
  - 写明断连的证据形式尚未定义；
  - U 交给用户时，原始时限、例外、完整历史、视图与披露放在一起。
- V1 原样保留。

V1 摘要（保留）：
- **目标：** 落实已生效的修订 v6.2（V2，1a44d42b…）。output_only 三条用 10 小时上限重排；ucal_out_1001 用一份固定下来的延长记录得到一次额外尝试；U 仍由冻结的 compute_u_v4 计算。
- **硬约束：** 不改动第 2a、2b、2c 包的任何冻结文件。其中 u_approval_check_v2 钉住了 compute_u_v4 的字节，批次 E 的计划工具和执行链都依赖它。所以 compute_u_v4 不能换。
- **做法：**
  - **延长记录走现有的"裁定"通道。** B 层裁定已经从账本、准备工具、续批记录、stage 检查一路传到分类器和 U 输入包，这里加一种新的记录类型。只对校准计划、只对 ucal_out_1001、只认那条精确的报错，每行最多一次，不计入登记重试。
  - **派生一组只服务校准的版本**（后缀 t，沿用之前 v17r 的先例）：尝试格式、分类器、账本、准备工具、stage，以及执行链 s2t。
  - **U：** 新工具 u_extension_view_v1 先从 C7 取回的失败记录原文重新核验延长资格，再生成"尝试视图"：只去掉被延长的那一次时限尝试，其他一概不动。冻结的 compute_u_v4 在视图上原样计算；核验记录绑定视图、账本历史和 U 输出，一起交给用户确认。
- **测试：** 复审第 6 条要求的各种情形，加上上限拒绝、视图拒绝、2a/2b/2c 不受影响、走查。全部在 241 上跑。

## 1. What v6.2 V2 requires (section 2 items 1–7, section 4)
| v6.2 rule | where it is enforced |
|---|---|
| T_out = 36,000 s only for ucal_out_1001/1002/1003 | prepare_step2_v1t and common v25t (the cap rule; section 3.4) |
| one extension, only for the batch-1 failure of ucal_out_1001; exact eligibility; not the registered retry | e_attempt_schema_v1t constants bind the exact original attempt (V2, section 3.1); prepare_step2_v1t re-verifies the original evidence bytes before any batch is generated (section 3.4) |
| out_1002/1003: NEVER_STARTED requeue with T_out; no exception | unchanged NEVER_STARTED rule; the extension record refuses these rows |
| any time-budget failure under T_out is STOP_REPORT, final | at most one extension per history; a second record for the row is refused; the classifier's existing TIME_LIMIT branch |
| OOM/disconnect retry independent; never renews the extension | retries are counted only over INFRA_OOM_EVIDENCE; the extension is not an OOM disposition |
| the earlier attempt contributes no value; its eligibility evidence is re-verified | u_extension_view_v1 (section 3.6) plus the frozen compute_u_v4 on the view |
| serial, each action approved | the existing chain mechanics (max_parallel 1; per-action approval) |

## 2. Strategy and what stays frozen
- **Not modified:**
  - 2a: chain s2 v25/v16/v17/v15, attempt_ledger_v1, e_attempt_schema_v1, eng_gates_v2, prepare_step2_v1, stage v19, build_u_inputs_v1;
  - compute_u_v3/v4 and u_approval_check_v2;
  - all of 2b (chain s2e, stage v20, P2B) and 2c (chain s2n, stage v21, P2C).
  The frozen lists P2A/P2B/P2C are re-verified by the tests.
- **New calibration-only derivatives,** each made by a derive script with asserted replacements on its frozen source, as in 2b and 2c. The suffix "t" marks the time-limit line:
  - e_attempt_schema_v1t, eng_gates_v2t, attempt_ledger_v1t, prepare_step2_v1t, a4_remote_stage_v19t;
  - CHAIN_S2T: common/gate/runner v25t, supervisor v16t, remote v17t, accept v16t, accept_evidence_v1t, executor v15t, bindings_s2_v1t;
  - build_u_inputs_v1t.
  The suffix keeps them clearly apart from the 2b/2c numbering.
- **New module:** u_extension_view_v1 (eligibility re-verification, attempt view, binding record).
- **Why not a compute_u_v5:** u_approval_check_v2 pins COMPUTE_U_V4_SHA256 and the v4 output contract. make_e_plan_v1, prepare_step2_v2 and the 2b chain import it, so a new U tool would cascade into frozen 2b. Running the frozen compute_u_v4 on a verified view keeps the U output exactly v4, produced by the v4 bytes.

## 3. Components
### 3.1 e_attempt_schema_v1t (from e_attempt_schema_v1) — V2: bound to the original attempt (round 1 B2)
- **ORIGINAL constants** (code; verified now against the ledger and the entries):
  - plan_schema skillformer_ucal_plan_v1, plan_sha256 ce286e9e0736f684f5e6c3a8886abeab97a8dde6c52fb4862713ae868e03e2f2;
  - run_id ucal_out_1001; attempt_id s2_k1_ucal_out_1001;
  - request_sha256 b56d29e57041be556a03a330118973a317855e938a710b95bdeadd3aa87d5079;
  - stage1: FAILED, readback_entry a4_s2u_ce286e9e_b1_r1, summary_sha256 bae60c3bb9a1b354cf9a49e2cfb21583c4afe3e0d0e5bbb478773e82ab97da18;
  - stage2: FAILED_ACCEPTED, evidence_entry a4_s2u_ce286e9e_b1_e1, summary_sha256 af62aa9dbabc4a5739a06647e9b95b989facb9f951cea2b10aa83d57925d6a33, evidence_rereads_used 0;
  - failure record_sha256 159522360dab05a05201224b64c3f7adfc918be02f8483a918fbaf70e962b5dd. This is the SHA of the failure record file itself, so its whole content is fixed by it, including phase "training", error "training time budget exceeded", failure_class OTHER, failure_kind time_or_authorization_limit and failure_evidence {check BoundaryError, phase pre_step_check, raised_by_check true, update 30,321}.
- **The extension record skillformer_timelimit_extension_v1** travels in the existing `rulings` map; validate_ruling dispatches on the schema. Exact keys: schema, attempt_id, failure_record_sha256, amendment_excerpt_sha256 (= the v6.2 V2 SHA 1a44d42b…), user_decision_verbatim (= "确认 v6.2 1a44d42beb3d"), decided_at_utc.
- **The record is valid only for the original attempt.** All of the following are required:
  - the attempt's identity has the ORIGINAL plan schema, plan SHA and run_id;
  - attempt_id, request_sha256, stage1 and stage2 (status, entry, summary SHA, rereads) equal the ORIGINAL constants;
  - the failure projection's record_sha256 equals the ORIGINAL failure SHA, and its class, kind, error and failure_evidence (check, phase, raised_by_check, update) equal the ORIGINAL values;
  - the record's fields equal the constants.
  Any other plan, history, attempt or timeout, including one under the new cap, cannot qualify. The value is "TIME_LIMIT_EXTENSION".
- **Disposition and history rules:**
  - TIME_LIMIT_EXTENDED applies to the original attempt with its record;
  - validate_history admits a non-last NEVER_STARTED, INFRA_OOM_EVIDENCE or TIME_LIMIT_EXTENDED, and at most one TIME_LIMIT_EXTENDED (only the original can be one);
  - retries are counted only over INFRA_OOM_EVIDENCE;
  - requeue_eligible is also true when the last attempt is TIME_LIMIT_EXTENDED;
  - an extension record naming any other attempt refuses the history.
- **Phase.** The frozen projection has no top-level phase. phase "training" is a fact of the failure record file, which the ORIGINAL failure SHA fixes. prepare_step2_v1t re-reads that file from the e1 entry before admission (section 3.4).

### 3.2 eng_gates_v2t (from eng_gates_v2)
- **Imports:** e_attempt_schema_v1t.
- **classify_calibration_row:** a last attempt with an accepted OTHER failure whose rulings carry a valid extension gives REQUEUE_UNDER_APPROVAL, cause "TIME_LIMIT_EXTENSION".
- **Unchanged:**
  - everything else; a later attempt is classified exactly as before;
  - a timeout under T_out is STOP_REPORT TIME_LIMIT, because a second extension is refused;
  - the E classifier (classify_segment) is not used by the calibration line.

### 3.3 attempt_ledger_v1t and a4_remote_stage_v19t
- **attempt_ledger_v1t:** import swaps only (schema v1t, gates v2t). Events and rulings already thread through every call.
- **a4_remote_stage_v19t:** the REVIEWED closure adds the v1t/v2t files. check_continuation validates the continuation record's histories and rulings with gates v2t. Nothing else changes; purpose u_calibration_2h only.

### 3.4 prepare_step2_v1t (from prepare_step2_v1) and the cap
- **Config:** the existing keys plus `v62`, which is null or the pin of the v6.2 V2 file (its SHA must be 1a44d42b…).
- **Limits:**
  - `limits.seconds` ≤ 21,600 as before;
  - or exactly 36,000, only when `v62` is pinned and every batch row ∈ {ucal_out_1001, ucal_out_1002, ucal_out_1003};
  - anything else is refused (for example 36,000 with a raw row, 36,001, or 36,000 without the pin).
- **Continuation:** the extension record is pinned in the config's `rulings` for ucal_out_1001. It enters the continuation record like a tier-B ruling, so the launch, stage and ledger all see it.
- **Pre-admission eligibility (V2, round 1 B2).** When a batch row carries the extension, prepare_step2_v1t requires the config's `entries_root` and checks, before any file is generated:
  - the e1 evidence summary SHA and the r1 stage-1 summary SHA equal the ORIGINAL constants;
  - returned/ucal_out_1001/training/prefix/failure_record.json hashes to the ORIGINAL failure SHA;
  - in those bytes, phase, error, class, kind and failure_evidence (check, phase, raised_by_check, update) are the eligible values.
  A missing file, a different SHA or a contradictory field refuses the batch. The ledger (register_launch) and stage v19t (check_continuation) refuse any extension that is not the original by the schema constants, so a mismatch is refused before training admission.
- **The exact cap for these rows (V2, non-blocking 3).** Any batch row ∈ {ucal_out_1001, 1002, 1003} requires `v62` pinned and `limits.seconds` exactly 36,000; the ≤ 21,600 branch is not available for these rows. Other calibration rows keep ≤ 21,600 and can never use 36,000.
- **common v25t** re-checks the same cap rule (both directions) from the generated requests and the pinned `v62` file, replacing the single `seconds <= RUN_SECONDS_MAX` check. The batch window formula is unchanged: T_out + guard + W_MIN ≤ action_seconds ≤ runs × (T_out + guard) + W_MAX.

### 3.5 Chain s2t (CHAIN_S2T)
- **common v25t:** the cap rule (3.4); ledger v1t; prepare v1t; stage v19t; the bundle carries stage v19t and its closure; the server command forms name stage v19t and supervisor v16t; entries a4_s2u_<plan8>_b<n> as before. The calibration batch 2 entry is a4_s2u_ce286e9e_b2.
- **supervisor v16t, remote v17t, accept v16t, accept_evidence_v1t, gate v25t, runner v25t, executor v15t, bindings_s2_v1t:** import and pin cascade only, from the frozen chain s2 files.

### 3.6 U: u_extension_view_v1 (new) and build_u_inputs_v1t
- **build_u_inputs_v1t:** import swaps (ledger v1t, schema v1t). The bundle holds the full ledger histories and every ruling, including the extension record.
- **u_extension_view_v1 `view <bundle> <ledger root> <entries root> <out>`:**
  1. Re-reads the ledger histories through attempt_ledger_v1t and requires them byte-equal to the bundle's histories (the authoritative ledger is never changed).
  2. Requires exactly one extension record, for the ORIGINAL attempt, valid under schema v1t.
  3. Re-verifies the eligibility from the original bytes, as prepare does (the e1 entry, the ORIGINAL failure SHA, the field values).
  4. **Refuses while the extended attempt is still the last attempt of ucal_out_1001.** A view needs a later attempt; until then there is no U, and the tool reports that state without producing a view.
  5. Writes the view bundle:
     - every row's history byte-equal, except ucal_out_1001, whose ORIGINAL attempt (and only it) is removed;
     - no renumbering; every later attempt, including later failures, stays;
     - the rulings without the extension record, every tier-B ruling unchanged;
     - `runs`, plan and everything else byte-equal (the removed attempt is not the last, so it has no `runs` entry).
  6. Writes U_EXTENSION_CHECK.json: schema, the bundle SHA, the view SHA and path, the ledger-history SHA, the removed attempt (with the ORIGINAL constants and the re-verified facts), the extension record SHA and the amendment excerpt SHA.
- **compute_u_v4 `compute <snapshot> <view INPUTS.json> <output> <report>`** runs unchanged on the view.
- **u_extension_view_v1 `bind <check> <snapshot> <output> <report> <out>` (V2, round 1 B1):** an executable verification through the frozen interfaces.
  1. Re-validates the check: the view at its recorded path still has its recorded SHA, and the check's own steps 1–3 are repeated against the ledger and entries.
  2. Re-executes the frozen compute_u_v4 `compute(snapshot, view)` in this process. compute_u_v4 is deterministic: canonical JSON, no clock values, and the report records only input SHAs and paths. The result must be byte-equal to the supplied output and report. An output from another view, another selected attempt or another snapshot is refused.
  3. Cross-checks the output's calibration_arm against the view row by row: last_attempt_id equals the view's last attempt, ucal_out_1001's is never the ORIGINAL attempt id, and retries_used equals the view's count of prior INFRA_OOM_EVIDENCE attempts.
  4. Writes U_EXTENSION_BINDING.json: the check SHA, the snapshot SHA, the output and report SHAs, and the result of each step.
- **What the user is shown with the U result (V2, non-blocking 6):**
  - the original timeout (failure record facts);
  - the v6.2 exception (excerpt SHA, decision);
  - the full ledger history and the computation view;
  - the check and the binding;
  - the exposure disclosures of v6.2 section 3.
  compute_u_v4's own report describes v6.1 only; the binding states the v6.2 exception beside it. write_u_confirmation.py is unchanged and runs only after the binding exists. u_approval_check_v2 is unchanged and does not validate the binding; the workflow requires it.

## 4. Server actions (each with its own plan, per-action review and token)
1. **Upload the bundle** a4_s2u_ce286e9e_b2_bundle (stage v19t and its closure).
2. **Launch a4_s2u_ce286e9e_b2:**
   - rows ucal_out_1001 (k2, extension), ucal_out_1002 (k2), ucal_out_1003 (k2), serial;
   - T_out = 36,000 s; action window 3 × (36,000 + 660) + 14,400 = 124,380 s;
   - the run authorization expiry is set to cover the window plus the margins, stated in the approval;
   - the plan folder a4_s2u_plan is already uploaded and unchanged.
3. **Readback r1..r3,** then C7 for the runs with stage 1 COMPLETE or FAILED.
4. **Then, locally:** build_u_inputs_v1t → u_extension_view_v1 view → handoff snapshot → compute_u_v4 → bind → the user's confirmation.

## 5. Tests (241, CPU; walk local) — design obligations (V2)
1. **Extension record (schema v1t):** accepted only for the ORIGINAL attempt shape, using the real ledger attempt. Refused for:
   - another plan SHA with the same row name;
   - another attempt id or request SHA with the same failure;
   - another failure SHA;
   - a matching-looking timeout under the new cap, with the same error and kind;
   - an authorization-expiry message in the same kind; NUMERIC; tier-A OOM;
   - another excerpt SHA or decision text;
   - a raw row, ucal_out_1002, an E identity;
   - a second extension in one history.
2. **Admission before training (round 1 B2):**
   - prepare_step2_v1t refuses (no files written) when the e1 entry is missing, the failure file's bytes differ, or a field contradicts;
   - the real ledger v1t register_launch refuses k2 for ucal_out_1001 without the record, with a non-original record, and for another calibration plan whose row has the same name;
   - the real stage v19t check_batch accepts the generated b2 spec and refuses it with the record removed or altered.
3. **History lifecycle (classifier v2t):**
   - [original extended, k2 complete] → class from k2;
   - [orig, k2 timeout under 36,000] → STOP_REPORT TIME_LIMIT, final (no record can extend k2);
   - [orig, k2 NUMERIC] → CAL_STOP_STABILITY;
   - [orig, k2 failing the learning gate] → CAL_STOP_STABILITY;
   - [orig, k2 tier-A OOM] → INFRA_RETRY_ONCE with 0 retries used before k2; [orig, k2 OOM, k3 OOM] → INFRA_RETRY_SPENT; [orig, k2 OOM, k3 timeout] → STOP_REPORT TIME_LIMIT;
   - tier-B REGISTERED_OOM and NOT_OOM rulings on k2;
   - out_1002 [k1 NOT_STARTED_PAUSED, k2 complete] unchanged;
   - transport failure and UNKNOWN keep their stop/report handling. Disconnect has no registered evidence form (eng_gates_v2 DISCONNECT_EVIDENCE_KINDS is empty), and this package does not create one.
4. **The cap (both directions):**
   - accepted: 36,000 for the three out rows with the v62 pin;
   - refused: these rows below 36,000 (for example 18,000, or 21,600 through the general branch); a raw row at 36,000; 36,001; no pin; a pin with another SHA; a mixed batch;
   - common v25t gives the same refusals from a generated plan.
5. **The U path, real view → frozen compute_u_v4,** with synthetic accepted evidence for the later attempts (the test_artifacts8_v1 producer, as chain1):
   - k2 complete and passing → a numeric U, the check and the binding;
   - k2 timeout, NUMERIC, failed gate, pending INFRA_RETRY_ONCE, exhausted retry, out_1002/1003 still never started, unresolved evidence (awaiting / incomplete before reread) → STOPPED_REPORT or refusal, never a numeric U;
   - tier-B rulings on k2 survive the view unchanged and give the same class as in the full history;
   - a view requested while the original attempt is still last → refused, no view.
6. **Binding (round 1 B1):** refused for:
   - an output and report from another view (another selected attempt, a later failure removed, another row changed);
   - an output from another snapshot;
   - an edited output or report;
   - a view file changed after the check;
   - a calibration_arm whose last_attempt_id is the ORIGINAL attempt.
7. **Lifecycle through chain s2t (as life1/life2b):** prepare → bindings → task_config from the frozen snapshot; launch registration; stage-1 and stage-2 ledger steps on k2; the frozen plan validates after each transition.
8. **Walk:** b2 bundle upload, launch and readback to the SSH boundary (injected SSH, policy copies).
9. **Untouched:** P2A/P2B/P2C frozen lists verify; the 2a calibration suites (ledger1, prep1, ubuild1, chain1, life1) pass unchanged.

## 5b. Review round 1 (CODEX_REVIEW_ATTEMPT31): findings to fixes
| finding | fix |
|---|---|
| B1 the bind used a field absent from the frozen output | bind re-executes the frozen compute_u_v4 on the checked view and requires byte-equal output and report; calibration_arm cross-check; tests 6 |
| B2 extension not restricted to the original failure | ORIGINAL constants (plan, attempt, request, stages, entries, failure SHA); pre-admission re-verification of the file bytes (phase training) in prepare; ledger and stage refuse non-original records; tests 1–2 |
| NB3 exact cap | the three rows require exactly 36,000; test 4 |
| NB4 U-path coverage, tier-B in the view, view before a later attempt | tests 3, 5; view step 4 refuses |
| NB5 disconnect | stated in test 3: no registered form; unchanged stop/report |
| NB6 provenance with U | section 3.6, "What the user is shown" |

## 6. Decisions proposed here (engineering)
1. A calibration-only derivative line with suffix t, rather than modifying frozen 2a files or numbering after 2b/2c.
2. The extension travels in the existing rulings channel (one structure for user-decided exceptions to a closed attempt), distinguished by its schema.
3. The frozen compute_u_v4 runs on a verified attempt view; u_extension_view_v1 re-verifies the original exception evidence from the file bytes, and binds by re-executing compute_u_v4 on the checked view (byte-equal output and report).
4. The extension constants (the original plan, attempt, request, stages, entries and failure SHA, the excerpt SHA and the decision text) are code constants of schema v1t. A later amendment needs new versions; nothing is configurable at run time.

## 7. Not decided here
- The b2 action approvals: windows, run authorization expiry, GPU cap. Each comes with its own review and token.
- Any cap for output_only rows in batch E or the formal grid (v6.2 section 3, forward consequence).
