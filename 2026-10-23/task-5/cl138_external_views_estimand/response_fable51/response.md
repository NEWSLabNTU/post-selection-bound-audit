# Independent opinion on the estimand for the sealed-split evaluation

Where I draw on outside knowledge rather than on your document I flag it with "(own knowledge)". The main outside reference I lean on is the design-based vs. sampling-based uncertainty framework of Abadie, Athey, Imbens & Wooldridge (Econometrica 2020) and the classical Neyman conservative-variance argument; nuPlan facts (four cities, fleet recordings) are also from memory.

## 1. Which target should be primary

**B, as currently registered, with A reported alongside it. Not C.**

Reasons:

- A, B and C share the same point estimate (the vehicle-day-equal mean). They differ only in what the interval is supposed to cover. So the choice is really about what uncertainty statement you can defend.
- A is defensible but empty as an inferential statement: once computed it is exact and carries no interval. It is what you can state with certainty, and it should be printed as such ("on these 243 vehicle-days the realized gain was X mm").
- C is the target readers instinctively want, but the data cannot support it. The "vehicle" dimension has at most 27 distinct levels, of which the identity is unverified (file-name tokens); the date dimension has 86 levels; and the incidence graph has essentially two large components. Any crossed-dependence inference (two-way cluster bootstrap, crossed random effects) would be driven by effective sample sizes in the low tens on the vehicle axis and would hinge on token = physical vehicle, which you cannot verify. (Own knowledge: multiway cluster-robust variances with ~27 clusters on one dimension are notoriously unstable and often anti-conservative.) Further, the development split shares all its vehicle tokens and a third of its dates with confirmation, so confirmation is not a fresh draw from any superpopulation relative to the policy-fitting data. A C-type interval would therefore be both numerically fragile and conceptually contaminated.
- B is the only target for which the registered procedure (day-level bootstrap) has a provable property: conservativeness under cross-day independence of residuals, without needing to estimate any within-day quantity.

What each would allow the paper to state:

- A: "On the 243 confirmation vehicle-days, the policy reduced ego ADE by X mm." Nothing more.
- B: "Holding fixed which vehicles drove on which dates in which cities, and whatever systematic effects those carry, the expected gain of the frozen policy is X mm, with a conservative 95% interval [a, b] reflecting variability in which scenes those vehicle-days happened to record." Explicitly not a statement about other vehicles, dates or cities.
- C: "For a new vehicle-day drawn from the nuPlan fleet, the expected gain is X mm ± ...". Not supportable here.

## 2. Is B coherent, and what does it need

Yes, B is coherent, and it is close to a standard construction (own knowledge: it is the "units fixed, outcomes noisy" conditional target; the conservativeness argument is the same one Neyman used for the variance of a difference in means and that Abadie et al. formalize as design-based uncertainty).

**What is random:** for each vehicle-day *i*, the observed day-mean gain is Ȳ_i = μ_i + e_i, where μ_i is the day's expected gain (a fixed constant that absorbs vehicle effect, date effect, city effect, *and any vehicle×date interaction*, since the unit is the vehicle-day) and e_i is the deviation due to which traffic situations happened to be recorded in that day's ≤20 windows. The target is (1/n)Σμ_i.

You should write down what "the scenes that could have been recorded" means—e.g., same vehicle, date, city and route, with traffic realization random—because otherwise E[e_i]=0 is merely definitional and reviewers will notice. It is a hypothetical replication, and the paper should say so plainly.

**Assumptions needed:**

1. E[e_i] = 0 (definitional once μ_i is defined as the expectation).
2. e_i uncorrelated across days. This is the one that matters. Two vehicles in the same city on the same date may have driven the same congested corridor in the same hour, inducing positively correlated residuals. The conservativeness margin (the spread of the μ_i) will absorb modest positive correlation, but you cannot verify this. Nothing about vehicle×date *interactions* is needed—they are in μ_i.
3. Finite residual variance and a Lindeberg-type condition so no single day dominates. This is where "rare large gains" bites: a deleted agent can produce a wildly wrong prediction and a huge negative window gain; with ≤20 windows per day, day means remain heavy-tailed. With n = 243, a percentile bootstrap can under-cover badly in that case.

**Matching inference procedure:** the day-level cluster-robust variance (t-interval with n−1 df) or the day-level nonparametric bootstrap, both interpreted as conservative for B. Given the tail risk, I would pre-specify a studentized (bootstrap-t) or BCa interval rather than percentile, plus a pre-registered robustness line (median of day gains with sign-test interval, or a 5% trimmed mean) and a plot of the day-level gain distribution with the top-5 influential days identified.

**Can the within-day variation be estimated?** Not reliably, and—this is the important point—B does not require it. Windows 15 s apart share road segment, following vehicle and weather, so window-level variance within a recording understates Var(e_i); days with 2 windows and days with 20 are heteroskedastic; and you cannot separate the spread of the μ_i from Var(e_i) without repeated recordings of the same vehicle-day. That is exactly why you should accept the conservative day-level interval rather than try to sharpen it. You *can* report, descriptively, the ratio of the observed day-level variance to the naive within-day variance/m_i as an indicator of between-day heterogeneity plus within-day dependence; that is informative for readers, not an inferential quantity.

## 3. How results will be read, and wording

Readers and reviewers will, by default, read any confidence interval on a "confirmation split" as a claim about nuPlan-like driving in general. Under B that reading is wrong, and the text must block it in the abstract, the results table caption, and the limitations section—not only in the methods.

Suggested wording pattern:

> "On the sealed confirmation split (243 vehicle-days), the learned deletion policy reduced ego Top-1 ADE by X mm (vehicle-day-equal mean; realized value). The 95% interval [a, b] is a day-level interval that is conservative for the expected gain *conditional on the vehicles, dates and cities represented in this split*; it reflects variability in which scenes those vehicle-days recorded and does not quantify variation across vehicles, dates or cities. We make no claim about other fleets or deployments."

Avoid: "significant", "the policy improves prediction", "generalizes". Use: "reduced on this split", "conditional expected gain", "conservative interval for the registered target".

Under A you would attach no interval at all, and reviewers will object that there is no uncertainty statement; that is why B is the better primary. Under C you would have to defend ~27 unverified vehicle clusters; expect that to be the first reviewer question.

## 4. Organising primary and secondary roles for a generalising statement

Keep B primary. For a secondary statement that reaches beyond the 243 days, fix the following before outcomes are seen:

- **The superpopulation named explicitly**: vehicle-days from the nuPlan fleet in its four cities during the recording period. Nothing broader is credible.
- **The exact C-type procedure**: e.g., two-way cluster bootstrap over (token, date), or a crossed random-effects model with city as a fixed factor; which clustering variables, how the size-1 component and the two large components are handled, and the interval method.
- **Its status**: exploratory/secondary, reported with a variance-inflation factor relative to the B interval, never used to overturn the primary conclusion.
- **A decision rule for the planned metadata simulation**: a grid of plausible vehicle- and date-ICC values, the width ratio of C-style to day-level intervals at each, and a written rule such as "if the ratio is below k across the grid, report the day-level interval with a note; otherwise report both and label the C interval as the generalising one." The simulation uses no outcomes, so it can be run before opening; the rule, however, must be fixed before the simulation is run, otherwise you are choosing the method after seeing its consequences.
- **A pre-specified heterogeneity descriptive** that does more for credible generalisation than any C interval: gains by city, by connected component, and by whether the date is shared with the development split (57 of 86 are not). Consistency of sign and magnitude across these strata is the real evidence that the result is not an artifact of particular vehicles or dates. Register it as descriptive, with no test.

## 5. Changing the written target now

Not a problem for validity. The hazard of post-hoc estimand changes is outcome dependence; you have seen no confirmation outcomes, and A/B/C share the same point estimate, so the change can only affect the interpretation of the interval, not the number. Sharpening B's wording (defining what replication means, stating the independence assumption, specifying the interval type and the robustness line) is improvement, not drift.

Disclose it as a dated, versioned addendum that reproduces the previous wording verbatim, gives the reason, and states that no confirmation-split outcome had been computed. Keep the original visible. One addendum is fine; repeated amendments would start to look like instability, so make this one complete.

## 6. Other points

- The overlap of vehicle tokens and dates between development and confirmation is a limitation regardless of target. Under B it does not invalidate the estimate, but the paper should say that the conditional target includes whatever vehicle- or date-specific regularities the policy may have learned on shared units. The date-shared vs. not-shared descriptive split above addresses this.
- Vehicle-day-equal weighting gives a 2-window day the same weight as a 20-window day and inflates variance; that is your registered choice and I would keep it, but report the window-count distribution and, as a descriptive, the window-equal mean.
- Four parameters: state whether the four intervals are marginal (I assume so) and avoid phrasing that treats them as a joint test.
- Report abstention rate and the number of days with positive gain; these are deterministic and help readers judge whether the mean is carried by a few windows.
- Say explicitly that B's target inherits the composition of the confirmation split, including any over-representation of a city. It is a statement about these 243 vehicle-days, not about nuPlan.
- The token-identity caveat is fatal for C but irrelevant for B; that asymmetry is a further reason for the current choice.

In short: your registered target is the right one; the work remaining is to define the hypothetical replication precisely, pre-commit to a tail-robust interval, and police the wording so no reader mistakes a conditional interval for a population claim.