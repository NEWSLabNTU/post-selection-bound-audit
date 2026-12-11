VERDICT: PASS
REVIEWED_INPUT_SHA256: 8d05bee0a5623a464834369d653f019480edd5e57d57d1ad6c63af88d3dffd58

BLOCKING

None found for the submitted compute_u_v3.py and u_original_curve_v1.py, used with the supplied SELECT_Q handoff and current accepted attempts. This is approval of the local U computation tool, not approval of a final U, a preregistration amendment, or batch E.

NON-BLOCKING

1. Source and attempt binding are sound for this handoff. The tool regenerates amended_state from the live policy and compares the snapshot using the same serialization as amended_state.main. It requires a selection, the corresponding seed-1001 pair, and PASS accepted attempts. The rerun path re-verifies the accepted readback, binds its target to the accepted launch, and checks the returned curve against the verified row. The original-site helper uses a separate process, re-verifies the original readback, and applies the existing v5.4 certified_acceptance path when the original outcome is UNRESOLVED. It does not reinterpret UNRESOLVED as COMPLETE without that certification.

2. The missing curve pins in amended_state's handoff are explicitly disclosed. Resolving them here through the accepted attempts' existing verification paths supplies the required provenance for this computation; it does not introduce an independent selection or use compute_u_v2 output as the U source. The resulting output records the resolved curve and readback references. The handoff itself should not be described as already containing every field required by amendment v5 section 5.2.

3. The registered calculation is correct. U_RULE_VERBATIM equals the current preregistration text, and evaluate() is AST-identical to v2 after removing its added docstring. H=19,200, interval=960, the five candidate updates, the 0.75*t_k comparison, strict improvement <0.01 for both runs, zero-denominator handling, and negative-improvement disclosure are preserved. The tool consumes accepted V0 ADE curves; it neither substitutes another model's predictions as targets nor introduces new training or test-data access. This review does not independently re-audit the upstream trainer's ground-truth metric implementation.

4. Independent arithmetic checks of all ten supplied dry-run comparisons reproduce the saved ratios. No candidate qualifies. At 19,200 updates, improvements are approximately 8.15% for qout1001 and 6.33% for qraw1001. The negative qraw1001 improvement at 15,360 is correctly disclosed, but qout1001 still fails that candidate. U_UNDETERMINED, empty qualifying and undefined lists, and final_U=null follow correctly. Under DD5 D3, this does not permit batch E to start.

5. Documentation should distinguish general behavior from this particular handoff. compute() hard-codes the disclosure that raw is an original certified run on 243 and output_only is a rerun on 241. That is accurate here, but the code also accepts SELECT_L and other accepted-attempt combinations. If reused with another combination, derive the narrative from the already collected sources. No change is needed to the current numerical result.

6. The adversarial table is useful inspection coverage, not a complete executed test report. In particular, its export-tampering claim is broader than the implemented self-consistency checks; those checks do not independently authenticate every export field against arbitrary replacement. This is not blocking under the stated cooperating-local-operator scope. Describe the actual checks rather than promising general tamper resistance. Before broader reuse, focused checks of no-selection refusal, wrong-attempt rejection, zero-denominator handling, and existing-output refusal would strengthen the evidence.

Validation scope: I read the complete review input, verified its SHA-256 and all six listed file hashes, checked the declared module pins, inspected the relevant handoff/classification/certification and runner verification paths, and independently checked the rule text, evaluation AST, and supplied arithmetic. I did not execute the tool, regenerate the live handoff, run remote or network commands, or alter existing files. The pre-review dry run remains reference evidence; the formal output must be produced through the reviewed tool.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
