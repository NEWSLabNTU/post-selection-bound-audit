# MTR evaluation packing clauses (draft r1, for insertion as a section of the MTR design page r10; not registered)

These clauses register the MTR evaluation packing on nuPlan development by applying Wayformer Amendment 03 draft r5 (SHA-256 025e26c7adda5d6e61bd00ec12f517c32a58c63b703254fdcbca0584541f2644) to MTR, with the substitutions below. Where the two texts differ, this section governs for MTR. They enter the MTR design page r10 verbatim and are signed with it.

## 1. Applied sections

Sections 1 (items 1 to 4), 2, 3, 4, 5, 5A and 6 of Amendment 03 r5 apply to MTR on nuPlan development: batched formal ledger in groups of 128 within a window; single-sample certificate ledger; integrity checks; Top-1 changes counted in every packing comparison without failing by themselves; best-action certificate; the a-priori bounds with the strict two-direction range and existence condition for the covered readings (H, U of R_swap, H_cv, G_direct, P_del, theta1 to theta4, per seed and three-system, and the six transfer directions); the exact comparison of section 5A in MTR's first registered nuPlan development label access, with the same order and independence (formal outputs written first; a certificate-scoring failure neither affects the formal outputs nor uses up or repeats the access); and the three-axis writing rules. The noise controls follow the formal ledger's batching.

## 2. MTR substitutions

1. **Mode outputs.** MTR's evaluation output has 64 query trajectories with a 64-way softmax over their scores, of which NMS keeps 6. All Top-1 and probability quantities of the applied sections are taken on the 64-way output before NMS.
2. **Top-1.** Top-1 is the query with the highest 64-way score; at an exact tie, the lowest query index, computed outside the model from the 64-way output. The integrity check of section 2.1 compares the stored Top-1 with this recomputed rule, and the 64-way probabilities must be finite and sum to one within 1e-6.
3. **Per-action differences.** e(a) uses the Top-1 query trajectories of the two passes over the 30 scoring frames. The coordinate line and e6(a) are taken over the 64 query trajectories compared query index by query index, so that they do not depend on which 6 trajectories NMS keeps in each pass.
4. **Reach.** The margin and the largest probability difference of section 3 are taken over the 64-way vector.
5. **Readings computed on NMS-kept trajectories** (minADE@6 and any reading on the kept 6) are covered by section 5A only; they have no a-priori bound.

## 3. Outside these clauses

MTR on WOMD is registered with MTR's WOMD readings; these clauses carry over when that registration is written, disclosing what is known at that time. Any MTR held-out certificate ledger is decided at MTR's 7b step with the held-out registration.
