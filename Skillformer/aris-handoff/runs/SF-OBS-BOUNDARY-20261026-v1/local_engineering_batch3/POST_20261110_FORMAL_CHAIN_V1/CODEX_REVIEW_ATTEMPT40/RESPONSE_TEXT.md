VERDICT: PASS
REVIEWED_INPUT_SHA256: 8274486771a4f6c94bdc7d5a54f22102d4b90cd4f431417bb9bdf7ff6e856195

BLOCKING

None. Round-1 B1 and B2 are resolved at the design level. The revised design is suitable for implementation; this review does not approve implementation bytes or authorize a server action.

NON-BLOCKING

1. B1 closure: section 3.2 now takes segment from the pinned, validated prepare config and checks every request through common.e_row and make_e_plan_v1.segment_rows. It does not add a segment field to task_spec.json, so it preserves stage v20's exact SPEC_KEYS contract. Retaining real generated-spec tests for both U-length and E-det batches is appropriate.

2. B2 closure: copying supervisor v17 and remote v18 byte-identically into CHAIN_S2EC resolves the HERE-based bundle, chain-pin and payload-source lookups, as well as the acceptor imports. The asserted source/destination hashes and fresh-process test address the failure class, including accidental success from previously imported s2e modules. Verify the complete bundle name-to-hash map and the supervisor/remote payload bytes; the renamed local control modules naturally have different names and hashes.

3. The cap rule implements both directions of v6.3: every applicable 38,400-update row requires exactly 36,000 seconds and the confirmed-text hash; E-det retains at most 21,600 seconds and no v63 pin. The legacy 19,200-update case remains under the old maximum. Applying the rule inside prepare.build covers live generation and frozen regeneration, with common independently rechecking it. Preserve the existing positive-integer validation and request/authorization limits equality. The unchanged roster and plan validation must continue to reject unregistered update counts.

4. The timing conclusion is correctly narrowed to no additional fixed six-hour ceiling. The boundary, worker reserve, stage supervision deadline and authorization expiry remain effective limits. Thus 36,000 seconds is the hard run budget, including setup and finalization, rather than a guarantee of ten hours of training. No server-side code change is required for the proposed cap.

5. The Q2b two-batch procedure is acceptable. Keep split_check as an explicit operator verification in addition to per-batch chain validation. Implementation detail: make_e_plan_v1.segment_rows returns rows sorted by run ID, not D6 execution order. Construct and validate the intended D6 ordering before comparing the concatenated lists. The required disjoint coverage, intact head pairs, reference ordering, common lock/gates and joint-last checks must all remain. Generate the second batch from the then-current authoritative ledger, with its own continuation evidence; do not preauthorize continuation past a pending or stopped first-batch row.

6. W bounds and approval protections remain unchanged. At minimum W, the stated conservative envelopes are 600,960 seconds for 16 rows and 784,260 seconds for 21 rows, before outer margins and elapsed approval time. The first is only conditionally admissible within seven days; the second is not. The proposed tests correctly include local_hard, clock conversion, run-expiry margins and delayed launch. Each actual split still needs its own feasible window, expiry, launch deadline and per-action review.

7. The test obligations adequately address the revised design: consistent U=38,400 fixtures, joint identity evidence, negative cap cases in both validators, lifecycle regeneration, split failures, isolated imports/CLI/payload generation, bundle equality and frozen-file checks. Retain the original U=19,200 suites as separate regressions. These are obligations for the implementation review, not test results established by this design review.

8. The input SHA-256 and all seven source hashes in REQUEST_RECORD.json match the local files. Review was read-only apart from creating this response; no SSH, server, training, VPN or network action was executed.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
