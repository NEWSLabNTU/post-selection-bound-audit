# Claude cross-model review request: V0 explicit retry tools

Please review the versioned retry tool chain listed in `LOCAL_PREPARATION_REPORT_V1.md`.

Focus on blocking issues only:

1. Does driver v15 preserve the real ledger history and permit exactly one V0 `FAILED_PRESERVED -> RUNNING` transition only with the canonical SHA-pinned approval?
2. Can a missing, stale, mismatched, symlinked or out-of-root approval bypass the check?
3. Does preparer v1 ever silently recast the real ledger state to `NOT_STARTED`, or weaken ordinary planning?
4. Do request/policy/previous-attempt/new-attempt bindings prevent replay?
5. Does runner v6 actually select driver v15 and fail closed on SHA mismatch?
6. Is the local validation sufficient? In particular, decide whether the disclosed absence of a full gate→runner→replaced-SSH-Popen boundary test is blocking.

Do not authorize a server action. Report reviewer identity, model family and whether the session is fresh. Verdict: PASS or BLOCK with concrete blocking items.
