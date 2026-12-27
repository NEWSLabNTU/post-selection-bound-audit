# Independent scientific assessment

## Overall assessment

I think there is a potentially strong paper here, but the most valuable contribution is **an audit of what an oracle experiment establishes**, rather than a finding that agent selection is generally ineffective.

The study has several unusually good ingredients: exhaustive intervention ledgers, predictions from multiple independently trained instances, paired comparisons, a genuine decision-time policy, a development/held-out separation on one dataset, and the ability to investigate the geometry of the intervention responses. These make a considerably stronger investigation possible than simply showing a gap between oracle and learned performance.

My principal concern is that three scientifically different quantities are still being used to tell a single story:

1. How much a prediction can be improved by searching a particular output menu with knowledge of the future.
2. How much of that improvement a decision-time algorithm can obtain.
3. How much extra value comes from the ability to change the input roster, beyond what can be obtained by improving the prediction directly.

The study has substantial evidence about the first and third quantities, for specified interventions and policies. It has not yet measured the second consistently across predictors. And it has not yet isolated the source of the third.

**My immediate recommendation is to protect the remaining first reads for the calibrated-menu measurement in G, then prioritize an intervention-level analysis of what S actually selects and a serious challenge from a stronger selection policy.** I would give these higher priority than further correlations between hindsight winners.

I have assessed the supplied materials, not independently inspected the underlying ledgers or implementations. My confidence below distinguishes confidence in the scientific assessment from confidence in how an unperformed experiment will turn out.

---

# 1. Strongest defensible paper

**Confidence: High on the interpretation of the existing measurements; moderate on the eventual cross-predictor conclusions.**

## 1.1 The claim I would lead with

> **Large hindsight gains from selecting input agents are not, by themselves, compelling evidence for investing in agent selection rather than output correction. Across the WOMD predictors evaluated so far, an exhaustive decision-time replacement strategy has only a limited additional advantage over a specified single-forward output correction, despite substantial hindsight replacement opportunity.**

There is already a fairly strong quantitative basis for this claim.

Here are the measurements I would put together first, using the **registered all-window population**, rather than the new percentage conversions. All entries are improvements in mm of three-second Top-1 ADE, with positive values favorable.

| WOMD predictor | Raw swap oracle \(H\) | N6 over calibration, W4 | S over calibration, W1 | S over N6, W2 [paired 95% band] | 1% native ADE reference |
|---|---:|---:|---:|---:|---:|
| NDPNet | 36.440 | 0.094 | 0.597 | 0.503 [0.092, 0.909] | 2.465 |
| Wayformer | 44.172 | 0.588 | 2.033 | 1.445 [0.828, 2.086] | 2.702 |
| AutoBot | 75.106 | 15.406 | 16.615 | 1.209 [−0.574, 3.071] | 3.789 |
| DenseTNT* | 36.660 | 12.100 | 8.361 | −3.739 [−5.182, −2.301] | 5.028 |

*DenseTNT's recorded-outcome comparisons remain conditional on resolving the provenance issue described below.*

Three observations matter.

- The upper endpoint of the W2 band is below the corresponding registered 1% reference in every measured WOMD cell. This remains true without DenseTNT.
- The findings are not simply null results. In Wayformer and NDPNet, the search policy has a resolved positive advantage over N6. In AutoBot the comparison is unresolved at this resolution.
- S is an expensive comparator. It has access to the candidate responses, requiring up to \(nL\) additional predictor forwards, whereas N6 does not.

This is more persuasive than a comparison against a weak learned selector that has simply failed to train.

There are important limits. The four bands are marginal, not simultaneous; they describe the measured systems, not retraining variability or a population of architectures. The 1% reference is a useful registered resolution, not an independently established threshold for operational importance. And W4 remains the registered primary endpoint, W2 the key secondary endpoint, regardless of which scientific finding leads the paper.

The AutoBot nuPlan held-out result is especially important because it challenges the cleanest version of the story. Its W2 point estimate of 3.794 mm exceeds the 3.185 mm development-based reference. Material G reports that both bands include that reference. The full two-band result required by F should be recovered and presented. This is evidence against assuming the WOMD magnitude pattern will transport automatically, not an inconvenient exception to put in the appendix.

## 1.2 The central measurement problem: a common origin is not a common action space

I would resolve this before interpreting the percentages in A.

Use the following notation, with all trajectories expressed in consistent units:

- \(P\): the native Top-1 prediction.
- \(C\): the fitted calibration prediction.
- \(V_a\): the native Top-1 prediction after actual replacement \(a\).
- \(d_a=V_a-P\): its output displacement.
- \(d_0=0\): abstention.
- \(J(Z)\): the ADE of trajectory \(Z\).

For any baseline trajectory \(Z\), define

\[
g_a^Z=J(Z)-J(Z+d_a),\qquad
H_Z=\max_{a\in R\cup\{0\}}g_a^Z.
\]

The registered raw oracle is \(H_P\).

But the actual S strategy, according to E and F, delivers

\[
S=C+d_\pi,
\]

where \(\pi\) is the selected replacement or abstention. Consequently,

\[
W1=\mathbb E[g_\pi^C]\leq\mathbb E[H_C].
\]

It is **not** generally true that

\[
\mathbb E[J(P)-J(S)]\leq\mathbb E[H_P].
\]

Changing both quantities to native-relative gains does not fix this. S includes calibration, and its delivered trajectory need not belong to the native replacement menu.

Likewise, a direct correction need not belong to either replacement menu.

There are therefore three different measurements worth reporting:

| Measurement | Scientific meaning | Genuine fraction of an oracle bound? |
|---|---|---|
| \(\mathbb E[g_\pi^P]/\mathbb E[H_P]\) | Value of the replacement actually selected, applied on the raw menu | Yes |
| \(W1/\mathbb E[H_C]\) | Realized performance of the actual calibrated S strategy relative to its available menu | Yes |
| \(\mathbb E[J(P)-J(D)]/\mathbb E[H_P]\), for a direct correction \(D\) | Size of a direct improvement relative to a reference opportunity scale | No |

The third measurement is scientifically useful. In particular, a direct correction genuinely outperforming the raw replacement oracle would be an interesting finding. But it is a comparison between intervention classes, not a realization fraction.

**The 2–29% result in A is therefore not yet the central oracle-realization result that the paper needs.** It is a useful scale comparison for the cells where the required native-relative totals are available.

Material G is correct on this issue. I would reverse the present order of priority between the native-origin percentage table and the same-action-space analysis.

## 1.3 Other claims the evidence presently supports

### A. Raw hindsight opportunity is substantial

On the models' own replacement-eligible WOMD populations, the measured means are approximately 66–88.5 mm. On the common 3,247-window population, the range reaches approximately 90.5 mm.

This is a good empirical finding. The intervention under audit has real room to change the measured error.

### B. Hindsight value can be reproduced surprisingly well with substituted residuals

For Wayformer and AutoBot, the reported native-menu donor ratios are about 0.73 and 0.79. The result demonstrates that reoptimizing the same menu against a different, appropriately matched and rescaled error field can produce much of the original oracle value.

That is stronger than merely observing an oracle–policy gap. It is evidence that the menu and the act of optimizing against a realized error field contribute substantially to the magnitude of the oracle measurement.

It does **not** establish that 73–79% of the true opportunity is unrelated to the scene, or that this proportion is unavailable at decision time. I discuss the decisive distinction in Section 4.

### C. Direct correction is an essential baseline

The registered and descriptive correction arms are already competitive enough that comparing S only against native output, calibration, or random replacement would give a substantially incomplete picture.

This finding survives the NDPNet result, although the older statement in B that W4 is resolved positive in every cell no longer does.

### D. The maximum is often well approximated by a small output-space subset

For three WOMD predictors, the reported eight-representative ratios of 0.982–0.988 are striking. So are the two-action ratios of 0.663–0.703.

These are potentially important findings about the response geometry of trajectory predictors. They currently apply to the enlarged action menu in C, which contains deletions as well as replacements. They should be reproduced on the registered replacement-only menu before becoming central evidence about single-swap selection.

### E. The identity of a hindsight-optimal swap is much less stable than the attainable improvement

The cross-seed results establish an interesting distinction:

- Direct copying retains approximately 11–41% of the destination opportunity.
- Matching the source winner's output path retains approximately 60–63%.
- Optimizing a shared physical action across seeds retains approximately 73–82% of the individually optimized values.

This is evidence that the same objective value can coexist with quite different physical maximizers. It is not yet evidence that the underlying physical opportunities are identifiable at decision time.

## 1.4 Where the evidence chain is thinnest

In descending order of importance:

### 1. The decision-time selector is not yet a convincing approximation to what a good selector could do

This is, in my view, the largest **scientific** vulnerability.

S uses a ridge-predicted residual to set a pseudo-target and searches for a candidate trajectory close to it. That is a sensible policy, but it is one rather specific way to exploit candidate responses.

An excellent new direct correction would strengthen the practical comparison. A strong new selector could overturn the entire conclusion about the gap between oracle and usable selection opportunity.

For a paper questioning the value of constructing selectors, it is particularly important to give selection a serious chance to succeed.

### 2. The literal oracle-realization ratio is missing

This is the largest **measurement** vulnerability. It can be addressed prospectively by measuring \(H_C\), and retrospectively to some extent by raw action replay and deterministic bounds.

### 3. The architecture account is fragile

The 93% variance statement deserves a substantial stress test.

Using just the rounded eligible-window W2 values by seed in A, I obtain, under the ordinary between-group sum-of-squares divided by total sum-of-squares calculation, approximately:

- **94%** with four predictors;
- **37%** after removing DenseTNT.

These are illustrative recalculations, not a reproduction of the original variance statistic. But they show how strongly the conclusion can depend on a single unusual predictor.

DenseTNT also has the largest native error, an unresolved ledger inconsistency, and different training and representation considerations. AutoBot has a different object budget. Three seeds are not enough to establish that architecture, rather than training quality, budget, or fitting procedure, determines the result.

I would not make architecture-level explanation a main contribution without additional evidence.

### 4. The cross-dataset evidence is currently one held-out predictor

The nuPlan result is valuable but insufficient to establish how the conclusions transport. Moreover, it is a recording-held-out evaluation, not a held-out-vehicle, held-out-date, or held-out-city evaluation.

### 5. Some attractive mechanism statements are partly mathematical consequences of the construction

The nonnegativity of oracle gain, growth under menu enlargement, recovery from a sufficiently good geometric covering, and some projection inequalities are mechanical. The paper needs to show what is surprising *after accounting for those facts*.

---

# 2. What would add the most weight

**Confidence: High on the first three priorities; moderate on the ordering of the remaining experiments.**

My overall priority order would be:

1. Protect the remaining first reads and resolve measurement integrity.
2. Measure actual selection realization on a matched action space.
3. Challenge the conclusion with a stronger selector and a stronger operational correction.
4. Determine whether the gain comes from choosing the right physical object or from obtaining a useful output displacement.
5. Develop and prospectively test the response-geometry explanation.
6. Establish where the result holds, particularly in interaction-rich situations.

Below, costs are approximate incremental research effort and computation, assuming access to the existing approved records. They are not estimates of the administrative time needed for approval.

## 2(a). Re-analysis of stored records, without new label access

“Without new label access” here includes use of permitted stored errors. Such analyses are still outcome-informed and should not be treated as prospective evidence merely because the labels are not reopened.

| Priority | Analysis | What it would establish / decisive outcome | Rough cost |
|---|---|---|---|
| A0 | Resolve DenseTNT provenance; audit NDPNet's 609 nonfinite thresholds | Establish whether the affected comparisons came from the intended prediction ledger and valid gates. Failure implicating the original scored ledger is a stop for dependent conclusions. | 1–4 researcher-days initially; no new forwards unless reconciliation fails |
| A1 | Replay the actual S-selected replacement on the raw ledger | Directly measures signed raw oracle realization. If very low despite large \(H_P\), the central gap becomes much more concrete. If high, the current account needs revision. | Hours to 1–2 days, depending on action-key availability |
| A2 | Decompose selection into gate, outgoing agent, incoming agent and order effects | Tests whether S benefits from selecting a particular outsider rather than merely changing the input or removing an incumbent. | 1–3 days; a few ledger passes |
| A3 | Recompute representative curves on replacement-only menus, with exact random-subset and blind-action controls | Establishes whether the reported geometric concentration is exceptional rather than ordinary maximum behavior. | 1–3 days; CPU/I/O, no predictor forwards |
| A4 | Compute calibrated-menu realization bounds and positive/negative gain accounting for existing cells | May establish strong limits on actual S realization without reconstructing the full calibrated oracle. | Less than a day where the signed increments survive |
| A5 | Operational direct-comparator selection, **if** the required inner-fold utility records exist | Establishes the advantage over one correction a practitioner could select before evaluation. | 1–2 days if records are sufficient; otherwise requires new fitting |
| A6 | Common-support, interaction-stratified and influence analyses | Determines whether small aggregate advantages hide important subpopulations or a small number of influential windows. | 2–5 days |
| A7 | Cross-architecture action transfer with common physical interventions | Tests whether the same agents have repeatable hindsight value across predictors. | 2–5 days, mainly identity reconciliation |

### A particularly valuable result already latent in the summaries

There is a useful within-predictor comparison in Material C that I have not seen emphasized in A.

AutoBot has 4,972 replaceable windows, of which 3,247 are on the four-model common support. Thus, there are 1,725 additional windows.

Using the reported conditional means, the additional windows have approximately:

\[
H_{\rm additional}
=
\frac{4972(88.489)-3247(90.482)}{1725}
\approx84.74\ \mathrm{mm},
\]

and

\[
W2_{\rm additional}
=
\frac{4972(1.424)-3247(2.324)}{1725}
\approx-0.27\ \mathrm{mm}.
\]

Compare:

| AutoBot WOMD population | Raw oracle | S over N6 |
|---|---:|---:|
| Common 3,247 windows | 90.48 mm | +2.32 mm |
| Additional 1,725 windows | 84.74 mm | −0.27 mm |

These are approximate descriptive values inferred from the supplied means. They need direct reproduction and paired resampling.

This is scientifically attractive because **the same predictor exhibits similar oracle magnitude but different realized incremental value in two populations**. It avoids some of the cross-architecture confounding. I would investigate the explanation through \(L\), motion, roster boundaries, conflict severity, action rate and response geometry. I would not infer the explanation from the split alone.

### A2: The missing object-selection analysis

For each replacement-eligible window, arrange the raw replacement gains as a matrix

\[
G_{ij}=J(P)-J(V_{ij}),
\]

where \(i\) is the outgoing agent and \(j\) the incoming agent.

For the action actually selected by S, compare:

1. \(G_{i_\pi j_\pi}\): the selected pair.
2. \(\operatorname{mean}_j G_{i_\pi j}\): same outgoing agent, uniform outsider.
3. \(\operatorname{mean}_i G_{i j_\pi}\): same incoming agent, uniform outgoing agent.
4. \(\operatorname{mean}_{ij}G_{ij}\): uniform legal replacement.

Keep S's actual gate fixed, use signed gains, and report all-window contributions as well as selected-window conditional results.

The first-minus-second contrast is particularly important: **does choosing this outsider improve on simply replacing the same incumbent with an arbitrary available outsider?**

Also use the registered order control from E:

\[
J(P)-J(V_{ij})
=
[J(P)-J(O_i)]+[J(O_i)-J(V_{ij})].
\]

Do this for the actual S selector and the hindsight selector separately.

If most of the improvement can be reproduced without knowing which outsider to introduce, the paper becomes much more interesting. It would be auditing the physical interpretation of the oracle experiment, not just the difficulty of predicting its winner.

## 2(b). Quantities to capture at the remaining first reads

This is the most time-sensitive part of my recommendation.

**Do not silently change a pinned reader or expand a frozen held-out protocol.** Verify the approved outputs against a synthetic run now. Where a required measurement is absent, seek a separately reviewed, versioned supplement before access if permitted. Otherwise preserve the pinned experiment and explicitly accept the missing measurement.

Material G is a proposal and review, not proof that those quantities will actually be retained.

### B1. Exact calibrated-menu oracle, including windows where S abstains

**Priority: Essential.**

During the authorized scoring operation, compute

\[
X_a=J(C)-J(C+d_a),\qquad
M=\max_{a\in R}X_a,\qquad
H_C=\max(0,M).
\]

Retain, within the permitted protection scheme:

- \(J(P), J(C)\) and calibration gain \(B\);
- actual calibration displacement magnitude \(\rho\);
- raw and calibrated oracle values;
- signed \(M\), not only its positive part;
- actual S gate and selected physical action;
- raw and calibrated gains of that action;
- the best pre-gate S proposal and its realized gain, if available;
- exact uniform-action mean on the same calibrated menu.

If the storage budget allows, retain the calibrated scalar gain for every legal replacement. Otherwise calculate the predeclared summaries in memory while scoring. There is no need to export true trajectories or frame-level true residuals.

The additional predictor cost is zero once the action ledger exists. The principal cost is another distance calculation over the menu, plus implementation and validation.

**Decisive outcomes:**

- \(H_C\) remains large while \(W1/H_C\) is small: strong evidence of a realization gap for the actual strategy.
- \(H_C\) collapses relative to \(H_P\): much of the raw opportunity was competing with calibration.
- \(W1/H_C\) is high: the claimed difficulty of realizing the available opportunity needs substantial revision.

These are three different scientific results, each worth knowing.

### B2. Preserve the quantities that diagnose the realization gap

Material G's proposed decomposition is excellent. Let \(A\) indicate that S fires. Then

\[
\begin{aligned}
\mathbb E[H_C]-W1
={}&\underbrace{\mathbb E[(1-A)H_C]}_{\text{opportunity on abstained windows}}\\
&+\underbrace{\mathbb E[A(-M)_+]}_{\text{all replacements harmful when S fires}}\\
&+\underbrace{\mathbb E[A(M-X_\pi)]}_{\text{ranking regret when S fires}}.
\end{aligned}
\]

Empty menus have the specified zero contributions without inventing an \(M\).

I would also retain the gain \(Z\) of the best S proposal **before applying its gate**. This permits a complementary decomposition:

\[
\mathbb E[H_C]-\mathbb E[AZ]
=
\mathbb E[H_C-Z_+]
+\mathbb E[(1-A)Z_+]
+\mathbb E[A(-Z)_+].
\]

The terms separately measure:

- failure to propose a good enough candidate, even with perfect acceptance;
- profitable proposals rejected by the gate;
- harmful proposals accepted by the gate.

This second decomposition is particularly helpful for deciding what kind of selector to build next.

**Cost:** Negligible additional computation after B1, if the pre-gate proposal is preserved.

### B3. Preserve directional placebo measurements while they are possible

The directional error information required to rescore synthetic futures cannot generally be recovered from scalar per-action ADE values later.

At minimum, where authorized, calculate:

1. The native donor reoptimization.
2. The calibrated-menu donor reoptimization, preserving the recipient's calibrated error magnitude as in G.
3. The actual signed gain on the recipient's true future of the action chosen using the donor future.
4. Sign-reversed and rotated residual controls.
5. The corresponding representative-action and largest-response results under these nulls.

The third measurement is particularly valuable and distinct from the first. One asks whether a different error field provides a similar *maximum*. The other asks whether it identifies a *useful action for the true error field*.

**Cost:** Approximately one menu rescoring per residual transformation or donor draw, not one additional predictor inference. Twenty donors nevertheless represent appreciable scoring work at the present ledger sizes.

### B4. Preserve the necessary records for better policy comparisons

For the permitted arms, retain:

- exact fired/abstained flags and reasons;
- numerical gate scores and thresholds, including valid infinite gate settings;
- action identities before and after gating;
- outer and inner fold identifiers;
- inner validation utilities by arm and hyperparameter;
- per-window gains of predeclared comparator arms;
- the actual feature-view definitions and fitted-object identifiers.

These are precisely the types of records whose absence now limits the Wayformer and other retrospective analyses.

If a composition or a new information-matched comparator is scientifically approved before a remaining read, calculate its actual losses during that read. Do not assume the independently scored component losses will suffice.

**Cost:** Low to moderate additional storage and scoring. No extra backbone forwards if the required prediction ledgers already exist.

### B5. Retain the evidence necessary for broader interpretation

Where permitted, preserve:

- corresponding Top-1 FDE outcomes;
- whole-path minADE@6 outcomes under a defined intervention;
- mode-switch and matched-path displacement summaries;
- label-independent interaction strata;
- per-window inference-query counts;
- day, recording and other permitted cluster information for nuPlan.

For nuPlan, retain the actual held-out native error on the correct hierarchy. Do not reconstruct it from the development-based \(\Delta\).

For all the held-out experiments, keep the registered endpoint hierarchy and the prescribed reporting and access boundaries. A new ratio or new composition is a supplementary estimand requiring its own authority, not something automatically covered by F.

## 2(c). Work requiring new training or additional authorized label access

| Priority | Experiment | Decisive outcome | Rough cost |
|---|---|---|---|
| C1 | Train stronger action-value or ranking selectors on full-information action ledgers | A substantially better selector that consistently beats strong corrections would overturn the negative practical account. Failure across serious alternatives would materially reinforce it. | Roughly 1–3 researcher-weeks; no new backbone inference where existing ledger products suffice |
| C2 | Matched-information, matched-prior factorial experiment | Separates useful candidate information from the value of executing a menu-constrained correction. | 1–2 weeks of implementation and nested fits; new authorized scoring if required targets are absent |
| C3 | S on top of a strong direct correction, with both frozen and refitted selection | Tests genuine incremental value after correction rather than substitution between two alternatives. | Several days to two weeks; scoring needs joint losses |
| C4 | Complete registered perturbation, order and retest controls | Determines whether generic search over perturbation responses can reproduce much of the observed hindsight value and whether physical winners are stable. | High GPU cost; E specifies about 12.29 million reading-subset forwards per seed for its K31 models, plus about 17.98 million for the additional curves |
| C5 | Matched-cap and matched-training-population predictor experiments | Tests whether heterogeneity is associated with architecture, roster cap, or predictor quality. | Multiple new predictor training and evaluation runs |
| C6 | New interaction-enriched, independently evaluated population | Tests whether the conclusions survive in scenarios where omitted interacting agents should matter most. | Highest cost; new data preparation, evaluation and potentially training |

I would do C1–C3 before adding a sixth architecture.

An especially important distinction is that some new policy training may be possible using permitted stored outcomes. That is not an additional predictor training run or necessarily a new evaluation-label read. It is nevertheless a new supervised experiment and requires an appropriate evaluation design.

---

# 3. Assessment of the five planned analyses

**Confidence: High for (i)–(iii) and (v); moderately high for the likely scientific value of (iv).**

## 3(i). One common main table

**Verdict: Necessary, but the proposed common basis is insufficient.**

Replaceable windows, native origin and identical ADE units solve real comparability problems. They do not resolve the action-space problem.

I would use three linked panels.

### Panel A: Registered practical comparison

On the original registered population:

- native error;
- calibration gain;
- W4, W2, W1;
- operational reference;
- the appropriate registered bands.

### Panel B: Opportunity and realization

On the identical eligible population for each paired comparison:

| Quantity | Meaning |
|---|---|
| \(H_P\) | Native replacement opportunity |
| \(\mathbb E[g_\pi^P]\) | Raw value of the actually selected action |
| \(\mathbb E[g_\pi^P]/\mathbb E[H_P]\) | Raw action realization |
| \(H_C\) | Calibrated-menu opportunity |
| \(W1/\mathbb E[H_C]\) | Actual strategy realization |
| \(W4\), strongest operational direct gain | Alternative achievable improvements |
| S minus operational direct correction | Practical comparison |

### Panel C: Computational requirements and coverage

Include roster cap, eligible share, candidate count, additional forwards, action rate and, preferably, actual latency.

For WOMD, give both own-model and common-window results. For nuPlan, preserve the recording/day hierarchy and the two nominal dependence treatments required by F. Do not collapse the datasets into a pooled percentage.

One further issue: the all-window-to-eligible conversion is exact for the zero-extended incremental quantities under the WOMD weighting described in D. It is not generally exact for calibration gains. Nor does a simple global eligibility fraction necessarily recover a conditional day-equal nuPlan mean when eligibility varies by day.

### Existing cells need not remain completely uninformative about \(H_C\)

Material G provides a useful deterministic result. With

\[
X=J(C)-J(S),\quad
\rho=\|C-P\|_{\rm ADE},
\]

we have

\[
H_C\ge X_+,
\qquad
|H_C-(H_P-B)|\le \rho.
\]

There is an additional directly usable geometric upper bound:

\[
H_C\leq \min\left\{J(C),\max_a\|d_a\|_{\rm ADE}\right\}.
\]

Thus, wherever the aligned records exist, use the strongest available **per-window** bounds before averaging. This can be tighter than taking maxima and minima of population means.

Even without \(\rho\),

\[
\frac{W1}{\mathbb E[H_C]}
\le
\frac{W1}{\mathbb E[X_+]},
\qquad W1>0.
\]

Material G already reports corresponding upper bounds of 47.48% for AutoBot WOMD and 28.62% for Wayformer WOMD, and 29.81% for AutoBot nuPlan under its stated assumptions.

These are potentially valuable internal findings, subject to verification and the applicable reporting approvals. They are genuine limits on the calibrated realization fraction, not estimates of its exact value.

**What would change the paper:** A consistent pattern of large \(H_C\) and low signed realization across the remaining predictors would support a much stronger central conclusion than the current native-origin ratios.

## 3(ii). One direct correction selected out of fold among ten

**Verdict: Good operational comparator, provided the selection is genuinely nested.**

There is an important leakage trap here.

Suppose there is a table of ordinary out-of-fold gains for ten arms. To choose a correction for outer fold \(a\), one might select the best arm using the out-of-fold gains of the other four folds.

That is not automatically valid. The predictors, residual regressions, calibration tables and gates producing those other folds' gains may themselves have been fitted using fold \(a\).

The proper design is:

1. Hold out outer fold \(a\).
2. Within the remaining data, construct inner-held-out predictions and losses for each correction.
3. Select arm family, hyperparameters and gates without any dependence on fold \(a\).
4. Use the selected arm's fit excluding \(a\).
5. Evaluate once on \(a\).

If the necessary inner-fold utilities were retained, this may be possible without new fitting. If not, merely having the ten outer-fold gain vectors is insufficient.

For nuPlan, the selector must come from permitted development-side work, be frozen before the held-out application, and respect F's restrictions on additional experiments. One cannot retrospectively select among ten methods on the held-out recordings.

### Keep the existing fixed-family comparison as well

The two questions differ:

- Can S beat every member of a specified direct-correction family?
- Can S beat a direct correction selected by a feasible training procedure?

The first is already partly answered.

For example, the actual simultaneous maximum-statistic band in C for Wayformer S minus CG is approximately **[0.300, 1.666] mm**. This supports a positive advantage over that arm, even with the family-wise correction used in that analysis.

The last row of C, which bootstraps the minimum of the ten differences, is a different construction from those simultaneous bands. A should not conflate the two. Near-ties also make the minimum a nonregular statistic.

Moreover, if \(\mathcal D\) contains N6, then

\[
G(S)-\max_{D\in\mathcal D}G(D)
\le G(S)-G(N6).
\]

So an operational comparator is important for deployability, but a weak advantage over N6 already limits the possible advantage of this particular S over the best member of a family containing N6.

**What would change the paper:** If an honestly selected direct correction matches S within a justified practical margin on most cells, the baseline contribution becomes persuasive. If S consistently clears that margin, especially outside WOMD, the paper should instead emphasize when expensive selection is worthwhile.

## 3(iii). Share captured by the object S actually selects, on the raw menu

**Verdict: One of the highest-value planned analyses.**

Use the exact action identity of the outer-held-out S decision.

\[
R_{\rm raw}
=
\frac{\mathbb E[A\,g^P_{i_\pi j_\pi}]}
{\mathbb E[H_P]}.
\]

Important requirements:

- Retain negative realized gains.
- Assign zero to genuine abstentions.
- Do not condition the headline result on S firing.
- Do not discard windows with \(H_P=0\): a selected action can still be harmful on them.
- Use a ratio of means, not an average of unstable window-level ratios.
- Do not infer action identity from a nonzero stored increment.

The last requirement matters for Wayformer, given D.

I would distinguish the selected **pair** from the selected **incoming object**. If the authors intend the latter, an additional useful quantity is

\[
H_{\text{selected outsider}}
=
\max\left(0,\max_i g^P_{i j_\pi}\right).
\]

This asks whether the selected outsider could have been valuable if the outgoing slot had been chosen optimally. It still contains hindsight optimization and is not the actual policy's realized gain.

Report it alongside the signed exact-pair payoff and the matched outsider-randomization control in Section 2.

Also calculate

\[
\mathbb E[g_\pi^C-g_\pi^P].
\]

This measures how much the same selected displacement changes value because its baseline changes from native to calibrated.

**What would change the paper:** If raw replay is poor while calibrated replay is good, the strategy is functioning principally as a calibrated output-adjustment mechanism. If the raw selected actions themselves retain a large share and outperform matched random replacements, that is stronger evidence of meaningful physical agent selection.

There is one qualification: S was optimized for the calibrated objective. A poor raw replay does not establish that a selector trained specifically for the raw objective would perform poorly.

## 3(iv). Cross-architecture agreement and transfer of hindsight winners

**Verdict: Worth doing, but lower priority than (iii).**

The major confound is that common windows are not necessarily common action spaces.

AutoBot's 14-slot roster and the 31-slot rosters have different incumbents, outsiders and native predictions. Matching numerical slot indices is not enough.

For each architecture pair, construct a physical-action intersection \(I_w\) containing feasible common outgoing/incoming agent identities. Verify target, time, coordinates and action semantics.

I would report two analyses.

**First, unrestricted source winners:**

- fraction of source-winning actions actually available in the destination;
- fraction of source opportunity represented by those available winners;
- signed destination payoff when the physical swap is available.

Missing physical actions must not be silently coded as abstention.

**Second, reoptimization on the common physical menu:**

\[
T_{s\rightarrow t}^{I}
=
\frac{\mathbb E[g^t_{a_s^{*,I}}]}
{\mathbb E[H_t^I]},
\qquad
a_s^{*,I}=\arg\max_{a\in I_w\cup\{0\}}g^s_a.
\]

Also report the fraction of each model's native opportunity surviving restriction to \(I_w\).

Include:

- exact winner agreement;
- near-optimal-set agreement at prespecified mm tolerances;
- signed transfer and regret;
- matched random-action agreement;
- within-architecture seed transfer for comparison.

The exact argmax can be unstable when many actions are almost tied, so regret matters more than exact identity.

For displacement and final-path transfer, include a sensitivity allowing the destination no-op. C's current nearest-action comparison excludes it.

Finally, a source hindsight winner has benefited from the same logged future as the destination. Even high transfer is not decision-time evidence.

**What would change the paper:** High cross-architecture, above-chance physical transfer after menu matching would support a stronger claim that some agent identities have stable hindsight value. Low physical transfer together with high path transfer would instead favor an output-geometry explanation.

## 3(v). MTR positive control on its own ledger

**Verdict: Necessary, but design it as a sensitivity experiment, not merely a software test.**

I would use at least three synthetic conditions:

1. **Predictable correction signal:** an observable historical feature predicts the direction and magnitude of a synthetic residual.
2. **Predictable replacement signal:** a permitted decision-time feature predicts a useful response available in the actual MTR menu.
3. **Signal-breaking control:** preserve the distribution of synthetic error magnitudes and relevant strata, but break the predictable relationship.

The synthetic future must be internally consistent across actions. Do not independently plant arbitrary per-action ADE gains; such gains can violate the geometry of distances to a shared future.

Additional requirements:

- Independently calculate the attainable planted improvement.
- Exercise the actual release entry, adapters, folds, calibration, ridge fits, numeric gates and joint reporting.
- Include realistic weak signals around the effect sizes that matter to the paper, not just enormous signals.
- Quantify recovery as a function of planted strength.
- Verify that the synthetic relation survives calibration and is feasible on the actual menu.
- Include deliberate failure cases involving wrong action identities, units, frames, masks and gates.

The blank control need not have zero oracle headroom. Indeed, a positive hindsight maximum with no systematically usable signal would be a useful demonstration of the core phenomenon.

**What would change the paper:** Failure to recover a feasible, realistically sized planted selection signal would substantially weaken the inference from a small real-data policy gain. Successful recovery would remove an important objection, but would not prove that the actual selector is close to optimal.

---

# 4. Mechanism: why is the hindsight bound so concentrated?

**Confidence: High on the mathematics; moderate on the proposed predictive model's empirical success.**

This is where I see the greatest opportunity for a genuinely distinctive methodological contribution.

## 4.1 What is mechanical and what is empirical?

Let the trajectory norm be

\[
\|z\|_{\mathrm{ADE}}=\frac1T\sum_t\|z_t\|_2,
\]

and let \(e=P-y\) be the native error field.

The oracle is exactly

\[
H(e;\mathcal D)
=
\|e\|_{\mathrm{ADE}}
-\min_{d\in\mathcal D}\|e+d\|_{\mathrm{ADE}},
\]

where \(\mathcal D\) contains the zero displacement.

Several properties follow mechanically:

- \(H\ge0\).
- Enlarging the menu cannot decrease \(H\).
- \(H\le \min(\|e\|_{\mathrm{ADE}},\max_d\|d\|_{\mathrm{ADE}})\).
- Choosing with the realized future can have positive expected value even when every fixed nonzero action has nonpositive expected gain.
- Duplicating an action does not increase the maximum.
- Approximating the displacement menu with a good geometric covering limits the possible loss in oracle value.

The last property is especially relevant.

Let \(\mathcal D_k\) be the selected representative set and let

\[
r_k=\max_{d\in\mathcal D}\min_{v\in\mathcal D_k}
\|d-v\|_{\mathrm{ADE}}.
\]

The reverse triangle inequality gives

\[
0\le H-H_k\le r_k.
\]

This is deterministic. It needs no assumption about future predictability.

But the reported 98% recovery is **not** implied by the inequality alone.

From C's eligible-window, deletion-inclusive results:

| Predictor | Mean full oracle | Mean radius at \(k=8\) | Guaranteed minimum mean recovery from radius alone | Observed recovery |
|---|---:|---:|---:|---:|
| NDPNet | 65.75 | 11.82 | 82.0% | 98.8% |
| AutoBot | 88.69 | 16.93 | 80.9% | 98.8% |
| Wayformer | 79.78 | 16.55 | 79.2% | 98.2% |

The difference between roughly 80% guaranteed and 98% observed is empirical and worth investigating.

However, the result is about preservation of the **mean optimal value**, not evidence that every menu contains only eight distinct responses. Indeed, C reports median representative counts of 12, 25 and 17 to obtain a 5 mm covering radius on eligible windows.

Nor does it establish that eight predictor forwards suffice: finding farthest representatives currently requires observing the full set of responses.

## 4.2 The largest-displacement result needs a more discriminating control

Let

\[
f=\arg\max_a\|d_a\|_{\mathrm{ADE}},
\qquad G_f=J(P)-J(V_f).
\]

The current two-action oracle is

\[
H_2=(G_f)_+.
\]

Its expectation obeys

\[
\mathbb E[H_2]
=
\frac{\mathbb E|G_f|+\mathbb E G_f}{2}.
\]

This is important. A large, variable action that helps on some windows and hurts on others can produce an impressive \(H_2\) purely through retrospective avoidance of its losses.

There is a useful exact decomposition:

\[
\begin{aligned}
\mathbb E H
={}&\underbrace{(\mathbb E G_f)_+}_{\text{best constant take-or-stay choice}}\\
&+\underbrace{\left[\mathbb E(G_f)_+-(\mathbb E G_f)_+\right]}_{\text{value of perfect window-specific acceptance}}\\
&+\underbrace{\left[\mathbb E H-\mathbb E(G_f)_+\right]}_{\text{additional value of action search}}.
\end{aligned}
\]

All three terms are nonnegative.

I would report these quantities, the beneficial-action frequency, the conditional benefit and harm magnitudes, and the same measurements for several alternative ways of choosing one action.

The two-thirds ratio is not a universal consequence of maximization. Depending on the geometry and future, it can range from zero to one. The empirical question is what produces the observed value.

I would avoid interpreting it as literally proving that the oracle is a direction bit. The binary decision is whether to accept one particular displacement, not necessarily whether to move along its positive or negative direction. Overshoot and temporal mismatch also determine whether it helps.

## 4.3 The most useful control: an exact random-subset oracle curve

This is a cheap analysis I would add immediately.

For a window with \(n\) replacement actions, sort their positive-part gains:

\[
u_{(1)}\ge\cdots\ge u_{(n)}\ge0.
\]

If \(m\) actions are sampled uniformly without replacement and abstention is allowed, the expected hindsight maximum is exactly

\[
\mathbb E[H_{\mathrm{random},m}\mid w]
=
\sum_{i=1}^{n-m+1}
u_{(i)}
\frac{\binom{n-i}{m-1}}{\binom nm}.
\]

For \(k\) representatives including no-op, compare against \(m=k-1\).

This requires only stored scalar action gains. It does not require simulation, new predictor calls or new label access.

Compare:

- uniform random physical actions;
- largest-displacement actions;
- farthest-first representatives;
- history-selected actions;
- norm-matched random subsets;
- where available, candidate-count-matched perturbation controls.

The result distinguishes two very different explanations:

- If seven random replacements already recover approximately 98%, the result is mainly saturation of a highly redundant menu.
- If random subsets recover much less, while geometric representatives consistently recover approximately 98%, the structure of the response space is doing important work.

Repeat on the raw replacement-only menu, and prospectively on the calibrated menu.

## 4.4 Why the donor placebo does not identify an unavailable fraction

There is a simple counterexample.

Suppose every window has a one-dimensional error \(e=\pm r\), with equal probabilities, and two available displacements \(-a,+a\), where \(0<a\le r\).

The hindsight gain is always \(a\). Replacing the residual sign with another window's sign and reoptimizing also always gives \(a\).

The donor ratio is therefore 100%.

Now consider two settings:

- The sign of the error is perfectly predictable from permitted history.
- The sign is independent of everything available at decision time.

In the first setting, a policy can realize all the oracle opportunity. In the second, the best decision-time expected gain is zero.

The same donor ratio occurs in both.

This is why I would explicitly distinguish the following theoretical quantities for a given menu and information set \(\mathcal I\):

\[
\underbrace{\mathbb E[g_\pi]}_{\text{tested policy value}}
\ \le\
\underbrace{\mathbb E\!\left[\max_a
\mathbb E(g_a\mid\mathcal I)\right]}_{\text{best decision-time value}}
\ \le\
\underbrace{\mathbb E[\max_a g_a]}_{\text{hindsight value}}.
\]

The first gap is policy regret. The second is the value of knowing the future. The existing experiments do not uniquely separate them.

This distinction should form part of the scientific framework of the paper.

## 4.5 A predictive geometric theory is worth deriving

**Yes.** In fact, I would put this above some of the proposed winner-agreement analyses.

There is a promising connection to the support function of a convex hull.

For replacement action \(a\), define

\[
p_a=-\frac1T\sum_t
\left\langle\frac{e_t}{\|e_t\|},d_{a,t}\right\rangle.
\]

Using the same reasoning as the projection bound in E, with the specified zero-error convention,

\[
p_a-b_a\le g_a\le p_a,
\]

where

\[
b_a=
\frac1T\sum_t
\min\left(
\frac{\|d_{a,t}\|^2}{2\|e_t\|},
2\|d_{a,t}\|
\right).
\]

Include no-op in the maxima. Then

\[
\max_a(p_a-b_a)
\le H
\le \max_a p_a.
\]

The upper term is a support function of the displacement geometry in the direction of the negative error field.

The deterministic inequality is not a discovery about the data. Its value is that it suggests a predictive model.

### A simple closed-form null

Suppose, initially, that residual directions are coherent over time:

\[
e_t=r_tu,
\]

with \(u\) uniformly distributed on the two-dimensional unit circle and \(r_t>0\). Let

\[
z_a=-\frac1T\sum_t d_{a,t},
\qquad
K=\operatorname{conv}\{0,z_1,\ldots,z_n\}.
\]

The first-order oracle is then

\[
H_{\rm lin}(u)=\max_a u^\top z_a.
\]

By the mean-support-function formula in two dimensions,

\[
\boxed{
\mathbb E_u[H_{\rm lin}]
=
\frac{\operatorname{perimeter}(K)}{2\pi}.
}
\]

For a single nonzero response plus no-op, this becomes

\[
\mathbb E_u[H_{\rm lin,2}]
=
\frac{\|z_f\|}{\pi}.
\]

This gives a quite specific, label-free geometric prediction for the linearized oracle and for its recovery by subsets of the menu.

For example, the predicted recovery of \(k\) representatives under this model is the ratio of the corresponding mean convex-hull perimeters.

This is potentially a much more informative explanation than the number of candidate actions or the largest displacement alone.

### Account explicitly for error magnitude

The linear approximation can be poor when the response is large relative to the residual. The actual ADE is nonlinear, especially at early prediction times.

A more accurate extension is to specify a development-fitted temporal magnitude profile \(q_t\), with mean one, and evaluate

\[
\widehat H_{\rm iso}(\mathcal D,r)
=
\frac1{2\pi}\int_0^{2\pi}
\max_a
\left[
r-\frac1T
\sum_t\|r q_t u_\theta+d_{a,t}\|
\right]d\theta.
\]

This is a one-dimensional numerical integration over angle, using the full trajectory response of each action. A more realistic version could allow a fixed time-varying rotation template or a distribution of residual trajectory shapes estimated from training data.

It preserves the dependence between candidate responses; it does not incorrectly treat hundreds of actions as independent scalar draws.

### How I would validate the theory

I would predefine a sequence of models:

1. Candidate count alone.
2. Maximum displacement alone.
3. Response radius plus residual magnitude.
4. Convex-hull mean support.
5. Nonlinear directional integration.
6. A richer, training-estimated residual-shape model.

Evaluate their ability to predict:

- absolute mean \(H\);
- conditional \(H\) across difficulty and interaction strata;
- the two-action recovery ratio;
- the eight-action recovery ratio;
- the full recovery curve;
- cross-predictor differences in these quantities.

Use held-out scenarios and leave-one-predictor-out evaluation. Because WOMD predictors share the same futures, excluding an architecture alone is not sufficient if the fitted model has seen those scenarios' outcome information through another architecture. Block scenarios as well where fitting is involved.

Also distinguish two versions carefully:

- A **diagnostic** that conditions on actual stored error magnitude \(J(P)\).
- A genuinely **decision-time prediction** that estimates residual magnitude or its distribution from permitted inputs.

The former can be calculated without reopening labels but is not label-free in the predictive sense.

The upcoming MTR results provide a particularly good opportunity to test a frozen prediction of the geometric recovery curve.

**What would change the paper:** If a simple, independently specified geometry-and-error model predicts the oracle magnitude and the representative recovery curves across unseen predictors, the study moves beyond documenting an oracle gap. It offers an explanation of why such gaps arise.

That could be the paper's most novel contribution.

---

# 5. Baselines and the value of composition

**Confidence: High that stronger baselines and clearer information accounting are required; moderate on which particular alternative will perform best.**

## 5.1 The current comparison is not strictly same-information

The methods share a residual-feature family within each experiment, but they do not see the same decision-time observations.

N6 uses the initial prediction and fitted prior. S additionally observes all candidate replacement responses.

For the K31 models, E reports nearly three million replacement forwards per seed for WOMD. That is roughly 923 replacement queries per eligible window on average for the stated ledger.

This is an important distinction:

- The number of agents presented to the predictor at a time is fixed.
- The number of agents whose effects may be inspected across candidate queries is not fixed at that number.
- The computational and observational budgets of the two strategies are different.

This asymmetry makes a cheap correction matching S an interesting practical result. It prevents W2 from being interpreted as a pure comparison of two executors given identical information.

## 5.2 What I would require of the direct-correction family

A demanding reviewer will reasonably ask for:

1. **The exact continuous counterpart of S.**  
   Using S's own fitted residual prediction and scale, evaluate the direct path
   \[
   C-\lambda_S\widehat r_S.
   \]
   Compare it with S under the same accepted windows, then with its own independently fitted gate. S is effectively projecting a proposed correction onto the available candidate displacements. This comparison isolates the effect of that projection more directly than N6 does.

2. **A strong independently tuned continuous residual correction.**  
   Retain the CG and related controls, with an honest operational selection rule.

3. **A nonlinear correction.**  
   For example, a modest MLP, boosted-tree model, or regularized low-rank trajectory regressor using the same permitted inputs. The current correction variants are numerous but closely related through their reliance on the residual ridge.

4. **A correction trained for the actual evaluation loss.**  
   Squared-error residual regression targets conditional means, whereas expected Euclidean displacement loss favors conditional geometric medians. The difference could matter for multimodal residuals.

5. **Native mode reranking where applicable.**  
   It is important to test whether changing the selected native mode, without changing the input roster, already captures useful corrections. The large six-path hindsight opportunity noted in G makes this particularly relevant.

6. **An equal-query-budget correction.**  
   Permit a correction to use summaries or learned representations of the same candidate response set that S observes. This is a different baseline from the cheap single-forward correction and should be identified as such.

I would also require realistic displacement constraints and report whether direct corrections damage trajectory plausibility or other forecast properties.

## 5.3 What I would require of the selection policy

The existing first-policy methods and S are good starting points. They are not enough to support a broad claim about decision-time selection.

I would add at least two stronger alternatives.

### A. A history-based action-value selector

Fit expected gain directly as a function of:

- incumbent and outsider motion histories;
- relative positions and velocities;
- predicted conflict or interaction features;
- roster and rank information;
- the target's context and native output.

Use the full-information action ledger for training. Weight scenarios appropriately so windows with enormous menus do not dominate. Include a learned abstention decision.

This tests whether meaningful selection can be achieved with little candidate-query cost.

### B. A candidate-response-aware selector

Fit expected realized gain using the candidate displacement trajectory, mode-switch characteristics, changes in output spread or scores where valid, historical interaction features, and the native prediction.

The key distinction from S is that it learns the expected value of the candidate, rather than simply measuring the distance between that candidate and a single estimated pseudo-target.

A structured action-value regressor, pairwise/listwise ranker, or model estimating the expected ADE under a fitted conditional residual distribution would all be credible choices.

Require:

- honestly nested tuning;
- an independently evaluated gate;
- held-out action-ranking and realized-utility diagnostics;
- learning curves;
- planted-signal sensitivity;
- performance at several query budgets.

One particularly informative experiment is to restrict S and its competitors to 1, 4, 16, 64 and all permitted candidate queries, using a shortlist computed without unbudgeted response access. Plot realized gain and computational cost together.

The strongest negative conclusion would be one supported by multiple policies whose failure modes differ.

## 5.4 The information-by-execution factorial experiment

I strongly endorse Next-A and Next-B in E. They deserve higher priority than they appear to have in the current plan.

A useful design is:

| Prior information | Direct execution | Replacement execution |
|---|---|---|
| \(F_0\) only | \(D(F_0)\) | \(S(F_0)\) |
| \(F_0+X\), where \(X\) summarizes the real response menu | \(D(F_0+X)\) | \(S(F_0+X)\) |

Within a row, use identical held-out fitted residual predictions. Separately report effects of matched gates and of strategy-specific tuning.

The most informative contrasts are:

- **Information value:** does providing \(X\) improve a fixed direct executor?
- **Execution value:** given the same fitted prior, is choosing a real response preferable to applying a continuous correction?
- **Interaction:** does the real menu help mainly through improving estimation of the residual, or through supplying a useful restricted set of movements?

The proposed 120-dimensional mean/SD summary in E is a reasonable first experiment. A negative result would limit that summary, not all information in the menu. A more expressive set-based representation would be a useful second challenge.

I would also compare the real menu against a donor or generic response bank matched in count, magnitude and approximate geometry under the **same fitted prior**.

That would directly test whether the scene's actual replacement responses provide value beyond a generic library of correction directions.

## 5.5 Is composition required?

**For the narrow W2 question, no. For the broader claim that swapping adds little after output correction, yes.**

Let \(D=C+q\) be the strongest fitted direct correction.

The simplest joint strategy is

\[
D+S_{\rm frozen}=D+d_\pi,
\]

using the original S action decision.

Its incremental value over direct correction is

\[
G_{S\mid D}
=
\mathbb E[J(D)-J(D+d_\pi)].
\]

This is not W2.

A stronger joint strategy would fit a new selection policy against the remaining residual after applying \(D\). It might choose different actions and different intervention windows.

I would evaluate both:

1. **Frozen composition:** do the original choices remain useful after the direct correction?
2. **Refitted composition:** can selection exploit the residual opportunity left by a strong correction?

For the latter, the correct hindsight reference is

\[
H_D=\max_{a\in R\cup\{0\}}
[J(D)-J(D+d_a)].
\]

This experiment could be decisive. Two methods can have almost equal marginal gains while correcting different errors. In that case, the combination may be substantially better than either alone.

### Can composition be recovered from the stored records?

Generally **not exactly**, from the described scalar error records alone.

Knowing \(J(C)\), \(J(C+q)\) and \(J(C+d_\pi)\) does not determine \(J(C+q+d_\pi)\). ADE is a nonlinear function of the vector residuals.

Exact recovery requires the joint loss to have been scored already, or some independently authorized sufficient directional information. The missing calibration trajectories and fit tables identified in C and D make retrospective recovery particularly doubtful. Do not attempt to substitute the sum of the component gains.

There are nevertheless two useful existing-record analyses.

**First, a deployable fallback combination.** Use the direct correction when it fires and S on windows where that correction abstains. Its value is exactly measurable from the stored arm losses and genuine action flags, where available. No overlapping displacement needs to be evaluated.

**Second, bound the overlapping contribution.** If \(A_D\) indicates that the direct correction fires, the S increment over \(D\) is known exactly on \(A_D=0\). On overlapping interventions,

\[
|J(D)-J(D+d_\pi)|\leq\|d_\pi\|_{\rm ADE}.
\]

This gives a deterministic interval for the frozen composition wherever the flags and displacements are available and trustworthy.

The hindsight combination analysis \(p,q\) in G is also useful, but it measures retrospective choice between available strategies, not their vector composition. The fairly substantial \(p\) and \(q\) values reported there actually provide a good reason to investigate complementarity rather than assume redundancy.

---

# 6. Scope: are aggressive interactions missing?

**Confidence: High that this is a material external-validity concern; moderate that the existing benchmarks can resolve it without additional data.**

The senior reader's concern has two distinct components.

1. The datasets might contain relatively few difficult interactions.
2. The input rosters might already contain nearly all the agents involved in those interactions.

The second is especially important here. Even a highly interactive scene need not provide useful single-swap opportunity if all relevant actors are already among the selected 31 agents.

## 6.1 What can be done within the existing data

I would construct a small number of **history-only, physically motivated interaction measures**, independently of the observed oracle gains and S scores.

Possible measures include:

- predicted closest approach over the next three seconds under constant-velocity extrapolation;
- time to collision for closing actors, incorporating vehicle extents;
- short time headways;
- recent acceleration, braking and lateral motion;
- predicted path or lane conflicts at intersections or merges, where map inputs permit;
- proximity of vulnerable road users;
- approaching actors outside the current roster.

Use fixed, motivated thresholds or a development-defined severity score.

The important split is not just easy versus hard. It is:

| Situation | Why it matters |
|---|---|
| Little interaction | Negative-control population |
| Strong interaction, relevant agents already inside the roster | Tests whether residual gains concern already represented interactions |
| Strong interaction, at least one threatening agent outside the roster | The population most favorable to the selection hypothesis |
| Strong interaction, numerous feasible outside candidates | Tests whether ranking useful outsiders is the main bottleneck |

For each stratum, report:

- number of windows and independent scenes/days;
- population prevalence and eligibility;
- native error;
- \(H_P\), and \(H_C\) where available;
- donor and representative recovery;
- W4, W1 and W2;
- raw selected-pair gains;
- selection advantage over the matched random outsider;
- positive and negative contributions separately.

The critical examination is whether the **increment of selection over correction** increases when a threatening actor has been omitted. Merely finding a higher \(H\) or higher native error in severe scenes would not answer the question.

I would also compare the hindsight optimum restricted to threatening outsiders against a count-matched set of other outsiders. If the threatening agents are genuinely informative, the restricted set should have disproportionate value.

### Quantify dilution directly

For any history-defined severe subset \(I\),

\[
\mathbb E[\mathbf 1_I H_P]
\]

is an upper bound on its contribution to a raw-menu policy's population gain.

The calibrated analogue uses \(H_C\).

This is useful because it answers how much the overall mean could possibly conceal. A severe population can have very large conditional opportunity but contribute little to the benchmark average if it is rare.

Keep conditional means and population contributions separate. In nuPlan particularly, do not reconstruct contributions by multiplying conditionally reweighted means by raw window proportions.

### Guard against misleading subgroups

Do not define an interaction-rich subset by high oracle gain, observed forecast error, large S score or high N6 projection. Those analyses can be informative descriptions but are not independent tests of the behavioral explanation.

Actual future cut-ins, hard braking or evasive actions could be analyzed as separate retrospective strata if appropriately authorized future-event labels are available. They should not be confused with information that a decision-time strategy possesses.

Finally, report the precision of the high-interaction comparison. If there are very few independent high-risk episodes, an unresolved W2 there means insufficient evidence, not evidence of no benefit.

## 6.2 What would be needed beyond the existing data?

I would prioritize:

1. **An independently assembled, interaction-enriched test population**, selected using history or separately annotated conflict criteria.
2. **Non-ego targets**, in addition to the present ego/SDC focus.
3. **A roster-cap experiment** that makes omission of relevant agents more or less likely.
4. More independent geographic and temporal coverage.
5. If the research question expands to safety or behavior, scenarios involving forced merges, cut-ins, unprotected turns, close cyclist/pedestrian interactions and evasive responses.

A controlled simulation study could complement this by deliberately varying whether a relevant actor falls inside or outside the roster. It would answer a causal question about omission under the simulator, not automatically establish the effect in natural driving data.

For cap comparisons, I agree with Next-D in E: subsampling the K31 action menu does not reproduce the native prediction that would have resulted from a K14 predictor. The baseline roster and predictor training regime must be appropriately matched.

**What would change the paper:** A large, reproducible selection advantage concentrated in genuinely omitted-conflict interactions would be a major positive result. The aggregate oracle would still be an inadequate guide, but the study would identify where selection should actually be pursued.

---

# 7. Additional work I would do

**Confidence: High that the following would improve reviewer confidence; moderate that all belong in the main paper.**

## 7.1 Establish whether the intervention changes a forecast mode or changes a trajectory within a mode

This is an important missing mechanism.

In multimodal prediction, an apparently large Top-1 displacement can arise from:

- a change in which existing mode wins;
- an actual movement of a corresponding trajectory;
- appearance or disappearance of a mode;
- a change in a nearly tied native score.

These have different implications for agent selection.

For the trustworthy prediction ledgers, implement the path-correspondence analysis suggested in E's Next-C:

- match the six trajectories across native and replacement predictions using a minimum-cost assignment based on the 30-frame trajectory distance;
- preserve repeated native slots and ambiguous optimal assignments;
- distinguish winner switches from movement of the matched path;
- measure oracle value, largest-displacement value and actual selected-action gain in these categories.

If much of the reported opportunity arises from mode switching, native mode reranking becomes an especially compelling baseline. If substantial improvement remains within matched modes, the intervention is changing the predicted motion more fundamentally.

This analysis also helps explain why Top-1 improvement does not necessarily translate into multi-hypothesis improvement.

## 7.2 Investigate the distribution of gains and harms, not only the mean

I would require for S, N6 and the strongest correction:

\[
\mathbb E[G_+],\qquad
\mathbb E[(-G)_+],\qquad
\mathbb E[G],
\]

with corresponding rates and tail summaries.

Include:

- cumulative contribution curves;
- loss concentration among the most harmful interventions;
- leave-one-scene or leave-one-day sensitivity;
- sensitivity to a small fraction of highly influential observations;
- disagreement between seeds about intervention decisions.

The NDPNet action rates in D already illustrate why this matters. Its S firing rate on replaceable windows ranges from approximately 21.5% to 73.8% across seeds, despite similar positive W2 means.

Stable average utility is not necessarily stable decision behavior.

The nuPlan development concentration disclosed in F is another reason to do this. A policy whose benefit depends on a small number of rare large gains is scientifically different from one providing broadly reliable improvements.

## 7.3 Make the alternative metrics a substantive robustness test

Report paired results for the same policies and support on:

- Top-1 three-second FDE;
- whole-trajectory minADE@6;
- an appropriate multimodal or probabilistic score where the model's outputs genuinely support it.

For each output correction, specify what happens to the other five trajectories and their weights. Without that intervention definition, an alternative metric can inadvertently evaluate a different treatment.

Do not equate normalized native scores with calibrated probabilities where E explicitly says that the corresponding probability law is unavailable.

The already observed discrepancies in B are informative. They suggest the paper may concern improvement of a decision-relevant point forecast rather than improvement of the full predictive distribution. That is an important boundary worth establishing empirically.

## 7.4 Treat predictor quality as a competing explanation

For each predictor, I would provide a quality audit beyond the CV usability gate:

- native performance on exactly the target population and horizon under study;
- evidence of comparability with a credible implementation or reproduction;
- characteristic signed residual patterns;
- calibration and correction gains;
- response magnitude and mode-switch prevalence;
- sensitivity to checkpoint quality if saved checkpoints permit.

DenseTNT deserves particular scrutiny. A very successful linear correction could reveal systematic residual bias in that fitted predictor, which is itself scientifically interesting. But it is not sufficient evidence about the architecture as a class.

On the ledger inconsistency, I would trace the exact prediction artifacts consumed during scoring versus those used for the later trajectory analyses. Check model, seed, window, mode, physical action, coordinate transforms, time indices, storage precision and artifact hashes. The triangle-inequality violations are a compelling integrity diagnostic, not merely a discrepancy in Top-1 choice.

If the issue is confined to a subsequent trajectory stream, the original internally consistent scalar-outcome results may survive. If it implicates the original scored ledger, all dependent results require review. I would not make the main conclusion depend on that cell until the distinction is established.

Similarly, distinguish the NDPNet finite-value issue from legitimate \(+\infty\) and \(-\infty\) gate options before interpreting the counts as faults.

## 7.5 Strengthen statistical evidence for practical comparability

A band crossing zero does not demonstrate that two policies are comparable.

If the intended claim is that a cheap direct correction is practically competitive, define a scientifically justified disadvantage margin \(m\) before the relevant new evaluation. Then examine whether

\[
\operatorname{upper\ bound}\bigl(G(S)-G(D)\bigr)<m.
\]

If the intended claim is equivalence, both sides of a two-sided margin matter.

The existing 1% reference is a valuable registered comparison. It should not automatically be promoted to a practical equivalence margin without justification in the application.

For retrospective WOMD analyses:

- resample the same scenarios across arms and predictors;
- average the appropriate passing seeds within scenario;
- recompute ratios in each bootstrap draw;
- assess common-support model contrasts directly, rather than comparing separate interval endpoints;
- distinguish conditional-on-fitted-policy bands from training and tuning uncertainty.

For nuPlan, retain the full registered distinction between nominal descriptive bands and inferential confidence statements. F specifically closes formal population inference for those contrasts.

## 7.6 Connect the diagnostic to a real methodological decision

If the paper is intended to challenge a common practice in the literature, I would add one external demonstration.

Choose a published trajectory-prediction method or experimental setup that uses a ground-truth-informed input selection result as motivation. Reproduce its oracle comparison as faithfully as feasible, then add:

- the donor reoptimization;
- a direct output-correction baseline;
- a matched-menu decision-time realization measurement;
- a count-matched geometric control.

This would provide evidence that the proposed audit changes the interpretation of an actual research practice, not just an experimental construction particular to this project.

The stated literature review is useful motivation. One independently reproduced example would carry considerably more weight than a larger count of papers that did not report such controls.

---

# My recommendation for the final paper

I would organize the scientific contributions around three questions:

| Contribution | Required evidence | Present assessment |
|---|---|---|
| **What generates the magnitude of an oracle gain?** | Matched residual nulls, exact random-subset controls, response geometry and prospective prediction | Promising, with substantial room for a novel contribution |
| **How much of the opportunity can be realized?** | Raw action replay, calibrated-menu oracle, signed realization and gate/ranking regret | The most important remaining measurement gap |
| **Does input selection add value beyond output correction?** | Strong operational comparator, stronger selector, information-matched factorial and composition | Good evidence for the currently specified policies; insufficient for the broader policy-class claim |

If resources permit only three major additions, I would choose:

1. **Exact calibrated-menu realization and regret decomposition at the remaining first reads.**
2. **A strong candidate-aware selector against an honestly selected direct correction, including a joint correction-plus-selection experiment.**
3. **A predictive geometric account of oracle magnitude and subset recovery, tested prospectively on MTR and the remaining nuPlan cells where authorized.**

My highest-confidence judgment is that these three additions would increase the paper's scientific weight more than simply completing more descriptive tables across five architectures.

The most interesting eventual conclusion may not be that hindsight opportunity is illusory. It may be that **hindsight opportunity measures the interaction between a predictor's response geometry and an observed future, whereas the value of a selection method depends on the predictability of that interaction and on the alternatives available for correcting the output**. The present study is unusually well positioned to measure all three, provided they are kept experimentally distinct.