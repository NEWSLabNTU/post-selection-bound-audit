# Packet, round 17: predictions and reading rules for two noise controls

This packet is self-contained. It does not state what the authors expect or which thresholds they lean towards. Neither experiment has been run on the models described here.

## 1. Setting

- Task: motion forecasting for the ego vehicle on nuPlan. A frozen predictor (AutoBot, 6 output modes) takes the ego plus at most 14 surrounding objects, each with 2 s of history at 10 Hz (21 frames) in an ego-centred frame, and a map. Metric: Top-1 ADE over 3 s, in mm. Three training seeds; mean Top-1 ADE 314.5, 325.0, 316.1 mm.
- An action swaps one of the 14 surrounding objects for a candidate that was truncated away (it goes into the last occupied slot after compaction) and re-runs the predictor. A window with L candidates has 14 × L legal swaps. Of 2,915 development windows, 2,455 have at least one candidate; among those the median L is 31 and the maximum 292.
- Hindsight headroom H of a window: max(0, largest ADE reduction over all legal swaps). Day-equal mean H̄: 57.4, 64.0, 70.3 mm for the three seeds.

## 2. What is already measured

1. Cross-seed transfer. Take the best swap of seed A in each window and score it with seed B's outputs and seed B's own unmodified output as reference; divide the day-equal mean of that gain by seed B's H̄. This directed transfer ratio is between 0.50 and 0.58 for the six ordered pairs.
2. Across windows, H of two seeds has Spearman correlation 0.82 to 0.85.
3. Within a window, the gains of all swaps under two seeds have mean Spearman correlation 0.18 to 0.28.
4. The two seeds' best swaps are the same action in 6.7% to 8.7% of windows with candidates.
5. Placebo truth: scoring the same swaps against the future of a different, matched window still yields 78% of H̄.
6. On much smaller models trained earlier on a small subset (not the models above), a search-count-matched position-jitter control gave 1% to 14% of the swap gain, depending on model and amplitude.

## 3. The two controls (definitions are fixed)

**N1, search-count-matched jitter.** No object is swapped. One draw: pick one of the 14 surrounding objects and translate its whole valid history rigidly by a distance δ in a uniformly random direction (velocity, heading, size and type unchanged). Each of the 14 objects gets exactly L draws, so a window has 14 × L draws, the same count as its legal swaps. P = max(0, largest ADE reduction over the draws); ρ(δ) = day-equal mean of P ÷ H̄, per seed. Amplitudes: δ = 0.1, 0.3, 1.0, 3.0 m.

**N2, test-retest.** Translate every non-ego object (the 14 in the input and all candidates) independently by ε in its own random direction, once. Recompute the unmodified output and every swap on the perturbed input. Retention R(ε) = day-equal mean of the gain, on the perturbed ledger and relative to the perturbed unmodified output, of the original ledger's best swap ÷ the perturbed ledger's H̄. This is the same computation as the cross-seed transfer ratio of item 1, with "perturbed input, same weights" in place of "other seed". Also reported: the within-window Spearman correlation of swap gains between the two ledgers (as item 3), and the share of windows whose best swap is the same action (as item 4). Amplitudes: ε = 0.01, 0.1 m.

## 4. What the readings are for

- N1 answers the objection that taking the maximum over hundreds of arbitrary small input changes yields a positive number anyway. The paper will carry one of two sentences, or neither: (a) "noise-scale perturbations, maximised over the same number of tries, obtain only a small part of H"; (b) "more than half of H can be obtained by maximising over noise-scale perturbations". The rule must say for which values of ρ(0.1 m) and its interval each sentence may be used.
- N2 separates three parts of H: a part shared across seeds (about the transfer ratio T of item 1), a seed-specific part that is a stable response of that model, and a part that changes under imperceptible input changes. The paper will carry one of two sentences, or neither: (c) "the seed-specific part is a stable response of the model, not numerical accident"; (d) "the seed-specific part cannot be distinguished from sensitivity to tiny input changes". The rule must say for which values of R(0.1 m), possibly in relation to T, each sentence may be used.

## 5. Questions

1. Predict ρ(δ) for δ = 0.1, 0.3, 1.0 and 3.0 m on these models: a median and an 80% interval for each. Show the reasoning that sets the scale (for example from the size of H, the number of draws, the placebo ratio or the cross-seed numbers).
2. Predict R(ε) for ε = 0.01 and 0.1 m, the within-window Spearman correlation at ε = 0.1 m, and the share of windows with the same best swap at ε = 0.1 m: a median and an 80% interval for each.
3. Write the reading rule for N1: the exact conditions on ρ(0.1 m) (point value and/or interval end) for sentence (a), for sentence (b), and for neither. The conditions must not overlap and must cover every outcome.
4. Write the reading rule for N2 in the same way, for sentences (c) and (d). State whether the rule should use fixed values of R, values relative to T, or something else, and why. The rule must give a reading for every R, including R below T.
5. Name the one way in which N1 as defined could understate or overstate what noise alone obtains, relative to the swap search it is matched to, and the direction of the bias.
