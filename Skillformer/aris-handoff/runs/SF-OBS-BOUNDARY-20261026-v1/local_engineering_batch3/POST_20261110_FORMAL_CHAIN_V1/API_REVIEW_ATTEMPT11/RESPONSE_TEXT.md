VERDICT: PASS

## BLOCKING

None. The four things you asked me to check all hold in the code shown. Three of them rest partly on code that is not in the excerpt; those are listed under NON-BLOCKING with the check that closes each.

**What I verified as correct**

- **The amendment is limited to one attempt.** `VOIDED_ENTRIES` is the single literal `a4_dr_qraw1002`, and `voided()` is true only for that entry in a terminal state.
  - The k=2 entry `a4_dr_qraw1002_k2` can never be voided, so a k=2 that ends in a contact state blocks k=3 through the unchanged "this run already had its extra attempt" rule.
  - No other run's entry can match.
- **k=2 cannot be admitted before k=1 is terminal.** While k=1 is in a non-terminal contact state, `voided()` is false, k=1 stays in `others`, and init is refused.
- **The stop tool cannot signal anything else.**
  - `FUNCS + MAIN` contains exactly one signal call: `pidfd_send_signal(fd, SIGKILL)`. It runs after the pidfd is bound and after a second `identity()` read.
  - The start-time requirement (`STOP_ABORTED_NO_START` without an int start) plus the pidfd closes PID reuse.
  - The `/proc/<pid>/stat` indices are right: ppid, pgid, sid at `rest[1..3]`, starttime at `rest[19]`.
  - Syscall numbers 434 and 424 are correct for x86_64.
  - `TARGET`'s argv prefix and the four tail keys match, in order, what `schedule()` passes to `Popen`.
  - The only `killpg` calls are in `SELFTEST`, on the two dummy groups it created itself.
  - The tool SHA in the selftest RECORD (782ff0…) equals the reviewed file.
- **The stage records a clean terminal state with no re-admission.**
  - `leader_exited` becomes true, and `end_groups(…, 0.0)` sends SIGTERM then SIGKILL to the group and returns -9.
  - -9 is not in (3, 5), so the status is `CHILD_FAILED`.
  - `pending` was set False at admission, so the loop breaks and `batch_result.json` is written.
  - `wait_state` reads the right path and key (`batch/batch_state.json`, `runs["qraw1002"]`).
- **The amended_state void path fails closed.** A wrong releasing readback, a broken chain, a classifier exception or an outcome mismatch each return `REPORT_USER`. The voided attempt is recorded in `row["voided"]` with the amendment SHA.
- **The derive script is consistent.** `amended_state_v1.py` is correctly removed from `COPIES` now that it is produced by a swap, and both diffs agree.

## NON-BLOCKING

1. **Amendment wording: "不可能 / 必然" is stronger than the numbers.**
   - From step 5750 at 08:37Z to the cited deadline 21:12:47Z, finishing needs about 1,070 steps/h; observed was 810–900.
   - Had the contention cleared (7,700 steps/h on 243), the remainder would have taken under 2 hours.
   - The binding limit is also start + T, not the supervisor deadline the text cites. If that falls earlier, the required rate is higher.
   - The conclusion holds at the observed rate, but it is a forecast. Since prefix validation values were visible, I would write "at the observed rate it would not finish" and let the user's decision carry the void.
2. **The void applies whatever class k=1 ends in.**
   - This is fine for the planned SIGKILL (`CHILD_FAILED`).
   - If the stop tool refuses and the run somehow reaches H, the amendment's premise would be false, yet the code would still void it.
   - One line in the void loop returning `REPORT_USER` when the voided attempt's class is a completed or pass class would keep code and amendment aligned.
3. **The hard gate trusts the state alone.**
   - `check_reservation` does not itself re-verify the readback; that happens only in `amended_state`.
   - This is acceptable if both `TERMINAL_BATCH` and `TERMINAL_CERTIFIED_NO_RUN_EVIDENCE` are reachable only through an accepted readback, and if LIVE4 is built only from `NEXT_ATTEMPT`.
   - I cannot see `reservations()` or the ledger table, so please confirm, especially for the second state. The `voided()` docstring claims "released by a readback".
4. **v2 re-verifying a v1 readback may fail.**
   - The derive header says v2 code refuses plans made under v1.
   - `amended_state` v2 calls `classify.classify` on k=1's LIVE3 readback, which was made under v1.
   - If the chain pin bites, the result is `REPORT_USER` and nothing launches. That is safe, but it is the most likely place for step 5 to stall.
5. **Small gaps in the void loop.**
   - `v_report["runs"][run]["class"]` sits outside the `try`, so a `KeyError` crashes instead of returning `REPORT_USER`.
   - The outcome comparison passes when both sides are `None`.
6. **Unseen code downstream of the void.**
   - Two lines of `check_reservation` between the hunks (new lines 498–499) are not shown.
   - The existing `if contact:` branch and the `NEXT_ATTEMPT` computation in `amended_state` are also not shown; they must work when the only remaining contact is k=2.
7. **Import-time pin in common.** `sha(VOID_AMENDMENT)` is called with a `Path`. Confirm that common's `sha` accepts a path, and that common is not imported anywhere the `B3` path is absent.
8. **Selftest coverage.**
   - `refuse_pgid` also fails on argv and parent, so the pgid check is not isolated.
   - The argv-prefix, sid and parent-content checks have no isolated refusal case.
   - `MAIN` and `wait_state` are not exercised.
   - The logic is short and reads correctly; the real `check` run covers the positive case.
9. **Cosmetic.**
   - The docstring says "up to 120 s"; the code waits 25 × 5 = 125 s.
   - The selftest leaves the `base` directory behind.
   - There is no blank line before `UPDATES =` in the staged common.

## Suggested checks

- **Before the stop:** run `check` and confirm all nine identity fields are true in `DETAIL`. This is the first time the real argv, parent and leader strings are matched.
- **In the logic check after staging,** include these four cases:
  - init of qraw1002 k=2 with k=1 non-terminal is refused;
  - init with k=1 `TERMINAL_BATCH` is allowed;
  - init of k=2 for a different run with a terminal contact k=1 is refused;
  - init of qraw1002 k=3 after a k=2 contact is refused.
- **Step 5:** run the staged `amended_state` against the real policy right after readback1. Confirm it prints `row["voided"]` and `NEXT_ATTEMPT(qraw1002, 2)` before any deploy. This also settles items 4, 6 and 7.