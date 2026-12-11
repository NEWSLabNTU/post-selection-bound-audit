VERDICT: PASS

The v5.3 branch in `check_batch_approval` implements the amendment exactly and keeps every other check. I found no blocking defect in the code; the findings are in the test and in one unverified claim.

## What I checked and found correct

- **Constants.** `PREAPPROVAL_SHA` equals the pinned file's SHA, and `PREAPPROVAL_VERBATIM` matches the sentence in the file character for character.
- **Reply time.** 16:13Z is the earlier bound, so both upper limits (24 h, reply + 7 days) are conservative.
- **Timing rule.** `replied < asked <= now` and `asked − replied <= 24 h` match the amendment, with exactly 24 h allowed.
- **Token skip.** Only the two token conditions are skipped (the request carrying the token, the reply equalling it).
- **Unchanged checks.** Exact keys, `check_batch_spec`, first plans, body names, the five scopes, strict PASS, `REVIEWED_REQUEST_SHA256`, coverage, reviewer and batch validity all run for both schemas.
- **Schema separation.** A token-schema record carrying `preapproval` is refused by the exact-keys check.
- **Downstream.** The member view carries the sentence and `PREAPPROVAL_AT`, so the 7-day bounds in `batch_valid_until` and `validate_approval` count from the pre-approval.

## BLOCKING

None.

## NON-BLOCKING

1. **The 24 h refusal is not isolated.** `request_too_late` uses 2026-11-12T16:14Z, which is in the future whenever the positive case can pass. It is therefore refused by `asked <= now`, and the test would still pass with the 24 h clause deleted. The code is right; the test does not show it.
2. **`token_schema_without_reply` fails for another reason.** The record still carries `preapproval`, so it fails the exact-keys check, and `expect=""` asserts nothing about the cause.
3. **The fixture is wall-clock bound.** After 2026-11-12T16:13Z the positive case fails and the suite stays red.
4. **The downstream claim is not verified by the evidence shown.** The test builds the member with `with_batch`, so `prep.member` is not exercised with a pre-approval record. Nor are the executor, gate, runner, monitor and wrapper, whose code is not in this submission. If any of them compares the schema or re-derives the token, it refuses, which is safe but stops tonight's progress.
5. **The validator bounds time, not count.** The amendment says "the one batch of that night", but a second spec with its own review, finalized within 24 h, also passes. If that is intended, reword the sentence; no mechanism is needed.
6. **The request text may still tell the user to reply with the token.** `approval_body` still requires one `批准方式：` marker. If `batch_finalize` is used unchanged, the text after it asks for a token reply that never happened. Text after the marker is unchecked in this mode, so it can state that approval rests on the pinned pre-approval.

## Suggested patches and checks

All patches are in the test file, which is not in the code inventory, so no pinned SHA changes.

- **Items 1 and 3:** use a fixed clock.
  - Set `requested_at_utc` to `PREAPPROVAL_AT + 1 h`.
  - Call `check_rerun_approval(..., at=PREAPPROVAL_AT + 25 h)` in every case.
  - Set `request_too_late` to `PREAPPROVAL_AT + 24 h 1 min`, so only the 24 h clause fails.
  - Optionally add an accepted case at exactly 24 h.
- **Item 2:** also pop `preapproval`, and expect `"affirmative token"`.
- **Positive case:** also assert `view["replied_at_utc"] == c.PREAPPROVAL_AT`.
- **Item 4:** before the first real preparation, run the positive progression of `test_batch_calls_v1` once with a pre-approval record.