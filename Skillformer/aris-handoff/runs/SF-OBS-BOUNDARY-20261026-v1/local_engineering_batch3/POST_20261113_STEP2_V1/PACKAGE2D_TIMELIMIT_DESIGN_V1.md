# Package 2d: implementation design for amendment v6.2 (time-limit extension), V1 (2026-11-15)

中文摘要：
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
| one extension for ucal_out_1001; exact eligibility; not the registered retry | e_attempt_schema_v1t (extension record, disposition, history rules; section 3.1) |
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
### 3.1 e_attempt_schema_v1t (from e_attempt_schema_v1)
- **New record schema skillformer_timelimit_extension_v1.** It travels in the existing `rulings` map {attempt_id: record}, beside tier-B rulings; validate_ruling dispatches on the schema. Exact keys:
  - schema, attempt_id, failure_record_sha256;
  - failure_class "OTHER", failure_kind "time_or_authorization_limit", error "training time budget exceeded";
  - evidence_check "BoundaryError", evidence_phase "pre_step_check", raised_by_check true;
  - amendment_excerpt_sha256 = the v6.2 V2 SHA (1a44d42b…);
  - user_decision_verbatim = "确认 v6.2 1a44d42beb3d";
  - decided_at_utc.
- **Validation against the attempt,** all required:
  - the identity's plan_schema is the calibration plan, run_id ∈ V62_EXTENSION_ROWS = ("ucal_out_1001",), and the head is output_only;
  - the attempt is FAILED_ACCEPTED, and its failure projection matches the record's class, kind, error and failure_evidence (check, phase, raised_by_check) exactly;
  - failure_record_sha256 equals the projection's record_sha256;
  - the excerpt SHA and the verbatim decision equal the code constants.
  The value is "TIME_LIMIT_EXTENSION".
- **Disposition TIME_LIMIT_EXTENDED** for an attempt with a valid extension record.
- **validate_history:**
  - a non-last attempt may be NEVER_STARTED, INFRA_OOM_EVIDENCE or TIME_LIMIT_EXTENDED;
  - at most one TIME_LIMIT_EXTENDED per history;
  - retries are counted only over INFRA_OOM_EVIDENCE, so the registered limit is unchanged;
  - an extension record naming an ineligible attempt refuses the whole history.
- **requeue_eligible:** true also when the last attempt is TIME_LIMIT_EXTENDED.
- **Unchanged:**
  - every other rule, shape and the tier-B ruling;
  - E identities: the extension refuses any non-calibration identity.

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
- **common v25t** re-checks the same cap rule from the generated requests and the pinned `v62` file, replacing the single `seconds <= RUN_SECONDS_MAX` check. The batch window formula is unchanged: T_out + guard + W_MIN ≤ action_seconds ≤ runs × (T_out + guard) + W_MAX.

### 3.5 Chain s2t (CHAIN_S2T)
- **common v25t:** the cap rule (3.4); ledger v1t; prepare v1t; stage v19t; the bundle carries stage v19t and its closure; the server command forms name stage v19t and supervisor v16t; entries a4_s2u_<plan8>_b<n> as before. The calibration batch 2 entry is a4_s2u_ce286e9e_b2.
- **supervisor v16t, remote v17t, accept v16t, accept_evidence_v1t, gate v25t, runner v25t, executor v15t, bindings_s2_v1t:** import and pin cascade only, from the frozen chain s2 files.

### 3.6 U: u_extension_view_v1 (new) and build_u_inputs_v1t
- **build_u_inputs_v1t:** import swaps (ledger v1t, schema v1t). The bundle holds the full ledger histories and every ruling, including the extension record.
- **u_extension_view_v1 `view <bundle> <ledger root> <entries root> <out>`:**
  1. Re-reads the ledger histories through attempt_ledger_v1t and requires them byte-equal to the bundle's.
  2. Requires exactly one extension record, for ucal_out_1001, and that it validates under schema v1t.
  3. Re-verifies the eligibility from the original evidence. The extended attempt's C7 evidence entry (named by its stage2.evidence_entry; summary SHA equal to the ledger's) holds training/prefix/failure_record.json. The bytes must hash to the record's failure_record_sha256, and in those bytes failure_class, failure_kind, error, phase and failure_evidence (check, phase, raised_by_check) must be exactly the eligible values. This re-checks the projection against the file, never the projection alone.
  4. Writes the view bundle:
     - every row's history unchanged, except ucal_out_1001, whose extended attempt (and only it) is removed;
     - the rulings without the extension record;
     - the runs, plan and everything else byte-equal.
     The extended attempt has no entry in `runs`, because its last-attempt evidence is not used.
  5. Writes U_EXTENSION_CHECK.json containing:
     - schema;
     - the bundle, view and ledger-history SHAs;
     - the removed attempt (run_id, attempt_id, failure_record_sha256 and the eligibility facts);
     - the extension record SHA;
     - the amendment excerpt SHA.
- **compute_u_v4 `compute <snapshot> <view INPUTS.json> <output> <report>`** runs unchanged. It verifies every accepted row again, including ucal_out_1001's later attempt.
- **u_extension_view_v1 `bind <check> <compute_u output> <report>`** writes U_EXTENSION_BINDING.json: the check SHA, the output and report SHAs, and the view SHA named inside the output's calibration_arm pins.
- **The user's U confirmation** (write_u_confirmation.py) is shown the binding alongside the U output. u_approval_check_v2 is unchanged.

## 4. Server actions (each with its own plan, per-action review and token)
1. **Upload the bundle** a4_s2u_ce286e9e_b2_bundle (stage v19t and its closure).
2. **Launch a4_s2u_ce286e9e_b2:**
   - rows ucal_out_1001 (k2, extension), ucal_out_1002 (k2), ucal_out_1003 (k2), serial;
   - T_out = 36,000 s; action window 3 × (36,000 + 660) + 14,400 = 124,380 s;
   - the run authorization expiry is set to cover the window plus the margins, stated in the approval;
   - the plan folder a4_s2u_plan is already uploaded and unchanged.
3. **Readback r1..r3,** then C7 for the runs with stage 1 COMPLETE or FAILED.
4. **Then, locally:** build_u_inputs_v1t → u_extension_view_v1 view → handoff snapshot → compute_u_v4 → bind → the user's confirmation.

## 5. Tests (241, CPU; walk local) — design obligations
1. **Extension record:** accepted for ucal_out_1001's real attempt shape. Refused for:
   - another error text; an authorization-expiry message in the same kind; NUMERIC; tier-A OOM;
   - another failure record SHA; another excerpt SHA or decision text;
   - a raw row, ucal_out_1002, an E identity;
   - a second extension in the same history;
   - an extension on a non-last attempt that is not followed correctly.
2. **History lifecycle:**
   - [k1 extended, k2 complete] validates; [k1 extended, k2 time limit] → STOP_REPORT TIME_LIMIT, final; [k1 extended, k2 NUMERIC] → CAL_STOP_STABILITY;
   - [k1 extended, k2 tier-A OOM] → INFRA_RETRY_ONCE, and the retry count is 0 before k2; [k1 extended, k2 OOM, k3 OOM] → INFRA_RETRY_SPENT;
   - an OOM retry never renews the extension: a later timeout is still final;
   - out_1002 [k1 NOT_STARTED_PAUSED, k2 complete] is unchanged behaviour.
3. **Cap rule:**
   - accepted: 36,000 for the three out rows with the v62 pin;
   - refused: a raw row at 36,000; 36,001; no pin; a pin with another SHA; a mixed batch;
   - common v25t re-check: equal refusals from the generated plan.
4. **Ledger and stage:**
   - the real ledger v1t admits k2 for out_1001 only with the extension record;
   - the real stage v19t check_batch accepts the generated b2 spec (three rows, 36,000, continuation with the extension) and refuses the same spec without the record.
5. **U view:**
   - real ledger histories, plus synthetic accepted evidence for the out rows' later attempts (test_artifacts8_v1 producer, as chain1);
   - view → compute_u_v4 gives a U; the binding is written;
   - refused: a view removing another attempt; a changed other row; a failure-record file whose bytes differ; eligibility facts that differ in the file; two extension records; a bundle not equal to the ledger.
6. **Lifecycle through chain s2t (as life1/life2b):** prepare → bindings → task_config from the frozen snapshot; launch registration; stage-1 and stage-2 ledger steps on k2; the frozen plan validates after each transition.
7. **Walk:** b2 bundle upload, launch and readback to the SSH boundary, with injected SSH and policy copies.
8. **Untouched:** P2A/P2B/P2C frozen lists verify; the 2a calibration suites (ledger1, prep1, ubuild1, chain1, life1) pass unchanged.

## 6. Decisions proposed here (engineering)
1. A calibration-only derivative line with suffix t, rather than modifying frozen 2a files or numbering after 2b/2c.
2. The extension travels in the existing rulings channel (one structure for user-decided exceptions to a closed attempt), distinguished by its schema.
3. The frozen compute_u_v4 runs on a verified attempt view; u_extension_view_v1 re-verifies the original exception evidence from the file bytes and binds the view, the ledger and the output.
4. The extension constants (row, excerpt SHA, decision text) are code constants of schema v1t. A later amendment needs new versions; nothing is configurable at run time.

## 7. Not decided here
- The b2 action approvals: windows, run authorization expiry, GPU cap. Each comes with its own review and token.
- Any cap for output_only rows in batch E or the formal grid (v6.2 section 3, forward consequence).
