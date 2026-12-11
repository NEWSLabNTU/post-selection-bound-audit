My recommendation is to **retain descriptive confirmation results as the default**, and pursue formal inference only through an explicitly approved amendment with a credible, narrowly defined statistical justification. The document establishes a serious vulnerability in the registered method, but does not establish that any replacement is valid.

I rely below on the supplied document and my own statistical knowledge. My comments about reviewers are judgment, not verified venue policy.

1. **What can the paper claim with formal inference closed?**

   It can report the performance of the frozen policies on the sealed confirmation set: the four observed gains, using the registered vehicle-day weights, together with action rates, baseline losses, and variation across relevant groups. Sealing and freezing provide valuable protection against direct tuning to confirmation outcomes.

   A defensible statement is: “On the registered confirmation set, the frozen policy reduced the vehicle-day-weighted mean loss by X mm, exceeding the prespecified practical margin Δ.” This describes the observed result. It does **not** establish that an expected gain exceeds zero or Δ.

   The crucial distinction is between the **realized confirmation-set average**, which can be calculated directly, and an **expected gain conditional on its composition**, which still requires a probability model or sampling mechanism. “No superpopulation claim” does not remove that requirement.

   Present the point estimates prominently. For uncertainty:

   - Retain the specified descriptive variance ratios and leave-one-cluster-out influence ranges, clearly named as such.
   - If registered bootstrap intervals are shown for transparency, call them *nominal intervals from the registered vehicle-day resampling procedure*, explicitly stating that their coverage under the relevant dependence is unsupported. Prefer placing them outside the headline results.
   - Do not interpret their exclusion of zero or Δ as statistical confirmation. Calling them “descriptive” does not make that interpretation valid.

   An influence range is a sensitivity summary, not a confidence interval. The existing sensitivity specification produces no intervals; adding descriptive intervals would itself need to be specified and disclosed.

2. **Should the authors try to open formal inference, and what could justify it?**

   A short, bounded feasibility effort is reasonable while outcomes remain unseen. I would not make successful reopening a prerequisite for completing the paper within six to seven weeks.

   First clarify the stochastic target: **what is random after conditioning on the registered vehicle–date composition?** Repeated recordings or windows? Vehicle and date effects? Policy training? These choices determine the appropriate procedure.

   The options I would consider are:

   | Option | Potential justification | Main cost or risk |
   |---|---|---|
   | Keep inference closed | Strong descriptive evaluation with transparent sensitivity analyses | Cannot support confidence statements about expected gains |
   | Two-way cluster-robust inference with a suitable small-sample correction or multiway wild bootstrap | Dependence is restricted to observations sharing a vehicle token or date; sufficient cluster information remains | Only 27 vehicle tokens, imbalance, leverage, and unverified identities can undermine calibration |
   | Crossed random-effects model with model-based or parametric-bootstrap inference | A defensible model for vehicle effects, date effects, and residual variation | Conclusions depend on covariance and distributional assumptions; Bayesian credible intervals likewise require explicit model and prior justification |
   | Pigeonhole/product-weight bootstrap | A resampling scheme justified for the chosen crossed-data estimand | Resampling row and column identities changes composition; sparse layouts and interaction terms complicate calibration |
   | Inference treating connected components as independent units | Arbitrary dependence is allowed within each component | Three components, including one singleton, provide essentially no credible basis for conventional cluster asymptotics |
   | Collect additional independent data or evaluate a separately frozen policy on a better-separated holdout | A clearer independence and evaluation argument | Probably the greatest time and data cost |

   **Three connected components do not automatically reduce the effective sample size to three under every model.** Under a restricted crossed-effects model, observations connected through a chain need not all be dependent. But if arbitrary dependence within a connected component must be allowed, the three-component limitation is decisive.

   Unverified vehicle identity is a substantive issue, not merely a bootstrap implementation detail. Tokens might merge different vehicles or split the same vehicle, and they might proxy other shared acquisition conditions. Verify their meaning if possible; otherwise state precisely what dependence the token grouping is assumed to capture.

   Credible validation would use the **actual confirmation incidence structure and weights**, without examining outcomes, and cover plausible covariance mechanisms, cluster imbalance, influential clusters, heavy tails, sparse actions, heterogeneous gains, and dependence not captured by the two labels. It should also address dependence between policy fitting and evaluation caused by shared clusters.

   Evaluate simultaneous coverage and the actual decision rules at zero and Δ, along with bias, interval width, and Monte Carlo uncertainty. Freeze both the validation scenarios and acceptance criteria before judging candidates. A method should not pass merely because it performs well under its own fitted model.

   The 46/50 exploratory result is promising enough to investigate, but far too imprecise and narrow to validate the candidate. The 0.512 failure rate invalidates a general robustness argument for the registered procedure; it does not quantify the real-data error rate.

3. **Does missing the pre-training deadline matter substantively?**

   **Yes for governance; not necessarily to the same degree for statistical validity.**

   Starting predictor training does not, by itself, make a subsequently specified inference method invalid. Fixing the method before any relevant model outcomes are inspected substantially limits outcome-driven method selection. However, it does not erase the missed rule, and “before unsealing” is not equivalent to meeting the original deadline.

   Under the facts given, inference remains closed unless the later approval mechanism explicitly authorizes an amendment that supersedes the earlier restriction. The authors should not resolve that conflict merely by choosing the more permissive wording.

   Disclose the chronology plainly: the 1 November rule, training beginning on 8 November, the absence of a qualifying route at that time, what information was available when the replacement was developed, its freeze and validation dates, and who approved the amendment. Describe any replacement as a **prospectively specified amendment before outcome inspection**, not as the originally registered analysis.

   A transparent amendment can support credible work. It cannot retroactively satisfy the original deadline.

4. **How might robotics and machine-learning reviewers view the alternatives?**

   My expectation is that reactions will depend more on the paper’s claims and transparency than on whether it contains formal intervals.

   **Closed, descriptive analysis:** defensible if the paper makes a substantial empirical or methodological contribution and confines conclusions to observed performance. Reviewers may still question whether small gains are stable, especially across seeds, cities, and acquisition conditions. Unsupported bootstrap intervals presented with confident language are likely to weaken this route.

   **Opened through an amendment:** potentially stronger if the method has an appropriate theoretical basis, convincing validation, explicit assumptions, and independent approval. It also creates more material for methodological scrutiny. “Validated in simulation” will be unpersuasive if the simulation scenarios closely match the candidate’s assumptions or omit split overlap.

   There is no single robotics, ML, or IEEE reviewer position I can reliably predict. I would expect a candid descriptive paper to fare better than one whose central claim rests on overstated uncertainty guarantees. Conversely, a well-supported amendment need not be disqualifying merely because training had started.

5. **What should be prespecified now?**

   Before the first development-result look, freeze:

   - **The estimands and analysis units:** gain signs, nested averaging, vehicle-day weights, gate definitions, abstention handling, missingness rules, and whether each contrast averages over all windows or only a stated subset.
   - **Random-comparator evaluation:** use exact averages over eligible alternatives where feasible; otherwise specify Monte Carlo sampling and how its error is handled.
   - **Models and seeds:** policy fitting, tuning, seed aggregation or selection, and what conclusions each model supports. Four intervals per model do not automatically protect a larger family spanning architectures or selected seeds.
   - **Δ:** the exact development baseline and aggregation used to calculate it, including how multiple models or seeds affect the definition.
   - **Diagnostics and sensitivity analyses:** statistics, resampling procedures, stratification, repetitions, weighting, influence summaries, and reporting rules. Preserve the rule that failing to detect dependence does not authorize formal inference.
   - **Any proposed amendment:** its conditional target, assumptions, candidate-selection process, validation scenarios, acceptance criteria, approval authority, and fallback if validation fails.

   Before unsealing, freeze the fitted policies and final analysis code; document data exclusions and access history; specify the complete reporting family and the exact language allowed for descriptive versus inferential conclusions.

   If simultaneous intervals validly cover all four parameters, comparing those same intervals with both zero and a fixed Δ does not by itself require another multiplicity adjustment. Additional models, selected analyses, or separate testing procedures may.

6. **What else should the authors hear?**

   The **development/training overlap with confirmation clusters may be as consequential as the confirmation covariance estimator**. Freezing a learned policy prevents further adaptation; it does not make that policy independent of evaluation observations sharing latent vehicle or date effects. Outcome-blind method selection does not resolve this statistical dependence.

   Shared tokens or dates alone do not prove leakage. Audit actual overlap, nearby trajectory segments, and acquisition conditions. Distinguish performance on the registered composition—including previously represented clusters—from performance on new vehicles or dates.

   Also separate uncertainty from confirmation sampling, random-comparator simulation, and training seeds. An analysis conditional on one frozen predictor and policy does not establish stability across retraining.

   Finally, these results concern improvements in an offline prediction metric. They do not directly establish improved driving safety or closed-loop performance.

   The strongest immediate investment is a precise estimand, verified cluster metadata, an overlap audit, and transparent descriptive results. A more elaborate bootstrap cannot substitute for those foundations.
