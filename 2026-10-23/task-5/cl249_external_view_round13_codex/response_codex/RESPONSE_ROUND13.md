1. **Logic.** H does not follow. I favour a calibration-and-candidate-geometry account, roughly 80/20.

Four steps fail. First, decomposition against uncorrected S0 does not identify value beyond correction. Second, nearest-mode reassignment does not establish an actual discontinuous change of the predictor's internal mode. Third, aggregate C-med superiority does not establish that correction wins specifically on within-mode windows. Fourth, hindsight wrong-mode frequency does not establish S0-only detectability or justify restricting action to flips.

The flipped fraction of all windows is approximately 0.84 × 0.128 = 0.108. Thus D_sw averages about 4.60/0.108 = 42.8 mm within that minority. This is concentration of an accounting term, not evidence of a unique capability. In a one-dimensional example repeated across frames, let S0 = 0, truth = −100, another native mode = −42.8, and the swap = −40. The swap is labelled a flip; D_sw = 42.8, D_in = −2.8, and gain = 40. A direct correction of −40 reproduces everything.

The data support beneficial swaps, a substantial native-reference component, and a smaller residual benefit after calibration. The relevant beyond-C-med measurement is +1.04–1.30, below Δ = 3.185; its allocation to flips is unreported. Unchanged hindsight headroom, 63.9 versus 64.1, establishes remaining geometric opportunity, not recoverable information. No output displacement is intrinsically impossible for an unrestricted correction; the meaningful comparison requires a specified correction family.

2. **R-native versus S-PI.** The most likely mechanism is resolution mismatch: the prior identifies a useful correction direction and scale, while swaps offer finer displacements than the native-mode menu.

For one frame, write e = Eu and δ = −sv, with u·v = cos θ. Then

\[
D \approx s\cos\theta-\frac{s^2\sin^2\theta}{2E}.
\]

Directional uncertainty penalizes large displacements. Under the surrogate p = Pv, the score is P − |P−s|: it peaks at s = P and becomes negative beyond 2P. A large native displacement can therefore be excellent under the true error yet unusable under the coarse prior. Hundreds of swaps provide more chances to approximate the desired step.

This predicts flip-swap displacements closer to the prior's useful scale, and generally smaller than native alternatives—not necessarily smaller in every matched pair. Indeed, nearest-mode matching and the triangle inequality imply ||native_m−S0|| ≤ 2||δ|| for each flip.

S0 speed-conditioned bias and competing modes' signed displacement relative to that bias should identify useful opportunities. Probability margin and unsigned disagreement alone indicate sensitivity or separation, not which direction reduces error. The median-prior comparison remains uncertain; the mean-prior comparison supports the same mechanism more clearly.

3. **Best competing account.** My single alternative is prior-aligned calibration through a discrete menu of available displacements, with nearest-mode flips serving as geometric bookkeeping rather than the source of value.

Truth-conditioned selection can exploit native diversity to recover 194.4 mm, with the best mode differing in 64% of windows, without making that diversity predictable from a speed prior. A coarse native menu then yields only 3.69–4.18, while the denser swap menu yields 8.90–9.75. Probability weighting ignores the correction objective; its −14.1 gain is compatible with averaging toward erroneous modes. Being a mixture is no guarantee of reducing ADE.

Seed-specific menu geometry explains unstable native re-ranking and D_sw, alongside comparatively stable D_in (3.57, 4.95, 4.37). The mean prior's greater tail sensitivity can move the preferred displacement across more native boundaries: 20.6% flips and D_sw = 6.35 versus 12.8% and 4.60. Distances spanning 0.1–265.5 show that swaps include both near-native outputs and substantial deformations; the decomposition accommodates both.

The **one measurement** is flip-window excess value after calibration:

\[
V_F=\mathbb E[1_F\{L(B)-L(S0-p+\delta_{a_r})\}],
\]

where a_r is the existing residual-prior selector's action, F its flip indicator, and B is C-med plus an S0-gated residual-prior correction using the same information. Stored trajectories suffice. H predicts substantial positive excess concentrated here; my account predicts little excess once the matched correction absorbs calibration. This distinguishes the operational accounts, although neither a nearest-mode label nor this statistic identifies a causal discontinuity.

4. **The two headrooms.** Yes: this is a sound counterexample to treating hindsight headroom size alone as decision-time value under the given prior. It is not a controlled estimate of an intrinsic disadvantage of native modes.

Candidate count, displacement geometry and compatibility with the prior are precisely why headroom alone is insufficient. The oracle maximizes using e; the decision rule selects using p. There is no monotonic relationship between their expected gains across candidate sets.

The population-matched comparison uses native headroom 165.9, not 194.4, on swap-eligible windows. Its ratio to 63.9 is 2.60, not 3.04. Realization fractions must likewise use each policy's gain on those same windows. Those restricted gains are not supplied, so exact matched fractions cannot be calculated. The broader conclusion survives; the quoted 2–3% versus 14% is not a clean matched comparison.

5. **Design.** I would build a residual displacement selector without a mandatory flip gate.

Its inputs are S0-only speed, trajectory and mode-geometry features, together with each candidate swap's stored displacement δ_a. At deployment, obtaining these displacements requires the candidate forward passes. Its supervised target is the paired incremental gain

\[
Y_a=L(B)-L(S0-p+\delta_a).
\]

Here B = S0−p−g(x)r(x), where r is the learned residual prior and g is an S0-only learned gate. Choose the action with greatest predicted Y_a and execute it only when that prediction exceeds Δ; otherwise return B. The single comparator is B itself, using the same S0 information. A positive paired gain against B would establish value beyond correction plus gated correction. This targets the desired incremental benefit directly instead of treating mode identity as a proxy.

6. **Probabilities.** My subjective probabilities are:

- **20%** that S0-only detection of flip-worthy windows can realize ≥3.185 mm beyond C-med on this development set. That requires about 2.45 times the strongest demonstrated residual gain, 1.30, and native geometry has not yet supplied a reliable directional advantage.
- **60%** that D_sw remains ≥30% of S-PI gain on both held-out data and a second dataset. Its current share is about 52% (median prior), but seed 3 is already about 25%. Geometric bookkeeping can persist even when H is false.
- **80%** that the calibration-and-candidate-geometry alternative is the main explanation. It jointly explains correction's superiority, swaps' advantage over native re-ranking, and the small remaining incremental gain.
