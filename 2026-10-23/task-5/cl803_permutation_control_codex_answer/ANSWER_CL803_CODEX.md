# Question 1. What does a synchronised permutation establish?

**Yes, as a prospective replacement for the Wayformer numerical equivalence check.** The original fixed-checkpoint experiment asks whether an agent can move to another slot without changing the prediction. Wayformer assigns a trainable vector to each slot. Moving a history while leaving those vectors in place changes the history–vector pairing. Moving each vector with its history preserves that pairing and tests whether the target prediction survives a consistent renumbering. The adapter mapping matters here because cache slot k uses embedding entry k+1 and the prepended ego has its own entry. [F1–F3, general knowledge]

The two experiments give different answers on the same four windows. All 16 input-only permutations exceeded the trajectory tolerance, with maximum coordinate changes from 0.0334 to 2.4503 m. Top-1 stayed identical throughout, and same-input repeats gave zero difference. Synchronisation brought the largest difference down to 0.000003820 m with Top-1 identical in all 16 runs. This paired observation implicates slot assignment in the observed discrepancy. It establishes equivalence to the registered precision for the tested cases. An unchanged Top-1 alone would have missed every original failure. [F6, F10a–b]

I would retain the original failures and the diagnostic together as the investigation required by F4. A signed pre-scoring amendment should identify the narrower property now being tested. Apply the synchronised test to each final checkpoint on the bound inputs and orders, keeping ego and target fixed, moving all associated agent fields consistently, and comparing the native prediction to the transformed one at the existing trajectory and Top-1 criteria. Use the transformed copy only for this check. Same-input repeats, re-batching, and the separately bound write-back comparison answer distinct questions. The four-window diagnostic alone cannot discharge the per-checkpoint obligation or establish fixed-model order invariance. [F3–F6, F10a–b, general knowledge]

# Question 2. What would reorder-only gain mean?

**I favor option 2 for the primary study.** Check rank consistency on the actual inputs throughout the ledger, using the native builder's distance and validity conventions. Compaction preserves the survivors' relative order, and the appended replacement comes from beyond the original cutoff. The four rehearsed windows satisfy the distance check across every examined action. Extending that check tests the premise that the scored actions follow the intended ordering. It also addresses windows outside the fully occupied rehearsal sample. [F2, F7–F8, F10c]

A reorder-only comparison nevertheless answers a legitimate secondary question. With the trained checkpoint fixed and the same physical agents present, could choosing a different slot assignment improve target error relative to S0? The label-free differences already establish prediction sensitivity, but give neither the sign nor the magnitude of an error reduction. A scored comparison would quantify the opportunity available to a selector allowed to rearrange agents under a specified permutation policy. [F9, F10a, general knowledge]

That opportunity does not identify a share of replacement headroom. Removing an agent moves later survivors up one slot while preserving their distance order. An arbitrary shuffle keeps membership fixed and can reverse the rank of many pairs. Even a perfect rank check leaves genuine changes in the survivors' embedding assignments after compaction. The model response to changing membership and rank together need not equal the sum of two separately measured gains. F5's compact versus in-place comparison is closer to the practical question of how the same replacement responds to a different write-back convention, within its seed and list limits. [F1–F2, F5, F7, general knowledge]

If a secondary scored stress test is desired, specify its draw distribution and search budget before scoring. A best-of-four gain and a best-of-31L gain give different opportunities to select a favorable outcome. Matching draw counts would address that disparity while leaving the distribution, dependence and severity of the moves different. N1 and N1b perturb physical histories, and N2 reruns the actions under perturbation. Each has a different interpretation from scrambling rank assignments. I would keep the label-free sensitivity result in the primary account and omit a scored reorder-only benchmark there. [F2, F7, F9, F10a, general knowledge]

**Facts missing from the packet**

- The intended treatment of tied distances, invalid-at-anchor agents and empty slots in the full-ledger rank check. [F2, F8]
- Synchronised results for each required final checkpoint and the bound test coverage beyond the reported diagnostic. [F5, F10b]
- The permutation sampling law and budget for option 1, including how duplicate orders in sparsely occupied windows would count. [F8–F10, general knowledge]

**Packet wording I consider leading**

“How much of Wayformer's headroom comes merely from changing the order” presupposes a decomposition that neither experiment identifies. “Its sample count does not match” treats an unspecified design choice as settled. The present fixed test uses four orders, but option 1 leaves its budget open. [F7, F9, F10a, section 6, general knowledge]
