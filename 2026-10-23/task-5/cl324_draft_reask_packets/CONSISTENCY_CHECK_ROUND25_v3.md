# Round 25 · consistency check for v3

Each entry reproduces the packet passage and cites the original at one-based file lines. Each revised passage includes the sources for its v3 changes.

## Packet lines 1–1

> # Consultation round 25 · When can a noise control support a paper sentence?

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:29-33`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 3–3

> Please decide whether the sentences below follow from their exact cutoffs and uncertainty bands. Give a judgment for each dataset. The nuPlan rules are frozen, but the noise-control labels have yet to be read and a new addendum can still change the readings before that read. No WOMD evaluation labels have been read. The current WOMD addendum is draft v0.10. The status quo identifies what would be applied today. The scientific choices are open in this consultation.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:17-19` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:29-33` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:11` · `cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:3-13` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113-115`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 5–5

> A hindsight search can find a positive gain simply by taking the best of many small changes to the input. Noise controls N1 and N1b ask how much of the best legal swap gain can be obtained with just as many position shifts that leave object identities in place. Noise control N2 asks whether the original winner’s apparent seed-specific advantage survives a small change in the input. Please judge which of the proposed sentences, if any, addresses each objection.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:15-22` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-46` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-104` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:26-29`

Purpose of the controls. No observed noise effect or preferred reading is asserted.

**26.10 · Disambiguate local notation and allow short replies.** `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-46` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93`

**25.8 · Leave the paper wording open for judgment.** `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:18` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:36` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-104`


## Packet lines 7–7

> ## Measurements and denominators

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 9–11

> The predictor forecasts the ego vehicle. J is the mean Euclidean displacement error over 30 frames, from +0.1 to +3.0 s, for the trajectory with the highest predicted mode probability. An exact probability tie takes the lowest mode index. Gains are error reductions in millimetres. S0 denotes the native input. A legal swap removes one occupied non-ego object, compacts the others and places an outside candidate in the last occupied slot. With L outside candidates there are 14L swaps on a replaceable window. D(a) = J(S0) − J(a).
>
> For R, T and same-winner agreement, the transfer routine abstains if no swap has positive gain. Among swaps tied exactly at a positive maximum, it chooses the smallest outgoing slot, then the incoming object ID earliest in UTF-8 byte order. The scorer separately stores `best_swap` as the first maximum in ledger order whenever a swap exists, even if its gain is nonpositive. On a positive tie the two rules can choose different actions with the same headroom. H is the best gain including abstention at zero. H concerns a single legal swap selected with knowledge of the future.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:94-100` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:309` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:17-22` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:28-33` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-46` · `cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:67` · `cl168_cross_seed_s2_s3/cl168_cross.py:146-147` · `cl168_cross_seed_s2_s3/cl168_cross.py:168-185` · `cl168_cross_seed_s2_s3/cl168_cross.py:205-208` · `cl168_cross_seed_s2_s3/cl168_cross.py:223-246` · `cl131_post_seed2_tools/tools/cl131/scoring.py:122-129` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:56-60` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:119`

The original task prompt described ledger order. The frozen registration binds transfer to the implemented CL168 wrapper. Only the latter’s winner feeds R, the incoming T ratios and same-action agreement. The scorer’s stored row is a separate quantity.

**25.5 · Define ADE and the support for both correlations.** `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:8` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:48` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:117`


## Packet lines 13–15

> An overbar means the registered population average. On nuPlan these are the three final checkpoints, with 2,915 development windows across 40 vehicle-days, including 2,455 candidate-bearing windows. Average windows within recording, recordings within vehicle-day, then weight days equally.
>
> On WOMD the 5,858 cached scenarios are an upper bound before requiring all 30 scored ego frames (21–50) to be valid. The eligible count is unknown. Use one window per eligible scenario and weight scenarios equally. Nonreplaceable windows contribute zero to search gains, headroom and worst loss. An observed change in native error is measured on every scorable window, even when L = 0.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:22` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:32-33` · `cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13-25` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:56-63` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113-116`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**25.3 · Define support and the usability gate before applying a noise reading.** `cl250_womd_eval_ledger_forward/REPORT_CL250.md:9-17` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115-116` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:330`


## Packet lines 17–17

> **N1 and N1b.** A shift translates all valid historical positions of an object by one vector in the plane. Ego, velocity, heading, other attributes, masks and invalid frames stay fixed. For δ = 0.1, 0.3, 1.0 and 3.0 m, N1 draws L uniform directions for each occupied non-ego slot. N1b makes the same 14L draws per replaceable window, each time shifting all 14 objects by δ in independent directions. Directions for a draw are shared across checkpoints. N1 searches only 14 circles. N1b has √14 times N1’s joint displacement norm at the same δ. Search count alone cannot distinguish more directions from more total displacement.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:28-30` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-43`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 19–19

> Per window, P is the larger of zero and the best improvement over native error across draws. Per seed, ρ = P̄/H̄ and ρ_b = P̄_b/H̄ use that seed’s original swap headroom on exactly the same population. Also report the signed mean over draws and the worst loss max(0, −min gain), averaging within windows first, and the window-equal, average-rank Spearman correlation of P and H on replaceable windows. Larger δ values describe the curve. Only 0.1 m enters the sentences. Its interpretation as tracking or annotation scale is an unvalidated order-of-magnitude judgment.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-49` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:88-92` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113-115`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**25.5 · Define ADE and the support for both correlations.** `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:163` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:166-167`


## Packet lines 21–23

> A companion display restricts to L ≥ 32. N1 takes the first 32 draws in each slot, N1b the first 448 in sequence, each with a zero floor on its window maximum. For U32, each dataset samples 32 distinct candidates uniformly, retains all 14 slots and floors the best gain in each sample at zero before averaging over samples.
>
> nuPlan uses the delivered 200-draw quantity on 1,445 windows over 40 days. WOMD reuses the frozen item-5 estimate (100 draws) on the same eligible support and its 95% band on the 2,000-row prefix. This display has no paper-sentence cutoff.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md:7-15` · `cl155_seed2_posthoc_analyses/REPORT_CL155.md:78-93` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:49` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:118`

The erratum corrects the nuPlan source table. Addendum 04 specifies the separately inherited WOMD display.

**25.6 · Specify U32 and the historical placebo.** `cl155_seed2_posthoc_analyses/cl155_posthoc.py:118-126` · `cl197_womd_probe_stage1/statistics_core.py:43-55` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:28` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221`


## Packet lines 25–25

> **N2.** At ε = 0.01 and 0.1 m, independently shift every occupied non-ego object and every outside candidate once per window and amplitude. Keep each object’s vector fixed across actions and seeds. Recompute the native, deletion and swap actions. Use the perturbed input’s own native error to define D′(a) = J(S0′) − J(a′) and H′ = max(0, max swap D′). Score the original winner on this perturbed ledger. Its signed gain can be negative. A source abstention contributes zero. R(ε) divides the population mean of those gains by H̄′, the perturbed headroom of that seed.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:29-33` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:53-61` · `cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13-25` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:119-122`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 27–27

> For an ordinary transfer A → B, score A’s winner on B’s original input relative to B’s native error and divide its signed population mean by B’s original H̄. Average the two incoming ratios to get T_B. Form the retention statistic S_B = [R_B(0.1 m) − T_B]/(1 − T_B). Each ratio uses its own destination denominator. The bookkeeping sensitive ≈ 1 − R, shared ≈ T, and stable seed-specific ≈ R − T compares different target ledgers. N2 does not score another seed’s winner on the perturbed target. The components have no identified additive or causal interpretation.

`cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13-25` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-104` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:119-122`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.10 · Disambiguate local notation and allow short replies.** `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93`


## Packet lines 29–29

> N2 also reports the window-equal, average-rank Spearman correlation of H with H′ on L ≥ 1, and the mean within-window Spearman correlation of D with D′ across legal swaps. Exclude and count undefined correlations when there are fewer than two actions or either side is constant, then aggregate over defined support. On nuPlan, average the defined windows within recording, recordings within vehicle-day and eligible days equally. Same-winner agreement divides the count of identical non-abstaining actions by all replaceable windows. Both-abstain contributes only to its denominator. Mean absolute native-error change uses paired |J(S0′) − J(S0)|.

`cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13-31` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:57-61`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**25.5 · Define ADE and the support for both correlations.** `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:166-167` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33`


## Packet lines 31–31

> ## What a band measures

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 33–37

> On nuPlan, resample vehicle-days within each city with replacement, preserving the development stratum counts of 4 Boston, 23 Las Vegas, 3 Pittsburgh, 6 Singapore and 4 with unverified city. These 40 vehicle-days span 14 vehicle IDs and 34 dates. The 98.75% convention originated with four other confirmation parameters. Its use for noise ratios is descriptive.
>
> Means have nominal 98.75% studentized day-level bands. The ratios ρ, ρ_b, R, T and S use the same 10,000 stratified draws (seed 20261021), with paired window keys and identical day multiplicities. Recompute every numerator, denominator, incoming ratio, T and S inside each draw. For ratio bands use linear percentile endpoints 0.00625 and 0.99375. A zero denominator, including T = 1 for S, makes the affected point or draw undefined. One undefined required draw makes its band NA. An undefined band cannot qualify that seed for a threshold. The three-seed arithmetic mean is a point display.
>
> On nuPlan, observed H̄′ = 0 fails the frozen self-transfer check. Stop the affected run, record R for that amplitude and any S depending on it as NA, and report why the seed’s monotonicity cannot be judged. A zero denominator confined to a resampling draw suppresses only the affected bands.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-96` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:38-43`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**25.3 · Define support and the usability gate before applying a noise reading.** `cl182_seed1_scoring_store_b6/REPORT_CL182.md:89` · `cl234_prereg_drafts_before_cl231_results/EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md:17-24` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:121` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33`

**25.2 · Separate observed zero headroom, a zero draw and missing inputs.** `cl168_cross_seed_s2_s3/cl168_cross.py:396-402` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:194-197` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:221-223` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:95-97`


## Packet lines 39–39

> On WOMD, the lead specified nominal 98.75% for each seed’s noise means and ratios on 19 November 2026. Use percentile bands for both, with the same tail probabilities and interpolation. Sample eligible scenarios with replacement in one shared 20,000-row matrix across seeds, quantities and levels. Its first 2,000 rows reproduce the frozen matrix. This explicitly amends the noise registration’s 2,000 draws for WOMD; that section did not specify a WOMD level. Each tail now draws on about 125 rows instead of 12.5. This aligns nominal levels across datasets. It supplies no WOMD familywise guarantee or equal effective precision. Uncertainty is conditional on the fitted checkpoints and the scenario-independence assumption.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:110-114` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:220-225` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:78` · `cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:9-13`

v0.10 implements the lead’s level ruling and the extension of the frozen matrix.


## Packet lines 41–47

> On WOMD, recompute the addendum’s noise quantities on their own support with resampling multiplicities. An empty required support or nonfinite component invalidates that draw and hence its band. Preserve a finite point even if the band is NA.
>
> For the WOMD retest, zero observed headroom on either side requires zero self-transfer gain on that side. Mark its self-transfer ratio and dependent quantities as NA and report other defined quantities. Any other reconciliation failure stops the run. If original H̄ = 0 and H̄′ > 0, R = 0. If H̄′ = 0, R is NA. If either incoming transfer is missing, T and S are NA.
>
> The frozen usability gate uses the 2,000-row prefix on scenarios supporting constant-velocity (CV) extrapolation. A seed passes only if the upper end of the 95% band for mean paired native Top-1 ADE minus CV ADE exists and is strictly below zero. The gate takes quantiles over defined draws. If any seed fails, WOMD noise readings are inapplicable and only the passing seeds’ numerical values are reported.
>
> Under the WOMD missing-data rule, report the missing count. With all three seeds usable, a partially observed predicate can be decided if a known value settles it (one true witness for ‘any’, one false witness for ‘all’). Stop at the first undecidable predicate and report numbers only. A missing input does not license a later branch.

`cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:65-71` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:122` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:212-217` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216`

WOMD v0.10 §7 explicitly specifies numerical reporting when a seed fails. The all-three noise readings are inapplicable.

**25.2 · Separate observed zero headroom, a zero draw and missing inputs.** `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216-217` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:122`

**25.3 · Define support and the usability gate before applying a noise reading.** `cl197_womd_probe_stage1/score_and_analyze.py:98` · `cl197_womd_probe_stage1/score_and_analyze.py:115-121` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216`


## Packet lines 49–49

> WOMD gives per-seed bands to the mean gains and losses, native-error change, mean within-window correlation and exclusion count, same-winner fraction, matched-count means and the ratios. Across-window correlations and arithmetic means across seeds are point displays. U32 inherits its original reporting rule. Ordinary cross-seed item 7 uses its frozen 2,000 rows with a 95% main band and a 98.75% auxiliary alignment band for means, and point ratios. The endpoints use marginal 95% bands and separate readings. Neither convention changes the registered noise cutoffs. On identical rows wider percentile bands make lower-bound success, upper caps and wholly negative bands harder to establish. They can make zero inclusion easier, so the compound weak-retention branch has no single width direction.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:119-121` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221-228`

Level comparisons are algebraic consequences of nested quantiles. v0.10 states separate conventions.


## Packet lines 51–51

> ## Current paper readings · apply in order

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 53–53

> **Search at 0.1 m.** Each proposed fraction of H refers to a ratio of population means. Let [l,u] be each seed’s band for that ratio, separately for each method. First, if either method has l > 0.50 for all three seeds, write *More than half of H can be obtained by maximizing over 0.1 m translations*, naming each qualifying method. Otherwise, if both methods have u ≤ 0.20 for all three seeds, write *With the same number of tries, 0.1 m translations of one object or all objects together obtain only a small fraction of H*. Otherwise report both methods’ numbers only. The wording is specific to amplitude and intervention.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-92`

English rendering of frozen §5. The first check has priority even when the other method is low.

**25.8 · Leave the paper wording open for judgment.** `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:45-46` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-92`


## Packet lines 55–62

> **Retest at 0.1 m.** Each proposed retention sentence is a reading of S_B, with [l,u] its band for that seed. In order:
>
> 1. Require bitwise agreement for zero-amplitude N2 replay of every action in its original batch, and R(0.01 m) ≥ R(0.1 m) in the point estimates of every seed. On failure stop, report and investigate. Zero-amplitude N1/N1b uses byte-identical inputs and a changed-batch prediction check, identical Top-1 and maximum trajectory-coordinate difference ≤ 0.001 m. Differences > 0.0001 m require investigation. This N1/N1b replay compares every row of every production batch and records the maximum mode-probability difference. WOMD checks six modes through 30 frames, nuPlan through 60. Before scoring, the design also checks the actual nonzero edits by object, independently reproduces the random vectors, tests the row-key round trip and the scorer on constructed targets, and seals the positive-amplitude predictions.
> 2. If **any** seed has u < 0, say only that its R is below T and investigate. This exception takes priority over concordance.
> 3. If **all three** have l ≥ 0.80, write *At the interval lower bounds, each seed retains at least 80% of its seed-specific part under a 0.1 m input perturbation*.
> 4. Otherwise if **all three** have l ≥ 0.50, write *Most of the seed-specific part is stable under a 0.1 m input perturbation*. The cutoff includes a lower bound of exactly one half.
> 5. Otherwise if **all three** bands contain zero and have u ≤ 0.20, write *The seed-specific part cannot be distinguished from changes induced by a 0.1 m input perturbation*. Zero and the cap are inclusive.
> 6. Otherwise report S_B numerically. Reserve wording about ‘numerical accident’ for evidence at 0.01 m. The 0.1 m reading alone cannot support it. The registration gives no sufficiency cutoff at 0.01 m for that wording.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-104` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:15-24` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:117` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216-217`

Addendum 01 replaces the original N1/N1b bitwise prediction replay only. N2 retains bitwise replay. Numbering here is equivalent to frozen steps 0–5.

**25.8 · Leave the paper wording open for judgment.** `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-103` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:98-100`

**25.7 · Distinguish input, prediction, key and scoring checks.** `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:13-24` · `cl286_noise_controls_execution/stageA/REPORT_CL286_stageA.md:7-11` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:117`


## Packet lines 64–64

> ## How these cutoffs entered the registration

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 66–70

> The first draft used an N1 upper bound ≤ 0.25 for ‘small’ and a point estimate ≥ 0.50 for ‘more than half’. Its N2 comparison was qualitative. The next draft used R(0.1 m) ≥ 0.85 for stability or R ≤ T + 0.10 for indistinguishability, otherwise numbers only. It already specified city-stratified 98.75% bands, paired ratio draws and agreement of all three seeds for paper wording. The lead requested outside specifications because the 0.10 allowance lacked a basis.
>
> The round-17 question supplied headroom, transfer and search premises, asked for exhaustive, nonoverlapping point or interval conditions including R below T, and asked about possible single-object search bias. It did not give the existing cutoffs, the interval level, the full resampling procedure or the all-seed sentence rule.
>
> Round 17 gave 31 as the median candidate count on replaceable windows, and both proposals used it. The measured median on those windows is 38. The question described the placebo as another matched window’s future. The implemented placebo uses a scaled donor residual to construct a future for the recipient.

`cl236_followup_registration_drafts/NOISE_CONTROLS_REGISTRATION_v0_1_DRAFT.md:68-75` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_2_DRAFT.md:25` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_2_DRAFT.md:66-82` · `cl275_noise_controls_v0_2/RULINGS_2026-11-18_1242_1322_noise_controls.md:5-9` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:7-37`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**25.4 · State the premises in the original question and proposals.** `cl276_external_view_round17/PACKET_ROUND17_v1.md:8` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:17` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:24` · `cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:12` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:13` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:74` · `cl248_forward_information/REPORT_CL248.md:248` · `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:22-26`


## Packet lines 72–80

> The question paired a ‘small part’ sentence with a ‘more than half’ sentence for N1. For N2 the two candidate sentences asked whether the seed-specific part shows a stable model response that rules out numerical accident, or is indistinguishable from sensitivity to tiny input changes. The proposals set different conditions for using those words.
>
> **Proposal 1** specified u ≤ 0.20 for a small share of headroom and l > 0.50 for more than half, with no interval level stated. The first bound treated one fifth as small, and the strict second bound supported the literal ‘more than half’ wording. For S it specified l ≥ 0.80 for a stable response or u ≤ 0.20 for indistinguishability, allowing a wholly negative band in the low branch. The cutoffs expressed how much of the cross-seed shortfall was recovered on retest. Other bands licensed neither sentence.
>
> **Proposal 2** specified paired 95% day-percentile bands and the same N1 boundaries on every seed. Its wording named single-object shifts at 0.1 m. The small-share cap was below the observed ordinary transfer and placebo fractions. For S it required l ≥ 0.50 on every seed for stability, or l ≤ 0 and u ≤ 0.25 on every seed for the low reading, checking both compatibility with zero and precision.
>
> It assumed R and T shared a numerical denominator and treated any wholly negative S band as grounds to withdraw the shared-part claim. The frozen calculations use perturbed target headroom for R and original target headroom for the transfers in T. In that branch the frozen rule reports only that R is below T and calls for investigation. Proposal 2 also required unit retention on zero replay and allowed interval uncertainty in comparing the two amplitudes. The remaining cases received numerical reporting.
>
> Both proposals concerned the original single-object search and retest design. The merged draft added N1b, used both lower cutoffs for different N2 sentences, combined a zero check with the tighter 0.20 cap, and used point monotonicity at the registered level.

`cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:29-45` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:35-62` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:79-94` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-103` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:26-36`

Historical specifications and their operational basis. Proposal labels are editorial. Neither specification incorporates the later final branch ordering or the subsequent WOMD ruling.

**25.4 · State the premises in the original question and proposals.** `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:49-62` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-103`


## Packet lines 82–82

> On 18 November 2026 the lead approved the matched-count display at 12:42 and N1b and the merged cutoffs at 13:22 (UTC+8). Independent review identified conflicting branches if one method was high and the other low, overlap with wholly negative S bands, undefined denominators and wording that could claim complete retention from a lower bound below one. The revision ordered the tests, specified the paired ratio calculation and narrowed the wording without changing the numerical cutoffs. The lead authorized freezing at 13:52 and v1.0 froze at 13:54, before either experiment. The later WOMD level ruling addressed alignment and resampling resolution. The original threshold elicitation did not test the merged sentences under these two actual procedures.

`cl275_noise_controls_v0_2/RULINGS_2026-11-18_1242_1322_noise_controls.md:5-20` · `cl277_codex_review_noise_controls_v0_3/REVIEW_CODEX_NOISE_CONTROLS_v0_3.md:15-25` · `cl275_noise_controls_v0_2/AMENDMENT_02_NOISE_CONTROLS.md:13-21` · `cl275_noise_controls_v0_2/RULINGS_2026-11-18_1352_noise_controls_freeze.md:5-13` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:7-13` · `cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:7-11` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:28-37`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 84–84

> ## Scale evidence available before the threshold consultation

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 86–86

> On the nuPlan development windows described above, the three day-equal H̄ values were 57.35, 63.99 and 70.35 mm. The median full-forward counts including S0 were 435 overall and 533 on replaceable windows, implying median L of 31 overall and 38 on that subset via (count − 1)/14. On the 2,455 replaceable seed-one windows, the best-to-runner-up swap gap had quartiles 0.057 and 2.718 mm and median 0.499 mm. Day-equal legal deletion headroom on all windows was 27.71 and 32.27 mm on seeds one and two. These are development summaries. The registered means use nominal 98.75% city-stratified studentized day bands; the action counts and gap quartiles describe their window distributions.

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:58-63` · `cl248_forward_information/REPORT_CL248.md:247-248` · `cl182_seed1_scoring_store_b6/REPORT_CL182.md:110-115` · `cl182_seed1_scoring_store_b6/REPORT_CL182.md:875-879` · `cl152_seed2_oracle_descriptives/REPORT_CL152.md:38-44` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:41` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:259`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 88–88

> Across the three seed pairs, window-level H correlations were about 0.82–0.85, mean within-window D correlations 0.18–0.28 and identical non-abstaining winners 6.7–8.7% of replaceable windows. The six directed transfer ratios ranged from about 0.50 to 0.58. Averaging the two incoming ratios for each target gives T ≈ 0.556, 0.545, 0.514 in seed order. These correlations, fractions and ratios are point summaries with the supports above. A separate slot-writeback check found zero Top-1 mode changes among 69,776 swaps on 100 seed-two windows. That intervention changed how slots were written, whereas jitter changes positions.

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:40` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:47` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:58-69` · `cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13-31` · `cl137_inplace_equivalence/REPORT_CL137.md:7-12` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:94-98` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:259`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 90–92

> An earlier small-model matched search ranged from 1% to 14% of swap gain and did not calibrate the main models by amplitude. In a different nuPlan placebo, the native prediction stayed fixed. For each recipient, donors came from the same seed, another day and the same initial-speed tier (< 0.5, 0.5 to < 5, or ≥ 5 m/s). Among donors with positive native error, use the 20 nearest native-error ranks. Draw 20 times with replacement. Scale each donor residual to the recipient’s error magnitude and subtract it from the recipient prediction to form a pseudo-future. Re-maximize swap gain for each draw and average.
>
> Three-seed placebo headroom divided by actual headroom was 0.7764 as a ratio of means or 0.7775 as a mean of ratios. Both round to 78%. These are development point ratios under the same window-to-day aggregation.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:24` · `cl234_prereg_drafts_before_cl231_results/NOTE_matched_null_on_main_models.md:11-18` · `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:22-32` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:11-21` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:52-55`

Both 78% summaries are rounded development point ratios, calculated in the two orders specified by CL240.

**25.6 · Specify U32 and the historical placebo.** `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:22-26` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:59-68`


## Packet lines 94–94

> ## Historical nuPlan forecasts · scoring targets

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 96–98

> These are the pre-result forecasts on record. For the two external forecasters, brackets give 80% predictive ranges. The reviewer recorded 0.10 [0.04, 0.25] for N1b. The registration leaves that range’s probability level unspecified.
>
> Score the reviewer and the per-seed forecaster on individual seeds. Score the three-seed-mean forecaster on the arithmetic mean of the three seed points and check its single-seed spread claim separately against 1.3 times the observed mean. Endpoints count as hits and medians receive a deviation only. These targets cannot be pooled into a common hit rate. Nobody supplied an external forecast for N1b or a WOMD noise forecast.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65-82` · `cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:1-3` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:1` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:125`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**25.1 · Anonymize the two external forecast columns.** `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65-82` · `cl327_precheck_round25_26/GATE_RECORD_ROUND25_26_v2.md:26-30`

**25.9 · Limit the 80% attribution to the two external forecasters.** `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:59` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:72-74` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:78-82`


## Packet lines 100–111

> | Quantity | Reviewer, per seed | Per-seed forecaster | Three-seed-mean forecaster |
> |---|---|---|---|
> | ρ, 0.1 m | ≤0.15 | 0.04 [0.012, 0.10] | 0.03 [0.01, 0.08] |
> | ρ, 0.3 m | ≤0.30 | 0.10 [0.035, 0.22] | 0.07 [0.03, 0.15] |
> | ρ, 1.0 m | ≤0.60 | 0.25 [0.10, 0.46] | 0.15 [0.07, 0.28] |
> | ρ, 3.0 m | — | 0.42 [0.19, 0.72] | 0.30 [0.15, 0.50] |
> | ρ nondecreasing across the four points | yes | implicit | implicit |
> | R, 0.01 m | ≥0.95 | 0.99 [0.969, 0.999] | 0.985 [0.96, 0.995] |
> | R, 0.1 m | ≥0.85 | 0.93 [0.83, 0.98] | 0.90 [0.80, 0.96] |
> | Mean within-window Spearman, 0.1 m | ≥0.80 | 0.88 [0.72, 0.96] | 0.80 [0.62, 0.93] |
> | Same-winner share, 0.1 m | — | 0.51 [0.31, 0.70] | 0.55 [0.35, 0.75] |
> | ρ_b, 0.1 m | 0.10 [0.04, 0.25] | unelicited | unelicited |

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65-82` · `cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:1-27` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:1-33`

Forecasts remain historical. WOMD v0.10 supersedes the early draft’s cross-dataset forecast language.

**25.1 · Anonymize the two external forecast columns.** `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65-82` · `cl327_precheck_round25_26/GATE_RECORD_ROUND25_26_v2.md:26-30`


## Packet lines 113–113

> ## What is not known

`cl326_gate_round25_26/GATE_RECORD_ROUND25_26_v1.md:28-33`

Requested section heading.


## Packet lines 115–115

> On nuPlan, none of N1, N1b or N2 has been scored. The expected widths of the ratio bands from 40 vehicle-days are unknown. The available coverage check used independent draws from the nuPlan development distribution for three endpoint contrasts at 95%. It did not establish coverage of the 0.625% percentile tails used by the 98.75% noise bands. On the retrained WOMD evaluation, all noise gains, ratios and band limits are unknown. Independence of the evaluation scenarios is an assumption whose validity has not been established.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:19` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:36` · `cl286_noise_controls_execution/stageA/REPORT_CL286_stageA.md:5-11` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:38-43` · `cl314_interval_coverage_check/COVERAGE_CHECK.json:2-6` · `cl314_interval_coverage_check/COVERAGE_CHECK.json:13-46` · `cl314_interval_coverage_check/coverage_check.py:20-35` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:104-107` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:78`

Unscored status is given in the drafting dispatch and the label-free execution report. Width and tail coverage are limits of the evidence reviewed. CL314 measured 95% endpoint coverage under independent sampling only.


## Packet lines 117–117

> ## Decisions and reply format

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 119–119

> **Search.** At nominal 98.75%, do the two paper sentences follow from their exact all-seed N1/N1b conditions at 0.1 m? For nuPlan and WOMD, retain, revise or remove each sentence. Specify any replacement level, inequalities, method and seed combination, precedence and wording. You may choose numerical reporting alone.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-92` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:29-33`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 121–121

> **Retest.** At that level, do the ordered prerequisites and branches justify each N2 sentence, including the distinction between 0.01 m and 0.1 m? Give the rule you would register for each dataset, including equalities, negative or missing bands, and any replacement level, cutoffs or wording. An identical choice for both datasets may be stated once.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-103` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216-217` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:29-33`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 123–126

> Use at most 900 words. For each choice, give the dataset, choice and exact rule, then your reason in at most five sentences. You may cite an unchanged numbered branch. End with answers to both standing questions.
>
> 1. For each choice, which one fact absent from this packet would most change your answer, and how? If none, say so.
> 2. Which facts did you need and fail to find anywhere in the packet? List every one, or write ‘none’.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:39-53`

The 900-word response budget is an editorial choice. The standing questions and five-sentence limit implement the dispatch.

**25.8 · Leave the paper wording open for judgment.** `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:36` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51`

**26.10 · Disambiguate local notation and allow short replies.** `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51`

## Prior checks retained for the corresponding v3 passages


| v3 lines | Claim checked | Opened original |
|---|---|---|
| [L5](PACKET_ROUND25_v3.md#L5) | Maximization objection and purpose of retest. | `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:15-22` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-43` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:26-29` |
| [L9](PACKET_ROUND25_v3.md#L9)–[L11](PACKET_ROUND25_v3.md#L11) | Tie key, exact equality, abstention, destinations and use by both comparisons. | `cl168_cross_seed_s2_s3/cl168_cross.py:146-147` · `cl168_cross_seed_s2_s3/cl168_cross.py:168-185` · `cl168_cross_seed_s2_s3/cl168_cross.py:223-246` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:56-60` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:119` |
| [L9](PACKET_ROUND25_v3.md#L9)–[L11](PACKET_ROUND25_v3.md#L11) | Earliest stored argmax with any swap. Only its value, not necessarily its row identity, agrees on a positive tie. | `cl131_post_seed2_tools/tools/cl131/scoring.py:122-129` · `cl168_cross_seed_s2_s3/cl168_cross.py:172-177` · `cl168_cross_seed_s2_s3/cl168_cross.py:205-206` |
| [L41](PACKET_ROUND25_v3.md#L41)–[L47](PACKET_ROUND25_v3.md#L47) | Literal instruction covers reporting and disables the readings. | `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:215-217` |
| [L72](PACKET_ROUND25_v3.md#L72) | Wording of the originally requested sentences, distinct from the eventual frozen language. | `cl276_external_view_round17/PACKET_ROUND17_v1.md:26-29` |
| [L74](PACKET_ROUND25_v3.md#L74) | Strict and inclusive comparisons, lack of specified level, one-fifth basis, recovered fraction and below-zero case. | `cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:29-45` |
| [L76](PACKET_ROUND25_v3.md#L76)–[L80](PACKET_ROUND25_v3.md#L80) | Level, pairing, all-seed scope, single-object wording, monotonicity, zero and cap conditions. The final sentences describe the later merger. | `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:37-43` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:47-62` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:79-94` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-103` |
| [L90](PACKET_ROUND25_v3.md#L90)–[L92](PACKET_ROUND25_v3.md#L92) | 0.7764 and 0.7775 give the same nearest whole percent. | `cl240_placebo_truth_and_round2/REPORT_CL240.md:19` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:55` |
| [L115](PACKET_ROUND25_v3.md#L115) | Unscored interventions; the registration specifies a procedure, not an expected width for the 40-day ratios. | `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:36` · `cl286_noise_controls_execution/stageA/REPORT_CL286_stageA.md:5-11` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:38-43` |
| [L115](PACKET_ROUND25_v3.md#L115) | Three 95% endpoint bands under independent resampling; this does not measure the 0.625% tails of the 98.75% noise intervals. | `cl314_interval_coverage_check/coverage_check.py:20-35` · `cl314_interval_coverage_check/COVERAGE_CHECK.json:2-6` · `cl314_interval_coverage_check/COVERAGE_CHECK.json:13-46` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` |
| [L115](PACKET_ROUND25_v3.md#L115) | This is an unread evaluation. Scenario independence is a condition of the inference. | `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:104-107` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:78` |

## Consistency across rounds

Both packets use 5,858 for the cached evaluation inventory before the 30-frame eligibility requirement. The 36,854 training ego records belong to a separate training inventory. The usability gate takes the 95% upper bound of mean paired native Top-1 ADE minus CV ADE over defined draws on the 2,000-row prefix. The new noise and endpoint analyses share 20,000 scenario resamples and use their own missing-draw rules. Noise sentences require all three usable seeds. Pooled endpoint and descriptive readings require at least two. On nuPlan the 40 development vehicle-days span 14 IDs and 34 dates. The four confirmation parameters, development noise ratios and WOMD endpoint or descriptive contrasts have distinct band rules. The 30-frame ADE horizon is separate from the 60-frame nuPlan replay check. Each packet defines its local use of S and identifies the N arms at first mention.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115-117` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:121` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-217` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221-226` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:330` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:19` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93` · `cl268_womd_training_ego_bias/SPEC_CL268_v1_1.md:31` · `cl268_womd_training_ego_bias/REPORT_CL268_STAGE1.md:49-51` · `cl234_prereg_drafts_before_cl231_results/EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md:17-24` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:19` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:48` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:216-225`

## Changed sentences and table labels

Each quoted sentence was checked against the originals listed for its passage. Historical rules retain their elicitation date and population.

**[Line 5](PACKET_ROUND25_v3.md#L5)**

> Noise controls N1 and N1b ask how much of the best legal swap gain can be obtained with just as many position shifts that leave object identities in place.
>
> Noise control N2 asks whether the original winner’s apparent seed-specific advantage survives a small change in the input.
>
> Please judge which of the proposed sentences, if any, addresses each objection.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-46` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:18` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:36` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-104`

**[Line 9](PACKET_ROUND25_v3.md#L9)**

> J is the mean Euclidean displacement error over 30 frames, from +0.1 to +3.0 s, for the trajectory with the highest predicted mode probability.
>
> An exact probability tie takes the lowest mode index.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:8` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:48` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:117`

**[Line 15](PACKET_ROUND25_v3.md#L15)**

> On WOMD the 5,858 cached scenarios are an upper bound before requiring all 30 scored ego frames (21–50) to be valid.
>
> The eligible count is unknown.
>
> Use one window per eligible scenario and weight scenarios equally.

`cl250_womd_eval_ledger_forward/REPORT_CL250.md:9-17` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115-116` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:330`

**[Line 19](PACKET_ROUND25_v3.md#L19)**

> Also report the signed mean over draws and the worst loss max(0, −min gain), averaging within windows first, and the window-equal, average-rank Spearman correlation of P and H on replaceable windows.

`cl286_noise_controls_execution/SPEC_CL286_v0_3.md:163` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:166-167`

**[Line 21](PACKET_ROUND25_v3.md#L21)**

> For U32, each dataset samples 32 distinct candidates uniformly, retains all 14 slots and floors the best gain in each sample at zero before averaging over samples.

`cl155_seed2_posthoc_analyses/cl155_posthoc.py:118-126` · `cl197_womd_probe_stage1/statistics_core.py:43-55` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:28` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221`

**[Line 23](PACKET_ROUND25_v3.md#L23)**

> WOMD reuses the frozen item-5 estimate (100 draws) on the same eligible support and its 95% band on the 2,000-row prefix.

`cl155_seed2_posthoc_analyses/cl155_posthoc.py:118-126` · `cl197_womd_probe_stage1/statistics_core.py:43-55` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:28` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221`

**[Line 27](PACKET_ROUND25_v3.md#L27)**

> Form the retention statistic S_B = [R_B(0.1 m) − T_B]/(1 − T_B).

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93`

**[Line 29](PACKET_ROUND25_v3.md#L29)**

> On nuPlan, average the defined windows within recording, recordings within vehicle-day and eligible days equally.

`cl286_noise_controls_execution/SPEC_CL286_v0_3.md:166-167` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33`

**[Line 33](PACKET_ROUND25_v3.md#L33)**

> On nuPlan, resample vehicle-days within each city with replacement, preserving the development stratum counts of 4 Boston, 23 Las Vegas, 3 Pittsburgh, 6 Singapore and 4 with unverified city.
>
> These 40 vehicle-days span 14 vehicle IDs and 34 dates.
>
> The 98.75% convention originated with four other confirmation parameters.
>
> Its use for noise ratios is descriptive.

`cl182_seed1_scoring_store_b6/REPORT_CL182.md:89` · `cl234_prereg_drafts_before_cl231_results/EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md:17-24` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:121` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `cl168_cross_seed_s2_s3/cl168_cross.py:396-402` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:194-197` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:221-223` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:95-97`

**[Line 37](PACKET_ROUND25_v3.md#L37)**

> On nuPlan, observed H̄′ = 0 fails the frozen self-transfer check.
>
> Stop the affected run, record R for that amplitude and any S depending on it as NA, and report why the seed’s monotonicity cannot be judged.
>
> A zero denominator confined to a resampling draw suppresses only the affected bands.

`cl182_seed1_scoring_store_b6/REPORT_CL182.md:89` · `cl234_prereg_drafts_before_cl231_results/EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md:17-24` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:121` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `cl168_cross_seed_s2_s3/cl168_cross.py:396-402` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:194-197` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:221-223` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:95-97`

**[Line 41](PACKET_ROUND25_v3.md#L41)**

> On WOMD, recompute the addendum’s noise quantities on their own support with resampling multiplicities.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216-217` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:122` · `cl197_womd_probe_stage1/score_and_analyze.py:98` · `cl197_womd_probe_stage1/score_and_analyze.py:115-121` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216`

**[Line 43](PACKET_ROUND25_v3.md#L43)**

> For the WOMD retest, zero observed headroom on either side requires zero self-transfer gain on that side.
>
> Mark its self-transfer ratio and dependent quantities as NA and report other defined quantities.
>
> Any other reconciliation failure stops the run.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216-217` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:122` · `cl197_womd_probe_stage1/score_and_analyze.py:98` · `cl197_womd_probe_stage1/score_and_analyze.py:115-121` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216`

**[Line 45](PACKET_ROUND25_v3.md#L45)**

> The frozen usability gate uses the 2,000-row prefix on scenarios supporting constant-velocity (CV) extrapolation.
>
> A seed passes only if the upper end of the 95% band for mean paired native Top-1 ADE minus CV ADE exists and is strictly below zero.
>
> The gate takes quantiles over defined draws.
>
> If any seed fails, WOMD noise readings are inapplicable and only the passing seeds’ numerical values are reported.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216-217` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:122` · `cl197_womd_probe_stage1/score_and_analyze.py:98` · `cl197_womd_probe_stage1/score_and_analyze.py:115-121` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216`

**[Line 47](PACKET_ROUND25_v3.md#L47)**

> Under the WOMD missing-data rule, report the missing count.
>
> With all three seeds usable, a partially observed predicate can be decided if a known value settles it (one true witness for ‘any’, one false witness for ‘all’).

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216-217` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:122` · `cl197_womd_probe_stage1/score_and_analyze.py:98` · `cl197_womd_probe_stage1/score_and_analyze.py:115-121` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216`

**[Line 53](PACKET_ROUND25_v3.md#L53)**

> **Search at 0.1 m.** Each proposed fraction of H refers to a ratio of population means.
>
> Let [l,u] be each seed’s band for that ratio, separately for each method.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:45-46` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-92`

**[Line 55](PACKET_ROUND25_v3.md#L55)**

> **Retest at 0.1 m.** Each proposed retention sentence is a reading of S_B, with [l,u] its band for that seed.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-103`

**[Line 57](PACKET_ROUND25_v3.md#L57)**

> This N1/N1b replay compares every row of every production batch and records the maximum mode-probability difference.
>
> Before scoring, the design also checks the actual nonzero edits by object, independently reproduces the random vectors, tests the row-key round trip and the scorer on constructed targets, and seals the positive-amplitude predictions.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:13-24` · `cl286_noise_controls_execution/stageA/REPORT_CL286_stageA.md:7-11` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:117`

**[Line 60](PACKET_ROUND25_v3.md#L60)**

> The cutoff includes a lower bound of exactly one half.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:98-100`

**[Line 62](PACKET_ROUND25_v3.md#L62)**

> The registration gives no sufficiency cutoff at 0.01 m for that wording.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-103`

**[Line 70](PACKET_ROUND25_v3.md#L70)**

> Round 17 gave 31 as the median candidate count on replaceable windows, and both proposals used it.
>
> The measured median on those windows is 38.
>
> The question described the placebo as another matched window’s future.
>
> The implemented placebo uses a scaled donor residual to construct a future for the recipient.

`cl276_external_view_round17/PACKET_ROUND17_v1.md:8` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:17` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:24` · `cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:12` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:13` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:74` · `cl248_forward_information/REPORT_CL248.md:248` · `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:22-26`

**[Line 78](PACKET_ROUND25_v3.md#L78)**

> It assumed R and T shared a numerical denominator and treated any wholly negative S band as grounds to withdraw the shared-part claim.
>
> The frozen calculations use perturbed target headroom for R and original target headroom for the transfers in T.
>
> In that branch the frozen rule reports only that R is below T and calls for investigation.
>
> Proposal 2 also required unit retention on zero replay and allowed interval uncertainty in comparing the two amplitudes.

`cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:49-62` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-103`

**[Line 90](PACKET_ROUND25_v3.md#L90)**

> For each recipient, donors came from the same seed, another day and the same initial-speed tier (< 0.5, 0.5 to < 5, or ≥ 5 m/s).
>
> Among donors with positive native error, use the 20 nearest native-error ranks.
>
> Draw 20 times with replacement.
>
> Scale each donor residual to the recipient’s error magnitude and subtract it from the recipient prediction to form a pseudo-future.
>
> Re-maximize swap gain for each draw and average.

`cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:22-26` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:59-68`

**[Line 96](PACKET_ROUND25_v3.md#L96)**

> For the two external forecasters, brackets give 80% predictive ranges.
>
> The reviewer recorded 0.10 [0.04, 0.25] for N1b.
>
> The registration leaves that range’s probability level unspecified.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65-82` · `cl327_precheck_round25_26/GATE_RECORD_ROUND25_26_v2.md:26-30` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:59` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:72-74` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:78-82`

**[Line 98](PACKET_ROUND25_v3.md#L98)**

> Score the reviewer and the per-seed forecaster on individual seeds.
>
> Score the three-seed-mean forecaster on the arithmetic mean of the three seed points and check its single-seed spread claim separately against 1.3 times the observed mean.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65-82` · `cl327_precheck_round25_26/GATE_RECORD_ROUND25_26_v2.md:26-30` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:59` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:72-74` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:78-82`

**[Line 100](PACKET_ROUND25_v3.md#L100)**

> | Quantity | Reviewer, per seed | Per-seed forecaster | Three-seed-mean forecaster |

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65-82` · `cl327_precheck_round25_26/GATE_RECORD_ROUND25_26_v2.md:26-30`

**[Line 123](PACKET_ROUND25_v3.md#L123)**

> You may cite an unchanged numbered branch.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:36` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51`

**[Line 125](PACKET_ROUND25_v3.md#L125)**

> If none, say so.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51`
