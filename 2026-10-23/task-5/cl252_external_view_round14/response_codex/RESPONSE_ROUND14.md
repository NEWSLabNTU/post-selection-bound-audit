1. **What is established.** Speed-conditioned correction captures substantial usable error: C-med gains 13.66 mm, versus 8.90 for selection using the same median prior, a paired difference of 4.76 [0.07, 9.45]. Selection still adds a small residual benefit: +1.30 [0.77, 1.82], entirely below Δ = 3.185. Correction has not exhausted hindsight headroom: 64.1/63.9 ≈ 1.003, consistent with the reported 1.004 after rounding. Thus removing predictable bias scarcely changes the oracle's opportunity.

The strongest one-forward gated result is +3.10; it does not establish a material increment, but its band also does not exclude one. The tempting positive overclaim is that +2.43 establishes useful information uniquely obtained by interrogating agents. The tempting negative overclaim is that correction explains everything and swaps contain no usable residual signal. Neither follows. The tabulated arithmetic is consistent within rounding; action percentages and day-weighted gains have different denominators and cannot be converted into exact conditional gains.

2. **Extra forward passes.** I assign **70% probability** that swap outputs carry some realisable incremental error information beyond the native output, probably much less than Δ under these methods.

The registered S contrast decomposes as 2.43 = (1.48 − 0.05) + (2.48 − 1.48): 1.43 comes with native-mode features, only 1.00 [−0.71, 2.70] with swap features. For CG, adding native modes gives about 3.10, then swaps subtract 0.75 [−2.24, 0.73]. C supplies modest corroboration: +0.26 [−0.04, 0.56]. S searches every swap even with F0, so its feature contrast concerns information used to score actions, not access to those actions.

All 60 α choices hit the strongest regularization boundary. This establishes neither an interior optimum nor absence of signal. Choosing α for the unscaled, always-on prediction loss can suppress directions useful only after scaling or gating. Empirically, changing the F0 tuning protocol lowers S by approximately 1.00 and C from 0.33 to zero. Consequently, the registered S advantage is about 1.00 larger than its contrast against coupled F0: 2.43 versus 1.43 [−0.60, 3.47]. This is protocol sensitivity, not an identified effect of α alone; both the search and grid change. CG's corresponding advantage falls from about 2.34 to 2.35 − 0.72 = 1.63.

C's λ ceiling of 1, versus 2 for CG/S, can favour the latter in actuator comparisons. It cannot explain CG(F1)'s gain: its selected λ values already lie within C's range.

3. **Selection versus correction.** Under coupled F0, approximately 0.38 of S − C = 0.71 comes from gating, leaving **0.33 mm** attributable to changing the actuator. That is about 10% of Δ. The specific remaining capability is an input-dependent set of reachable output changes; semantic identification of influential agents is not established.

My mechanism is **regularization by projection onto that reachable set**. Write the applied correction as q. CG uses q = p; S approximately minimizes mean|p − q| over q = −δ_a, with abstention. For an individual frame,

|r| − |r − q| ≈ (r/|r|)·q − |q_perpendicular|²/(2|r|).

A constrained projection can discard noisy components of a weak prior and reduce the second-order penalty. With F1, native-mode features make the large gated corrections more informative, so restricting their direction and size sacrifices useful movement: S − CG = −1.62; with F2 it is −1.60. These negative estimates favour that mechanism without establishing a strict ordering. They require no special causal relevance of the selected agent.

4. **Gated one-forward correction.** I expect **about 2.0 mm**, roughly 65% of +3.10, to be real. All three seeds are positive. Removing the largest day leaves an average (1.05 + 2.64 + 3.08)/3 = 2.26; removing three leaves 1.32. Those are leverage diagnostics, not unbiased estimates of the remaining signal: genuinely useful rare events would also concentrate gains.

The most likely artefact is **chance directional alignment between large predicted corrections and residuals on a few influential days**. The mechanism making it real is **native-mode disagreement identifying a conditional Top-1 error direction in a rare state**; the gate restricts correction to states where that direction is strong enough to overcome correction error.

The single measurement is a **fixed-gate, cross-day donor excess gain**: D = G(p,r) − EπG(p,rπ), replacing residuals by other-day donors matched on speed and residual magnitude while keeping p and the gate fixed. This preserves correction scale and large-error opportunity but breaks window-specific alignment. A clearly positive day-weighted D favours the mechanism; D near zero favours opportunity/leverage rather than informative alignment. It would discriminate, not logically prove causation.

5. **Speed-stratum bias.** My probabilities are **65% model Top-1 property, 20% train-to-development shift, 15% a shared consequence of this kind of prediction on these driving data**.

The strongest evidence against universality is changing only the output rule: fast-stratum bias falls from +0.429 to +0.201 m, while slow-stratum bias reverses from −0.240 to +0.263 m. Yet ADE worsens by 14.1 mm. Signed-mean calibration and trajectory accuracy are therefore distinct. The slow stratum's near-zero median and quadratic negative mean are consistent with a minority of departures while the modal prediction remains stationary; they do not imply a typical 240-mm error.

For fast motion, 0.127/9.0 ≈ 1.4% is the effective velocity-bias scale. Top-1's acceleration-group range is only 0.515 − 0.399 = 0.116 m, versus 4.29 − (−2.04) = 6.33 m for constant velocity. Their nearly identical aggregate biases therefore do not establish an identical mechanism.

The one decisive measurement for the shift explanation is the **frozen Top-1 train-minus-development signed-error profile, matched on speed and initial acceleration**. Near-zero training bias would move most probability to shift; comparable training bias would move it to an intrinsic output property. No measurement of this model alone can establish the universal “any predictor” claim; that part is already disfavoured by output-rule sensitivity.

6. **Next steps and the paper.**

(a) Ranked by information per cost:

1. Compute the fixed-gate donor excess in question 4 from stored outputs. Near-zero excess would sharply reduce my estimate of the gated correction's informative component.
2. On stored outputs, tune F1 and F3 for the identical gated-correction objective, allowing the same scaling and regularization range. A consistent F3 − F1 gain ≥ Δ would overturn my reading that native outputs contain most accessible information.
3. Measure the matched training-split bias profile in question 5. Bias near zero would overturn my model-property attribution; at least half the development bias would substantially weaken shift.
4. Evaluate fixed one-forward correction and agent selection together on held-out days. A paired selection increment ≥ Δ would change my assessment of the practical value of choosing agents.

(b) The strongest defensible contribution is a quantitative demonstration that **large hindsight agent-swap gains substantially reflect available output directions, while much of the realised improvement is accessible through cheap error correction**. Donor truth retains 0.776 × 63.9 ≈ 49.6 mm of oracle gain; one-forward correction beats matched-prior selection by 4.76; native-mode oracle headroom on replaceable windows is 165.9/63.9 ≈ 2.60 times swap headroom. Neither oracle directly measures accessible agent relevance. The single result most changing this conclusion's strength would be a fixed agent selector beating the best one-forward correction by ≥ Δ on held-out data: it would substantially weaken the cheap-correction sufficiency interpretation.

(c) My probabilities are **35%** that a one-forward method using native modes adds ≥ Δ over C-med; **15%** that an agent-selection method adds ≥ Δ over the best one-forward correction; and **80%** that the speed-stratum bias appears on training-split windows at half or more of its development size. These distinguish a plausible rare-state native-output gain from the currently much smaller evidence for additional agent-selection value.
