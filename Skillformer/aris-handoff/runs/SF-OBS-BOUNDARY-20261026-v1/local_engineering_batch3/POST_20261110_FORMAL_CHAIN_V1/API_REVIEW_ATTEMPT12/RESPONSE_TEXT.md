VERDICT: PASS

## BLOCKING

None.

**Key question (§2): this is a legitimate correction of a drafting error, not a result-driven rule change.** It does not need to go back to the user before use, but it should be reported to them (NON-BLOCKING 2). My reasons:

- **The guard contradicted the decision it was attached to.** The user chose "同意，提前停掉": void and stop early. An attempt stopped early by one SIGKILL with no failure record lands in (四) by §二. With "四" in the forbidden set, the amendment voided nothing whenever the planned stop worked.
- **The guard was not the user's.** It came from round 11 non-blocking item 2, which asked for `REPORT_USER` on "a completed or pass class", for the case where the stop refuses and the run reaches H. Adding "四" went beyond that request and, by the correction record, beyond the amendment's own wording (通过或确定失败).
- **What was seen is not a training result.** The class and its reason (end outside [T, T + 600]) follow from the stop itself. N_c = 9,950 is where the throughput forecast put it: 5,750 at 08:37Z plus about 930 steps/h to 13:07Z, still below the rate needed to finish. No validation value enters the rule.
- **The corrected rule is stricter where it matters.** It now requires proof of shortfall (9,950 + 51 = 10,001 < 19,200) instead of a class label, and still refuses PASS and DEFINITE_FAIL. The class stays (四) and is recorded as such.
- **It matches the handoff as you paraphrase it.** The classification is unchanged, H was not reached, and (四) was not a class the amendment text forbade. The user's message (item 2) also lists the premise check followed by LIVE4, so it expects k = 2 if the premise holds.

This judgement rests on your paraphrase of the handoff sentence, which sits in the omitted Parts III–VI. NON-BLOCKING 1 is the check that closes it.

**What I verified as correct**

- **Void loop matches the amendment.**
  - PASS, DEFINITE_FAIL, or a missing, non-integer or negative N_c or bound each return `REPORT_USER`.
  - Round 11 item 5 is closed: the class lookup is inside the `try`, and a `None` outcome is refused.
- **Frozen v1 route.**
  - It is taken only when the readback's policy row pins the v1 chain digest.
  - The classifier bytes are checked before the run, and a non-zero exit or unreadable report fails closed.
  - Both `classify.classify` call sites are switched, and k = 2 readbacks will use the v2 classifier.
- **v5.6 delegation branch.**
  - The verbatim sentence in the code is present, character for character, in the pinned delegation file.
  - The branch requires the pinned file, the fixed time, the label after the marker, and delegation < request ≤ window end.
  - The v5.3 branch is untouched.
- **Window arithmetic.** 2026-11-12T20:00Z + 32 h = 2026-11-14T04:00Z (台北 11-14 12:00). "32小时" is a verbatim substring of the user's words.
- **Pins and diffs agree.** The amendment pin a42d…, the delegation pin d688… and the derive and stage diffs are consistent. The staged output shows the voided row and `NEXT_ATTEMPT(qraw1002, 2)`.
- **The general checklist items do not apply.** No training, loss, split or metric code changes here; k = 2 keeps the same seed, H, T and judging rules.

## NON-BLOCKING

1. **The delegation file says "逐字保存…全文" but omits Parts III–VI.** The sentence on voiding that bears on §2 is in the omitted part.
   - Quote that sentence verbatim in the review note before deploying.
   - If it names (四) or the code's class list rather than the amendment's, stop and report to the user.
   - The cheap moment to restore the omitted parts, or correct the header, is now, before the first LIVE4 record pins this file.
2. **Disclose the correction.** Put it in the next stage report to the user (not as a gate) and in the paper's disclosure list. Amendment §三 does not mention it. The disclosure should say:
   - the guard was corrected after the class was seen;
   - the uncorrected code gave STOP_3_4_3;
   - the best prefix moved from 2,880 to 6,720 before the stop.
3. **Amendment §二.1 says Claude stops the attempt; Codex did.** The tool and method are the same, and the review note records it, but the pinned text is inaccurate on this point.
4. **The v5.6 branch has no test in §5.** Before LIVE4, run `check_batch_approval` on a delegation record with these cases:
   - one valid record;
   - a wrong file SHA;
   - a missing label;
   - a request after 2026-11-14T04:00Z;
   - a request before the delegation.

   Two things to watch:
   - `replied_at_utc` is compared as a string, so the record must hold `2026-11-12T20:00:00+00:00`, not the `…Z` form the note and amendment use.
   - Check that no other file still tests for `BATCH_PREAPPROVAL_SCHEMA` alone.
5. **`subprocess.TimeoutExpired` is not caught.** It is not in the callers' except lists, so a 900 s timeout gives a traceback instead of `REPORT_USER`. That still fails closed.
6. **Code and text differ slightly on classes.** The code voids any class other than PASS or DEFINITE_FAIL that is provably short; the text names (四) and (一)–(三). They are the same only if the classifier emits just those six classes.
7. **Window record.**
   - `question_verbatim` holds a question that was not sent this time. The validator forces this, so keep WINDOW_NOTE with the record and cite it in the LIVE4 request.
   - The 20:00:00Z start is the "earlier bound" only if the message was sent at or after 20:00:00Z. Only the upper bound (20:02:09Z) was measured, so do not schedule anything into the last minutes of the window.
8. **Carried over from round 11 (item 3).** The gate's `voided()` trusts the terminal state and does not check the premise. LIVE4 must be built only from `amended_state`'s `NEXT_ATTEMPT`.

## Suggested checks

- **After deployment:** rerun `amended_state` from the deployed RERUN_V1_241 on the real ledger. It should again give the voided row and `NEXT_ATTEMPT(qraw1002, 2)`. This confirms that `FROZEN_V1` resolves from the deployed location and that `c.UPDATES` is 19,200.
- **Launch timing:** start + T + 600 s plus the readbacks must fit before 2026-11-14T04:00Z, so launch by about 2026-11-13T11:30Z. Otherwise the batch cutoff, not T, ends a slow run, and k = 2 has no void.
- **Evo paths:** `evo_roles` remaps only strings that continue past the store directory with "/". A bare store root would stay on the HDD. I cannot see the shape of `role_stores` here, so:
  - print `evo_roles(op["role_stores"])` and confirm no string still points under `WORK/a4_roles_…`;
  - on the first monitor pass of k = 2, confirm throughput is near the 243 rate (about 7,700 steps/h).