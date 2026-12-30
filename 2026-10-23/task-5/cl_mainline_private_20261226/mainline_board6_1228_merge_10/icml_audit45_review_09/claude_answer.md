## Recommendation

Yes, compute both orders and the interaction, but in a different square from the one your labels currently live in, and treat the interaction as a path-dependence check rather than a finding.

1. Stop calling V_1E − V_0R a "center effect". It changes center and law together, and in your toy a both-orders average makes it entirely a law effect.
2. Add two nearly free cells: M0 (nearest legal replacement to m0) and (0,Lc). With M1 and (1,Lc) they complete the square {m0, m1} × {point, Lc}, whose factors match the paper's question.
3. Keep the fixed-center ladder M1 → (1,E) → (1,Lc) as the primary audit, with a size-matched control for the E → Lc step.
4. Compute (1,R) only on scenes flagged by an exact margin test (below), and skip (0,E).
5. Do not read any interaction in V as a change in predictive uncertainty.

## Algebra check

- **Corner cells.** m0 + R = p + k·e_pool and m1 + Lc = p + k·e_local. So (0,R) and (1,Lc) are the raw clouds, and every other cell is a re-centered hybrid.
- **Gate identity.** Your formula is correct, but it is one of two orders. The other is avg[B·(G(d_1Lc) − G(d_0R))] + avg[(A−B)·G(d_1Lc)], and they differ by avg[(A−B)·(G(d_1Lc) − G(d_0R))].
- **Order-free version.** Split scenes by (A,B). The difference is the average of (g_1Lc − g_0R) where both act, plus g_1Lc where only A acts, minus g_0R where only B acts. This uses only actions a policy actually takes, so report it first.
- **Two orders.** For laws a and b, write C|ℓ = V_1ℓ − V_0ℓ and S|c = V_cb − V_ca. Then V_1b − V_0a = C|a + S|1 = S|0 + C|b, and I = C|b − C|a = S|1 − S|0.
- **Ladders.** V_1Lc − V_M1 = (V_1Lc − V_1E) + (V_1E − V_M1) holds only if M1 is scored under gate A. This ladder and (0,R) → (1,E) → (1,Lc) share a rung and must not be added together.
- **Direct correction.** The loss separates over frames and every law has zero framewise median, so the unrestricted minimizer is m_i for any of R, E, Lc. If the direct correction sees the same local donors, its ungated action is m1 up to its own multiplier. Two consequences follow:
  - The law can only matter through the discreteness of the menu (and the gate).
  - Localizing the center is common to both arms of the main comparison, so it cannot explain selector minus direct.
- **Marginals only.** The score is an average over frames of E|d_t − m_t − r_t|, so only the framewise 2-D marginals of a law are ever used.
- **Center shift.** S_1ℓ(d) = S_0ℓ(d − Δ) with Δ = m1 − m0 = k(med(local) − med(pool)). L is a norm, so |S_1ℓ(d) − S_0ℓ(d)| ≤ L(Δ).

## Toy

Write a = m1+(1,0) and b = m1+(0,0.8). Then u = (4+c, 0), G(a) = 3+c and G(b) = 3.2+c, so b is better by 0.2 everywhere. Here E = Lc = point mass. Under a point at m1 the scores are a: 1, b: 0.8. Under R at m1 they are a: (2+1+0)/3 = 1, b: (1.281+0.8+1.281)/3 = 1.120.

| Cell | c=−1 | c=0 | c=+1 | V |
|---|---|---|---|---|
| (0,R) | a | a | b | 46/15 |
| (0,E) = (0,Lc) = M0 | a | b | b | 47/15 |
| (1,R) | a | a | a | 45/15 |
| (1,E) = (1,Lc) = M1 | b | b | b | 48/15 |

Predicted improvements are 2.2, 3.2, 4.2 for A and 3.33, 3.00, 2.59 for B. Both gates fire for any threshold below 2.2, so the gate term is 0.

- **The label fails.** The reported "center effect" is 2/15. Holding the law fixed, the center move is −1/15 under R and +1/15 under E, Lc or point. The law move R → E is +1/15 at m0 and +3/15 at m1. So I = 2/15, the whole total, and the both-orders average is center 0, law 2/15.
- **No center move, yet an effect.** In the middle cluster m0 = m1, yet it supplies half of the "center effect" (+0.2 per scene).
- **Large interaction with no change in local spread.** Local spread is zero in every scene and E ≡ Lc. The interaction comes from R carrying between-cluster location spread.
- **Sign reversal.** Under R, moving to the exactly correct center lowers realized gain. C|R < 0 does not mean the local center is worse, because (1,R) double-counts location spread.
- **Zero interaction hiding effects.** In the middle cluster alone, I = 0 while the law effect is the full 0.2 per scene. Adding mirrored scenes with u = m1+(1/3,0) reverses every contrast (L(u−b) = 13/15, L(u−a) = 10/15, so a wins by 0.2). A 50/50 mix has aggregate I = 0 with |I| = 0.2 in two thirds of scenes.

The four V values make a good unit test for the implementation.

## Which squares and cells

| Center × law | New cells | Cost | Verdict |
|---|---|---|---|
| {point, Lc} | M0, (0,Lc) | 1 and 201 residuals | Primary. Gives add-one-in and leave-one-out effects of "local location" and "distributional ranking", plus I. |
| m1 ladder: point → E → Lc | size-matched E | 201 | Primary for "why does ranking with a distribution help". Same p, menu and pool on every rung, so no new information enters. |
| {R, Lc} | (0,Lc), (1,R) | pool, flagged scenes only | Secondary: accounts for actual vs raw pooled. The law factor is "donor set after re-centering", not "shape". |
| {R, E} | (0,E), (1,R) | two pool cells | Not needed. Both hybrids are incoherent models, and a large I is guaranteed whenever location varies with speed. |
| {E, Lc} at m0 | (0,E) | pool | Not a paper question. |

Keep (0,R) → (1,E) → (1,Lc) as a ladder of coherent models, with the first step renamed "localizing location (center plus removal of between-speed spread from the law)".

## Cheaper and sharper

- **Low-Δ placebo (no new scoring).** A fixed-law center effect is exactly zero in any scene whose top-two margin exceeds 2L(Δ). Bin scenes by L(Δ) and tabulate contributions to V_1E − V_0R. Anything in the lowest bin is law, not center.
- **Margin certificate (exact).** If per-candidate (0,R) scores were kept, (1,R) can differ from (0,R) only where the top-two margin is at most 2L(Δ). Only candidates within 2L(Δ) of the best need rescoring, and only where A = 1.
- **R vs E bound.** Pairing each donor with itself gives |S_R(d) − S_E(d)| ≤ H = k·avg_j L(ν_j − med(pool) + med(h)), where ν_j is donor j's neighbor median. H is one number per fold, and a margin above 2H certifies identical actions. In the toy H = 2/3 against a margin of 0.2.
- **Switch table.** For each A = 1 scene, record the four chosen actions and classify the pattern (same, center-only, law-only, needs both, compensating). This survives cancellation, which averages do not.
- **Bridge to the main comparison.** Let V_D1 = avg[A·G(m1)], which costs one loss evaluation per scene. Then selector − direct = (V_1Lc − V_M1) + (V_M1 − V_D1) + (V_D1 − direct as tuned).
  - The first term is ranking beyond nearest-to-center.
  - The second is menu snapping, bounded below by −avg[A·L(m1 − d_M1)]. This is where menu information could sit, and the borrowed menu is its control.
  - The third is the tuning and gate residual.

## Gate and signs

- In scenes with A = 1 and B = 0, V_0R scores an action no policy takes.
- Gate A forces hybrids to act even where their own score prefers no-op, which penalizes center-0 cells. Report the share of A = 1 scenes where each cell's own predicted improvement is below the threshold, and own-gate values as a sensitivity check.
- The threshold was learned on the (1,Lc) score scale, so "raw pooled at the selector's settings" is not the old selector. Per-component gate attribution is not identified without retuning.
- Scenes with A = 0 are structural zeros, not evidence of no effect.
- No term is sign-constrained. Every hybrid runs at a k and threshold tuned for (1,Lc), which tilts each contrast toward the actual cell.

## Finite-donor bias and controls

- **Sample size.** Lc has 201 points; E and R have the whole pool. Under Lc, score differences have sampling sd up to L(d−d′)/√201, about 7% of candidate separation. Near-ties get misranked and the max over the menu makes the gate optimistic. In a constant-law world V_1Lc − V_1E is non-positive in expectation.
- **Size-matched control.** Use a seeded 201-donor subsample of E, re-centered at its own median. Then V_1Lc − V_1E splits into a locality part and a sample-size part.
- **Straddling.** Lc absorbs within-window location variation as spread, just as R does globally. In a 1-D Gaussian sketch, 25% wrong-side donors displace the median by 0.43σ and leave a 25% phantom mode. E is nearly immune, since only about 200 donors have straddling windows.
- **Straddle stratifier.** Stratify the "shape" contrast by L(med(upper-speed half of window) − med(lower half)). An effect concentrated at high values is location smear, not shape.
- **Constant-law null.** Replace u by m1 plus a draw from E and rerun the accounting. "Local shape" must come out non-positive. The R-square interaction under this null shows how much interaction location heterogeneity alone generates with your real menus.
- **Abrupt-change world.** After these controls, expect Lc ≈ E away from the change, a large I in the R squares, and a clean center effect in the point/Lc square.
- **Skew world.** Here Δ ≈ 0 and R ≈ E, so center effects and interactions are near zero and the whole effect sits in Lc vs E.

## Does a performance interaction identify predictive uncertainty?

No. The toy shows a large I with no change in local spread.

Conversely, for a single (or repeated) frame, any rotation-symmetric law ranks candidates exactly as the point mass does, because E|y − r| is convex and radial and so nondecreasing in |y|. Spread magnitude then only moves the gate score, which the common gate A removes.

V contrasts respond to anisotropy, skew, multimodality and per-frame spread differences that reweight frames. If you want a claim about uncertainty, score the laws directly with a proper score such as the energy score, which needs neither menu nor gate.

## Reporting

- Use paired scene-level contrasts including zeros, with a bootstrap clustered at the recording level, stated as conditional on the trained model and pool.
- For each contrast give n, n with A = 1, n switched, the mean among switchers and win/loss counts.
- Give both orders and I with intervals. Avoid percentage shares when signs mix (in the toy, "center" is −50% or +50%).
- Claim additivity only against a pre-declared equivalence margin.
- Report per fold, with k, the distribution of L(Δ) and the near-tie rate.
- Pre-specify one primary audit contrast, V_1Lc − V_M1. The rest are descriptive.

## Cross-model comparison

It is warranted only as descriptive replication. Each predictor has its own k, threshold, gate set and menus, so the contrasts are different estimands. Shared scenes make the five results dependent, and five models cannot support a ranking or a trend.

If you show it, restrict between-model statements to shared scenes, resample scenes jointly across models, and do not present "5 of 5" as significance.

## What a skeptical reviewer would accept, and what stays unidentified

A reviewer should accept this package:

- exact telescoping identities with honest labels;
- both orders where "center" or "law" is named;
- the placebo, size-matched and null controls;
- switch tables;
- wording such as "re-ranking with X instead of Y changes realized gain by…".

These remain unidentified:

- unique center/law shares when I ≠ 0;
- the gate channel per component;
- what separately tuned variants would achieve;
- local shape versus sub-window location drift;
- why the menu helps;
- anything causal about speed.

## What would change my recommendation

- **Center inert.** Suppose the certificate bounds fixed-law center switching below the bootstrap half-width of the total. Then drop the factorial and label (0,R) → (1,E) a law change.
- **Orders agree.** Suppose C|R and C|Lc share a sign in every fold, I sits inside the equivalence margin, and the low-Δ bin contributes nothing. Then a single order and the word "center" are fine.
- **No ranking effect.** Suppose V_1Lc − V_M1 is indistinguishable from zero with few switches. Then no square is worth reporting, and the bridge is the result.