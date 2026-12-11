# Fresh cross-family review request: final read2 catalog and exact candidate bundle

Review only the local artifacts listed in `REVIEW_MANIFEST_V3.json`. Do not connect to a server, open numeric arrays, inspect DBs/maps/exclusion contents, modify policy, or run upload/read.

## Question

Does the V3 final catalog and exact candidate bundle correctly close the three formerly missing engineering receipts without silently authorizing read2 or changing the frozen K rules?

## Required checks

1. Recompute every listed SHA and confirm the frozen scope is exactly D0=174, V0=133, A=45, no B, no duplicates.
2. Review the generator and the supplied derived receipt certificate, and confirm they require every catalog row to come from an `ENGINEERING_ACCEPTED` terminal receipt whose contract/role/parent/SHA match and whose receipt did not read numeric arrays. The 352 original receipt bodies (4,524,733 bytes total) are deliberately not copied into the API prompt. Do not claim direct inspection of those original bodies; decide whether the code, fixed ledger pins, generated catalog, certificate and negative tests are sufficient engineering evidence for this scope, and BLOCK if they are not.
3. Confirm the three former gaps are now genuinely covered by D0 revision348 and V0 revision270, while prior failed attempts remain historical rather than overwritten.
4. Confirm the catalog schema is accepted by the unchanged reviewed `prepare_read2_bundle_v1.py`, the A snapshot enumerates all 45 accepted A parents, and the resulting worker scope is all 352 parents.
5. Confirm payload upper bound 1,623,434 B is below the unchanged 2 MiB limit, with no split/cap relaxation.
6. Confirm the output remains fail-closed: status says `execution_authorized=false`, `NOT_AUTHORIZED.json` exists, no policy entry is initialized, and 1,800 seconds is only an unapproved budget proposal.
7. Review negative tests for unfinished state, bad receipt SHA and bad ledger SHA. Report any missing negative case that is blocking for this exact production input.
8. Confirm the prior seven-digit timestamp refusal was correctly fixed by a new six-digit source and new ATTEMPT2 outputs without overwriting history.
9. Confirm no contract, preregistration, K rule, statistics method, data role, or A/B access boundary changed.

## Verdict format

- `VERDICT: PASS` or `VERDICT: BLOCK`
- `SCOPE_COMPLETE: yes/no`
- Blocking issues with exact file/line or artifact evidence
- Non-blocking issues separately
- Reviewer identity, provider/model family, and whether the session is fresh

A PASS is only an engineering review. It does not authorize paid review reuse, server activity, read2, policy writes, K freeze, A4, GPU, or training.
