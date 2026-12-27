# Independent assessment

## Overall judgment

**The principal investigator is right about the direction of the paper, but not about the logical status of N6.** I would retain the registered endpoints, including N6 as the primary direct correction, without changing any of their interpretations retrospectively. I would not make N6 the definition of a sufficiently strong selector.

What deserves to become contribution two is a **comparison protocol**: before attributing a decision-time improvement to input selection, establish what can be achieved by exploiting the same source of predictive information without changing the predictor's inputs.

There are three different roles here, for which I recommend three different comparisons.

| Scientific role | Recommended comparison |
|---|---|
| A pre-specified test of whether a cheap direct correction works | Retain N6 and W4 |
| A credible alternative against which the practical advantage of selection is assessed | An inner-selected member of a fixed family of one-forward corrections |
| An experiment identifying the consequences of restricting a predicted correction to real swap displacements | A genuinely matched continuous-versus-menu pair, described below |

The third comparison is particularly important. **The supplied code reveals that the present study has the ingredients for this experiment, but has not yet performed its cleanest version.**

My assessment is based on the supplied results and code, not an independent execution of the prediction or scoring pipelines.

---

# 1. The logic

**Confidence: very high.**

### 1.1 Assessment of the five steps

| Step | Judgment | Reason |
|---|---|---|
| **(1) Selector strength has no reference standard.** | Partly correct | There is no generally available standard for knowing that a selector is close to the best possible decision-time selector. But there are standards for relative performance, cost-effectiveness, regret within a specified policy class, and performance against feasible alternatives. These are different questions. |
| **(2) N6 provides that standard; a useful selector must beat N6.** | Incorrect as a general proposition | Beating N6 establishes superiority to one particular alternative. It does not establish that the selector is strong within the selection problem. Conversely, an optimal selector could lose to N6 if the permitted input changes cannot produce sufficiently good outputs. |
| **(3) Developing a selector that beats N6 would distract from an audit paper.** | Correct for some claims, incorrect for others | An audit need not introduce a competitive new selection method. But an audit claiming to quantify *how much selection opportunity is usable at decision time* must address the difference between the tested selector and the best attainable selector. |
| **(4) N6 should not be made very strong, because most methods might then fail to beat it.** | Incorrect | A reference should not be weakened to preserve the apparent usefulness of competing methods. Its strength should follow from the admissible information, resources, learning procedure and output constraints. If an inexpensive, legitimate alternative defeats most proposed methods, that is potentially an important scientific finding. |
| **(5) Establish experimentally why N6 is an appropriate baseline and explain the predictor mechanism.** | Correct direction, wrong object of justification | Establish why **a matched-prior direct correction** is necessary as a control. Investigate when N6 is an adequate representative of that class. Do not start from the requirement that N6 must be vindicated as its universal representative. |

The central error in the reasoning is the transition from (1) to (2). It conflates two notions:

- **How good is a selector at solving the constrained selection problem?**
- **Is it worthwhile to solve that selection problem rather than exploit the same predictive information another way?**

N6 speaks to the second question. It does not resolve the first.

### 1.2 The precise logical role of the reference

Let \(J(T)\) denote the ADE of trajectory \(T\), and define the gain of a policy \(A\) by

\[
G(A)=\mathbb E[J(C)-J(A)].
\]

Define:

- \(V_0\): the best attainable gain in the admissible class of one-forward, no-swap corrections;
- \(V_M\): the best attainable gain in the admissible class of decision-time policies using the real calibrated swap menu;
- \(\bar H_C\): the mean hindsight optimum over that calibrated menu, including abstention.

For any particular direct correction \(D\) and selector \(S\),

\[
G(D)\leq V_0,\qquad G(S)\leq V_M\leq \bar H_C.
\]

Consequently,

\[
\boxed{
G(S)-V_0
\;\leq\;
G(S)-G(D)
\;\leq\;
V_M-G(D).
}
\]

This is the principal logical result for contribution two.

A measured direct correction is:

1. **An active control for attribution.** It establishes that the predictive information has another use besides selecting input objects.
2. **A constructive lower bound on attainable no-swap performance.** It demonstrates an available alternative, subject to estimation uncertainty.
3. **An opportunity-cost comparator for a particular selector.** If a cheaper admissible correction performs better, that selector has not established an accuracy-based reason to incur its additional cost.
4. **Not an upper bound on the usefulness of selection.** The best other selector could perform substantially better.

Importantly, the difference between two measured lower bounds need not have the same sign as \(V_M-V_0\).

There is a further useful decomposition. Let \(V_+\) denote optimal performance when the decision rule can observe the queried menu **and** is allowed to emit an unrestricted corrected trajectory. Ignoring query costs for this decomposition,

\[
V_M-V_0
=
\underbrace{(V_+-V_0)}_{\text{value of access to additional responses}}
-
\underbrace{(V_+-V_M)}_{\text{cost of restricting the output to menu responses}}.
\]

Both terms on the right are nonnegative under the corresponding nested action and information sets.

This explains why selection could outperform direct correction for some predictors but not others. It can supply additional information while simultaneously imposing an output constraint. The observed policy contrast also contains the respective estimation and optimization errors.

### 1.3 How strong should a reference be?

There is no scientifically justified target level of baseline performance, such as “strong enough to challenge weak methods but not strong enough to defeat good ones.”

Instead, choose the reference by four principles:

- **Admissibility:** It must be allowed to use the information, supervision and computational resources claimed for its class.
- **Relevance:** It must optimize the same outcome on the same population.
- **Competence:** It must represent a credible attempt to exploit the available information, rather than a deliberately restrictive implementation.
- **Prospective evaluation:** Its design and selection must not depend on the outer evaluation outcomes.

For a mechanistic control, exact matching can matter more than maximizing performance. For a practical alternative, performance matters more than preserving an artificially simple formula.

Those are two different experiments.

### 1.4 What follows when a selector fails to exceed the reference?

Suppose the true gain of \(S\) is below that of \(D\), and \(D\) is cheaper.

Then, for the specified accuracy objective and admissible outputs, \(S\) is dominated by an available alternative. This is a meaningful conclusion.

It does **not** establish that:

- the selector is poor at identifying the best available swap;
- useful information about surrounding agents is absent;
- another selector cannot beat the correction;
- swapping cannot help after correction;
- selection has no value for another metric or under a requirement to preserve the predictor's native outputs.

There is also a statistical distinction. Failure to establish superiority is not evidence of equivalence. For a claim of negligible practical advantage, measure an upper confidence limit against a pre-specified materiality margin. The registered \(\Delta_W\) is useful for this purpose, although its substantive justification should be distinguished from its role as a registered reporting threshold.

---

# 2. Which comparator?

**Confidence: very high on the design and code interpretation; high on the empirical recommendation.**

## 2.1 An important correction to the premise: the arms do not necessarily use the same fitted prior

This matters enough to correct before writing the paper.

Material E constructs a common bank of ridge predictions, `BASEB[alpha][outer_fold]`. However:

- C(F0) selects its own \(\alpha,\lambda\);
- CG(F0) selects its own \(\alpha,\lambda,\tau\);
- S independently selects its own \(\alpha,\lambda,\tau\);
- N6 separately selects its own \(\alpha,\kappa,\tau\);
- S-donor independently selects its own parameters.

Thus, the arms share a residual-learning **design**, candidate ridge fits, training data and fold structure. They do not necessarily use identical realized \(\hat r\) fields.

In particular, using the same function `select_joint3` to select two arms' parameters does not mean that their parameters are selected jointly or are identical.

Material D, E3, explicitly recognizes this limitation.

Two other details matter:

- The NDPNet and DenseTNT main analyses are specified in D, P5, as **F0-29**, not the original F0-36 described in the question. The 36-column version is a sensitivity analysis for these models. The actual injected matrices should be verified.
- N6 uses one bit of the prior for the **direction choice**, but its activation gate uses the continuous magnitude of the projection. It also uses the fitted speed-specific axis and scale. Calling the entire policy a one-bit use of the prior is slightly inaccurate.

I would therefore withdraw the statement in A §3 that the existing S minus CG(F0) contrast measures just the projection onto real candidates.

## 2.2 What each existing contrast identifies

All of these can be valid comparisons of specified policies. The issue is which components of their differences can be attributed to a particular mechanism.

| Contrast | What it identifies | What remains bundled together |
|---|---|---|
| **S − N6** | The performance difference between the registered menu policy and the registered one-forward directional policy | Prior hyperparameters, use of the residual field, direction, step size, gate, menu geometry and additional queries |
| **S − M1** | Whether S outperforms a full-direction direct correction using N6's action schedule and step lengths | S's own prior, scale, gate, menu information and attainable displacements |
| **S − CG(F0)** | The most natural existing comparison between a menu-constrained policy and a gated continuous correction | Independently selected priors, scales and thresholds, differences in gate construction, and menu restriction |
| **S − best direct correction** | Sensitivity of the conclusion to using a more competitive direct alternative | If chosen on outer results, outcome selection and optimistic estimation of the direct alternative; also differences among the execution rules |
| **S − S-donor** | Whether the recipient's own response menu is more useful than the registered transported menu | Menu size, displacement scale, geometry, scene matching, independently selected parameters and gate behavior |
| **C(F0) − S** | Whether the ungated, scaled linear correction performs better than the implemented swap policy | Continuous versus discrete correction, scale selection, regularization, abstention and extra information |

There is one especially clean comparison already in the design:

**M1 − N6** changes the correction direction while retaining N6's fitted prior, active windows and step lengths, subject to the specified zero-norm fallback.

That is much closer to an experimental isolation of a component than S − N6.

Its pooled point estimates are positive in all four reported WOMD cells. This is evidence worth reporting, although paired uncertainty is needed before making a general claim about direction compression.

## 2.3 The direct counterpart of S can be derived mathematically

This is the comparison I would add.

Use the sign convention in the code, where the calibrated error is \(r=C-Y\), and write

\[
p=-\lambda\hat r
\]

for the desired displacement to be **added** to the calibrated trajectory.

Define

\[
\rho(x)=\frac{1000}{30}\sum_{t=1}^{30}\|x_t\|_2.
\]

The predicted gain assigned to a swap displacement \(d\) by S is

\[
s(d)=\rho(p)-\rho(p-d).
\]

The scoring rule therefore selects

\[
d^*=\underset{d\in M}{\arg\min}\ \rho(p-d).
\]

Now remove the requirement that the displacement must belong to the real swap menu. Allow any displacement in \(\mathbb R^{60}\).

The optimizer is exactly

\[
d^*_{\mathrm{free}}=p,
\]

and its predicted gain is exactly \(\rho(p)\).

**Therefore, the continuous relaxation of S's scoring problem is a CG-type direct correction, not N6.**

This is a principled justification for the reference. It follows from S's own objective rather than from which baseline happened to perform well on AutoBot.

It also supplies an exact paired experiment.

Freeze the same fitted field, \(\lambda\) and numerical threshold \(\tau\), and construct:

\[
\begin{aligned}
g_S &= \mathbf 1\{\rho(p)-\rho(p-d^*)>\tau\},\\
g_F &= \mathbf 1\{\rho(p)>\tau\},\\
S_\theta &= C+g_Sd^*,\\
D_\theta &= C+g_Fp,\\
T_\theta &= C+g_Sp.
\end{aligned}
\]

Here \(D_\theta\) is the continuous relaxation with the same predicted-gain threshold. \(T_\theta\) is a diagnostic correction that uses S's actual gate.

Then the existing S-versus-CG comparison can be decomposed, taking \(\theta\) to be S's selected parameters, as

\[
\begin{aligned}
G(S)-G(CG)
={}&\underbrace{G(S)-G(T_\theta)}_{\text{displacement restriction on identical active windows}}\\
&+\underbrace{G(T_\theta)-G(D_\theta)}_{\text{difference in abstention}}\\
&+\underbrace{G(D_\theta)-G(CG)}_{\text{difference in fitted parameters and tuning}}.
\end{aligned}
\]

This is an exact arithmetic decomposition, not a causal mediation theorem.

The distinction between \(D_\theta\) and \(T_\theta\) is important: **\(T_\theta\) is not a one-forward deployment baseline**, because knowing S's gate ordinarily requires querying the menu. It is a mechanistic control.

I would also repeat this comparison using the CG-selected parameters or a neutral, prospectively specified residual fit. Otherwise the common scale may favor the policy for which it was optimized.

## 2.4 Which standard should contribution two name?

My recommendation is:

- **Name the matched-prior one-forward correction as a class and protocol.**
- Retain N6 as the pre-specified representative for the registered analyses.
- Use an inner-selected direct correction for the strongest practical comparison.
- Use the matched continuous relaxation for the mechanistic comparison.

For the inner-selected correction, pre-specify a fixed set of eligible direct policies, including the option of returning C. For each model, seed and outer fold, choose the member using only inner-held-out utility, with fixed tie rules. Evaluate that choice on the untouched outer fold.

The new rule is itself a one-forward decision policy. Its performance can be estimated without selecting a winner on the outer evaluation data.

There is an implementation qualification: M1 is currently constructed only on the outer test folds in Material E. Including it in the inner selection requires constructing the corresponding legitimate inner predictions, not recycling outer results from other folds that may have trained on the current test fold.

The full family should still be shown. It answers a different question: whether the scientific conclusion depends on the particular direct correction chosen.

### What the present numbers say

| WOMD predictor | Registered S − N6 | S − highest observed direct correction |
|---|---:|---:|
| NDPNet | +0.503 [0.092, 0.909] | +0.291 [−0.132, 0.714] |
| Wayformer | +1.445 [0.828, 2.086] | +0.983 [0.299, 1.666] |
| AutoBot | +1.209 [−0.574, 3.071] | +0.689 [−1.566, 2.943] |
| DenseTNT | −3.739 [−5.182, −2.301] | −44.392, paired band unavailable |

The first column uses the registered marginal intervals; the second uses the reported simultaneous-band analyses where available. These are not identical inferential conventions.

There are two important findings:

1. **The direction of the pooled point comparisons is robust to the listed direct alternatives.** The DenseTNT reversal is not an artifact of choosing N6.
2. **The magnitude and inferential resolution are not robust to that choice.** On NDPNet, for example, the resolved superiority over N6 becomes unresolved against the strongest listed direct correction.

DenseTNT is particularly revealing: the difference between its best listed direct correction and N6 is **40.653 mm**. This is too large to treat N6 as a generally adequate numerical approximation to the one-forward opportunity.

Pre-specification answers “Why are you reporting N6 as your registered endpoint?” It does not answer “Why should the field regard N6 as the appropriate performance standard?”

## 2.5 Which contrast measures the value of actually changing input objects?

None of the six listed contrasts isolates that quantity in every relevant sense.

The required measurement depends on the intended meaning:

| Intended question | Required measurement |
|---|---|
| What did the selected physical input edits do to the unmodified predictor? | Replay S's selected actions as \(J(P)-J(V_{a_S})\), including abstentions |
| What did the deployed calibrated swap policy gain versus not swapping? | W1 |
| What is the effect of forcing an identical predicted correction onto the real menu? | The matched experiment \(G(S_\theta)-G(T_\theta)\) |
| How much does swapping add **after** a direct correction? | Compare \(D+d_{a_\pi}\) against \(D\), with a policy fitted to the remaining error and allowed to abstain |
| Does querying swap responses supply useful predictive information? | Hold the output executor fixed and compare a prior using F0 against one using F0 plus menu-response features, as proposed in D, Next-A |
| Does the identity of the changed agent matter beyond reordering the inputs? | Use the selected-action order-versus-tail-identity decomposition in D, K7 |

I strongly support the PI's decision in G to preserve the N6-origin action gains on the unread nuPlan cells. If permitted, I would preserve the corresponding information for a stronger direct correction as well.

---

# 3. Justifying the reference by experiment

**Confidence: high.**

The first distinction is between validating a reference's **logical admissibility**, validating the **measurement pipeline**, and demonstrating its **empirical competence**. No single positive-control experiment establishes all three.

## 3.1 Necessary evidence

For the proposed audit standard, I would require the following.

### A. A resource and information audit

For every arm, report:

- decision-time features and their provenance;
- training labels and training-ledger requirements;
- whether candidate-response forecasts are available;
- the number of predictor forwards;
- calibration and hyperparameter fitting procedures;
- permitted output transformations;
- common evaluation support.

A fixed input-object budget is not a fixed decision-time computation budget. For the K31 models, the contract lists nearly three million replacement predictions per seed, approximately 923 candidate predictions per replacement-eligible input window before final outcome filtering.

This is a substantial difference from one native forward.

The correct terminology is consequently **matched prior design**, not necessarily **identical decision-time information**.

### B. End-to-end validation on each predictor's actual ledger

The synthetic controls should exercise the actual reader, feature adapters, calibration, nested fitting, tuning, action indexing, scoring and joint aggregation. A successful control on the original AutoBot pipeline is not evidence that these components work correctly on DenseTNT or NDPNet.

Material D, K6, already recognizes this requirement.

### C. Real-outcome robustness across the correction family

For each predictor, report:

- the registered N6 result;
- the inner-selected direct policy;
- the complete fixed family;
- simultaneous paired contrasts where family-wide claims are made;
- selected hyperparameters, activation rates and correction sizes.

This establishes whether the proposed reference is competitive and whether the substantive result depends on its implementation.

## 3.2 The planted-signal experiment I would run

I support the proposed four-way experiment, with one important refinement.

**Reachability and learnability must be manipulated separately.**

A synthetic truth can equal a real swap output without there being any way for S to predict which swap produced it. Failure on that experiment would not necessarily indicate a broken selector.

Use each predictor's own unmodified prediction ledger and produce synthetic futures of the general form

\[
Y_i^*=P_i+u_i+\epsilon_i,
\]

where \(u_i\) is a deliberately constructed predictable component and \(\epsilon_i\) is controlled noise. Construct the signal within speed strata so that the calibration step does not simply absorb it.

| Synthetic condition | Construction | Intended diagnostic |
|---|---|---|
| **Direct correction can recover the signal; real swaps cannot recover much** | Construct a known F0-predictable displacement field with poor coverage by the actual swap menu. Measure the menu's maximum attainable synthetic gain independently. | Does the direct correction recover a predictable error even when the predictor's input responses cannot implement it? |
| **Real swaps have a specific advantage** | Use an F0-predictable directional cue to select a real displacement, with important displacement details supplied by the local menu rather than F0 alone. Generate the future from that displacement. | Can S exploit a predictable cue together with local response geometry better than the specified no-menu corrections? |
| **Both can recover the signal** | Use an F0-predictable displacement that is closely approximated by an available real swap. Verify the approximation error in advance. | Do both pipelines recover an accessible common opportunity? |
| **Neither has useful decision-time signal** | Generate symmetric conditional noise about a known baseline, independently of the prior and menu. | Does the full fitting and selection pipeline avoid manufacturing systematic positive utility under the null? |

For the N6-specific positive control, I would include a signal dominated by a speed-specific temporal axis with a sign predictable from F0. That directly exercises the singular-vector estimation, sign prediction, scaling and gate.

For each planted condition, report three quantities separately:

1. **The independently computed achievable gain** under the relevant action constraints.
2. **The gain of an ideal decision rule given the planted cue**, without needing to estimate the cue.
3. **The gain recovered by the actual fitted pipeline.**

This separates geometric infeasibility, policy limitations and estimation or implementation failure.

The four conditions need not produce perfectly exclusive winners. In particular, a clean swap-only condition may not exist on every real ledger for the selected F0 and correction family. That would be a property of the action geometry, not a reason to redesign the plant until the desired result appears.

I would use several pre-specified signal strengths, including one near the scale at which the paper wishes to make negative or small-effect claims.

## 3.3 Negative controls

My priority order would be:

1. **Outer-label invariance:** changing the held-out futures in an outer fold must not change that fold's fitted decision parameters, selected action identities or gates.
2. **Signal-breaking control:** break the feature–signal relationship before the entire fitting and tuning process, not merely after the choices have been made.
3. **Prior permutation:** substitute a matched other-window residual prediction while retaining the recipient's menu, using a leakage-safe construction.
4. **Menu transport:** compare actual and donor menus under common fitted parameters, preferably with matched menu sizes and displacement-scale diagnostics.
5. **Order and perturbation controls:** retain the registered controls distinguishing physical object changes from other sources of forecast variation.

A null simulation can retain considerable hindsight headroom. That is desirable here; it demonstrates that positive hindsight headroom need not imply a predictable decision-time opportunity.

The donor-menu control is not a strict zero-effect negative control. Transported menus may still act as useful generic correction mechanisms.

## 3.4 What would justify N6 specifically?

If the claim is that N6 adequately represents the practical one-forward alternative, test this directly.

Pre-specify a tolerable loss \(\epsilon\) relative to the family, then assess

\[
\max_{D\in\mathcal D}\{G(D)-G(N6)\}
\]

using appropriate simultaneous paired uncertainty, or compare N6 to the prospectively inner-selected policy.

If the relevant upper limit is below \(\epsilon\) across the intended predictor populations, there is evidence for representativeness at that resolution.

The current DenseTNT point estimate makes a strong version of this proposition implausible.

There is also a mechanistic reason not to expect universal representativeness. N6's leading singular vector maximizes residual energy, not predictable residual energy. A predictor could have a large, unpredictable longitudinal residual and a smaller, highly predictable lateral residual. N6 could then orient itself toward the former while a full-field correction exploits the latter.

### What is sufficient, and what is over-engineering?

- **Sufficient for the methodological reference:** an admissible no-swap alternative, correct implementation, honest paired evaluation and a credible correction family.
- **Sufficient for a claim of N6 representativeness:** additionally, the real-outcome non-inferiority or regret measurement above.
- **Sufficient for sensitivity claims:** demonstrated recovery at the stated signal scales in the actual pipelines.
- **Not sufficient for universal validity:** any finite number of planted-signal experiments.
- **Over-engineering:** repeatedly redesigning N6 to win synthetic contests, searching for an exhaustive direct-policy optimum, or requiring architectural retraining merely to establish the need for a no-swap control.

---

# 4. Mechanism: does predictable residual strength govern the reversal?

**Confidence: low that the proposed threshold is a general mechanism; high that the underlying constraint-versus-predictability hypothesis merits testing.**

## 4.1 Assessment of the four points

The prediction written before NDPNet was read deserves credit. It correctly anticipated a positive W2 in a low-\(\kappa\) model. That is more informative than a wholly retrospective four-point pattern.

However, the evidence is still limited:

- The 4.8% threshold was constructed from the first three results.
- DenseTNT remains the only high-\(\kappa\) observation.
- NDPNet provides another low-\(\kappa\) observation, not an independent replication of the high-\(\kappa\) reversal.
- The three training seeds are not three independent predictor architectures.
- The registered NDPNet advantage over N6 is resolved, but the advantage over CG(F0) is not.
- The predictors share evaluation scenarios and, in many cases, the same realized futures.

MTR should be evaluated against the prediction as written, without adjusting the threshold. A high-\(\kappa\), positive-W2 result would contradict the stated hypothesis. A low-\(\kappa\), positive-W2 result would leave the high-\(\kappa\) side dependent on DenseTNT.

More fundamentally, the proposed variable

\[
\kappa=\frac{G(C(F0))}{\mathbb E[J(P)]}
\]

is a useful **realized correction-skill statistic**, but it is not a pure measure of predictable residual strength.

It combines residual predictability, the ridge learner's approximation quality, calibration quality, chosen scaling, outcome loss, eligible-window prevalence and native error scale. For example, the eligible population is approximately 85% of AutoBot's windows but 55% of the other reported WOMD cells.

For comparisons involving C(F0) itself, there is also mathematical coupling: a larger direct gain mechanically reduces S minus that direct gain. W2 is not exactly subject to this identity, but the two quantities still share fitted residual information and outcomes.

## 4.2 A more precise mechanism can be derived

Consider the truly matched continuous and menu corrections on an active window.

Write

\[
u=Y-C,\qquad
e=\rho(u-p),\qquad
q=\rho(p-d^*).
\]

Here:

- \(e\) is the actual forecasting error of the desired correction;
- \(q\) is the distance from the desired correction to the closest real swap displacement.

The realized advantage of the menu correction over the continuous correction is

\[
\delta=\rho(u-p)-\rho(u-d^*).
\]

The triangle and reverse-triangle inequalities imply

\[
\boxed{-q\leq\delta\leq\min(q,\,2e-q).}
\]

This gives a substantially sharper hypothesis than the 4.8% threshold.

- If the desired correction is perfectly predicted, the menu restriction costs exactly \(q\).
- If the menu can implement the desired correction exactly, the two outputs coincide.
- If \(q>2e\), the constrained correction must perform worse on that window.
- If the predicted correction is inaccurate, the constraint **can** help, but there is no guarantee that it will.

This last distinction is essential. A weak prior does not make a constrained actuator intrinsically beneficial. It may make shrinkage beneficial, or the local menu may contain additional information about which direction to move.

Indeed, if the continuous correction were already the optimal conditional prediction for ADE and the menu supplied no additional information about the future, restricting the correction could not improve its expected performance.

I would therefore replace the original mechanism with the following testable proposition:

> The benefit of restricting a predicted correction to real swap displacements depends on the accuracy of the predicted correction relative to the menu's ability to implement it, and on whether menu geometry supplies useful information beyond the prior.

That proposition makes distinct predictions about measurable quantities.

## 4.3 Alternative explanations consistent with the same four points

| Explanation | Measurement that distinguishes it |
|---|---|
| **DenseTNT has a systematic native forecasting defect** rather than a generally stronger residual prior | Comparable native-performance checks, signed trajectory errors by horizon and motion regime, and preferably another checkpoint or training condition of the same predictor |
| **The menu cannot produce sufficiently large corrections** | Compare requested and available displacement magnitudes, nearest-menu distance \(q\), and maximum useful projection along the predicted direction |
| **The direct correction is repairing a particular temporal or longitudinal bias** | Decompose out-of-fold residual predictions and gains by time, longitudinal/lateral component, acceleration and curvature |
| **The reversal is mainly a gating or tuning effect** | The matched three-term decomposition in §2.3 |
| **S benefits from extra information in local response geometry** | Fixed-executor F0 versus F0-plus-menu-feature comparison |
| **The gain is concentrated in rare, very large errors** | Concentration curves, quantiles, contribution of the largest 1%, 5% and 10% of gains, and pre-specified trimmed sensitivity analyses |
| **Differences in candidate counts or eligible populations drive the result** | Common-support analysis and joint stratification by candidate count, speed and native forecast characteristics |
| **The linear learner and the ADE objective favor different predictors differently** | Out-of-fold component calibration and comparison with a loss-aligned residual learner |

The evidence about N2 is suggestive but does not yet identify a step-size mechanism.

CG(F0) exceeds N2 by 42.833 mm on DenseTNT. However, CG and N2 differ in more than the cap: their scaling rules and their independently selected fitting parameters can differ. Equality of the aggregate N1 and N2 results also does not, on its own, prove row-by-row saturation.

Measure the actual predicted norms, selected caps, active-window clipping rates and contributions to gain, and repeat the cap ablation with a common fitted field and gate.

## 4.4 The within-predictor experiment I would prioritize

This is the most important new mechanism experiment.

### Experiment A: hold the predictor and menu fixed, vary prior quality

For each predictor and seed, on the same windows and the same recorded menus, construct several prospectively defined levels of residual-prediction quality:

1. A reduced-information prior, such as a nested subset of F0.
2. The full F0 prior.
3. A controlled degradation of the fitted prediction, such as partial direction corruption with preserved norm.
4. Where available, an enriched prior using the response summaries proposed in D, Next-A.

For each level, give the continuous and menu executors the **identical held-out predicted field**.

Run two versions:

- a mechanistic version with common scaling and activation decisions;
- a practical version allowing each arm honest inner tuning.

Measure the paired contrast

\[
\Delta_{\text{exec}}(h)
=
G(S_h)-G(D_h)
\]

at each prior-quality level \(h\).

The decisive prediction is not simply that DenseTNT differs from Wayformer. It is that, **within the same predictor and substantially the same menu population**, increasing the independently measured accuracy of the prior shifts the matched executor contrast toward the direct correction.

A reproducible crossover would be particularly compelling.

Artificial corruption alone would not establish the natural predictor mechanism: it can deliberately make an unregularized correction bad. That is why the naturally reduced and enriched feature sets, and the honestly retuned version, are important.

### Experiment B: a decision-time stratified test using per-window records

For every eligible window, construct the following quantities without using that window's future:

- \(A_i=\rho(p_i)\), requested correction amplitude;
- \(Q_i=\min_{d\in M_i}\rho(p_i-d)\), menu approximation error;
- maximum available displacement and directional coverage;
- number of swaps and summary of their variation;
- an estimated prior reliability score, fitted using only training-side out-of-fold records.

For the last quantity, one possible definition is

\[
h_i =
1-
\frac{\widehat{\mathbb E}[\rho(u-p)\mid X_i]}
{\widehat{\mathbb E}[\rho(u)\mid X_i]},
\]

where the conditional models are fitted exclusively on the relevant training side, and the denominator is handled by a pre-specified stability rule.

Use training-defined bins of reliability and menu approximation error. In the outer evaluation data, compare:

- the direct correction's gain;
- S's gain;
- their matched displacement-restriction contrast;
- the gate component of the difference.

Do this within each predictor, balancing or stratifying on amplitude, speed and candidate count.

**Do not stratify the primary mechanism test by the realized direct gain, realized residual norm or hindsight headroom.** Those use the answer and can generate misleading relationships with the contrast being explained.

I would also add a very inexpensive diagnostic: rescale \(p_i\) to have the same norm as the selected \(d_i^*\), while retaining the direction of \(p_i\).

If that rescaled direct correction reproduces S's advantage, the apparent benefit of real swaps may largely be adaptive step-size regularization. If the real displacement remains superior, its direction or temporal structure is contributing something additional.

The geometric measurement requires access to the predicted fields and menus. The supplied scoring code does not establish that all these fields were retained by the production reader. If only per-window gain scalars survive, a stratified analysis of the existing arms may be possible, but the full matched experiment requires additional authorized products.

## 4.5 What I would measure to characterize the predictable residual in each predictor

The paper should not stop at reporting how many millimetres a ridge correction recovers. I would characterize **what it predicts**.

For each predictor, report:

1. **Out-of-fold prediction skill**, relative to the calibrated residual:
   \[
   R^2_{\mathrm{OOF}}
   =
   1-\frac{\sum_i\|r_i-\hat r_i\|_2^2}
   {\sum_i\|r_i\|_2^2}.
   \]
   Report the corresponding ADE-based skill separately; squared-error skill is not ADE skill.

2. **Magnitude calibration and directional agreement:** fitted calibration slopes, signed projection statistics, and reliability curves across predicted-amplitude bins.

3. **Physical structure:** longitudinal and lateral components at 1, 2 and 3 s; dependence on acceleration, turning, stopping and forecast-mode spread.

4. **Source of predictive information:** nested feature-block ablations separating native forecast geometry, ego history, surrounding-agent context and candidate counts.

5. **N6-specific alignment:** the fraction of residual energy and predicted-field energy along the leading singular axis, its fold and seed stability, and held-out sign accuracy against a matched null.

The last analysis would directly explain why the very restrictive N6 representation appears competitive on AutoBot but much less so on DenseTNT.

---

# 5. The selector question

**Confidence: very high on which claims need additional evidence; moderate on the best additional selector implementation.**

The answer depends entirely on the claim the paper wants to make.

| Claim | Is a stronger selector needed? |
|---|---|
| Hindsight selection headroom alone does not establish decision-time usefulness | **No** |
| A same-prior one-forward correction is a scientifically necessary alternative to examine | **No** |
| The registered S achieves the observed advantages or disadvantages relative to N6 | **No** |
| The conclusions are not peculiar to the particular implementation of S | **One materially different selector is advisable** |
| Most practically attainable selection performance can be obtained without selection | **Yes, substantially stronger evidence is needed** |
| No decision-time selection policy could meaningfully outperform direct correction | **A stronger selector is insufficient; an upper bound or corresponding restricted-class guarantee is needed** |

### 5.1 The original three-layer distinction should be retained

Material A correctly identifies the distinction between realized performance, attainable decision-time performance and hindsight performance, provided that the action sets and starting trajectories are identical.

A stronger selector raises the measured lower bound on attainable selection performance. It does not determine the optimum.

Thus the PI's objection in G is valid as a criticism of the idea that one learned selector would settle the question. It is not a reason to avoid testing a materially different selection strategy when the paper makes a broader claim.

### 5.2 There is already a potentially powerful selector-independent result

The DenseTNT numbers contain a result that deserves higher priority than developing a new selector.

On the all-window population, the total gain of the calibrated C(F0) trajectory relative to the native predictor is

\[
3.391+48.944=52.335\ \mathrm{mm}.
\]

The raw single-swap hindsight optimum is

\[
36.660\ \mathrm{mm}.
\]

The difference is

\[
\boxed{15.675\ \mathrm{mm}.}
\]

If supported by the appropriate paired uncertainty and measurement validation, this establishes that **the evaluated direct correction outperforms even hindsight selection from the raw native single-swap outputs** on that predictor and population.

No stronger raw selector can answer that result by improving its ranking algorithm. The limitation is the native action set itself.

This is a much stronger conclusion than observing that S loses to N6.

But its boundary is equally important: the raw oracle does not bound S's calibrated outputs \(C+d_a\). To extend the result to that action class, measure

\[
\bar H_C-G(D).
\]

An upper confidence limit below zero would establish that the direct alternative exceeds even the calibrated swap oracle. An upper limit below a materiality margin would bound the maximum possible advantage of any selector in that calibrated action class.

This is the correct way to make a selector-independent negative claim.

### 5.3 If a selection-side stress test is added, what is the minimum?

For a top-venue paper retaining the broad motivation of how much hindsight opportunity is usable, I would add **one genuinely different, modest-capacity action-value selector**, assuming the necessary action-level outcomes can be obtained under the analysis rules.

It should address a specific weakness of S: S ranks actions by plugging a point residual prediction into the ADE loss. That need not approximate the conditional expected gain of a swap, particularly under multimodal or heteroscedastic residuals.

A sufficient first stress test would be:

- Fit a shared action-value regressor on training-side action records.
- Predict the actual calibrated gain of each candidate relative to abstention.
- Use features including the predicted residual, displacement size, directional alignment, native forecast information and menu geometry.
- Weight windows appropriately rather than allowing windows with exceptionally many actions to dominate fitting.
- Select the action and gate using nested validation of policy utility.
- Compare against S and the inner-selected direct alternative on identical support and at the same candidate-query budget.

There is no need to invent a large new architecture. A small neural network or a carefully controlled nonlinear regression model would suffice to test whether the plug-in ranking rule is the main limitation.

If only raw per-action gains are available, this becomes a separate raw-menu stress test and must be evaluated against the corresponding raw comparator and ceiling.

A new selector \(S'\) should be compared with **both** S and the direct reference:

- \(S'-S\) asks whether it is a stronger tested selector.
- \(S'-D\) asks whether it justifies choosing selection over correction.

It should replace neither registered arm.

My priority would nevertheless be to obtain the matched continuous-versus-menu experiment and the appropriate oracle bounds **before** investing heavily in selector development.

---

# 6. Wording contribution two

**Confidence: high, conditional on the reported results and resolution of the outstanding validation issues.**

### Proposed contribution — three sentences

> We introduce a matched-prior, one-forward correction as an active control for claims of input-selection benefit: the information used to predict a trajectory residual is also allowed to correct the native forecast directly, without querying alternative inputs. Across the four evaluated WOMD predictors, the registered swap policy's advantage over the pre-specified N6 correction is positive for NDPNet and Wayformer, unresolved for AutoBot, and negative for DenseTNT under the three-seed, all-window paired analyses. The direction of the pooled point comparisons persists across the listed direct alternatives, demonstrating why gains over the native or calibrated forecast alone cannot establish the incremental benefit of selection.

### The two reviewer attacks I would expect

**Attack 1: “N6 is an arbitrary, potentially weak baseline chosen on the one predictor where it happens to be competitive.”**

Response: This objection is justified against a universal N6 standard. Preserve N6 as the pre-specified transferred control, show the entire direct family, evaluate the prospectively inner-selected alternative, and derive the continuous relaxation from S's scoring rule. The argument should no longer rely on N6 being the strongest direct correction.

**Attack 2: “Your selector is weak; the remaining oracle headroom could contain substantial learnable selection value.”**

Response: The registered policy comparisons do not estimate the optimal selector, and the paper should not claim that they do. Add a genuinely different action-value stress test for robustness, and use the matched-menu hindsight bound wherever a selector-independent statement is intended. The DenseTNT raw-menu comparison is an especially valuable opportunity for such a statement.

---

# 7. Missing facts and further recommendations

**Confidence: high that these are the principal outstanding evidentiary issues.**

## 7.1 Facts I would request before submission

| Missing information | Why it matters |
|---|---|
| The actual outer-fold \(\alpha,\lambda,\kappa,\tau\) choices across arms, and agreement of the resulting predicted fields | Establishes how closely the existing comparisons are matched |
| The exact F0 matrices and feature adapters used for each predictor | Resolves the F0-29 versus F0-36 issue and limits cross-predictor interpretations |
| Activation rates, correction-size distributions, clipping rates and menu approximation errors | Necessary for the proposed mechanism |
| The availability of per-window fitted residual predictions and calibrated per-action gains | Determines whether the matched comparisons can be computed from existing products |
| Paired uncertainty for DenseTNT's S − CG, direct correction minus raw oracle, and other family contrasts | Needed for the strongest empirical claims |
| Final model-specific positive-control evidence | Particularly important given the DenseTNT K6 exception recorded in B |
| Resolution of the two DenseTNT ledger versions and a trace of affected analyses | Establishes that predictor-response and performance analyses use the same forecasts |
| Classification of the reported NDPNet nonfinite thresholds | Distinguishes legitimate \(\pm\infty\) threshold-grid endpoints from invalid scores or forced abstentions |
| Comparable baseline-performance evidence for DenseTNT | Distinguishes a general predictor phenomenon from an unusually weak or misconfigured checkpoint |
| Exact passing-seed, final-window and training-population records | Necessary for the registered scope of inference |

The DenseTNT controls deserve particular attention. Material B describes an accepted exception, not successful certification of the ordinary positive-control requirement. Because DenseTNT supplies the only observed high-\(\kappa\) reversal, resolving or explicitly delimiting this issue is more important scientifically than adding another auxiliary descriptive table.

## 7.2 A possible way to bound the calibrated oracle without another truth read

If the saved records contain the native oracle gain, the calibration gain and the calibration displacement vector for each window, a useful bound is available.

Define

\[
B_i=J(P_i)-J(C_i),\qquad b_i=\rho(P_i-C_i).
\]

By the triangle inequality, shifting each trajectory by the same calibration vector changes its ADE by at most \(b_i\). Therefore,

\[
\max\{0,H_i-B_i-b_i\}
\le H_{C,i}
\le H_i-B_i+b_i.
\]

The empty-menu value is exactly zero.

This does not recover the exact calibrated oracle, but it may provide enough information to decide whether the extra authorized scoring is scientifically valuable. I would check this before requesting new truth access.

Scalar raw action ADEs alone generally do not determine calibrated action ADEs, because the direction of the trajectory error matters.

## 7.3 Preserve the registered and new analyses as distinct layers

The original registered results are already informative.

In the four reported WOMD cells:

- each registered marginal W2 upper limit is below its corresponding 1%-of-native-error reference;
- NDPNet and Wayformer have resolved positive W2;
- AutoBot's W2 is unresolved;
- DenseTNT's W2 is resolved negative.

But NDPNet's W4 is \(0.094[-0.183,0.365]\) mm. The earlier statement in Material C that the registered direct correction has a resolved positive gain in every measured cell must therefore no longer be used.

The positive AutoBot nuPlan result also prevents generalization of the WOMD materiality pattern across datasets.

All registered WOMD intervals should retain their specified scenario-resampling interpretation: they are not estimates of uncertainty over arbitrary retraining seeds or architectures. The new family and mechanism analyses should be identified as subsequent analyses, with their own prospective specifications for unread cells.

## 7.4 My recommended order of work

If I were responsible for the remaining research decisions, I would allocate effort in this order:

1. **Correct the description of information matching and fitted-prior matching.**
2. **Complete the inner-selected direct reference and paired family comparisons.**
3. **Implement the exact S-versus-continuous-relaxation experiment**, including the displacement, gate and tuning decomposition.
4. **Resolve the predictor-specific validation issues**, particularly DenseTNT.
5. **Obtain the paired DenseTNT direct-versus-raw-oracle result** and determine whether the calibrated-menu ceiling can be bounded or measured.
6. **Pre-specify the within-predictor prior-quality and menu-coverage experiment**, preserving the separate prospective MTR prediction.
7. **Add one alternative selector stress test** if retaining the broader claim about how much of the decision-time opportunity can be exploited.

Any additional outcome access would, of course, require the appropriate separate authorization under the governing contract.

---

## Final assessment

The PI has identified a real danger: the project could become an open-ended search for a sufficiently strong selection algorithm, with no principled stopping condition.

The solution is not to designate N6 as that stopping condition. It is to distinguish **a necessary control for attribution, a credible practical alternative, and an upper bound on the action class**.

The most promising scientific development in these materials is that the direct alternative can be derived as the continuous relaxation of the selector's own scoring problem. That gives the comparison a mathematical basis independent of AutoBot, independent of N6's empirical rank, and independent of whether a future selector happens to beat it.

**That is the foundation on which I would build contribution two.**