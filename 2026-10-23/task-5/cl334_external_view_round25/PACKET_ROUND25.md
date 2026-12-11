# Consultation round 25 · When can a noise control support a paper sentence?

Please decide whether the sentences below follow from their exact cutoffs and uncertainty bands. Give a judgment for each dataset. The nuPlan rules are frozen, but the noise-control labels have yet to be read and a new addendum can still change the readings before that read. No WOMD evaluation labels have been read. The current WOMD addendum is draft v0.10. The status quo identifies what would be applied today. The scientific choices are open in this consultation.

A hindsight search can find a positive gain simply by taking the best of many small changes to the input. Noise controls N1 and N1b ask how much of the best legal swap gain can be obtained with just as many position shifts that leave object identities in place. Noise control N2 asks whether the original winner’s apparent seed-specific advantage survives a small change in the input. Please judge which of the proposed sentences, if any, addresses each objection.

## Measurements and denominators

The predictor forecasts the ego vehicle. J is the mean Euclidean displacement error over 30 frames, from +0.1 to +3.0 s, for the trajectory with the highest predicted mode probability. An exact probability tie takes the lowest mode index. Gains are error reductions in millimetres. S0 denotes the native input. A legal swap removes one occupied non-ego object, compacts the others and places an outside candidate in the last occupied slot. With L outside candidates there are 14L swaps on a replaceable window. D(a) = J(S0) − J(a).

For R, T and same-winner agreement, the transfer routine abstains if no swap has positive gain. Among swaps tied exactly at a positive maximum, it chooses the smallest outgoing slot, then the incoming object ID earliest in UTF-8 byte order. The scorer separately stores `best_swap` as the first maximum in ledger order whenever a swap exists, even if its gain is nonpositive. On a positive tie the two rules can choose different actions with the same headroom. H is the best gain including abstention at zero. H concerns a single legal swap selected with knowledge of the future.

An overbar means the registered population average. On nuPlan these are the three final checkpoints, with 2,915 development windows across 40 vehicle-days, including 2,455 candidate-bearing windows. Average windows within recording, recordings within vehicle-day, then weight days equally.

On WOMD the 5,858 cached scenarios are an upper bound before requiring all 30 scored ego frames (21–50) to be valid. The eligible count is unknown. Use one window per eligible scenario and weight scenarios equally. Nonreplaceable windows contribute zero to search gains, headroom and worst loss. An observed change in native error is measured on every scorable window, even when L = 0.

**N1 and N1b.** A shift translates all valid historical positions of an object by one vector in the plane. Ego, velocity, heading, other attributes, masks and invalid frames stay fixed. For δ = 0.1, 0.3, 1.0 and 3.0 m, N1 draws L uniform directions for each occupied non-ego slot. N1b makes the same 14L draws per replaceable window, each time shifting all 14 objects by δ in independent directions. Directions for a draw are shared across checkpoints. N1 searches only 14 circles. N1b has √14 times N1’s joint displacement norm at the same δ. Search count alone cannot distinguish more directions from more total displacement.

Per window, P is the larger of zero and the best improvement over native error across draws. Per seed, ρ = P̄/H̄ and ρ_b = P̄_b/H̄ use that seed’s original swap headroom on exactly the same population. Also report the signed mean over draws and the worst loss max(0, −min gain), averaging within windows first, and the window-equal, average-rank Spearman correlation of P and H on replaceable windows. Larger δ values describe the curve. Only 0.1 m enters the sentences. Its interpretation as tracking or annotation scale is an unvalidated order-of-magnitude judgment.

A companion display restricts to L ≥ 32. N1 takes the first 32 draws in each slot, N1b the first 448 in sequence, each with a zero floor on its window maximum. For U32, each dataset samples 32 distinct candidates uniformly, retains all 14 slots and floors the best gain in each sample at zero before averaging over samples.

nuPlan uses the delivered 200-draw quantity on 1,445 windows over 40 days. WOMD reuses the frozen item-5 estimate (100 draws) on the same eligible support and its 95% band on the 2,000-row prefix. This display has no paper-sentence cutoff.

**N2.** At ε = 0.01 and 0.1 m, independently shift every occupied non-ego object and every outside candidate once per window and amplitude. Keep each object’s vector fixed across actions and seeds. Recompute the native, deletion and swap actions. Use the perturbed input’s own native error to define D′(a) = J(S0′) − J(a′) and H′ = max(0, max swap D′). Score the original winner on this perturbed ledger. Its signed gain can be negative. A source abstention contributes zero. R(ε) divides the population mean of those gains by H̄′, the perturbed headroom of that seed.

For an ordinary transfer A → B, score A’s winner on B’s original input relative to B’s native error and divide its signed population mean by B’s original H̄. Average the two incoming ratios to get T_B. Form the retention statistic S_B = [R_B(0.1 m) − T_B]/(1 − T_B). Each ratio uses its own destination denominator. The bookkeeping sensitive ≈ 1 − R, shared ≈ T, and stable seed-specific ≈ R − T compares different target ledgers. N2 does not score another seed’s winner on the perturbed target. The components have no identified additive or causal interpretation.

N2 also reports the window-equal, average-rank Spearman correlation of H with H′ on L ≥ 1, and the mean within-window Spearman correlation of D with D′ across legal swaps. Exclude and count undefined correlations when there are fewer than two actions or either side is constant, then aggregate over defined support. On nuPlan, average the defined windows within recording, recordings within vehicle-day and eligible days equally. Same-winner agreement divides the count of identical non-abstaining actions by all replaceable windows. Both-abstain contributes only to its denominator. Mean absolute native-error change uses paired |J(S0′) − J(S0)|.

## What a band measures

On nuPlan, resample vehicle-days within each city with replacement, preserving the development stratum counts of 4 Boston, 23 Las Vegas, 3 Pittsburgh, 6 Singapore and 4 with unverified city. These 40 vehicle-days span 14 vehicle IDs and 34 dates. The 98.75% convention originated with four other confirmation parameters. Its use for noise ratios is descriptive.

Means have nominal 98.75% studentized day-level bands. The ratios ρ, ρ_b, R, T and S use the same 10,000 stratified draws (seed 20261021), with paired window keys and identical day multiplicities. Recompute every numerator, denominator, incoming ratio, T and S inside each draw. For ratio bands use linear percentile endpoints 0.00625 and 0.99375. A zero denominator, including T = 1 for S, makes the affected point or draw undefined. One undefined required draw makes its band NA. An undefined band cannot qualify that seed for a threshold. The three-seed arithmetic mean is a point display.

On nuPlan, observed H̄′ = 0 fails the frozen self-transfer check. Stop the affected run, record R for that amplitude and any S depending on it as NA, and report why the seed’s monotonicity cannot be judged. A zero denominator confined to a resampling draw suppresses only the affected bands.

On WOMD, the lead specified nominal 98.75% for each seed’s noise means and ratios on 19 November 2026. Use percentile bands for both, with the same tail probabilities and interpolation. Sample eligible scenarios with replacement in one shared 20,000-row matrix across seeds, quantities and levels. Its first 2,000 rows reproduce the frozen matrix. This explicitly amends the noise registration’s 2,000 draws for WOMD; that section did not specify a WOMD level. Each tail now draws on about 125 rows instead of 12.5. This aligns nominal levels across datasets. It supplies no WOMD familywise guarantee or equal effective precision. Uncertainty is conditional on the fitted checkpoints and the scenario-independence assumption.

On WOMD, recompute the addendum’s noise quantities on their own support with resampling multiplicities. An empty required support or nonfinite component invalidates that draw and hence its band. Preserve a finite point even if the band is NA.

For the WOMD retest, zero observed headroom on either side requires zero self-transfer gain on that side. Mark its self-transfer ratio and dependent quantities as NA and report other defined quantities. Any other reconciliation failure stops the run. If original H̄ = 0 and H̄′ > 0, R = 0. If H̄′ = 0, R is NA. If either incoming transfer is missing, T and S are NA.

The frozen usability gate uses the 2,000-row prefix on scenarios supporting constant-velocity (CV) extrapolation. A seed passes only if the upper end of the 95% band for mean paired native Top-1 ADE minus CV ADE exists and is strictly below zero. The gate takes quantiles over defined draws. If any seed fails, WOMD noise readings are inapplicable and only the passing seeds’ numerical values are reported.

Under the WOMD missing-data rule, report the missing count. With all three seeds usable, a partially observed predicate can be decided if a known value settles it (one true witness for ‘any’, one false witness for ‘all’). Stop at the first undecidable predicate and report numbers only. A missing input does not license a later branch.

WOMD gives per-seed bands to the mean gains and losses, native-error change, mean within-window correlation and exclusion count, same-winner fraction, matched-count means and the ratios. Across-window correlations and arithmetic means across seeds are point displays. U32 inherits its original reporting rule. Ordinary cross-seed item 7 uses its frozen 2,000 rows with a 95% main band and a 98.75% auxiliary alignment band for means, and point ratios. The endpoints use marginal 95% bands and separate readings. Neither convention changes the registered noise cutoffs. On identical rows wider percentile bands make lower-bound success, upper caps and wholly negative bands harder to establish. They can make zero inclusion easier, so the compound weak-retention branch has no single width direction.

## Current paper readings · apply in order

**Search at 0.1 m.** Each proposed fraction of H refers to a ratio of population means. Let [l,u] be each seed’s band for that ratio, separately for each method. First, if either method has l > 0.50 for all three seeds, write *More than half of H can be obtained by maximizing over 0.1 m translations*, naming each qualifying method. Otherwise, if both methods have u ≤ 0.20 for all three seeds, write *With the same number of tries, 0.1 m translations of one object or all objects together obtain only a small fraction of H*. Otherwise report both methods’ numbers only. The wording is specific to amplitude and intervention.

**Retest at 0.1 m.** Each proposed retention sentence is a reading of S_B, with [l,u] its band for that seed. In order:

1. Require bitwise agreement for zero-amplitude N2 replay of every action in its original batch, and R(0.01 m) ≥ R(0.1 m) in the point estimates of every seed. On failure stop, report and investigate. Zero-amplitude N1/N1b uses byte-identical inputs and a changed-batch prediction check, identical Top-1 and maximum trajectory-coordinate difference ≤ 0.001 m. Differences > 0.0001 m require investigation. This N1/N1b replay compares every row of every production batch and records the maximum mode-probability difference. WOMD checks six modes through 30 frames, nuPlan through 60. Before scoring, the design also checks the actual nonzero edits by object, independently reproduces the random vectors, tests the row-key round trip and the scorer on constructed targets, and seals the positive-amplitude predictions.
2. If **any** seed has u < 0, say only that its R is below T and investigate. This exception takes priority over concordance.
3. If **all three** have l ≥ 0.80, write *At the interval lower bounds, each seed retains at least 80% of its seed-specific part under a 0.1 m input perturbation*.
4. Otherwise if **all three** have l ≥ 0.50, write *Most of the seed-specific part is stable under a 0.1 m input perturbation*. The cutoff includes a lower bound of exactly one half.
5. Otherwise if **all three** bands contain zero and have u ≤ 0.20, write *The seed-specific part cannot be distinguished from changes induced by a 0.1 m input perturbation*. Zero and the cap are inclusive.
6. Otherwise report S_B numerically. Reserve wording about ‘numerical accident’ for evidence at 0.01 m. The 0.1 m reading alone cannot support it. The registration gives no sufficiency cutoff at 0.01 m for that wording.

## How these cutoffs entered the registration

The first draft used an N1 upper bound ≤ 0.25 for ‘small’ and a point estimate ≥ 0.50 for ‘more than half’. Its N2 comparison was qualitative. The next draft used R(0.1 m) ≥ 0.85 for stability or R ≤ T + 0.10 for indistinguishability, otherwise numbers only. It already specified city-stratified 98.75% bands, paired ratio draws and agreement of all three seeds for paper wording. The lead requested outside specifications because the 0.10 allowance lacked a basis.

The round-17 question supplied headroom, transfer and search premises, asked for exhaustive, nonoverlapping point or interval conditions including R below T, and asked about possible single-object search bias. It did not give the existing cutoffs, the interval level, the full resampling procedure or the all-seed sentence rule.

Round 17 gave 31 as the median candidate count on replaceable windows, and both proposals used it. The measured median on those windows is 38. The question described the placebo as another matched window’s future. The implemented placebo uses a scaled donor residual to construct a future for the recipient.

The question paired a ‘small part’ sentence with a ‘more than half’ sentence for N1. For N2 the two candidate sentences asked whether the seed-specific part shows a stable model response that rules out numerical accident, or is indistinguishable from sensitivity to tiny input changes. The proposals set different conditions for using those words.

**Proposal 1** specified u ≤ 0.20 for a small share of headroom and l > 0.50 for more than half, with no interval level stated. The first bound treated one fifth as small, and the strict second bound supported the literal ‘more than half’ wording. For S it specified l ≥ 0.80 for a stable response or u ≤ 0.20 for indistinguishability, allowing a wholly negative band in the low branch. For each seed, the proposal scaled R − T by 1 − T. On this scale, matching ordinary transfer gives S = 0 and full retention gives S = 1 wherever S is defined. Other bands licensed neither sentence.

**Proposal 2** specified paired 95% day-percentile bands and the same N1 boundaries on every seed. Its wording named single-object shifts at 0.1 m. The small-share cap was below the observed ordinary transfer and placebo fractions. For S it required l ≥ 0.50 on every seed for stability, or l ≤ 0 and u ≤ 0.25 on every seed for the low reading, checking both compatibility with zero and precision.

It assumed a common numerical denominator for R and T. Under the proposal, an S upper bound below zero for any seed invalidated the interpretation of T as shared gain. The frozen calculations use perturbed target headroom for R and original target headroom for the transfers in T. In that branch the frozen rule reports only that R is below T and calls for investigation. Proposal 2 also required unit retention on zero replay and allowed interval uncertainty in comparing the two amplitudes. The remaining cases received numerical reporting.

Both proposals concerned the original single-object search and retest design. The merged draft added N1b, used both lower cutoffs for different N2 sentences, combined a zero check with the tighter 0.20 cap, and used point monotonicity at the registered level.

On 18 November 2026 the lead approved the matched-count display at 12:42 and N1b and the merged cutoffs at 13:22 (UTC+8). Independent review identified conflicting branches if one method was high and the other low, overlap with wholly negative S bands, undefined denominators and wording that could claim complete retention from a lower bound below one. The revision ordered the tests, specified the paired ratio calculation and narrowed the wording without changing the numerical cutoffs. The lead authorized freezing at 13:52 and v1.0 froze at 13:54, before either experiment. The later WOMD level ruling addressed alignment and resampling resolution. The original threshold elicitation did not test the merged sentences under these two actual procedures.

## Scale evidence available before the threshold consultation

On the nuPlan development windows described above, the three day-equal H̄ values were 57.35, 63.99 and 70.35 mm. The median full-forward counts including S0 were 435 overall and 533 on replaceable windows, implying median L of 31 overall and 38 on that subset via (count − 1)/14. On the 2,455 replaceable seed-one windows, the best-to-runner-up swap gap had quartiles 0.057 and 2.718 mm and median 0.499 mm. Day-equal legal deletion headroom on all windows was 27.71 and 32.27 mm on seeds one and two. These are development summaries. The registered means use nominal 98.75% city-stratified studentized day bands; the action counts and gap quartiles describe their window distributions.

Across the three seed pairs, window-level H correlations were about 0.82–0.85, mean within-window D correlations 0.18–0.28 and identical non-abstaining winners 6.7–8.7% of replaceable windows. The six directed transfer ratios ranged from about 0.50 to 0.58. Averaging the two incoming ratios for each target gives T ≈ 0.556, 0.545, 0.514 in seed order. These correlations, fractions and ratios are point summaries with the supports above. A separate slot-writeback check found zero Top-1 mode changes among 69,776 swaps on 100 seed-two windows. That intervention changed how slots were written, whereas jitter changes positions.

An earlier small-model matched search ranged from 1% to 14% of swap gain and did not calibrate the main models by amplitude. In a different nuPlan placebo, the native prediction stayed fixed. For each recipient, donors came from the same seed, another day and the same initial-speed tier (< 0.5, 0.5 to < 5, or ≥ 5 m/s). Among donors with positive native error, use the 20 nearest native-error ranks. Draw 20 times with replacement. Scale each donor residual to the recipient’s error magnitude and subtract it from the recipient prediction to form a pseudo-future. Re-maximize swap gain for each draw and average.

Three-seed placebo headroom divided by actual headroom was 0.7764 as a ratio of means or 0.7775 as a mean of ratios. Both round to 78%. These are development point ratios under the same window-to-day aggregation.

## Historical nuPlan forecasts · scoring targets

These are the pre-result forecasts on record. For the two external forecasters, brackets give 80% predictive ranges. These ranges describe the forecasters’ uncertainty about the eventual point estimates. The resampling bands quantify uncertainty from resampling the observed data. The reviewer recorded 0.10 [0.04, 0.25] for N1b. The registration leaves that range’s probability level unspecified.

Score the reviewer and the per-seed forecaster on individual seeds. Score the three-seed-mean forecaster on the arithmetic mean of the three seed points and check its single-seed spread claim separately against 1.3 times the observed mean. Endpoints count as hits and medians receive a deviation only. These targets cannot be pooled into a common hit rate. Nobody supplied an external forecast for N1b or a WOMD noise forecast.

| Quantity | Reviewer, per seed | Per-seed forecaster | Three-seed-mean forecaster |
|---|---|---|---|
| ρ, 0.1 m | ≤0.15 | 0.04 [0.012, 0.10] | 0.03 [0.01, 0.08] |
| ρ, 0.3 m | ≤0.30 | 0.10 [0.035, 0.22] | 0.07 [0.03, 0.15] |
| ρ, 1.0 m | ≤0.60 | 0.25 [0.10, 0.46] | 0.15 [0.07, 0.28] |
| ρ, 3.0 m | — | 0.42 [0.19, 0.72] | 0.30 [0.15, 0.50] |
| ρ nondecreasing across the four points | yes | implicit | implicit |
| R, 0.01 m | ≥0.95 | 0.99 [0.969, 0.999] | 0.985 [0.96, 0.995] |
| R, 0.1 m | ≥0.85 | 0.93 [0.83, 0.98] | 0.90 [0.80, 0.96] |
| Mean within-window Spearman, 0.1 m | ≥0.80 | 0.88 [0.72, 0.96] | 0.80 [0.62, 0.93] |
| Same-winner share, 0.1 m | — | 0.51 [0.31, 0.70] | 0.55 [0.35, 0.75] |
| ρ_b, 0.1 m | 0.10 [0.04, 0.25] | unelicited | unelicited |

## What is not known

On nuPlan, none of N1, N1b or N2 has been scored. As of 15:00 (UTC+8) on 19 November 2026, nuPlan had completed the label-free checks and sealed its positive-amplitude predictions. The first WOMD wave had stopped during the row-key check. It had sealed no noise-control predictions. Neither noise-control run had read ground truth. The expected widths of the ratio bands from 40 vehicle-days are unknown. The available coverage check used independent draws from the nuPlan development distribution for three endpoint contrasts at 95%. It did not establish coverage of the 0.625% percentile tails used by the 98.75% noise bands. On the retrained WOMD evaluation, all noise gains, ratios and band limits are unknown. Independence of the evaluation scenarios is an assumption whose validity has not been established.

## Decisions and reply format

**Search.** At nominal 98.75%, do the two paper sentences follow from their exact all-seed N1/N1b conditions at 0.1 m? For nuPlan and WOMD, retain, revise or remove each sentence. Specify any replacement level, inequalities, method and seed combination, precedence and wording. You may choose numerical reporting alone.

**Retest.** At that level, do the ordered prerequisites and branches justify each N2 sentence, including the distinction between 0.01 m and 0.1 m? Give the rule you would register for each dataset, including equalities, negative or missing bands, and any replacement level, cutoffs or wording. An identical choice for both datasets may be stated once.

Use at most 900 words. For each choice, give the dataset, choice and exact rule, then your reason in at most five sentences. You may cite an unchanged numbered branch. End with answers to both standing questions. If you have no fact to report for either question, say so.

1. For each choice, which one fact absent from this packet would most change your answer, and how?
2. Which facts did you need and fail to find anywhere in the packet? List every one, or write ‘none’.
