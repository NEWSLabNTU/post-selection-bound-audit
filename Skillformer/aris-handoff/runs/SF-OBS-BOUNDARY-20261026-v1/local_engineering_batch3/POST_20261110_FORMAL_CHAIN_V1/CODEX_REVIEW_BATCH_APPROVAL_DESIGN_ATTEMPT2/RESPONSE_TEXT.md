Model: Codex / GPT-6 (OpenAI) · Reasoning effort: high
Known cross-family review of Claude Opus 5.5 / Anthropic; ongoing, non-fresh session.
REVIEWED_REQUEST_SHA256: abc02d182bf587e7131fb232208de622a695280c53df5d4eb3977730acb8eded
The design, previous response and referenced context SHAs match. This was a read-only design review: no reviewed programs or tests were executed, no server was contacted, and no files were changed. The disclosed implementation is not approved by this review.
Round-1 items 1, 2, 3 and 5 are addressed at the design level. Item 4’s window and coexistence binding is improved, but two blocking issues remain in the validity mechanism.
BLOCKING

1. The approved specification depends on a reply timestamp that does not exist when its SHA is reviewed and approved.
Location: [§3.2, line 72 (line 72)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V2.md:72), together with §3.3, lines 81–83, and §3.6, line 115.
`valid_until_utc` is an exact field of the SHA-pinned specification, but is filled when the approval record is made using:
`min(window_end, replied_at + 7 days)`
The review and the user’s body-bound approval must already identify that specification’s SHA. When the seven-day term determines the result, its value cannot be known before the actual reply. Filling it afterward changes the reviewed and approved SHA; predicting the reply timestamp would not be an authentic timestamp.
Fix: keep the specification immutable before review. Put the validity rule in it, and derive the effective deadline from the pinned window and the actual approval record at validation time. A derived deadline may be recorded in an audit, but must not require modifying the approved specification. Alternatively, approve a fixed absolute deadline in advance and apply `reply + 7 days` as an additional upper bound.
Test a delayed reply with a window longer than seven days, proving that the specification, review association and approval token remain unchanged.
2. Batch validity is checked too late to protect the preparatory probe and clock SSH calls.
Location: [§3.6, lines 115–121 (line 115)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V2.md:115), and §3.7, line 125.
The amendment requires separate approval for actions outside batch validity, but the named enforcement points cover executor preparation, gate init/open and monitor authorization. The unchanged workflow obtains its remote probe and clock measurement before executor preparation.
Consequently, an expired batch can still produce those SSH calls before the executor rejects the upload, launch or readback. The same gap occurs when validity expires between preparatory calls.
This is not merely hypothetical sequencing: the preserved executor consumes already-produced probe and clock records. The [241 clock entry (line 50)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/clock241_v1.py:50) accepts a label and performs the measurement without receiving a batch approval. Pinning that tool’s bytes does not establish authorization for a particular invocation.
Fix: explicitly place a shared batch authorization check before each remote call, including the preparatory probe and clock measurement. This can be a reviewed wrapper; the underlying measurement implementation need not change. Bind the batch/member, permitted call, current validity, window and required code pins. Retain revalidation immediately before the action runner’s SSH and monitor SSH.
Add sequence tests demonstrating:
   * an already-expired batch produces zero SSH calls, including preparatory calls;
   * expiry between probe and clock prevents the clock call;
   * expiry between preparation and runner invocation prevents the action;
   * permitted calls remain single-use and their evidence remains bound to the intended invocation.

NON-BLOCKING implementation requirements

* The revised roster correctly distinguishes individually pending runs from eligible future work. Preserve the exclusion reasons and conditional Q handling.
* The complete code-closure requirement should become an exact, validated inventory, including transitive dependencies outside the profile directory where applicable.
* Rebuilding plans must reconstruct their fixed payload fields independently. Calling the existing generic `plan(...)` wrapper with unchecked fields copied from the submitted plan would not implement §3.5.
* Extend the positive later-member walk through gate open and runner to injected SSH Popen. Reaching preparation/init alone does not test all boundaries that must accept mechanically derived plans under the unchanged batch approval.
* Keep the synthetic PASS classification explicitly disclosed, and preserve the required real mixed-site verification before first preparation.

The revised approval granularity can preserve the scientific rules. Resolve the two validity issues before treating the design as ready for implementation acceptance.
VERDICT: BLOCK
