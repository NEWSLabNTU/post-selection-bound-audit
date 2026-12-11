# Round 25 consistency check

Each entry gives the packet line(s), exact passage, opened original(s) and amendment status. English rule sentences are translations. Candidate rules and response limits are questions or drafting instructions.

## Packet lines 1–1

> # Consultation round 25 · When can a noise control support a paper sentence?

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:29-33`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 3–3

> Please decide whether the sentences below follow from their exact cutoffs and uncertainty bands. Give a judgment for each dataset. The nuPlan rules are frozen, but the noise-control labels have yet to be read and a new addendum can still change the readings before that read. No WOMD evaluation labels have been read. The current WOMD addendum is draft v0.10. The status quo identifies what would be applied today. The scientific choices are open in this consultation.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:17-19` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:29-33` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:11` · `cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:3-13` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113-115`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 5–5

> ## Measurements and denominators


Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 7–7

> The predictor forecasts the ego vehicle. Let J be its average displacement error over scored frames for the trajectory with highest predicted mode probability. Gains are error reductions in millimetres. S0 denotes the native input. A legal swap removes one occupied non-ego object, compacts the others and places an outside candidate in the last occupied slot. With L outside candidates there are 14L swaps on a replaceable window. D(a) = J(S0) − J(a). The hindsight winner maximizes D, abstains if its maximum is ≤ 0 and breaks positive ties by earliest ledger order. H is the best gain including abstention at zero. H concerns a single legal swap selected with knowledge of the future.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:94-100` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:309` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:17-22` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:28-33` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-46` · `cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:67`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 9–9

> An overbar means the registered population average. On nuPlan these are the three final checkpoints, with 2,915 development windows across 40 vehicle-days, including 2,455 candidate-bearing windows. Average windows within recording, recordings within vehicle-day, then weight days equally. On WOMD use one window per eligible scenario and weight scenarios equally. Nonreplaceable windows contribute zero to search gains, headroom and worst loss. An observed change in native error is measured on every scorable window, even when L = 0.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:22` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:32-33` · `cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13-25` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:56-63` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113-116`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 11–11

> **N1 and N1b.** A shift translates all valid historical positions of an object by one vector in the plane. Ego, velocity, heading, other attributes, masks and invalid frames stay fixed. For δ = 0.1, 0.3, 1.0 and 3.0 m, N1 draws L uniform directions for each occupied non-ego slot. N1b makes the same 14L draws per replaceable window, each time shifting all 14 objects by δ in independent directions. Directions for a draw are shared across checkpoints. N1 searches only 14 circles. N1b has √14 times N1’s joint displacement norm at the same δ. Search count alone cannot distinguish more directions from more total displacement.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:28-30` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-43`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 13–13

> Per window, P is the larger of zero and the best improvement over native error across draws. Per seed, ρ = P̄/H̄ and ρ_b = P̄_b/H̄ use that seed’s original swap headroom on exactly the same population. Also report the signed mean over draws and the worst loss max(0, −min gain), averaging within windows first, and the cross-window rank correlation of P and H on replaceable windows. Larger δ values describe the curve. Only 0.1 m enters the sentences. Its interpretation as tracking or annotation scale is an unvalidated order-of-magnitude judgment.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:39-49` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:88-92` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:113-115`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 15–15

> A companion display restricts to L ≥ 32. N1 takes the first 32 draws in each slot, N1b the first 448 in sequence, each with a zero floor on its window maximum. U32 averages best swaps over repeated uniform samples of 32 distinct candidates retaining all 14 slots. nuPlan uses the delivered 200-draw quantity on 1,445 windows over 40 days. WOMD uses its registered 100-draw version including abstention on the same eligible support. The WOMD draft binds the inherited floor placement to its implementation. This display has no paper-sentence cutoff.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md:7-15` · `cl155_seed2_posthoc_analyses/REPORT_CL155.md:78-93` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:49` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:118`

The erratum corrects the nuPlan source table. Addendum 04 specifies the separately inherited WOMD display.

## Packet lines 17–17

> **N2.** At ε = 0.01 and 0.1 m, independently shift every occupied non-ego object and every outside candidate once per window and amplitude. Keep each object’s vector fixed across actions and seeds. Recompute the native, deletion and swap actions. Use the perturbed input’s own native error to define D′(a) = J(S0′) − J(a′) and H′ = max(0, max swap D′). Score the original winner on this perturbed ledger. Its signed gain can be negative. A source abstention contributes zero. R(ε) divides the population mean of those gains by H̄′, the perturbed headroom of that seed.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:29-33` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:53-61` · `cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13-25` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:119-122`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 19–19

> For an ordinary transfer A → B, score A’s winner on B’s original input relative to B’s native error and divide its signed population mean by B’s original H̄. Average the two incoming ratios to get T_B. Form S_B = [R_B(0.1 m) − T_B]/(1 − T_B). Each ratio uses its own destination denominator. The bookkeeping sensitive ≈ 1 − R, shared ≈ T, and stable seed-specific ≈ R − T compares different target ledgers. N2 does not score another seed’s winner on the perturbed target. The components have no identified additive or causal interpretation.

`cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13-25` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-104` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:119-122`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 21–21

> N2 also reports the window-equal, average-rank Spearman correlation of H with H′ on L ≥ 1, and the mean within-window Spearman correlation of D with D′ across legal swaps. Exclude and count undefined correlations when there are fewer than two actions or either side is constant, then aggregate over defined support. Same-winner agreement divides the count of identical non-abstaining actions by all replaceable windows. Both-abstain contributes only to its denominator. Mean absolute native-error change uses paired |J(S0′) − J(S0)|.

`cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13-31` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:57-61`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 23–23

> ## What a band measures


Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 25–25

> On nuPlan, resample vehicle-days within each city with replacement, preserving city counts. Means have nominal 98.75% studentized day-level bands. The ratios ρ, ρ_b, R, T and S use the same 10,000 stratified draws (seed 20261021), with paired window keys and identical day multiplicities. Recompute every numerator, denominator, incoming ratio, T and S inside each draw. For ratio bands use linear percentile endpoints 0.00625 and 0.99375. A zero denominator, including T = 1 for S, makes the affected point or draw undefined. One undefined required draw makes its band NA. An undefined band cannot qualify that seed for a threshold. The three-seed arithmetic mean is a point display.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-96` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:38-43`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 27–27

> On WOMD, the lead specified nominal 98.75% for each seed’s noise means and ratios on 19 November 2026. Use percentile bands for both, with the same tail probabilities and interpolation. Sample eligible scenarios with replacement in one shared 20,000-row matrix across seeds, quantities and levels. Its first 2,000 rows reproduce the frozen matrix. This explicitly amends the noise registration’s 2,000 draws for WOMD; that section did not specify a WOMD level. Each tail now draws on about 125 rows instead of 12.5. This aligns nominal levels across datasets. It supplies no WOMD familywise guarantee or equal effective precision. Uncertainty is conditional on the fitted checkpoints and the scenario-independence assumption.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:110-114` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:220-225` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:78` · `cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:9-13`

v0.10 implements the lead’s level ruling and the extension of the frozen matrix.

## Packet lines 29–29

> Recompute quantities on their own support with resampling multiplicities. An empty required support or nonfinite component invalidates that draw and hence its band. Preserve a finite point even if the band is NA. If original H̄ = 0 and H̄′ > 0, R = 0. If H̄′ = 0, R is NA. If either incoming transfer is missing, T and S are NA. If any seed fails the frozen usability comparison with constant-velocity extrapolation, WOMD noise readings are inapplicable and only passing seeds’ numbers are interpreted. With all seeds usable, a partially observed predicate can be decided if a known value settles it (one true witness for ‘any’, one false witness for ‘all’). Stop at the first undecidable predicate and report numbers only. A missing input does not license a later branch.

`cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:65-71` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:122` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:212-217`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 31–31

> WOMD gives per-seed bands to the mean gains and losses, native-error change, mean within-window correlation and exclusion count, same-winner fraction, matched-count means and the ratios. Across-window correlations and arithmetic means across seeds are point displays. U32 inherits its original reporting rule. Ordinary cross-seed item 7 uses its frozen 2,000 rows with a 95% main band and a 98.75% auxiliary alignment band for means, and point ratios. The endpoints use marginal 95% bands and separate readings. Neither convention changes the registered noise cutoffs. On identical rows wider percentile bands make lower-bound success, upper caps and wholly negative bands harder to establish. They can make zero inclusion easier, so the compound weak-retention branch has no single width direction.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:119-121` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221-228`

Level comparisons are algebraic consequences of nested quantiles. v0.10 states separate conventions.

## Packet lines 33–33

> ## Current paper readings · apply in order


Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 35–35

> **Search at 0.1 m.** Let [l,u] be each seed’s ratio band, separately for each method. First, if either method has l > 0.50 for all three seeds, write *More than half of H can be obtained by maximizing over 0.1 m translations*, naming each qualifying method. Otherwise, if both methods have u ≤ 0.20 for all three seeds, write *With the same number of tries, 0.1 m translations of one object or all objects together obtain only a small fraction of H*. Otherwise report both methods’ numbers only. The wording is specific to amplitude and intervention.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-92`

English rendering of frozen §5. The first check has priority even when the other method is low.

## Packet lines 37–44

> **Retest at 0.1 m.** Here [l,u] is the band for each S_B. In order:
> 
> 1. Require bitwise agreement for zero-amplitude N2 replay of every action in its original batch, and R(0.01 m) ≥ R(0.1 m) in the point estimates of every seed. On failure stop, report and investigate. Zero-amplitude N1/N1b uses byte-identical inputs and a changed-batch prediction check, identical Top-1 and maximum trajectory-coordinate difference ≤ 0.001 m. Differences > 0.0001 m require investigation. WOMD checks six modes through 30 frames, nuPlan through 60.
> 2. If **any** seed has u < 0, say only that its R is below T and investigate. This exception takes priority over concordance.
> 3. If **all three** have l ≥ 0.80, write *At the interval lower bounds, each seed retains at least 80% of its seed-specific part under a 0.1 m input perturbation*.
> 4. Otherwise if **all three** have l ≥ 0.50, write *Most of the seed-specific part is stable under a 0.1 m input perturbation*.
> 5. Otherwise if **all three** bands contain zero and have u ≤ 0.20, write *The seed-specific part cannot be distinguished from changes induced by a 0.1 m input perturbation*. Zero and the cap are inclusive.
> 6. Otherwise report S_B numerically. Reserve wording about ‘numerical accident’ for evidence at 0.01 m. The 0.1 m reading alone cannot support it.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-104` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:15-24` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:117` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216-217`

Addendum 01 replaces the original N1/N1b bitwise prediction replay only. N2 retains bitwise replay. Numbering here is equivalent to frozen steps 0–5.

## Packet lines 46–46

> ## How these cutoffs entered the registration


Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 48–48

> The first draft used an N1 upper bound ≤ 0.25 for ‘small’ and a point estimate ≥ 0.50 for ‘more than half’. Its N2 comparison was qualitative. The next draft used R(0.1 m) ≥ 0.85 for stability or R ≤ T + 0.10 for indistinguishability, otherwise numbers only. It already specified city-stratified 98.75% bands, paired ratio draws and agreement of all three seeds for paper wording. The lead requested outside specifications because the 0.10 allowance lacked a basis. The round-17 question supplied headroom, transfer and search premises, asked for exhaustive, nonoverlapping point or interval conditions including R below T, and asked about possible single-object search bias. It did not give the existing cutoffs, the interval level, the full resampling procedure or the all-seed sentence rule.

`cl236_followup_registration_drafts/NOISE_CONTROLS_REGISTRATION_v0_1_DRAFT.md:68-75` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_2_DRAFT.md:25` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_2_DRAFT.md:66-82` · `cl275_noise_controls_v0_2/RULINGS_2026-11-18_1242_1322_noise_controls.md:5-9` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:7-37`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 50–50

> Two rule specifications fed the merger. Codex specified u ≤ 0.20 and l > 0.50 for N1, with no level stated. For S it specified l ≥ 0.80 or u ≤ 0.20, allowing a wholly negative band in the low branch. Fable specified paired 95% day-percentile bands, those same N1 boundaries on every seed, and for S an all-seed l ≥ 0.50 or l ≤ 0 with u ≤ 0.25. It separately flagged any wholly negative band, required unit retention on zero replay and allowed interval uncertainty in comparing the two amplitudes. These were proposals about the original single-object design. The merged draft added N1b, used both lower cutoffs for different N2 sentences, combined a zero check with the tighter 0.20 cap, and used point monotonicity at the registered level.

`cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:29-45` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:35-62` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v0_3_DRAFT.md:79-94` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-103`

Origin exception only. The specifications are superseded by the ordered frozen rule.

## Packet lines 52–52

> On 18 November 2026 the lead approved the matched-count display at 12:42 and N1b and the merged cutoffs at 13:22 (UTC+8). Independent review identified conflicting branches if one method was high and the other low, overlap with wholly negative S bands, undefined denominators and wording that could claim complete retention from a lower bound below one. The revision ordered the tests, specified the paired ratio calculation and narrowed the wording without changing the numerical cutoffs. The lead authorized freezing at 13:52 and v1.0 froze at 13:54, before either experiment. The later WOMD level ruling addressed alignment and resampling resolution. The original threshold elicitation did not test the merged sentences under these two actual procedures.

`cl275_noise_controls_v0_2/RULINGS_2026-11-18_1242_1322_noise_controls.md:5-20` · `cl277_codex_review_noise_controls_v0_3/REVIEW_CODEX_NOISE_CONTROLS_v0_3.md:15-25` · `cl275_noise_controls_v0_2/AMENDMENT_02_NOISE_CONTROLS.md:13-21` · `cl275_noise_controls_v0_2/RULINGS_2026-11-18_1352_noise_controls_freeze.md:5-13` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:7-13` · `cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:7-11` · `cl276_external_view_round17/PACKET_ROUND17_v1.md:28-37`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 54–54

> ## Scale evidence available before the threshold consultation


Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 56–56

> On the nuPlan development windows described above, the three day-equal H̄ values were 57.35, 63.99 and 70.35 mm. The median full-forward counts including S0 were 435 overall and 533 on replaceable windows, implying median L of 31 overall and 38 on that subset via (count − 1)/14. On the 2,455 replaceable seed-one windows, the best-to-runner-up swap gap had quartiles 0.057 and 2.718 mm and median 0.499 mm. Day-equal legal deletion headroom on all windows was 27.71 and 32.27 mm on seeds one and two. These are development summaries. The registered means use nominal 98.75% city-stratified studentized day bands; the action counts and gap quartiles describe their window distributions.

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:58-63` · `cl248_forward_information/REPORT_CL248.md:247-248` · `cl182_seed1_scoring_store_b6/REPORT_CL182.md:110-115` · `cl182_seed1_scoring_store_b6/REPORT_CL182.md:875-879` · `cl152_seed2_oracle_descriptives/REPORT_CL152.md:38-44` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:41` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:259`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 58–58

> Across the three seed pairs, window-level H correlations were about 0.82–0.85, mean within-window D correlations 0.18–0.28 and identical non-abstaining winners 6.7–8.7% of replaceable windows. The six directed transfer ratios ranged from about 0.50 to 0.58. Averaging the two incoming ratios for each target gives T ≈ 0.556, 0.545, 0.514 in seed order. These correlations, fractions and ratios are point summaries with the supports above. A separate slot-writeback check found zero Top-1 mode changes among 69,776 swaps on 100 seed-two windows. That intervention changed how slots were written, whereas jitter changes positions.

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:40` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:47` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:58-69` · `cl168_cross_seed_s2_s3/PROMPT_CL168_cross_seed_s2_s3.md:13-31` · `cl137_inplace_equivalence/REPORT_CL137.md:7-12` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:94-98` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:259`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 60–60

> An earlier small-model matched search ranged from 1% to 14% of swap gain and did not calibrate the main models by amplitude. In a different nuPlan placebo, the native prediction stayed fixed. A same-speed-tier donor residual from another day was drawn among the 20 nearest native-error ranks, scaled to the recipient’s error magnitude and subtracted from the recipient prediction to form a pseudo-future. Re-maximize swap gain for each of 20 draws and average. Three-seed placebo headroom divided by actual headroom was 0.7764 as a ratio of means or 0.7775 as a mean of ratios. These are development point ratios under the same window-to-day aggregation.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:24` · `cl234_prereg_drafts_before_cl231_results/NOTE_matched_null_on_main_models.md:11-18` · `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:22-32` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:11-21` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:52-55`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 62–62

> ## Historical nuPlan forecasts · scoring targets


Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 64–64

> These are the pre-result forecasts on record. Brackets after a median denote an 80% predictive range, distinct from a resampling band. The reviewer’s and Codex’s entries are scored per seed. Fable’s are scored on the arithmetic mean of the three seed points, with its single-seed spread claim checked separately against 1.3 times the observed mean. Endpoints count as hits and medians receive a deviation only. These targets cannot be pooled into a common hit rate. Nobody supplied an external forecast for N1b or a WOMD noise forecast.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:65-82` · `cl276_external_view_round17/response_codex/RESPONSE_ROUND17.md:1-3` · `cl276_external_view_round17/response_fable52/RESPONSE_ROUND17.md:1` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:125`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 66–77

> | Quantity | Reviewer, per seed | Codex, per seed | Fable, three-seed mean |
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

## Packet lines 79–79

> ## Decisions and reply format


Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 81–81

> **Search.** At nominal 98.75%, do the two paper sentences follow from their exact all-seed N1/N1b conditions at 0.1 m? For nuPlan and WOMD, retain, revise or remove each sentence. Specify any replacement level, inequalities, method and seed combination, precedence and wording. You may choose numerical reporting alone.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:86-92` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:29-33`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 83–83

> **Retest.** At that level, do the ordered prerequisites and branches justify each N2 sentence, including the distinction between 0.01 m and 0.1 m? Give the rule you would register for each dataset, including equalities, negative or missing bands, and any replacement level, cutoffs or wording. An identical choice for both datasets may be stated once.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93-103` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:216-217` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:29-33`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

## Packet lines 85–88

> Use at most 900 words. For each choice, give the dataset, choice and exact rule, then your reason in at most five sentences. End with answers to both standing questions.
> 
> 1. For each choice, which one fact absent from this packet would most change your answer, and how?
> 2. Which facts did you need and fail to find anywhere in the packet? List every one, or write ‘none’.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:39-53`

The 900-word response budget is an editorial choice. The standing questions and five-sentence limit implement the dispatch.
