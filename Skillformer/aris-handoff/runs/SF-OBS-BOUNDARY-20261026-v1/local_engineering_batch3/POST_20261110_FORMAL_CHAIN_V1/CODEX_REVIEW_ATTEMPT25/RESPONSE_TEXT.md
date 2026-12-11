VERDICT: BLOCK
REVIEWED_INPUT_SHA256: 5a0c8a2588b78c36fb7359c2cd909eb473dbd9a98e9d7f9f0274f39c0e00dc6e

BLOCKING

B1. The new evidence-incomplete status is incompatible with the frozen counting core.

Design V2 section 1 assigns UNEVALUABLE_EVIDENCE_INCOMPLETE after the permitted evidence reread is exhausted. Section 3 still passes all targets and unevaluable entries to the unchanged enf_count_v1.aggregate; section 5 recomputes that aggregate during acceptance. The frozen core's UNEVALUABLE enum does not include this new status. Calling aggregate with the proposed entry raises CountError("unknown target status"). Thus the explicitly required exhausted-reread case cannot produce or accept its report.

Required correction: define a representation compatible with the frozen core while preserving the distinction between unavailable evidence and an established absence of a checkpoint. For example, use the existing UNEVALUABLE_ERROR status with an explicit EVIDENCE_INCOMPLETE_AFTER_REREAD reason and retain the row's evidence class. Do not relabel it UNEVALUABLE_NO_CHECKPOINT. Alternatively, explicitly propose and review a new counting-core version; do not silently change the frozen file.

Add an exhausted-reread case through preparation, aggregate, parent receipt and local acceptance, including an all-unevaluable report. Assert the preserved reason and exclusion from denominators.

B2. LOW_END_AWAITING_REFERENCE is reachable under V2, but the design and self-check disagree about its eligibility.

Self-check V2 section 2 says this class cannot occur because its reference is settled, and otherwise refuses it. That confuses settled evidence with settled training obligations again. In the frozen eng_gates_v3._apply_low_end, a low-end row with accepted completion passing its own gates becomes LOW_END_AWAITING_REFERENCE when its reference is INFRA_RETRY_ONCE or NOT_STARTED. V2 expressly permits those reference states with EVALUATE_AS_IS. For example, a reference can have an accepted OOM failure with a valid prefix and a retry remaining, while the low-end row already has COMPLETE_ACCEPTED evidence.

Design section 1 does not list LOW_END_AWAITING_REFERENCE among its evidence refusals and categorizes the low-end checkpoint as PRODUCT from its accepted training attempt. The self-check instead refuses the whole action. These are different outcomes for a normal registered state.

Required correction: explicitly distinguish the pending comparative learning gate from the low-end row's own checkpoint evidence. Specify whether this diagnostic snapshot can include that PRODUCT when the reference has its required EVALUATE_AS_IS decision, and whether an additional decision is needed for the dependent row. Preserve the pending comparison and outstanding reference obligation; evaluating the checkpoint must not turn either into PASS. If a stricter refusal is intended, state it consistently in the design and explain the resulting limit on evaluating outstanding reference retries.

Add a real-classifier regression with a COMPLETE_ACCEPTED low-end row and an accepted retryable reference failure, with and without the required decision records. Assert snapshot eligibility, both checkpoint categories, and unchanged ledger/classifier results.

NON-BLOCKING

1. Previous-round B1 is closed at design level. The SHA-only codec-producer view supplies the D0/V0 identities expected by the frozen loader while retaining its other acceptance checks. Matching V0 to the actual evaluation artifacts and producer identities to the E requests preserves the intended provenance check. Keep this view confined to codec verification; actual data loading must continue using the original V0-only request and authorization. The proposed real-worker codec regressions are appropriate.

2. Previous-round B2 is substantially addressed. EVALUATE_AS_IS is acceptable as a per-row, history-and-class-bound user decision permitting a diagnostic snapshot without discharging requeue, retry or tier-B ruling obligations. It cannot override a pending launch or unresolved evidence. The report must continue identifying outstanding work and must not represent such a snapshot as completion of E. The dependent low-end case above remains unresolved.

3. The non-blocking changes are otherwise appropriate: accurate A/B authorization wording; exact report coverage and count/aggregate checks; explicit ALL_UNEVALUABLE presentation; separate create-new retry locations; and a real gate-to-worker-to-parent-to-readback test. Preserve the earlier requirement that deadline cancellation escape target-level exception handling and fail the action without an accepted partial report.

4. Verification: I read the complete input and verified its SHA-256 and all seven source-file hashes. Local in-memory checks reproduced the counting-core rejection and the low-end/reference classification described above. No SSH, server, training, VPN or network command was executed. No existing file was modified; only this review response was created. This design review authorizes no execution.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
