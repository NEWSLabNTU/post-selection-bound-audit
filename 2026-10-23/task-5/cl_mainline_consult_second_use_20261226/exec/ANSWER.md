# Independent review

**Overall verdict: revise before authorizing the truth read.** The four analyses are scientifically defensible as retrospective, fixed-policy analyses. I would not abandon them. However, the current page leaves several choices that can change the estimand, and some of its proposed checks are incapable of detecting errors in precisely the new quantities being introduced.

The most important issues are:

1. The decomposition is an exact accounting identity, not a unique attribution of mechanisms.
2. The proposed stacking gain can be positive even when stacking is harmful on every window where the original correction actually operated.
3. Item 4 has an unresolved definition on S-abstaining windows, with a particularly dangerous implementation trap in Material D.
4. The second access needs an explicit reconciliation with the frozen truth-access contract, not just an analysis-design approval.

My review is based on the supplied documents and code. I have not inspected the actual ledgers, stored first-read tables, imported helper implementations or execution environment.

---

## 1. Identification

**Verdict: keep the four quantities, but narrow their interpretations and complete their operational definitions.**

### A notation and implementation issue that applies to all four

Let \(L=1000\rho\) when the trajectories are stored in metres, so that the following gains are in mm. Define the signed gain of adding a displacement \(x\) to the calibrated output by

\[
g(x)=L(u)-L(u-x).
\]

In particular, \(g(0)=0\). This is a gain **relative to calibration**, not a total gain relative to the native predictor.

There is an important sign difference between the design notation and the code. In Material D, the fitted residual has the convention of prediction minus truth. Under the notation of the question,

\[
\begin{aligned}
C&=P-\texttt{Etil},\\
\texttt{Rout}&=C-y=-u,\\
p_S&=-\lambda_S\,\texttt{BASEB}[\alpha_S][f][k],
\end{aligned}
\]

where \(f\) is the actual outer fold of window \(k\). The corresponding N6 displacement, in the additive notation of the question, is **minus** `n6_fixed`. The analogous sign applies to CG.

This crosswalk should be written into the executable specification. Also, Material D's `C|F0` is not the calibrated baseline \(C\); it is an additional, ungated residual correction.

### 1.1 Matched arms and telescoping decomposition

Let \(p=p_S\). Under the stated score, define

\[
\begin{aligned}
d^*&=\arg\min_{d_i\in\mathcal D} L(p-d_i),\\
s&=L(p)-L(p-d^*),\\
t&=L(p).
\end{aligned}
\]

Here \(\mathcal D\) contains the legal replacement displacements, **not** the no-op. The tie rule is the registered first maximum in numeric physical-action order.

Let \(m\) be S's actual firing indicator and \(n\) be the indicator for arm (c). Let \(h\) and \(p_G\) be CG's own firing indicator and scaled predicted correction.

The four incremental gains should be defined as follows:

| Arm | Gain relative to calibration |
|---|---:|
| (a), 甲 | \(G_a=m g(d^*)\) |
| (b), 乙 | \(G_b=m g(p)\) |
| (c), 丙 | \(G_c=n g(p)\) |
| (d), 丁 | \(G_d=h g(p_G)\) |

These definitions give

\[
\boxed{
\begin{aligned}
G_a-G_b &=m\delta,\\
G_b-G_c &=(m-n)g(p),\\
G_c-G_d &=n g(p)-h g(p_G).
\end{aligned}}
\]

This is exact window by window, not just in expectation.

#### Is arm (c) unambiguous?

Under the English synopsis's literal interpretation of “same threshold,” it can be made unambiguous. I would not leave it at “过同一个门” in the operative Chinese specification.

I would require:

> Use S's selected outer-fold \(\alpha_S,\lambda_S\) and **numerical threshold** \(\tau_S\). Compute the full-correction score using the original CG score function on the scaled field. Fire on eligible windows with a finite score strictly greater than \(\tau_S\). Do not recompute a quantile, reuse a target action rate, transfer a grid index, or use CG's own selected threshold.

The numerical threshold, including valid \(+\infty\) and \(-\infty\) grid values, matters. Applying the same *quantile index* to a different score distribution is a different arm.

Subject to confirming the imported score functions, there is a particularly useful implication:

\[
s=t-q\le t
\quad\Longrightarrow\quad
m\le n.
\]

Arm (c) must fire on every window where S fires, possibly more. Consequently,

\[
G_b-G_c=-\mathbf 1\{m=0,n=1\}g(p).
\]

This is a strong interpretation and a strong pipeline check missing from A.

#### What the three pieces identify

- **甲−乙:** The realized effect of replacing the full scaled correction by S's chosen displacement, at S's fitted parameters and **on S's firing mask**. It is not the unrestricted value of real displacements. Arm (b) also inherits a gate that requires the real candidate forward passes.
- **乙−丙:** The realized contribution of the difference in firing masks for the same full correction and the same numerical threshold. It is specifically the contribution from the additional windows on which the full correction fires. It is not a general estimate of the value of abstention.
- **丙−丁:** The change obtained by switching from S's selected parameter tuple to CG's selected tuple, using the full-correction execution rule. This includes changes in the predicted field, scale, numerical threshold and resulting firing mask. It does not isolate ridge strength, scale or tuning quality individually.

These are useful controlled computational contrasts. They do not establish that candidate forwards contain additional information, that a particular parameter was badly estimated, or that the finite menu has an intrinsic benefit or cost independent of the chosen policy.

#### How much does the path matter?

Potentially enough to reverse the sign of a component.

For example, switch the gate before switching the displacement. The displacement term on that alternative path is \(n\delta\), rather than \(m\delta\). The difference is

\[
(n-m)\delta,
\]

which need not be small and can have either sign.

A one-dimensional example, repeated over all frames, illustrates this. Use \(p=1\) and \(\tau_S=0\), with two equally weighted windows:

| Window | \(u\) | \(d^*\) | \(m\) | \(n\) | \(\delta\) |
|---|---:|---:|---:|---:|---:|
| 1 | 0.5 | 0.5 | 1 | 1 | +0.5 |
| 2 | 1 | −1 | 0 | 1 | −2 |

The displacement term on the proposed path is \(+0.25\). On the alternative path it is \(-0.75\). Both decompositions are arithmetically correct.

**I would keep A's chosen path and not request another experimental path.** But replace the claim in A §3 that the mechanism has been separated into three sources with a statement that the gap has been accounted for along a specified sequence of changes. The distinction is substantive.

### 1.2 Swap after correction

Let \(x_o\) be the actual, gated displacement added by origin policy \(o\), where \(o\) is CG or N6.

The proposed quantity is

\[
a_o=m\{g(x_o+d^*)-g(x_o)\}.
\]

It identifies the signed incremental performance of one precisely specified composite policy: run the original correction policy, then add the displacement selected by the original S policy wherever S would have acted.

That is a legitimate quantity. It is not W2, a comparison of S against the origin policy, or the performance of a selector that chooses specifically for the corrected residual.

#### The important problem: origin abstention

Let \(h_o\) indicate that the origin correction fires. Then

\[
\boxed{
a_o=
m(1-h_o)g(d^*)
+
mh_o\{g(x_o+d^*)-g(x_o)\}.
}
\]

The first term is simply S's ordinary gain on windows where the origin did not act. Only the second term measures adding S's displacement after an actual correction.

Therefore:

- A positive \(\bar a_o\) supports “adding the original gated S displacements to the **output of the gated origin policy** improves mean ADE relative to that policy alone.”
- It does **not** necessarily support “the original picks still help after a correction has been made.”
- A negative \(\bar a_o\) does not, by itself, establish that the correction displaced useful information from S. The original picks might already have been harmful on the relevant windows.

If the intended question is whether the correction has removed some of S's original benefit, the relevant accounting identity is

\[
a_o-G_a
=
mh_o\{g(x_o+d^*)-g(x_o)-g(d^*)\}.
\]

This identifies a change in the realized effect of the same displacement on overlap windows. It still would not establish an informational mechanism.

The hindsight quantity at that origin should be

\[
H_o=\max_{d\in\{0\}\cup\mathcal D}
\{g(x_o+d)-g(x_o)\}.
\]

It describes remaining headroom in a **translated menu**. It must be evaluated even when S abstains. It does not establish how much of that headroom is accessible at decision time.

#### The justification for not reselecting is too broad

A §2 says that the predicted remaining residual is zero after the full correction, so reselection would never act.

That is true for a correction that actually fired, evaluated under the **identical scaled predicted field**, if the subsequent rule requires strictly positive predicted gain or permits a no-op that wins against nonpositive gains.

It is not generally true for the present pair of separately tuned policies:

- \(p_S\) can differ from \(p_G\).
- CG can abstain.
- S maximizes over replacements without the no-op and can have a negative numerical threshold.

The decision not to introduce a reselection policy is reasonable under F. It does not need this stronger mathematical justification.

### 1.3 Exact calibrated hindsight bound

Define

\[
H_C=\max\left(0,\max_{d_i\in\mathcal D}g(d_i)\right).
\]

This identifies the exact hindsight gain available in the specified calibrated menu for the evaluated window, seed and predictor.

It also identifies the shortfall of the tested S policy from that oracle. It does not identify the best decision-time selector, the amount of useful information in candidate forwards, or an irreducible gap attributable to future uncertainty.

I would specify the reported realization ratio as a ratio of appropriately paired means, for example

\[
\frac{\overline{G_a}}{\overline{H_C}},
\]

not a mean of per-window ratios after dropping windows with \(H_C=0\). The latter changes the population and can remove negative realized gains.

For CG and N6, ratios to \(H_C\) are **comparisons of scale**, not fractions of an attainable menu opportunity. Those policies need not belong to the menu, and their ratios can exceed one.

The claimed dominance implication is considered separately in Question 4.

### 1.4 The \(e,q,\delta\) analysis

This has two useful interpretations:

- \(q\) is exactly the loss in the *predicted score* from restricting the full correction to the best real displacement.
- \(\delta\) is the corresponding *realized* difference in gain before applying the firing mask.

The inequality is an immediate consequence of the triangle and reverse-triangle inequalities:

\[
|e-q|\le L(u-d^*)\le e+q.
\]

Hence

\[
-q\le\delta\le e-|e-q|=\min(q,2e-q).
\]

This is a theorem about the metric. Its empirical verification is an implementation check, not scientific evidence that the proposed mechanism is operating.

In particular:

- When \(q>2e\), a negative \(\delta\) is mathematically compulsory.
- When \(q=0\), \(\delta=0\).
- In the intermediate region, \(e\) and \(q\) generally do not determine the sign. For example, \(p=2,d^*=1\) and either \(u=1\) or \(u=3\) give the same \(e=q=1\), but opposite values of \(\delta\).

The bins can describe where realized gains and losses occur. They cannot establish that prior quality causally explains a model's S−CG difference, let alone its registered W2. The ratio also uses the future and is not a decision-time feature.

#### A definition that must be resolved before release

Material D's `s_arm` initializes `jch` to \(-1\) and writes it only for firing windows. Thus the returned `s_choice` is **not** a pre-gate winner on every eligible window.

A literal implementation of `Y[sw][s_choice]` will silently select the last replacement on S-abstaining windows in Python.

There are two defensible choices:

1. Define item 4 on S-firing windows, making it a direct explanation of 甲−乙.
2. Recover the pre-gate winner on every eligible window, and distinguish the contribution of firing windows when relating the bins to 甲−乙.

I prefer the first if economy is paramount. If the scientific intent requires all eligible windows, use the second. An unmasked bin mean of \(\delta\) cannot by itself explain the masked term \(m\delta\).

In either case, do not invent \(d^*\) on ineligible windows. Specify the bin boundaries by direct comparisons, for example \(q\le e/2\), \(e/2<q\le e\), \(e<q\le2e\), \(q>2e\). This handles \(e=0\) without division; document the \(e=q=0\) convention.

---

## 2. Reading rule

**Verdict: adequate as a descriptive sign convention after revision; inadequate as a rule for establishing mechanisms or selecting scientific conclusions.**

The three-level rule is an improvement over undefined expressions such as “almost zero.” In particular, A is right not to equate an interval containing zero with absence of an effect.

The problem is that some sentences attach claims to the sign of a quantity that the quantity does not identify.

### A concrete outcome that produces the wrong reading

Suppose the CG-origin stacking analysis gives:

| Window population | Weight | S acts | CG acts | Mean \(a_{\rm CG}\) |
|---|---:|---|---|---:|
| CG abstains | 75% | Yes | No | +1 mm |
| CG corrects | 25% | Yes | Yes | −1 mm |

Then

\[
\bar a_{\rm CG}=0.75(1)+0.25(-1)=+0.5\ \mathrm{mm}.
\]

With enough scenes, its paired band could lie entirely above zero.

Under A §7, this receives the positive reading and may be promoted to the main table. Yet adding the displacement is harmful on **every window where CG actually made a correction**.

The positive reading is valid for the composite policy versus the gated CG policy. It is invalid if the paper describes it as evidence of remaining gain after an actual correction.

There is a parallel problem for 甲−乙. The numerical example in Question 1 gives a positive 甲−乙 even though, if CG uses those same parameters, S−CG is negative. The paper must not shorten a matched-mask finding into “real displacements outperform the full correction” without its conditioning.

### Changes to the reading rules

I would require the following:

- **State the population and mask in each sentence.** In particular, distinguish a zero-extended per-eligible-window effect from a conditional mean among firing windows.
- **Select one population for the §7 sign classification before the run.** Report both requested populations, but do not choose the more favorable one. AutoBot's own eligible population is different from the common 3,247-window population.
- **Add an unavailable/undefined state.** Empty bins, missing required dependencies and undefined ratios are not “not resolved.”
- **Use unrounded estimates and paired contrast intervals.** Do not derive a contrast interval by subtracting marginal interval endpoints.
- **Do not infer materiality from sign.** A resolved positive effect of 0.1 mm is not necessarily a scientifically substantial advantage.
- **Remove positive-only promotion of stacking to the main table.** Either give the analysis a predetermined place regardless of sign or keep it uniformly descriptive.

I would also remove A §6's assurance about component resolution unless independently supported. The variance of a sum does not determine the variances of its components. Large, negatively correlated components can produce a very precise total.

### Multiplicity

There are already twelve directional readings from the three §7 quantities across four cells, before considering multiple populations or other reported summaries.

For perspective, twelve independent two-sided null contrasts with nominal 95% intervals would have about a 46% probability of at least one interval excluding zero. The actual contrasts are dependent, so that is an illustration, not an estimate of this study's false-positive probability.

**No adjustment is defensible for a transparent exploratory analysis**, provided the paper does not represent the resulting selections as familywise-supported conclusions. Calling something “mechanism analysis” does not itself solve multiplicity or post-selection.

I would require wording substantially like:

> These comparisons were specified after examination of the original evaluation results and are exploratory mechanism analyses of fixed out-of-fold policies. Intervals are nominal, pointwise 95% scene-paired resampling intervals, with the fitted policies and checkpoints treated as fixed. They are not adjusted for the number of quantities or predictors examined, for the earlier choice of comparator, or for model refitting. Interval signs describe individual contrasts and do not establish simultaneous or confirmatory evidence of a mechanism.

The procedure should preserve scene pairing across arms and seeds, averaging the applicable seeds within scene before resampling, consistently with C:E6. It must not treat three predictions of the same future as three independent observations.

A genuinely prespecified conjunction such as “all four named cells have a positive effect” has different testing logic from searching for any positive cell. Requiring all four to pass is reasonable for that narrow conjunction. It does not grant simultaneous coverage to the entire collection of findings.

If the authors want stronger claims about *which* cells show a mechanism, or intend to promote whichever contrast succeeds, use an appropriate simultaneous procedure for the declared family or seek independent validation. Adjustment alone would not undo the earlier outcome-informed choice of questions.

---

## 3. Pipeline faults

**Verdict: the listed checks are useful but insufficient. Several important faults can pass literally every stated property.**

The following are possible failure modes, not allegations that the existing implementation contains them.

### Faults corresponding to the five rows of A §5

| Pass criterion | Fault that can survive the listed checks | Smallest additional check |
|---|---|---|
| First-read increments match | Construct arm (b)'s mask from `INC_S != 0` rather than `ACT_S`. S can fire with exactly zero realized gain. Old increments remain correct, and the telescoping identity still holds. | Require the actual S decision mask, and independently assert \(G_b=m g(p)\) and \(G_a-G_b=m\delta\) on each defined row. Include a fired, zero-gain, nonzero-displacement fixture. |
| Triangle inequality holds | Compute the correct primitive values but bin by \(e/q\), misassign equality at a cut, or silently drop \(e=0\) rows. All primitive-value and inequality checks can pass. | Test the final binning and reporting function on boundary cases, including zeros. Verify the bin partition, counts and weighted contributions against an independent reference. |
| Three terms telescope; 丁 matches CG | Set 丙 equal to 乙, use a newly computed score quantile for 丙, or interchange the gate and parameter terms in the report. Neither the telescoping identity nor the stated displacement-term controls detect these errors. | Independently evaluate the original CG gate function with S's selected tuple and numerical threshold. Check the exact mask, \(m\le n\), and \(G_b-G_c=(m-n)g(p)\). Include a fixture where \(m=0,n=1\) and 丙 differs from 丁. |
| \(H_C\ge G_a\) | Omit unselected actions, include deletions, truncate large menus, or use the wrong action ordering in a production-size indexing branch while retaining S's chosen action. A broad historical mean interval can still pass. A small ledger need not exercise that branch. | Check each window's complete legal replacement-key set against the bound ledger, then independently reduce all calibrated replacement gains, including the no-op. Compare the exact per-window maximum, not merely an inequality or mean range. |
| Bounds on \(a\) and N6-off equality | Report the mean of \(a\) only over origin-active or S-active rows, despite having computed the correct per-window values. Alternatively, compute the descriptive post-correction oracle over only S's pick. Neither is tested by the stated per-window checks. | Use an end-to-end fixture crossing both firing masks, with positive and negative contributions. Compare the final zero-extended signed mean to the independent difference in ADE between the composite and origin policies. Check the post-correction oracle separately against all actions. |

The first row has a simple numerical fixture. Take \(u=1,p=1.5,d^*=2,\tau_S=0\). The predicted swap gain is positive, so S fires, but \(g(d^*)=0\), whereas \(g(p)=0.5\). Inferring abstention from a zero increment gives the wrong 乙 with no change to the stored S gain.

### Additional faults I would specifically guard against

#### A. Using the wrong selected field for the new quantities

The old arms can be recomputed correctly while the new code uses CG's selected \(\alpha\) or \(\lambda\) instead of S's, the wrong `BASEB` row, or an already gated field. If the small-ledger oracle receives that same incorrectly constructed field as its input, exhaustive evaluation downstream will not catch the error.

**Minimal check:** bind the source of each new field to the tuple

\[
(\text{model},\text{seed},\text{scenario},f,\alpha_S,\lambda_S,\tau_S)
\]

and verify it against an independent tap at the outer-prediction array. Include synthetic cases where S and CG select different tuples.

Also check the cross-identities

\[
t-q=s,\qquad L(u)-e=g(p),\qquad m\delta=G_a-G_b.
\]

These are substantially stronger than the triangle bound by itself.

#### B. Wrong winner indexing or use of the abstention sentinel

Material E's `pick_dhat` returns an index **within the swap rows**. It is not an index into the full action array. Material D's returned `s_choice` is \(-1\) on abstentions.

**Minimal check:** on fired windows verify the actual physical action key and independently reconstruct

\[
d^*=Y[\texttt{sw}][j]-Y[\texttt{s0}].
\]

Require \(j\) to be valid before indexing. Test a fixture in which the swap rows are not the first rows of the full action array, the last replacement is distinguishable, and two replacement scores tie.

For all-eligible item 4, obtain the pre-gate winner from the scoring stage, not from the post-gate `s_choice`.

#### C. A common displacement or origin error

The N6-off equality is not an independent reference if the same incorrect displacement calculation is used on both sides.

**Minimal check:** anchor the uncorrected-origin stacking computation to the stored S increment:

\[
a_{\text{calibration}}=G_a.
\]

Then require, for **both** origins,

\[
\begin{aligned}
h_o=0&\implies a_o=G_a,\\
m=0&\implies a_o=0,\\
h_o=0&\implies H_o=H_C,\\
a_o&\le H_o.
\end{aligned}
\]

In addition, independently compute a corrected-origin ADE difference for a fixture where both policies fire. That is necessary to catch, for example, adding rather than subtracting Material D's `n6_fixed`.

#### D. Leakage common to the replay and the original program

Matching a previous reader proves reproducibility, not necessarily validity. A shared fold-exclusion or calibration error could survive an identity comparison.

**Minimal check:** on synthetic labels, change only the outcomes in one outer test fold, holding all inputs and validity masks fixed. Its fitted calibration, selected parameters, predicted fields, scores and decisions must not change for that fold. Its realized gains may change. Exercise the analogous inner exclusion logic where applicable.

This is a synthetic test, not a request to perturb real evaluation labels.

#### E. Correct window values but incorrect statistical tables

None of A §5's five rows sufficiently tests the final aggregation. Examples include:

- treating three seeds as independent scenes;
- losing scene pairing when constructing the interval;
- silently replacing AutoBot's eligible support by the common-model support;
- averaging ratios after dropping zero denominators;
- maximizing over a seed-averaged menu rather than averaging per-seed oracle maxima;
- transposing contrast labels after the arithmetic checks.

**Minimal check:** add a tiny, independently calculated **final-report fixture**, with unequal strata sizes, repeated bootstrap scene indices, different seed values, an ineligible window, an abstention and a zero oracle denominator. Compare the reported points and individual resampling draws against the reference.

The telescoping identity should hold on every common resampling draw. For additive zero-extended increments, the all-window and eligible-window means must have the correct denominator relationship.

### One operational qualification

The independent tests must not simply call the same helper with the same already-constructed intermediate values. That would verify arithmetic conditional on potentially incorrect inputs.

In particular, Material D does not return the full `BASEB` fields in its ordinary production result; `_debug` is expressly described as synthetic-only. A versioned, reviewed extraction method is needed. The real-label execution should not quietly enable a general-purpose debugging interface.

All of these checks can be incorporated into the synthetic acceptance run and the single authorized execution. They require no additional scientific arm.

---

## 4. The claim attached to \(H_C\)

**Verdict: the restricted-menu dominance inference is mathematically valid. “The selector question is closed” is too broad.**

For each window and seed, define the set of permissible output trajectories

\[
\mathcal M_C=\{C\}\cup\{C+V_i-P:i\text{ is a legal replacement}\}.
\]

If a selector \(\pi\) always outputs an element of this set, then

\[
J(C)-J(\pi)\le
J(C)-\min_{z\in\mathcal M_C}J(z)=H_C.
\]

This holds pointwise. Taking any common nonnegative weighting over windows and seeds preserves the inequality:

\[
\overline{G_\pi}\le\overline{H_C}.
\]

Thus, if

\[
\overline{G_{\rm CG}}>\overline{H_C},
\]

then no selector restricted to that output set can match CG's **mean gain on the evaluated population**. This includes a selector given the future. No assumptions about selector strength are required.

### Conditions that must hold

1. The comparison must use incremental gains relative to the same calibrated \(C\), not CG's total gain relative to the native predictor.
2. The menu must be complete and use the same legal swaps, Top-1 convention, frames, units, seeds and population.
3. The no-op must be included.
4. Maximization must occur separately on each window and seed before aggregation.
5. To apply the conclusion to S, its output set must be a subset of \(\mathcal M_C\).

The last point means that S must return exactly \(C\) when abstaining and \(C+(V_i-P)\) when acting. The fitted scale affects selection, not the executed displacement.

Material E's `window_realized` is consistent with this interpretation: relative to the pseudo-target \(P-\texttt{Rout}\), the candidate error vector is

\[
V_i-(P-\texttt{Rout})=d_i-u.
\]

Nevertheless, I would verify the output-set identity directly in the production adapter.

Checking only \(G_a\le H_C\) does not establish membership. A trajectory outside the menu can happen to have a gain below its maximum.

### What does not follow

The result does not exclude methods that:

- change or refit calibration;
- select raw trajectories from a different menu;
- combine or interpolate candidate outputs;
- add a further continuous correction;
- use a different input budget or action set.

Nor does it establish the result for every window or every future evaluation population.

There is also a useful consistency check available from B. On the three cells where the reported S−CG point difference is positive, identical support and definitions imply

\[
\overline{G_{\rm CG}}-\overline{H_C}
\le
\overline{G_{\rm CG}}-\overline{G_a}<0.
\]

So a positive **point** difference against \(H_C\) is already ruled out on those three cells, assuming the existing comparisons reproduce. The fourth cell is the one where the dominance question remains open. Its existing raw-menu comparison does not settle the calibrated-menu comparison.

I would use this paper sentence:

> On the evaluated windows and checkpoints, the mean gain of the direct correction exceeded even the hindsight optimum over the fixed calibrated single-replacement menu; consequently, no policy restricted to that menu could match its mean gain on this evaluation.

The empirical statement follows from the point estimates. The interval describes uncertainty under the chosen scene-resampling convention. These are different statements.

---

## 5. Second use of labels

**Verdict: the reuse is not intrinsically disqualifying, but the page lacks a sufficiently explicit access and analysis firewall.**

### Effect on registered conclusions

A second analysis does not retroactively invalidate a properly conducted registered comparison merely because it uses the same outcomes.

The registered W4, W2 and W1 results can retain their original status if:

- their original populations, computations, intervals and reading states remain immutable;
- their registered hierarchy is preserved;
- unfavorable registered results are not displaced or suppressed by the new analysis;
- the new comparator and mechanistic analyses are identified as subsequent choices.

Material C identifies W4 as primary, W2 as key secondary and CG as a descriptive control. Choosing CG as the paper's principal scientific comparator can be justified on design grounds. It does not make S−CG a previously registered primary endpoint.

A §4 and §8 also need reconciliation. One requires recomputation of the old increments; the other says registered endpoints are not recomputed. The clean formulation is:

> The original arm computations may be replayed in an isolated validation path solely to verify identity. The original official endpoint tables, intervals and reading states remain the authoritative records and are not regenerated or replaced.

If the replay uncovers a genuine error in the original reader or ledger, affected original conclusions must be flagged for integrity review. An instruction not to rewrite registered endpoints cannot require preserving a known erroneous result as scientifically valid.

### Effect on new conclusions

These analyses have been designed with knowledge of the first-read results. The team already knows which model has the large opposing effect, the relative performance of several correction controls, and much of the oracle geometry.

Therefore:

- locking the present design is useful protection against *further* adaptation;
- it does not turn these analyses into independent prospective tests;
- nested cross-validation protects the specified decision policies from certain forms of held-out fitting leakage, not the researchers' subsequent choice of scientific questions;
- nominal intervals do not incorporate that earlier question and comparator selection.

### The missing procedural wall: explicit authorization against the frozen contract

This is a release blocker in my view.

Material C, particularly T1–T4, specifies for NDPNet and DenseTNT an ordered set of up to three reads per seed:

1. Main readings, including the original-input round-two analyses.
2. The registered noise reading subset.
3. The display-only noise curves.

The proposed mechanism read is none of these. In particular, “round two” in that contract was already assigned to T1. An unused numerical slot in the three-read maximum is not automatically permission for another purpose.

Material F establishes substantive owner agreement in principle. I cannot determine from the supplied wording whether that agreement is also intended as a formal amendment of the earlier access conditions.

Before execution, I would require a short, version-bound owner disposition specifying:

- the affected models and seeds;
- the relationship of this read to the previously authorized reads and their order;
- the permitted inputs and derived output schema;
- the disposition of previously completed or still pending noise and curve reads;
- the allowed retention, access logging, failure handling and disclosure of the deviation.

The corresponding governing documents for Wayformer and AutoBot must also be checked. Material C is specifically a contract for NDPNet and DenseTNT.

### The missing analytical wall

A §8 is a good beginning. I would add four protections:

1. **Immutable separation.** Read-only first-read artifacts, a separate mechanism-output namespace, and no path from the new reader back into the registered result tables or pending official analyses.
2. **Freeze the entire reporting specification.** Not only the fitting code, but also masks, denominators, bin boundaries, ratio definitions, bootstrap code, output tables and publication rules.
3. **No outcome-driven adaptation between cells.** Freeze one version before the first real mechanism execution. Per-cell access approvals should not turn into opportunities to change the remaining analysis after seeing earlier results. Prefer a common unsealing of the validated outputs.
4. **Protect derived data as future-answer-bearing data.** The retained per-window values should not become an unrestricted substitute for reopening truth. Subsequent analyses of those values also require scope control.

The failure rule should distinguish a recorded integrity stop from a permitted retry. A changed-code rerun after partial exposure needs a documented new disposition, not an informal continuation.

### MTR is a separate issue

A limits the design to four already-read cells. B §9.2 describes running one program over five. These scopes must be reconciled explicitly.

MTR's first-read analysis and authorization should remain protected from the new mechanism results. Even if a hypothesis is locked before MTR's results are seen, evaluating another predictor on the same WOMD scenarios is not an independent sample of futures.

### Should any item categorically be prohibited on already-read labels?

Scientifically, **no**, provided the analysis is expressly retrospective, the policies and computations are fixed, and the access is properly authorized.

However:

- Item 2 must not be promoted as an independently validated new hybrid method merely because it performs well.
- Item 4 must not be presented as empirical confirmation of a mathematical theorem or as validation of a newly discovered decision-time threshold.

Those stronger objectives would require a different design.

---

## 6. Economy

**Verdict: no complete item is redundant, but item 4 contains a redundant claim, and two interpretations require minimal additional accounting.**

The four items provide different information:

| Item | Information not supplied by the other reported tables |
|---|---|
| 1 | Matched execution and gate contrasts at S's selected parameters |
| 2 | Signed performance of applying the same displacement at a changed origin; a nonlinear interaction not recoverable by subtracting the original arm gains |
| 3 | Complete hindsight headroom on the calibrated menu |
| 4 | Where the matched displacement advantage or disadvantage occurs in relation to predicted-field error and menu distance |

Item 4 is the closest to redundancy:

- Its active-window \(\delta\) is exactly the first component of item 1.
- Its inequality needs no evaluation labels to establish.
- Its \(q\) is obtainable from the two predicted scores.

What the other three **reported summaries** do not provide is the distribution of these quantities and the concentration of realized losses or gains in the proposed bins.

I would retain item 4 as a descriptive breakdown of item 1, not as an independent scientific test. If its sole purpose is to “test the bound,” drop that purpose.

### The only additional accounting I would request

**For item 2:** if the paper wants to say that gains remain *after an actual correction*, report the firing-overlap counts and the two contributions from

\[
m(1-h_o)g(d^*),\qquad
mh_o\{g(x_o+d^*)-g(x_o)\}.
\]

Without that distinction, the interpretation can be wrong, as shown in Question 2. If the authors instead restrict the sentence strictly to the aggregate composite-policy comparison, the extra breakdown is not necessary.

**For item 4:** if it is used to explain 甲−乙, require the bin contributions to reconstruct the matched displacement term:

\[
\overline{G_a-G_b}
=
\sum_b \frac{N_{b,\mathrm{active}}}{N}
\overline{\delta}_{b,\mathrm{active}},
\]

with the appropriate scene/seed weights.

Otherwise, the paper could use patterns among windows on which S never acts to explain an effect that is identically zero on those windows.

Both additions are bookkeeping within the proposed estimands. Neither introduces a new policy, fit, hypothesis family or evaluation-label access.

I would not request an alternative decomposition path, a new selector, a reselection experiment, or an additional prior-quality intervention in this pass.

---

## 7. Missing facts

**Verdict: there is enough information to assess the conceptual design, but not enough to certify readiness for execution.**

The following are the principal facts or binding decisions I could not establish from the materials.

| Missing fact or decision | Why it matters |
|---|---|
| Exact model- and seed-specific authorization for this additional truth access, and the current history of earlier accesses | Determines whether the run conforms to or explicitly amends the frozen access rules. |
| Governing first-read contracts for Wayformer and AutoBot | Material C cannot establish all four models' access and analysis conditions. |
| Exact binding of each first-read executable, imported modules, adapters and feature matrices | C specifies F0-29 for NDPNet/DenseTNT; D has a generic 36-column description; B itself says the actual feature binding still needs verification. This is not proof of an error, but it must be resolved. |
| Source implementations of `P.dhat`, `P.best_first`, `W.gate_score`, `W.gated`, `K5.cg_outer`, `Q.corr_gain` and the threshold-grid helper | Needed to certify the exact numerical gate and score equivalence, rather than relying on their documented roles. |
| Availability of original per-window action flags, chosen parameters, action indices and calibration records | Matching gains alone does not verify the underlying decisions. B explicitly reports that Wayformer lacks stored S action IDs. |
| Production method for obtaining the ungated S and CG predicted fields and, if needed, the pre-gate S winner | These are not all returned by the normal Material D interface. |
| Final truth-valid scenario IDs, actual usability-gate passers and exact model-specific eligible masks | Needed to reproduce the registered support and avoid silently substituting common support or independently pooled seeds. |
| Numerical tolerances, threshold serialization and nonfinite-value disposition | Especially relevant given B's pending investigation of nonfinite thresholds and the legitimate infinite threshold grid entries. |
| Actual historical calibrated-menu intervals referenced by A:C04, with their model and support applicability | Their usefulness as acceptance checks cannot be assessed from the supplied material. B does not give usable bounds for every cell. |
| Exact constructed-label generators, independent expected outputs, failure-injection cases and full-report acceptance fixtures | The names of the four synthetic signals do not establish that they exercise the intended failure modes. |
| Exact new-analysis bootstrap and ratio conventions | “Same scene-paired 95% band” leaves unresolved the number of draws, conditional denominators, seed-level binning, undefined replicates and marginal versus simultaneous construction. |
| Whether the mechanism scope includes MTR, and when the shared specification becomes immutable relative to MTR's first read | A and B differ on the number of cells. |
| Retention and subsequent-use authorization for the new per-window truth-derived values | Prevents the new mechanism cache from becoming an ungoverned additional analysis channel. |

---

## Recommended release decision

I would return A for a limited revision with four mandatory changes:

1. **Pin the mathematical definitions**, particularly the code sign convention, numerical gate for 丙, pre-gate versus executed \(d^*\), and all analysis populations.
2. **Correct the scientific readings**, particularly the path-conditioned attribution, the stacking interpretation and the scope of calibrated-menu dominance.
3. **Extend acceptance through final aggregation**, with independent gate, action-identity, complete-menu, origin and reporting checks.
4. **Obtain an explicit access amendment and enforce the registered-versus-mechanism firewall**, including resolution of the MTR scope.

With those changes, I would support a single bounded mechanism pass. They strengthen identification and process integrity without expanding the four scientific questions approved by the owner.