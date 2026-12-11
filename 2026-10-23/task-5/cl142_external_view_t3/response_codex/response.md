1. **Run T3 on the final checkpoint before scoring development outcomes.**

“Not applicable (0 windows)” accurately describes the original S0-only execution, but it supplies no evidence of padding invariance for the final checkpoint. The evaluation actually uses deletion states with invalid slots, including on every window in the fixed list. Thus, the property is relevant to the experiment even though the selected baseline inputs cannot exercise it. One unchanged input at an intermediate checkpoint cannot establish the property for the final model.

I would retain the original “not applicable” record and add a dated, explicitly supplemental final-checkpoint check before joining outcome labels. This is a procedural repair, not grounds for retrospectively claiming that the original check passed. The registration anticipates recording sensitivity, so failure need not automatically cancel scoring; it requires an explicit interpretation and handling decision.

2. **Use both input families: all 423 non-full S0 inputs and all 1,400 deletion states from the fixed 100 windows.**

The deletion states directly test the padded representation used to estimate deletion effects, while preserving the original window selection. The non-full S0 inputs test naturally occurring padding, including configurations with multiple empty slots. Neither family substitutes completely for the other. Together these are 1,823 base inputs; the number of forward passes depends on the perturbation schedule and controls.

Before running the supplement, freeze a written protocol specifying the checkpoint, exact input identities and ordering, padding construction, perturbation recipes and seeds, output comparisons, reporting, and handling of failures. Enumerating both entire sets avoids discretionary selection within them. Report every result and preserve the original record. If a resource limit requires sampling, fix the sample size and deterministic selection rule before inspecting T3 results, and cover different numbers of empty slots.

Call this prospectively specified supplementary testing, not original preregistration. The ledger already exists, so disclose any inspection of its predictions or other relevant diagnostics. Absence of outcome labels helps prevent outcome-driven selection but does not by itself establish that every methodological choice was made in advance. Failures can trigger further diagnostics, reported separately from the frozen supplement.

3. **Keep bitwise equality as the primary criterion; report numerical magnitude alongside it.**

T3 changes values that are supposed to be ignored, while preserving shapes, masks, and slot order. Unlike permutation or batch-composition checks, it does not inherently require a different summation order. The observed bitwise repeatability supports retaining the registered criterion. Any bitwise difference in trajectories or mode scores, or any Top-1 change, fails that criterion.

For a secondary practical comparison, I would use the existing same-input tolerances: maximum absolute trajectory difference of 1e-5 m, maximum absolute score difference of 1e-6, and unchanged Top-1, using the same comparison definitions as that check. These are established numerical reference thresholds, not proof that smaller differences are scientifically immaterial. The 1e-3 m permutation/batch threshold is less appropriate because its stated rationale is altered summation order. It can be shown for context but should not replace the registered test.

Report maximum differences, affected-input counts, Top-1 changes, and any non-finite outputs. Include paired same-input controls under the actual T3 execution conditions. If those controls are unstable, attribution to invalid-slot content becomes inconclusive until repeatability is resolved.

4. **Use several fixed, finite perturbations that respect the model's input representation.**

My core suite would include a distinct constant fill, copying a valid object's numerical history into an invalid slot, and seeded random histories within documented plausible ranges in the model's input units. Ensure each variant actually changes at least one stored value. Keep the slot's mask entirely zero and preserve all other inputs, including ego data, valid-slot values, ordering, and any separate presence indicators.

For S0 inputs with multiple fully invalid slots, perturb each slot separately and all such slots together. The deletion inputs have only the padded tail slot to perturb. Keep perturbations of invalid time steps within otherwise valid slots outside this narrowly defined T3, unless separately declared.

Before fixing exact values, I would want the input schema and masking path checked: whether normalization or coordinate transformations use these values, whether cross-slot aggregation occurs before masking, how attention masks are applied, and whether numerical fields include constrained categories or identifiers. Preserve field constraints; do not turn categorical encodings into arbitrary real numbers. Locate the injection point explicitly. If preprocessing replaces the perturbation with canonical padding, unchanged predictions demonstrate that pipeline behavior, not necessarily the predictor's own masking invariance.

Large finite values can be a separately reported stress test, with bounds chosen to avoid expected arithmetic overflow. NaN, infinity, and near-overflow values should not define the primary test: they can introduce arithmetic pathologies outside the intended input domain. A finite suite supports invariance only over the tested inputs and perturbations.

5. **Interpret outcomes according to which input representations actually contain padding.**

**Unchanged:** This supports insensitivity to the tested padding contents for the final checkpoint. It strengthens the interpretation of deletion effects as effects of the specified deletion-and-compaction operation, rather than arbitrary stored values in the empty tail slot. It does not prove universal padding invariance or isolate object removal from every other change that the deletion operation makes.

**Changed within the secondary tolerances, with unchanged Top-1:** Record failure of registered T3 and small measured sensitivity. Deletion predictions depend on padding content, although the observed dependence is small under these perturbations. Report the magnitude and evaluate whether it can affect the downstream quantities actually used, especially rankings, ties, or threshold decisions. Small coordinate changes alone do not establish that every derived decision is stable. Keep the padding convention fixed and documented.

**Changed beyond tolerance, any Top-1 change, or non-finite outputs:** This provides stronger evidence that padding representation can materially influence deletion predictions. Investigate masking and preprocessing before treating deletion effects as robust to empty-slot content. Decide and document whether to retain results explicitly conditional on the current representation, add a sensitivity analysis, or correct the implementation and regenerate affected outputs. If anything changes in the evaluated computation, do not silently reuse incompatible ledger entries.

For the stated swap-eligible windows, S0 and completed swaps have all 14 slots occupied. T3 therefore does not directly invalidate those predictions merely because deletion inputs are sensitive. However, swap-versus-deletion contrasts, decompositions using deletion effects, or procedures selecting swaps using deletion results inherit the concern. Checks of fully invalid slots also say nothing about partially invalid histories in occupied swap slots.

6. **Several scope and interpretation details deserve explicit treatment.**

The reported counts leave 37 windows outside the two named groups: 2,915 − 423 − 2,455 = 37. Under the stated rules, these should have full S0 and L_w = 0. They are not necessarily an inconsistency, but their deletion states still contain padding and should be acknowledged when describing coverage.

The 1,400 deletion states are clustered within 100 windows, not 1,400 independent windows. That list is stratified by L_w and restricted to swap-eligible windows. Even combined with all non-full S0 inputs, the proposed supplement does not cover every deletion-state distribution in the development split.

Deletion also compacts the remaining objects. T3 isolates sensitivity to padding values; it does not isolate removal from position changes, masking effects, or changes in the number of valid objects. The permutation check provides relevant evidence about ordering, but does not replace T3 or establish every downstream comparison's stability.

Finally, preserve the distinction between a diagnostic failure and an implementation change. The registered check allows sensitivity to be recorded. It does not supply a preauthorized rule for changing the model, padding, or analysis after a failure. Any such change should be versioned, justified, and accompanied by regeneration of affected ledger outputs. The existing 1,688,922 forward passes establish computation volume, not padding invariance.
