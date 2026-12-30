## Executive judgment

**The recentered pooled control is useful, but it does not, by itself, isolate the benefit of matching residuals to the right speed.** It separates two particular changes of *decision rule*, evaluated at a common fitted median. That is a worthwhile improvement over comparing W only with its median projection.

Three distinctions are especially important:

- \(T>0\) can be a genuine benefit of distribution-aware ranking with **no useful speed information whatsoever**.
- \(H>0\) can occur with **no benefit from matching local distributions to their respective targets**, even in conditional expected held-out gain.
- \(K>0\) does **not** establish that speed improved the center as a direct forecast. The sign can be wrong for that interpretation.

If there is room for one discriminating modification, I would retain \(Q,Cc,M\) and use a **center-preserving reassignment of intact local libraries** to split \(H\) into a matching advantage and a remaining rule-comparison advantage. I would give this priority over computing \(P\) solely to support the proposed interpretation of \(K\).

None of these diagnostics should change the primary policy comparison \(F1=W-R\).

---

## 1. What the proposed controls identify

### 1.1 A precise representation

Within a fixed training recipe and eligible donor pool, write

\[
D_i=\frac1{201}\sum_{j\in N_i}
\delta_{\kappa(e_j-b_i)},\qquad
D_0=\frac1{n_0}\sum_{j\in\mathcal L}
\delta_{\kappa(e_j-b_0)}.
\]

For a center \(c\) and a centered scenario law \(D\), define

\[
d_i(c,D)=\underset{d\in\mathcal S_i}{\operatorname{first\,argmin}}\;
r_D(d-c),\qquad
r_D(x)=E_{Z\sim D}L(Z-x),
\]

where \(\mathcal S_i\) is the legal ordered menu. The four proposed rankings are exactly:

| Ranking | Center | Centered law |
|---|---|---|
| \(Q\) | \(m_i\) | \(D_i\) |
| \(Cc\) | \(m_i\) | \(D_0\) |
| \(M\) | \(m_i\) | Point mass at zero |
| \(P\) | \(m0_i\) | \(D_0\) |

The identities for \(Q\) and \(P\) are exact because

\[
m_i+\kappa(e_j-b_i)=p_i+\kappa e_j,
\]

and likewise with \(m0_i,b_0\). In implementation, I would retain the original W choices and scores rather than reconstruct them through algebraically equivalent floating-point operations.

One important limitation follows from the definition of ADE:

\[
r_D(x)=\frac1{30}\sum_{h=1}^{30}E_D\|Z_h-x_h\|_2.
\]

The scenario ranker uses **framewise marginal distributions**, not temporal dependence between residuals. The requirement to choose one complete trajectory couples the decisions across frames, but it does not make the expected-loss score sensitive to cross-frame dependence. Two scenario laws with identical frame marginals give identical scores for every legal trajectory.

Thus, even a successful experiment would not establish that W learned a useful joint trajectory uncertainty law.

### 1.2 Algebra and appropriate names

Use \(\langle\cdot\rangle\) for the prescribed averaging over the whole replaceable support, with the prescribed seed weights. For any two candidate rankings \(a,b\),

\[
V(a)-V(b)
=\left\langle A_i
\left[L(u_i-d_i^b)-L(u_i-d_i^a)\right]\right\rangle.
\]

The algebra in the proposal is correct:

\[
\begin{aligned}
T+H&=V(Q)-V(M),\\
H+K&=V(Q)-V(P).
\end{aligned}
\]

I would use the following descriptions.

| Contrast | Defensible interpretation |
|---|---|
| \(T\) | Common centered-distribution ranking versus point projection at the local median |
| \(H\) | Local versus pooled centered-distribution ranking at the same fitted median |
| \(K\) | Effect of translating the pooled score from the pooled center to the local center |
| \(T+H\) | Scenario ranking versus the nearest legal action to W's median |
| \(H+K\) | Local versus all-donor ranking, with W's fitted recipe and action mask held fixed |

These are made-of-parts comparisons, not uniquely identified causal components.

In particular:

- The downstream evaluation loss never changes. “Scoring” refers to the **surrogate used to rank actions**, not a change in the evaluation metric.
- \(Cc\) is not speed-blind. Its center and its execution mask both retain local information.
- \(H\) changes the empirical distribution used in ranking, including its sampling noise, donor multiplicities, coverage, and centering construction.
- \(H+K\) is a total **ranking-stage** substitution, not the total effect of removing speed matching from W. The latter would also involve at least its gate, and potentially its selected recipe.

For example, if \(A_P\) were the gate obtained by scoring the pooled action under \(P\), at the same threshold, the corresponding end-to-end difference at fixed training parameters would be

\[
\langle A G(Q)-A_PG(P)\rangle
=H+K+\langle(A-A_P)G(P)\rangle.
\]

The last term is missing from the proposed total.

When \(\kappa=0\), all four rankings must coincide, including their menu-order tie resolution. All three components are then exactly zero.

### 1.3 The conditional null is sound, but unusually strong

Let \(\mathcal F_i\) denote the decision information for target \(i\), including the fitted recipe, permissible training library, local and pooled estimates, menu, and gate. Define the actual conditional risk

\[
\ell_i(d)=E[L(u_i-d)\mid\mathcal F_i].
\]

Use bars below for conditional expected held-out contrasts, as distinct from the realized sample contrasts.

Under the proposed null

\[
\mathcal L(u_i-m_i\mid\mathcal F_i)=D_0,
\]

\(Cc\) is an actual conditional-risk minimizer on the legal menu. Consequently,

\[
\begin{aligned}
E[H_i\mid\mathcal F_i]
&=A_i[\ell_i(d_i^{Cc})-\ell_i(d_i^Q)]\leq 0,\\
E[T_i\mid\mathcal F_i]&\geq 0,\\
E[K_i\mid\mathcal F_i]&\geq 0.
\end{aligned}
\]

The inequalities also hold for forced actions.

The full distributional equality is stronger than necessary. Equality of the relevant frame marginals would suffice, and even that is unnecessary if the pooled score simply ranks the conditional-risk-optimal action first.

Conversely, if the local scenario law \(Q\) is conditionally correct, then \(\bar H\), \(\overline{T+H}\), and \(\overline{H+K}\) are nonnegative.

These are statements about **conditional expected realized outcomes**. Neither the algebra nor conditional optimality prevents a positive realized \(H\) in a finite sample under the pooled null.

Most importantly, the null is **not** the hypothesis that there exists some common, unknown centered error law. A common true law can differ from the fitted pooled law. In that case there is no general sign restriction on \(\bar H\).

---

## 2. Independent calculation of the three worlds

Write the two menu actions as \(a=m+(1,0)\) and \(b=m+(0,0.8)\), and let \(D=(X+Y)/2\).

The expected losses, in mm, are:

| Scoring law | Loss of \(a\) | Loss of \(b\) | Selected |
|---|---:|---:|---|
| Point at \(m\) | 1.000000 | 0.800000 | \(b\) |
| \(X\) | 1.000000 | 1.184500 | \(a\) |
| \(Y\) | 1.331371 | 0.960000 | \(b\) |
| \(D\) | 1.165685 | 1.072250 | \(b\) |

For example,

\[
\begin{aligned}
r_X(a-m)&=.4(2)+.2(1)+.4(0)=1,\\
r_X(b-m)&=.8\sqrt{1.64}+.2(.8)=1.184499878,\\
r_Y(a-m)&=.8\sqrt2+.2=1.331370850,\\
r_Y(b-m)&=.4(1.8)+.2(.8)+.4(.2)=.96.
\end{aligned}
\]

Thus \(Q\) chooses \(a,b\) in groups 1 and 2, respectively. \(Cc,M,P\) all choose \(b,b\).

Let \(\Delta_F\) be the expected gain advantage of \(a\) over \(b\) under true law \(F\). Then

\[
\Delta_X=0.184499878,\qquad
\Delta_Y=-0.371370850.
\]

The baseline expected loss is the same under \(X\) and \(Y\):

\[
E L(u)=.4\sqrt5+.2\sqrt8+.4\sqrt{13}
=2.902333126.
\]

### Expected held-out results

| True laws | \(\bar V(Q)\) | \(\bar V(Cc)=\bar V(M)=\bar V(P)\) | \(\bar T\) | \(\bar H\) | \(\bar K\) |
|---|---:|---:|---:|---:|---:|
| \(X,Y\) | 1.922333 | 1.830083 | 0 | **+0.092250** | 0 |
| \(X,X\) | 1.810083 | 1.717833 | 0 | **+0.092250** | 0 |
| \(Y,X\) | 1.644398 | 1.830083 | 0 | **−0.185685** | 0 |

The equality of the first two \(H\)'s is not accidental. Only group 1 changes actions relative to the pooled comparator. Hence

\[
\bar H=\tfrac12\Delta_{\text{true group 1}}.
\]

**The first and second worlds are indistinguishable by every proposed \(T,H,K\) contrast, despite radically different usefulness of the association between speed and error shape.**

In the second world, speed carries no information about the true residual law. A local rule happens to repair an incorrect pooled decision for half the targets.

For additional perspective, executing \(m\) directly has expected loss \(0.8\) in all three worlds, giving expected gain \(2.102333\). Thus even the correctly matched first world, with positive \(H\), does not show an advantage over direct execution of that median.

### If the pool is the actual unconditional population law

There are three separate observations.

1. In worlds \((X,Y)\) and \((Y,X)\), the actual unconditional law is already \(D\). The opposite signs of \(H\) survive using this population oracle.
2. In world \((X,X)\), the actual unconditional law is \(X\), not \(D\). Replacing the fitted pooled comparator by this population law makes \(Cc=P=a\) in both groups. Then
   \[
   \bar T=+0.184500,\quad
   \bar H=-0.092250,\quad
   \bar K=0.
   \]
   The overall \(\overline{T+H}=+0.092250\) is unchanged.
3. If both true conditional laws are \(D\), the strong pooled null holds and
   \[
   \bar H=\tfrac12[\ell_D(b)-\ell_D(a)]
   =-0.046718.
   \]

The second calculation also supplies a clean example of positive \(T\) without useful speed information.

Being the correct unconditional law is generally weaker than being the correct conditional law for each decision environment. This distinction becomes important with heterogeneous menus and gates, as discussed below.

### Integer neighborhoods

Let \(w\) be the total probability at the two nonzero endpoints of either law. Then

\[
\begin{aligned}
\Delta_X&=-.2+w(\sqrt{1.64}-.8),\\
\Delta_Y&=-.2+w(1.2-\sqrt2).
\end{aligned}
\]

If both fitted and true toy laws use the indicated integer counts:

| Neighborhood | \(w\) | \(\bar H\) for \(X,Y\) or \(X,X\) | \(\bar H\) for \(Y,X\) |
|---|---:|---:|---:|
| 201 | \(160/201\) | +0.091293 | −0.185259 |
| 101 | \(80/101\) | +0.090346 | −0.184837 |

All ranking decisions remain unchanged. If only the fitted laws are discretized while the true laws retain the nominal probabilities, the original expected-gain table remains exactly applicable.

---

## 3. A better control for the matching question

### 3.1 Reassign the centered laws, not the actions or raw residuals

Within a block of targets sharing the same model, seed, training exclusions, eligible donor library, fitted recipe, and neighborhood size, define

\[
d_{ij}=d_i(m_i,D_j).
\]

This means:

- Retain target \(i\)'s fitted center.
- Retain target \(i\)'s menu and ordering.
- Retain target \(i\)'s execution mask.
- Take the entire centered empirical local law belonging to target \(j\).
- Optimize anew over target \(i\)'s legal actions.

In particular, \(d_{ii}=d_i^Q\).

The reassigned scenarios are \(m_i+\kappa(e_k-b_j)\) for \(k\in N_j\). One must not reassign \(m_j\), the raw uncentered neighborhood, or the selected displacement from target \(j\).

Let \(w_B\) be the total analysis weight of block \(B\), and \(\pi_i\) the normalized target weights within that block. Define the independent-assignment benchmark

\[
V_\perp
=
\sum_B w_B
\sum_{i,j\in B}\pi_i\pi_j
A_iG_i(d_{ij}).
\]

For equal target weights, this is the expectation over a uniform random permutation of the intact centered libraries, allowing fixed points.

Now split \(H\) exactly:

\[
\boxed{
\begin{aligned}
H_{\rm match}&=V(Q)-V_\perp,\\
H_{\rm other}&=V_\perp-V(Cc),\\
H&=H_{\rm match}+H_{\rm other}.
\end{aligned}}
\]

This answers a substantially better question.

- \(H_{\rm match}\): Is it beneficial to give each target its **own** local centered library rather than an independently assigned library drawn from the same collection?
- \(H_{\rm other}\): What is the remaining difference between using unlinked local ranking rules and optimizing the common pooled score?

The first contrasts matching while preserving the marginal collection of empirical shapes, including its finite-sample variation.

The second is not necessarily a pure optimization-versus-mixture effect, because in general

\[
D_0\ne \sum_j\pi_jD_j.
\]

Neighborhoods overlap, donors receive unequal effective weight, and centering every neighborhood separately is not the same as centering the raw pool once. If a literal mixture optimization comparison were required, one could define \(\widetilde D=\sum_j\pi_jD_j\) and optimize against that mixture. I would not add this extra control unless that distinction itself became central.

### 3.2 It separates the three test worlds

With two equally weighted groups, identical menus, and both gates open,

\[
\begin{aligned}
\bar H_{\rm match}
&=\frac{\Delta_1-\Delta_2}{4},\\
\bar H_{\rm other}
&=\frac{\Delta_1+\Delta_2}{4},
\end{aligned}
\]

where \(\Delta_g\) is the true gain advantage of \(a\) over \(b\) in group \(g\), and the pooled comparator selects \(b\).

| True laws | \(\bar H_{\rm match}\) | \(\bar H_{\rm other}\) | \(\bar H\) |
|---|---:|---:|---:|
| \(X,Y\) | **+0.138968** | −0.046718 | +0.092250 |
| \(X,X\) | **0** | +0.092250 | +0.092250 |
| \(Y,X\) | **−0.138968** | −0.046718 | −0.185685 |

This is the discrimination missing from the proposed revision.

In the first world, using locally optimized rules without matching them to targets actually loses against optimizing the common mixture. Correct assignment more than repays that loss.

In the second world, the entire positive \(H\) comes from changing the collection of rules used, not from assigning them correctly.

In the third world, the assignment is actively harmful.

A deterministic exchange of the two groups rather than independent assignment would double the matching contrasts. Both conventions are possible, but they are different estimands. The independent-assignment convention has the cleaner randomized-rule interpretation.

### 3.3 Why the matching contrast works — and where it stops working

Suppose initially that:

- All menus are identical in coordinates relative to their respective \(m_i\), including tie order.
- All gates are open.
- The true centered conditional law is a common law \(F\), not necessarily the fitted pooled law.

Then there is a relative action \(x_j\) for each library \(j\), independent of the target to which it is assigned:

\[
d_{ij}=m_i+x_j.
\]

The conditional expected gain table has the form

\[
E[G_i(d_{ij})\mid\text{decision information}]
=\alpha_i-r_F(x_j).
\]

The row effect \(\alpha_i\) and column effect \(-r_F(x_j)\) cancel between matched and independent assignment. Therefore

\[
\bar H_{\rm match}=0.
\]

This is a useful generic-common-law result that does **not** require the empirical pooled law to be exactly correct.

Moreover, with identical relative menus and a correct unconditional population law for the centered errors, the common optimum cannot be beaten by an independent randomization over actions. Thus \(\bar H_{\rm other}\leq0\) in that setting.

#### Counterexample: different menus

Retain the fitted \(X,Y\) libraries, but let the true conditional law in both groups be \(D=(X+Y)/2\).

- Group 1 has a menu containing \(b\) and a sufficiently bad distant alternative, so both local laws choose \(b\).
- Group 2 retains the original menu \(a,b\).

Both \(Q\) and \(Cc\) now choose \(b\) everywhere. Hence \(H=0\).

But independently assigning libraries sometimes assigns \(X\) to group 2, causing it to select the inferior \(a\). Therefore

\[
\bar H_{\rm match}
=\tfrac14(1.165685-1.072250)
=+0.023359.
\]

**Matching looks beneficial even though the strong common conditional-law null is exactly true.** The assignment happens to align a particular rule with a menu on which that rule is preferable.

The gate can create the same phenomenon. With the original identical menus, the predicted W gains are \(1.902333\) and \(1.942333\) in the two groups. A threshold of \(1.92\) opens only group 2. Under common true law \(D\), reassigning libraries from the entire support while holding this mask fixed again gives a positive matching contrast of \(0.023359\).

This is why the forced-action version is particularly valuable for the matching diagnostic. Alternatively, one can reassign within open-mask strata, provided that this convention is specified in advance. Neither approach eliminates menu interactions.

There is also a useful converse example. Let speed be independent of a binary menu type. On the original menu type the true law is \(X\); on the insensitive menu type it is \(Y\). Both menu types occur equally often at both speeds. The true marginal law at **each speed** is \(D\), and speed adds no information even conditional on menu type. Yet the proposed \(H\) is positive:

\[
\bar H=\tfrac14\Delta_X=+0.046125.
\]

Here the pooled law is the true unconditional law, but the pooled action is not conditionally optimal on every menu. The local rules supply a useful accidental variation in decisions.

### 3.4 What to do about heterogeneous decision environments

The reassignment comparison remains useful as a **policy-assignment diagnostic**: it measures the performance of the observed association between centered libraries and decision environments. It should not be promoted to an isolated test of conditional residual heterogeneity.

Two low-cost options are available, depending on the intended question:

1. **For the legal-action question:** use the reassignment contrast, emphasize its forced-action version, and acknowledge that positive matching can include menu interactions. Restricting reference assignments to prespecified, genuinely comparable decision-environment strata can narrow that interpretation, although exact menu matching may be impractical.

2. **For a generic common-error-law check:** a cheaper alternative is centered-error replay using already computed actions.

   Write

   \[
   z_i=u_i-m_i,\qquad
   h_i(z)=
   L\big(z-(d_i^{Cc}-m_i)\big)
   -L\big(z-(d_i^Q-m_i)\big).
   \]

   Compare

   \[
   H_{\rm error}
   =
   \sum_B w_B\sum_{i\in B}\pi_i A_i
   \left[h_i(z_i)-\sum_{j\in B}\pi_j h_i(z_j)\right].
   \]

   Under a common centered error law conditional on the block's decision information, this has expectation zero even when menus and masks differ. It asks whether the actual centered errors favor the local-versus-pooled decision differences more than independently assigned centered errors do.

   With identical relative menus and all gates open, this equals the library-matching contrast by reindexing the double sum. With different menus it is a different, outcome-standardized diagnostic. It is not a deployable policy comparison, nor does it identify speed as the source of any residual heterogeneity.

I would choose between these options, not automatically add both. The library reassignment is the better direct answer to the question about choosing donor residuals by speed.

Neither is automatically a valid permutation significance test. Exchangeability of the relevant assignments is an additional assumption, not a consequence of computing these counterfactual averages.

---

## 4. Decisive counterexamples to the component interpretations

### 4.1 Positive \(H\) with no centered shape variation at all

This is arguably the strongest objection to calling \(H\) the shape benefit.

Use three speed groups with probabilities \(.4,.2,.4\). The true and fitted raw residuals \(e\) are respectively

\[
(-1,0),\quad(0,0),\quad(1,0)
\]

with certainty inside each group. Each group has enough donors for its nearest neighborhood to be entirely local.

Then:

- Every local median is exactly correct.
- Every centered local law is exactly \(\delta_0\).
- The actual unconditional raw residual law is exactly \(X\).
- The pooled median is zero.
- After subtracting the pooled median, the pooled centered law remains \(X\).

Use the original menu relative to each target's local median:
\(m_i+(1,0)\) and \(m_i+(0,0.8)\). Let the truth be \(u_i=m_i\).

The resulting mean actual losses are:

| Ranking | Mean actual loss |
|---|---:|
| \(Q\) | 0.80 |
| \(M\) | 0.80 |
| \(Cc\) | 1.00 |
| \(P\) | 0.92 |

For \(P\), the first two speed groups choose \(a\) relative to their own medians and the last chooses \(b\), giving \(0.4(1)+0.2(1)+0.4(.8)=.92\).

Therefore

\[
\boxed{T=-.20,\qquad H=+.20,\qquad K=-.08.}
\]

Yet all centered local laws are identical. Their reassignment has precisely zero effect.

The pooled shape has mistaken **between-speed location variation** for within-speed uncertainty. Even a population-exact raw pooled law can do this.

Furthermore, direct execution of the local median rather than the pooled median improves expected loss by \(0.8\) mm, despite the negative \(K\).

This example also exposes the interaction between center and shape. Define, only for explanatory purposes,

\[
D^{\rm alt}_i=d_i(m0_i,D_i),
\]

using the local shape at the pooled center. Its mean actual loss in this example is \(0.88\). Taking the alternative path from \(P\) to \(Q\) gives

\[
\begin{aligned}
V(D^{\rm alt})-V(P)&=+.04,\\
V(Q)-V(D^{\rm alt})&=+.08.
\end{aligned}
\]

The same total \(+0.12\) is now divided into positive shape and positive center components, rather than \(+.20\) and \(-.08\).

**The attribution depends on the path through the two-by-two design.** There is no need to fit this additional control merely to recognize that limitation.

### 4.2 Positive \(K\) while the direct center gets worse

Take \(p=(2,2)\), pooled law \(X\), and a local library concentrated at \((-1,0)\). Thus \(m0=p\) and \(m=p-(1,0)\).

Use menu \(p+(1,0)\), \(p+(0,.8)\), and let the true residual be \(u=p\).

- \(P\) chooses the first action, by the original \(X\) calculation.
- \(Cc\), after translating \(X\) to the local median, assigns expected losses \(2\) and
  \[
  .4\sqrt{4.64}+.2\sqrt{1.64}+.4(.8)
  \simeq1.438
  \]
  to the first and second actions. It chooses the second.

The actual losses improve from \(1\) to \(0.8\). Hence

\[
K=+0.2.
\]

But direct correction at the pooled center has zero loss, while direct correction at the local center has loss \(1\).

The center has moved in the wrong direction as a direct forecast, while accidentally improving the discrete legal decision.

If direct center improvement matters, the appropriate inexpensive diagnostic is

\[
K_{\rm direct}
=
\left\langle A_i
\left[L(u_i-m0_i)-L(u_i-m_i)\right]\right\rangle.
\]

It requires no additional menu optimization. Even this is a W-recipe, W-mask comparison, not a claim about the independently tuned R arm.

### 4.3 More pooled donors do not make positive \(H\) uniformly more demanding

A larger library is a reasonable way to construct a reproducible pooled comparator. It may improve precision. There is no general monotonicity theorem for its realized or expected decision quality.

Here is a finite-count example with genuinely IID residuals, completely unrelated to speed.

Use one spatial coordinate repeated throughout, \(p=3\), \(\kappa=1\), and

\[
e=\begin{cases}
0&\text{with probability } .995,\\
1&\text{with probability } .005.
\end{cases}
\]

The two legal displacements are \(p-.9902\) and \(p+1\). All gates open.

For a donor sample with fraction \(f\) of ones, the two empirical expected losses are

\[
.9902+f,\qquad 1-f.
\]

The right action is selected iff \(f>.0049\). It is actually better under the true law, by

\[
(.9902+.005)-(1-.005)=.0002.
\]

With 201 donors, the right action is chosen whenever there is at least one rare observation:

\[
\Pr(Q\text{ chooses right})=1-.995^{201}\simeq .635.
\]

With 2,001 donors, at least ten rare observations are needed:

\[
\Pr(P\text{ chooses right})
=1-\sum_{k=0}^{9}
{2001\choose k}.005^k.995^{2001-k}
\simeq .543.
\]

Except on an extraordinarily improbable event, both sample medians are zero and \(Cc=P\). For example, the probability of a nonzero 201-sample median is bounded above by \(2^{201}(.005)^{101}\).

Consequently the expected \(H\), averaging even over training-library realizations, is approximately

\[
(.635-.543)(.0002)
\simeq+0.0000184\ {\rm mm}.
\]

The magnitude is deliberately small; the sign is the point. The smaller sample has a higher probability of making the right discrete decision because of the location of the decision boundary relative to integer counts. The 201 donors may be a subset of the 2,001 donors; independence between the two estimates is unnecessary for this calculation.

This is a counterexample to a general conservativeness claim under a common IID unknown law. It does not contradict the strong fitted-pooled-law null.

**Keep the full pool for its deterministic definition, not because it guarantees a harder test.**

### 4.4 A pooled geometric median tie can materially change the decomposition

Odd equal-weight neighborhoods have a unique framewise Euclidean geometric median. For an even sample, nonuniqueness can arise when the observations are collinear and the middle two locations are distinct.

To see why collinearity matters, two distinct minimizers would require equality in the convexity inequalities for every distance term along the segment joining them. This forces all observations onto that line. The problem then reduces to a scalar absolute-deviation median.

Consider the following one-dimensional example repeated across frames:

- \(p=3\).
- Half the pooled residuals are \(-1\), half \(+1\).
- The local neighborhood consists entirely of \(+1\).
- The actual residual is \(u=p+1\).
- The menu is \(p-1,\ p+1.5\).

Every \(b_0\in[-1,1]\) is a legitimate pooled median. Both \(Q\) and \(M\) choose \(p+1.5\); \(P\) chooses \(p-1\).

If \(b_0=1\), then \(Cc=P\). If \(b_0=0\), the recentered pooled scenarios are \(p,p+2\), and \(Cc\) chooses \(p+1.5\).

| Pooled median selection | \(T\) | \(H\) | \(K\) |
|---|---:|---:|---:|
| \(b_0=1\) | −1.5 | +1.5 | 0 |
| \(b_0=0\) | 0 | 0 | +1.5 |

Neither row depends on an action-score tie.

The invariant totals \(T+H\) and \(H+K\) are unchanged. But attribution between \(H\) and \(K\) moves completely.

**Smallest repair:** when the framewise geometric median is nonunique, choose the midpoint of the minimizing segment, equivalently the midpoint of the two central ordered locations along the common line. Use the unique geometric median otherwise. Specify deterministic numerical convergence and degeneracy handling.

There is no need to discard a donor merely to make the pooled count odd. The midpoint rule is also translation- and rotation-equivariant.

---

## 5. Gates, legal projection, and the action-distance cap

### 5.1 Projection is not direct execution of the median

The existing W-median diagnostic evaluates \(m_i\) itself. The new \(M\) evaluates a legal displacement nearest to \(m_i\). These answer different questions.

Indeed, using W's scenarios,

\[
J_Q(m_i)\le J_Q(d_i^Q)\le J_Q(d_i^M).
\]

The first inequality is unconstrained optimality; the second is legal-menu optimality.

A positive \(T+H\) does not imply a positive W-versus-own-median comparison. The numerical worlds above illustrate exactly this.

### 5.2 Specify the projection gate unambiguously

There are two plausible meanings of “the median projection passes W's gate”:

\[
B_i^{\rm point}
=\mathbf1\{L(m_i)-L(m_i-d_i^M)>\tau_W\},
\]

or

\[
B_i^{Q}
=\mathbf1\{J_Q(0)-J_Q(d_i^M)>\tau_W\}.
\]

The former is the projection rule's own point-based score at W's threshold. The latter asks whether W's scenario score would authorize the projection. They are different. In particular, \(B^Q\le A\), while that need not hold for \(B^{\rm point}\).

I would use the point-score definition if the intended comparison is with a point-based projection, and name it explicitly.

For the chosen \(B\), report the contributions on \(A B\) and \(A(1-B)\) separately. On the latter, the relevant comparison against abstention is \(G(Q)\), not \(G(Q)-G(M)\).

If an actual alternative gated-policy contrast is reported, its full identity is

\[
\begin{aligned}
\langle AG(Q)-BG(M)\rangle
={}&\langle AB[G(Q)-G(M)]\rangle\\
&+\langle A(1-B)G(Q)\rangle\\
&-\langle(1-A)BG(M)\rangle.
\end{aligned}
\]

Retain the common whole-support denominator.

#### Numerical gate counterexample

Use \(X\) as the fitted local law, the same two relative menu actions, but \(m=(0,.6)\) and \(\tau=0\).

The W predicted baseline loss is

\[
.8\sqrt{1.36}+.2(.6)=1.052952.
\]

W selects \(a\) with predicted loss \(1\), so it acts. The projection \(b\) fails both gate definitions above.

Now let the actual residual be zero. The realized gains are

\[
G(Q)=-\sqrt{1.36}=-1.166190,\qquad
G(M)=-1.4.
\]

The scenario ranking beats the forced projection by \(+0.233810\), but loses to abstention by \(1.166190\).

This is a decisive reason to retain the proposed gate-failure audit.

### 5.3 The cap is exact and useful

Since \(L\) is a norm on the trajectory space, the reverse triangle inequality gives

\[
|L(u_i-d_i^{Cc})-L(u_i-d_i^Q)|
\le L(d_i^Q-d_i^{Cc}).
\]

Therefore

\[
\boxed{|H|\le
C_H:=\left\langle A_iL(d_i^Q-d_i^{Cc})\right\rangle.}
\]

The bound is sharp: taking \(u_i=d_i^Q\) attains the positive pointwise bound.

Report, in addition to its forced-action analogue:

- Exposure to \(\kappa=1\).
- Exposure to \(A=1,\kappa=1\).
- Frequency of an actual displacement change between \(Q\) and \(Cc\).
- \(C_H\) in mm.

A near-zero \(H\) with a near-zero cap says little about the existence of useful uncertainty information. The available actions hardly permit the ranking rules to disagree.

---

## 6. Implications for the main forecaster comparison

The primary algebra is correct on common support with common weighting:

\[
I=(W-S)-(R-CG),\qquad
F1=(S-CG)+I.
\]

This is an exact difference-in-differences identity. It is not an attribution of \(I\) to learned uncertainty.

In particular:

- \(F2\) and \(F3\) include changes in fitted centers, selected recipes, gates, and potentially \(\kappa\).
- \(F4>0\) supports an advantage over that borrowed-menu policy under the prescribed training opportunities. It does not establish superiority over direct correction.
- A small old \(S-CG\) gap can be overturned by a small \(I\). A large negative old gap requires a correspondingly large positive \(I\). Nothing in the synthetic examples determines the actual \(I\)'s.
- The 101-neighbor sensitivity reselects entire arms. It is a sensitivity analysis of the fitted policy family, not an isolated experiment in changing donor count.

There is a useful theoretical benchmark. If W and a direct rule used the *same* conditionally correct scenario law and the same gate threshold, the direct median would have at least as much predicted and true conditional expected gain as W. It would pass the gate whenever W did. The legal constraint cannot improve the conditional optimum under that law.

W can nevertheless outperform R in actual held-out data because the scenarios are estimated and possibly misspecified, the restriction to a legal menu can regularize a noisy decision, and the arms have independently selected centers and gates.

Thus a positive \(F1\) would be an interesting empirical decision result. It would not establish that W's estimated uncertainty law is correct, or that constrained correction is intrinsically superior to unconstrained correction.

Likewise, because the tuning tie favors \(\kappa=0\), the primary comparison should be described as one in which both policies **were offered** empirical scenarios, not necessarily one in which both ultimately used them.

### Inference

I would retain the proposed paired scene-level resampling, with these qualifications:

1. Average the three fitted seeds equally within the stipulated scene analysis. Do not count them as independent additional scenes.
2. Use common scene draws across contrasts and models, recomputing each model's appropriate support denominator. Recompute \(I\), \(F1\), and the diagnostic differences within draws, not from marginal interval endpoints.
3. Keep the fitted rules and training donor pools fixed. Interpret the resulting uncertainty as conditional on the fitted analyses, not as a full retraining or model-selection uncertainty assessment.
4. If reassignment is evaluated as a population-of-targets double average, the target weights in **both** roles should be recomputed during scene resampling. An alternative is to freeze the reassigned reference libraries and their assignments and explicitly report a conditional audit of those assignments.
5. Different replaceable supports preclude interpreting model-specific effect differences as pure differences in forecaster quality. Shared scenes make the estimates correlated, not automatically comparable on identical populations.

Given the post-first-read status, the diagnostic family should be frozen before any further outcome use and treated as secondary. If formal positive claims across several models or components are contemplated, their multiplicity treatment also needs to be fixed beforehand.

---

## 7. Computational feasibility and the smallest worthwhile design

For \(s\) swaps and \(n_0\) pooled donors, one full-pool action optimization costs approximately \(30sn_0\) planar distance computations per target.

For \(s=300\) and \(n_0=3{,}000\):

| Additional ranking calculation | Planar distances per target |
|---|---:|
| Point projection \(M\) | 9,000 |
| One local 201-donor ranking | 1,809,000 |
| One full-pool ranking | 27,000,000 |
| Both \(Cc\) and \(P\) | 54,000,000 |
| Four reassigned 201-donor rankings | 7,236,000 |

These are substantial costs, but they require no additional fitted forecasters or calibration models.

Several exact economies are available:

- Skip all redundant rankings on \(\kappa=0\) recipes.
- Cache the pooled median and donor arrays once for every genuinely identical eligible training pool.
- Reuse W's original selected actions and gate scores.
- Evaluate the full-pool scores in batches, without materializing the entire swap-by-donor-by-frame array.
- Reuse the common per-frame functions
  \[
  f_h(x)=\frac1{n_0}\sum_j
  \|x-\kappa(e_{jh}-b_{0h})\|_2
  \]
  for the translated \(Cc\) and \(P\) queries if both are needed.
- If using approximations for acceleration, certify action selection. For example, \(f_h\) is 1-Lipschitz; score bounds from approximated query locations can eliminate clearly inferior actions, with exact refinement for unresolved candidates and ties.

Replacing expected Euclidean distances with squared distances or simply distances to the mean would change the scientific question.

For reassignment, evaluating the complete target-by-target action matrix is usually unnecessary. A small, precommitted number of balanced uniform permutations within each eligible block estimates the independent-assignment benchmark. For unequal target weights, use a corresponding weighted assignment scheme. Keep the assignment design independent of held-out outcomes and report its Monte Carlo variability.

### My recommendation

I would make the following binding distinction.

**Policy study — unchanged**

- \(F1=W-R\) remains primary.
- Retain \(F2,F3,F4,I\) and the existing W-versus-own-median diagnostic.
- Retain the independently reselected 101-neighbor sensitivity.
- No diagnostic may affect recipe selection, gate selection, the primary support, or the designation of a winning policy.

**One secondary ranking audit — at 201 neighbors**

- Retain \(Q,Cc,M\).
- Compute \(T,H,T+H\).
- Add the independent centered-library assignment benchmark \(V_\perp\), giving \(H_{\rm match}\) and its algebraic remainder.
- Use the same saved counterfactual actions for W-mask and forced-action reporting. Emphasize forced matching when discussing assignment rather than gate selection.
- Retain the projection-gate audit, exposure counts, and action-distance cap.
- Specify the pooled median midpoint convention.

**Do not prioritize \(P\) merely to estimate \(K\).** If the raw all-donor substitution is independently important, retain \(P\) and report \(H+K\) under its restricted ranking-stage interpretation. If the actual interest is whether the local center was preferable for direct correction, use \(K_{\rm direct}\) instead.

If even one full-pool optimization is too expensive, \(Q,M,V_\perp\) alone still give a useful decomposition:

\[
V(Q)-V(M)
=
[V(Q)-V_\perp]+[V_\perp-V(M)].
\]

That smaller design distinguishes linked from unlinked local rules but relinquishes the particular pooled-law comparison. It is preferable to quietly approximating \(Cc\) by arbitrary donor subsampling and continuing to call it the full-pool control.

### Statements to retain or remove

| Statement | Recommendation |
|---|---|
| “The local scenario ranking improved held-out gain over projection at the same fitted median.” | Keep if supported by \(T+H\), with the mask specified. |
| “The local centered ranking improved on a common empirical centered ranking.” | Keep if supported by \(H\). |
| “Assigning local centered libraries to their own targets improved on independent assignment.” | Keep if supported by the matching diagnostic, with the decision-environment qualification. |
| “Positive \(H\) proves useful speed-dependent uncertainty.” | Remove. |
| “The full pool makes positive \(H\) a more demanding test.” | Remove as a general claim. |
| “Positive \(K\) means speed moved the direct forecast in the right direction.” | Remove. |
| “\(H+K\) measures the total benefit of speed matching.” | Replace by “local versus all-donor ranking at W's fixed recipe and mask.” |
| “The experiment identifies a useful joint trajectory uncertainty distribution.” | Remove. |

### Suggested methods paragraph

> The primary comparison will be the paired held-out realized-gain difference between the separately tuned scenario-enabled swap and direct-correction policies. We will additionally conduct a non-reoptimized ranking audit using the saved 201-neighbor swap-policy recipes, with all training-fold exclusions preserved. At each target's fitted local geometric median, we will compare the selected complete legal trajectory with the legal projection of that median and with the trajectory minimizing expected ADE under the entire eligible donor library recentered to that median. Nonunique pooled framewise geometric medians will be resolved by the midpoint of the minimizing segment. To distinguish target-library assignment from differences between ranking rules, we will also evaluate independently reassigned intact centered local libraries within identical training-recipe and eligibility blocks, retaining the target's center, legal menu, and menu-order tie rule. Assignment averaging will use a prespecified outcome-independent permutation scheme. Contrasts will be computed both on the original swap-policy execution mask, retaining zeros on the whole eligible support, and with actions forced on all eligible windows. We will separately report projection-gate failures, comparisons with abstention, nonzero-scale exposure, and the action-distance bound. The three fitted seeds will receive equal weight within scene, and paired contrasts will be recomputed on common scene draws conditional on the fitted policies, training libraries, and prespecified audit assignments. These diagnostics will not enter tuning or alter the primary policy comparison.

**Bottom line:** the proposed third revision is a valid ranking audit after correcting its interpretations and its pooled-median tie convention. The most valuable additional discrimination is not another fitted arm or another neighborhood size. It is the distinction between **having multiple local ranking rules** and **benefiting from giving each target the right one**. That is a scientifically meaningful secondary result if supported, but it is not necessary to make a new paper-level claim about learned forecasting uncertainty.