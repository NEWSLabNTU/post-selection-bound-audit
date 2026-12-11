# CL799 prelaunch check

The only check run at this point is a local inspection of the frozen ledger's action inventory with synthetic slot IDs. Record the plan and `verify_cl799_preflight.py` hashes before invoking it. Bind the dispatch, receipt and source files by SHA-256, verify the CL131 bundle using its own digest function, and retain raw stdout, stderr and exit status. Read #3242 as a prior reference only.

| Property | Acceptance criterion and positive case | Single-field challenge | Stage in this delivery |
| --- | --- | --- | --- |
| P1. Complete qualified list | Fully enumerate r4 `valid_window` on the bound training roots without the completed-root shortcut. Dedupe by recording and anchor, exclude overlap, and compare each block's day, recording and window totals with #3242 parsed by code. | Remove one qualified window and require a count mismatch. | Reference totals only |
| P2. Frozen list membership | Look up the actual sample key of every X window in M_Y only and every Y window in M_X only, with the two list hashes taken from the bound A4 reader. | Change one Y window's block field to X and require a membership failure. | Pending |
| P3. Check T1 bitwise | Use the original CL131 cache builder on train inputs and require all T1 fields match the selected input H5 window byte for byte. | Change one S0 tensor value and require the T1 comparison to fail. | Pending |
| P4. Shared cache and complete actions | Require both arms to use the same cache, full window order, and the frozen CL131 action list for each window. Verify S0, one deletion per occupied non-target slot even at N≤14, and swaps in frozen slot/candidate order when L=max(N−14,0)>0. Invoke the original `ledger.actions_for` for synthetic N=0, 3, 14 and 15 with the supplement's corrected expectations. | Drop one deletion row from each eligible challenge window in a separate action block. The original `metrics.py` coverage check must reject the incomplete list. | Local boundary probe only |
| P5. Identities and self-checks | Use the A2 checkpoint identities and A3 repeated, permuted and reversed batch checks with batch 128, `highest`, deterministic algorithms, `:4096:8` and design line 252's tolerances. | Substitute the other arm's expected checkpoint digest for one arm. | Pending |
| P6. Before/after baseline | Run the existing A0 verification before and after production and require identical results. | Change one recorded digest in a separate baseline copy. | Pending |
| P7. Blind execution | Permit the registered training masks and whitelisted input history. Reject real dev assets and all target trajectory values and scoring accesses. Retain the operations log. | A synthetic request for the disallowed target field must be refused before opening it. | No real inputs in the local check |

A P4 mismatch stops the dispatch before any 241 or 243 commands. No actual window-list, cache or ledger is created by this check.
