VERDICT: BLOCK
REVIEWED_INPUT_SHA256: 17fa2cd75fb850bc9c54ca9d08ca0fdfacf185208c1812568eec7bcf9731b786
REVIEWED_REQUEST_SHA256: 50826fdbbc4ec721d664423123e2ef2a278703e1d54109e82847fbc922ad4864

BLOCKING

B1. The launch approval request omits the required authorization-expiry disclosure.

CAL_B2/bindings/LAUNCH_REQUEST.md states the 124,380-second action limit, three run names, serial execution and storage allowance, but does not state the run authorization expiry of 2026-11-19T04:00:00Z. P2D_CARRY_FORWARD_V1.md item 4 explicitly requires an expiry covering the action window plus margins, stated in the request. Its presence in the pinned config and in the reviewer context does not satisfy that requirement for the document the user will approve.

Fix the launch request before obtaining its token. State the expiry in UTC and Taipei time, the 124,380-second (34 h 33 min) action window, and the need to pass the fresh clock/window checks at execution. Also make the amendment-specific scope explicit there: three serial output_only runs, 38,400 updates each from initialization, exactly 36,000 seconds per run; only ucal_out_1001 uses the original-attempt time-limit exception, while the other two follow NOT_STARTED_PAUSED.

The expiry is 2026-11-19 12:00 Taipei. Subtracting the action window gives 2026-11-17 17:27 UTC / 2026-11-18 01:27 Taipei. The launch must satisfy the strict remaining-window check before that boundary in server-clock terms; this is not permission to start at the boundary or to skip measured clock and gate margins.

No plan or code change is required for this finding. Update the reviewed request document and its review package, obtain re-review, and derive the approval token from the final request body. Do not reuse a token for the old body.

NON-BLOCKING

1. Plan and generator checks passed.

I read the complete input, verified its hash and the request-record hash, and checked all 17 listed file hashes. The 28 entries in P2D_FROZEN_SHAS_20261115.txt also match.

Using local read-only Python, all five requested plans passed common v25t validate_plan. Re-running prepare_step2_v1t.build in memory produced 15 files, all byte-identical to CAL_B2/bindings/PREP. task_config passed, and the local authoritative-ledger admission check passed at review time. These are local validation results, not server execution or fresh admission evidence for a later action.

2. The continuation and calibration controls are correct.

The generated continuation binds the original s2_k1_ucal_out_1001 failure and the confirmed v6.2 text and decision. The three generated attempts are s2_k2_ucal_out_1001, s2_k2_ucal_out_1002 and s2_k2_ucal_out_1003. Each has 38,400 updates, resume=false, the intended seed, and a 36,000-second cap. max_parallel is 1. The preparation path re-verifies the original accepted failure evidence. The exception does not consume or expand the registered OOM retry.

3. Limits and storage are consistent.

The action window is 3 x (36,000 + 660) + 14,400 = 124,380 seconds. The recomputed batch storage allowance is exactly 1,541,832,704 bytes. Each run retains the 46,137,344-byte training-output allowance and 8,192 MiB GPU cap. Upload and readback limits match the frozen chain. The configured expiry can accommodate this window for an eligible launch time; it does not provide an indefinitely valid launch authorization.

4. Dependencies and readbacks are correctly bound.

The local execution-policy record for a4_s2u_plan is a completed PASS with the same plan and excerpt hashes used by b2. Excluding UPLOAD_PLAN from this request is therefore consistent with the recorded dependency; I did not contact the server to re-observe it.

All three stage-1 readbacks name the exact b2 launch plan. They remain sequential conditional slots, not three unconditional reads: later slots require eligible predecessor outcomes, and a released terminal target is not read again through these slots. C7 evidence readback is outside this review.

5. Required scope strings are present, but they are not a complete approval summary.

All five request documents contain every scope string required by common v25t. That mechanical check does not detect B1. For clarity, the upload request should additionally say that it uploads only the pinned static bundle to its named b2 bundle root and does not launch training; its current "Scopes" section is empty. This explanatory improvement does not require changing the upload plan.

6. Carry-forward obligations remain.

This review does not approve execution, establish current server coexistence, or approve U. Each action still requires its own user approval and fresh probe, VPN and clock evidence. The reviewed u_extension_view_v2 work and producer-to-view-to-bind regression remain due before the first real binding and U presentation, as the carry-forward specifies. Nothing in these five actions authorizes batch E or bypasses that obligation.

No SSH, server, training, VPN or network command was run. Only the requested response file was created.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
