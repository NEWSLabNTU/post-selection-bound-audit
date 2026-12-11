VERDICT: BLOCK
REVIEWED_INPUT_SHA256: 1fe69a061c8745a306f5a5312ea9523b1b4037a88905515689412676cfec37f8

BLOCKING

B1. The unchanged codec loader cannot consume the proposed V0-only scope.

Design section 3 calls boundary v17 load_codec_checkpoint(scope, ...) before evaluating the targets. In formal_training_boundary_v17.py, lines 286-296, that function derives expected_data from scope.request.data_artifacts and requires exact equality with the codec producer's provenance.data_sha256. The accepted codec was trained/selected on D0/V0, so its provenance contains both roles. The E-nf request contains only V0. Consequently the existing function rejects the codec with "new codec provenance binding differs". Every normal locked-path evaluation includes output_only targets, so the proposed worker fails before its target loop rather than producing the intended report.

Required design correction: specify an E-nf-compatible codec verification/loading path that checks the accepted producer's existing D0/V0 provenance and the current V0 identity while preserving V0-only runtime data access. Retain the existing completion, producer identity, freeze, codec identity, old-asset exclusion and strict checkpoint checks. Do not authorize D0 loading or alter the codec provenance to make the comparison pass. Keep the frozen boundary unchanged; describe the necessary new entry logic explicitly.

Required regression: exercise the actual worker's codec-loading path with a valid D0/V0 codec producer record and a V0-only E-nf request. It must reach output_only and joint evaluation while D0 data loading remains refused. Also reject an inconsistent producer record or mismatching V0 identity. Merely constructing a synthetic SceneModel and loading its state dict does not test this integration.

B2. The blanket pending-class refusal contradicts the promised target classification.

Sections 1 and 6 require no PENDING class before preparation, yet section 1 requires never-started rows to appear as UNEVALUABLE_NOT_STARTED and accepted failed rows with valid prefixes to appear as CALIBRATION_PREFIX_ONLY. In the frozen eng_gates_v3 interface, NOT_STARTED belongs to PENDING (lines 120-127). An evidence-accepted infrastructure failure can also classify as INFRA_RETRY_ONCE, which is PENDING, while possessing the valid prefix that C10 is supposed to evaluate. Training recovery eligibility is not the same as unresolved evidence. The stated rule therefore makes some promised categories unreachable; test 6's NOT_STARTED-to-unevaluable case conflicts directly with the preparation refusal.

Required design correction: define E-nf snapshot eligibility separately from training/retry closeout. Specify which evidence must be settled and which established outcomes may be reported diagnostically without declaring their training obligations complete. Preserve refusal of pending launches and unresolved evidence needed to identify the target. Do not silently clear a retry, discharge an unstarted run, or convert missing evidence into an established no-checkpoint outcome. If final E-nf must wait for an additional user decision closing outstanding work, state that prerequisite and how the recorded never-started cases become eligible.

Required regressions: preparation through real ledger/classifier results for a never-started row, an accepted infrastructure failure with a valid prefix and retry remaining, unresolved stage-2 evidence, and a pending launch. Assert both action eligibility and the resulting category/reason. Include EVIDENCE_INCOMPLETE before and after its permitted reread rather than relying only on membership in the PENDING constant.

NON-BLOCKING

1. Reusing calibration_pilot with purpose enf_readonly_eval and roles exactly [V0] is acceptable. The loader checks role membership and the training gate requires [D0, V0]. A inputs are not categorically forbidden by the loader, but are forbidden by this authorization; B loading is categorically unavailable. Keep that distinction accurate in the design. Loading aligned V0 targets for the existing validity checks does not turn C10 into an ADE calculation.

2. The frozen counting core has the intended semantics: inspect all V0 records, count a record once for any non-finite predicted coordinate, exclude unevaluable targets from denominators, and use null proportions for empty categories. Deadline cancellation must escape the per-target error handling and invalidate the whole action, as the design promises.

3. Embedding the report in the bounded completion receipt is a reasonable replacement for a C7 transfer for this diagnostic output. Acceptance should verify complete, duplicate-free coverage of the approved target and unevaluable sets, their categories, and internally consistent counts and aggregates. Test failed actions, malformed reports and the 64 KiB bound as well as the successful receipt. An all-unevaluable report must remain visibly unevaluable, not be presented as a clean zero result.

4. Keeping stage v20/chain v26 frozen for E and using new versions exclusively for E-nf is appropriate. Clarify the retry naming before implementation: sections 2 and 5 hard-code s2n_k1_enf and a4_s2n_<plan8>_b1, whereas decision 8.3 permits a new approved attempt. Specify distinct create-new output/action locations for that attempt; preserve the first result and distinguish action retry from readback repetition.

5. The test plan should exercise the real gate-to-worker-to-parent-to-readback route with synthetic accepted inputs, including the corrections above. No GPU action is authorized by this design review.

6. Verification: I read the complete input, verified its SHA-256 and all eight source-file hashes, and inspected the relevant frozen classifier and chain interfaces locally. No SSH, server, training, VPN or network command was executed. Only this review response was created.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
