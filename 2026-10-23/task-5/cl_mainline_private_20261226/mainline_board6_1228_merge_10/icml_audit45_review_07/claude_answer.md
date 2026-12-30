**Bottom line.** The pooled, recentred control (Cc) supports one reading: T = V(Cc) − V(M) is a fair "change of scoring function" contrast for that one law. It does not isolate the benefit of choosing donors by speed. In your worlds H = +0.092, +0.092, −0.186 mm with T = K = 0, so World 2 (one common true law) shows the same positive H as World 1. One extra complete action per target fixes this: W's own rule fed an intact 201-donor neighbourhood from a distant speed, recentred on the same m_i. That contrast gives +0.139, 0, −0.139. I would add it, drop P and K, keep Cc as descriptive only, and make no new headline claim. All numbers below are hand computations.

## 1. Audit and recomputation

**Definitions and algebra**

- **Q is W.** m_i + κ(e_j − b_i) = p_i + κe_j. Use W's frozen actions; any recomputation must reproduce them on every window.
- **κ = 0 collapses all four actions.** T = H = K = 0 structurally there, so κ=1 exposure scales every component.
- **Only marginals matter.** J_Q(d) = (1/30)Σ_f E_Q|t_f − d_f|, so only the 30 planar marginal clouds enter. Trajectory-level dependence in the scenarios is never used.
- **R is shape-free in its action.** The framewise median is the unconstrained minimiser of J, so R uses scenario shape only through its gate. "Both sides can use scenarios" holds for centres, not for shape.
- **T, H, K are not one chain.** T+H = V(Q) − V(M), H+K = V(Q) − V(P), V(M) − V(P) = K − T, and T+H+K is not a total. A weak Cc raises H and lowers T and K together.
- **b₀ enters only through Cc.** T+H and H+K are invariant to it. A change x in V(Cc) moves (T, H, K) by (x, −x, x).
- **Sign lemma.** Let a* minimise J_F on the menu under the true conditional law F. For any decision-measurable mask A and menu action a, E[A(G(a*) − G(a)) | data] = A(J_F(a) − J_F(a*)) ≥ 0. Under your sharp null (F is Cc's law) this gives E[T] ≥ 0, E[H] ≤ 0 and E[K] ≥ 0 together.
- **Cap.** |G(a) − G(a′)| ≤ L(a − a′) by the reverse triangle inequality per frame. So |H| ≤ mean A·L(d_Q − d_Cc) is valid.
- **F1 = (S − CG) + I** is exact on the common replaceable support. It is accounting only: arms are tuned separately, and T, H, K live inside W's recipe and mask, so they decompose neither F1 nor I.
- **H+K is an untuned ablation.** Recipe, gate and mask were tuned for Q, and P uses thousands of donors against 201. It is not "the total effect of speed-matching".
- **"Own predicted score" for M needs a definition.** I would use W's law and W's τ: J_Q(0) − J_Q(d_M) > τ.

**The three worlds.** Write δ₁ = (1,0) and δ₂ = (0,0.8) relative to m. Expected post-action loss:

| Law | δ₁ | δ₂ | Choice |
|---|---|---|---|
| X | 1.0000 | 1.1845 | δ₁ |
| Y | 1.3314 | 0.9600 | δ₂ |
| Pool ½X+½Y | 1.1657 | 1.0722 | δ₂ |
| Nearest to m | 1 | 0.8 | δ₂ |

Q takes δ₁ in group 1 and δ₂ in group 2. Cc, M and P take δ₂ everywhere. Hence T = K = 0 and H is half the group-1 expectation of |ε − δ₂| − |ε − δ₁|. E L(u) = 2.9023 under every law here.

In the table, Q^ρ swaps the two intact libraries between groups at the same centre (section 3). Match = ½[V(Q) − V(Q^ρ)] and Loc = ½[V(Q) + V(Q^ρ)] − V(Cc), so H = Match + Loc exactly.

| World (truth) | V(Q) | V(Cc)=V(M)=V(P) | V(Q^ρ) | H | Match | Loc |
|---|---|---|---|---|---|---|
| 1 (X,Y) | 1.922 | 1.830 | 1.644 | +0.092 | +0.139 | −0.047 |
| 2 (X,X) | 1.810 | 1.718 | 1.810 | +0.092 | 0 | +0.092 |
| 3 (Y,X) | 1.644 | 1.830 | 1.922 | −0.186 | −0.139 | −0.047 |
| Null (pool, pool) | 1.783 | 1.830 | 1.783 | −0.047 | 0 | −0.047 |

- **World 2.** "Everyone uses X" earns 1.902, so a common law beats W there. The positive H only says the pooled estimate is wrong.
- **Integer libraries.** Losses (δ₁/δ₂) are X 1.0000/1.1826, Y 1.3297/0.9592, pool-402 1.1649/1.0709 for 201 donors. For 101 they are 1.0000/1.1807, 1.3281/0.9584 and pool-202 1.1640/1.0696. Selections are unchanged.
- **Integer medians.** All are unique, sitting on the central atoms; the even pools are non-collinear. If truth is the integer law, H = +0.0913, +0.0913, −0.1853 (201) and +0.0903, +0.0903, −0.1848 (101).
- **If the pool is the actual unconditional law.** Worlds 1, 3 and Null qualify, and Loc = −0.047 in each. Then H > 0 implies Match > 0.047, so a positive H is sufficient but not necessary. With truth (1−λ)·pool + λ·(X,Y), Match = 0.139λ but H < 0 for λ < 0.336.
- **World 2 under that premise.** It is incompatible as specified. If the pool were the actual law X, Cc would take δ₁ everywhere and H = −0.092. Under a common law, the sign of H is set by the quality of the control.

**Null conditions**

- **N0 (sharp):** errors around m_i follow the centred empirical pooled law. It implies the sign pattern above on any mask. Rejecting it via H > 0 says only that this control law is wrong.
- **N1 (common but unknown law):** no sign restriction on H (World 2). It does imply E[Match] = 0 for forced actions when libraries are exchangeable across speed. Given a fixed library it is exactly zero when menu geometry is unrelated to speed, as in World 2.

**Positive results that can arise without speed being useful**

- **T > 0:** needs no speed by design, and is the sign N0 predicts.
- **H > 0:** arises from a common law different from the pool, from centre dispersion leaking into the pooled "shape" (2a), from the b₀ choice (2b), or from any weakness of Cc.
- **H + K > 0:** as for H, plus P's untuned handicap.
- **K > 0:** does need the local median to help menu projection, but implies nothing for direct correction (2e).
- **H ≤ 0 is not evidence against speed.** If local libraries are honest 201-samples of the pooled law, Q picks the wrong action about 6% of the time, giving H ≈ −0.006. With 101 donors it is about 14% and −0.013 (normal approximation).

**Three levels of result**

- **Realized:** the held-out number. In World 1, Q loses on 60% of disagreeing windows (−0.72, −0.20, +1.28 with probabilities .4, .2, .4) yet wins on the mean. The per-window sd is about 0.65, so use means, never win rates.
- **Conditional:** the table entries, given the decision data and the fitted library.
- **Fitted-policy:** what your scene bootstrap estimates. In World 2, "this fitted W beats this pooled control" is true, while "speed-conditioning of shape is informative" is false.

## 2. Misleading attributions and the median tie

**(a) Centre leaks into "shape".** Take three equal speed groups whose donor residuals are exactly (−1,0), (0,0), (1,0), with no within-group spread. Truth is u = m_i and the menu is as before.

- Local clouds are points, so Q = M = δ₂ (loss 0.8).
- The pool (b₀ = 0) is a three-atom law, so Cc = δ₁ (1.000 against 1.120; realized loss 1.0).
- P's mean realized loss is 0.933.
- Reported: T = −0.2, H = +0.2, K = −0.067.

There is no local shape at all, and the centre shift is the only thing speed contributes. Its actual value is +0.067 (M against nearest-to-p_i).

**(b) Median tie.** Remove the middle group: 402 collinear donors with an empty centre, so b₀ can be any point on the segment.

- Midpoint or left end gives Cc = δ₁ and (T, H) = (−0.2, +0.2).
- Right end gives Cc = δ₂ and (0, 0).
- T+H = 0 either way.

Exact ties need an even pool and a collinear frame with distinct central order statistics. Otherwise the planar median is unique for any N. Near-collinear or bimodal frames give a flat objective and a solver-dependent b₀. Because b₀ is shared by every target in a fold, the shift is systematic, not noise. Main arms, Q, M, P and both sums are unaffected.

*Smallest repair:* define b₀ per frame as the midpoint of the minimising set, computed in fixed key order with a first-order optimality check. Making the pool odd by deleting one donor is also deterministic, but that donor's key then chooses between H = 0 and H = +0.2. Neither rule makes the split meaningful when the tie is real. The stronger repair is that no claim depends on b₀ (section 3). Note that your hand worlds put medians on atoms, where plain Weiszfeld divides by zero; use them as unit tests.

**(c) Order dependence.** Take m0 = (0,0), m = (0.3,0), menu a₁ = (1.3,0), a₂ = (0,0.8), local shape X and pooled shape ½X+½Y. Losses (a₁/a₂) are:

- pooled at m0: 1.436/1.072
- pooled at m: 1.166/1.126
- X at m0: 1.300/1.184
- X at m: 1.000/1.207

P, Cc, M and the missing cell (local shape, pooled centre) all take a₂; only Q takes a₁. Your path gives K = 0 and H = everything. Shape-first gives shape = 0 and centre = everything. It is a pure interaction.

**(d) Gate.** With τ = 1.92, W's predicted gains are 1.902 (group 1) and 1.942 (group 2). The mask keeps only group 2, where Q = Cc. H on the mask is 0 in all worlds, while forced H is as tabulated.

**(e) K against direct correction.** One frame, 1-D: u = 1, m0 = 0, m = 3, menu {−0.9, 1.2}, tight shape. K = +1.7, yet direct correction's loss rises from 1 to 2. The direction was right and the magnitude wrong. The menu needs only direction.

## 3. A better estimand without a new fitted arm

**Definition.** Within each model–seed–fold cell and support, order targets by speed key. Give target i the intact neighbourhood of the target half the support away, ρ(i). Form scenarios m_i + κ(e_j − b_ρ(i)) for j in N_ρ(i), then apply W's rule and tie order to get Q^ρ.

Everything else is held: centre, menu, mask, n = 201, recipe and exclusions. Both N_ρ(i) and b_ρ(i) already exist, so no new medians are needed and b₀ is not used.

**Identities**

- V(Q) − V(M) = Blind + Match, with Match = ½[V(Q) − V(Q^ρ)] and Blind = ½[V(Q) + V(Q^ρ)] − V(M).
- If Cc is kept, H = Match + Loc and T = Blind − Loc.

**What each term answers**

- **Match** asks whether it matters which speed's shape the target receives. It returns +0.139, 0, −0.139, 0 in the four worlds and 0 in example 2a.
- **Loc** is the change from one mixture rule to speed-blind local rules. It is non-positive when the pool is the true marginal, so a positive Loc flags a misspecified control.
- **Scale.** The magnitude is relative to a far-speed reassignment; say so.

**Menus and gates.** The reassignment is within target, so menus may differ freely. Do not re-gate on W's mask. That mask was selected by the matched library's own score, which gives Match a small positive bias under pure noise. Forced actions are exactly symmetric, as is letting each library gate on its own score with the same τ (comparable here because n is equal). Require sign agreement between supports.

**Options**

- **No new computation:** report only V(Q) − V(M), with T and H relabelled and no speed language.
- **Recommended:** one half-rotation per support.
- **Richer:** quarter rotations, which give a rank-distance profile.
- **Not recommended:** completing the 2×2 or adding a doubly-centred pool. They add path choices without adding discrimination.

**If a centre statement is wanted.** The near-free analogue is ½[V(M) − V(M^ρ)], with M^ρ nearest to p_i + κb_ρ(i), plus the unconstrained ½·mean[G(m_i) − G(p_i + κb_ρ(i))]. Otherwise delete the sentence, since F3 already carries it.

**Preconditions.** I am assuming folds are scene-disjoint; if not, near-duplicate donors would mimic matching. Also report the share of targets whose neighbourhood boundary is set by key ties rather than speed.

## 4. Inference, cost and recommendation

**Forecasting uncertainty.** At most: the per-frame marginal residual shape from speed-matched donors changes which legal swap is best under ADE (if Match > 0), or any such shape does (Blind > 0, Match ≈ 0). Nothing follows about calibration, joint trajectory uncertainty, other metrics, or the forecasters' own distributions. Small effects with a small cap are uninformative.

**Model comparison.** The contrasts are within-model, within W's recipe and mask. Supports, κ exposure and menus differ, scenes are shared, and there are five models. So there is no cross-model ranking and no pooling as independent replications. The supplement cannot change who wins F1.

**New claim.** None is needed. One scoped mechanism sentence per model is defensible under a pre-set rule, reported for all five models.

**Cost.** One selection costs swaps × donors × 30 norms.

- With 300 swaps (illustrative), W's step is 1.8×10⁶ norms per window.
- A pooled action at 3,000 donors is 2.7×10⁷, so Cc + P is about 30 W-replays.
- Q^ρ on two supports is 2 W-replays.
- All of it is feasible: hours on CPU if chunked over donors.

If Cc stays, an exact pruning rule is available: J(d) is at least L of d minus the cloud's framewise mean, so swaps beyond the current best can be skipped. Use float64, fixed donor order and a declared tie tolerance.

**Recommendation, to be frozen before outcomes are touched**

1. Compute Q (frozen), M and Q^ρ. Keep Cc as optional and descriptive, with the midpoint rule.
2. Drop P and K.
3. Make Match the primary supplementary quantity, on W's mask and forced.
4. Use the worlds above as unit tests and require 100% replay of W's actions.
5. Report the 101 run separately. Do not difference across runs, since recipes and masks are re-selected.
6. The supplement reads frozen artefacts only and cannot alter arms, tuning or the F-contrasts.

**Keep**

- V(Q) − V(M) as "ranking beyond the same median"
- the gate split and W against abstention
- forced actions, the cap, κ exposure and the paired scene bootstrap
- the sharp-versus-generic null distinction, stated as a limitation of H

**Remove or reword**

- "H is the shape effect of speed"
- "H+K is the total effect of speed-matching"
- "K > 0 means direct correction can also get that part"
- "the full pool makes positive H more demanding" (true only against sampling noise under N0)
- any symmetric "both sides use scenarios" phrasing

**Methods paragraph**

> *Post-first-read mechanism supplement (exploratory; arms, tuning, masks and primary contrasts are frozen and unaffected).* For each model, seed and outer fold where W's recipe has κ=1, and for each support (W's action mask; all eligible windows), we hold fixed p_i, the 201-donor neighbourhood N_i, its framewise median b_i, the centre m_i = p_i + b_i, the legal menu and tie order. We compare three complete actions: Q, W's frozen action; M, the legal swap nearest m_i under L; and Q^ρ, the swap minimising expected ADE over m_i + (e_j − b_ρ(i)), j ∈ N_ρ(i), where ρ(i) is the target half the support ahead of i in the speed ordering of the same cell (ties by the frozen key; ρ fixed during resampling). Q^ρ thus uses an intact library of identical size and provenance, centred on the same median, from a distant speed. We report V(Q) − V(M), Match = ½[V(Q) − V(Q^ρ)], Blind = ½[V(Q) + V(Q^ρ)] − V(M), κ=1 exposure, the share of windows where actions differ, action-distance bounds, and W against abstention where M fails W's gate under W's scenario law. If the error law around m_i does not depend on speed, matched and rotated libraries are exchangeable and Match has zero expectation for forced actions. We call speed-matching of residual shape supported for a model only if the scene-bootstrap interval for Match (paired draws, seeds averaged within scene, 99% for five models) excludes zero with the same sign on both supports. Intervals condition on the fitted policies and libraries. Expected ADE depends only on framewise marginal residual laws, so no statement is made about joint trajectory uncertainty or calibration. The pooled-law action, where shown, is descriptive, and its contrast with Q is not interpreted as an effect of speed.