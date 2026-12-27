# Independent assessment of the hindsight agent-selection audit

## Executive judgment

**I would continue the paper, but I would change what holds its argument together.** The strongest contribution is not a finding that approximately three quarters of hindsight headroom is unusable, nor a finding that a one-forward correction generally recovers most of the value of selection. Neither is established. The stronger contribution is a way to distinguish three quantities that are often conflated:

1. **The opportunity to move a prediction closer to the realised future**, given a menu of input interventions.
2. **The ability to choose a beneficial intervention without that future.**
3. **The incremental value of obtaining those interventions rather than correcting the prediction directly.**

The four reported cells already show that these quantities can behave very differently. DenseTNT is particularly valuable here: it is not merely a troublesome negative result for selection. It may provide an unusually clear illustration that the space of errors correctable at decision time and the space accessible through input interventions are different objects.

My main recommendations, in order, are:

- **Connect the hindsight experiment and the policy experiment on exactly the same action space and baseline.** At present they are not connected as tightly as the paper's proposition requires. A substantial part of this can be done with stored quantities.
- **Measure how the value of decision-time selection changes as the search menu grows**, beside the existing hindsight candidate-range table. This would turn a largely expected property of an oracle into an informative experiment about selection.
- **Introduce one genuinely matched-execution comparison**, in which the fitted predicted correction, not merely its feature source, is held fixed. An especially informative version also separates the value of the menu's step lengths from the value of its directions.
- **Explain the DenseTNT reversal with interventions and bounds, not a three-model regression.**
- **Make eligibility, action budget, and common support prominent.** The current tables conceal a substantial, calculable difference in exposure to the intervention across models.

I would not spend the available weeks trying to establish a universal mechanism of agent selection or developing another prediction method.

I have treated the supplied documents as the evidentiary record. The numerical calculations below are derived from their printed values, not from the underlying scene files. I cannot independently verify the execution of the readers, the signatures, or the literature search.

---

## Important source corrections before interpreting the results

Several discrepancies affect the scientific interpretation, not just the exposition.

| Statement in Part A or the boards | What the governing source says | Consequence |
|---|---|---|
| A2: F0 has 36 columns in every model. | B6:29–31 specifies **F0-29** as the main view for DenseTNT and NDPNet. It excludes six numerical scores and their leading gap. F0-36-weight6 is a separately fitted sensitivity analysis. B7:36–43 describes the legacy K14 feature construction. | The cross-model comparison is not between identical feature representations. The native winner is retained, but numeric scores are not universally probabilities. |
| A2, B1:29 and B2:45: the arms share “同一份预测残差,” the same predicted residual. | B6:45–49,57 explicitly allows different fitted priors, scales and gates. B3:30 and 56 also acknowledge this. | The registered comparison matches the **source of prior information and the learner family**. It does not establish equality of the fitted residual vectors. Verify actual fold-level equality before claiming it. |
| A2: N6 is a fixed-length correction, and C(F0) adds the predicted residual. | B6:43–47: N6's length is a multiplier of a speed-stratum residual scale; its direction is the signed stratum axis. The residual convention is prediction minus truth, so the correction is subtracted. The other arms have their own transformations and tuning. | “Fixed length” means fixed conditional on the fitted stratum and parameters, not one global length. |
| A2: the reference is 1% of the cell's native error. | B6:61 specifies the passing-seed all-final native mean for WOMD. B3:10,253 identifies the nuPlan reference as development-derived. | Do not present 3.185 as necessarily 1% of the held-out native error. I would verify the denominator of the reported held-out 20.2% headroom separately. |
| A3 and B1:30: one evaluation-label read per seed. | B6:11,70,101–106 explicitly changes the DenseTNT/NDPNet procedure to **up to three separately authorised reads**, for main readings, the noise subset, and display curves. | The main policy and oracle analysis is one read. A blanket one-read claim about the whole project is incorrect. The deviation is already documented and should be disclosed. |
| A3: all models use the same 5,858 WOMD scenes. | B6:25 gives the retained input population before final filtering. B8:441 still lists identity of the scene lists as unverified in that review. The replacement-eligible populations are demonstrably different. | Treat shared final scene IDs as something to demonstrate with a manifest or joint census, not merely equal counts. |
| A5: H7–H9 are untested variants. | B8:237,245–262,272 records actual tests and updates. | H7 has suggestive but inconclusive evidence; H8 has substantive evidence, including the training-filter exception; H9 failed its high-speed criterion and was consistent with the stationary stratum. |
| A5 refers to bands in the held-out stratified reading. | B8:400 explicitly gives points only. | These strata establish descriptive patterns, not resolved differences between strata. |

There are two further distinctions particularly important to the paper:

- **The primary projection–sign analysis is on six-mode best-path deletions, not Top-1 single swaps.** B5:65–76,100–109 is unambiguous. Its Top-1 version is secondary.
- B5's original plan includes a confirmatory S2, but B8:316 records the amended outcome: **the AutoBot held-out value of 0.916 is descriptive, not an S2 reading**. S6 is an architecture-secondary extension under B6:74–75, not an additional independent confirmatory sample. The B5 document itself is titled a freeze candidate; B6 references its separate freeze record. I would obtain that record and the subsequent site amendments for the final registry appendix.

I use the most recent reported status of the experiments in A4, rather than the administrative status in the older boards.

For clarity below, I use the following data-access shorthand:

- **P:** stored predictions and available pre-decision history/roster information.
- **E:** authorised stored outcome scalars, arm values, action errors, and identity keys.
- **F:** fitted objects or their sufficient records—coefficients, gates, fitted residual predictions, calibration offsets, or candidate scores. Their retention is not established by A6.
- **J+:** a new expressly authorised label-scoring operation, or an equivalent already-authorised output of a forthcoming reader. This does not necessarily require new predictor training.

For E and F, actual availability must be checked separately for each model. In particular, evidence that AutoBot's old tables supported a supplementary calculation, or that Wayformer's fourteen candidate-range fields were retained, is not evidence that their entire per-action ledgers remain available.

---

# 1. What the three questions currently support

## 1.1 Question one: how specific is the hindsight gain to the realised future?

### Established

The four reported single-swap headroom means are substantial relative to the prediction errors being evaluated. Re-optimising the same physical intervention menu against a matched substitute residual produces a large fraction of the original headroom in all four cells.

The three WOMD cells also provide a useful contrast:

| Model | Headroom | Donor re-optimisation ratio | Fixed-winner cross-seed transfer |
|---|---:|---:|---:|
| Wayformer | 44.172 | .732 | .108 |
| AutoBot | 75.106 | .791 | .414 |
| DenseTNT | 36.660 | .788 | .167 |

The most informative pair is AutoBot and DenseTNT. Their donor ratios are almost identical as point estimates, yet their fixed-action transfer ratios are very different.

**Reproducing an optimised value and reproducing a good intervention are empirically different phenomena.** That is a stronger and more precise finding than simply saying that the donor ratio is high.

### Not established

I would object to B1:37:

> “事后上界不小，但大半不依赖这一幕的真实未来。”

The literal experiment establishes that much of the *numerical magnitude of the optimised value can be reproduced* under a particular substitution procedure. It does not establish that a corresponding portion of the original gain was independent of the realised future.

There are three reasons:

1. The substitute residual is not an arbitrary future. Its construction preserves relevant structure. B6:63 specifies speed matching, different scenarios, nearest error-rank donors and rescaling to recipient error magnitude for these WOMD analyses.
2. The maximisation is performed again. The winner may be entirely different.
3. The donor ratio is an average of specified per-seed ratios, with a defined-subset numerator and all-final denominator under R3. It is not generally a decomposition of a common per-scene quantity.

The stronger sentence I would use is:

> Much of the magnitude of the hindsight optimum is reproducible after replacing the target residual, even though the intervention that achieves the optimum is often substantially less transferable.

That finding motivates the audit. It does not estimate the proportion of unusable headroom.

## 1.2 Question two: how much can a one-forward correction obtain?

The registered W4 result is good evidence for the paper's constructive contribution.

| Cell | W4, mm | Relative to the cell's registered reference | Interpretation |
|---|---:|---:|---|
| Wayformer WOMD | 0.588 | 0.22 Δ | Positive, considerably below the reference |
| AutoBot WOMD | 15.406 | 4.07 Δ | Positive, entire interval above reference |
| DenseTNT WOMD | 12.100 | 2.41 Δ | Positive, entire interval above reference |
| AutoBot nuPlan held-out | 2.530 | 0.79 Δ | Positive under both bands, magnitude relative to reference unresolved |

The result supports **using a one-forward correction as a serious comparator**. It does not support a universally large effect or the particular optimality of N6.

There is also a direct problem with the working proposition in B1:16 that the decision-time benefit is largely obtainable by one correction. If this refers to improvement beyond the common calibration, the ratios of the reported signed means are:

| Cell | W4/W1 |
|---|---:|
| Wayformer WOMD | 28.9% |
| AutoBot WOMD | 92.7% |
| DenseTNT WOMD | 144.7% |
| AutoBot nuPlan held-out | 40.0% |

In two cells, N6 obtains less than half the improvement that S obtains over C. Including the common calibration makes the one-forward system look much closer to S, but this answers a different question. As B3:52 correctly notes, these ratios are not additive contribution shares.

There is a particularly important qualification for Wayformer. The same N6 prediction improves over the training-calibrated baseline by only about **0.111 mm** at the point estimate, rather than 0.588 mm over the registered evaluation-side calibration. This is documented in B3:52 and B8:252,359. This does not invalidate W4. It means the positive conclusion should distinguish the registered comparison from robustness to reasonable alternative baselines.

Finally, the held-out minADE@6 reversal is material negative evidence about generality. The positive conclusion is about the three-second Top-1 loss, not about improving a multimodal predictive distribution in general.

## 1.3 Question three: what is the incremental value of actually changing the inputs?

The four W2 readings support a more coherent statement than “there is no single conclusion”:

> The tested swap policy does not have a uniform advantage over the registered one-forward correction. In every currently reported WOMD implementation, the upper endpoint of its marginal paired interval lies below the cell's 1% reference, despite resolved positive and negative effects in different implementations.

That is a worthwhile audit conclusion. The corresponding nuPlan result is different: it has a positive increment, a point above the reference, and both intervals cross the reference.

There are four boundaries to this result.

- It is a comparison of **two complete policies**, not the incremental benefit of stacking selection on top of N6. B3:72–89 correctly separates those experiments.
- It is a one-sided statement about S's advantage. In particular, DenseTNT's interval extends below \(-\Delta\). The result does not support symmetric equivalence.
- It is not a statement that choosing agents is useless. W1 is positive in all four cells.
- It is not evidence that S is an adequate approximation to the best attainable selector.

The held-out AutoBot comparison with A-S is valuable and, in my view, deserves greater prominence. The gain of 7.076 mm over a uniform draw on S's own intervention windows, with both bands positive (B3:212), is affirmative evidence that this ranking rule is doing something useful. The advantage over a strong correction and the advantage over uniform action selection need not be similar.

The old learned-policy results establish failure to demonstrate useful gains for those particular P_del and G_direct constructions. They do not establish failure of learned selection in general.

## 1.4 Is the B2 abstract sentence fair?

B2:101 is substantially fair as a description of the reported point estimates, but I would not use it unchanged. It omits the registered primary endpoint, describes the prior match too strongly if read as equality of fitted objects, and encourages an architectural interpretation of a comparison between implementations with several differences besides architecture.

**My proposed abstract wording for the evidence currently available:**

> Across three WOMD predictors and an AutoBot evaluation on held-out nuPlan recordings, hindsight selection of a single context-agent swap or no change reduced three-second Top-1 ego-trajectory error by 36.7–75.1 mm. Re-optimising against matched residuals from other scenes yielded 73–79% as much headroom. A one-forward correction and a swap policy using the same source of residual-prior information both improved on calibration in all four evaluations. The swap policy's increment over the registered correction ranged from −3.74 to +1.45 mm on WOMD, with all three marginal interval upper endpoints below 1% of native error, and was +3.79 mm on held-out nuPlan.

If the held-out native denominator is verified, I would restore the percentage range for headroom. It is easier to interpret than the raw millimetres.

I would also state in the main text that the swap policy queries additional candidate predictions, and that the DenseTNT positive control was accepted by exception.

---

# 2. What produces the hindsight headroom?

## 2.1 An exact account, rather than a first-order account

Define the trajectory norm

\[
\|v\|_A=\frac{1000}{30}\sum_{t=1}^{30}\|v_t\|_2.
\]

For a particular scene and predictor, let

- \(e=t_0-y\) be the native Top-1 error;
- \(d_a=t_a-t_0\) be the Top-1 displacement of swap \(a\);
- \(\mathcal M=\{0\}\cup\{d_a:a\in R\}\).

Then the hindsight headroom is exactly

\[
\boxed{
H=\|e\|_A-\min_{d\in\mathcal M}\|e+d\|_A.
}
\]

In other words, headroom measures how well the set of prediction displacements covers the *negative realised error*, relative to staying at the native prediction.

This formulation makes four determinants explicit:

1. **Error opportunity:** the native error is the most that could be removed.
2. **Response scale:** how far the model moves when an agent is swapped.
3. **Response geometry:** which directions and temporal shapes are accessible, and how densely they are covered.
4. **Target alignment:** how the particular realised error relates to that geometry.

The raw number of swap actions matters through the third determinant. A thousand nearly identical outputs are not equivalent to a thousand meaningfully different outputs.

This account is exact for the main Top-1 loss. It does not require approximate linearity.

### Why the decision-time question is different

Let \(Z\) denote a specified set of decision-time observations, including the menu if the policy is allowed to query it. For raw swap gains \(G_a\), the best possible expected value under that information is

\[
V^*(Z)=
\mathbb E\left[\max_a\mathbb E[G_a\mid Z]\right],
\]

with abstention available. The hindsight value is

\[
\bar H=\mathbb E[\max_a G_a].
\]

For any admissible raw-menu policy \(\pi\),

\[
\bar H-\mathbb E[G_{\pi(Z)}]
=
\underbrace{\bar H-V^*(Z)}_{\text{value of knowing the future}}
+
\underbrace{V^*(Z)-\mathbb E[G_{\pi(Z)}]}_{\text{shortfall of the tested policy}}.
\]

Neither component is identified by the donor ratio.

This is also why a large oracle–policy gap does not establish that the task is inherently unpredictable. A weak policy and a lack of decision-time information can produce the same observed gap.

## 2.2 A simple counterexample worth putting in the paper

Consider a one-dimensional version in which the error is equally likely to be \(+d\) or \(-d\), and the menu contains displacements \(+d\) and \(-d\).

- The hindsight gain is always \(d\).
- An independently drawn matched donor error also gives hindsight gain \(d\).
- The donor ratio is therefore one.

Now consider two worlds with the same error and menu distributions.

- In world A, a decision-time feature perfectly reveals the error sign. The whole hindsight gain is usable.
- In world B, the sign is independent of all decision-time features. Either nonzero action has expected gain zero, and the best decision-time value is zero.

The donor ratio and headroom are identical in the two worlds.

This is simpler than the synthetic example recorded in B8:139 and establishes the same essential boundary. It also explains why I would avoid describing the donor experiment as a numerical correction for the winner's curse. It is a **reference-target diagnostic**, not an estimate of the unbiased value of selection.

## 2.3 What the reported controls suggest

My working interpretation is that the data contain substantial low-dimensional error–response alignment, alongside a predictor-specific mapping from agent identities to useful displacements.

The most suggestive evidence is not the ordinary donor ratio alone. It is the three-way comparison in B3:207:

| WOMD model | Donor | Sign-reversed target | Rotated target |
|---|---:|---:|---:|
| Wayformer | .732 | .635 | .154 |
| AutoBot | .791 | .693 | .138 |

This is not what I would expect from an approximately isotropic response menu and isotropic error distribution. The response–error relationship is strongly anisotropic.

However, it does **not** establish that all menus are bidirectional within a scene, or that the anisotropy is solely a property of the prediction displacements. The temporal and directional distribution of the errors matters too. B8:377 is right to withdraw the stronger reading of the sign-reversal result.

The AutoBot noise controls further suggest that the phenomenon is not unique to replacing physical agents:

- Small 0.1 m perturbations, even with matched search counts, reproduce little headroom.
- Larger perturbations can produce comparable or greater optimised gains while their signed mean effect remains negative.
- The window-level correlation between noise headroom and swap headroom is high.

The last point is interesting but could be substantially generated by shared error magnitude, model sensitivity, menu size, and zero-opportunity windows. I would not accept the earlier inference in B8:360 that this establishes that window properties largely determine the headroom and that substitution is not special. The subsequent correction in B8:372 is appropriate.

### The projection–sign evidence

Using B5's definitions, for an action's scored best-mode displacement,

\[
D=1000\,\operatorname{mean}_t
\left(\|e_t\|-\|e_t+\delta_t\|\right),
\qquad
g=-1000\,\operatorname{mean}_t\hat e_t^\top\delta_t,
\]

with the stated zero-error convention, and

\[
B=1000\,\operatorname{mean}_t
\min\left(\frac{\|\delta_t\|^2}{2\|e_t\|},2\|\delta_t\|\right)
\]

using \(2\|\delta_t\|\) at zero error. The exact result is \(g-B\le D\le g\).

The empirical findings are that \(L\) reaches 0.893 at S1 and 0.872 at S6, where \(L\) is the seed-mean share with \(g<0\) among six-mode deletions with \(D<-1\) mm. The corresponding \(K\) values are about 0.911 and 0.910. These are separate site readings.

Two observations deserve emphasis:

1. **The inequality partly determines the observed agreement.** For example, whenever \(B\le1\) mm, every action with \(D<-1\) necessarily has \(g<0\), and every action with \(D>1\) necessarily has \(g>B\). Thus the distribution of \(B\) relative to the reporting threshold is important to understanding how informative the empirical \(L\) and \(K\) readings are.
2. The AutoBot S1 split, \(L=0.952\) without a best-mode index change versus \(0.188\) with one, is mechanistically more interesting than the pooled \(L\) alone. It suggests that the simple projection-sign description is least informative in a particular class of large or discontinuous changes. It does not, by itself, identify a physical mode switch.

I would request the S6 switch split already present in the per-seed artefacts, along with the registered Top-1 companion results. If available, I would also report the fraction of thresholded actions in which the small-\(B\) implication above applies.

There is a sign-convention issue in B4:22. If “projection” means \(g\), negative is correct. If it means the displacement's dot product with the prediction-minus-truth error direction, that dot product is **positive** for \(g<0\). B5's convention should govern the English explanation.

## 2.4 Live explanations and their best discriminating observations

The following are not mutually exclusive.

| Live explanation | Most discriminating observation | What it would mean | Access |
|---|---|---|---|
| Headroom differences are largely exposure to nonempty menus. | Compare headroom on all scenes, each model's eligible scenes, and the exact intersection of eligible scenes. | Large attenuation on common support would identify exposure as an important contributor. Persistence would leave response and error differences to explain. | P+E; some calculations already possible. |
| Larger or more diverse response sets generate more headroom. | Measure the loss of oracle value as the menu is compressed according to output-space coverage, rather than nominal action count. | Little loss after compression means many physical actions are redundant. Large loss means genuine output diversity matters. | P for coverage; E for realised oracle comparison. |
| Shared longitudinal structure or bias, rather than detailed scene-specific interactions, sustains the donor optimum. | On the *same* prediction menus, measure directional coverage for fixed synthetic longitudinal and lateral target displacements of matched magnitude and temporal profile. | Strong longitudinal asymmetry would implicate menu geometry itself; weak asymmetry would shift attention to actual residual distributions and their coupling to menus. | P. |
| Re-optimisation is crucial; the donor-selected action itself is not useful. | Choose the recipient-menu winner using a donor error, **freeze that action**, then score it against the recipient's actual error. | A large re-optimised donor value but near-zero fixed transfer would strongly distinguish available alternatives from useful choices. Positive fixed transfer would indicate shared actionable structure, although the donor matching is still privileged. | E if donor winner keys and real action losses exist; otherwise J+. This is not S-donor. |
| The low \(T\) is due to unstable maximiser identity among many nearly equivalent choices. | Compute the best common physical action across seeds, in hindsight, and compare its value with the average of the separate seed optima. | A high common optimum despite low \(T\) means the exact source maximiser is unstable, but jointly good actions exist. A low common optimum means more fundamental incompatibility. | E with physical action keys. |
| Training changes the mapping from physical action to displacement more than it changes useful displacement directions. | Transfer the *winning displacement* by selecting its nearest displacement in the target seed's menu, and compare with transferring the original identity. | Recovery through displacement matching would implicate the action-to-response mapping. Little recovery despite good geometric matches would implicate baseline errors or other seed differences. | P+E. |
| Transfer is mostly a stable property of which incumbent should be removed, not which outsider should enter. | Evaluate the source winner's outgoing row and incoming column separately in the target seed's gain matrix. | Transfer concentrated in rows points to incumbent effects; transfer in columns indicates stable information about outsiders. | E. |
| Swap effects partly arise from reordering, discretisation, or winner instability rather than useful context changes. | Compare the registered matched order controls with the same physical S and hindsight actions, together with output-path correspondence rather than slot-index correspondence. | Large order effects or unstable native winner correspondence would restrict the physical-agent interpretation. | P+E where order ledgers exist; some numerical retests need extra forwards. |

These tests are more informative about mechanism than a larger collection of architecture-level correlations.

## 2.5 The growth with candidate count

The candidate-range table supports an important but narrower observation:

> On the specified high-candidate populations, giving the oracle one random outsider and letting it choose the outgoing agent produces little consistent advantage over the deletion optimum. Substantial additional headroom appears when the oracle can choose among many outsiders.

The large positive increments are meaningful in magnitude. Their positive direction is less informative than it might appear. With fixed scene, loss and nested candidate sets, maximising over a larger set cannot hurt. The exact expected maximum under uniform sampling without replacement is also nondecreasing, with diminishing expected increments.

The relevant empirical questions are therefore:

- How large are the increments?
- How much of them survives a substitute target?
- How much survives transferring the action?
- **How much survives choosing the action at decision time?**

The current table answers only the first.

One useful numerical observation is that the first 32 candidates deliver approximately **72–77% of the one-to-all increase** in the candidate-range table, across the three models and both conventions. This is not the old claim about deletion explaining 70% of swap headroom. It describes where the growth from additional outsiders occurs.

Also, allowing abstention changes the widening increments relatively little. The effect is not primarily a consequence of removing the obligation to accept a harmful action. It is substantially an improvement in the value of the better available choices.

---

# 3. The DenseTNT reversal

## 3.1 Separate the two surprising results

There are actually two different findings:

1. S is worse than N6 by 3.739 mm.
2. A much less constrained correction, C(F0), improves by 48.944 mm over calibration and by 52.335 mm over native, exceeding the 36.660 mm raw swap oracle.

The first compares two restricted execution strategies. The second compares a continuous correction family with a finite intervention menu.

**The mechanism explaining the second need not explain the first.**

For example, losing access to very long correction steps could explain why C(F0) dominates the raw oracle, without explaining why S loses to a relatively conservative N6.

Indeed, even the N1–N5 corrections have DenseTNT pooled points of approximately 9.8–9.9 mm, exceeding S's 8.361 mm. That makes a single explanation based solely on the unrestricted correction's exceptional performance less convincing.

## 3.2 The most important missing quantity: the calibrated-menu oracle

Write

\[
b_i=J_{0i}-J_{Ci},
\]

and define the oracle corresponding to the actual S execution space:

\[
H_i^C=J(C_i)-\min_{d\in\mathcal M_i}J(C_i+d).
\]

This is not the registered raw \(H_i\). The registered S adds the swap displacement to the common calibrated prediction.

Now define

\[
X_i=J(C_i)-J(S_i),\qquad
Y_i=J(C_i)-J(N6_i).
\]

We have the exact relationship

\[
Y_i-X_i=(Y_i-H_i^C)+(H_i^C-X_i).
\]

The second term is nonnegative. It measures the shortfall of S relative to the oracle on **its actual calibrated action space**.

This gives three scientifically different possible readings of DenseTNT:

- If \(\bar H^C<\bar Y\), even a future-informed selector on this calibrated menu cannot, on average, match N6.
- If \(\bar H^C>\bar Y\) but \(\bar H^C<\overline{G_{\mathrm{C(F0)}}}\), the menu has enough potential for N6, but not for the unrestricted correction.
- If \(\bar H^C\) exceeds both, the aggregate oracle does not rule out a better selector. S's shortfall, rather than the mean attainable ceiling, becomes the central issue.

These cases would substantially change the paper.

### Useful bounds without rescoring every action

There is a way to begin answering this under A6.

Let \(m_i=\|C_i-t_{0i}\|_A\) be the calibration displacement. Since ADE is Lipschitz in the predicted trajectory,

\[
\max(0,H_i-b_i-m_i)\le H_i^C\le H_i-b_i+m_i.
\]

This follows by applying the triangle inequality to each raw and corresponding calibrated candidate, then taking the minimum.

For DenseTNT the resulting mean bound is centred at

\[
36.660-3.391=33.269\text{ mm},
\]

with half-width at most the mean calibration displacement.

Consequently:

- If the mean calibration displacement is below **15.675 mm**, the reported C(F0) gain of 48.944 mm would exceed even this upper bound on the calibrated-menu oracle at the sample-mean level.
- If it is below **21.169 mm**, the lower bound would exceed N6's 12.100 mm.

I do not know whether either condition holds. They are valuable because they identify a specific missing statistic, not because they establish the result.

There is another bound that does not require the calibration vector. Given the stored scalar \(J(C_i)\) and label-free menu displacements,

\[
H_i^C
\le
U_i
=
J(C_i)-
\min_{d\in\mathcal M_i}
\left|J(C_i)-\|d\|_A\right|.
\]

In particular,

\[
H_i^C\le \min\left(J(C_i),\max_{d\in\mathcal M_i}\|d\|_A\right).
\]

Thus for any direct correction gain \(Y_i^\mathrm{direct}\),

\[
\mathbb E[(Y_i^\mathrm{direct}-U_i)_+]
\]

is a lower bound on its positive scene-level advantage that **no calibrated-menu selector could erase**, even with hindsight.

This is an unusually useful diagnostic because it needs only P and E. Even if loose at the mean level, it may identify a scientifically important population of unreachable corrections.

## 3.3 Live explanations and the observations I would require

| Explanation | Most discriminating observation | How the paper changes depending on the result | Access |
|---|---|---|---|
| **The menu cannot reach sufficiently beneficial predictions.** | The calibrated-menu oracle just defined, compared with N6 and C(F0) on identical support. | Below a correction: report a genuine limitation of the tested intervention space. Above it: do not blame the mean ceiling; investigate action choice and surrogate quality. | Bounds P+E, tighter with F. Exact oracle needs stored calibrated action losses or J+. |
| **S is a poor approximation to a useful reachable correction.** | Project each actual N6 or C(F0) correction onto the nearest available swap displacement, preserving the original correction as the target, and score that projected policy. | If the projected policy beats S, the registered S scoring/tuning is an important limitation. If it also loses substantially to the direct target, the menu constraint becomes more plausible. | P+F for reach; calibrated realised results generally J+. |
| **Large correction steps are crucial.** | Take the actual fitted CG(F0) correction, preserve its direction and gate, and clip only its executed length to 150 mm or to the registered N2 cap. | If the gain collapses, write that large steps contribute substantially. If it survives, replace the step-cap explanation with a tuning, gate, or direction explanation. | Actual path and calibrated residual scoring: F+J+, unless the matched clipped variant was saved. A weaker diagnostic is possible with E. |
| **S's gate admits too many low-value changes.** | With S's ranking frozen, evaluate its gain under a common F0-only gate and compare it to the correction under that exact gate. | Recovery indicates a timing/abstention problem. Persistence indicates that restricting the gate is insufficient. | Some gate-only restrictions on already selected outputs are possible with E; full cross-gating needs F and often J+. |
| **The linear correction is repairing a systematic defect in native Top-1 decoding or near-horizon trajectory shape.** | Compare the frozen correction's final ADE with the native six-mode oracle, and report the native Top-1/minADE6 gap and trajectory profiles. | Exceeding the native six-mode oracle rules out pure native-mode reranking as a sufficient explanation. Failure to exceed it leaves reranking or mode calibration viable. | E if the native oracle and final arm losses were saved; B6:P4 requires the native oracle. |
| **The predictable residual is principally ego kinematics or native-output miscalibration, not contextual information.** | Nested feature-block ablation of the residual learner: ego history only; ego plus S0 geometry; full F0. | If most of the gain survives without surrounding-agent summaries, call it predictor-output/kinematic correction. A substantial incremental context effect supports a richer account. | Small new residual fits, normally J+; no new trajectory-predictor training. |
| **The result is concentrated in a particular seed, fold, or rare population.** | Distribution of the paired correction-minus-oracle contrast, with seed-specific values, fold contributions and gross positive/negative mass. | Broad stable gains support a systematic phenomenon. Concentration requires a narrower case-study interpretation and identification of the subgroup. | E; explicitly feasible for DenseTNT. |
| **The evaluation adaptation, leakage, or a technical problem makes the baseline artificially repairable.** | Independent reconstruction of a representative set of native and corrected predictions plus a blocked-split sensitivity excluding near-duplicate/log neighbours. | Agreement and persistence strengthen the finding; loss of the effect limits it to the evaluation construction or reveals an error. | Some audits P+E; blocked refitting generally J+. Original training artefacts needed for a training-quality diagnosis. |
| **Numerical score conventions, repeated modes, or order effects are driving the result.** | Registered F0-29 versus weight6 sensitivity and matched-order control, accompanied by repeated-path and winner-correspondence diagnostics. | Dependence on score representation or ordering restricts the conclusion to that implementation. Stability makes those explanations less likely. | Mostly registered products and P; verify delivery. |

I would not label the three DenseTNT seeds under-trained. Three seeds can certainly share a systematic training or adaptation problem, but the packet does not diagnose one.

A fair performance check must match the prediction target, horizon, decoder, training population and metric. An unmatched comparison to a published WOMD number could be more misleading than no comparison.

## 3.4 Specific disagreements with B2 §5

### “放开这一限制，DenseTNT 多改善 42.833”

The numerical difference is correct. The interpretation as the isolated effect of releasing a cap is not established.

B6:47 allows the arms their own transformations and tuning. Unless the selected residual vectors, scale parameters and gates are verified to be identical, this is a difference between fitted policies, not a one-factor cap intervention.

The same objection applies to the claim that equality of N1 and N2 aggregate gains proves that every active prediction had magnitude above the chosen step. Aggregate equality, even across seeds, does not by itself prove pathwise equality. Inspect the corresponding decisions before making that claim.

### The three-point \(\kappa\) explanation

The proposed evidence in B2:86 is particularly vulnerable to a denominator effect. Write

\[
\kappa=\frac{G_{\mathrm{C(F0)}}}{J_0}.
\]

Then

\[
\frac{G_S}{G_{\mathrm{C(F0)}}}
=
\frac{G_S/J_0}{\kappa}.
\]

A declining ratio as \(\kappa\) increases is therefore partly built into the variables. This does not mathematically force a reversal of W2, but it makes the displayed three-point pattern poor evidence for the proposed mechanism.

Moreover, \(\kappa\) measures the realised utility of a particular fitted correction, not an independent measure of residual-prediction quality. It reflects the population, calibration, learner, regularisation, step rule and native error.

I would retain the sealed forecasts as forecasts, but I would not make their success the principal test of this mechanism.

### “The same folds make leakage unlikely as the main reason”

B2:93 is too reassuring. Identical folds do not imply identical susceptibility to a dependence structure. The error residuals of different predictors can vary greatly in their spatial, temporal or scene-specific predictability.

### One new observation about seed concentration

The reported DenseTNT excess of calibration plus C(F0) over raw \(H\) is

\[
34.373,\quad4.722,\quad7.929\text{ mm}.
\]

The first seed supplies approximately **73% of the sum of those three excesses**. Removing it leaves a mean excess of about 6.33 mm.

For the comparison excluding calibration, the first seed supplies approximately **84%** of the total excess.

This does not negate the common sign. It shows that the striking magnitude of the correction-over-oracle result is considerably less stable than the direction of the registered W2 reversal. Those two forms of robustness should be reported separately.

---

# 4. Are the comparison baselines adequate?

## 4.1 The registered comparison is adequate for one specific question

The pair is an adequate comparison for:

> Which of these two previously specified strategies gives the better realised Top-1 prediction, using a common calibration and the same source of prior information, with the stated differences in fitting and computation?

It is not adequate by itself for:

- Whether agent selection generally beats direct correction.
- Whether access to additional candidate forwards provides useful information.
- Whether the menu is a better executor of an identical estimated correction.
- Whether the **physical identities** of the agents contribute value beyond the geometry of the prediction changes.

B6:57 already states most of this correctly. I would make its caution govern the paper rather than the stronger wording in B1 and B2.

The paper should distinguish at least three notions of matching:

| Match | Current status |
|---|---|
| Same available feature source for learning the prior | Substantially achieved within each implementation |
| Same numerical prediction of the residual, including fold-specific fit | Not established by the contract; requires verification |
| Same decision-time information and computational budget | Not achieved: S queries real candidate outputs |

The input slot budget is fixed **per predictor call**, not across the entire decision procedure. S can examine many more physical agents and predictions than N6. This is not necessarily unfair; it is a reason to report the value obtained for that additional access.

## 4.2 What I would require on the correction side

### A. Retain N6 as the registered comparator

Do not replace it retrospectively. The development history in B8 supports retaining it as a prospectively specified evaluation comparator.

But report the complete set of alternative corrections, or a compact representation of it, and include at least:

- M1: whether the signed principal-axis restriction matters.
- CG(F0): the unrestricted gated residual correction.
- C(F0): the corresponding ungated correction.
- The alternative calibration baseline where available.

At present, the strongest observation is that **the pooled rank of S relative to the ten corrections reverses across implementations**, not merely relative to N6. That is useful evidence against the objection that N6 alone was chosen to create the reversal. But the ten arms are highly correlated, and several effectively collapse to the same behaviour. They are not ten independent replications.

### B. Add paired uncertainty for the finite comparator family

This is relatively cheap if the arm-level scene values survive.

For each direct policy \(D_j\), calculate the per-scene paired gain difference

\[
Z_{ij}=G_i(S)-G_i(D_j).
\]

Average the passing seeds within each scene first, then use the appropriate common scene/cluster resampling. Construct simultaneous intervals for the ten differences, for example with a centred bootstrap maximum statistic.

The relevant fixed-family estimand is

\[
V(S)-\max_j V(D_j)=\min_j[V(S)-V(D_j)].
\]

Simultaneous lower and upper bounds for the individual contrasts give corresponding bounds for this estimand.

This avoids treating the largest observed correction point as if its identity had been fixed beforehand. It answers an useful question even if an honestly trained policy-family selector cannot be reconstructed.

**Access:** E only.

## 4.3 The comparator I most want: projection of a locked direct correction

I would add the following mechanism experiment. It is not the registered S and should not be named S.

Let \(q_i\) be a decision-time correction vector taken from an existing fitted direct rule, including its sign, length and gate. Use two predetermined target rules, preferably N6 and CG(F0), so that the conclusion does not depend on a target designed for one scale regime.

Define

\[
\begin{aligned}
D_i(q)&=C_i+q_i,\\
a_i(q)&=\arg\min_{a\in\{0\}\cup R_i}\|q_i-d_{ia}\|_A,\\
P_i(q)&=C_i+d_{i,a_i(q)}.
\end{aligned}
\]

Use deterministic physical-action tie breaking, with no change preferred on an exact tie. If the direct rule abstains, both outputs are C.

This asks:

> Given exactly the correction the one-forward rule intended to make, what happens if it must instead express that intention through a real swap?

The numerical prior is now identical by construction. The distinction between prediction of the desired change and execution of that change is much cleaner.

There is a further informative control. On nonzero \(q_i\), define

\[
L_i(q)=C_i+
\frac{\|d_{i,a_i(q)}\|_A}{\|q_i\|_A}q_i.
\]

Use C if the numerator or target norm is zero.

This third policy takes the **menu-selected length and abstention decision**, but moves in the direct correction's original direction and temporal shape.

The comparisons have clear interpretations:

- \(L(q)\) versus \(D(q)\): the effect of adopting the menu's selected length and abstention behaviour.
- \(P(q)\) versus \(L(q)\): the effect of the actual displacement's direction and temporal shape at the matched overall length.
- Registered S versus \(P(q)\): how the original selection procedure compares with an alternative implementation of the same correction target.

The first two comparisons involve a newly evaluated trajectory, not just an algebraic decomposition of two old gains. The intermediate policy makes them empirically informative.

The length-matched policy queries the menu and is **not** a one-forward deployment comparator. It is a mechanism control. If desired, an additional variant can force a nonzero action on the direct rule's active windows to separate abstention from length adaptation.

**Access:** P+F for the geometric projection. Scoring the resulting calibrated policies requires E if those paths happen to have been scored already; otherwise J+. No new predictor training or candidate forwards are necessary if the full menus are stored.

## 4.4 What I would require on the selection side

Before adding new methods, retrieve the actual outcomes and coverage of the D1–D5 controls in B6, where produced. In particular:

- Uniform replacement.
- The constant-velocity nearest-approach rule \(H_{\mathrm{cv}}\).
- G_direct.
- P_del, clearly distinguished as deletion rather than fixed-budget replacement.

The existence of a specification is not evidence of a result. Several of these are missing from the current synthesis.

I would then want two more substantial selection references.

### A. Same-window, same-menu randomisation

Extend the principle of the held-out A-S comparison to WOMD.

On S's actual fired scenes:

1. Use its selected physical swap.
2. Replace it with a uniform draw from the entire menu.
3. Keep its selected outgoing agent but randomise the incoming agent.
4. Keep its selected incoming agent but randomise the outgoing agent.

Compute the exact expected outcome of each randomisation by averaging the applicable action losses, rather than drawing one sample.

This distinguishes useful choice of the action from useful choice of the intervention windows. It also directly tests whether the additional outsider choice that expands the oracle is useful to the decision policy.

**Access:** E for a raw-output version using S's physical choice, provided the per-action errors and selections exist. The exact calibrated-output version needs calibrated per-action outcomes or J+.

### B. One competitive action-ranking model trained directly on realised gains

For a raw-menu comparator, use the stored action errors to train a small nested, scene-weighted ranker. A concrete version is:

- Inputs: F0, outgoing/incoming ranks and historical descriptors, the swap's displacement at 1/2/3 seconds, displacement norm, signed longitudinal and lateral components, and interactions between native-output/context features and displacement features.
- Target: \(J_0-J_a\), in mm, using only fitting-fold outcomes.
- Learner: a regularised linear-in-interactions model, or the already specified small first-policy MLP with the additional displacement features.
- Weight: equal weight per scenario and uniform weight over that scenario's training actions.
- Decision: choose the highest predicted gain subject to a threshold selected on inner-held-out scenes, with abstention available.
- Evaluation: signed raw gain on the untouched outer scene.

This differs from the earlier G_direct construction because it deliberately lets the ranker observe the actual candidate responses. It is a meaningful test of whether a poor surrogate, rather than a lack of actionable structure, limits S.

The raw version can be built from P+E and a small amount of new fitting. It should be compared to the raw oracle and raw-policy family, not silently entered as another W2 arm. A version targeting calibrated action gains requires those losses or J+.

### A stronger option if a new scoring operation is approved

Fit a common empirical residual distribution, rather than only a point residual. For each outer training set:

1. Produce inner-held-out predictions of the desired correction \(q_i\).
2. Retain the fitted-side residual deviations \(z_i=y_i-C_i-q_i\), using the proper exclusion fits.
3. For a test scene, use a predetermined number of these deviations from the same fitted speed stratum to construct candidate future offsets \(q_i+z_j\).
4. Define the common fitted risk of displacement \(d\) as

\[
\widehat R_i(d)=\frac1K\sum_{j=1}^{K}\|q_i+z_j-d\|_A.
\]

The direct policy minimises this risk over continuous trajectory displacements (framewise geometric medians for unrestricted ADE). The selection policy minimises the same fitted risk over the real menu plus abstention.

This would be a substantially stronger test of a common-prior claim than comparing two independently tuned point-prediction policies. It tests whether robust expected-loss scoring changes the result. I would regard it as an optional strengthening experiment, not a new main method.

---

# 5. What I would add, ranked by expected value

Before any additions, I would complete a short **data-availability and validity audit**. This is a prerequisite, not scientific exploration: verify final scene lists and weights, physical action keys, actual per-scene fields, outer-fold fitted records, score-view adaptations, positive-control status, and the numerical qualifications for all five implementations.

In particular, I would not permit an administrative misunderstanding about stored fields to determine the scientific design.

## Priority 1. Build the missing bridge from the raw oracle to the calibrated policy

**Paper sentence served:** “A large single-swap oracle does not directly measure the value captured by a decision-time selector.”

Let \(a_i^S\) be the action actually selected by S, with no change on abstention. Define

\[
X_i^{\rm raw}=J_{0i}-J_{i,a_i^S}.
\]

This is the realised gain of using the very same physical choice on the **raw** predictor outputs.

Then

\[
H_i-X_i^{\rm raw}\ge0
\]

is the exact within-menu regret of that action choice, and

\[
\bar H-W1
=
\mathbb E[H-X^{\rm raw}]
+
\mathbb E[X^{\rm raw}-X]
\]

separates the raw-menu shortfall from the change in realised action value induced by calibration.

B6:77 already anticipates a raw evaluation of the decision-selected action for the order-control analysis. Exploit that work rather than starting a new reader.

I would report the following row for every available implementation:

| Raw oracle | Raw uniform action | Raw action picked by S | Same action after calibration | N6 | Calibrated oracle, if available |
|---|---|---|---|---|---|

The origins must be clearly labelled; the first three gains use S0, and the others use C.

**Outcomes:**

- Low raw realised gain despite a large oracle: strong evidence of a shortfall for this decision rule on the actual oracle menu.
- Substantial raw realised gain but much less after calibration: the selection rule partly repairs bias that C already removes.
- Substantial improvement after calibration: calibration and action execution interact positively.
- A direct correction exceeding the calibrated oracle: a much stronger result about intervention-space limitations than is presently available.

**Needs:** P+E for the raw bridge and the bounds in §3. Exact calibrated oracle generally requires J+.

**Main pitfall:** The raw replay is not a policy retuned for the raw baseline. It quantifies the consequences of the existing choice, not the optimal raw policy.

This is my highest-priority addition because it changes the logical structure of the paper rather than adding another descriptive result.

---

## Priority 2. Put decision-time value and hindsight value on the same candidate-budget curve

**Paper sentence served:** “Increasing the number of agents available for selection expands hindsight opportunity, but the growth of realised decision-time value is a separate empirical question.”

The existing U1/U32/Uall table supplies the oracle half of this experiment. I would add the corresponding policy half on the same scenes, with the same sampled candidate columns and the same scoring origin.

### There is an exact and relatively cheap calculation

For a scene with \(L\) outsider columns, let \(z_j\) be the best realised raw swap gain in column \(j\), optionally clamped at zero. Sort the \(z_j\) in descending order. The expected maximum when sampling \(m\) columns without replacement is

\[
U_m=
\sum_{r=1}^{L-m+1}
\frac{\binom{L-r}{m-1}}{\binom{L}{m}}z_{(r)}.
\]

This gives the entire curve without requiring repeated random subsets.

The same calculation works for a fixed S scoring rule:

1. In each outsider column, find the action with the highest **decision score**, not the highest realised gain.
2. Sort the columns by that score, consistently resolving ties.
3. Let \(v_{(r)}\) be the realised signed gain of the corresponding selected action, or zero if its score fails S's frozen threshold.
4. Compute

\[
V_m^S=
\sum_{r=1}^{L-m+1}
\frac{\binom{L-r}{m-1}}{\binom{L}{m}}v_{(r)}.
\]

Unlike \(U_m\), this curve is not guaranteed to increase. It may flatten or decline as additional candidates expose weaknesses of the scoring surrogate.

The prior and fitted gate should be frozen. The population of available agents and F0's full-scene metadata should not change simply because fewer columns are queried. This is a query-budget experiment, not a change to the native slot cap.

I would use \(m=1,2,4,8,16,32,\mathrm{all}\), on the existing at-least-32 populations. Preserve the registered 100-draw U32 result; label the exact curve as an additional calculation.

Where possible, add a third curve for cross-seed transfer of the hindsight choice under the same restricted menus.

**Outcomes:**

- Oracle rises, policy is flat: additional hindsight choices do not translate into additional value for this policy.
- Oracle and transfer rise, policy is flat: stable opportunities exist that the policy fails to exploit.
- Oracle rises, policy falls: the policy increasingly optimises a misleading surrogate.
- Both rise substantially: valuable counterevidence to a strong sceptical reading of the paper.
- Both saturate early: an actionable finding about search efficiency.

**Needs:** E for the oracle and transfer curves; F or recorded candidate scores for S; calibrated action outcomes if the calibrated curve is desired. No additional physical intervention forwards if the menus are already retained.

**Main pitfall:** A fixed policy tuned for the full menu may be miscalibrated at small budgets. A second, budget-retuned curve would address this, but must use proper nested fitting. The frozen-rule curve should come first.

The AutoBot development S_rand58 and cheap-menu results in B8:279 make this particularly worth testing. They suggest that a substantial fraction of realised gain may be accessible with far fewer queries. They do not already supply the controlled curve above.

---

## Priority 3. Characterise effective menu size in prediction space

**Paper sentence served:** “The number of possible agent interventions overstates the number of meaningfully different predictions that they make available.”

The response table currently in progress is a good beginning. I would extend it with a quantity that has a direct interpretation for the loss.

For a menu \(\mathcal M\) and a compressed subset \(\mathcal B\subseteq\mathcal M\), containing the native no-change action, define

\[
r(\mathcal M,\mathcal B)
=
\max_{d\in\mathcal M}\min_{b\in\mathcal B}\|d-b\|_A.
\]

For **every possible target trajectory**,

\[
\boxed{
0\le H(\mathcal M)-H(\mathcal B)
\le r(\mathcal M,\mathcal B).
}
\]

The proof is one application of the triangle inequality to the full-menu winning trajectory and its nearest representative in the subset.

This is stronger than a maximum-displacement bound. Indeed, the maximum-displacement bound is the special case \(\mathcal B=\{0\}\).

There is also an exact interpretation: over arbitrary target trajectories, the worst possible loss of oracle headroom from this compression is precisely the covering radius \(r\). To attain it, take the target to be a full-menu prediction farthest from the compressed set. That is a mathematical property of ADE; it is not a claim that such a target is a realistic future.

### Practical implementation

- Start with the native trajectory.
- Repeatedly add the candidate trajectory farthest from the current representative set in ADE distance.
- Record the resulting radius at a few fixed representative counts.
- Report the fraction of original actions within 0.1, 1, 5, and 10 mm of an existing representative, with tolerances interpreted alongside the numerical controls.
- Compare the realised oracle and transfer values on these compressed menus where action errors exist.

It is also possible to compare the full swap menu with the deletion menu using directional distances between the two sets of outputs. This tells you whether the extra swap opportunities genuinely expand the accessible output space or largely duplicate deletion responses.

**Outcomes:**

- Thousands of actions collapse to a small set at a relevant tolerance: nominal search multiplicity is a poor measure of effective diversity.
- The menu remains genuinely diverse: physical interventions generate substantially different trajectories.
- A small response subset reproduces most oracle value but not the decision policy's performance: coverage and ranking reliability are different issues.
- Response diversity and oracle headroom differ markedly even at matched scale: directional alignment matters.

**Needs:** P alone for the geometric analysis; E for realised oracle and transfer comparisons.

**Main pitfall:** Constructing this compressed set from all outputs has already paid for the full menu. It is not evidence that an online selector can obtain these representatives cheaply. Also, the bound concerns the oracle, not the output chosen by a discontinuous, potentially unstable policy.

This is one of the few additions that I think could become a distinctive methodological component of the audit itself.

---

## Priority 4. Diagnose cross-seed transfer through common optimality and response transport

**Paper sentence served:** “The limited transfer of hindsight-selected agents reflects instability of the action-to-prediction mapping, the preferred correction, or both.”

On identical physical-action support across seeds, calculate

\[
H_{\rm common}=
\mathbb E_i\left[\max_a\frac{1}{s}
\sum_{k=1}^{s}G_{ik}(a)\right],
\]

beside

\[
H_{\rm separate}=
\mathbb E_i\left[\frac1s\sum_{k=1}^{s}
\max_a G_{ik}(a)\right].
\]

Both include abstention.

The inequality \(H_{\rm common}\le H_{\rm separate}\) is guaranteed. The amount of loss is not. This directly measures the cost of requiring a common physical intervention across fitted seeds, while allowing a common future-informed choice.

Then, for a source winner \(a^*\), evaluate three transfer rules:

1. **Identity:** apply \(a^*\) on the target seed—the registered T concept.
2. **Displacement transport:** choose the target action closest to \(d_{\rm source}(a^*)\).
3. **Path transport:** choose the target action whose final predicted trajectory is closest to the source winner's final trajectory.

Use no target truth when selecting the transported action. Retain the signed target outcome and report a matched uniform-action reference. All three procedures remain diagnostic because the source winner used the future.

**Outcomes:**

- Low T, high common optimum: exact winners are poor representatives of jointly useful actions.
- Displacement transport repairs T: useful displacement directions persist, but agent identity does not transfer.
- Only final-path transport repairs T: the predictors' native trajectory differences are important.
- None repairs T and the common optimum is low: the seed dependence is more fundamental.

For DenseTNT, the reported 3.8–4.9% exact winner agreement is not interpretable without this kind of regret/near-optimality analysis. Exact identity agreement can be tiny even when many good alternatives exist.

**Needs:** P+E, including physical keys. No new labels if the required action gains survive.

**Main pitfall:** Recovery through transport is not a decision-time achievement. It is a diagnosis of what aspect of the privileged winner generalises.

---

## Priority 5. Perform the matched-execution and comparator-family analyses

**Paper sentence served:** “The observed selection–correction comparison is not an artefact of choosing one unusually weak correction or one particular execution parameterisation.”

I would combine the finite-family paired bands and the locked-correction projection experiment in §4.

In addition, if a new scoring operation is approved, I would vary the quality of the prior **within the same model, same menu and same evaluation scenes**, rather than relying primarily on variation across models.

One design is to fit a small predetermined ladder of prior information:

1. Ego kinematics.
2. Ego plus S0 geometry.
3. Full F0.

For every level, use the same numerical fitted target for the direct and projected execution rules. Record an inner-held-out measure of prior quality that is independent of the outer policy comparison. Report the change in the projection-versus-direct contrast as the prior improves.

This tests a version of the B2 mechanism much more directly than the \(\kappa\) scatter.

**Outcomes:**

- The menu constraint helps weaker fitted priors and hurts stronger ones within several models: substantive support for the regularisation account.
- The effect is independent of prior quality: withdraw that mechanism.
- The relationship only appears when gates are separately tuned: attribute the result to the combined execution and tuning strategy.
- The relationship holds for unrestricted direct correction but not N6: distinguish the explanation of the DenseTNT correction-over-oracle finding from the explanation of W2.

**Needs:** E for finite-family uncertainty; F and normally J+ for the execution intervention and feature ladder. No new predictor training.

**Main pitfall:** Adding features is not guaranteed to improve a prior. The quality ladder must be verified, not assumed. The earlier CL248/CL253 history is a particularly strong warning about this.

---

## Priority 6. Complete a compact robustness and external-validity package

**Paper sentence served:** “The effect is observed under a defined loss, evaluation design and intervention opportunity, with specified sensitivity to benchmark dynamics.”

This package should contain:

- Common-support and exposure-standardised WOMD results.
- Per-seed and leave-one-seed-out estimates.
- The DenseTNT concentration analyses.
- Alternative calibration comparisons.
- The history-dynamics analysis in §6 below.
- The already available alternative-loss readings, including negative ones.
- Model-specific numerical, order and planted-control qualifications.

**Needs:** Mostly P+E. Use existing products before requesting additional scoring.

**Main pitfall:** A mass of post-hoc robustness results can obscure rather than strengthen the registered conclusions. I would decide the reporting order and the interpretation of adverse results before entering the additional private tables.

### What I would not do

I would not prioritise:

- Another large set of gate decompositions on AutoBot development data. The project has already investigated this extensively.
- Further algebraic bounds on fixed-priority combinations of N6 and S unless they lead to an evaluated new policy. B3 largely settles what can be learned from the existing scalar decomposition.
- A new architecture-level threshold or regression on five models.
- Treating \(\bar H-\bar H'\) as a recoverability ceiling.
- A larger multi-object campaign before determining whether changing the single-swap query budget changes decision-time value.
- A new method paper inside the audit paper.

---

# 6. Cross-model claims and dataset mildness

## 6.1 The most important cross-model control is intervention eligibility

This is a larger issue than the boards currently make it appear.

B3:165 gives 3,247 replacement-eligible Wayformer scenes and 4,972 AutoBot scenes out of 5,858. B6:25 gives 3,247 as the K31 input eligibility count for DenseTNT/NDPNet before final filtering.

Where the all-final population and those eligibility counts are confirmed, noneligible scenes have zero raw swap headroom and zero N6/S increment over C. Hence, for any such endpoint \(Z\),

\[
\mathbb E[Z]=P(R)\mathbb E[Z\mid R].
\]

The implied eligible-scene means are:

| WOMD model | Eligible fraction | All-scene H | Eligible H | All-scene W4 | Eligible W4 | All-scene W2 | Eligible W2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wayformer | 55.4% | 44.172 | 79.69 | 0.588 | 1.06 | 1.445 | 2.61 |
| AutoBot | 84.9% | 75.106 | 88.49 | 15.406 | 18.15 | 1.209 | 1.42 |
| DenseTNT* | 55.4% | 36.660 | 66.14 | 12.100 | 21.83 | −3.739 | −6.75 |

\*DenseTNT conditional calculations assume the 3,247/5,858 census survives final filtering as intended. These are arithmetic point conversions, not newly estimated conditional confidence intervals.

Two important things follow.

1. The AutoBot–Wayformer headroom gap falls from about **30.9 mm to 8.8 mm** when each is expressed per eligible scene.
2. The ordering of AutoBot and DenseTNT W4 reverses under the conditional means, subject to the DenseTNT census check.

This does not demonstrate that eligibility causes the difference. The eligible subsets are still different populations. But it shows that the raw table is substantially influenced by exposure to an intervention that many scenes cannot receive.

A related point: DenseTNT's S intervention rate of 95.16% is a rate **among eligible scenes**. Under the K31 census, this corresponds to roughly 52.7% of all scenes, not almost all evaluation scenes.

I would put a small eligibility column in the main results table.

### The cross-model analysis I would run

Report, without replacing the registered all-final estimates:

1. **All-final:** the registered operational result.
2. **Eligible:** results on each model's nonempty menu.
3. **Common eligible:** the exact common scene intersection, reusing the original fitted models and decisions.
4. **Matched physical-action support:** where possible, recompute the raw oracle and query-budget analyses over the same legal physical swaps.

Use a common scenario bootstrap across architectures for differences of endpoints. For example, compare the per-scene, seed-averaged \(W2_{\rm WF}-W2_{\rm DT}\), not the fact that two separate confidence intervals happen to have different signs.

For magnitude comparisons, report both millimetres and native-error-normalised gains on the corresponding support. Recompute the normalising denominator on that support. Keep the registered all-final \(\Delta\) unchanged for its original reading.

If claiming a population-level relative bound, a supplementary paired analysis of \(W2-0.01J_0\) would also address uncertainty in the normalising scale. That is separate from the registered convention of fixing \(\Delta\) across resamples.

## 6.2 Which board claims survive?

| Claim | Assessment |
|---|---|
| B2:10, W2 has no uniform positive direction across the reported architectures. | **Keep**, as an observation about the tested implementations. Do not say architecture alone caused the reversal. |
| B2:11, the pooled ordering relative to all ten direct corrections reverses. | **Keep**, explicitly as a pooled point-ranking statement. Include the DenseTNT seed-08 qualification. |
| B2:12, at DenseTNT a direct correction exceeds the raw single-swap oracle. | **Keep**, with common support, native origin, seed values, paired uncertainty and the raw-menu qualification. |
| B2:13, donor ratios lie in a narrow numerical range. | **Keep descriptively**. It is not evidence of statistical equivalence or a shared mechanism. |
| B2:13, fixed winners retain 11–41%. | **Keep with the target-oracle denominator specified.** It is repeatability, not deployment performance. |
| B3:12, S-fired scenes concentrate N6's gains and losses across models. | Retain only the limited descriptive observation for the original fits. B2:111 correctly withdraws the generalisation. |
| B3:196, the random one-column comparison has no stable advantage; widening produces a large increment. | **Keep**. Do not turn the guaranteed direction of oracle growth into a discovery about usable information. |
| Comparing the magnitude of U32−U1 between models as an architecture property. | **Do not do this** without common scenes, physical support and a query-count control. Even the number of outgoing actions per column differs. |
| B2:86, stronger predictable residuals make input constraints harmful. | **Hypothesis only**. Apply a within-implementation intervention before making this a mechanism claim. |
| B1:54, two more architectures can establish whether the reversal is a general law or an isolated exception. | **Drop that framing.** Five selected architectures cannot identify a population law. They can establish the extent of repetition within this benchmark study. |
| Hindsight gain divided by decision-time gain as a cross-model measure of conversion. | **Drop as an estimand of recoverability** unless the baseline, feasible outputs and population are matched. |

B6:81 also correctly identifies a limit: subsampling the K31 action menu does not recreate a predictor trained and evaluated with a native K14 roster. A common subset improves descriptive comparability; it does not eliminate training or representation confounding.

## 6.3 Testing H11

I take B10:4–5 and B8:411 as governing. The professor's hypothesis is about the lack of a clear relationship between scene complexity and the **N6-versus-S contrast**, not a claim that dataset composition explains the entire cross-architecture reversal.

I would split H11 into two hypotheses:

- **H11a — range restriction:** the evaluation task contains few scenes of sufficiently intense ego dynamics or interaction.
- **H11b — effect modification:** the incremental advantage of S changes meaningfully in such scenes.

H11a can hold without H11b. It is important not to combine them.

### Step 1: measure the range, without outcomes

The authorised range table in B8:438 is appropriate. I would add one interaction-specific quantity if available from history: short-horizon closest approach under historical constant-velocity extrapolation, particularly involving an outsider that is not in S0.

This is more directly relevant to input selection than ego acceleration alone.

Use:

- Speed, braking and acceleration.
- Lateral acceleration and yaw rate with low-speed reliability safeguards.
- Nearest-agent distance.
- A closing-speed or time-to-conflict proxy.
- Counts and severity of interactions involving excluded agents.

Separate the all-scene and replacement-eligible populations. Confirm that history lengths, units, masks, sampling frequencies and differentiation/smoothing rules are comparable.

Do not define “aggressive” solely as the top 5% of this sample. That guarantees a 5% prevalence and cannot test the scarcity premise. Use interpretable absolute thresholds, justified before the outcome analysis, alongside distributional quantiles.

### Step 2: test the policy contrast

I would predefine one primary dynamics contrast and a small number of supporting strata. For example:

- Low versus elevated historical dynamic intensity, with stationary scenes separated.
- Low versus high predicted interaction with outsiders.

Report \(H\), W4, W1, W2, eligibility, and actual intervention rates in each stratum.

The main statistical quantity is the paired contrast of W2 across strata:

\[
\delta_{\rm dyn}=
\mathbb E[W2\mid \text{high dynamics},R]-
\mathbb E[W2\mid \text{low dynamics},R].
\]

Then examine whether it persists at comparable speed, outsider counts and decision-time predicted difficulty. A second analysis should show the operational all-final contrast, because eligibility itself may be a consequence of scene composition.

Use common strata across WOMD models and the correct day/cluster structure for nuPlan. Report effective numbers of independent recording units, not only window counts.

The existing AutoBot held-out speeds suggest a gradient in W2, from 1.184 to 2.521 to 5.348 mm. That is a reason to investigate, not confirmation of H11. Speed, aggressiveness and interaction demand are different concepts.

### Step 3: what would justify a benchmark-limitation claim?

| Finding | Appropriate conclusion |
|---|---|
| High-dynamic scenes are scarce and the corresponding W2 intervals are wide. | The benchmark has insufficient resolution to determine the effect in this regime. |
| They are scarce, and a consistent, resolved W2 difference appears in those scenes. | The aggregate result is sensitive to the prevalence of this regime. Show the effect of changing its weight. |
| The range is broad and W2 is approximately unchanged with reasonably tight intervals. | Evidence against H11 over the observed range. |
| The apparent effect disappears after accounting for eligibility, speed or candidate count. | The original complexity association was explained by those measured differences, not necessarily by dynamical intensity. |
| An independently selected, enriched high-interaction ego sample reproduces a much larger effect. | Substantially stronger evidence that the original benchmark composition suppresses the measured average. |

For the strongest claim, I would want the enriched evaluation or at least a credible external target distribution with adequate overlap for reweighting.

“Few aggressive scenes” alone is not evidence that a more aggressive distribution would favour S. It might favour the correction even more.

---

# 7. Assessment of the directions in A9

My assessment of these directions does not change the evidentiary conclusions above. It changes the emphasis I would give to several implementation choices. In particular, I would enlarge A beyond response magnitude, make B a conditional secondary analysis rather than the first transfer experiment, and substantially modify C and D.

| Direction | What favourable and adverse results would establish | Main flaw or risk | Recommendation |
|---|---|---|---|
| **A. Response magnitude and hindsight headroom** | Strong correspondence after controlling exposure and scale supports a response-geometry account. Weak correspondence indicates that coverage or target alignment matters more than amplitude alone. | The bound is mathematical; a strong association can be produced by shared zeros, menu size and error opportunity. It does not identify an explained percentage. | **Keep and expand.** Use the coverage-radius analysis in Priority 3 and the calibrated-menu bounds in §3. |
| **B. Cross-architecture transfer** | High transfer relative to within-architecture transfer would indicate common useful physical interventions. Low transfer would indicate limited portability across implementations. | Identity mismatch, differing native rosters, different target baselines, and outcome-dependent filtering of mappable winners. A source winner is still chosen with the future. | **Keep conditionally.** First run the within-architecture common-optimum and displacement-transport tests. Then use B where physical support is demonstrably compatible. |
| **C. W2 stratified by N6 score or residual norm** | A declining W2 with score is consistent with the working explanation; a flat or increasing result challenges it. | Prediction magnitude is not prediction quality. The score also controls activation, and W2 contains N6's gain with a negative sign. Conditioning on the score can change policy exposure by construction. | **Modify.** A useful descriptive analysis, not the mechanism test. Add gates, actual step lengths, coverage, and an independently estimated prior-quality measure. Priority 5 is stronger. |
| **D. Nested family envelopes** | Persistence of the sign pattern under honest family selection would make the comparison much more robust. A changed sign would show that the answer depends on the comparator construction. | A serious hidden leakage risk arises if the existing outer-OOF scores are reused to select a policy for another outer fold. The selection-side candidate family is not yet adequately specified. | **Keep if properly nested; otherwise use simultaneous fixed-family comparisons.** See below. |
| **E. Dynamic-range table and H11** | A restricted range plus a reproducible interaction would support benchmark sensitivity. Broad range and tight null interactions would weaken H11. | History intensity is not necessarily future manoeuvre intensity; scarcity alone is inconclusive; multiple strata can generate accidental patterns. | **Keep**, with the two-stage test in §6. |
| **F. Noise-amplitude curves** | Large gains at genuinely small perturbations would show that broad agent intervention is not necessary for much of the oracle value. A low small-amplitude result restricts that explanation. Larger-amplitude success demonstrates scale dependence. | Search counts do not match effective diversity or displacement magnitude. N1b moves all agents and has a \(\sqrt n\)-larger joint displacement. The high-amplitude curves are display-only under R3. | **Complete the required registered work**, but do not make this the principal new mechanism campaign. |
| **G. Other papers' selection rules** | Competitive performance would demonstrate that the audit can distinguish useful existing selectors. Poor performance would restrict the claim to the faithfully adapted rules. | Many published procedures solve a different problem, alter the number of agents, use different losses, require retraining, or use hindsight. | **Keep one or two faithful comparators**, not a survey-sized reproduction. Retrieve the original papers first. |
| **H. A new method** | A successful method could supply a constructive example; failure would add little to the audit. | Development selection, additional tuning, and dilution of the main claim. | **Drop as a separate objective.** A diagnostic comparator may become useful enough to report, but do not organise the paper around method superiority. |
| **I. Non-ego targets** | Repetition would substantially extend external validity. A different result would establish a meaningful scope limit. | Changes prediction population, interaction importance, candidate eligibility, and possibly training. It does not isolate dataset mildness. | **Defer under the present schedule**, unless there is an unusually inexpensive, already supported prediction path. Explicitly limit the paper to ego targets. |
| **J. Retraining with a larger agent budget** | Improvement would establish a different resource/representation trade-off. No improvement would show that merely enlarging that implementation's roster is insufficient. | Changes training, native predictions, opportunities for swaps, memory and computation, and possibly the population. It does not answer the fixed-budget audit directly. | **Defer.** It becomes central only if the paper claims that selection is preferable to increasing model capacity. |

### Critical implementation details for B and D

**B: cross-architecture transfer.** Do not choose an architecture's full-menu winner and then discard scenes where that winner cannot be mapped. That conditions evaluation on the source oracle's result.

Instead:

1. Establish common scene, time, pose, SDC and physical agent identities.
2. Intersect legal physical action sets before using outcomes.
3. Recompute the source winner on the intersection.
4. Compute the target oracle on that same intersection.
5. Recompute the within-architecture transfer reference on the restricted menus.
6. Report signed transfer in both directions, with common scene resampling.

If this leaves inadequate support, stop the identity-transfer analysis. Output-space transport remains meaningful as a different experiment.

**D: nesting.** Ordinary OOF predictions from the existing five-fold run are not automatically sufficient to train a second selector of the best arm.

For outer fold \(a\), a stored prediction on fold \(b\ne a\) may have been generated by a model trained partly using fold \(a\)'s labels. Using that prediction to decide which arm to deploy on \(a\) reintroduces information from the evaluation fold.

An honest construction must use inner predictions whose entire fitting chain excludes \(a\), as in B6:D8. Compare arm/hyperparameter candidates on those inner-held-out outcomes, select the family member, refit excluding \(a\), and evaluate once on \(a\). If the arm policy itself contains tuning, it must be included in that training procedure.

On the selection side, I would use a predetermined family such as the original S, a locked-target projected selector, and a gain-ranking selector, with abstention available to each. S-donor is useful as a control but should not count as a genuine current-scene selection method.

If the necessary inner-fit records are missing, the finite-family inference in §4 is the cheaper legitimate alternative.

---

# 8. NDPNet and MTR: what would change the paper?

NDPNet is outcome-unseen by the science session but **not label-unread**. I would preserve that distinction. Newly conceived analyses of its stored records are post-read analyses even if the current investigators have not yet seen the joint numbers.

## 8.1 Outcome-dependent wording

| Outcome | Effect on the abstract |
|---|---|
| Both new WOMD cells have positive W4 lower endpoints and all applicable qualifications are met. | Extend the positive registered-correction statement to five WOMD implementations. |
| Either has a W4 interval crossing zero. | Restrict the positive statement to the supported cells. State that the additional implementation was unresolved. |
| Either has a wholly negative W4 interval. | Make the limitation of this particular correction a major finding. Continue to report the broader correction family separately. |
| Both have W2 upper endpoints below their own \(\Delta\). | Retain the literal all-five WOMD upper-endpoint statement. |
| Either W2 upper endpoint reaches or exceeds \(\Delta\). | Withdraw the all-five upper-endpoint claim, regardless of whether its point is below the reference. |
| A W2 lower endpoint itself exceeds \(\Delta\). | Promote that implementation as strong evidence of a substantial positive selection increment. It is more informative than merely satisfying class A. |
| A W1 interval fails to exclude zero. | Withdraw “the swap policy improved on calibration in every evaluation.” Keep the separate W4 and W2 readings. |
| A donor ratio departs from .732–.791 but remains large. | Update the range. Do not treat departure from a post-hoc narrow numerical range as failure of the general diagnostic observation. |
| A donor ratio is low, close to one, or above one. | Report the corresponding heterogeneity. A low value challenges replication of the large donor optimum; a value above one is not a contradiction of the design. |
| A new T is high. | Restrict the low-transfer account, and investigate whether common physical interventions or common response geometry explain the difference. |
| S's ranking against M1, CG or the correction family differs materially from W2. | Emphasise comparator sensitivity rather than using W2 as representative of all correction comparisons. |

The existing resolved positive and negative W2 instances already establish that a uniformly positive advantage does not hold in the current suite. No outcome of the remaining two cells can reverse that fact unless an existing result is invalidated.

I would score B2's sealed forecasts, including the 4.8% rule, without changing their original definitions. A successful two-model prediction is useful prospective evidence for an exploratory pattern. It is not a substitute for the within-model intervention.

### Registration qualifications

For NDPNet, apply B6:E5/E8 literally: three completed seed status records, the prescribed usability gates, explicit two-of-three wording where required, no pooled W state with fewer than two passers, and the model's own positive-control disposition.

For MTR, B3:249 identifies an additional important condition: compare the formal batched evaluation and single-action check on common support. If that changes a zero or reference reading, the conclusion becomes numerically conditional. Do not infer the direction of W2 from the frequency of coordinate discrepancies alone.

I cannot verify the exact MTR clauses without the signed pages.

## 8.2 What I would try to preserve at the MTR read

The signed registrations must not be edited. The following is a request for an **authorised descriptive retention plan**, only if the existing registration and owner ruling permit it. Otherwise the quantities remain unavailable; they should not be smuggled into a registered read.

The most valuable irrecoverable fields, in descending order, are:

| Priority | Field or aggregate | Reason |
|---|---|---|
| 1 | Raw Top-1 ADE for every physically keyed swap and deletion, with native ADE and source winner keys, or approved sufficient summaries | Supports almost every new oracle, transfer, row/column and candidate-budget analysis. Predictions alone cannot supply these outcomes later. |
| 2 | **Per-scene calibrated-menu best loss** \(\min_a J(C+d_a)\), including abstention | One scalar per scene supplies the missing ceiling for the actual S execution space. It cannot generally be reconstructed from raw action ADEs. |
| 3 | Raw ADE of S's chosen physical action and raw matched uniform, row-uniform and column-uniform means | Enables the raw oracle–policy bridge without exporting whole private action tables. |
| 4 | **Actual N6 firing flag**, S firing flag and reasons for nonexecution | B3:245 correctly notes that zero realised gain does not identify abstention. The decision score alone may also be insufficient without the fitted cutoff and missing-value rules. |
| 5 | Actual executed length, direction representation, and fitted gate/scale version for N6, S, C(F0), CG(F0), and N2 | Needed to distinguish step limitation from differences in tuning. The predicted-residual norm is not the same as the executed correction length. |
| 6 | Fold-specific fitted-prior fingerprints and sufficient prediction objects, including selected ridge coefficient, standardisation, threshold, speed axis/scale and calibration displacement magnitude | Verifies whether the claimed numerical prior match actually holds; permits later reproduction of candidate scores and geometric bounds. |
| 7 | Inner-held-out arm utility summaries with their exact exclusion sets | Enables honest family selection later if the existing tuning procedure supplies sufficient records. |
| 8 | Aggregate real-recipient gain of frozen donor-selected winners, beside the donor re-optimised gain | Distinguishes re-optimisation from usefulness of the same selected intervention. |
| 9 | Required projection-site splits, seed values, counts, Top-1 companion values, and numerical-condition summaries | Prevents the current S6 situation in which the aggregate is known but its required explanatory fields are absent from the delivery. |

Some of these require additional computations during scoring rather than simply retaining values already produced. That distinction matters for authorisation.

If only one additional outcome scalar were possible **and per-action raw ADEs were otherwise retained**, I would choose the calibrated-menu minimum loss.

I would not request stored truth coordinates or per-frame error vectors in violation of the project's controls. All of these analyses can be designed around authorised scores, fitted predictions and aggregates.

---

# 9. The three objections most likely to sink the paper

## Objection 1: “The oracle experiment is not connected to the decision problem you claim to audit.”

A reviewer could reasonably argue that maximising over many interventions predictably generates a large gain; that the donor experiment re-optimises rather than measuring achievable value; and that the tested policies use a different baseline from the oracle.

This is, in my judgment, the most dangerous objection.

**Cheapest answer:** score S's existing physical choices on the raw menu, report the matched same-window uniform reference and raw oracle regret, and put the oracle and policy on the same candidate-budget curve where the necessary scores survive. Add the simple nonidentification example from §2.

This would distinguish the paper from a demonstration that an oracle has access to the future.

## Objection 2: “The result is determined by two arbitrary policy implementations and an inaccurate claim of matching.”

The registered N6 is not the best observed correction. The registered S is only one way to use a menu of real predictions. Their fitted residual predictions may differ, and their computational access certainly differs.

**Cheapest answer:** verify and disclose the actual fold-level prior match, report paired comparisons with M1 and CG and uncertainty for the finite correction family, retrieve the registered simpler selectors, and explicitly report the query cost.

**Stronger answer:** the locked-target projection and length-matched comparison in §4. This would be the most valuable new scoring experiment if one is possible.

## Objection 3: “The interesting reversal is a property of a questionable checkpoint or evaluation pipeline, and the cross-model generalisation is confounded.”

The negative W2 occurs in the model with the highest native error and uncertified positive control. The native agent budget and feature representation also differ across implementations. The paper uses one particularly responsive loss on ego targets.

**Cheapest answer:** provide a unified census and common-support analysis; show the exact DenseTNT correction-minus-oracle paired distribution and per-seed results; report physical-order, usability and numerical checks; demonstrate the native six-mode quality and score-view sensitivity; and show the main conclusion with and without the exceptional DenseTNT cell.

If feasible, independently reproduce the DenseTNT scoring pipeline on synthetic planted cases drawn from the empirically relevant response scales. Disclose the original K6 failure rather than retroactively declaring the original positive control certified.

The stronger defence of the paper is not that every implementation is equally good. It is that the audit remains informative when implementation quality, predictability and feasible intervention spaces differ.

---

# 10. Additional findings and missing facts

## 10.1 A useful pattern in the S-donor table

The following point differences can be reconstructed from B2:

| WOMD model | S − S-donor | N6 − S-donor | S − N6 |
|---|---:|---:|---:|
| Wayformer | 1.500 | 0.055 | 1.445 |
| AutoBot | 6.672 | 5.463 | 1.209 |
| DenseTNT | 2.626 | 6.365 | −3.739 |

Minor differences of 0.001 mm are possible from rounding.

The current-scene swap menu gives a higher point estimate than the donor-menu policy in **all three** implementations. Meanwhile, N6 also gives a higher point estimate than the donor-menu policy in all three.

This is a useful corrective to the interpretation of DenseTNT. Its negative W2 does not mean that access to its own menu has no value relative to an alternative menu. It means that its direct correction has a still larger advantage over that particular donor comparator.

This is not an additive causal decomposition, and the points require paired uncertainty and a check of decision-donor matching. But it suggests a better structure for a mechanism figure: compare real-menu, donor-menu and no-menu execution side by side.

## 10.2 DenseTNT's gate decomposition is less decisive than its board suggests

B2:41 observes that \(D_A=-3.492\) of the total \(-3.739\) occurs in S-active scenes. That is informative about the insufficiency of simply letting N6 fill S's abstentions.

It does not establish that almost all the difference arises on scenes where **both policies actually act**.

The S-active contribution contains both

\[
A\cap F \quad\text{and}\quad A\setminus F.
\]

And a highly permissive S gate can be harmful precisely because it opens too often. A small contribution from S's abstentions cannot rule out that explanation.

The appropriate wording is:

> Most of the registered difference occurs on S-active scenes; the current summaries do not separate unnecessary S interventions from differences in the two active execution rules.

## 10.3 There is an aggregation issue in the held-out speed table that should be checked

The speed-band points in B8:400 cannot be combined into the reported overall means by simply using the stated window counts.

For example, weighting the three W2 points by 1,639, 1,190, and 1,988 windows gives

\[
\frac{1639(1.184)+1190(2.521)+1988(5.348)}{4817}
\approx 3.233,
\]

not 3.794. The analogous calculation gives about 2.162 for W4, not 2.530.

The main analysis is day-weighted, so a discrepancy with naive window weighting is not itself an error. However, the discrepancy warrants a more specific check. **There is no common set of nonnegative stratum weights that simultaneously reproduces the displayed overall calibration gain and W2 from those three pairs of stratum points.**

For instance, at a calibration gain of 14.264, the maximum W2 obtainable by a common convex combination of the three printed calibration/W2 pairs is approximately 3.324, below the reported 3.794.

Possible explanations include within-stratum renormalisation of day weights, different eligibility populations, or a different aggregation procedure across seeds. These can all be legitimate estimands. But the strata then cannot be described as a decomposition of the overall result.

The crowding table raises a related question: all three displayed W2 points, 5.9, 3.9, and 5.7, exceed the overall 3.794. An eligible-only denominator could explain this.

I would obtain the actual numerator, denominator, support and weighting definitions before using these tables for H11 or making claims about how much of the total effect comes from stationary scenes.

## 10.4 There is a baseline mismatch in B2's comparison of correction to oracle

B2:107 says the other two models' ordinary corrections reach only 2.1% and 11.8% of their hindsight space. Those percentages match

\[
0.916/44.172,\qquad 8.846/75.106,
\]

i.e. gains **relative to C** divided by the raw native oracle.

The headline DenseTNT comparison at B2:12 instead uses calibration **plus** C(F0), relative to native.

For a consistent total-gain comparison, the corresponding Wayformer and AutoBot percentages would be approximately

\[
\frac{2.088+0.916}{44.172}=6.8\%,
\qquad
\frac{6.536+8.846}{75.106}=20.5\%.
\]

Neither changes the qualitative reversal. But the denominator table needs to distinguish the two comparisons.

For the paired DenseTNT calculation, the particularly clean endpoint is

\[
\begin{aligned}
G_{\rm direct,total}-H
&=[J_0-J_{\rm direct}]
-[J_0-\min_a J_a]\\
&=\min_a J_a-J_{\rm direct}.
\end{aligned}
\]

Compute this directly per scene before averaging seeds and resampling. That automatically handles the common native baseline. There is no need to approximate its uncertainty by subtracting marginal interval endpoints.

## 10.5 The additive gain matrices may contain more information than the current synthesis uses

B4:52–57 reports high ordinary row-plus-column additive \(R^2\) values and very high medians even for held-out cells, although one seed has a much lower and unstable held-out mean.

This suggests a specific additional diagnostic:

> Does a row-plus-column approximation identify a high-value action, or does its residual interaction term dominate precisely at the oracle maximum?

Fit the additive representation to the gain matrix and evaluate the realised regret of choosing the additive maximiser. For an honest held-cell diagnostic, construct the additive estimates without using the held-out cells whose gains are evaluated.

High \(R^2\) with low maximiser regret would indicate that the oracle mainly combines separable outgoing and incoming effects. High \(R^2\) with substantial maximiser regret would indicate that the rare interaction terms matter disproportionately at the maximum.

A hindsight additive fit is not a deployable selector. The additional value is understanding how the oracle is generated. This can be done from E, and could be combined with the row/column transfer analysis rather than becoming a separate project.

## 10.6 A few ledger readings I would narrow

- **B8:123:** the observation \(H_c/H=1.004\) does not establish that the correctable bias and hindsight opportunity are “almost orthogonal.” Similar means can conceal substantial scene-level changes in both directions.
- **B8:127:** the strong loss under a 90-degree rotation suggests anisotropic alignment. It does not alone establish that almost all native-mode differences lie on one axis.
- **B8:205:** the training versus development comparison weakens a particular distribution-shift explanation of the high-speed bias. It does not exclude distribution shift in general. The filtering exception documented in B8:245 is itself an important population difference.
- **B8:272:** the ratio 0.39 from the mode–median separation and prediction bias is a descriptive comparison, not a causal estimate that skewness explains 39% of the bias.
- **B8:145 versus B8:386:** the former gives explicit AutoBot development multi-object headroom ratios of 1.109, 1.162 and 1.202. The later summary's approximately 1.13–1.25 deserves reconciliation before citation; the scale of the substantive conclusion is similar.
- **B7:23–26:** I agree with the correction of the “95% from 3%” interpretation. A large share of a small signed net value coming from the best realised outcomes does not establish that the policy's expected benefit is concentrated in such a subgroup.

## 10.7 Missing materials that would materially affect my assessment

In descending order:

1. **A field-level inventory of the private per-scene records for all five WOMD implementations.** This determines which of the most informative analyses are feasible without new reads.
2. **The signed MTR and NDPNet pages, the governing WOMD addendum, and the final nuPlan amendments.** Especially the exact match of fitted priors, score/gate rules, numerical qualifications, permitted exports and the reason S2 is descriptive.
3. **The final scene and action identity manifests and the stratified aggregation code.** These are essential to the cross-model and H11 analyses.
4. **The detailed DenseTNT K6 report, native performance profiles, validation curves, training population and candidate-generation checks.** These could change how much weight I would give the strongest reversal.
5. **The actual outcomes of the first-policy, matched-order, uniform-action, alternative-score-view, native-mode-oracle and numerical controls.** Several are specified but not reported numerically in this packet.
6. **The underlying related-work and novelty-search reports, and the closest primary papers.** These would change my assessment of novelty and priorities for external comparators.

The reported literature search supports a carefully qualified claim such as:

> To our knowledge, this is the first audit of input-agent selection in trajectory prediction to compare hindsight and decision-time interventions with a one-forward output correction constructed from the same source of residual-prior information.

I would not claim independent verification of that priority from this packet. B8:420–431 itself documents incomplete full-text coverage and unresolved nearby references. The literature claim should concern this specific combination and application, not the general principle of comparing input interventions with output corrections.

The earlier boards and writing memo would be less likely to change my scientific assessment, except where they contain an active registration obligation or a result missing from the supplied summaries.

---

# Recommended final paper structure

For eight main-text pages, I would resist making every completed analysis a coequal finding. I would organise the paper around three empirical figures or tables and one separate registered projection table.

### 1. What the oracle measures

A prediction-space diagram and candidate-budget curve:

- Raw hindsight value.
- Matched-residual re-optimisation.
- Fixed-choice transfer.
- Decision-time selection on the same menus, where recoverable.

The question answered is why more hindsight choice does not automatically imply more usable choice.

### 2. What can be obtained without the swap menu

The registered W4, W2 and W1 table across all completed cells, with:

- Native error and intervention eligibility.
- Correct calibration and reference definitions.
- Query cost.
- Fixed-seed paired uncertainty.
- A compact correction-family sensitivity panel.

### 3. When does the menu help or constrain execution?

Use the locked-target experiment or, if new scoring is unavailable, the strongest attainable calibrated-menu bounds, relative to the correction results. Present DenseTNT as the central counterexample, with its positive-control and checkpoint qualifications.

Include the common-support and dynamic-regime results as a compact robustness panel. Move detailed gate algebra, multi-object extensions, noise curves and individual controls to the appendix, subject to the existing registration's placement requirements.

### 4. The distinct registered sign-of-deletion result

Retain the required separate projection–sign table, with its proper site statuses, switch split, mathematical guarantees and limitations. Do not ask it to prove the decision-time claim.

---

**My bottom line:** The project does not need all five architectures to agree on which policy wins. In fact, forcing such agreement into the central scientific hypothesis would make the paper weaker.

What would make this a convincing audit is showing, using the same evaluated menus wherever possible, that **the availability of good counterfactual predictions, the stability of the interventions that produce them, the ability to choose them without the future, and their incremental value over correcting the output are four empirically distinguishable properties**.

The current results make that proposition credible. The proposed raw-policy bridge, matched candidate-budget curves, and calibrated-menu comparison would make it much harder for a reviewer to dismiss it as a collection of heterogeneous model results.