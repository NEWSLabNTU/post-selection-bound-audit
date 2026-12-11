# Fresh cross-family review request: V0R02B exact preserved-failure retry bundle

Please perform one fresh, read-only review. Do not execute code, connect to a server, open DB/map/array data, modify files, or infer execution authorization.

## Prior reviewed boundary

- Retry-tool review205: fresh Claude Opus 5.5 cross-family PASS, response SHA `518e8e4c3ba0e3d8b8ad73f420ec9fbee75071721ec7f0c19a819efaf2546277`.
- Exact v0r01 review212: fresh Claude Opus 5.5 cross-family PASS, response SHA `d54f35a9de05875667fddb170f563087b6f167c280f9820a229ddd7dc1403e63`.
- v0r01 subsequently completed and advanced the authoritative V0 ledger from revision266 to revision268. This request reviews only the rebuilt second retry candidate. It authorizes nothing.

## Naming and preservation

The old local `v0r02` preview remains preserved and stale because it pins revision266. Its directory is not overwritten or deleted. The rebuilt executable candidate uses the unique batch id `v0r02b`, pins revision268, and is the logical v0r02 successor.

## Review these exact local files

1. `V0R02B_RETRY_EXECUTION_REQUEST_V1.md`
2. `V0R02B_RUNTIME_POLICY_INIT_DRAFT_V1.json`
3. `USER_APPROVAL_CONTEXT_V1.md`
4. `LOCAL_PREPARATION_REPORT_V1.md`
5. `v0r02b_retry_authorization.json`
6. `v0r02b_spec.json`
7. `v0r02b_canonical_batch_spec.json`
8. `v0r02b_validation_spec.json`
9. `v0r02b_validation_result.json`
10. `SCALEOUT_BATCHES_20261031/v0r02b/control_upload.sh`
11. `SCALEOUT_BATCHES_20261031/v0r02b/control_upload_manifest.json`
12. `SCALEOUT_BATCHES_20261031/v0r02b/bundle/plan.json`
13. `SCALEOUT_BATCHES_20261031/v0r02b/bundle/upload_list.json`
14. the one parent's `worker_request.json`, `extraction_request.json`, and `control_policy.json`
15. retry sidecar `ledgers/V0/retry_approvals/v0r02b-2021.07.23.00.10.00_veh-47.json`
16. V0 ledger revision268 and the relevant parent row, including the preserved v0b05 failure record
17. gate v11, runner v7, driver v16, preparer v2, and validator v2 only as needed to verify exact bindings against reviews205/212; do not reopen unrelated prior findings.

## Questions

1. Is the exact bundle bound to the correct V0 `FAILED_PRESERVED` parent, its preserved v0b05 failure, the fixed retry decision, ledger revision268, and the reviewed retry tools?
2. Does the retry sidecar bind the new attempt `v0r02b-2021.07.23.00.10.00_veh-47`, extraction request, and control policy without weakening role, data, resource, no-retry, or no-cleanup gates?
3. Is using `v0r02b` necessary and correctly disclosed to preserve the stale `v0r02` preview without overwrite?
4. Do the request and init fail closed, preserve one-parent/one-attempt semantics, and require control-upload PASS before batch-extract?
5. Is timing internally consistent: start deadline 17:00, cutoff 16:55, policy expiry 17:45, clock valid until about 19:14, and next-mainline time midnight requiring fresh approval confirmation?
6. Does the local validation adequately establish a 234-character maximum evidence path, an empty CUDA token exactly once, revision268 latest-ledger binding, and no local execution authorization?

Return exactly:

```text
VERDICT: PASS or BLOCK
SCOPE_COMPLETE: yes or no
BLOCKING_COUNT: N
```

Then list blocking findings, non-blocking findings, evidence, and limits. State reviewer provider, exact model, family, fresh status, and that PASS is review only—not authorization for policy mutation, server access, upload, or retry execution.
