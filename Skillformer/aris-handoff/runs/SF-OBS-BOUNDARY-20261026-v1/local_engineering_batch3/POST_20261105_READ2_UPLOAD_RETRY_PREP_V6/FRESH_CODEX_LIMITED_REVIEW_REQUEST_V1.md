# Fresh same-family provisional limited review request

Review the exact retry2 read2-upload preparation only. Do not connect to a server or modify policy.

Read:

- `READ2_UPLOAD_RETRY_EXECUTION_REQUEST_V1.md`
- `verify_retry_bundle_v1.py`
- `RETRY_BUNDLE_VERIFICATION_V1.json`
- `READ2_FULL_BUNDLE_RETRY2/{upload_plan.json,read_plan.json,worker_spec.json,PAYLOAD_BOUNDS.json,NOT_AUTHORIZED.json}`
- the old plans/spec in `POST_20261105_READ2_CATALOG_FINAL_V3/READ2_FULL_BUNDLE_CANDIDATE_V3_ATTEMPT2/`
- the failed first-attempt `SUMMARY.json`, engineering report, and final real policy entry.

Check:

1. The old failed entry/root are preserved and never reused or cleaned.
2. Retry2 changes only action identities, a fresh remote root, and derived pins/receipt remote paths; catalog, parent scope, code, limits, and access boundaries are unchanged.
3. Both new entries are absent from real policy and the request remains fail-closed/not authorized.
4. Only upload is requested; read remains separately locked.
5. The exact runner command binds the new upload plan SHA.
6. There is no path to server/data/GPU activity from this local preparation itself.

Return `VERDICT: PASS` or `VERDICT: BLOCK`, `SCOPE_COMPLETE: yes/no`, blocking and non-blocking findings, and reviewer identity/family/freshness. Mark this review same-family provisional; it does not replace the existing fresh Opus cross-family review of the underlying catalog/tool chain and does not authorize execution.
