**Recommendation: retain the foldwise cone audit, but change both its mathematical definition and its evidential status.** It can establish a genuinely stronger result than projection at no action. However, the proposed positive-sign interpretation is not generally correct, the numerical tolerance does not certify a direction, and ordinary percentile inference for the optimized direction can fail extremely badly even with exact, smooth, interior optimization.

There is also a useful asymmetry: the strong comparator's **one-sided win test** is substantially more defensible than the direction test. In fact, the already-computed foldwise oracle permits a stronger version of that comparison.

## 1. What the geometry actually establishes

All statements in this section concern the given weighted sample, with predictions, gates and actions held fixed. Scalar examples below embed into planar trajectories by using one coordinate and repeating frames. Unused cheap columns can be zero.

### Fixed base and fixed direction

For base correction \(p\), residual \(r=u-p\), and proposed displacement \(d\), define

\[
n_i=\begin{cases}r_i/\|r_i\|&r_i\ne0,\\0&r_i=0,\end{cases}
\qquad
P=\langle n,d\rangle,\qquad
N=\sum_{r_i=0}w_i\|d_i\|.
\]

The proposed decomposition is valid:

\[
\begin{aligned}
J(r)-J(r-d)&=P-C,\\
C&=\sum_iw_i\big(\|r_i-d_i\|-\|r_i\|+n_i^\top d_i\big)
\ge N\ge0.
\end{aligned}
\]

Report \(J(d)\) as displacement. The actual forward and reverse **benefit** slopes are respectively

\[
D_+(r,d)=P-N,\qquad D_+(r,-d)=-P-N.
\]

Indeed these follow by differentiating the individual lengths from the right, including the zero frames. For \(t\ge0\),

\[
J(r)-J(r-td)\le tD_+(r,d).
\]

The benefit is concave in \(t\) and zero at zero. Consequently \(D_+>0\) is necessary and sufficient for improvement at *some* positive step, not necessarily at the unit step. For example \(r=0.01,d=1\) has slope 1 but unit-step gain \(-0.98\) mm.

Use these formulas at the reference, \(b\), and any specified fixed cheap policy. Reverse steps need not be executable policies.

Three individual cheap slopes are inadequate. Besides overstepping an existing coefficient, there can be a joint improvement at a kink: take equal-weight rows \(u=(0,1)\), base zero, and cheap columns \((1,1),(-1,1)\). Both forward slopes are zero, but half of each column fits \(u\) exactly.

### The correct optimized direction

For either cone \(K\), write

\[
\begin{aligned}
R(t)&=\min_{x\in K}J(u-x-tS),\qquad R=R(0),\\
\mathcal D&=\{z:\ \|z_i\|\le1,\ \langle z,X_j\rangle\le0
                    \text{ for every expanded cone generator }X_j\},\\
\mathcal Z&=\{z\in\mathcal D:\langle z,u\rangle=R\}.
\end{aligned}
\]

The generators here include the appropriate group masks. Then

\[
R(t)=\max_{z\in\mathcal D}\langle z,u-tS\rangle.
\]

**Justification.** The finitely generated cone is closed; a minimizing fitted field exists even if its coefficients are nonunique. At an optimum \(x^\star\), convex optimality supplies a residual subgradient \(z\) satisfying
\(\langle z,y-x^\star\rangle\le0\) for every \(y\in K\). Taking \(y=0,2x^\star\) gives complementarity, and hence polarity. Thus

\[
\langle z,u\rangle
=\langle z,u-x^\star\rangle
=J(u-x^\star).
\]

Conversely, every dual-feasible pairing is a lower bound on the primal minimum. The same argument applies at \(u-tS\).

Every optimal dual supports **every** optimal primal field. On nonzero residual rows its value is forced to be the unit residual. On zero rows, unit-ball membership alone is insufficient: the choices must jointly satisfy optimality.

For any \(z\in\mathcal Z\), set \(A(z)=\langle z,S\rangle\). The proposed upper bound is correct:

\[
\boxed{
R-J(u-x-tS)\le\langle z,x\rangle+tA(z)\le tA(z)
}
\qquad(x\in K,\ t\ge0).
\]

But the sharp forward direction statistic is

\[
\boxed{
m=\min_{z\in\mathcal Z} A(z),\qquad
M=\max_{z\in\mathcal Z} A(z).
}
\]

Specifically, for \(G(t)=R-R(t)\),

\[
G'(0+)=m,\qquad
\lim_{t\downarrow0}\frac{G(-t)}t=-M.
\]

To check the first equality, the upper bound gives \(G(t)/t\le m\). If \(z_t\) maximizes the dual at \(t\), then \(G(t)/t\ge A(z_t)\); by compactness every limiting \(z_t\) as \(t\downarrow0\) is optimal at zero. This proves equality. The reverse result follows by replacing \(S\) by \(-S\).

The exact conclusions are:

- **Any** optimal dual with \(A(z)\le0\) rules out improvement over \(R\) at every common nonnegative multiplier, even allowing cheap refitting.
- **\(m>0\)** is necessary and sufficient for a strict improvement over \(R\) at some common multiplier, allowing cheap refitting. In fact, all sufficiently small positive multipliers work with suitable cheap coefficients.
- A single positive \(A(z)\) is not generally sufficient.
- The unit-step improvement over \(R\) is at most \(m\), but need not be positive.
- If the cheap field is held at a particular \(x^\star\), the necessary and sufficient statistic is \(D_+(u-x^\star,S)\), which can be strictly smaller than \(m\).
- If all residual rows receiving nonzero \(S_i\) are nonzero at that optimum, these two statistics agree and the dual ambiguity is immaterial.

At \(K=\{0\}\), the sharp statistic is exactly \(P-N\), recovering and sharpening the elementary projection inequality.

**Two counterexamples to the proposed reading.**

1. Equal weights, \(K=\{0\},u=(1,0),S=(1,2)\). The optimal dual \(z=(1,0)\) gives \(A=0.5\), but the true slope is \(-0.5\). No positive step helps. Restricting the verbal interpretation to nonzero-error frames does not establish a gain on the specified support.

2. Weights \((3/4,1/4)\), \(X=(1,1),u=(1,2),S=(1,2)\). The unique optimal cheap coefficient is 1. Holding it fixed gives slope \(0.5-0.75=-0.25\). Yet changing the cheap coefficient to \(1-t\) gives loss \((1-t)/4\) for small \(t>0\), and \(m=0.25\). The improvement requires cheap reallocation.

Nonuniqueness of the fitted field can matter for fixed-step claims too. In the second example with equal weights, every cheap coefficient in \([1,2]\) is optimal; the fixed forward slopes at the endpoints are \(0.5\) and \(-1.5\).

### Reweighting and block multipliers

A useful additional bound, for every optimal dual, is

\[
A(z)\le \inf_{y\in K}J(S-y).
\]

This follows from \(\langle z,S\rangle=\langle z,S-y\rangle+\langle z,y\rangle\le J(S-y)\). Thus even **approximate** cheap reproducibility limits the positive marginal value and unit-step improvement. Exact membership \(S\in K\) rules out both.

For \(K_F\), let \(S_g\) be \(S\) restricted to block \(g\), and define \(m_g=\min_{z\in\mathcal Z}\langle z,S_g\rangle\), using the original global weights. Because both optimization and dual optimality separate across these disjoint blocks,

\[
m=\sum_g m_g,\qquad
G'_+(0;\textstyle\sum_g h_gS_g)=\sum_g h_gm_g
\quad(h_g\ge0).
\]

Hence a beneficial block-dependent multiplier exists iff some \(m_g>0\). Nonpositive common \(m\) does **not** exclude that possibility. With two equal-weight blocks, no cheap columns, \(u=(1,1)\) and \(S=(1,-2)\), the common slope is negative, but using only the first block helps.

Write the trained field as \(v=c+\sum_g\gamma_g S_g\), \(c\in K_F,\gamma_g\ge0\). Then

\[
\boxed{R_F-V\le\sum_g\gamma_gm_g,\qquad
\alpha\le B-R_F+\sum_g\gamma_gm_g.}
\]

This connects the audit to the trained comparison without confusing common and learned multipliers.

The fold-scaled cheap-copy check is mandatory and exact: if \(S_g=k_gX_{gj}\), \(k_g\ge0\), then all \(m_g\le0\). Conversely, positive \(m\) establishes an improvement unavailable through the specified feasible cheap reweightings. It does not establish linear independence, usefulness outside the support, or the necessity of actual candidate outputs relative to richer prior-only policies.

## 2. Numerical certification without another oracle fit

Use the smoothed solver to produce candidate witnesses, not to define the nonsmoothed direction.

For any feasible cheap field \(\hat x\) and dual-feasible \(\hat z\), compute

\[
\hat r=u-\hat x,\qquad U=J(\hat r),\quad
L=\langle\hat z,u\rangle,\quad \delta=U-L.
\]

Then \(L\le R\le U\). These are bounds on the **original** loss.

For an exact smoothed solution with \(q_i=\sqrt{\|\hat r_i\|^2+\epsilon^2}\), the gradient witness \(\hat z_i=\hat r_i/q_i\) is dual-feasible, and complementarity gives

\[
J_\epsilon(\hat r)-L
=\sum_iw_i\frac{\epsilon^2}{q_i}\le\epsilon.
\]

Thus the proposed length-scale tolerance is reasonable for **values**. It is not a tolerance for directions.

For example, with equal weights, no cheap columns,

\[
u=(1,10^{-6}),\quad S=(1,-2),\quad \epsilon=10^{-3},
\]

the true slope is \(-0.5\), the smoothed pairing is approximately \(+0.499\), and the nonsmoothed primal-dual gap is below \(10^{-6}\) mm. No residual is exactly zero.

### Three inexpensive, rigorous certificates

**1. Bound improvement at any specified scale:**

\[
R-J(u-x-tS)\le\delta+t\langle\hat z,S\rangle
\qquad(x\in K,\ t\ge0).
\]

In particular, a nonpositive feasible pairing rules out gains exceeding \(\delta\) at *any* common multiplier. Unless \(\delta=0\), this is not an exact no-gain certificate.

**2. Bracket the actual optimized slopes using only loss evaluations:**

\[
\boxed{
\frac{L-J(\hat r-tS)}{t}
\ \le\ m\ \le\ M\ \le\
\frac{J(\hat r+tS)-L}{t}
}\qquad(t>0).
\]

These follow immediately from the exact forward and reverse upper bounds. Different feasible cheap fields can be used for the two evaluations.

A positive left endpoint is particularly valuable: it exhibits a feasible combined correction beating the **true nonsmoothed cheap optimum**, not merely the solver's fitted cheap field. A nonpositive right endpoint excludes any common-multiplier improvement.

**3. Obtain a one-aggregation slope bound.** Choose a set \(T\) of nonzero fitted residuals, optionally excluding poorly conditioned tiny residuals. Accumulate

\[
p_T=\sum_{i\in T}w_i\frac{\hat r_i^\top S_i}{\|\hat r_i\|},
\quad
e_T=\sum_{i\notin T}w_i\|S_i\|,
\quad
h_T=\sum_{i\in T}w_i\frac{\|S_i\|^2}{\|\hat r_i\|}.
\]

Then

\[
\boxed{
p_T-e_T-\sqrt{2\delta h_T}
\ \le m\le M\le\
p_T+e_T+\sqrt{2\delta h_T}.
}
\]

Indeed, for \(r\ne0\),

\[
\|r-ts\|\le\|r\|-t\,r^\top s/\|r\|+
t^2\|s\|^2/(2\|r\|).
\]

Use this on \(T\), the triangle inequality elsewhere, and minimize \(\delta/t+th_T/2\) in the preceding secant bounds, using limits for degenerate cases.

These certificates may be inconclusive, especially at kinks. That is an honest numerical outcome. They require no additional fitted model and no new forecaster query.

**Feasibility checks matter.** Verify all row norms, every expanded polar constraint, and nonnegative primal coefficients with adequate numerical safeguards. A tiny positive polar violation is not harmless when coefficients are unbounded. One possible repair is to subtract the weighted squared-Euclidean projection of the candidate dual onto \(K\), then contract uniformly to satisfy row norm bounds. The projection leaves a polar vector by its own optimality conditions; the associated coefficient problems are tiny. Recheck feasibility after numerical computation. Scaling alone does not repair a positive polar pairing.

For \(K_P\), use the proposed interval

\[
L_P-V\le R_P-V\le\min(U_P,B)-V.
\]

Apply the same logic to \(K_F\). Use the actual field attaining a chosen primal bound when calculating its slope certificates.

## 3. The strong comparator: a stronger deduction and an attribution problem

The cones satisfy

\[
K_P\subseteq K_F,\qquad b\in K_P,
\]

since each masked \(b\) column is itself a nonnegative combination of fold-specific cheap columns. Consequently,

\[
\boxed{R_F-V\le R_P-V\le B-V=\alpha.}
\]

This holds on the original sample and **pointwise in every paired resample**. It implies the same ordering of their corresponding percentiles.

Two important consequences:

1. A positive lower percentile for either strong comparison cannot rescue an inconclusive lower percentile for \(\alpha\), given matched draws and valid bounds.
2. **\(R_F-V\) is an especially compelling empirical comparison available essentially for free.** If \(L_F-V>0\), no foldwise cheap reweighting can match the trained augmented prediction's loss on the sample. The fitting advantage goes to the cheap competitor, making a win harder, not less meaningful.

The proposed decomposition

\[
\alpha=(B-R_P)+(R_P-V)
\]

is correct. The first term is empirical recoverable loss, including fitting optimism; it is not an estimate of training error alone.

But a pooled-oracle win need not establish anything beyond fold-specific cheap reweighting.

**Reproducible example consistent with leave-one-fold-out fitting.** Use five equally weighted folds, one nonzero cheap column, and

\[
X=(2,2,2,1,1),\qquad u=S=(2,2,2,1.5,1.5).
\]

On every collection of four training folds, the optimal cheap coefficient is 1: the weighted median of \(u_i/X_i\), with weights \(X_i\), is 1. The augmented fit can predict exactly using \(S\). Thus \(b=X,v=u\), and

\[
B=R_P=0.2,\qquad V=R_F=0.
\]

The pooled oracle loses by 0.2 mm even though \(S\) is exactly a fold-scaled cheap column. This is a geometric construction, not a claim about how the actual menu behaves.

The proposed dual decomposition also needs qualification:

\[
R_P-V=
\langle z_P,c\rangle+\sum_g\gamma_g\langle z_P,S_g\rangle
-\big[V-\langle z_P,u-v\rangle\big].
\]

The bracket is nonnegative. But \(c\in K_F\) need not belong to \(K_P\); its pairing can be positive. This is a decomposition of an upper certificate, not an attribution of the gain to \(S\). For an approximate dual, replace \(R_P\) by \(L_P\) in this identity.

## 4. Sampling inference: the direction and value tests are different

Define the population audit by replacing empirical averages with expectations **before** optimizing. Its direction need not equal the expected empirical direction.

The following calculations assume independent replaceable scenes and frozen prediction maps, with fixed-dimensional groups. The paired scene is the sampling unit, not a frame or replica.

### A favorable regime

Suppose the active cheap face is stable, the fitted field is locally identified with sufficient curvature, residuals stay away from zero, and the relevant moments are finite. On the free active coordinates, define

\[
D_i=\frac{I-n_in_i^\top}{\|r_i\|},\quad
H=E[X^\top D X],\quad C=E[S^\top D X],
\]

with within-scene aggregation understood. Let \(s_X,s_S\) be the corresponding scene scores \(X^\top n,S^\top n\). Expanding the cheap estimating equations and then the direction gives

\[
\hat m-m
=(\mathbb P_n-\mathbb P)
\left[s_S-CH^{-1}s_X\right]+o_p(n^{-1/2}).
\]

The first expansion uses the derivative \(-H\) of the cheap score; the second uses the derivative \(-C\) of the direction. Thus fitting can affect the direction **at first order**. Stationarity of the cheap loss does not imply stationarity of its directional derivative.

With nonzero influence variance and the stated stability, re-solving in a paired bootstrap can give ordinary first-order percentile inference.

For example, let \(T,W\) be independent equiprobable signs, \(X=(1,0)\), \(u=(2+T,1)\), \(S=(2,W)\). The population cheap coefficient is 2; the influence score above reduces to \(W/\sqrt2\). This is a favorable null. Exact cheap replication, in contrast, is structurally protected against positive empirical signs.

### An unfavorable regime with almost certain false detection

**No zero residuals, boundary coefficients or nonunique solutions are needed.**

Use independent sign-valued scene types \(T=\pm1\) with equal probability, and take

\[
X=(1,0),\qquad u=(2+T,1),\qquad S=(2-T,1).
\]

All quantities can be predetermined functions of scene type. At the population cheap optimum \(a=2\), the direction is zero. Indeed, for small \(t\), the optimized loss is

\[
R(t)=\sqrt{(1+t)^2+(1-t)^2}\ge R(0).
\]

There is no population benefit.

On a sample write the fitted coefficient as \(2+d\), and \(q_T=\sqrt{(T-d)^2+1}\). It is an interior optimum, satisfying

\[
E_n[(T-d)/q_T]=0.
\]

The exact optimized sample direction is therefore

\[
\begin{aligned}
\hat m
&=E_n[((2-T)(T-d)+1)/q_T]\\
&=dE_n[T/q_T]
=d^2E_n[1/q_T].
\end{aligned}
\]

It is strictly positive unless the sample signs balance exactly. The same identity holds in every resample and separately in every foldwise group.

For even \(n\), the conditional probability of zero bootstrap direction is at most the probability of total sign balance, hence at most

\[
{n\choose n/2}2^{-n}\simeq\sqrt{\frac{2}{\pi n}}.
\]

At \(n=3250\) this is approximately \(0.014\), below \(0.025\). For odd \(n\) it is zero. Thus at the stated even sample size the ideal bootstrap lower percentile is positive for **every original sample** under this population null. The original statistic is also positive with probability at least about \(98.6\%\). With 2000 draws the expected number of zero draws is at most about 28, versus approximately 50 needed for the lower percentile to reach zero.

This failure is due to a second-order direction with vanishing first-order variation. Changing \(S\) to \((2+T,-1+\eta)\) instead gives \((\eta-d^2)E_n[1/q_T]\). On a balanced original sample, sufficiently small positive \(\eta\) makes the original direction positive while the bootstrap upper percentile is negative. A bootstrap endpoint is not a certificate about the original sample.

### A separate boundary failure

Let \(u=(T,1)\), \(X=(1,0)\), \(S=-X\), with nonnegative cheap coefficients. The population direction is zero; the sample direction in one group is \((-\bar T/\sqrt2)_+\).

For two independent large groups the conditional bootstrap probability that the combined direction is zero approaches the product of two independent uniform variables: each group's probability approaches \(\Phi(\sqrt{n_g}\bar T_g)\). Thus the limiting false-positive probability for a positive lower percentile is

\[
\Pr(U_1U_2<0.025)
=0.025[1-\log(0.025)]
\simeq0.117.
\]

More independent groups can exacerbate this. The anti-cheap action may be excluded by some implementations; the preceding interior example does not require anti-alignment with the cheap column.

These are counterexamples to general validity, not predictions of the actual error rate.

### Why the strong win test is better behaved

Let \(W\) denote any fixed prediction field, including frozen \(v\), and consider the population contrast

\[
\Delta=\inf_a E[\ell_a]-E[\ell_W].
\]

Choose a population-optimal cheap coefficient vector \(a_0\). In every resample,

\[
L_K^*-V_W^*
\le R_K^*-V_W^*
\le \mathbb P_n^*(\ell_{a_0}-\ell_W).
\]

Consequently, a positive lower percentile of the left side requires a positive lower percentile for a **fixed paired mean difference**. Under the null \(\Delta\le0\), ordinary independent-scene, finite-variance mean inference therefore gives asymptotically conservative one-sided win testing, apart from Monte Carlo error. Neither uniqueness of the cheap optimum nor regularity of its fitted direction is needed for this dominance argument.

This applies to **both** \(K_P\) and \(K_F\).

It does not justify general two-sided percentile coverage. For example, let the cheap prediction be a nonnegative scalar constant, \(u=1,2\) equiprobably, and \(W=1.5\). The population difference is zero, but the sample difference is

\[
-|\hat p-1/2|,
\]

where \(\hat p\) is the proportion of ones. With odd sample size every bootstrap difference is negative. The upper percentile can misleadingly suggest a strict population loss.

**A minimal optional population direction test.** Predeclare one fixed \(t_0>0\) and the algebraic witness \(W=b+t_0S\), with no new training or regating. Test the lower bound \(L_F-J(u-W)\) by the same paired one-sided procedure. A population win implies a beneficial common direction because

\[
m_{\rm pop}\ge
\frac{R_{F,\rm pop}-E[\ell_W]}{t_0}.
\]

This may sacrifice sensitivity but can establish a direction independently of whether the separately trained \(v\) wins. Selection of the witness using the evaluation outcomes would invalidate the fixed-witness argument.

### Reading the supplied simulations

Under an independent nominal binomial calculation, 10 positives in 300 versus 7.5 expected is less than one standard deviation away (\(\mathrm{SD}\simeq2.70\)). It neither condemns nor validates the foldwise method. The trained-base and pooled nulls need not be true under fold-specific scaling, so 22 and 91 cannot automatically be labeled false positives. Zero in 200 in another boundary case may reflect structural conservatism. The eight weak-signal worlds concern different estimands and cannot establish calibrated power.

All population interpretations additionally require a defensible scene sampling model. Treating cross-fitted predictions as frozen is appropriate for the specified descriptive resampling exercise, but overlapping training folds can induce dependence through other scenes' labels. Frozen-table resampling does not automatically capture that dependence, retraining uncertainty, or variation across new training replicas.

## 5. Menu compression

This is a worthwhile secondary check. Use the same eligible support, the same decision unit as the policy, and maximize hindsight gain over whole admissible actions, not independently over frames.

Writing \(S_A,S_R\) here for **scalar actual gains**, no-op and nesting imply

\[
0\le H_R\le H_A,\qquad S_A\le H_A,\quad S_R\le H_R.
\]

Actual gains need not be nonnegative. When \(S_A>0\),

\[
Q>0
\iff \frac{S_R}{S_A}<\frac{H_R}{H_A},
\qquad
L_S=Q+(1-H_R/H_A)S_A.
\]

Thus the proposed aggregate retention interpretation is correct, and a positive \(Q\) under that condition also entails an absolute utility loss. If \(S_R<0\), describe a reversal into harm rather than simply reduced retention.

For inference on the sign, use the division-free contrast

\[
D=H_RS_A-H_AS_R.
\]

It has the sign of \(Q\) whenever \(H_A>0\), avoids division by tiny denominators, and is defined even in zero-ceiling resamples. Still report undefined \(Q\) counts; do not silently discard such draws. Require positive original \(S_A,D\) and the prespecified lower-bound results for the affirmative claim. These are functions of paired scene means, amenable to regular inference when the corresponding variations are nondegenerate.

**Important interpretation limit.** Consider two equally weighted scenes with full hindsight gains \((1,1)\), compressed hindsight gains \((0,1)\), full actual gains \((1,0)\), and compressed actual gains \((0,0)\). Then \(Q=0.25\). The policy could have selected perfectly on the first scene until its only useful action was deleted, and stayed gated off on the second throughout. No deterioration of rescoring is required.

For the proposed nearest-representative intermediate utility \(S_M\),

\[
L_S=(S_A-S_M)+(S_M-S_R).
\]

Both components are signed, not necessarily nonnegative. This is a useful path decomposition, not uniquely identified geometry and selection effects.

There is also a free geometric control. If distance between executed trajectory displacements is \(d(a,r)=J_{\rm traj}(a-r)\), the triangle inequality gives

\[
|g(a)-g(r)|\le d(a,r)
\]

for actual gain \(g\) on a decision unit. Hence

\[
0\le H_A-H_R\le E\!\left[\max_{a\in A}\min_{r\in R}d(a,r)\right],
\qquad
|S_A-S_M|\le E[\min_{r\in R}d(a_{\rm chosen},r)].
\]

These bounds check the compression geometry independently of the policy. The second does not extend to the rescored policy without additional assumptions.

Retained-winner and full-gate-closed invariance are valid tests if scores are candidate-specific, ties have stable IDs, and acceptance uses a fixed absolute threshold. If scores or gates depend on the menu as a set, those invariances are not automatic.

## 6. Minimal pre-read revision and reporting rules

| Result | Strongest defensible reading |
|---|---|
| Certified positive foldwise \(m\) | On these scenes, the executed teacher direction permits a strict improvement beyond all specified foldwise cheap reweightings, allowing further cheap adjustment. Claim a fixed-optimum step only with its own positive slope. |
| Certified nonpositive \(m\) | No common nonnegative multiplier can beat the empirical foldwise optimum. This does not exclude heterogeneous multipliers or gains over a mistuned \(b\). |
| Numerical interval straddles zero | Direction unresolved. Report any certified upper bound on possible gain. |
| Positive trained \(\alpha\) with supporting paired evidence | Benefit of the frozen augmented trained comparison over the specified trained cheap comparator. Not isolation of the swap contribution. |
| Positive certified \(R_P-V\) | The pooled cheap oracle cannot match \(v\) on these scenes. Restrict any population inference to this pooled family and the sampling assumptions. |
| Positive certified \(R_F-V\) | Even the full foldwise cheap family cannot match \(v\) empirically. A supported one-sided population win is stronger still. It need not demonstrate a common multiplier. |
| Positive menu retention contrast under the stated conditions | Compression preserves a smaller fraction of aggregate policy utility than aggregate hindsight potential. No conclusion about selection quality or neighbor information. |

If the direction is empirically certified but the trained interval includes zero, say exactly that: **an empirical beneficial direction was found; the trained comparison remains inconclusive.** Do not convert it into an established population direction using the proposed slope percentiles.

### What I would implement

1. **Keep the existing trained comparison and controls.** Retain projection, cost, actual gain, displacement, and fixed-base slopes as descriptive diagnostics.
2. **Fit \(K_F\) and report the nonsmoothed direction certificates, plus \(R_F-V\).** Drop ordinary percentile sign claims for the optimized direction. If a population direction claim is essential, predeclare the single fixed-witness test above. Otherwise the directional oracle need only be fitted on the original sample.
3. **Keep compression with the division-free sign check.** Omit the extra pooled oracle if computation is tight: its narrower scientific question and weaker reweighting protection make it less valuable than the foldwise comparison. If retained, label it explicitly as pooled. Do not add the dual decomposition as an attribution test or the difference of two evaluation-optimized borrowed-menu fits.
4. **Freeze stopping rules before scoring:** supports, group masks, witness scale if used, numerical bounds, inferential claims and treatment of failed solves. For value tests, a failed dual can conservatively fall back to the zero dual; do not remove inconvenient resamples. With 2000 draws the Monte Carlo standard error of a tail probability near \(0.025\) is about \(0.0035\). Flag borderline results rather than drawing until a threshold is crossed. Treat the previously read settings as such, and avoid an unadjusted search for a significant setting.

**Minimal regression suite:** reproduce the zero-row, weighted-median, smoothed-sign, block-multiplier and pooled-counterexample calculations above; compare scalar cone fits with enumeration of zero and feasible residual breakpoints; repeat with duplicated, zero and dependent columns and bootstrap multiplicities. Check nesting, primal-dual bounds, fold-scaled cheap replication, and the exact gain identities. For compression, enumerate small menus including no-op-only, all-retained, tied, deleted-winner and gate-closed cases, checking both the signed split and geometric bounds.

The resulting paper can make a precise claim about the **incremental correction capacity of the executed teacher relative to a specified output-only cone**, separately from evidence about trained performance. That is scientifically stronger than raw projection, without claiming that the menu supplies otherwise unavailable information.