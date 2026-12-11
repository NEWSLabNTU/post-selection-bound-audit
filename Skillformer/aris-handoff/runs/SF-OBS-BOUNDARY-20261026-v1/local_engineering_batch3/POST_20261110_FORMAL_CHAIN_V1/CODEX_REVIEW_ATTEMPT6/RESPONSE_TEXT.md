VERDICT: BLOCK
REVIEWED_INPUT_SHA256: 4eb22a6b99033b5d8865a381c14ffda229a169d4530ad94827f69d72a23630bc

BLOCKING

1. Resolve the calibration/E dependency and evidence-role conflict. Spec section 4 and amendment entry line 1416 place the six 38,400-update calibration runs inside the E roster, while section 6/line 1420 retain the other E rules. DD5 D3 requires an approved U before E starts; FORMAL_GRID_CHAIN_DESIGN_V5 section 2.1 explicitly excludes E products from U determination. Those obligations conflict with running this segment to determine U. Moreover, if the result is U=19,200, the 38,400-update calibration runs do not satisfy E's common-U schedule requirement.

Minimal correction: identify these same six runs as a separately approved pre-U calibration segment that may reuse the step-2 execution infrastructure but is not ordinary E evidence. Explicitly permit their accepted evidence as inputs to the amended U rule, then require ordinary E and the Q-a/Q-b decision to run at the selected and approved U. State that calibration does not automatically replace E rows or formal products. Alternatively, write an equally explicit, narrowly scoped exception to the affected E rules. Merely adding a new U-approval path does not resolve the circular prerequisite or the evidence exclusion. No additional calibration experiments are requested.

2. Remove the contradictory decision-input instruction. Spec section 3 item 8 and amendment entry line 1411 say that per-seed g and per-head G are reported but never used in the decision. Item 5 expressly computes U from G, which is calculated from g. The intended formula is clear, but the normative text gives incompatible instructions.

Minimal correction: state that g and G are reported and used exclusively through item 5's fixed formula; the minimum's update and the between-head V0 differences are reporting-only. Make the same correction in the spec and amendment entry.

NON-BLOCKING

1. The proposed numerical rule is otherwise well defined. It compares the minimum of exactly 20 scheduled V0 evaluations, excluding step 0, at each complete horizon; uses all three paired seeds; takes the median of within-seed relative gains separately for each head; and requires both medians to be strictly below 1%. Equality selects 38,400. Negative gains remain unchanged, and a zero H denominator stops the procedure. The existing earliest-tie checkpoint convention can also determine the reported minimum's update.

2. The schedule rationale is sound without declaring the old rule erroneous. A prefix of an H-scheduled run is not a complete shorter schedule. Comparing complete H and 2H schedules addresses that mismatch. Preserve the original U_UNDETERMINED result. The new criterion is a practical finite-budget selector, not a statistical equivalence test or proof of convergence: a negative median can select H despite substantial deterioration at 2H, and a median below 1% does not bound every seed's gain. Describe the H outcome as satisfying this declared criterion, not proving sufficient training throughout the grid. No new seeds, reduced-q calibration, 4H runs, or two-sided threshold are required for this stated purpose.

3. The cited trainer code supports horizon-independent initialization and batch ordering under matched inputs and software. paired_seed seeds the streams; model initialization uses its isolated initialization stream; ResumableBatches draws continuous shuffled epochs without consulting total_steps; FLOP measurement and attention diagnostics preserve RNG state. Evaluation uses eval/no_grad, and ADE is computed against V0 targets. The batch review must preserve the same ordered D0 records, model configuration, codec and relevant software across each pair. Seed equality alone is not proof of cross-environment identity. Also describe the changed OneCycle trajectory as including its momentum/beta1 schedule, not only learning rate.

4. Preserve the specified diagnostic alarm semantics when implementing the scaled gate. The amendment says after update 7,680, following diagnostic section 3.4. The existing eng_gates_v1 explicitly differs: it permits the first point of an alarm pair at U/5 itself. Reusing that E gate unchanged would therefore alter the declared calibration rule. Define the qualifying pair indices and preceding-best reference consistently in the separate implementation review.

5. Failure handling is acceptable when read with the retained DD5 rules: accepted numerical or learning-gate failure produces no U; only evidenced infrastructure failures receive the registered retry; unresolved evidence stops; NOT_STARTED, UNKNOWN, transport failures and other OTHER failures retain their distinct handling. Do not label missing evidence, a time limit, or a configuration failure as evidence of Q's numerical instability. The pending OOM definition must be settled before using that retry classification.

6. A user-decided, V0-informed amendment before the new calibration and before confirmatory B access is compatible with the contract's finite-training scope. The recorded decision explicitly adopts this method and U_max. Its disclosures appropriately preserve the original outcome, prior V0 exposure, expanded seed reuse, mixed-site provenance and full/3e-4 limitation. formal_test_unlock=false supports the stated restriction but is not an independent audit that B was never read. Keep that distinction in the exposure statement. Method approval would not authorize training, resolve the four pending matters, or replace the required scale and execution approvals.

Validation: I read the complete input, verified its requested SHA-256 and all seven listed file hashes, and inspected the cited amendment, preregistration, DD5/E design and relevant trainer paths locally. This was a method review; no project code, training, SSH, VPN or network commands were executed, and no existing file was changed.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
