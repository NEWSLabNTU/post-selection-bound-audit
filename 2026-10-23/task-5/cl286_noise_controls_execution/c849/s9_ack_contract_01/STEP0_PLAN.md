# S9 local evidence prerequisite

Run `step0.py` once using the local Python 3.9 interpreter with `-B`. Frozen checker SHA-256 `eafbdfbcbf5ff31092b12236765b58e5fd76f92dbbbac44861e90912c2cc1c62`. The script writes `records/STEP0.json` exclusively. Capture the actual Python return code separately. The expected return is zero and every row must match.

| Property | Source and positive expectation | One-field change that would reject |
|---|---|---|
| Routing | Exact user dispatch, exact adjacent PASS receipt, nine numbered source claims, N01 | A changed receipt digest |
| Preservation | Full recursive inventory inside four specifically named old roots; old S7 and F4a match their S8 before inventories. Individually rehash 41 candidate pins from the S8 closeout. Save S8 and F4aS8 inventories as the before-state for S9 closeout. | One changed pinned member |
| Original baseline | Original two-entry baseline, initial-copy SHA/count, native.before and controller access_start match | A substituted appended log as baseline |
| Saved log | Authenticated generation log starts with original baseline and adds entries 3 and 4; its digest matches A2 and native.after | A one-byte difference in the generation log |
| Prepared state and launch | Old and new local F4a copies have the same observed prepared transport, candidate source pins and case/revision. Original launch, final status and independent witness agree on the request, first generation and terminal identity. | A different saved launch nonce |
| First-failure context | Saved evidence reports capacity_refused and two spawns; native.after retains the prior KeyError and closeout has false overall acceptance. | A replaced terminal disposition |

These are prerequisites for the separate full predicate/control acceptance. The existing SSH evidence is read from local files. No connection is part of this check.
