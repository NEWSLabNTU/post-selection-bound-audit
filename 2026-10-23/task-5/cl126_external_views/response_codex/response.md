My strongest recommendation is to center the study on **whether a policy using only decision-time information can improve a frozen predictor by changing which agents occupy its limited input slots**. Exhaustive enumeration is valuable because it makes that question unusually measurable. Avoiding enumeration could become a second contribution, but I would not make it the main objective yet.

I take the study and literature descriptions as supplied, including their verification caveats. Additional literature connections below come from my own knowledge and have not been checked against external sources.

**1. Most valuable research questions**

I see three, in descending order of importance:

- **Is nearest-agent truncation leaving recoverable prediction performance on the table?** The compelling result would be a selector that improves held-out performance with a frozen predictor and a fixed input budget, including its selection overhead. Oracle headroom alone establishes sensitivity and opportunity; a successful selector establishes practical usefulness.
- **What produces the improvement: removing a harmful retained agent, admitting useful excluded information, or their interaction?** Your deletion/fill decomposition can distinguish these explanations. A swap improvement driven entirely by deletion supports a different conclusion from one requiring a specific incoming agent.
- **How much of the oracle opportunity is predictable from observable history?** Large headroom with poor prospective selection would itself be informative: favorable counterfactuals exist, but their identities may be hard to infer before observing the future.

A crucial distinction is that your oracle uses the realized future to choose its action. It is a **hindsight oracle**, not a performance target that a decision-time policy can necessarily attain. If \(X\) denotes available information, then generally

\[
\mathbb E\!\left[\max\{0,\max_a D(a)\}\right]
\;\geq\;
\mathbb E\!\left[\max\{0,\max_a\mathbb E[D(a)\mid X]\}\right].
\]

The gap can reflect future uncertainty as well as selector weakness. I would make that distinction explicit throughout the paper.

**2. Weakest points and likely reviewer objections**

**The practical effect could be small or concentrated.** A large relative improvement in selected windows can coexist with negligible average benefit. Report absolute ADE changes, the prevalence of eligible windows, harmful-action frequency and severity, abstention rate, and the distribution of gains. Distinguish performance conditional on truncation from performance across the intended deployment population.

**The intervention may mix agent identity with slot effects.** Deleting and compacting shifts subsequent agents, and inserting at the tail changes the incoming agent’s position. These operations need not be equivalent to masking or replacing in place. Even if the architecture is intended to treat agents symmetrically, check the actual implementation. A small intervention audit should compare:

- masking without shifting;
- deletion with compaction;
- replacement in place;
- your append-at-tail swap.

If these disagree materially, the claim must concern the implemented preprocessing pipeline rather than agent identity alone.

**Top-1 ADE can reward mode switching.** A swap can improve the metric by changing which existing mode has the highest probability, without improving the set of predicted trajectories. That is still relevant to Top-1 deployment, but it needs diagnosis. Your secondary metrics help; also record mode-switch frequency and probability margins.

**The effective training sample is much smaller than the number of labeled swaps.** Millions of counterfactual labels share a relatively small number of vehicle-days and futures. Split and tune selectors by vehicle-day, not action or window. Also check overlap between predictor-training data, selector-development data, and confirmation data, along with route/location repetition where relevant.

**Three predictor seeds do not automatically establish architecture-wide reliability.** Vehicle-day bootstrapping captures uncertainty across sampled days, conditional on the fitted models. It does not by itself capture retraining variability. Show seed-specific results and define how seeds enter the estimand.

**The comparison could look artificially constrained.** “One target-model forward pass” is a useful constraint, but selectors may still scan many excluded agents or run expensive networks. Report end-to-end latency and memory, including input construction and selector cost.

Finally, trajectory error is not a safety outcome. Without downstream planning evaluation, keep claims about prediction quality and input selection.

**3. Interpreting the exploratory numbers**

They are strong evidence for **a promising structural hypothesis**, not yet evidence that the current study’s swap tables will have the same structure.

The main message is that row and column effects explain much of the table variation, and exploiting that structure appears substantially better than uniformly searching the same number of cells. The roughly two-thirds exact-hit rate alongside high reported gain ratios suggests that many misses may be near-optimal.

However:

- **High \(R^2\) does not protect the maximum.** A small interaction residual can determine the winning cell, particularly when the strongest additive candidates are nearly tied.
- **Full-table OLS is descriptive and uses every answer.** Its success is not a compute-saving result. The row-plus-column experiment is the more relevant algorithmic evidence.
- **Gain ratios need careful handling.** If the best gain is zero, near zero, or negative, ratios can be undefined, unstable, or misleading. Report absolute regret relative to the best action including abstention:
  \[
  R_w=H_w-D_w(\hat a_w),\qquad D_w(\text{abstain})=0.
  \]
- **The old and new intervention definitions differ materially.** Re-sorting after replacement and appending after deletion need not preserve the same structure.
- **The scene exclusions require explanation.** Why do 100 scenes become 96 and 90? Low-dimensional tables can also make additive fits look excellent almost automatically.

Before relying on the finding, I would check held-out-cell prediction, regret distributions and their tails, variation across model seeds, and whether fit failures coincide with mode switches or particular traffic configurations.

I would also ensure the query accounting is fair: if the reconstructed best cell was not among the queried cells, evaluating it exactly costs another query. And 200 anchor draws per scene characterize algorithmic randomness; they do not create 200 independent scenes.

There is a useful theoretical bridge here. If an approximate table has a **uniform** error bound \(\|\widehat D-D\|_\infty\leq\epsilon\), maximizing it gives regret at most \(2\epsilon\). Your \(R^2\) results do not establish that bound, but this explains why maximum-error control and decision regret are more relevant than average fit alone.

**4. Is avoiding exhaustive enumeration worthwhile?**

**For the present single-swap study, I would retain exhaustive enumeration as the reference.** Your estimated development cost sounds manageable relative to model training and the value of having definitive labels. Measure actual end-to-end costs first, especially for confirmation and all seeds.

There are two worthwhile efficiency directions, answering different questions.

First, **approximate action search**. Use a row-plus-column design, fit an additive approximation, query promising candidates and interaction diagnostics, and return the best evaluated action, including abstention. Compare regret versus query budget against random search and simple structured alternatives. Exhaustive tables make this evaluation unusually clean.

Without assumptions on the residual structure, however, no method can certify the exact maximum while leaving arbitrary cells unseen: an unseen cell could contain the optimum. Avoid importing noisy-bandit guarantees into this deterministic setting without explaining the additional assumptions.

Second, **estimate aggregate quantities without exactly solving every window**. For example, if the target is mean oracle headroom, predict headroom for all windows and exhaustively label a probability sample of windows or vehicle-days. A design-based difference estimator can correct the predicted mean using sampled exact residuals:

\[
\widehat{\bar H}
=
\frac{1}{N}\sum_w \widetilde H_w
+
\frac{1}{n}\sum_{w\in S}(H_w-\widetilde H_w)
\]

under simple random sampling of windows, with appropriate weighting and variance treatment for other designs.

The important point is that the correction sample needs **exact window-level maxima**. Unbiased estimates of individual swap gains do not become an unbiased estimate of their maximum merely by maximizing them.

Also, evaluating a fixed deployed selector’s average gain only requires the native input and its selected intervention. Exhaustive enumeration is needed for oracle characterization, not for the policy-effect estimate itself.

**5. Positioning relative to the NeurIPS 2026 work**

Based on the supplied description, it substantially overlaps with **single-agent removal auditing**, but not with the central replacement question.

I would position the distinction this way:

> Removal audits ask which retained agents a predictor relies on. This study asks whether its limited input capacity can be allocated better by replacing retained agents with excluded ones, and whether that improvement can be selected prospectively.

Your strongest distinctions are:

- the beyond-truncation candidate pool;
- replacement and fill-specific effects;
- exhaustive single-swap headroom;
- decision-time selection with abstention;
- confirmation of realized policy gains.

The parts most at risk of redundancy are standalone removal rankings, weak attention/removal agreement, and generic claims that agent importance differs across predictors. Use those as context or controls rather than headline novelty.

Different datasets, horizons, and Top-1 versus minADE are useful differences, but weak novelty arguments on their own. Your decomposition also creates a decisive test: **if deletion alone captures essentially all the swap benefit, the replacement contribution becomes narrower**.

Because the paper body is unavailable and some reported numbers are unverified, keep comparisons explicitly limited to the inspected public artifacts.

**6. Missing literature, methods, or experiments**

From my own knowledge, these connections seem especially useful:

- **Contextual decision-making and learning to rank.** The selector’s objective is choosing an action with low regret, not accurately predicting every action value. Compare gain regression with ranking or decision-focused objectives. Where exhaustive labels are available, this is a full-information contextual learning problem; standard bandit feedback is not the closest description.
- **Selective prediction and policies with abstention.** Evaluate the gain/harm tradeoff as the action threshold changes, with thresholds fixed using development data. A positive predicted gain is not automatically a reliable reason to act.
- **Functional ANOVA and interaction decompositions.** The row/column model is a two-factor additive decomposition. Inspect its interaction residual directly, especially near the optimum. Low-rank matrix methods are another possible extension, though low rank alone does not guarantee recovery of extreme entries.
- **Value of information in stochastic optimization.** This gives useful language for the gap between a future-informed oracle and the best policy using current information.
- **Post-selection and distribution shift.** Choosing an input subset specifically to optimize a frozen model can exploit its idiosyncrasies. Cross-seed and cross-model transfer test whether the learned preference reflects broadly useful context or model-specific behavior.

The experiments I would prioritize are:

1. **Deletion-only selection**, to determine whether admitting an excluded agent adds practical value.
2. **Structured relevance baselines**, using predicted closest approach, relative motion, and map-based conflict relevance.
3. **A larger-capacity or improved native-selection predictor**, if feasible, to test whether the effect survives a stronger input pipeline.
4. **Transfer across predictor seeds and architectures.**
5. **Mode-switch and slot-order diagnostics.**

Influence-function results would have a minor role in my framing: training-data influence and discrete input interventions are different problems, so fragility in the former is only indirect motivation for checking approximations in the latter.

**7. What else the authors should hear**

Do not force this into an efficient-search paper simply because someone suggested saving compute. Your current advantage is the ability to connect **exact counterfactual opportunity, its mechanism, and actual prospective performance**.

Before seeing new labels, specify the primary policy comparison, target population, seed aggregation, abstention tuning, and treatment of windows without eligible incoming agents. For a uniform random-swap baseline, exhaustive tables let you compute its conditional expected gain exactly, avoiding unnecessary randomness from drawing one swap per window.

I would also separate two meanings of “causal”: these interventions identify the effect of changing the model’s input representation on its output and loss. They do not establish the real-world causal influence of one road user on another.

A credible negative result is available here. Substantial hindsight headroom with little reproducible prospective gain would show that favorable input edits are much easier to discover after observing the future than to select beforehand. A strong positive result would show that a cheap, observable rule systematically recovers useful context omitted by nearest-agent truncation. Either finding is more substantive than demonstrating that exhaustive search occasionally finds a better forecast.
