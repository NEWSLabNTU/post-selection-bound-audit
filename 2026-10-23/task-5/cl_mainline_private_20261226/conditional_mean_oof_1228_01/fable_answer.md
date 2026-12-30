## Verdict

No. Under your constraints there is no label-free upper bound on B = E[a·J(m−f)] that is both honest and tight enough to turn the fixed-weight substitution into a diagnostic of menu information beyond X. Three separate facts establish this:

1. The only assumption-free upper bound is the envelope B̄ = E[a·J(S−f)], and |Γ| ≤ B̄ holds identically, so "Γ exceeds the bound" can never occur.
2. From X-free records (the aggregate imitation error, or even the full joint law of U, S, f, d, a, donor), neither B nor the null is identified in the population.
3. With full rows including X, B is identified in the population. But with one menu per distinct X, no finite-sample-valid bound can fall below B̄ without a quantitative assumption on E[S|X].

What survives is a one-way proposition, Γ as a value-of-query estimate, and a sensitivity statement.

## 1. The valid result and what it licenses

Condition on the fit and put fold and eligibility in X, so that d, a ≥ 0 and f are X-measurable. If d or a use inputs the student does not see, m must condition on them too, and B then also charges the student for that gap.

Write R = S−f, δ = m−f, L_m = E J(U−d−a·m), Γ* = L_m − V. The broad null is H0: U ⊥ M | X. The weak null is H0w: E[S|X,U] = m(X). H0 implies H0w because S = S(X,M).

**Always (triangle inequality, row by row):**
- |J(U−d−af) − J(U−d−aS)| ≤ a·J(S−f), so |Γ| ≤ B̄ in the population and in the realized sample.
- |L_f − L_m| ≤ B, so Γ−B ≤ Γ* ≤ Γ+B.
- B ≤ B̄ by Jensen.

**Under H0w:** conditional Jensen given (X,U) gives V ≥ L_m, i.e. Γ* ≤ 0. Hence

Γ ≤ L_f − L_m ≤ B₂ ≤ B ≤ B̄, where B₂ = E[a·⟨E[g|X], δ⟩]

and g is a subgradient of J at U−d−af (per-frame unit residual directions divided by T). B₂ follows from convexity, and B₂ ≤ B because the dual norm of E[g|X] is at most 1.

**Implications, all one-way:**
- Γ > B implies Γ* > 0, which implies H0w is false, which implies H0 is false. The converses fail: H0 false does not give Γ > 0, and Γ ≤ B does not give H0.
- Γ > 0 alone says only V < L_f. Under H0w it forces L_f − L_m ≥ Γ and B ≥ Γ. So a positive Γ certifies a dichotomy: either the menu carries information beyond X, or a prior-only rule (d + a·m) beats the student rule by at least Γ.
- B₂ shows the false-positive mechanism: δ must align with an X-predictable direction of the student rule's outcome residual, i.e. structure in X missed by both d and f. B₂ is sharper than B but needs labels and another conditional mean, so it is not usable here.
- Value is not information. World D below has Γ = 1 with zero information beyond X. Conversely, take U = (1,−σ), S = (1,σ) with σ independent of X: information is perfect, yet Γ = −1 at frozen a = 1.
- Relative to the raw scene the menu is deterministic, so H0 is true by construction. As X grows toward the raw scene, B rises to B̄. Any "information" claim is therefore relative to X and to what a cheap predictor can extract.

## 2. Why the bound cannot be had

**Vacuity.** Since B ≤ B̄ and |Γ| ≤ B̄ always, a useful bound must certify that a nontrivial share of the imitation residual is not X-predictable. That is a noise floor for S given X. The aggregate version is equally vacuous: J(v) ≤ ‖v‖₂/√T gives B ≤ √(E[a²]·MSE/T), and this is also ≥ |Γ| always.

**X-free records.** Worlds D and N have the same joint law of (U, S, f, d, a, score, donor), yet H0 is true in D and false in N. The identified set for B is [calibration miss given (f,d,a), B̄], which always contains values ≥ Γ.

**Full rows.** Take any law P with atomless X. Draw K atoms (ξ_k, M_k) i.i.d. from P and let Q_K put X uniformly on the atoms, with M = M_k at ξ_k and U drawn as under P. Then:
- In Q_K the menu is a function of X, so H0 holds and B(Q_K) = B̄(Q_K), which converges to B̄(P).
- An n-sample from Q_K, averaged over the atoms, equals an n-sample from P unless an atom repeats, which has probability at most n(n−1)/(2K).

Letting K grow gives two consequences:
- Every level-α test of H0 valid over all laws has power at most α against every alternative. This holds even with labels.
- Every valid (1−α) upper confidence bound B̂ satisfies P(B̂ ≥ B̄−ε) ≥ 1−α, hence B̂ ≥ Γ−ε with that probability.

Qualitative smoothness of m does not rescue this (replace atoms by narrow bumps); only a quantitative modulus does. This is the known no-free-lunch result for conditional-independence testing (Shah and Peters, 2020, as I recall the reference).

## 3. Synthetic checks

Mixed world: σ = xy·ξ with P(ξ=1) = (1+λ)/2 and U = S. D is λ = 1 and N is λ = 0.

| Quantity | D | N | Mixed λ |
|---|---|---|---|
| m(X) | (1, xy) | (1, 0) | (1, λxy) |
| E‖m−f‖² | 30 | 0 | 30λ² |
| B | 1 | 0 | λ |
| Γ and B̄ | 1 and 1 | 1 and 1 | 1 and 1 |
| Γ* | 0 | 1 | 1−λ² |
| H0 | true | false | true only at λ = 1 |
| Imitation MSE; score vs zero | 30; 0.5 | same | same |
| E[S given f or score] − f | 0 | 0 | 0 |
| Donor loss; projection difference | 1; 0.5 | same | same |

- **Without X:** every statistic agrees across all λ, so the identified set for B is [0,1], which contains Γ. Conditioning on the prediction or score yields a bound of 0 in D too, a false rejection. It tests independence given f, not given X.
- **With X:** the four cell means of R distinguish the worlds. In D they give (0, xy), so the estimate of B is 1 = Γ and there is no rejection, correctly. In N they give about 1.6/√n ≈ 0.03 at n = 3000, far below Γ, so rejection is correct. The plug-in is biased upward, hence conservative.
- **256-state variant:** Γ = B̄ = E|c| in both; B = E|c| in D and 0 in N. The law of (S, f) is identical and the fixed student is blind in both, but the law of (X, S) differs. With the state retained, use the within-state cross-scene pair product of R. It converges to 30·E[c²] in D and to 0 in N, with standard deviation about √(2K)/n, roughly 0.8% of that value at K = 256 and n = 3000.
- **Where it dies:** the pair product works only because K is far below n². At K much larger than n² there are no repeat pairs and D and N are finite-sample indistinguishable, although still distinct in population. A continuous 60-dimensional prior is in that regime.

## 4. What the other devices identify

| Device | Identifies | Verdict |
|---|---|---|
| OOF imitation error | noise plus miss, one equation | cannot split |
| Fold or student-ensemble disagreement | estimation variance of f, not approximation bias; folds share 3/4 of training rows | lower bound only |
| Three fitted instances | cross-fit residual product = miss cross-term plus shared-scene covariance | same in D and N |
| Additional students | lower bounds on the miss | can falsify f, never certify it |
| Paired residual products | nearest-neighbour version needs a Lipschitz constant (n^(−1/60) ≈ 0.88 of scale, so no localization); the label-side product is the linearization of Γ and is ≥ Γ | no upper bound |
| Donor or permutation within speed | independence given the speed stratum | wrong null; loses 1 in D |
| Mirror or alignment | marginal directional agreement | same in D and N |

## 5. Smallest additions that change the answer

**One scalar assumption.** Let ρ = B/B̄ in [0,1], the X-predictable share of the imitation residual. H0w implies ρ ≥ RV := Γ/B̄.
- Under the assumption ρ ≤ ρ₀, rejecting when Γ_L > ρ₀·B̄_U is a valid test (lower limit of Γ, upper limit of B̄, error split between them).
- Aggregate-only version: RV₂ = Γ·√T / √(E[a²]·MSE). Equivalently, you must certify that at least a fraction 1 − RV₂² of the imitation MSE is irreducible given X.
- In D and N, RV = 1 in both, so RV states what must be assumed and is not evidence.

**A declared class.** If δ lies in a p-dimensional class (cells or features), cross-fitted pair statistics bound the miss to a resolution of about z·√(2p)/n in variance share. The claim then becomes "no explanation within that class". Cells must keep d and a measurable.

**An observable.** A conditionally independent second menu at the same X would make E⟨R, R′⟩ = E‖δ‖² directly estimable. Candidates are cross-scene exact duplicates of X, an X-matched (not speed-matched) donor, or logged exogenous menu randomization. None is stipulated.

## 6. Population, realized sample, uncertainty

- **Population (given fits):** the proposition holds fold by fold and therefore for the pooled average, with m fold-specific.
- **Realized sample:** |Γ_n| ≤ B̄_n holds exactly. With distinct X_i, the unrestricted sample analogue of m interpolates S, so the null has no sample content without a function class.
- **Uncertainty:** Γ and B̄ have ordinary scene-clustered sampling error. The gap between B and B̄ is an identification gap that does not shrink with n. A bootstrap of any plug-in for B measures its variance, not its bias.
- **Three instances:** they share U and X, so the scene is the resampling unit. Their actions share the raw scene, so they are not replicates of S given X. Fit-to-fit variation has 2 degrees of freedom, so claims are conditional on these fits.
- **Overlapping OOF:** the scene bootstrap without refitting covers the fold-averaged, fit-conditional estimand only. One fold's hold-out rows train the other folds, so pooled independence is approximate.
- **Across architectures:** differences in Γ do not cancel architecture-specific B.

## 7. Recommendation

**Do not report** any label-free "upper bound on mean-action error", a bootstrap interval for B, or "conditional independence rejected".

**May appear in a paper:**
- The proposition in section 1, with D and N as the non-identification example.
- Γ with a paired scene interval, described as the value of the query relative to this student at frozen weights.
- The sentence: "The null remains tenable only if at least a share RV of the student's imitation residual is predictable from pre-query features; our auxiliary students recover a share ρ_LB."

**Retain** (label-free, with Γ's weights, per fold × speed × instance):
- scene count and abstention rate;
- B̄ with scene-level sum and sum of squares;
- E[a²], E‖S−f‖², E‖S‖².

**Use of B̄ before any outcome read:** if its upper limit is below the smallest effect of interest, skip the read, because |Γ| ≤ B̄.

**Optional, only with X rows:** one preregistered auxiliary residual predictor r̂, cross-fitted by scene. The mean of a·T⁻¹·Σ_t ⟨r̂_t/‖r̂_t‖, R_t⟩ is an honest lower bound on B. It changes the conclusion only if ρ_LB reaches RV, in which case the diagnostic is void. It can never upgrade the claim.

**Best adversarial check on this proposal:**
- Run the whole reporting recipe on D and N in the state variant, sweeping K from 256 to far above n².
- RV must equal 1 in both worlds at every K. The auxiliary bound must recover D at K = 256 and visibly fail at large K while the truth is unchanged. Any procedure that outputs a bound below Γ in D is invalid.
- Add a permuted-S negative control, cross-fitted by scene.
- Count cross-scene exact duplicates of X. A nonzero count is the one finding that would overturn the impossibility conclusion.