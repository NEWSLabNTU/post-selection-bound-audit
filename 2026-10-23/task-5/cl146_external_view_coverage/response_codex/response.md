1. What the results establish, and their limits

The registered interval performs acceptably under the pre-set review rule in the six independent-residual scenarios examined. It can substantially undercover when residuals share token or date components, especially token components on this incidence structure. Its nearly unchanged width as dependence increases, together with declining SE ratios, identifies the central failure: treating correlated days as independent misses sampling variation in their average. The comparison often improves coverage under dependence, but does not demonstrate uniformly satisfactory calibration.

These are conditional simulation findings, not evidence that the actual residuals are independent or that their dependence lies inside a validated region. They do not establish coverage for the real outcomes, arbitrary residual distributions, other incidence structures, or targets beyond B. They also do not open the protocol's inference door.

Several features invite over-reading. Passing 0.0646 is not establishing family non-coverage at or below 0.05. The review line is a pre-set screening rule, not a simultaneous confidence bound over the grid. Values such as 0.0645 and 0.0650 are not meaningfully distinguishable at this Monte Carlo precision. The one-axis searches do not establish a safe joint region. Nor does failure at token correlation 0.02 locate the threshold below it.

For B, between-day differences in fixed means are not sampling uncertainty. Resampling days nevertheless treats some of that heterogeneity as random, inflating widths and sometimes masking omitted residual dependence. Cells 11 and 16 illustrate that this compensation is neither uniform nor sufficient. Calling h = 0 the worst case is a design convention supported by the displayed comparisons, not an established worst-case theorem over all fixed-mean patterns and error mechanisms. Finally, average SE and width summaries can conceal unstable individual intervals; the comparison's wider average interval does not guarantee better coverage.

2. Whether to apply to open formal inference

I would not apply on this evidence. I favor option (b), with a narrowly worded simulation statement and the registered descriptive reporting plan. There are two separate obstacles: the protocol required an opening route to be frozen before training, and the simulation does not supply a convincing calibration argument for the actual residual process. Good performance in selected cells would not cure the first obstacle.

The comparison is not an established replacement. It was designated comparison-only, exceeds the review line in several cells, and has not been validated against a sufficiently justified uncertainty model for B. Selecting it now because it looks better in parts of this table would introduce a further method-selection issue. An unspecified alternative has still less support.

Under the existing protocol, closure is final for this confirmatory analysis. Scientifically, the uncertainty question remains open. Replication, better sampling information, or a defensible model could support a separately designed future analysis. If an authorized governance process permits a prospective amendment, it would need to acknowledge the missed deadline and the evidence already seen, justify the target and method, and freeze the method before the planned dependence diagnostic. The packet does not establish that such an exception is available. Neither a favorable development diagnostic nor later confirmation results should be treated as permission to retrofit one.

3. Whether to show a second band

I would keep the main result to the registered presentation. A second band could be useful in a supplementary sensitivity display: it shows how the reported uncertainty changes under a particular token-and-date clustering calculation. It does not bracket the true uncertainty, validate either band, or resolve whether the shared components should be fixed or random for B.

The main risk is selective use: choosing whichever band supports a desired claim, or interpreting agreement as validation. If shown, commit before unsealing to showing both for all four quantities, preserve the registered band's primary status, and prohibit inferential decisions based on either. Explain differences in estimator, stratification, and variance calculation; if the two point estimators coincide under these weights, say so explicitly.

A suitable label is: "Comparison-only nominal band using additive token/date cluster variance; not a validated confidence interval for target B and not used for significance or threshold decisions." Include its simulation failures alongside its successes. For the operational calculation, specify how nonpositive variance estimates are handled and disclose any occurrences. The subtractive two-way formula need not be nonnegative, and using t with 26 degrees of freedom is not itself a finite-sample coverage guarantee.

4. Wording the tolerance statement

I suggest the following:

"In a pre-specified simulation using the observed 243-day incidence structure, the registered procedure's estimated family non-coverage was below the pre-set 0.0646 review line in all six tested independent-residual scenarios. In the h = 0, normal-residual date-only series, estimates were 0.0610 at rho_date = 0.05 and 0.0755 at 0.10, with larger values at 0.20 and 0.40. Thus 0.05 was the largest tested date-only correlation that met the review rule. In the corresponding token-only series, the smallest positive correlation tested, 0.02, already exceeded the line, with estimated non-coverage 0.0940. These findings describe tested scenarios, not established correlation thresholds or a validated joint tolerance region.

"The dependence model used additive Gaussian shared date and token components, giving equal pairwise residual covariance to days sharing each grouping factor, with the specified idiosyncratic error distributions. The h = 0 scenarios removed fixed-mean heterogeneity as a potential source of interval inflation; they served as the intended worst-case benchmark, but were not proved least favorable beyond the modeled scenarios. Each estimate used 2,000 simulated datasets; its Monte Carlo standard error is about 0.005 near non-coverage 0.05 and depends on the estimated rate. The review line allows simulation tolerance above 0.05. Passing it neither establishes 95% family coverage nor validates the model for the observed gains. These results do not authorize formal inference."

Avoid shortening this to "robust up to 5% date correlation" or "safe below 2% vehicle correlation." Neither statement follows from this grid, and the latter also assumes that filename tokens identify physical vehicles.

5. Fixed token effects versus residual correlation

The working belief is essentially correct under the unrestricted formulation of B and the available single realization of day-level gains. A realized shared token shock can be absorbed into a fixed token component of mu_d. More generally, with one observation per day and unrestricted fixed day means, the data cannot uniquely separate mean heterogeneity from residual covariance. An observed token association or a clustering diagnostic does not identify its source. Failure to detect an association does not establish independence either.

This is an identification limitation, not a claim that additional evidence is useless. Development data can reveal associations, assess model fit, or challenge a specific dependence model. But separating the two components requires assumptions or information beyond unrestricted day-level means. A random-effects fit supplies such assumptions; its estimated intraclass correlation is not automatically an estimate of the residual correlation relevant to B. Transfer from development to confirmation requires its own justification.

Potentially informative evidence includes verified token identities and reuse rules; recording and scene-selection procedures; covariates explaining persistent differences; and genuinely independent repeated acquisitions under the same fixed conditions. Suitable replication can estimate residual variability and covariance after holding systematic means fixed. Additional windows from the same recording are not automatically such replication, particularly when a shared shock persists across them. Repeated observations across dates or vehicles can help under explicit restrictions on mean effects and interactions, but the unrestricted B model does not supply those restrictions.

The distinction also depends on the repeated-sampling experiment being contemplated. If a token-wide influence is held fixed in every repeat, it belongs in mu_d; if it changes across repeats, it may contribute residual covariance. Whether an influence changes under that experiment cannot be decided from its observed association alone. Confirmation-data analyses could inform a clearly labeled later investigation, but cannot retrospectively authorize the present confirmatory inference.

6. Other issues being overlooked

The most important unresolved issue is the precise repetition mechanism for B. Holding vehicle, date, city, and their systematic effects fixed while regenerating token- and date-shared residual shocks is mathematically coherent, but needs a substantive account of what would actually be resampled. Without that account, both claims of harmless fixed effects and claims of harmful residual dependence can be too easy to assert.

The nominal counts also overstate what is known about independent information. Twenty-seven unverified tokens and 86 dates do not establish effective cluster counts; cluster imbalance, overlap, and dependence outside those labels matter. The grid considers nonnegative additive dependence, equal variance-component allocations for fixed heterogeneity, and one cross-parameter dependence specification. It does not establish robustness to heteroskedasticity, temporal dependence across different dates, other shared recording factors, or alternative interactions.

Finally, B is a fixed-composition target. Even a perfectly calibrated interval for B would not establish generalization to new vehicles, dates, or cities. Point estimates and "exceeded / did not exceed" comparisons remain useful descriptive results, provided those words refer to the observed estimates and do not imply that the unknown target has been shown to exceed a margin. Preserving that distinction is more important than adding another band.
