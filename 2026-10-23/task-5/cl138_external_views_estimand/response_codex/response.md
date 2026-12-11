My recommendation is **A as the primary empirical result, with B as a clearly qualified inferential target**. C would require a stronger sampling and dependence argument than the document supplies. Keeping the registered B primary is also defensible, provided its assumptions are explicit and formal inference remains conditional on them.

The statistical judgments below draw on my own knowledge; the study-specific facts come only from your document.

**1. Which target should be primary, and what would each support?**

A is the most secure answer to what this evaluation directly establishes. Its limitation is scientific scope: it describes performance on this particular benchmark collection.

- **A:** “The frozen policy improved vehicle-day-equal mean ADE by X mm across the 243 confirmation vehicle-days.” No sampling interval is needed for that fully observed quantity.
- **B:** “Under the stated residual-sampling and independence assumptions, the estimated expected improvement for this fixed confirmation composition and its shared effects is X mm.” This concerns hypothetical repetitions of scene collection within that conditioning context.
- **C:** “The estimated average improvement in [explicitly defined population] is X mm.” This requires both a credible connection between the observed data and that population and an appropriate dependence analysis.

The point estimate can be identical for all three. The distinction is what it estimates and what uncertainty means. I would not promote C merely because generalisation sounds more consequential.

**2. Is B coherent, and can its uncertainty be estimated?**

Yes, **B is coherent, but its hypothetical repetition needs a more concrete definition**. For example: hold the fitted predictor, policy, registered composition, and specified shared effects fixed; repeat the process generating the recorded scenes for each day. The day-level mean gain then varies across repetitions.

Writing \(Y_d=\mu_d+\varepsilon_d\), B is \(243^{-1}\sum_d\mu_d\). Its central requirements are:

- The recording/window-selection process has a well-defined conditional distribution, with \(E(\varepsilon_d\mid\text{conditioning information})=0\).
- Residual dependence across days is absent, negligible under a justified asymptotic argument, or explicitly handled.
- Tail behaviour and concentration are sufficient for the proposed interval approximation.
- The conditioning argument accommodates the frozen model and policy, including their fitting history where relevant.

**Additivity of vehicle and date effects is not required to define B.** Interactions can enter the conditional means or be included among the fixed effects. But conditioning on vehicle and date main effects does not automatically eliminate dependence from interactions, common scene conditions, collection practices, or other shared processes. Calling something “residual” does not establish independence.

Under independent residuals with finite variances, your variance statement is correct. For \(n=243\), the ordinary day-level sample variance satisfies
\[
E\!\left[\frac{s_Y^2}{n}\right]
=
\operatorname{Var}(\bar Y)
+
\frac{\sum_d(\mu_d-\bar\mu)^2}{n(n-1)}.
\]
Thus it includes a nonnegative contribution from heterogeneous day means. **Upward bias in a variance estimator does not, by itself, prove conservative confidence-interval coverage.** Coverage also requires a suitable distributional approximation; skewness, influential days, and residual correlation matter.

A day-level bootstrap resamples a distribution of heterogeneous days. It does not literally reproduce B’s experiment of repeating scenes within each fixed day. It can provide an asymptotically conservative approximation under additional regularity conditions, but that claim should be established for the specific interval construction. “Day bootstrap” alone is insufficient.

With one recording per day, you cannot nonparametrically identify each day’s residual variance from its single day-level observation. The windows provide some information, but treating them as replicates requires assumptions about temporal dependence, stationarity, and scene sampling. Nonoverlapping scored intervals do not establish independence, and 20 windows give limited support for estimating dependence.

Crucially, **the conservative day-level argument does not require separately estimating within-day variance**. It uses across-day dispersion as an upper-biased variance proxy under independence. If you want a sharper estimate of B’s actual sampling variance, additional structure or replication is needed.

**3. How will readers interpret each target?**

Readers will often interpret any held-out improvement—especially one accompanied by a confidence interval—as evidence of performance on future data. The scope therefore needs to appear beside the headline result.

- **A:** Use “observed improvement on the confirmation collection.” Avoid interpreting its sign as establishing positive population-average improvement.
- **B:** Use “conditional expected improvement for the fixed confirmation composition and shared effects,” followed by a plain-language explanation of repeated scene collection. State that the interval excludes uncertainty from drawing different vehicles or dates.
- **C:** Name the population and sampling assumptions. “Generalises to autonomous driving” is far broader than any population described here.

For every target, distinguish **held-out recordings** from **unseen vehicles or dates**. The split supports the former; the documented overlaps do not establish the latter.

**4. How should primary and generalising secondary claims be organised?**

Keep one clearly designated primary target. A secondary analysis may target a broader population, but its assumptions and uncertainty must be evaluated separately. A descriptive A result does not automatically validate B or C inference.

B already generalises in a limited sense to alternative scenes under its fixed conditioning context. If “beyond these 243 vehicle-days” means different vehicles, dates, or collection conditions, a C-type target is needed.

Fix in advance:

- The target population, weighting, and intended scope of generalisation.
- What is conditioned on, including fitted models and policies.
- The dependence model, treatment of uncertain vehicle tokens, and interval procedure.
- The four contrasts’ inferential status and multiplicity treatment.
- Simulation scenarios, acceptance criteria, sensitivity analyses, and rules for withholding inference.

A representative additional evaluation sample with a design supporting that broader target would provide stronger evidence than changing the uncertainty calculation on the current sample.

**5. Is changing or sharpening the target now a problem?**

It is not inherently a problem. An outcome-blind revision is substantially preferable to discovering an estimand mismatch after seeing results. Nevertheless, a change from B to A or C is a substantive amendment, not merely wording clarification.

Preserve the original registration and publish a dated amendment stating what changed, why, what information was available, and that no new-model outcomes were inspected. Disclose that the revision was informed by the incidence metadata and any simulations.

Given the protocol’s current closure, retain that status until its amendment process is completed. Ideally, specify simulation decision rules before inspecting simulation results; otherwise disclose that those rules were developed iteratively.

**6. Anything else?**

Four points deserve emphasis:

- **Metadata simulations assess performance under assumed mechanisms; they cannot verify residual independence.** Include departures from independence and influential-day scenarios, not only simulations satisfying B’s preferred assumptions.
- The three connected components are a warning about potential dependence, not proof that every valid model has only three independent observations. Under arbitrary dependence within components, however, component-based inference has very little independent replication. More informative inference requires stronger structure.
- Shared training/development tokens and dates do not automatically invalidate the evaluation. They do constrain novelty claims and may complicate the conditional-independence argument. Unverified tokens should be described as tokens, not established physical vehicle identities.
- Exact random-comparator averages remove Monte Carlo noise only. They neither remove scene-sampling uncertainty nor establish effects on real-world driving safety.

The key unresolved issue is **whether the proposed conditioning makes cross-day residual independence scientifically credible**. Coherence of B and a conservative-variance identity are useful, but neither answers that question.