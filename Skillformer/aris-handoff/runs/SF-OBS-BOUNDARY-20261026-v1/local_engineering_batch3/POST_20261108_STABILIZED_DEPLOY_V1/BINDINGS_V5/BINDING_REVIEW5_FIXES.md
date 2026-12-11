# Codex binding review 5 fixes (executor v6, vpn_check_v1, BINDINGS_V5), 2026-11-08, Claude Opus 5.5

User decision verbatim (2026-11-08 ~10:35 local): "Fix, Codex reviews".
Review 5: `CODEX_BINDING_REVIEW_ATTEMPT5/RESPONSE_TEXT.md` (`9113ff1e…`), VERDICT BLOCK. All three blocking findings and the
non-blocking one were verified as real (`CODEX_BINDING_REVIEW_ATTEMPT5/CLAUDE_VERIFICATION.md`).

Files:
- executor v6 `execute_delegated_action_v6.py` (`056533c1…`);
- new VPN tool `vpn_check_v1.py` (`e28ac02e…`);
- bindings `BINDINGS_V5/`: the same plan bytes, new request documents and texts.

Every claim below names a case. Test case names are keys in `BINDINGS_V5/EXECUTOR_V6_TEST_RESULT.json.txt` (122 cases,
PASS). Dry-walk case names are keys in `BINDINGS_V5/DRY_WALK_EXECUTOR_V6_RESULT.json.txt` (A–H, PASS).

## B1: an interrupt before the first close skips it

**Rule.** Once open has been attempted, close must be attempted exactly once, and no recording may run before it. The
code from the open attempt to the close subprocess is limited to local reads:
- whether the open audit exists, and its SHA;
- the current policy SHA;
- whether the record directory exists.

An interrupt during those reads is deferred: it is kept, the read is repeated (at most 3 tries), and the interrupt is
re-raised after finalization. The reads are not gate steps, so repeating them is not a retry.

Implementation:
- Finalization is guaranteed by a `finally` in `main()`. It is also reached when recording inside an except handler is
  itself interrupted; `handled` stays False, `interrupted` is set, and that exception propagates after finalization. The
  completion flag replaces `sys.exc_info()`, which can also return an exception the caller is handling.
- `finalize()` first does the local reads, then calls the gate close, and only after that records `close_result`.
- Close is skipped only when no open audit exists (`NOT_NEEDED_NO_OPEN_AUDIT`): the policy writer writes the audit before
  the policy, so open cannot have committed. Otherwise the gate's own close checks decide.
- `close_invoked` is set before the close subprocess starts. Close is never invoked a second time; this follows Codex's
  agreement for an interrupt that lands on close itself.
- The method record has `close_invocations` (counting subprocess rows only), `close_invoked`, `close_state`,
  `deferred_during_close_preparation`, and `gate_left_open` as true, false or `"UNKNOWN"` (when the policy cannot be read).

Tests:
- `interrupt_while_preparing_close_deferred_close_once`: an interrupt while hashing the open audit. Close runs once,
  record-result runs, the final check fails because of the deferred interrupt, and the interrupt is re-raised.
- `interrupt_while_recording_interrupt_still_closes`: a second interrupt while the first one is being recorded.
- `interrupt_while_recording_error_still_closes`: an interrupt while a local error is being recorded.
- `repeated_interrupts_in_close_preparation_recorded_open`: 3 interrupts in the reads. Close is not invoked
  (`NOT_INVOKED_LOCAL_READS_FAILED`), with `gate_left_open: true` and 3 deferred interrupts recorded.
- `policy_unreadable_after_close_gate_state_unknown`: `gate_left_open: "UNKNOWN"`.
- The 32-case matrix `gate_<step>_<fault>` again. Open faults before its write give `NOT_NEEDED_NO_OPEN_AUDIT` with no close
  call. Every run asserts `close_invocations == number of close calls <= 1`.
- Dry walk H `H_interrupt_while_preparing_close`: with the real gate, after a successful launch, the interrupt while
  preparing close is deferred, the real close runs once, `LAUNCHED` is recorded, and the interrupt is re-raised.
- Dry walks F and G (interrupt after the open commit, and inside the runner) still pass.

## B2: the review check does not bind the plan or the approval texts

**Rule.** The review must cover the exact bytes the executor uses. The `REQUEST_RECORD.json` next to the review must list,
with their current SHA-256, all four of:
- this executor;
- the action's request document;
- the action's plan file;
- `APPROVAL_TEXTS.json`.

The approval texts are read once, compared, and then parsed from those same bytes. The plan is pinned before the check and
loaded by that pin (path and SHA).

Tests:
- `review_refused_plan_drift_valid_limit_variant`: Codex's example, upload `action_seconds` 120 → 240. The plan still
  passes `validate_plan` and is refused.
- `review_refused_approval_texts_drift`.
- `review_refused_record_without_plan`, `review_refused_record_without_texts`, `_without_executor`, `_older_executor`,
  `_without_request`.
- All refusals happen before any gate step.

## B3: the VPN evidence claims escalation without a separate escalated call

**Rule.** The VPN check is the user's method, as its own call:
- `vpn_check_v1.py` runs one no-argument `rasdial`, and the operator starts the script as a separate escalated call. For
  Claude that is a tool call with the sandbox disabled; for Codex, `sandbox_permissions=require_escalated`.
- The operator states the context with `--escalated-call`, chosen from a fixed list, and the method record keeps it verbatim.
- The canonical `VPN_EVIDENCE_V1.json` with `require_escalated: true` is written only if rasdial exited 0, a line equals
  NEWSLAB442, and the context is a declared escalated call.

The executor no longer runs rasdial. It takes the VPN check label as input and checks:
- the method record: separate call, declared escalation, passing, no reconnect, no credentials, no server connection,
  method document SHA, stdout SHA;
- the evidence: canonical, `require_escalated` true, same stdout as the record, NEWSLAB442 present;
- that the check is claimed once and is fresh (more than 120 s left of the gate's 300 s at init, 60 s at open, and within
  900 s at the runner).

Limitation, stated plainly: neither script can observe the sandbox. The record holds the operator's declaration of the
escalated call; the executor checks that this declaration is present and from the fixed list.

Tests:
- VPN tool (the real writer, only rasdial injected):
  - `vpn_tool_connected_writes_canonical_evidence`;
  - no evidence for `vpn_tool_disconnected_gbk_no_evidence` (this host's real "没有连接" output in GBK),
    `vpn_tool_nonzero_exit_no_evidence`, `vpn_tool_timeout_no_evidence`, `vpn_tool_startup_no_evidence`,
    `vpn_tool_undeclared_escalation_no_evidence`;
  - `vpn_tool_label_is_exclusive`.
- Executor:
  - `vpn_refused_disconnected`, `_undeclared_escalation`, `_evidence_require_escalated_false`,
    `_record_escalation_changed`, `_evidence_not_canonical`, `_reused`, `_absent`;
  - `vpn_too_old_before_init`, `vpn_too_old_before_open`;
  - `probe_and_vpn_claimed_on_use`, `live_policy_refuses_test_inputs`.
- The stub process asserts that the executor never runs rasdial.

## Non-blocking: one verdict rule

The rule, stated identically in the executor docstring and the Codex request: the first non-empty line, with surrounding
`*` and spaces removed, must equal `VERDICT: PASS`, and no other line may state a verdict. Writing exactly `VERDICT: PASS`
is recommended.

Tests:
- refused: 9 verdict-line forms;
- accepted: 4 forms (`review_accepted_*`).

## Unchanged and still tested

- Runner outcomes (7 cases plus the launch occupancy case), freshness of the probe at init, open and runner.
- Record write failures (3).
- Final checks (2).
- Policy prechecks (3) and stale clock.
- Probe checks (`probe_*`: 15 refusals plus the launch GPU rule), `upload_not_bound_by_gpu_rule`.
- Second invocation.
- Real probe bytes (2).
- Real review files refused (3: API attempt 4, Codex attempt 5, and the Codex fix4 PASS without a request record).

## Bindings V5

The plans are V3/V4's byte for byte: upload `808e9b90…`; raw launch `8d6c25c3…` with expires_at 2026-11-08T17:00:00Z, so
the start must be by about 06:50Z server time and the clock record expires at 07:29Z. The approval text is the fixed text
naming executor v6 and the cross-family review, then the R1 probe sentence, then the VPN sentence from the action's own
check; the user's 10:35 instruction is added verbatim.

## Known conservative outcome (v20 gate, unchanged)

After a launch is re-locked without running (C, D, F) or with an unknown result (B, G), the reviewed gate keeps
`remote_occupancy = LAUNCH_UNKNOWN` until a separate user decision. The executor never edits the policy.

## Current VPN state

At about 10:30 local, no-argument rasdial showed no connection. Claude does not reconnect; the user reconnects. Execution
needs a fresh passing `vpn_check_v1.py` call after that.
