# Research packet (round 13): where the realisable value of agent selection sits, and a hypothesis about mode flips

This packet is self-contained. Sections 1–3 are facts (definitions and measured results). Section 4 states one hypothesis the authors hold and want attacked. Section 5 lists the questions. Numbers are in millimetres (mm) unless stated; brackets are nominal 98.75% day-level studentized bands; all results are three-seed averages on a development set of 2,915 windows from 40 vehicle-days, with nested five-fold selection of every tuned quantity.

## 1. Setting

- **Predictor.** AutoBot (UniTraj), trained on the full nuPlan training split, three seeds, frozen. One forward pass outputs 6 trajectory modes with probabilities. The evaluated prediction is the Top-1 mode (highest probability). Loss: ego Top-1 ADE over 0.1–3.0 s (30 frames). Mean Top-1 ADE of the native input ("S0") is about 318.
- **Input budget.** The predictor sees the 14 agents nearest to the ego. An *action* replaces one of these 14 with one excluded candidate (a "swap"); a window with L excluded candidates has 14·L swaps (median 434). Each swap needs one extra forward pass. All swap outputs are stored.
- **Notation.** e = Top-1 prediction of S0 minus truth (30 × 2, x along ego heading). δ_a = Top-1 prediction under action a minus Top-1 prediction of S0. Gain D(a) = ADE(S0) − ADE(a).
- **Δ** = 3.185: the pre-registered smallest gain the study treats as material.

## 2. Earlier results the reader needs

1. **Hindsight headroom.** Picking, per window, the best swap after seeing the truth gives H̄ = 63.9 (about 20% of the error). Mean |δ_a| is about 19; the best gains come from tail actions.
2. **First-order mechanism.** Within a window, the rank correlation between D(a) and the projection of δ_a on the unit error direction has median 0.9999, mean 0.94–0.96.
3. **Placebo truth.** Replacing e by another window's error (same speed stratum, different day, matched size) still yields 78% of H̄; flipping the sign of e yields 71%; rotating it 90° yields 17%.
4. **Speed-stratum bias.** The Top-1 prediction has a systematic along-track bias that depends on ego speed at t0: at 3 s, −0.24 m when stationary and +0.43 m at ≥ 5 m/s. A constant-velocity extrapolation shows the same bias (−0.27 m, +0.43 m). The bias has the same sign on 90–92.5% of days and in every city. It is linear in t at high speed and quadratic in t when stationary (median ≈ 0 there). It persists in every initial-acceleration bin.
5. **Direct correction ("C-med").** Subtracting the speed-decile median of e (estimated on training folds) from the S0 prediction, one forward pass, no selection: gain 13.66 [7.29, 20.02].
6. **Plug-in selection ("S-PI").** Score each swap by the gain it would have if the error equalled the speed-decile prior p: D̂(a) = mean|p| − mean|p + δ_a|; take the best; act if above a nested threshold. With the median prior: gain 8.90 [6.13, 11.67]. S-PI minus C-med: −4.76 [−9.45, −0.07]. Negative controls (wrong-decile prior, sign-flipped prior) give about 0 for S-PI and −59 / −43 for correction. An unstratified (global) median prior gives about 0 for both.
7. **Selection on top of the correction.** After applying C-med, S-PI with a residual prior learned by ridge regression from S0-only window features adds +1.04 [0.57, 1.51] to +1.30 [0.77, 1.82] over C-med. A second, always-on linear correction with the same learned prior adds +0.33 to +0.43 (bands include 0). After C-med the hindsight headroom is unchanged (64.1 vs 63.9).

## 3. New results: native modes and mode flips

**3.1 Native-mode headroom.** Picking, per window, the best of the 6 native modes of the S0 forward pass after seeing the truth gives H̄_nat = 194.4 [176.0, 212.7] (about 61% of the error; 165.9 on the same windows where swaps exist). In 64% of windows the hindsight-best native mode is not the Top-1 mode. No placebo-truth test has been run on H̄_nat yet.

**3.2 Native re-ranking ("R-native").** Using the same speed-decile prior p and the same scoring rule as S-PI, but choosing among the 5 non-Top-1 native modes instead of among swaps (one forward pass): gain 4.18 [−3.22, 11.59] with the median prior, 3.69 [−1.88, 9.26] with the mean prior. R-native minus S-PI: −4.72 [−10.06, 0.63] (median prior), −6.06 [−9.98, −2.15] (mean prior). R-native minus C-med: −9.47 [−12.87, −6.08]. Per seed, R-native (median) is 7.9, 8.2 and −3.5.

**3.3 Probability-weighted mixture.** Replacing Top-1 by the probability-weighted mean of the 6 modes: gain −14.1 [−22.8, −5.5].

**3.4 Decomposition of S-PI's gain.** For each window where S-PI acts with chosen swap a, let m(a) be the native S0 mode nearest (in 30-frame ADE) to the Top-1 trajectory under a, and k0 the S0 Top-1 mode. A "mode flip" is m(a) ≠ k0. The gain splits exactly as
D(a) = [ADE(S0 Top-1) − ADE(S0 mode m(a))] + [ADE(S0 mode m(a)) − ADE(a)] = D_sw + D_in.

| S-PI version | acted windows | share with m(a) ≠ k0 | total gain | D_sw part | D_in part |
|---|---|---|---|---|---|
| median prior, average | 84% | 12.8% | 8.90 [6.13, 11.67] | 4.60 [2.33, 6.88] | 4.30 [2.49, 6.10] |
| median prior, seed 1 | | 13.3% | 9.88 | 6.31 [2.99, 9.63] | 3.57 |
| median prior, seed 2 | | 17.6% | 11.01 | 6.07 [2.75, 9.39] | 4.95 |
| median prior, seed 3 | | 7.4% | 5.80 | 1.43 [−0.75, 3.62] | 4.37 |
| mean prior, average | 76% | 20.6% | 9.75 [6.16, 13.34] | 6.35 [3.24, 9.46] | 3.40 [1.60, 5.20] |

Distance from the chosen swap's Top-1 trajectory to its nearest native mode (median prior, acted windows): min 0.1 / q25 1.7 / median 24.8 / q75 58.8 / max 265.5.

## 4. The hypothesis to attack

> **H.** The part of agent selection's decision-time value that a direct output correction cannot reproduce sits in a minority of windows where the swap makes the predictor's Top-1 output jump to (near) a different native mode — a discrete change — rather than in the many small within-mode shifts, which a correction handles better. Therefore a second-round selector should be built to (i) detect windows where the native Top-1 is likely the wrong mode, using S0-only signals such as mode-probability margins and inter-mode disagreement, and (ii) act only there, choosing the swap (or the native mode) that flips the output in the predicted direction.

Known weak points the authors already see: seed 3 shows little D_sw; R-native, which flips modes directly with the same prior, fails; the mode-flip label depends on a nearest-mode matching rule; all of this is post hoc on one development set.

## 5. Questions

Answer in order. Commit to a position on each.

1. **Logic.** Does H follow from sections 2–3? Name each inferential step that does not hold, and say precisely what the data do support instead. In particular: is "D_sw ≈ half of the gain from ≈ 13% of acted windows" evidence that selection does something a correction cannot, or is it compatible with a correction-only account? Show the reasoning.
2. **R-native versus S-PI.** Both use the same prior and scoring rule. Give the most likely mechanistic reason why choosing among swaps realises about 9 while choosing among native modes realises about 4 with a band that includes 0, even though native-mode headroom is three times larger. Derive what that reason predicts about (a) the size of δ for mode-flip swaps versus native-mode differences, and (b) which S0-only signals would or would not identify flip-worthy windows.
3. **Best competing account.** State the single strongest alternative to H that explains every number in section 3, and give the one measurement on already-stored outputs that separates it from H most sharply. One measurement, with the outcome each account predicts.
4. **The two headrooms.** H̄_nat = 194 realises about 4 (2–3%, band includes 0); H̄ = 64 realises about 9 (14%) under the same prior. Is "a larger hindsight headroom realised less" a sound argument that hindsight headroom size does not indicate decision-time value, or does the comparison have a flaw (candidate counts 5 vs 434, shift sizes, shared prior)? If flawed, state the corrected comparison.
5. **If H is right, the design.** Specify the selector you would build: its inputs, its target, its decision rule, and the comparator that would show it adds something beyond (correction + a gated correction). If you think H is wrong, specify instead the selector your own account implies.
6. **Probabilities.** Give numbers: P(H's part (i) is true: flip-worthy windows are detectable from S0-only signals well enough to realise ≥ Δ beyond C-med on this development set); P(the D_sw share survives on held-out data and a second dataset at ≥ 30% of S-PI's gain); P(your alternative in question 3 is the main explanation).
