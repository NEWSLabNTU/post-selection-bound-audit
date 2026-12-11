VERDICT: PASS
REVIEWED_REQUEST_SHA256: d9ed64435b004439a34acb2121f5f4e1f410e6b5b11e76361f21206e0a8f6cde

## BLOCKING

None.

The four changes since round 12 are correct, and the spec agrees with its plans. This pass does not re-judge the v5.5 void itself; that still rests on a sentence I have not seen (NON-BLOCKING 1).

**What I verified as correct**

- **`voided()` pin check.**
  - The pin is now checked only when a void would apply, and a missing or changed text raises, so no void is granted without the pinned text.
  - `a4_action_common_v24.py` is not in `bundle_files`, so the server never needs the document.
- **Timeout.** `TimeoutExpired` now becomes `ValueError`, which is in the void loop's except list, so it gives `REPORT_USER`. This closes round 12 item 5.
- **Pins.** `2f28cafd…` and `4a734441…` in the diff match the note.
- **Request record.** Its SHAs for the spec (`d035…`), launch (`a2da…`) and readback 1 (`7dfe…`) equal the files' SHAs, and the draft request quotes the same four plan SHAs.
- **Spec against plans.**
  - `chain_sha256` is identical in the spec, the launch plan and readback 1.
  - All 44 bundle hashes in the spec equal the launch plan's.
  - Launch and readback limits equal the spec's.
  - Readback 1 targets `a4_dr_qraw1002_k2` and plan `a2da…`.
- **k = 2 cannot be voided.** The entry `a4_dr_qraw1002_k2` is not in `VOIDED_ENTRIES`.
- **Evo.** Both role-store roots in the launch plan are under `/mnt/evo`.
- **Arithmetic.**
  - The window is 2026-11-12T20:00Z + 32 h = 2026-11-14T04:00Z.
  - Authorization expiry at 03:27Z is the window end minus 33 min, which leaves room for one readback (1,860 s).
  - The launch limit is 72,660 s = 57,600 + 14,400 + 660.
  - 04:00Z minus 72,660 s is 07:49Z.
  - 5 items plus 7 excluded runs make 12.
- **Tests.** The log shows `ALL_PASSED` with 6, 24, 5 and 5 tests, as the note says.
- **General checklist.** It does not apply: the delta has no training, loss, split or metric code.

**Not in this request, so not checked**

- The delegation file (`4a73…`) and the v5.5 text (`2f28…`).
- Readbacks 2 and 3 (SHAs only).
- The k = 2 `task_spec`, policy and request files, which hold the seed, H and T.
- The body of `check_batch_approval`.
- The window confirmation record.

## NON-BLOCKING

1. **Round 12 item 1 is only half closed.** The delegation file is restored, but the note still does not quote the handoff sentence on voiding.
   - Quote it in the note before finalizing the approval.
   - If it names (四), or a class list other than the amendment's, do not finalize; report to the user.
2. **The draft request needs three additions before it is finalized.**
   - The label 用户委托代理批准 after the marker is missing from the draft.
   - WINDOW_NOTE is not cited (round 12 item 7).
   - The title says 首次额外尝试 but item 1 is k = 2; add one sentence that k = 1 was voided under v5.5.
3. **07:49Z is the gate bound, not the safe bound.** This assumes authorization expiry also bounds the run, as the `auth_remainder` admission check suggests.
   - A run needs T + 600 s before 03:27Z, so it must be admitted by about 11:17Z.
   - A launch that waits the full W must therefore start by about 07:17Z.
   - Between 07:17Z and 07:49Z, launch only if the probe shows the GPU free. A run cut short by the authorization uses up its attempt.
4. **The diff base is older than the note says.** It predates the code round 12 reviewed: the base still has the "四" guard and no `classify_attempt`. The diff is a superset, so nothing is hidden, but correct the note's description.
5. **The v5.6 cases run after this reply.**
   - If any of the five gives an unexpected result, do not finalize.
   - The record must hold `2026-11-12T20:00:00+00:00`, not the `…Z` form.
   - The `reviewer` field must name the model that actually returned this reply.
6. **Test log.**
   - The class labels are garbled (`һ`, `��`), which looks like an encoding mismatch in the saved log. The assertions passed, but the class values cannot be read from it.
   - `sup15_241` reports "subprocess 1633729 is still running". Confirm it has exited before the first probe, because it is a same-account process.
7. **The RERUN_V1_241F route has no unit test.** The only evidence is the deployed `amended_state` output on the live ledger. That is enough for this batch, because every `amended_state` call exercises the route.
8. **Local-only tests.** The `site241` bundle and rebase checks and the `siteiso_241` namespace check are local-only. The note does not say they were rerun on the deployed bytes; say so or run them.
9. **Disclosure.** The pinned v5.5 text has changed since the user agreed to it. Add this to the stage report alongside round 12 item 2.

## Suggested checks

- **Throughput on the first monitor pass of k = 2.** It should be near 7,700 steps/h. If it is near 930, stop and report: the task root, bundle and codec roots are still on `/home`.
- **Before each later item.** Rerun `amended_state` on the live ledger and launch only the item it names (round 12 item 8).