**Recommendation: keep the primary comparison unchanged, retire the label “center effect” for \(V_{1E}-V_{0R}\), and make the fixed-gate ranking comparison against \(M_1\) the central mechanism diagnostic.** I would not make a factorial interaction the main evidence that distribution-aware ranking helps.

If the paper wants to distinguish local centering from local residual-distribution scoring, I would complete the **\(E\) versus \(Lc\) square**, requiring \((0,E)\) and \((0,Lc)\). Report both orders and the interaction. I would add \((1,R)\) if the paper also wants an order-robust explanation of the raw-pooled-to-local comparison. Otherwise, that potentially expensive cell is optional.

There is also a cheap and, in my view, particularly informative additional control: **localize the already location-adjusted donor residuals \(h\)**. This directly addresses a failure mode of the proposed shape diagnostic that completing the squares alone cannot resolve.

## 1. What the ranking comparison actually measures

Write \(\ell=Lc\), and let \(P\) denote the point mass at zero, so \(d_{iP}=M_i\). Define

\[
Q_{ij}(d)=\mathbb E_{z\sim j}L(m_i+z-d).
\]

Because zero is a geometric median of each residual law, define the excess-risk function

\[
r_j(x)=\mathbb E_j L(z-x)-\mathbb E_jL(z).
\]

Then

\[
Q_{ij}(d)=\mathbb E_jL(z)+r_j(d-m_i),
\qquad 0\le r_j(x)\le L(x).
\]

The lower bound follows from the median property; the upper bound follows from the triangle inequality. For \(P\), \(r_P(x)=L(x)\).

This explains the mechanism rather precisely. The unrestricted optimum is \(m_i\), but the best legal approximation to that optimum under the distributional risk need not be the nearest legal approximation under \(L\). The distribution changes the **cost of departing from the median in different directions and by different amounts**.

Consequently,

\[
Q_{1\ell}(M_1)-Q_{1\ell}(d_{1\ell})\ge 0
\]

is guaranteed by construction. It is not evidence of improved decisions on real targets. The evidence is instead

\[
\boxed{
V_{1\ell}-V_{1P}
=
\overline{A\left[L(u-M_1)-L(u-d_{1\ell})\right]}.
}
\]

Here and below, the bar averages over all eligible scenes.

This is the cleanest existing answer to: *Does distributional ranking help beyond knowing the local median, on the actual selector's menu and approved scenes?*

Your two existing contrasts decompose it exactly:

\[
V_{1\ell}-V_{1P}
=
\underbrace{V_{1E}-V_{1P}}_{\text{shared adjusted distribution vs point}}
+
\underbrace{V_{1\ell}-V_{1E}}_{\text{local vs shared adjusted distribution}}.
\]

Neither an additional center nor an interaction is needed for that particular question.

### A useful bridge to the actual primary comparison

Let \(J_D\) be the performance of the separately tuned direct correction, including its own gate, and let \(W_A(m_1)=\overline{A G(m_1)}\).

Then the primary difference admits the exact accounting

\[
\begin{aligned}
V_{1\ell}-J_D
={}&\underbrace{V_{1\ell}-V_{1P}}_{\text{distributional ranking}}\\
&+\underbrace{V_{1P}-W_A(m_1)}_{\text{nearest-menu constraint vs continuous center}}\\
&+\underbrace{W_A(m_1)-J_D}_{\text{matched selector center/gate vs tuned direct}}.
\end{aligned}
\]

This requires no additional pool scoring. It is an accounting identity, not a replacement for the primary comparison.

It also exposes an important limitation. Under the fitted local law, the unrestricted median weakly dominates every menu action in predicted expected distance. If that law were the true conditional law given everything used for selection, including the menu, this dominance would hold in expectation on real targets too, at the matched gate.

A real advantage for the selector is therefore interesting, but it is not evidence that access to the donor distribution gives the selector privileged predictive information. Menu constraints, estimation error, model misspecification, and gating can all matter.

## 2. The square algebra

For two residual laws \(a,b\), define

\[
\begin{aligned}
C_j&=V_{1j}-V_{0j}, &&\text{center change holding law }j\text{ fixed},\\
D_i(a,b)&=V_{ib}-V_{ia}, &&\text{law change holding center }i\text{ fixed}.
\end{aligned}
\]

The interaction, with my sign convention, is

\[
\boxed{
I_{ab}=C_b-C_a=D_1(a,b)-D_0(a,b).
}
\]

The two orders give

\[
\begin{aligned}
V_{1b}-V_{0a}
&=C_a+D_1(a,b)\\
&=D_0(a,b)+C_b\\
&=C_a+D_0(a,b)+I_{ab}.
\end{aligned}
\]

All three expressions are equal. Do not add the interaction on top of either of the first two complete paths.

A symmetric allocation, if one is wanted, would assign

\[
\frac{C_a+C_b}{2}
\quad\text{and}\quad
\frac{D_0(a,b)+D_1(a,b)}{2}
\]

to center and law respectively. This splits the interaction equally. It is a reporting convention, not an identified causal attribution.

### Which squares are useful?

| Square | New cells needed | Question answered |
|---|---|---|
| \(R\) vs \(E\) | \((1,R),(0,E)\) | Does the effect of moving the center depend on whether pooled residuals have been adjusted for donor-specific locations? |
| \(E\) vs \(\ell\) | \((0,E),(0,\ell)\) | Does replacing a shared adjusted law with the local empirical law help at either center? |
| \(R\) vs \(\ell\) | \((1,R),(0,\ell)\) | How order-dependent is the fixed-gate raw-pooled-to-local difference? |
| \(P\) vs \(\ell\) | \(M_0,(0,\ell)\) | Does the benefit of distributional ranking over nearest-center ranking depend on the center? |
| \(P\) vs \(E\) | \(M_0,(0,E)\) | Does the benefit of shared distributional scoring over point scoring depend on the center? |

The first three squares together require only three additional non-point cells. They are not three independent interaction experiments:

\[
I_{R\ell}=I_{RE}+I_{E\ell}.
\]

In particular, large opposing interactions can cancel in the raw-to-local square.

**The \(R\) versus \(E\) square is not a test of whether locally varying uncertainty helps.** Both columns are shared distributions. It is a test of the consequences of constructing a pooled residual law differently.

The \(E\) versus \(\ell\) square is more directly relevant to the locality question. The \(R\) versus \(\ell\) square is more directly relevant to the operational pooled-versus-local comparison. Neither square by itself answers the primary selector-versus-direct question.

### Why the existing “center effect” is misnamed

Exactly,

\[
V_{1E}-V_{0R}
=C_R+D_1(R,E)
=D_0(R,E)+C_E.
\]

It changes both the center and the residual law.

In fact, adding just \((0,E)\) gives a particularly useful three-step decomposition:

\[
\boxed{
V_{1\ell}-V_{0R}
=
\underbrace{V_{0E}-V_{0R}}_{\text{adjust pooled law}}
+
\underbrace{V_{1E}-V_{0E}}_{\text{move center under }E}
+
\underbrace{V_{1\ell}-V_{1E}}_{\text{use local law at local center}}.
}
\]

This is a reasonable economical path if one additional full-pool cell is affordable.

An even cheaper alternative is to add only \(M_0\):

\[
V_{1\ell}-V_{0R}
=
\underbrace{V_{1P}-V_{0P}}_{\text{move point center}}
+
\underbrace{(V_{1\ell}-V_{1P})}_{\text{local ranking premium}}
-
\underbrace{(V_{0R}-V_{0P})}_{\text{raw ranking premium}}.
\]

That gives a genuine point-center contrast and the two ranking premiums, although it does not separate the different nondegenerate residual laws at a common center.

## 3. Gate accounting

Your proposed accounting is correct.

Let \(G_1=G(d_{1\ell})\) and \(G_0=G(d_{0R})\). The actual policy difference is

\[
\begin{aligned}
J_{\mathrm{local}}-J_{\mathrm{raw}}
&=\overline{AG_1-BG_0}\\
&=\underbrace{\overline{A(G_1-G_0)}}_{V_{1\ell}-V_{0R}}
+\underbrace{\overline{(A-B)G_0}}_{K}.
\end{aligned}
\]

The gate term is

\[
K=
\overline{\mathbf 1_{\{A=1,B=0\}}G_0}
-
\overline{\mathbf 1_{\{A=0,B=1\}}G_0}.
\]

Its sign is not predetermined. For example, it is positive if the local gate suppresses scenes on which the raw action would lose, all else equal.

The alternative order is also exact:

\[
J_{\mathrm{local}}-J_{\mathrm{raw}}
=\overline{B(G_1-G_0)}+\overline{(A-B)G_1}.
\]

Thus even the allocation to gate versus ranking is order-dependent. Using \(A\) throughout is defensible because it answers a precise question about the actual local policy's decisions. It is not an evaluation of independently gated alternative policies.

Implementation details matter:

- Compute the forced raw action wherever needed, including \(A=1,B=0\).
- Retain the \(A=0,B=1\) scenes in the gate accounting.
- Keep the all-eligible denominator.
- Do not describe \(B\) as a separately optimized pooled gate just because it uses the same numerical threshold.

## 4. The toy is a counterexample to a center-only explanation

Let the cluster displacement be \(s\in\{-1,0,1\}\), and denote the two actions by

\[
X=m_1+(1,0),\qquad Y=m_1+(0,0.8).
\]

Here \(m_0=(4,0)\), \(m_1=(4+s,0)\), and

\[
R=\tfrac13(\delta_{(-1,0)}+\delta_{(0,0)}+\delta_{(1,0)}),
\qquad E=\ell=P.
\]

At the local center,

\[
Q_{1R}(X)=1,\qquad
Q_{1R}(Y)=\frac{0.8+2\sqrt{1.64}}{3}\approx1.1204.
\]

Thus the raw residual law prefers \(X\), even though the point law prefers \(Y\).

At the pooled center, for \(s=\pm1\),

\[
Q_{0R}(Y)=\frac{0.8+\sqrt{1.64}+\sqrt{4.64}}{3}\approx1.4116,
\]

whereas \(Q_{0R}(X)\) is \(2/3\) for \(s=-1\) and \(2\) for \(s=1\).

The resulting actions are:

| Cluster \(s\) | \(0R\) | \(1R\) | \(0E=0\ell=0P\) | \(1E=1\ell=1P\) |
|---:|:---:|:---:|:---:|:---:|
| \(-1\) | X | X | X | Y |
| \(0\) | X | X | Y | Y |
| \(+1\) | Y | X | Y | Y |

Since the true target is \(m_1\), \(Y\) always has \(0.2\) more realized gain than \(X\).

For equally weighted evaluation clusters, the values are

\[
\begin{array}{c|ccc}
& R&E&\ell\\ \hline
0&46/15&47/15&47/15\\
1&45/15&48/15&48/15
\end{array}
\]

Therefore,

\[
\begin{aligned}
C_R&=-1/15,\\
C_E=C_\ell&=+1/15,\\
D_0(R,E)&=1/15,\\
D_1(R,E)&=1/5,\\
I_{RE}=I_{R\ell}&=2/15.
\end{aligned}
\]

The purported center effect is

\[
V_{1E}-V_{0R}=2/15.
\]

But moving the center to the **true target** actually makes performance worse if \(R\) is kept fixed. Moving it under \(E\) makes performance better. The symmetric center allocation is zero.

Moreover,

\[
V_{1\ell}-V_{1P}=0,\qquad
V_{1\ell}-V_{1E}=0.
\]

There is no benefit at all from local distributional ranking over the local point center in this example, despite a positive local-versus-raw comparison.

There is also no within-cluster residual spread whatsoever. The substantial interaction arises because \(R\) contains variation in locations across clusters, and the legal menu responds to that variation. Scaling the example scales the interaction without introducing any within-cluster uncertainty.

## 5. A sharper control for the local-law interpretation

There is an asymmetry in the proposed construction:

- \(E\) pools residuals after subtracting a donor-specific estimated center.
- \(\ell\) uses raw local residuals after subtracting one center for the entire target neighborhood.

These need not agree even if the true conditional noise law is constant.

I would add the following diagnostic law, using the already computed \(h_j\):

\[
H_x=k\left(h_{N_x}-\operatorname{med}(h_{N_x})\right),
\]

where \(N_x\) is the target's existing set of 201 neighbors. Score it at \(m_1\) with the same gate \(A\).

This gives

\[
\boxed{
V_{1\ell}-V_{1E}
=
\underbrace{V_{1H}-V_{1E}}_{\text{localize the same adjusted residuals}}
+
\underbrace{V_{1\ell}-V_{1H}}_{\text{restore the raw local residual construction}}.
}
\]

This costs one additional 201-donor scoring pass, not another full-pool pass.

It is not a perfect estimator of latent conditional noise. But it distinguishes two mechanisms that the existing \(E\)-to-\(\ell\) contrast combines.

### Counterexample A: abrupt location change, common noise

Use a single spatial coordinate, \(p=4,\ k=1\).

- There are 201 low-speed donors with residual zero and 202 high-speed donors with residual \(2\).
- Donors' own neighborhoods have the correct within-group median.
- A target near the speed boundary has 101 low and 100 high donors in its neighborhood.
- Its true residual is zero, so \(u=4\).
- The legal actions are \(3\) and \(6\).

Such neighborhoods are possible with two separated groups whose boundary-facing speeds are arranged appropriately.

Then

\[
m_0=6,\qquad m_1=4,\qquad E=H=P,
\]

but

\[
\ell=\frac{101}{201}\delta_0+\frac{100}{201}\delta_2.
\]

At \(m_1\), the point law chooses \(3\). The local empirical law gives

\[
Q_{1\ell}(3)=\frac{401}{201},\qquad
Q_{1\ell}(6)=\frac{202}{201},
\]

and therefore chooses \(6\).

At \(m_0\), both laws choose \(6\). With both gates active,

\[
D_0(E,\ell)=0,\qquad D_1(E,\ell)=-1,\qquad I_{E\ell}=-1.
\]

This is a large interaction in the supposedly cleaner \(E\)-versus-\(\ell\) square, despite the true within-speed noise being identically zero. Small common bounded noise can be added without changing the strict ranking choices.

The extra control correctly localizes the discrepancy:

\[
V_{1H}-V_{1E}=0,\qquad V_{1\ell}-V_{1H}=-1.
\]

The change arose from mixing different locations inside the finite neighborhood, not from a change in conditional noise.

### Counterexample B: speed-dependent skew, zero interaction

Use three separated speed groups of 201 donors each. In the first group the residual law is

\[
F_+=\tfrac23\delta_0+\tfrac13\delta_2,
\]

and in each of the other two groups it is

\[
F_-=\tfrac23\delta_0+\tfrac13\delta_{-2}.
\]

These probabilities correspond to 134 and 67 donors. Every group has median zero and the same distribution of absolute centered residuals.

Consider evaluation targets from the first group, again with \(p=4\) and menu \(\{3,6\}\). Now \(m_0=m_1=4\), and

\[
E=R=\tfrac29\delta_{-2}+\tfrac23\delta_0+\tfrac19\delta_2.
\]

The shared law gives risks \(11/9\) and \(20/9\) for actions \(3\) and \(6\), respectively. It chooses \(3\).

The local law gives risks \(5/3\) and \(4/3\). It chooses \(6\).

If the true conditional law is \(F_+\) around \(p\), the expected realized benefit of local scoring is \(1/3\). Nevertheless,

\[
D_0(E,\ell)=D_1(E,\ell)=1/3,\qquad I_{E\ell}=0.
\]

Here \(H=\ell\), so the proposed extra control attributes the entire difference to localizing the adjusted donors.

**A zero interaction has hidden a genuine and potentially large ranking benefit.**

There is an even stronger control calculation. Shift the locations of the two negative-skew groups up by \(2\), leaving their centered residual laws unchanged. Now the pooled median becomes \(2\), so \(m_0=6\). The adjusted law \(E\), target law \(\ell\), target center \(m_1\), target outcomes and target menu are all unchanged.

At \(m_0=6\), both laws choose \(6\). Consequently the interaction changes from zero to \(1/3\), although nothing about the target's centered predictive uncertainty has changed.

### Zero interaction can also hide opposing main effects

For a two-frame construction, take the Cartesian-product menu with choices \(3,6\) at each frame.

- At frame one, use deterministic residuals \(0,2,2\) in the three groups, with the first group as target.
- At frame two, use the original unshifted skew example.
- Take the realized target \(u=(4,4)\), interpreting these as scalar positions at the two frames.

The first frame contributes a center benefit of \(1\) under both \(E\) and \(\ell\). The second contributes a law loss of \(1\) at both centers. Averaging frames,

\[
C_E=C_\ell=1/2,\qquad
D_0(E,\ell)=D_1(E,\ell)=-1/2.
\]

Both the interaction and the endpoint performance difference are zero. Neither underlying contrast is small.

Aggregate interactions can additionally vanish through cancellation of large positive and negative scene-level interactions.

## 6. What the interaction does and does not identify

A positive \(I_{ab}\) means that the measured benefit of switching from \(a\) to \(b\) is greater at center 1 than at center 0. It need not mean either benefit is positive. A negative interaction has the analogous interpretation.

It does **not** identify changing predictive uncertainty, heteroskedasticity, improved calibration, or a causal interaction between location and noise.

There are several reasons.

1. **Discrete menu geometry.** Small score changes can switch the selected action across a near tie, producing a large realized difference.
2. **The target enters the performance interaction.** The same predictions and actions can produce a different interaction when the realized future changes.
3. **Zero median does not imply equal means, spreads, skewness, or tails.** Changing laws at fixed geometric median is not a pure variance manipulation.
4. **The decision only observes certain functionals of the law.** In particular, expected \(L\) depends on the framewise 2D marginal distributions, not the temporal dependence between frames. Keeping donor trajectories intact is sensible, but this objective cannot establish that exploiting their joint temporal dependence caused a gain.
5. **The gate selects the population contributing nonzero contrasts.** That is intentional here, but it limits the interpretation.

An exact implementation falsification is to copy the same residual law into both columns. Then both law effects and the interaction must be identically zero, up to numerical tolerance. If the centers are also identical, all center effects must vanish. At \(k=0\), every proposed law and center collapses to the point baseline.

These are useful unit tests, not merely expected tendencies.

## 7. Finite-donor effects are a real identification problem

The empirical construction has an important cancellation:

\[
m_1+\ell=p+k e_{\mathrm{local}},
\qquad
m_0+R=p+k e.
\]

The actual local and raw ensembles do not separately suffer an error from subtracting and then adding their own estimated median. The crossed distributions generally do not enjoy that cancellation.

There are further differences:

- The local law has 201 donors, whereas the shared laws may have many more.
- Each \(h_j\) uses an estimated neighborhood median. Self-inclusion, if present, can shrink residuals; independent median estimation error can instead broaden them.
- Overlapping neighborhoods make adjusted residuals dependent.
- The target median estimate, local residual law and gate are statistically coupled.
- A speed neighborhood may contain multiple conditional locations, as in the step example.

Even under an invariant true noise law, these features can generate nonzero law effects and interactions.

There is also ordinary optimization bias. For empirical risks,

\[
\mathbb E\left[\min_d\widehat Q(d)\right]
\leq
\min_d\mathbb E[\widehat Q(d)].
\]

A noisy small ensemble can appear particularly good under its own empirical objective while selecting worse actions on independent targets.

For example, if \(m_1+E\) really were the true conditional law, then conditional on all selection inputs,

\[
\mathbb E\!\left[A(G(d_{1\ell})-G(d_{1E}))\right]
=
A\left[Q_{1E}(d_{1E})-Q_{1E}(d_{1\ell})\right]\leq0.
\]

Thus sampling a local law instead of using the true shared law cannot create an expected decision advantage in that idealized null.

### An optional size-matched control

If finite-ensemble size is a serious concern, repeatedly draw 201 complete \(h\)-trajectories from the shared pool without speed matching, recenter each draw, and score at \(m_1\) with \(A\) fixed.

Let \(\widetilde V_{1E_{201}}\) be the average of the resulting **policy values**, not the value of a policy obtained by averaging all the scores before taking the minimum.

Then

\[
\begin{aligned}
V_{1\ell}-V_{1E}
={}&(V_{1\ell}-V_{1H})\\
&+(V_{1H}-\widetilde V_{1E_{201}})\\
&+(\widetilde V_{1E_{201}}-V_{1E}).
\end{aligned}
\]

This distinguishes residual construction, speed localization among size-matched adjusted donors, and the effect of using a smaller shared empirical distribution.

It is a sensitivity analysis, not an unbiased correction for all finite-donor effects. In particular, drawing adjusted donors does not reproduce all the dependencies of an actual speed neighborhood. I would simply predefine this calculation if needed, without tuning against the held-out outcomes.

## 8. More informative reporting at lower computational cost

### Report action switches, not just cell averages

For any fixed-center law contrast,

\[
D_i(a,b)=
\overline{
A\mathbf 1_{\{d_{ia}\ne d_{ib}\}}
\left[L(u-d_{ia})-L(u-d_{ib})\right]
}.
\]

This can be reported as the product of:

- the fraction of all eligible scenes on which the gate approves and the actions differ;
- the mean realized improvement on those switches.

Also report the frequency and magnitude of harmful switches. A small mean can result from almost no changed actions, or from many consequential changes that cancel.

A useful exact bound is

\[
|G(d')-G(d)|\leq L(d'-d).
\]

In particular, if the actual local and point rankings always select the same displacement on approved scenes, the distributional ranking explanation is ruled out exactly, regardless of any other interaction.

### Avoid unnecessary full-pool scoring

For the new center under an existing law, let

\[
\delta=L(m_1-m_0).
\]

The triangle inequality gives

\[
|Q_{1j}(d)-Q_{0j}(d)|\leq\delta
\]

for every candidate.

Suppose the old-row winner is \(d^*\). Any candidate satisfying

\[
Q_{\mathrm{old},j}(d)-Q_{\mathrm{old},j}(d^*)>2\delta
\]

cannot beat \(d^*\) at the new center. It can be pruned exactly.

This is especially useful for computing \((0,E)\) from cached \((1,E)\) scores or \((1,R)\) from cached \((0,R)\) scores. If the winning margin exceeds \(2\delta\), no new pool scoring is necessary for that scene. Preserve equality cases for deterministic tie handling.

Also:

- Skip new fixed-\(A\) diagnostic scoring when \(A=0\).
- Reuse results when the centers coincide.
- Do not recompute no-op scores for new cells whose gates are not being evaluated.
- Keep the full menu among uncertified candidates. Rescoring only previously observed winners is not an exact substitute. The positive-speed cluster in the toy already illustrates the danger: the missing \(1R\) winner is absent from all the currently scored winners in that cluster.

## 9. Statistical reporting and the five predictors

I would report, for each frozen predictor separately:

- All eligible scene count, \(A\) and \(B\) coverage, and gate disagreement counts.
- Actual selector versus direct as the primary result.
- Actual selector versus raw pooled, split into fixed-\(A\) and gate terms.
- Fixed-\(A\) ranking versus \(M_1\), and its two existing components.
- Simple effects from any completed square, including both orders and the interaction.
- Switch rates and realized gains on switches.

Use paired scene-level contributions for uncertainty intervals. For an interaction, bootstrap or otherwise analyze the actual per-scene difference-in-differences, not the difference between two independently computed significance tests. Resample at the highest relevant independent scene, sequence or acquisition cluster if observations share underlying histories.

With the predictors, donors, tuning and thresholds frozen, such intervals primarily describe held-out target variation conditional on the fitted pipeline. They do not automatically include training, residual-estimation or tuning uncertainty.

**I would not treat the five predictors as five independent replications of a general scientific effect.** They are five fixed fitted systems, potentially with different menus, multipliers, gates, residual quality and eligible populations.

A descriptive cross-model table is warranted. A formal comparison of fixed predictors can also be warranted on a clearly defined common target population, with joint resampling of shared scene IDs to preserve covariance. Comparing effects on different scene populations confounds model differences with case mix.

I would not make a regression, correlation, or generalization claim about how architecture or baseline quality determines the interaction based on five partly overlapping predictors.

## 10. What would change my recommendation?

I would distinguish four evidentiary thresholds.

**1. Evidence that distributional ranking helps.**  
A practically meaningful positive paired contrast

\[
V_{1\ell}-V_{1P}>0
\]

supports this claim at the actual selector's settings and gate. A positive interaction is neither necessary nor sufficient.

**2. Evidence that ranking is important to the primary advantage.**  
The particularly informative crossover is

\[
\boxed{V_{1P}\leq J_D<V_{1\ell}.}
\]

If supported with adequate paired precision, that says replacing the ranking by nearest-center ranking removes the observed advantage over the tuned direct comparator, under the frozen gate. If \(V_{1P}\) already beats \(J_D\), distributional ranking may contribute, but it is not necessary for the observed advantage under this substitution.

**3. Evidence specifically favoring localized residual scoring.**  
I would want a positive \(V_{1\ell}-V_{1E}\), and preferably evidence that \(V_{1H}-V_{1E}\) remains positive under the size-matched control. If instead the entire difference comes from \(V_{1\ell}-V_{1H}\), I would be much more cautious about describing it as exploiting speed-dependent uncertainty. The abrupt-change counterexample explains why.

**4. Evidence supporting the old center attribution.**  
At the value level, the old diagonal equals \(C_R\) precisely when \(D_1(R,E)=0\), and it equals \(C_E\) precisely when \(D_0(R,E)=0\). To defend it as approximately a center contrast independent of order, I would require **both** law contrasts to be practically negligible, with suitably tight equivalence intervals. A nonsignificant or even exactly zero interaction alone is insufficient.

None of these results would change the primary comparison, and no performance interaction alone would make me accept a claim that changes in predictive uncertainty have been identified.

**My preferred paper package** is therefore the existing primary and secondary comparisons, the matched ranking-versus-point accounting, the gate decomposition, the inexpensive \(H\) control, and—if a center-versus-local-law attribution is important—the completed \(E\)-versus-\(\ell\) square. Complete the remaining raw-law square if the paper intends to make stronger claims about the raw-to-local transition. That is a focused, falsifiable audit of decision behavior rather than an attempt to infer a latent uncertainty mechanism from a performance interaction.