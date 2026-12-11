# Codex binding review 6 fixes (executor v7, vpn_record_v2, BINDINGS_V6), 2026-11-08, Claude Opus 5.5

User decisions verbatim (2026-11-08):
- ~10:35 local: "Fix, Codex reviews";
- ~10:58 local, on Codex's point 3: "裸 rasdial，按原文字面".

Review 6: `CODEX_BINDING_REVIEW_ATTEMPT6/RESPONSE_TEXT.md` (`47ca2b0a…`), VERDICT BLOCK, 2 blocking findings. Both, and
the non-blocking one, were verified as real (`CODEX_BINDING_REVIEW_ATTEMPT6/CLAUDE_VERIFICATION.md`).

Files:
- executor v7 `execute_delegated_action_v7.py` (`ba199a5b…`);
- VPN recorder `vpn_record_v2.py` (`ad3076f9…`), which replaces `vpn_check_v1.py`;
- bindings `BINDINGS_V6/`: the same plan bytes, with new request documents and texts.

Case names are keys in `BINDINGS_V6/EXECUTOR_V7_TEST_RESULT.json.txt` (141 cases, PASS) and in
`BINDINGS_V6/DRY_WALK_EXECUTOR_V7_RESULT.json.txt` (A–H, PASS).

## The user's decision: the literal VPN method

The escalated call is the bare command `rasdial` and nothing else: no script, no redirect. A recorder that is never
escalated runs before and after it:
1. `vpn_record_v2.py begin <label>` writes `BEGIN.json` with the start time T0.
2. The escalated call: a Claude Code PowerShell tool call with `dangerouslyDisableSandbox=true` whose whole command is
   `rasdial` (or Codex with `sandbox_permissions=require_escalated`).
3. `vpn_record_v2.py finish <label> --escalated-call <context> --exit-code <n> --stdout-file <file>`. The file holds the
   call's output, transcribed verbatim from the tool result. Finish writes `stdout.txt`, `METHOD_RECORD.json` and, only if
   the check passes, `VPN_EVIDENCE_V1.json`.

The check passes when all of these hold:
- the exit code is 0;
- a line equals NEWSLAB442;
- the declared context is one of the two fixed ones;
- finish runs within 120 s of begin.

The evidence time is T0 floored to the second. The output was observed after T0, so freshness can be understated and is
never overstated.

The method record says plainly that the context is the operator's declaration and that the stdout is the operator's
transcription of the tool result. Neither step can observe the sandbox or the tool result.

## B1: the VPN evidence is not bound to one call

**Rule.** All four files of a check describe the same call. `check_vpn()` now requires:
- the same label in `BEGIN.json` and `METHOD_RECORD.json`;
- the record's `begin_at_utc` equals `BEGIN.json`'s;
- the record's and the evidence's `observed_at_utc` both equal `observed_from(begin)` (T0 floored to the second);
- `0 <= finish - begin <= 120 s`;
- `stdout.txt`, decoded by the recorder's rule (UTF-8, CRLF to LF), equals the record text, which equals the evidence text;
- the stdout SHA matches;
- canonical JSON for both the record and the evidence;
- NEWSLAB442 present in that text.

Tests:
- Codex's two reproductions:
  - `vpn_refused_evidence_time_later_than_record`: the evidence time is moved 20 minutes later;
  - `vpn_refused_raw_stdout_disconnected_texts_connected`: the raw bytes say "No connections", the record's SHA is updated,
    and the texts still say connected.
- Also refused:
  - `vpn_refused_record_begin_time_moved`;
  - `vpn_refused_record_finish_outside_span`;
  - `vpn_refused_evidence_and_record_time_moved_together`: BEGIN unchanged;
  - `vpn_refused_begin_missing`;
  - `vpn_refused_evidence_require_escalated_false`;
  - `vpn_refused_record_escalation_changed`;
  - `vpn_refused_evidence_not_canonical`;
  - `vpn_refused_reused`;
  - `vpn_refused_absent`;
  - `vpn_refused_disconnected`, `vpn_refused_undeclared_escalation`, `vpn_refused_finish_after_span`: the recorder wrote no
    evidence in these three.
- Recorder (the real recorder):
  - `vpn_tool_connected_writes_canonical_evidence_at_begin_time`;
  - no evidence for `vpn_tool_disconnected_no_evidence`, `vpn_tool_nonzero_exit_no_evidence`,
    `vpn_tool_undeclared_escalation_no_evidence`, `vpn_tool_finish_after_span_no_evidence`;
  - refused: `vpn_tool_finish_without_begin_refused`, `vpn_tool_finish_twice_refused`, `vpn_tool_begin_twice_refused`.

## B2: labels can leave their root

**Rule.** A label is a plain name `[A-Za-z0-9][A-Za-z0-9_-]{0,63}`, and the resolved directory must sit directly under its
root.
- The recorder checks this before creating anything (`vpn_record_v2.folder`).
- The executor checks the probe label and the VPN label the same way (`input_dir`) before reading any file. In live mode it
  still requires the roots `SERVER_PROBES` and `VPN_CHECKS` and no `TEST` label.

Tests:
- recorder refuses `vpn_tool_label_absolute_path_refused`, `_parent_segment_`, `_subpath_`, `_empty_`, `_dot_` and creates
  nothing outside its root;
- executor refuses `refused_vpn_label_absolute_path`, `refused_vpn_label_parent_segment`, `refused_vpn_label_subpath`,
  `refused_probe_label_absolute_path`, `refused_probe_label_parent_segment` before any process.

## Non-blocking: the interrupted flag

`interrupted` is now true when the only interrupt was one deferred while preparing close (it is re-raised at the end).
- Test: `interrupt_while_preparing_close_deferred_close_once` asserts it.
- Dry walk H asserts it with the real gate.

## Unchanged and still tested

- The 32-case gate fault matrix `gate_*`.
- Interrupt and finalization cases from review 5.
- Runner outcomes (7).
- Review binding and verdict checks: 16 refusals, 4 accepted.
- Real review files refused (4: API attempt 4, Codex attempts 5 and 6, and the Codex fix4 PASS without a request record),
  plus the real probe bytes (2).
- Probe checks and freshness.
- Record write failures (3).
- Final checks (2).
- Policy prechecks (3).
- Stale clock.
- Second invocation.

Dry walk with the real gate and runner:
- A: upload PASS, then launch LAUNCHED;
- B: transport fails after open;
- C, D, F: re-locked without running;
- G: interrupt inside the runner;
- H: interrupt while preparing close;
- E: probe refusals.

The live policy is unchanged.

## Bindings V6

The plans are V3/V4/V5's byte for byte: upload `808e9b90…`; raw launch `8d6c25c3…` with expires_at 2026-11-08T17:00:00Z,
so the start must be by about 06:50Z server time; the clock record expires at 07:29Z.

The approval text is the fixed text naming executor v7, then the R1 probe sentence, then the VPN sentence, which states
the literal method. The user's 10:58 decision is added verbatim.

## Execution order once a review passes (each action)

1. Fresh read-only probe and Claude's inspection.
2. `vpn_record_v2.py begin`, the escalated bare `rasdial`, then `finish`.
3. The executor immediately, so the VPN evidence still has more than 120 s of its 300 s left at init.
