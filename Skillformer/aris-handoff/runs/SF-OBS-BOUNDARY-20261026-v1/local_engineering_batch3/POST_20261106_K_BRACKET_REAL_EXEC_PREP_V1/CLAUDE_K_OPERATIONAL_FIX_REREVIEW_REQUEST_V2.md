# Fresh cross-family limited rereview — K operational fix v2

Return `PASS` or `BLOCK`, `SCOPE_COMPLETE=yes/no`, and a blocking count.  This
is a narrow rereview of the operational fix following the prior finalized
package PASS.  Do not reopen unchanged scientific K rules unless the new bytes
actually alter them.

Check these obligations from the supplied files:

1. `spec.json`, `dependency_lock.json`, `upload_plan.json` and `read_plan.json`
   in `FINALIZED_REAL_BUNDLE_V2` are byte-identical to the hashes reviewed in
   the prior PASS.  The fix must not change roles, requests, tools, thresholds,
   K rules, authorization, remote root or freeze behavior.
2. Both v2 approval templates contain every field read by
   `k_select_common_v3.validate_approval` and by the fixed-SHA
   `generic_coexistence_evidence_v1.validate_approval_fields`.  They must stay
   visibly non-executable placeholders until a later exact user approval.
3. The local test really feeds instantiated upload and read approvals into the
   real validator and demonstrates the three stated rejection paths.
4. The cap report reconstructs the exact runner v3 upload package and complete
   stdin payload, uses the exact remote module, and checks both relevant 2 MiB
   caps with positive margin.  Verify its values against the code and test.
5. The provenance record accurately maps the two labels to the quoted Plan B
   decision while leaving the executable request and exact authorization
   unchanged.  It must not claim that K is frozen.
6. The request and report must remain honest: no server/policy/array/K/A4/GPU/
   training action occurred, and later upload/read still require separate user
   approvals.  A successful result still requires an explicit K-freeze decision.

A `PASS` only closes this limited operational-fix review.  It does not authorize
server access, upload, array read, policy initialization, K freeze, A4, GPU use
or training.

Output must begin exactly:

`VERDICT: PASS` or `VERDICT: BLOCK`

`SCOPE_COMPLETE: yes` or `SCOPE_COMPLETE: no`

`BLOCKING_COUNT: <nonnegative integer>`

Then use sections `Scope Read`, `Blocking Findings`, `Non-Blocking Findings`,
`Evidence`, and `Limits`.

