VERDICT: PASS

## BLOCKING

None. Judged from the supplied files only, the derived code implements v6.3 as designed. No defect was found in the cap rule, the name swaps or the copies.

What I checked and found correct:

- **Cap rule in prepare.** `cap_rule` runs in `build` right after `check_d6_order`, before the live/frozen branch, so both generation paths execute it.
  - All three branches match design 3.1: E-det at most 21,600 s with no pin; 38,400-update rows at exactly 36,000 s with the pin hashed to 092461d7…; other update counts at most 21,600 s with no pin.
  - Mixed update counts are refused, and the positive-int and request/authorization limits code is untouched.
- **Cap rule in common v26c.** Only the `seconds <= RUN_SECONDS_MAX` clause was removed from the per-run check. `v63_cap_rule` takes the segment and `v63` from the pinned config and cross-checks every request through `e_row`. It re-checks positive-int seconds and applies the same three branches. No spec field was added, which closes B1.
- **Nothing else changed.** The diffs for gate, runner, both acceptors, executor and bindings are import and name swaps only. The swap counts are asserted per token, and the absence of every other renamed token is asserted too.
- **Server bytes.** Supervisor v17 and remote v18 are SHA-asserted copies. The 56-file bundle map is equal to chain s2e's, and p2eiso loads both from CHAIN_S2EC in a fresh process, which closes B2.
- **Arithmetic.** All logged windows equal n × 36,660 + 14,400: 234,360, 381,000, 417,660, 600,960 and 784,260.
- **Generic checklist.** Items on loss, data split, metric and ground truth do not apply to this package. The only hyperparameters are 36,000, 38,400, 21,600 and the pin hash, and they are identical in prepare and common.

## NON-BLOCKING

Items 1–4 are best closed before the per-action request they affect. Items 2–6 are design test obligations that the self-check's section 3 table omits without declaring them in section 2.

1. **No test feeds a 36,000 s request to the server-side validators.** The claim "no server-side change needed" rests on the design's line trace alone.
   - life2e stops at local ledger steps; the remote-side cases of life2b (r1 boot payloads, r2 through c7) have no 2e counterpart.
   - The trace names boundary v17, run v17 and stage v20, but not entry v3 (`formal_eng_coverage_run_v3`).
   - A missed ceiling would surface only after launches are registered in the ledger, costing an approval and attempt histories.
   - Check: on 241 (CPU), run the life2b r2-style path once with a generated Q1 request and policy at 36,000 s, before the first launch request.

2. **W5 does not isolate the 7-day bound, and the 16-row "conditionally admissible" case is never shown admitted.**
   - Every W5 case sets the run-authorization expiry to 167 h (601,200 s). The 21-row and 16-row plans need 785,166 s and 601,866 s, so they are refused because the expiry does not cover the window; that refusal would occur with no 7-day rule at all.
   - The 16-row admissible window (about 45 minutes) is computed in the self-check, not demonstrated. Design test 5 asked for "admissible only with a short W and an immediate launch, refused when delayed".
   - The 21-row conclusion still holds by arithmetic (784,260 > 604,800) and unchanged approval code. The halves at 10 and 11 rows are genuinely admitted.
   - Patch: 21 rows with `expires_hours=219`, expect refusal; 16 rows with `expires_hours=167.6`, expect ADMITTED; the same 16-row case with the reply 2 days old, expect refusal.
   - The operator consequence (two batches of 10 and 11) is unaffected.

3. **Two `split_check` checks are never exercised, and one design test case is missing.**
   - Design test 4 requires a refusal for "a reference to a later batch". No such case exists in life2e.
   - The reference check reads `r.get("reference_run_id")`. Nothing here shows that plan rows carry that key, so a wrong name would make the check silently vacuous.
   - The joint-last refusal is caught by the coverage check, as the self-check says. The split `[main + joint[:1], joint[1:]]` passes coverage and pairing and would exercise the dedicated check.
   - Patch: assert that at least one row in the plan has the reference field; add a refusal case on a copied plan with one reference pointed forward; add the joint split above.

4. **`split_check` omits the lock/gates comparison.** Design 3.4 and carry-forward item 4 list "both batches pin the same registered lock and gates record" among its checks. The helper takes only (plan, segment, batches), and the equality is asserted in the life2e test body. An operator running `split_check` on real batches gets no such check. Either add the two payload comparisons to the helper or write the step into the operator procedure.

5. **The Q1c lifecycle is missing.** Design test 3 lists Q1, Q1c and E-det. life2e generates Q1 and E-det through prepare; Q1c is only settled through the fixture in test 4. It takes the same STAGE1 path as Q1, so the risk is low. One generated and admitted Q1c batch at 36,000 s would close it.

6. **Test 8 is narrower than designed.**
   - The design asked for the bindings CLI and the runner's launch/readback payload generation to run in the fresh process. Implemented: usage printouts and a SOURCES hash comparison. The walk and life2e cover real generation in aggregate.
   - The `sources` comparison filters by two key names with no length assertion. If the SOURCES keys are spelled differently, both dicts are empty and the test passes vacuously. Add `assertEqual(len(s2ec["sources"]), 2)`. The byte equality itself is independently shown by the `sup`/`rem` SHAs and `sup_dir`.

7. **The prepare CLI block is new and untested.** The `__main__` block adds P2B to the path and calls `s2_paths_v1.setup()`. This is not in design 3.1, and no test runs it; the tests only import `s2_paths_v1` and never call `setup()`. Add `prepare_step2_v2c.py` to the p2eiso usage loop. The usage text still names `prepare_step2_v2.py` because the docstring is kept verbatim (cosmetic).

8. **Frozen chain s2e can still generate U-length batches at up to 21,600 s.** It writes to the same entry namespace and ledger. The "exactly 36,000 s" rule holds only if batch E uses s2ec. A sentence in each launch request naming chain s2ec is enough; no mechanism is needed.

9. **Launch request text could not be checked.** Amendment item 3 requires each launch request to state the window, expiry and launch deadline. Bindings is a name swap only, so `LAUNCH_REQUEST.md` says whatever s2e's did. Confirm on the first generated request that it shows these and the 36,000 s per-run limit.

10. **Some self-check claims are not evidenced in the supplied files.**
    - The frozen-list verification (P2A 13 through P1 38) does not appear in either server log.
    - The re-derivation identity of the 11 files is asserted, not shown.
    - The 2b suites ran only in t241p2e1. That is acceptable if the derived bytes were unchanged between runs, as stated.
    - W5's approval is assembled by the walk "as executor v16c assembles it", which is a re-implementation rather than the executor's own code path.

11. **The second Q2b batch is tested only as generated before batch A runs.** The gates equality shown is for an unchanged ledger. Generating batch B from the ledger after A's rows settle is first exercised in real use, so its per-action review should look at that.

REVIEWER_MODEL: claude-fable-5-2 (identity as stated by the requester; same-family provisional review)