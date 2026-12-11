VERDICT: BLOCK
REVIEWED_INPUT_SHA256: c58aa16b75254df6685d1ba987811455e4807acb0d01f1b69dab2067737f28c4

BLOCKING

B1. The common-side cap rule reads a field that the frozen batch spec does not contain.

Design section 3.2 says to identify E-det from the spec's segment. prepare_step2_v2.build emits no segment field in task_spec.json, and stage v20 validates an exact SPEC_KEYS set without that field. Segment appears in the prepare config, gates record and derived row identity; the scheduler's derived info is not the input spec. A literal implementation would fail on valid batches, while adding segment to the spec would contradict the promise to keep stage v20 and its schema unchanged.

Revise the design to obtain segment from the validated prepare config and cross-check the generated request identities through the existing common.e_row/roster path. Require one consistent segment and the appropriate registered horizons, then apply the exact 36,000-second rule or unchanged E-det/general limit. Do not add a server spec field. Test this with the real generated spec, including E-det and U-length requests.

B2. Import swaps alone do not make the proposed seven-file CHAIN_S2EC layout executable.

The unchanged supervisor v17 and remote v18 live in CHAIN_S2E. In the frozen sources, common.chain_pins and common.bundle_files locate them relative to HERE, and runner.SOURCES reads both files relative to its own HERE. The acceptors also import those unchanged modules. Moving only the seven listed derivatives to CHAIN_S2EC changes HERE, but neither the stated import swaps nor adding P2E to the path supplies those files there. This affects module loading, chain pins, bundle construction and launch/readback payload generation.

Specify the local source-resolution changes explicitly: either reuse the frozen CHAIN_S2E files through consistent source paths and import resolution, or include verified byte-identical copies in the derivative layout. Keep the server filenames and bytes unchanged. Include runner.SOURCES, common's unchanged-file entries and bundle source, and acceptor imports in that decision. Test the CLI/import and payload paths in a fresh isolated process without preloaded s2e modules. No new server logic is needed.

NON-BLOCKING

1. The intended cap policy otherwise matches confirmed v6.3: exactly 36,000 seconds with the confirmed V2 text for scoped U-length rows, and at most 21,600 seconds without that pin for E-det/non-U-length rows. Preserve the existing positive-integer checks and generated request/authorization equality. Apply the rule in both live preparation and frozen-snapshot regeneration. The confirmed text's SHA is correctly specified.

2. The runtime trace supports retaining stage v20, supervisor v17 and remote v18 unchanged. Boundary v17 imposes no separate six-hour maximum. Stage run_one uses the request cap, bounded by authorization and supervision deadlines; run v17 retains its 600-second worker reserve. These are still effective limits, so describe the finding as “no additional fixed six-hour ceiling,” not “no other effective time limit.” Ten hours remains the hard run budget, not ten hours exclusively available for training.

3. Keep W_MIN/W_MAX and all approval protections unchanged. Bindings already computes the conservative n × (T + guard) + W window. Approval tests must exercise local_hard and the clock/run-expiry margins, including elapsed time since reply. A 16-row case is only conditionally admissible; a 21-row conservative envelope exceeds seven days.

4. The operator-managed Q2b split is acceptable, but its tests must verify the combined ordered row list, disjoint complete coverage, intact head pairs, references and common lock. check_d6_order validates each supplied list and permits a singleton head; it does not itself reject cutting a pair across two batches. State that distinction rather than claiming an existing generator refusal. Generate the second batch from current authoritative state and retain stop/report handling between batches.

5. Correct the fixture reference: life2b covers Q1, Q1c and E-det, not a complete Q2b split. Q2 fixtures exist in test_p2b_prepare_v1, whose synthetic U is 19,200. The new positive cap/lifecycle tests need consistent U=38,400 sources, and the split test must include the joint rows and their required decision. Keep the U=19,200 and unchanged-2b tests as separate regression coverage.

6. The expected server bundle contents can remain unchanged: bundle_files uses the reviewed template, stage v20 closure and supervisor v17, rather than uploading every local chain module. Verify the resulting filename/hash map after resolving B2; changed local chain pins do not by themselves imply changed server bytes.

7. I read the complete input and checked the cited interfaces and timing paths locally. The input and all five REQUEST_RECORD file hashes match. No server, network, training or VPN operation was performed. This review does not approve a code freeze or any server action.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
