# Fix for Codex binding review 11 (B1, quiet-window field filled by the executor): executor v12, BINDINGS_V11, 2026-11-08, Claude Opus 5.5

## User decision, verbatim

Recorded in `USER_QUIET_CONFIRMATION_VERBATIM_20261108_V1.md` (about 18:15 local, 2026-11-08, Claude Code session).

- **Claude's question:** "请你确认一句：另一主线（CL107 继续运行不算）在接下来多长时间内不会启动新的 preflight 或 launch？比如“另一主线 2 小时内不会启动新的 preflight 或 launch”。"
- **User's answer:** "至少4天"

`QUIET_CONFIRMATION_20261108_V1.json` (`62261237…`) records both verbatim, plus:

- the scope: CL107 continuing to run is excluded;
- 5,760 minutes;
- `window_start_utc` 2026-11-08T10:15:00Z.

The window start is earlier than the answer arrived (read at about 10:17Z), so the remaining window can only be understated.
`BINDINGS_V11/QUIET_CONFIRMATION.json` is a byte copy of it.

## B1 and the fix

Codex found that executor v11 filled `other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed` with
`max(60, ceil(required/60))`. None of these covered the window after the readback starts:

- the probe, which shows one moment;
- the CL107 decision and the reply, which cover running alongside CL107;
- R1, which covered our training.

`execute_delegated_action_v12.py` (`e743280f…`) is v11 with only the following changes (compare it directly with v11):

1. **Binding.** The review's request record must also cover `BINDINGS_V11/QUIET_CONFIRMATION.json`; it is read once and
   hashed with the other coexistence files.
2. **Record checks before anything is claimed.** These run at the review step, before the probe, the VPN check or
   INIT_CLAIM is claimed. The run is refused when:
   - the record is missing or differs from the reviewed bytes;
   - the schema differs;
   - `minutes` is not a positive int (bool and string are refused);
   - the question or answer is empty;
   - `window_start_utc` has no timezone.
3. **Derived value.** After the clock is read, the executor computes:
   - `needed = max(60, ceil((action_seconds + margin) / 60))`, which is exactly v20's requirement;
   - `remaining = floor((minutes·60 − elapsed) / 60)`.

   It refuses at step `quiet_window` before INIT_CLAIM and init when the start lies in the future or
   `remaining < needed`. Otherwise the approval field is `remaining`, never a constant.
4. **Approval text.** `user_approval_verbatim` adds the bound `quiet_template` sentence. It contains:
   - the record's SHA-256;
   - the user's answer verbatim;
   - minutes and start;
   - remaining and needed;
   - that CL107 continuing is excluded;
   - that this confirmation is the only basis of the field, and that the standing R1 guarantee (which covered our
     training) is not used for it.
5. **Later re-checks.** Every later freshness point (the second before-init check, before open, before the runner)
   refuses unless the window still covers `needed` minutes from that moment. A refusal before the runner, after open, is
   re-locked by the normal finalization.

A refusal at `quiet_window` follows the existing rule for refusals between the input claim and INIT_CLAIM (policy,
clock): the used probe and VPN check are spent, nothing is written for the entry, and a later run with new inputs is not
blocked. The elapsed time uses the executor's local UTC clock. The user's window is a statement about real time, and the
start is understated.

## Bindings V11

`build_bindings_v11.py` (`8425ad44…`) built them.

- **Unchanged from V10, byte for byte:**
  - the plans (readback `aead9d2c…`);
  - the decision `02971533…`;
  - the reply `ba390d26…`;
  - `COEXISTENCE_PROCESSES.json` `3f76d3a7…`.
- **New:** `QUIET_CONFIRMATION.json` `62261237…`.
- **Texts:** `APPROVAL_TEXTS.json` `68240748…`. These texts:
  - name executor v12;
  - add the user's latest answer "至少4天";
  - add `quiet_template`.
- **Request documents:** regenerated with a v12 note: UPLOAD `9ed1ef4f…`, RAW_LAUNCH `97bd13c9…`, RAW_READBACK
  `84a99123…`.

A first build used a shorter quiet sentence that did not say R1 is not the basis. During self-check I strengthened the
sentence and rebuilt. The first build is kept unchanged, unused and unreviewed, as
`BINDINGS_V11_SUPERSEDED_DRAFT_20261108/`.

## Evidence

All case names below are keys in the result files.

**Tests.** `test_execute_delegated_action_v12.py` (`dcb8a6f2…`): 215 cases, PASS
(`BINDINGS_V11/EXECUTOR_V12_TEST_RESULT.json.txt`). The 196 v11 cases are kept, none dropped, plus 19 new ones:

- **Derived value:**
  - `readback_quiet_field_is_floor_of_remaining_window`: the window starts 100 minutes earlier; the field is 5,659 or
    5,660 and lies between the bounds computed before and after the run.
  - `readback_approval_text_carries_answer_and_window`: answer, SHA, remaining and needed, and the R1 sentence.
  - `quiet_window_rechecked_at_init_open_runner`: four freshness notes; the first, before derivation, has none.
  - `upload_quiet_field_from_bound_record_not_constant`: from the real bound record.
- **Binding:**
  - `cl107_decision_alone_without_quiet_confirmation_no_init`
  - `quiet_confirmation_not_in_review_record_refused`
  - `quiet_confirmation_drift_after_review_refused`
- **Record fields:** `quiet_confirmation_refused_minutes_bool`, `_minutes_string`, `_minutes_zero`, `_answer_blank`,
  `_question_missing`, `_schema_differs`, `_start_without_timezone`. No gate step is run in any of these.
- **Window:**
  - `quiet_window_too_short_no_init`
  - `quiet_window_expired_no_init`
  - `quiet_window_future_start_no_init`
  - `quiet_window_runs_out_before_open`: the window is needed + 1 minutes and the clock advances 61 s after init. The
    run is refused before open, and only init ran.
  - `quiet_window_runs_out_after_open_relocked_no_runner`: init, open, close with no execution started, record-result,
    NOT_RUN_NO_RETRY.

**Dry walk.** `dry_walk_executor_v12.py` (`e8d99e4e…`): A–H and R1–R7, PASS
(`BINDINGS_V11/DRY_WALK_EXECUTOR_V12_RESULT.json.txt`). Every action uses the real bound record. R7 runs a readback
alongside CL107 through the real v21 gate. In R7:

- the field is 5,745, equal to the bounds computed around the run;
- the text carries "至少4天" with the window;
- the gate opens, the readback passes and the reconcile releases with COMPLETE.

The live policy is unchanged (`8b336a51…`).

**Path lengths (absolute).** The longest are the same as in v11:

| Location | Characters |
|---|---|
| Test tree | 243 |
| Dry-walk tree | 244 |
| Production run record (`EXECUTION_V12`, same length as `EXECUTION_V11`) | 228 |

## Not changed

These are unchanged:

- the contract and the preregistration;
- every v20 chain file and the v21 wrappers (`4b3a8c66…`, `6c2bc679…`, `843cda4c…`);
- the plan bytes;
- the clock tool, the probe tool and the VPN recorder;
- the probe allow-list.

The executor still fills these fields as before, on the bases recorded in `DELEGATED_DEPLOY_DECISIONS_20261108_V1.md`
item 3, which reviews 7 and 10 accepted:

| Field | Basis |
|---|---|
| hold guarantee | the hold stays in effect |
| K mutex | live-policy precheck before each action |
| local awake | the executor is running |
| VPN | the evidence |
