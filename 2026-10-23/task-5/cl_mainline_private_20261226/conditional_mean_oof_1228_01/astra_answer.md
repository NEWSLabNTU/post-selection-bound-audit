# Methods assessment

## Bottom line

There are three different answers, depending on what is meant by “using the OOF predictions.”

- **At the population level, with the joint law of the full decision-time information \(X\) and the teacher action \(S\), the desired bound is identified without outcomes.** In fact, \(B\) itself is identified. The proposed null inequality is correct and, for a single fitted system under the stated assumptions, essentially sharp.
- **With only the aggregate imitation error, the proposal cannot work as an information diagnostic.** The straightforward upper bound from that error also upper-bounds the contrast under *every alternative*, not just the null.
- **With a finite OOF table containing full \(X,S,f,a\), but unrestricted conditional means and effectively unique \(X\)'s, there is no generally informative, uniformly honest upper bound.** This is a finite-sample impossibility, not just a concern about the accuracy of the particular student.

There is a useful exception. If the existing rows contain genuine replication at the relevant conditioning level, or if a defensible quantitative restriction on variation within predeclared groups is available, a small label-free aggregate can support the proposed inference. There is also a direct finite-sample test of the broad null using a related aggregate, without having to estimate population \(B\) first.

My recommendation is to establish whether that exception is available **before** treating the fixed-weight contrast as anything more than a comparison of two prediction procedures.

---

## 1. The population inequality, and how strong it actually is

Work first with one frozen outer-fold pipeline and one fitted instance, and a fresh eligible evaluation unit. For the overall estimand, take the specified mixture over folds, scenes, windows and fitted instances. Include the fold and instance identity in the conditioning information. In particular, compute losses per instance before averaging.

Include in \(X\) the frozen functions and the pre-query quantities needed to make \(d,a,f\) measurable. This makes the claim conditional on those quantities and on eligibility. If the calibrated baseline prediction is included too, independence concerning the residual \(U\) can also be interpreted as independence concerning the original future trajectory, conditional on that baseline.

These are substantive choices of information set. Conditioning on the entire raw scene, for example, could make the menu deterministic and the proposed independence null automatically true.

Use the following notation:

\[
\begin{split}
 Z &= U-d-af,\\
 R &= a(S-f),\\
 \mu(X)&=E[R\mid X]=a(m(X)-f(X)),\\
 \Delta &=J(Z)-J(Z-R),\\
 A&=EJ(R).
\end{split}
\]

Thus \(\Gamma=E\Delta\) and \(B=EJ(\mu)\). All zeros due to abstention are retained in \(S\).

Two inequalities are fundamental:

\[
\boxed{|\Delta|\le J(R)}
\qquad\text{and consequently}\qquad
\boxed{|\Gamma|\le A.}                                      \tag{1}
\]

They hold without any null hypothesis.

### Under the null

The broad null implies the weaker condition

\[
H_{\rm mean}:\qquad E[S\mid X,U]=m(X),
\]

because the selected action is a fixed function of \(X,M\).

Under \(H_{\rm mean}\), conditional Jensen gives

\[
E[J(Z-R)\mid X,U]\ge J(Z-\mu).
\]

Writing \(L_m=EJ(U-d-am)\), we have

\[
\boxed{\Gamma\le L_f-L_m\le B\le A.}                       \tag{2}
\]

The first inequality comes from conditional convexity, the second from the triangle inequality, and the last from Jensen.

There is also a quantitative version **without** the null:

\[
\boxed{
\Gamma-B
\le E\left[aJ\big(E[S\mid X,U]-m(X)\big)\right].
}                                                           \tag{3}
\]

To obtain it, apply conditional Jensen using \(E[S\mid X,U]\) in place of \(m\), and then the triangle inequality.

Thus a sound demonstration that \(\Gamma>B\) would show more than failure of the broad menu-independence null. It would show failure of conditional **mean** independence of the selected action, on a part of the population with positive fusion weight. It would also imply \(V<L_m\): the actual action beats substitution of the true conditional mean at these frozen coefficients.

A positive \(\Gamma\) alone does not imply any of this.

### Is there a stronger label-free population bound?

For one fitted system, given the joint law of \(X,S,f,a,d\) and no additional restrictions on \(U\), the answer is essentially no:

\[
\boxed{\sup_{U\perp M\mid X}\Gamma=B.}                     \tag{4}
\]

Here the supremum varies the conditional law of outcomes, keeping the label-free law fixed.

**Proof.** For each frame choose a unit vector \(h_t(X)\) in the direction of \(\mu_t(X)\), with an arbitrary unit vector where \(\mu_t=0\). Consider null worlds with

\[
U=d+af+c h(X).
\]

The outcome is deterministic given \(X\), so the broad null holds. Frame by frame, as \(c\to\infty\),

\[
\|c h_t\|_2-\|c h_t-R_t\|_2\longrightarrow h_t^\top R_t.
\]

The difference is bounded in absolute value by \(\|R_t\|_2\). Assuming \(A<\infty\), dominated convergence yields

\[
\Gamma\longrightarrow
E\left[\frac1T\sum_t h_t^\top\mu_t\right]=B.
\]

Equation (2) supplies the opposite inequality. \(\square\)

The supremum need not be attained at a finite outcome in every distribution. But it is attained in important cases, including World D. Also, \(U=d+af\) attains \(\Gamma=-A\) under the null. Mixing null outcome laws therefore makes every contrast in \([-A,B)\) compatible with the null for this single-system problem.

This is a reason to focus on estimating \(B\), rather than looking for a better generic application of convexity.

**Shared-target qualification.** The single-system supremum need not be jointly attainable for several fits sharing one physical future. For example, if \(P_r\) is the absolute student-path prediction for fit \(r\), a potentially stronger bound for the average, under the respective mean nulls, is

\[
E\sup_y\frac13\sum_{r=1}^3
\left[J(y-P_r)-J(y-P_r-\mu_r)\right]
\le \frac13\sum_r B_r.
\]

This follows by applying Jensen per fit and then maximizing over a *common* future. It can matter if the directions of the mean errors conflict. It still requires information about the \(\mu_r\)'s. It does not provide a general escape from the identification problem below; identical or aligned fits are permitted by the setup.

### Information is not the same as decision value

There are several one-way implications here.

- \(\Gamma>0\) establishes an advantage in expected displacement loss over this particular student substitution, at these coefficients. It is not evidence by itself of additional information given \(X\).
- \(\Gamma>B\) establishes conditional dependence as above, but does not establish superiority to every \(X\)-only prediction procedure.
- Conditional dependence need not produce a positive \(\Gamma\). An informative menu could be used badly, gated out, or assigned negligible weight.
- Neither result alone establishes a net economic benefit after query costs.

For a concrete example of the second point, use a single coordinate repeated over frames, \(X\) constant, \(S=\pm1\) equally likely, \(f=m=0\), \(a=1,d=0\). Let \(U\in\{-1,1\}\), with

\[
P(U=1\mid S=1)=1,\qquad P(U=1\mid S=-1)=0.6.
\]

Then \(L_f=1\), \(V=0.6\), and \(\Gamma=0.4>B=0\). Yet the optimal absolute-loss prediction is \(+1\) both with and without the menu, with risk \(0.4\). There is information, but no improvement in optimal risk for this loss.

Conversely, expensive computation of a function already determined by \(X\) can have substantial practical value compared with an available cheap approximation. World D is exactly such an example.

---

## 2. What the label-free predictions identify

Use the frame-normalized Euclidean inner product and norm

\[
\langle v,w\rangle_T=\frac1T\sum_t v_t^\top w_t,\qquad
\|v\|_T^2=\langle v,v\rangle_T.
\]

In particular \(J(v)\le\|v\|_T=\|v\|_{60}/\sqrt T\).

### Full population law

The functional of interest has a useful dual representation:

\[
\boxed{
B=\sup_{\substack{h=h(X)\\\|h_t(X)\|_2\le1}}
E\langle h(X),R\rangle_T.
}                                                           \tag{5}
\]

The optimizing direction is the direction of the conditional mean residual, frame by frame. This representation makes the problem quite transparent:

- \(B\) is entirely determined by the joint population law of \(X,R\).
- A particular fitted residual predictor or direction provides a **lower bound** on \(B\), not generally an upper bound.
- A student that passes many residual-orthogonality checks can still miss a direction outside the tested function class.

For a coarsening \(G=g(X)\), define

\[
\mu_G=E[R\mid G],\qquad H_G=EJ(\mu_G).
\]

Then

\[
\boxed{H_G\le B\le A.}                                      \tag{6}
\]

In particular, averaging residuals by speed, student prediction or prior-output group normally goes in the wrong direction for the requested upper bound.

The definition using \(R=a(S-f)\) is intentional. If \(a,f\) vary within groups, averaging unweighted teacher actions instead does not target this functional.

A post-query score that also uses the menu is not necessarily a coarsening of \(X\) at all, so (6) cannot automatically be applied to it.

### Aggregate imitation error

Define

\[
Q=E\|R\|_T^2,\qquad
W=E\|R-\mu(X)\|_T^2.
\]

The exact squared-error decomposition is

\[
Q=E\|\mu(X)\|_T^2+W,\qquad
W=E\left[a^2\frac{\operatorname{tr}\operatorname{Cov}(S\mid X)}{T}\right].
\]

Consequently,

\[
\boxed{B^2\le Q-W.}                                         \tag{7}
\]

This is potentially useful **only if there is a lower bound on \(W\)**.

Without one, the available inequalities include

\[
|\Gamma|\le A\le\sqrt Q
\]

and, for the ordinary unweighted imitation MSE,

\[
|\Gamma|\le A
\le \sqrt{E[a^2]\frac{E\|S-f\|_{60}^2}{T}}.                \tag{8}
\]

The last inequality is Cauchy–Schwarz, not an assumption that the weights are independent of the errors.

The problem is stronger than saying these bounds may be loose. **They cannot certify \(\Gamma>B\) in any population in which the quantities are computed consistently**, because they also bound \(\Gamma\) under the alternative.

The same obstruction holds algebraically on the same realized sample.

A dimensionless squared-error reduction versus zero, without its denominator, does not even give the length scale needed for (8). Providing the denominator and the weight moments fixes that issue but not the fundamental problem.

If someone could supply a genuine lower bound \(W\ge w_0\), the situation would change. A sufficient population criterion would be

\[
\Gamma>0,\qquad w_0>Q-\Gamma^2.                              \tag{9}
\]

This gives a useful sensitivity threshold for a claim about irreducible action variation. Nothing in the described training protocol supplies \(w_0\).

In particular, a high imitation score is not evidence that most of the remaining imitation error is irreducible.

---

## 3. The stipulated worlds

All vectors in this section are repeated at every frame.

For both worlds,

\[
R=(0,\sigma),\quad J(R)=1,\quad \|R\|_T^2=1.
\]

Also \(V=0\) and \(L_f=1\).

| Quantity | World D: \(\sigma=xy\) | World N: independent \(\sigma\) |
|---|---:|---:|
| \(m(X)\) | \((1,xy)\) | \((1,0)\) |
| \(B\) | \(1\) | \(0\) |
| \(A\) | \(1\) | \(1\) |
| \(Q\) | \(1\) | \(1\) |
| \(W\) | \(0\) | \(1\) |
| Squared imitation reduction versus zero | \(1/2\) | \(1/2\) |
| \(\Gamma\) | \(1\) | \(1\) |
| Broad null given full \(X\) | True | False |

In D, both \(U\) and the entire singleton menu are determined by \(X\); conditional independence holds. The additive student has an approximation error of one unit. Equation (2) holds at equality.

In N, the student is exactly the conditional mean. The menu reveals the remaining sign perfectly.

The donor checks agree as stipulated:

\[
EJ\big((1,\sigma)-(1,\tau)\big)
=E|\sigma-\tau|=1.
\]

The expected difference of unit-direction projections onto the actual direction is

\[
1-E\frac{1+\sigma\tau}{2}=\frac12.
\]

Both teacher and donor have norm \(\sqrt2\), inner product \(4\) with \(p\), and distance \(\sqrt{10}\) from \(p\). These matching properties do not distinguish the worlds.

### What retaining \(X\) changes

If only the constant student prediction, the prior \(p\), the stated scores, and the action and donor outputs are retained, their joint law is the same in both worlds. Even adding the outcomes to that reduced record would not distinguish these two constructions.

Conditioning on that reduced pre-query information gives a conditional mean action \((1,0)\) in both worlds. It is the wrong conditioning set for the question about full \(X\).

If \(x,y\) are retained, the joint laws are **not** the same. A particularly simple label-free check is

\[
C_{xy}=E[xy\,\sigma]
=
\begin{cases}
1 & \text{D},\\
0 & \text{N}.
\end{cases}
\]

Under N, the probability of agreement with \(xy\) on all \(n\) independent rows is \(2^{-n}\). This is a very good discriminator for these specified worlds. It is not a general certificate that all other possible interactions have been excluded.

A genuinely nonparametric procedure for the four-state problem is to use all four conditional cells:

\[
\widehat H_X
=\frac1n\sum_{g\in\{-1,1\}^2}
\left|\sum_{i:X_i=g}\sigma_i\right|.                       \tag{10}
\]

In D this is identically 1. In N, conditional on the cell counts,

\[
E[\widehat H_X\mid (n_g)]
\le\frac1n\sum_g\sqrt{n_g}
\le\sqrt{\frac4n}.
\]

Below I give a confidence bound that turns this type of statistic into an honest upper bound when the conditioning cells are legitimate.

A useful interpolation is to take \(\sigma=xy\) with probability \(\rho\), and otherwise draw a fresh independent sign. Then

\[
m=(1,\rho xy),\qquad B=\rho,\qquad W=1-\rho^2,\qquad
\Gamma=A=1,\quad 0\le\rho\le1.
\]

The motif persists continuously between the two endpoints.

### The 256-state finite-feature variant

Let \(b_1=E_i|c_i|\) and \(b_2=E_i c_i^2\). Under the stipulated orthogonality and symmetry:

\[
\begin{array}{c|cc}
&\text{D}&\text{N}\\ \hline
B&b_1&0\\
A=\Gamma&b_1&b_1\\
Q&b_2&b_2\\
W&0&b_2
\end{array}
\]

A fixed finite feature regression may have zero vertical prediction in both. Its normal equations cannot detect the missing component in D.

But if the actual state identifiers are retained and replicated, grouping by all 256 states works in principle. In N the analogue of (10) has expectation at most

\[
\sqrt{\frac{256 b_2}{n}},
\]

whereas in D it is the sample mean of \(|c_i|\).

This distinguishes **lack of representational power in a specified student** from **lack of information in the retained covariates**. Even an injective feature representation could in principle identify the conditional law while a linear predictor on those features fails badly.

---

## 4. Why the unrestricted finite-sample problem cannot generally be solved

First distinguish three quantities:

1. The population \(B=EJ(\mu(X))\).
2. The error on the realized evaluation design using the *true* conditional mean,
   \[
   B_n^X=\frac1n\sum_i J(\mu(X_i)).
   \]
3. The conditional-mean functional of the **empirical distribution**,
   \[
   B(P_n)=\frac1n\sum_x n_x J(\bar R_x).
   \]

The third is observable with full rows. It is not the second. When every \(X_i\) is unique, the empirical conditional law is degenerate and

\[
B(P_n)=\widehat A=\frac1n\sum_i J(R_i).
\]

But \(|\widehat\Gamma|\le\widehat A\) on exactly the same sample. The proposed diagnostic is then vacuous.

Also, the population null does not impose a deterministic inequality \(\widehat\Gamma\le B_n^X\) on every realized sample. For example, change the sign worlds so that \(S=(1,\sigma)\) and \(U=(1,\zeta)\) have independent fair signs conditional on a constant \(X\). Then \(B=0\), \(\Gamma=0\), but each realized contrast is \(\sigma\zeta=\pm1\). A positive sample contrast is quite possible.

### A finite-sample indistinguishability argument

Consider a prior with \(K\) equiprobable states. Keep the same action, student, outcome and donor construction as in the sign examples.

For each fixed table \(b=(b_1,\ldots,b_K)\), \(b_i\in\{-1,1\}\), construct a world

\[
\sigma=b_X.
\]

Every such world satisfies the broad null and has \(B=B_n^X=A=\Gamma=1\).

Compare with N, where \(\sigma\) is an independent fair sign, giving \(B=B_n^X=0\), \(A=\Gamma=1\).

For a lower-bound argument, choose a random table of independent fair signs once, and then freeze it. Conditional on no repeated \(X\) in the sample, the mixture of these deterministic null worlds has exactly the observation law of N, including the full \(X\)'s. The probability of any repeated state is at most

\[
\frac{n(n-1)}{2K}.
\]

Therefore, if an upper confidence bound \(U_B\) has coverage at least \(1-\alpha\) under every deterministic table, then in N

\[
\boxed{
P_N(U_B\ge1)
\ge 1-\alpha-\frac{n(n-1)}{2K}.
}                                                           \tag{11}
\]

This applies to a bound on either population \(B\) or \(B_n^X\). The supplied population contrast is exactly 1 in *every* world here.

For \(K\) sufficiently large compared with \(n^2\), an honest procedure must almost always give a useless bound in a world where the true student mean-fitting error is zero. A test of conditional information faces the corresponding power limitation.

This argument does not require a poorly selected regression algorithm. It applies to arbitrary analysis of the finite records. Common additional outputs can be included in the construction, and the three fits can be identical copies. Shared-target dependence therefore does not rescue the general problem.

### This is not just a large-discrete-support artifact

For an atomless \(X\), the same argument has a general form. Represent conditional observations as \(F(X,\xi)\), with an independent random seed \(\xi\). Partition \(X\) into \(K\) equal-probability cells, independently choose one seed per cell, and freeze the seed table. Under each frozen table, the observations are deterministic functions of \(X\), so the null holds and \(B=A\) for that law.

For bounded residuals, the frozen-table population \(A\)'s concentrate around the original population \(A\) as \(K\) grows. Meanwhile the mixture of finite-sample laws differs from the original sampling law by at most the collision probability above. Thus, in the unrestricted atomless problem, a uniformly valid upper bound based on finite observations generally has to cover the trivial ceiling \(A\) as well. The explicit sign example already establishes the obstruction even when an exact population contrast is supplied.

There is no contradiction with population identification. For a fixed distribution, refining finite partitions can consistently recover the conditional mean functional as sample size tends to infinity. What is missing is a **controlled finite-sample approximation error**. Mere continuity with no quantitative modulus, or a flexible regression that happens to validate well, does not supply one.

---

## 5. A useful measurement from existing rows

If full rows are available, I would consider the following measurement, subject to an explicit conditioning justification.

Take a predeclared partition \(G=g(X)\). Do this within the applicable fold and fit, not by pooling residual vectors across fits. Define

\[
\bar R_g=\frac1{n_g}\sum_{i:G_i=g}R_i.
\]

The primary aggregate is

\[
\boxed{
\widehat H_G=\frac1n\sum_g n_g J(\bar R_g).
}                                                           \tag{12}
\]

A useful companion aggregate is

\[
\boxed{
\widehat W_G=\frac1n\sum_i\|R_i-\bar R_{G_i}\|_T^2.
}                                                           \tag{13}
\]

Both are label-free. They can be computed by streaming counts, 60-vector sums within groups and a running total of \(\|R_i\|_T^2\), since

\[
\widehat W_G
=\frac1n\left(\sum_i\|R_i\|_T^2
-\sum_g n_g\|\bar R_g\|_T^2\right).
\]

The retained outputs could just be the two scalars, the sample size and some group occupancy information per fold/fit. Retaining \(\widehat A\) is also useful as an arithmetic ceiling, but not as a certificate.

There are two distinct ways these measurements can change a scientific conclusion.

### 5.1 A population upper bound on \(B\)

Define the unresolved variation in the conditional mean residual by

\[
D_G=EJ\big(\mu(X)-\mu_G\big).
\]

By the triangle inequality,

\[
\boxed{H_G\le B\le H_G+D_G.}                                 \tag{14}
\]

An extra assumption \(D_G\le\delta\), in displacement units, is sufficient. It need not assert that the student is optimal.

Examples of legitimate justifications would be:

- \(G\) is exact full \(X\) on a finite or replicated support.
- The conditional mean residual is known to be constant within \(G\).
- There is a justified numerical regularity bound
  \[
  J(\mu(x)-\mu(x'))\le L\,r(x,x')
  \]
  and all groups have diameter at most \(h\) in that metric. Then \(D_G\le Lh\).

Even constancy of the mean residual is stronger than necessary for \(H_G=B\). Equality also holds if, within each group and frame, the conditional mean residuals all lie on a common nonnegative ray. It is cancellation of *mean directions* within groups that creates the Jensen gap.

The assumption in (14) should not be inferred from small empirical within-group errors. Indeed, at the population level,

\[
E\|R-\mu_G\|_T^2
=W+E\|\mu-\mu_G\|_T^2.
\]

The within-group variance includes both the irreducible variation and precisely the unresolved mean structure of concern. Treating it all as irreducible noise would give a false result in D.

#### An honest one-sided confidence bound

Here is a simple finite-sample result, to separate the approximation issue from the sampling issue.

Suppose there are \(n\) independent eligible scenes for this fixed pipeline, one observation per scene for now, and a known population bound \(J(R)\le C\). The grouping is fixed independently of the evaluation sample. Then

\[
E\widehat H_G\ge H_G.
\]

For example, write \(\widehat H_G=\sum_g J(n^{-1}\sum_i1_{\{G_i=g\}}R_i)\) and apply Jensen to each group. Replacing one observation changes \(\widehat H_G\) by at most \(2C/n\). The bounded-differences inequality consequently gives, with probability at least \(1-\alpha\),

\[
\boxed{
B\le \widehat H_G+
C\sqrt{\frac{2\log(1/\alpha)}{n}}+\delta.
}                                                           \tag{15}
\]

No outcome labels are needed. There is no requirement for the empirical group norm to be unbiased. Its upward sampling bias is in the conservative direction.

The bound can be statistically uninformative when groups are sparse. For a finite partition of \(K_G\) groups,

\[
E|\widehat H_G-H_G|
\le \sqrt{\frac{K_G E\|R\|_T^2}{n}},
\]

which follows by bounding the sum of the norms of the group-vector estimation errors by Cauchy–Schwarz. This also explains the behavior of both synthetic examples.

If all cells are singletons, (12) is \(\widehat A\) and there is no gain.

The known bound \(C\) in (15) is an example of a sampling assumption, not something I infer from the problem. An observed maximum is not a valid substitute for a population bound. Without appropriate range or tail assumptions, even population means of unbounded observables need not admit useful distribution-free finite-sample upper confidence bounds.

#### Decision rule

Given a valid lower confidence bound \(\Gamma_L\) and a joint-confidence upper bound \(H_U\) on \(H_G\), the sensitivity threshold is

\[
\boxed{\delta_{\rm crit}=\Gamma_L-H_U.}                    \tag{16}
\]

A positive threshold means that the null is incompatible with the data **if** the unresolved conditional mean variation is smaller than that threshold. If it is nonpositive, no nonnegative \(\delta\) can certify the claim by this route.

This is a meaningful result to report even as a sensitivity analysis, if the proposed grouping and the magnitude of \(\delta_{\rm crit}\) have a defensible scientific interpretation. It is not an estimate of the unknown \(\delta\).

### 5.2 A direct finite-sample test of the broad null

There is a second use of the same aggregates that is particularly attractive if the future scoring pass supplies the **realized contrast on exactly these rows**.

This test does not require a known population bound on the action lengths. It is a test of the broad null, not a confidence bound on population \(B\).

For clarity, assume independent evaluation scenes within a fixed fold and fit, with one observation per scene. Define \(s(Z)\) frame by frame by

\[
s_t(Z)=
\begin{cases}
Z_t/\|Z_t\|_2,&Z_t\ne0,\\
0,&Z_t=0.
\end{cases}
\]

The supporting-plane inequality for \(J\) gives

\[
\Delta_i\le\langle s(Z_i),R_i\rangle_T.
\]

Condition on the label-free design \(\mathcal D=\{X_i,R_i\}_{i=1}^n\). Under the broad null,

\[
E[s(Z_i)\mid\mathcal D]=b(X_i),
\qquad b(x)=E[s(Z)\mid X=x].
\]

If \(G\) consists of exact \(X\) cells, \(b(X_i)\) is constant within each cell. Subtracting the cell means of the residuals gives

\[
\widehat\Gamma
\le \widehat H_G+
\frac1n\sum_i\langle s(Z_i), R_i-\bar R_{G_i}\rangle_T.
\]

The last sum has conditional expectation zero. Its terms are conditionally independent and bounded in absolute value by the *observed* \(\|R_i-\bar R_{G_i}\|_T\). Hoeffding's inequality yields

\[
\boxed{
P_{H_0}\left(
\widehat\Gamma>
\widehat H_G+\sqrt{\widehat W_G}
\sqrt{\frac{2\log(1/\alpha)}{n}}
\ \middle|\ \mathcal D
\right)\le\alpha .
}                                                           \tag{17}
\]

This is valid for the broad conditional-independence null. The weak mean null alone does not justify the conditioning on realized actions used here.

There are several appealing features of (17):

- It uses only two small label-free aggregates and the eventual scalar contrast.
- No outcome coordinates or per-row loss differences need to be reread.
- It accounts for stochastic fluctuations of the realized contrast, rather than asserting a deterministic sample-level null inequality.
- It needs no regression estimate of \(m\).

It also has exactly the right failure mode. With unique \(X\)'s, \(\widehat H_X=\widehat A\), \(\widehat W_X=0\), so rejection is impossible. With the four genuine states in the synthetic problem, D gives \(\widehat H_X=1,\widehat W_X=0\), whereas N gives small \(\widehat H_X\) and \(\widehat W_X\) approaching 1. A realized contrast of 1 can then reject for sufficiently many replicated scenes.

#### Coarse groups: a different sensitivity analysis

The same argument can be extended without pretending coarse groups are exact \(X\)'s. Let

\[
\eta_{\mathcal D}^2
=\frac1n\sum_i\|b(X_i)-\bar b_{G_i}\|_T^2,
\]

where \(\bar b_g\) is the average of the conditional outcome directions within the observed group. Under the broad null, Cauchy–Schwarz bounds the conditional expectation of the last sum in the proof by \(\eta_{\mathcal D}\sqrt{\widehat W_G}\). Thus, if one can justify \(\eta_{\mathcal D}\le\eta\), the rejection threshold becomes

\[
\boxed{
\widehat H_G+
\sqrt{\widehat W_G}
\left(\eta+\sqrt{\frac{2\log(1/\alpha)}{n}}\right).
}                                                           \tag{18}
\]

This is a restriction on the variation of **conditional outcome directions**, unlike (14), which is a restriction on conditional mean actions. It is an alternative bound on the same broad null, not an estimate of \(B\).

Without extra assumptions, \(\eta\le1\) is available automatically but is useless: the triangle and Cauchy–Schwarz inequalities give \(\widehat A\le\widehat H_G+\sqrt{\widehat W_G}\). A scientifically defensible smaller \(\eta\) would change the answer.

In D, grouping only by the constant student output would make \(\widehat H_G\) small and \(\widehat W_G\) near 1, but \(b(X)\) contains the hidden sign interaction. The needed small-\(\eta\) assumption fails. This is a direct stress test of the proposed extension.

---

## 6. Would the other proposed methods help?

### Paired residual products: yes, with genuine conditional replication

Suppose two records really do provide residuals \(R,R'\) from the same conditional action law given exactly the same \(X\), for the same fitted mapping and weights, independently conditional on \(X\). Then

\[
E\langle R,R'\rangle_T=E\|\mu(X)\|_T^2,
\]

and hence

\[
\boxed{B\le\sqrt{E\langle R,R'\rangle_T}.}                   \tag{19}
\]

Equivalently,

\[
W=\frac12 E\|R-R'\|_T^2.
\]

These identities show precisely why actual replication would be valuable. In the sign examples the expected product is 1 in D and 0 in N.

Full conditional independence of the replicas can even be weakened for an upper bound. If they have the correct conditional means and

\[
E\langle R-\mu,R'-\mu\rangle_T\ge-\epsilon,
\]

then \(B^2\le E\langle R,R'\rangle_T+\epsilon\). A justified nonnegative cross-covariance would be conservative.

For pairs of different but nearby \(X,X'\), with the original target marginals and conditionally independent residuals, the correction is explicit:

\[
E\|\mu(X)\|_T^2
=
E\langle R,R'\rangle_T+
\frac12E\|\mu(X)-\mu(X')\|_T^2.
\]

Thus proximity helps only with a bound on the last term. Matching also must preserve or correctly reweight to the original scene distribution; using only common, easily paired states can change the estimand.

These products require their own statistical uncertainty allowance. For example, for \(p\) independent genuine replica pairs with \(\|R\|_T,\|R'\|_T\le C_2\), an upper confidence bound on the product expectation is its sample mean plus \(C_2^2\sqrt{2\log(1/\alpha)/p}\).

### Three fitted instances are not those replicas

The conditional means, fitted functions, prior vectors, direct terms and actions can all differ by instance. Even if they were marginally similar, shared scene information can produce substantial conditional dependence.

Two instructive limiting cases are:

- All three fits give the same action on every scene. Their disagreement is zero, but they could be identical copies of World N, where the true conditional action variance is large.
- Two fits produce opposite deterministic sign functions of \(X\). Their disagreement is large, even though each has zero conditional action variance given its own information set.

Disagreement is therefore not a certified estimate or lower bound on \(W\). It is a measurement of another phenomenon unless assumptions connecting fits to conditional replicas are supplied.

### Additional students or an ensemble

If an additional student \(g(X)\) is fitted and independently evaluated against the same teacher, its squared-loss improvement over \(f\) satisfies, using unweighted notation,

\[
E\|S-f\|_T^2-E\|S-g\|_T^2
=E\|m-f\|_T^2-E\|m-g\|_T^2.
\]

A positive improvement demonstrates some missed predictable structure. Failure to find an improvement does not upper-bound what a better predictor could recover.

One can also use another student's residual direction in (5) to obtain a label-free lower bound on \(B\). Such a bound could be useful as a **falsification of the proposed certificate**: if it already exceeds the contrast, even perfect knowledge of \(B\) would not allow this particular diagnostic to succeed.

But there is no general upper bound from agreement among several approximators with unknown common bias. The finite-feature example was designed to exhibit that failure.

### Donors and conditional permutations

A genuine draw from \(M\mid X\), independent of the recipient's outcome and original menu conditional on \(X\), scored with the same recipient rule, could supply the kind of replication needed for (19). An exact conditional randomization mechanism could also support other null tests.

Speed matching does not establish these properties. Equal lengths, equal prior scores, donor-rule symmetry and mirror alignment do not establish them either. Permuting within empirically convenient groups silently imposes a conditional exchangeability assumption at that coarser level.

Moreover, changing the claim to independence given a smaller \(G\) is not merely a computational shortcut. It is a different null. If the selection rule itself uses components of \(X\) omitted from \(G\), even a test concerning \(S\) given \(G\) need not isolate information in the menu rather than in those omitted selection inputs.

---

## 7. Statistical implementation for the actual OOF structure

The preceding sampling results require a sampling model for evaluation scenes. Cross-fitting is useful for separating test actions and outcomes from the fitted student inputs, but does not itself confer conditional replication, approximation guarantees, or independent OOF rows.

For the described design I would use the following conventions.

1. **Freeze the comparison exactly as specified.** Same \(d,a\), same eligibility population, \(S=0\) on abstention, and use \(f\) without a teacher gate. The comparison with separately retrained combinations is a different estimand.

2. **Use scenes as the sampling units.** With several windows in a scene, preserve the prescribed within-scene weights. For (15), the bounded-differences calculation can use the total weighted residual norm bound per independent scene. Do not count windows or fitted instances as independent scenes.

3. **Compute the conditional-mean aggregates separately by fit and fold.** Average the resulting quantities with the prescribed weights. Pooling residual vectors across fits before applying \(J\) can manufacture cancellation that has nothing to do with the target \(B\).

4. **Handle overlapping fold training conservatively.** A clean route, assuming independent source scenes and proper splitting, is to establish bounds conditional on each fold's own training pipeline, allocate error probabilities across folds and fits, then combine the simultaneous bounds with the target weights. A union bound does not need independence between fitted pipelines. Conditioning simultaneously on all fitted OOF functions as though all held-out observations remained independent is not generally justified.

5. **For the conditional test (17), respect its stronger sampling requirements.** Apply it per fold and fit on independent scene observations. With dependent windows within scenes, conditioning on other windows' actions can reveal outcome information; a block version requires the corresponding scene-level conditional assumptions. One cannot merely increase \(n\) to the number of windows. Per-fit bounds can be combined by simultaneous coverage even if the only available outcome statistic is the weighted overall contrast.

6. **Use joint one-sided uncertainty for a population claim.** For example, combine a supplied lower confidence limit for \(\Gamma\) with upper limits for \(B\) using an allocated error budget. No assumption that the contrast and bound are independent is needed. Account for model or grouping selection if several claims are searched.

Paired scene resampling across a contrast is sensible for preserving common-scene dependence. It is not a justification for the grouping assumption or a solution to overlapping-training dependence by itself. Inference about new training runs, as opposed to the conditional performance of the fitted pipelines, would require additional justification.

---

## 8. What I would recommend putting in a paper

### If only the aggregate imitation score exists

Do not present it as bounding the approximation error to the conditional mean sufficiently for an information claim. Report it as an imitation result.

If the planned fixed-weight contrast is available, a defensible statement is:

> On the eligible evaluation population, replacing the selected menu action by the fitted pre-query student, while retaining the same direct correction and fusion coefficient, changed average displacement loss by [estimate and uncertainty]. This comparison measures performance relative to the specified student approximation. It does not distinguish information supplied by the menu from pre-query structure inadequately represented by that student.

That remains a scientifically legitimate comparison. A favorable contrast could support the practical usefulness of querying relative to that implementation, subject to costs.

### If full rows exist

My first question would be whether there are meaningful repeated conditioning states *within a fitted system*, or a defensible quantitative restriction on unresolved within-group variation.

If yes, retain the per-fold/fit aggregates (12)–(13), sample sizes and occupancy information, and optionally \(\widehat A\). Use either:

- the population certificate (15)–(16), with an explicit approximation assumption, or
- the direct broad-null test (17) for genuine exact cells, or its explicitly qualified sensitivity version (18).

If the population certificate succeeds, an appropriately narrow conclusion would be:

> Under the specified decision-time information set and the stated bound on within-group conditional mean variation, the lower confidence bound on the fixed-weight substitution gap exceeded the upper confidence bound on the student’s conditional mean action error. This is inconsistent with conditional mean independence of the selected action and the target residual, and hence with conditional independence of the local menu and the target residual given that information set.

A rejection based solely on (17) supports rejection of the broad null, without claiming that a population upper confidence bound for \(B\) has been obtained.

If the full \(X\)'s are effectively unique and there is no defensible regularity, replication, or sensitivity restriction, I would **not** promote this to an information diagnostic. Retaining more generic imitation summaries or ensemble disagreement will not fix it.

### The adversarial check I would insist on

Take every proposed grouping, including a seemingly fine grouping of continuous priors, and place a balanced deterministic sign interaction or fine-state lookup table *inside* its cells. Make the student, prior scores, donor behavior and finite-feature residual checks look like World N, while the complete prior determines the action as in World D.

A valid unrestricted certificate must not declare additional menu information in that construction. A conditional certificate must identify exactly which numerical assumption the construction violates.

That is the decisive stress test. It distinguishes a genuine upper bound on conditional mean-fitting error from an attractive estimate of residual variation that has merely assumed away the unknown predictable component.