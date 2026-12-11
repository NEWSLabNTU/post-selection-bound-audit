# Fresh cross-family review request: compact final read2 catalog V4

Review only the supplied local files. Do not connect to a server, open numeric arrays, inspect DBs/maps/exclusion contents, modify policy, or run upload/read.

## Why this package is compact

The preceding API attempt was rejected before inference because the full prompt tokenized to 1,283,791 tokens, above Anthropic's 1,000,000-token limit. This package therefore omits four very large original JSON files from the prompt:

- frozen scope: SHA `4ac7aea344a386de37d7df8e1b1a51c960b79b4944f94e7daa271e54d58dffe2`;
- worker spec: SHA `d81c97e311d600d194ac31627a0c621e7168c6e177d43ac92a0f6e9ec2007620`;
- upload plan: SHA `aa317124077f87ca9d4ac9d1277ba557ee0783170e8b067ea50dd945c7729ecb`;
- read plan: SHA `1e5830debb4c22eeecaaf8de37d3851b2ffa362ea3d8df0923808ae99e3f5082`.

Instead, the package supplies `build_compact_package_certificate_v1.py` and its deterministic output `COMPACT_PACKAGE_CERTIFICATE_V1.json`. The script pins every omitted file by exact SHA, reads the full bytes locally, and fail-closes unless the frozen scope, final ledgers, catalog, receipt certificate, worker spec, upload plan and read plan agree on all scope and binding checks described in the output. The reviewer is **not** being asked to claim direct inspection of the four omitted JSON bodies. Decide whether the supplied generator, fixed hashes, compact certificate, included final ledgers/catalog/receipt certificate, negative tests and unchanged reviewed toolchain are sufficient engineering evidence. BLOCK if they are not.

The 352 original receipt bodies (4,524,733 bytes) also remain omitted. The included receipt-certificate generator and certificate pin and validate them locally. Do not claim direct inspection of those original bodies.

## Question

Does the final catalog and exact candidate bundle, as represented by the included originals and deterministic compact certificates, correctly close the three formerly missing engineering receipts without silently authorizing read2 or changing the frozen K rules?

## Required checks

1. Recompute every supplied file SHA and review both certificate generators for fail-closed behavior and adequate binding to their fixed original hashes.
2. Confirm the supplied final ledgers contain exactly D0=174, V0=133 and A=45 accepted parents, no active attempts, no B and no duplicates; confirm the catalog contains the same 352 identities and terminal receipt pins.
3. Confirm the three former gaps are genuinely covered while prior failed attempts remain historical rather than overwritten.
4. Confirm the compact certificate adequately establishes that the omitted frozen scope, worker spec and plans have the exact 352-parent scope, that D1 is restricted to D0/V0, count action covers all 352, A snapshot covers all 45 A parents, and all 352 receipt uploads bind the catalog.
5. Confirm the unchanged reviewed `prepare_read2_bundle_v1.py` accepts this catalog schema and the candidate preserves the unchanged 2 MiB wire cap; payload upper bound is 1,623,434 bytes, with no split or relaxation.
6. Confirm fail-closed status: `execution_authorized=false`, `NOT_AUTHORIZED.json` exists, no policy entry is initialized, and 1,800 seconds remains only an unapproved budget proposal.
7. Review negative tests for unfinished state, bad receipt SHA and bad ledger SHA. Report any missing negative case that blocks this exact production input.
8. Confirm the first seven-digit timestamp candidate was preserved as refused history and ATTEMPT2 uses a six-digit timestamp accepted by the unchanged parser.
9. Confirm no contract, preregistration, K rule, statistics method, data role, or A/B access boundary changed.

## Verdict format

- `VERDICT: PASS` or `VERDICT: BLOCK`
- `SCOPE_COMPLETE: yes/no`
- `BLOCKING_COUNT: <integer>`
- Blocking issues with exact file/line or artifact evidence
- Non-blocking issues separately
- Reviewer identity, provider/model family, and whether the session is fresh

A PASS is only an engineering review. It does not authorize server activity, read2, policy writes, K freeze, A4, GPU, training, or reuse of this review for a changed package.
