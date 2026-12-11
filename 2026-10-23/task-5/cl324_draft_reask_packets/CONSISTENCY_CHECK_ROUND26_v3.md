# Round 26 · consistency check for v3

Each entry reproduces the packet passage and cites the original at one-based file lines. Each revised passage includes the sources for its v3 changes.

## Packet lines 1–1

> # Consultation round 26 · What should the two replication designs measure?

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:34-42`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 3–3

> Four decisions are open for review before evaluation. Please choose the baseline for a WOMD selection policy, the order of the WOMD endpoints, the order and interpretation of the separate nuPlan held-out endpoints, and the band level for two WOMD descriptive readings. The current choices below identify the draft that would be used today. No WOMD evaluation labels have been read. The frozen WOMD training registration originally excluded a policy stage. Addendum 04 v0.10 proposes cross-validation within the evaluation scenarios for this extension. nuPlan instead has a one-shot confirmation split for a policy fixed on development.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:11-14` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:104-109` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:7-10` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:34-42`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 5–5

> ## The policies and their baselines

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 7–7

> AutoBot forecasts ego motion. The outcome is the reduction in average displacement error (ADE) of the highest-probability trajectory over the first three seconds, in mm. Positive gain means smaller error. S0 is the native prediction. Write e = predicted native trajectory − observed future. A correction subtracts a trajectory-valued bias estimate from S0. With bias table T the residual is r = e − T. The selector and one-forward correction learn to predict this residual. An abstention or a window without an outside swap candidate contributes zero incremental gain above calibration and retains the calibrated baseline’s total gain.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:8` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:309` · `cl254_training_split_bias/SPEC_CL254_v1_1.md:35-38` · `cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:11-16` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:161-169` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:19-25`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 9–11

> **C-train.** For each retrained checkpoint, use its errors on training ego records, weighted equally. The draft preceding the original question already had two speed gates. Fit only on training records with initial speed v₀ ≥ 0.5 m/s, including when computing the nine decile cuts. In each speed decile take the framewise, componentwise median error. At evaluation, apply the matched correction only when v₀ ≥ 0.5 m/s; slower windows keep S0. The current draft uses linearly interpolated cuts, counts cuts ≤ v₀ for assignment, and stops on a layer with fewer than five training records or a nonfinite value. C-train is estimated without evaluation labels. W3 measures its gain over S0.
>
> The label-free WOMD training inventory found 36,854 ego records across 48,379 scenarios, at most one per scenario. This count precedes the history, future-validity, constant-velocity and speed requirements for the fit. The number qualifying in each fitted decile is unknown.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:35-48` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_3_SKELETON.md:46-53` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:151-161` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:249-252`

Both gates precede round 16. Later drafts make cut assignment and invalid-table handling explicit.

**26.2 · Identify the training populations.** `cl268_womd_training_ego_bias/REPORT_CL268_STAGE1.md:45-53` · `cl268_womd_training_ego_bias/SPEC_CL268_v1_1.md:31-33` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:153-159` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:328` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:342` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:153-157`


## Packet lines 13–13

> **C-eval.** Use all initial speeds. Split by scenario into five deterministic folds. For each exclusion set K, fit the decile cuts and median errors on replaceable evaluation windows outside K, then apply the table to all windows being evaluated. An empty decile falls back to a median from the same training subset in the speed tier v₀ < 0.5, 0.5 ≤ v₀ < 5, or v₀ ≥ 5 m/s. Even a slow window receives a lookup. If both levels are empty or a required value is nonfinite, stop, including on windows where the policy would abstain. This is the analogue of nuPlan’s development-fold C-med calibration.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:39-44` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:157-161` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:7-11` · `cl300_codex_review_cl298_and_addendum04/REVIEW_CODEX_ADDENDUM04_v0_4.md:17`

v0.5 corrected the double-empty fallback that v0.4 had described as zero correction.


## Packet lines 15–15

> **Residual fitting matters for W1.** For outer test fold a, use T excluding a on that fold. To train its ridge model on a window from fold g, use r = e − T excluding {a,g}. For inner validation fold b, the held-out residual uses T excluding {a,b}; the training residual on g uses T excluding {a,b,g}. Ridge features are standardized on their own training windows. Fit the residual trajectory on candidate-bearing windows. Choose each policy’s parameters on inner held-out gains, including zeros for non-actions, then score the outer fold. Under C-train the same fixed external table defines r at every nesting level; under S0 use r = e. In either case the ridge and tuning still use labelled other evaluation folds. A different baseline calls for a different fitted policy, so subtraction between two already fitted totals cannot answer the alternative W1.

`cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:7-25` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:46-54` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_3_SKELETON.md:55-63` · `cl267_external_view_round16/PACKET_ROUND16_v1.md:49-55` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:159-180`

The alternative residual definitions follow from substituting the historical baseline options into r = e − T.


## Packet lines 17–19

> **Selection policy S and one-forward correction N6.** S means S(F0). Its 36 features are available from history and one native forward. Set the pseudo-target to S0 − λr̂, where r̂ is the ridge-predicted residual. Score each legal single swap by native ADE to that target minus swap ADE to it. Among swaps take the first maximum in ledger order. Act only if its finite score exceeds the tuned threshold τ. A negative maximum can clear a lower threshold. Its realized gain uses the actual residual only for scoring. Each replaceable window has 14L swaps for L outside candidates. The median full search on nuPlan used 435 forwards overall, including the native forward.
>
> N6 needs one forward. Within each speed decile, training residuals define an uncentered first principal axis and median residual magnitude. N6 takes a fixed multiple of that magnitude along the sign of the predicted residual’s projection on the unit-mean-frame-norm axis. It gates on the absolute projection. A missing axis or zero projection forces abstention. S and N6 tune their own ridge, scale or step, and gate in the nested folds.

`cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:13-23` · `cl248_forward_information/REPORT_CL248.md:247-248` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:169-188` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:43-61`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.10 · Disambiguate local notation and allow short replies.** `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:165-176` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188-190`

**26.3 · Define the selector’s action set and score.** `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:21-23` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188`


## Packet lines 21–21

> ## 1 · Which baseline answers the WOMD selection question?

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 23–23

> The relevant nuPlan evidence comes from three checkpoints on 2,915 development windows over 40 vehicle-days. Unless stated otherwise, gains here and below are three-seed arithmetic means: average windows within recording, recordings within day and days equally. Paired gains are formed on the same windows, and the nominal 98.75% city-stratified studentized day bands use the per-day three-seed averages. For incremental policies, retain all eligible windows and zero-extend abstentions and nonreplaceable windows. nuPlan Δ was fixed at 1% of three-seed mean native error, 3.18523 mm. Development choices reused these days.

`cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:11-16` · `cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:10-16` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:17-25` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:409` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:58-63`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 25–25

> The training column below uses CL254’s all-speed decile table, fitted separately for each seed on 51,814 training ego records and applied to all development windows. CL254 also measured a three-tier fit. A separate measured table was fit on other development folds. Training targets passed a whole-clip motion filter (at least 2 m of path, using future motion). Evaluation ego windows could be exempt. Low initial speed and filter failure are distinct: 4,585 training records started below 0.5 m/s. Of 966 low-speed development egos, 185 passed and 781 were exempt. The full split was 2,132 pass and 783 exempt. The motion filter cannot be used as a decision-time gate. The WOMD training conversion uses that same filter branch.

`cl254_training_split_bias/SPEC_CL254_v1_1.md:19-33` · `cl254_training_split_bias/SPEC_CL254_v1_1.md:63-70` · `cl254_training_split_bias/REPORT_CL254.md:12-17` · `cl254_training_split_bias/REPORT_CL254.md:124-129` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md:7`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.2 · Identify the training populations.** `cl254_training_split_bias/SPEC_CL254_v1_1.md:65-70` · `cl254_training_split_bias/REPORT_CL254.md:22-27`


## Packet lines 27–32

> | Initial speed and motion filter | Windows, pass / exempt | All-speed training fit, mm | Development-fold fit, mm |
> |---|---:|---:|---:|
> | Low, v₀ < 0.5 m/s | 185 / 781 | +0.46 / −32.75 | +0.63 / −0.42 |
> | Middle, 0.5 ≤ v₀ < 5 m/s | 696 / 2 | +3.02 / −0.07 | +2.84 / −0.04 |
> | High, v₀ ≥ 5 m/s | 1,251 / 0 | +11.00 / 0.00 | +10.65 / 0.00 |
> | All windows, measured total [nominal band] | 2,132 / 783 | −18.34 [−26.03, −10.66] | +13.66 [7.29, 20.02] |

`cl254_training_split_bias/REPORT_CL254.md:17-52` · `cl254_training_split_bias/REPORT_CL254.md:124-129` · `cl254_training_split_bias/SPEC_CL254_v1_1.md:30-33` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:9`

Each number in a pair follows the header’s pass / exempt order. The six counts sum to 2,915; the zero high-speed exempt contribution has zero support.


## Packet lines 34–34

> The counts give each cell’s raw support. The gains are each cell’s contribution to the all-window mean. To calculate it, set gains outside the cell to zero and keep the full aggregation denominator. Each window in recording r on day d has weight 1/(40 × recordings on day d × windows in recording r). The cell weight is the sum of those window weights. The counts alone do not give the six day-weighted shares.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71` · `cl254_training_split_bias/REPORT_CL254.md:33-52` · `cl254_training_split_bias/REPORT_CL254.md:124-129` · `cl254_training_split_bias/SPEC_CL254_v1_1.md:72-76` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:16-20`

Weight formula follows from the registered nested means. CL254 tabulates counts and zero-extended contributions; numerical cell weights are not tabulated there.


## Packet lines 36–36

> The +14.48 mm pass subtotal includes the low-speed passing contribution. The frequently cited +13.95 mm is **post hoc arithmetic**: 3.02 − 0.07 + 11.00 + 0.00 after zeroing both low-speed cells of the all-speed training fit. It has no corresponding measured band. Restricting the fitting records before computing deciles also changes the cuts and the medians. Neither +13.95 nor the −32.75 cell measures the draft’s doubly gated policy. The reported error ratio 0.9274 was 403.72 / 435.30 mm, window-weighted high-speed training versus high-speed filter-passing development, averaged over the three seeds. It does not compare the full populations. The high-speed longitudinal error at three seconds in training was 0.9392 of its filter-passing development counterpart.

`cl254_training_split_bias/REPORT_CL254.md:33-65` · `cl254_training_split_bias/REPORT_CL254.md:87-97` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:37-42` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:66-68`

The arithmetic is reconstructed from the published contributions. Gated refitting was not measured by CL254.


## Packet lines 38–38

> On the same development population, S over development-fold C-med gained +7.62 [4.74, 10.50] mm. That result measures selection after local calibration. C-train would ask how much selection adds after training-only calibration, including any residual speed-calibration mismatch the ridge can learn through v₀. S0 would ask how much the policy can recover without the table. There is no measured W1 for these alternative residual fits in the cited comparison. The lead initially accepted C-train at 11:46 on 18 November, then confirmed C-eval at 12:02 before the CL259 result. Current v0.10 keeps C-train for W3 and reports C-eval − C-train separately. Training-side error and displacement values are sealed until addendum freeze.

`cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:392-399` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_3_SKELETON.md:55-63` · `cl265_womd_addendum04/RULINGS_2026-11-18_1146_addendum04_four_items.md:12-17` · `cl265_womd_addendum04/RULINGS_2026-11-18_1202_baseline_and_sealing.md:9-16` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:159-165` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:226`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 40–40

> **Choice 1.** Which W1 would you register for the intended replication: S trained and evaluated relative to C-eval, C-train, or S0? Name the target comparison and what a positive result would support. If changing W1, identify the new scientific claim, specify the corresponding fit of S and explain how you would label W2, W4 and the additive identity below. Treat the W3 gates as given.

`cl267_external_view_round16/PACKET_ROUND16_v1.md:49-55` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:35-54` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:245-254` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:34-38`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.8 · Preserve the original forecast events and the Choice 4 policies.** `cl267_external_view_round16/PACKET_ROUND16_v1.md:51-59` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:159` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188` · `cl328_gate_after_precheck/GATE_RECORD_AFTER_PRECHECK.md:24-25`


## Packet lines 42–42

> ## 2 · Which WOMD endpoint should lead?

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 44–52

> The planned evaluation uses retrained checkpoints, one window per eligible scenario, equal scenario weights and nested fitting on other evaluation scenarios. There is no additional sealed WOMD confirmation set.
>
> The original inventory contained 5,867 scenarios. Nine failed native preprocessing, leaving 5,858 cached scenarios before the future-validity filter. Scoring requires all 30 ego frames 21–50 to be valid. Among otherwise future-valid scenarios before native exclusions, native failures may number at most 1% of that population, rounded down.
>
> For each seed, the frozen usability gate uses the 2,000-row prefix on scenarios supporting constant-velocity (CV) extrapolation. A seed passes only if the upper end of the 95% band for mean paired native Top-1 ADE minus CV ADE exists and is strictly below zero. The gate takes quantiles over defined draws.
>
> Average passing seeds within each scenario first. Use three if all pass, two if two pass and label this throughout. With one passing seed report its numbers only; with none report gate outcomes only. Below two, combined values, Δ_W and endpoint states are unavailable. Failed seeds’ error quantities are archived.
>
> At v0.10 two checkpoints had finished training and the third was still training. The draft requires freeze and timestamp before the first evaluation-truth read. The eventual eligible count, pass counts and retrained error scale are unknown. An earlier probe used nuPlan-trained checkpoints on WOMD shards disjoint from the retrained evaluation shards and examined hindsight swap headroom relative to native error. It did not measure these retrained policies’ gains. Neither that probe nor the available scenario count establishes the precision of a WOMD policy contrast or gives the precision of the nuPlan held-out comparison.

`cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:49` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:58` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:65-71` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:104-108` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:159-169` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-218` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:106-108` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115-116` · `cl197_womd_probe_stage1/REPORT_CL197.md:7-9` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:9` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:48` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:77` · `cl197_womd_probe_stage1/REPORT_CL197.md:136-140` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:233-239`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.1 · Correct the inventory, eligibility and passer definition.** `cl250_womd_eval_ledger_forward/REPORT_CL250.md:9-17` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:18-20` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl197_womd_probe_stage1/score_and_analyze.py:98` · `cl197_womd_probe_stage1/score_and_analyze.py:118-121` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-218` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:330` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:48-49` · `cl197_womd_probe_stage1/REPORT_CL197.md:7` · `cl197_womd_probe_stage1/REPORT_CL197.md:136-140` · `cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md:1` · `cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md:9`


## Packet lines 54–56

> Δ_W is 1% of the equal-scenario mean native Top-1 ADE, averaged over passing seeds on the final evaluation set. Compute it after all gates and fix it before computing endpoint bands and states. The draft uses marginal 95% percentile bands (0.025, 0.975, linear interpolation) on a shared matrix of 20,000 scenario resamples, with the frozen 2,000 rows as its exact prefix. Pair arms, seeds and contrasts in every row.
>
> Each resample reweights the stored paired scenario gains. Calibration, ridge models, axes, gates and donor selections stay fixed. The bands therefore quantify variation in the mean of those computed gains under scenario independence. Overlapping training folds and, for M2, reuse of donors can link different scenarios’ gains. The bands omit refitting variation and uncertainty in Δ_W. An empty required support or nonfinite component in any required draw makes the band unavailable. Preserve finite points. The frozen base analyses keep their own prefix and missing-value convention.

`cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:78` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-215` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:220-231`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.6 · Describe the donor pool and what each resample reweights.** `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:159-160` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:169` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:190-194` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-211` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221-226` · `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:16` · `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:19`


## Packet lines 58–63

> | Current role | WOMD contrast | What it measures | nuPlan development reference, mm |
> |---|---|---|---|
> | Primary positive W4 | N6 − C-eval | Gain of the one-forward correction beyond local calibration | +5.12 [2.44, 7.80] |
> | Key secondary W2 | S − N6 | Extra gain of one complete, separately tuned policy over the other | +2.50 [0.63, 4.37], state B |
> | Secondary W1 | S − C-eval | Full direction-prior selection policy beyond local calibration | +7.62 [4.74, 10.50] |
> | Secondary W3 | C-train − S0 | Training-fitted speed-gated correction over native | +13.95 arithmetic only, as above |

`cl259_direction_prior_selection_controls/REPORT_CL259.md:27` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:43-49` · `cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:392` · `cl254_training_split_bias/REPORT_CL254.md:33-52` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:245-254` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:27`

Current WOMD roles are under review. nuPlan reference bands are nominal 98.75% day bands, not the proposed WOMD 95% scenario bands.


## Packet lines 65–65

> With the draft’s common calibrated S and N6, W1 = W2 + W4 on each scenario, in each resample and at the point estimate. Quantile endpoints need not add. Every contrast is reported whatever the others show. There is no combined success test. Each finite point x and band [l,u] receives its own state in the following order.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:70-89` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221-225` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:233-258`

Additivity follows by paired subtraction; the quantile caveat is mathematical.


## Packet lines 67–73

> | State | Exact condition | Reading for gain over reference |
> |---|---|---|
> | A | l > 0 and x ≥ Δ_W | Positive gain; the point reaches Δ_W. The lower bound need not reach Δ_W. |
> | B | l > 0, x < Δ_W and u ≥ Δ_W | Positive gain; the point falls short and the band still admits Δ_W. |
> | C | l > 0 and u < Δ_W | Positive gain with upper bound below Δ_W. |
> | D | l ≤ 0 and u < Δ_W | No demonstrated positive gain; the upper bound excludes Δ_W. If u < 0 the policy loses to its reference. |
> | E | l ≤ 0 and u ≥ Δ_W | Unresolved. |

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:233-243` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:258-278` · `cl300_codex_review_cl298_and_addendum04/REVIEW_CODEX_ADDENDUM04_v0_4.md:7`

v0.5 narrowed paper language to what these inequalities permit.


## Packet lines 75–75

> A missing or nonfinite point or band leaves that endpoint unclassified. For W2 read the table as S’s advantage over N6. D permits an arbitrarily large advantage for N6, and a wholly negative band identifies its direction. W2 measures two complete policies, without isolating the value of an individual swap, the prior or the gate. Only A for W1 or W4 permits the additional statement that the corresponding gain seen on nuPlan reappeared on WOMD. There is no state-by-state cross-dataset replication verdict for W2 or W3.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:243-280`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 77–77

> **When the comparator and hierarchy were chosen.** Before CL259, v0.2 specified W1–W3. For W2, first look for a one-forward comparator with paired upper bound on S minus comparator below Δ; among qualifiers choose largest gain over C-med, otherwise take the largest gain among correction arms N1–N6. v0.3, still before results, specified the largest three-seed point gain over C-med among those six, ignoring bands and distance from S, with gains within 0.000001 mm tied in favor of the lower arm number. None qualified under the earlier upper-bound test. N6 won at +5.118 mm against about +2.0 to +2.1 for the other five. Either rule designated N6. That fixed W2’s comparator, without designating a positive primary endpoint.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:50-55` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_3_SKELETON.md:60-64` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:27-49` · `cl265_womd_addendum04/RULINGS_2026-11-18_1202_baseline_and_sealing.md:14-16` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:17-19` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:90-99`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.10 · Disambiguate local notation and allow short replies.** `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:165-176` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188-190`


## Packet lines 79–79

> Selection operated on both sides of the development comparison. N6 was the largest of six on these days. S(F0) was fixed for CL259 after having the largest gain among three feature versions on the same development data, +7.62 for F0, +5.24 for F1 and +3.12 for F3. Selection on N6 can raise its apparent gain and reduce the observed S−N6 difference; selection on S can operate in the other direction. The net bias and performance on new data are unknown.

`cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:316-322` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:27-49` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:186`

Directions are conditional consequences of maximizing each side; no estimated bias correction is claimed.


## Packet lines 81–81

> After CL259 and the later CL290 development experiment, round 21 question 5 asked for a primary endpoint on held-out nuPlan. Its WOMD forecast question, 7(b), asked for probabilities, without asking for a WOMD hierarchy. At 21:52 on 18 November the lead adopted N6 over calibration first and S over N6 second on both datasets, added W4 and retained W1 and W3. This was after those development results and before WOMD evaluation truth. The original three-endpoint level of 98.33% became 98.75% for four. On 19 November it changed to marginal 95% per endpoint: the readings are separate, and widening bands can move both positive and upper-bound findings toward unresolved. The order and data reuse should accompany any replication wording.

`cl297_external_view_round21/PACKET_ROUND21_v1.md:92-98` · `cl265_womd_addendum04/RULINGS_2026-11-18_1146_addendum04_four_items.md:12-14` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:5-19` · `cl265_womd_addendum04/RULINGS_2026-11-19_1142_endpoint_level_and_gpu_rule.md:12-14` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:90-101` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:225`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 83–83

> **Choice 2.** On retrained WOMD specifically, should W4 be the primary positive endpoint and W2 the key secondary, alongside W1 and W3? Name the primary, key secondary and remaining roles, or specify a different reporting order. State the scientific claim each leading contrast would answer. If your baseline choice changes an operand, give the hierarchy for the changed definitions explicitly.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:245-280` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:34-40`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 85–85

> ## 3 · Which nuPlan held-out contrasts lead, and what can they establish?

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 87–91

> | Split before eligibility filtering | Vehicle-days | Vehicle IDs | Dates |
> |---|---:|---:|---:|
> | Training | 139 | 28 | 60 |
> | Development | 40 | 14 | 34 |
> | Confirmation | 243 | 27 | 86 |

`cl234_prereg_drafts_before_cl231_results/EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md:15-24` · `cl139_b_coverage_validation/REPORT_CL139.md:14-20`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 93–93

> All 14 development IDs and 13 development dates occur in training. Of the 27 confirmation IDs, 26 occur in training and 14 in development. Of the 86 confirmation dates, 44 occur in training and 29 in development. IDs have not been independently verified as physical vehicles. There is only one confirmation ID unseen in predictor training, and 13 unseen in selector development. The split holds out recordings. It cannot support a general claim about unseen vehicles, dates or cities. The number of days with eligible windows is unknown. An entirely ineligible day is NA and counted, never zero. The denominator is the number of eligible days. A city stratum with at most one eligible day makes the registered band unusable. Neither 243 nor the number of windows determines precision.

`cl234_prereg_drafts_before_cl231_results/EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md:17-28` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-150` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:233-239`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 95–97

> **Frozen Stage 2 precedent.** Formal population inference is closed for this confirmation analysis. Lead with the observed, day-equal improvement on eligible confirmation recordings. Compare its point to zero and Δ descriptively, without significance claims, p-values or confidence-interval language.
>
> A conditional target would hold predictors, policies and vehicle/date/city composition fixed and average expected gains over the observed eligible days under repeated within-day scene sampling. Independence of day residuals is unverifiable. A pre-specified simulation on the split found that even a tested within-ID residual correlation of 0.02 could raise estimated family noncoverage to 0.0940. That was a modeled case, not a threshold for real data. The registered assumptions also require finite residual variance and no dominant day.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:198-201` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212-219` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:233-239` · `cl139_b_coverage_validation/REPORT_CL139.md:14-20`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.5 · Report the scope and limitations of both nominal bands.** `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:235-239`


## Packet lines 99–101

> For the four original Stage 2 parameters only, the main table pairs the nominal 98.75% city-stratified studentized day-resampling band with a nominal vehicle-ID/date two-way cluster band. The latter combines ID and date variances minus the day variance, with finite-group corrections, t quantile 0.99375 and df = min(eligible ID count, eligible date count) − 1. A nonpositive combined variance uses the largest component and is flagged. For zero and Δ separately: outside both on the same side, report that fact; outside the day band only, state the dependence on the independence assumption; inside both, report unresolved by both; outside the cluster band only, show both without strengthening the conclusion. The wider band governs wording.
>
> Across 20 tested cases, estimated family noncoverage for the two-way band ranged from 0 to 0.0765. It exceeded the 0.0646 review line in three independent-residual cases. The method addresses additive vehicle-ID and date dependence. Other dependence, including across adjacent dates, remains unaddressed. Neither band was validated for the new N6/S contrasts. This frozen authorization covers the earlier four parameters. Applying either convention to a new N6/S family requires an explicit scope decision.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:70` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212-226` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:233-238` · `cl139_b_coverage_validation/REPORT_CL139.md:14-17`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.5 · Report the scope and limitations of both nominal bands.** `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:205-210` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:216-225` · `cl139_b_coverage_validation/REPORT_CL139.md:52-68`


## Packet lines 103–111

> **What the earlier draft promised.** The unfrozen second-round policy plan chose one challenger by largest nested development gain U, breaking ties by fewer forwards. It retained three first-round references. H_cv extrapolates at constant velocity and, if its tuned gate opens, swaps the scorable included object with the largest predicted closest-approach distance to ego for the scorable outside object with the smallest. G_direct predicts each swap’s gain from history features and gates the best swap. P_del predicts deletion gain and gates the best deletion. Their first-round three-seed, day-equal development gains over native were +0.53, −1.58 and −1.01 mm, respectively. That round’s positive control failed.
>
> The second-round draft’s primary compared the challenger’s three-seed mean total gain over native with Δ, with nominal bands alongside the point. Its secondary was challenger minus G_direct. The current N6 − calibration contrast measures an incremental gain. Even if its positive control failed (none of the designated learned selectors had three-seed U > Δ), it still sent the best challenger for one run.
>
> Under the existing nuPlan procedure the final policy is refit on all 40 development days. The draft calls for freezing and timestamping the selected weights, thresholds and analysis code before a single confirmation read.
>
> The lead separately confirmed at 00:31 on 17 November 2026 (UTC+8) that the development portion of the exposure work must finish before confirmation unlock. The exposure design stratifies by four binary indicators. They record whether the vehicle ID occurred in development, the date occurred in development, the date occurred in training in the same city, and the vehicle ID occurred in training.
>
> Freeze the stratum definitions and their readings in the pre-unlock plan (7b). Show the full-set result first, then policy gain, hindsight headroom and native error by exposure, with unseen-minus-seen differences and nominal bands. After unlock, conduct the common-observation census and report the sensitivity analysis excluding matched windows. The strata describe exposure and have different city and route mixes.

`cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:1-11` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:45-55` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-150` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:154-165` · `cl240_placebo_truth_and_round2/RULINGS_2026-11-17_1037_1040_round2_start.md:17` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:43` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:164` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:10` · `cl236_followup_registration_drafts/RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:1-10` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145`

The explicit lead confirmation governs unlock despite the pending marker in the exposure draft. The challenger and reference roles remained a draft; the old two-band authorization is separately scoped to the original four parameters.

**26.4 · Describe the reference policies and distinguish the two primary comparisons.** `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:102-111` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:115-119` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:194` · `cl231_policy_stage_real_run/REPORT_CL231.md:87` · `cl231_policy_stage_real_run/REPORT_CL231.md:111` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:7-11` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48-55` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15-19` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:102-107`

**26.7 · Specify the work before and after confirmation unlock.** `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:156` · `cl236_followup_registration_drafts/RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:4-10` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:427` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440`


## Packet lines 113–113

> The frozen Stage 2 procedure requires diagnostics and approval of the pre-unlock plan (‘7b’) before opening confirmation. A closing review caught an earlier denominator of 243 that survived alongside the eligibility rule; the frozen text uses eligible days throughout. The old four parameters are deletion-policy gain, selected minus gate-matched random deletion gain, excess fill gain for G_direct, and its fill gain. A new primary comparison or list of descriptive arms does not itself open the data or rewrite that frozen family. The current order changes the old primary and secondary. Specify which provisions your choice retains. The role of the three older references and which nominal-band convention to extend must be stated explicitly.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:70-72` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:225-229` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:425-442` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:50-55` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19` · `cl144_closing_review_codex/REVIEW_CL144.md:25` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:233-238`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.4 · Describe the reference policies and distinguish the two primary comparisons.** `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48-55` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15-19`


## Packet lines 115–115

> **Why the T arms are absent.** CL290 evaluated an own-swap override. T1 could override N6 with an offset chosen from a speed-matched library from other days, otherwise it retained N6. T2 could override T1 with an offset from the current window’s swaps. E2 = T1 − N6. E1 = T2 minus whichever of T1 and N6 had the larger full-development three-seed point gain, fixed before computing its paired band (exact tie to N6). A wholly negative E2 band vetoed a magnitude reading for E1. A library-size flag made E1 an upper-bound comparison and downgraded A to B. The written carry rule always retained N6, replaced its one-forward role with T1 only if E2 had l > 0, and carried T2 only for E1 in A, B or E.

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:45-55` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:64-83` · `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:16-20`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 117–117

> On the development population and nominal day bands above, T1’s point gain +5.27 mm exceeded N6’s +5.12, fixing T1 as E1’s comparator. E1 was +1.36 [−0.03, 2.76] mm, D; E2 was +0.15 [−1.18, 1.49] mm, D. Neither library flag nor the negative-E2 veto fired. The default therefore retained N6 unchanged and dropped T1, T2 and their tuned override library. E1 and S − N6 answer different questions. The lead then closed development on this selection/correction line. The surviving leading policies are N6 and S with the calibrated baseline; M1, M2 and the one-standard-error N6 variant are descriptive. On 33 of the 40 development days N6 improved on C-med. Setting the 67 highest weighted contributions among 2,206 nonzero windows to zero reduced its overall mean from +5.118 to +0.264 mm. Those 67 windows were about 2.3% of all 2,915 development windows. Day counts and concentration describe different aspects of the gain.

`cl290_own_swap_override/part1/REPORT_CL290_PART1.md:34-64` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:75-86` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:22-26` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:35-53` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:51-52` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:203` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:16-20` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:39-53`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 119–119

> **Choice 3.** For the one-shot nuPlan held-out read, name the primary and key secondary from the surviving policies and references. Should N6 − calibration lead and S − N6 follow, or should another specified contrast lead? Name the reference, the population and the paper sentence each can license. State which challenger/reference provisions your plan supersedes or retains, how to present nominal bands under the closed-inference rule, and what must be fixed before unlock given the confirmed exposure-work prerequisite. Decide this independently of the WOMD order.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:35-40` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212-225` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:50-55` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:79-83` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19` · `cl236_followup_registration_drafts/RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:4-10` · `cl326_gate_round25_26/DISPATCH_CODEX_REVISE_REASK_PACKETS_v2.md:16-21`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 121–121

> ## 4 · Which bands should select the two descriptive sentences on WOMD?

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 123–127

> CL290 specified M1, M2 and M2’s donor-matching procedure before its development run. The list for WOMD was fixed after that run and before WOMD evaluation. The one-standard-error variant was defined after CL290 and received no nuPlan development test. M1 uses exactly N6’s acted windows and step lengths and substitutes the full predicted residual direction for the stratum’s principal axis. A zero predicted norm retains N6’s correction. M2 fixes N6’s ridge strength, step and numeric threshold, substitutes a matched donor’s residual prediction, and recomputes the recipient’s gate and sign on its own axis and magnitude.
>
> Choose the donor from replaceable scenarios in the same speed tier, excluding the recipient’s scenario (its day on nuPlan), without a training-fold restriction. Choose the nearest speed rank, taking the lower rank first on a tie. Its predictor excludes the outer target fold and the donor’s fold. The model and acted windows can therefore differ from N6. No donor, empty layer or zero projection means abstention.
>
> N6-1se keeps N6’s ridge and step and chooses the least-firing eligible threshold within one standard error of the selected inner gain, including all-off and resolving rate ties by grid order.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:182-201` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:57-60` · `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:16-19` · `cl265_womd_addendum04/RULINGS_2026-11-18_2250_three_confirmations.md:16-20` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:3-7` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:57-60` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:90-101` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:195-201` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19`

Construction and timing are separate from the revised WOMD donor reading.

**26.6 · Describe the donor pool and what each resample reweights.** `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:190-194` · `cl259_direction_prior_selection_controls/code/cl240_core.py:101-117` · `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:16` · `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:19` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65`


## Packet lines 129–129

> The complete descriptive policy list also includes always-applied-on-replaceable-windows and gated ridge corrections C(F0) and CG(F0), the five other one-forward corrections (fixed-length, capped-length, smooth-basis, native-mode and longitudinally capped, N1–N5) and the donor-menu selection policy S_donor. S_donor retains a matched scenario’s stored swap shifts as its menu. It costs one native forward total per recipient given the stored donor library. That accounting excludes the earlier cost of producing the donor shifts. Report all the specified increments relative to C-eval. N6 − M2, N6-1se − N6 and C-eval − C-train receive paired estimates and bands. The first two comparisons have no sign-based paper reading. The separate placebo and bias-direction readings use point values. None of these acts as a prerequisite for W1–W4 or changes their states.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:163-180` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188-203` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:226-228` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:282-295` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:44-49` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:190` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:203` · `cl265_womd_addendum04/RULINGS_2026-11-18_2250_three_confirmations.md:20`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.9 · Clarify donor cost and the direction of interval changes.** `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:177`


## Packet lines 131–134

> | Pooled contrast among passing seeds | Band wholly positive (l > 0) | Band wholly negative (u < 0) | Band contains zero, including an endpoint equal to zero |
> |---|---|---|---|
> | N6 − M1 | At the same acted windows and step lengths, the stratum axis gives more gain. | The full predicted direction gives more gain. | Directions unresolved. |
> | M2 − C-eval | The donor-prediction policy gains over evaluation calibration. | The donor-prediction policy loses to evaluation calibration. | Its gain over calibration is unresolved. |

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-217` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:282-286`

Post-CL290 WOMD readings. v0.5 narrows the M2 sentence to the tested policy.


## Packet lines 136–136

> The tables give per-seed and combined estimates. For a missing or nonfinite band, record the affected reading as NA and retain a finite point. This is distinct from a finite band containing zero. With fewer than two usable seeds, neither pooled reading applies. CL290’s nuPlan development results were N6 − M1 = −0.27 [−0.82, +0.29] and M2 − C-med = −6.74 [−10.20, −3.28] mm under the development convention above. Its M2 mechanism readings required a positive donor band, or a zero-containing donor band together with a positive lower bound for N6 − M2. Neither applied. The three-way WOMD reading was written after this result. It describes M2’s own gain; changing the donor prediction can change sign, firing and predictor together.

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:79-83` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:74-86` · `cl300_codex_review_cl298_and_addendum04/REVIEW_CODEX_ADDENDUM04_v0_4.md:7-9` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:213-217` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:226` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:282-286`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 138–138

> The v0.4 draft confined 98.75% to W1–W4 and the noise items. Starting with v0.5 the descriptive bands also used nominal 98.75%. Round 23 asked about descriptives as a group and said they were separate from endpoint states, omitting the two readings above. The current draft specifies fixed marginal 95% per descriptive contrast even if the endpoint level later changes. The lead expressly approved 95% for endpoints; the reviewer recorded the absence of a request to revisit the other descriptives as acceptance of their 95% convention. Separately, the noise-control readings now have a specific nominal 98.75% rule. All new contrasts use the shared 20,000 rows. Widening a nested percentile band can turn a directional reading into an unresolved one. On the same rows, widening can only preserve or create P13 inclusion and can only preserve or remove P14 strict negativity. Either event can stay the same.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:88-92` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_5.md:157` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_8.md:204-207` · `cl313_external_view_round23/PACKET_ROUND23_v1.md:24-38` · `cl265_womd_addendum04/RULINGS_2026-11-19_1142_endpoint_level_and_gpu_rule.md:14-23` · `cl318_rulings_resampling_round24_cl307/RULINGS_2026-11-19_1151_resampling_round24_cl307.md:7-13` · `cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:9-13` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221-228`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.9 · Clarify donor cost and the direction of interval changes.** `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:282-286` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:299`


## Packet lines 140–140

> A simulation using the empirical nuPlan development distribution checked 95% percentile coverage for N6 − baseline, S − N6 and S − baseline under independently sampled windows. In that equally weighted empirical population, the top 3% of all 2,915 windows ranked by N6 − baseline accounted for 0.9554 of the sum of that contrast. CL290 ranked weighted contributions among nonzero windows and kept day-equal aggregation. Across the three contrasts estimated coverage ranged from 93.8% to 94.85%; the largest one-sided miss rate was 3.2%, below the prespecified 4% switch criterion. This check did not study the two descriptive contrasts, the 98.75% tails, actual WOMD outcomes or dependence among scenarios. CL314 resampled fixed nuPlan contrasts. It did not assess dependence from overlapping fits or donor reuse for M1/M2.

`cl314_interval_coverage_check/COVERAGE_CHECK.json:2-6` · `cl314_interval_coverage_check/COVERAGE_CHECK.json:13-46` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:223` · `cl314_interval_coverage_check/COVERAGE_CHECK.json:2-6` · `cl314_interval_coverage_check/COVERAGE_CHECK.json:14-22` · `cl314_interval_coverage_check/coverage_check.py:20-25` · `cl314_interval_coverage_check/coverage_check.py:39-43` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:16-20` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:45-53`

0.9554 rounds the CL314 share 0.9553725446361911. Its equal-window denominator differs from CL290’s day-weighted concentration calculation.

**26.6 · Describe the donor pool and what each resample reweights.** `cl314_interval_coverage_check/coverage_check.py:20-35` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:190-194` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221-226`


## Packet lines 142–142

> **Keep the forecast questions separate.** P13 assigned 0.70 to the N6 − M1 band containing zero; P14 assigned 0.65 to the M2 − C-eval upper bound being strictly negative. The entries were recorded at 21:58 after CL290 and the hierarchy ruling. No band level was recorded or then prescribed for these comparisons. Round 23’s statement about preserving 98.33% referred specifically to earlier endpoint forecasts. It supplied no level for P13 or P14. A later 98.75% retrospective scoring convention has been superseded. The lead’s current scoring rule evaluates each event at both 95% and 98.75% on the same rows. Record hit or miss only when both answers agree; disagreement is ‘level-dependent, unscored’. A touch at zero is a P13 inclusion and fails the strict P14 upper-bound test. A required band that is unavailable, or fewer than two passing seeds, gives ‘inapplicable’. P15 concerns only the N6-1se − N6 point in [−1.0Δ_W, +0.5Δ_W]. A missing band by itself leaves that point event scorable. There is no probability scoring rule beyond hit/miss. Your choice here concerns reporting and interpretation.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:91` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:123` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_8.md:293-295` · `cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:9-13` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:217-218` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:230` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:299` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:316-318` · `cl303_codex_review_addendum04_v0_6/REVIEW_CODEX_ADDENDUM04_v0_6.md:13` · `cl313_external_view_round23/PACKET_ROUND23_v1.md:29` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:91` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:123`

v0.10 supersedes the retrospective scoring level of v0.5–v0.9. The forecast events are historical.


## Packet lines 144–144

> **Choice 4.** Which level should determine each of the two marginal sign/zero readings? Retain fixed 95%, restore 98.75%, or specify another level or reporting rule. State whether your answer differs by contrast, and what each directional or zero-containing sentence would mean under it. Even if you propose refitting N6 under Choices 1–2, Choice 4 refers to the originally C-eval-fitted N6, M1 and M2.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:37-42` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:226` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:282-286`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.8 · Preserve the original forecast events and the Choice 4 policies.** `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:159` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:192-194` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:226` · `cl328_gate_after_precheck/GATE_RECORD_AFTER_PRECHECK.md:24-25`


## Packet lines 146–146

> ## Earlier WOMD forecast targets relevant to the choices

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 148–152

> The round-16 request asked for three-seed **point** events. P6 = 0.65 for S above evaluation-fold calibration by at least Δ_W; P7 = 0.80 for training-fitted correction with the 0.5 m/s rule gaining at least Δ_W over S0; P8 = 0.70 for the swap-menu donor headroom ratio in [0.6, 0.9].
>
> The donor placebo rescales a same-speed, error-rank-matched other scenario’s residual to the recipient’s native error, constructs a pseudo-future, re-maximizes and averages donor draws. Its per-seed ratio divides mean placebo headroom on defined windows by mean real headroom over all eligible windows (zero on nonreplaceable windows). The donor pool uses up to 20 nearest ranks with positive native error. Empty donor pools are counted and excluded from the numerator. The scoring rule uses the mean of passing seeds’ ratios.
>
> For P7, round 16 asked about application under the respondent’s chosen gate and left the training-fit gate unstated. The respondent chose application at v₀ ≥ 0.5 m/s and took +13.95 mm as a measured development gain when assigning 0.80. The cell sum above is a reconstruction. Keep P7 as elicited. A point reaching Δ_W need not be state A.

`cl267_external_view_round16/PACKET_ROUND16_v1.md:78-82` · `cl267_external_view_round16/response_codex/RESPONSE_ROUND16.md:11-15` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md:24-28` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:218` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:295-311` · `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:22-32` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:140-144`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.8 · Preserve the original forecast events and the Choice 4 policies.** `cl267_external_view_round16/PACKET_ROUND16_v1.md:51-59` · `cl267_external_view_round16/PACKET_ROUND16_v1.md:79-82` · `cl267_external_view_round16/response_codex/RESPONSE_ROUND16.md:3` · `cl267_external_view_round16/response_codex/RESPONSE_ROUND16.md:13` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:268` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:309-315`


## Packet lines 154–156

> Round 21 asked for WOMD W2 in A / C or D / “anything else”, then N6 over baseline in A, then S over baseline in A, using 98.33% scenario bands. P11 probabilities in that order were (0.18, 0.50, 0.32), 0.55, 0.72. P12 probabilities were (0.12, 0.55, 0.33), 0.40, 0.50. These record forecasts elicited before W4 became primary.
>
> For scoring, recompute the original 1 − 0.05/3 level on the common rows and score the three components separately. The later convention uses the passing-seed mean with at least two passers for the forecasts, explicitly labels two of three, and records an unavailable event as inapplicable, never as ‘other’. These probabilities are retained at their original targets regardless of the reporting hierarchy.

`cl297_external_view_round21/PACKET_ROUND21_v1.md:98` · `cl297_external_view_round21/response_codex/RESPONSE_ROUND21.md:47-55` · `cl297_external_view_round21/response_fable52/RESPONSE_ROUND21.md:83-87` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-17` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:218` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:299` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:309-315`

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.

**26.8 · Preserve the original forecast events and the Choice 4 policies.** `cl297_external_view_round21/PACKET_ROUND21_v1.md:98` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:218` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:309-315`


## Packet lines 158–158

> ## Reply format

Current as stated. Historical measurements and dated proposals retain their original populations and meaning.


## Packet lines 160–163

> Use at most 1,200 words. Give four numbered choices in question order. For each, state your choice, then your reason in at most five sentences. For the hierarchy choices, name both leading contrasts and the scope of their readings. You may cite an unchanged numbered rule. Close with answers to both standing questions.
>
> 1. For each choice, which one fact absent from this packet would most change your answer, and how? If none, say so.
> 2. Which facts did you need and fail to find anywhere in the packet? List every one, or write ‘none’.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:34-53`

The 1,200-word budget is an editorial choice. Question numbers and the five-sentence limit implement the assignment.

**26.10 · Disambiguate local notation and allow short replies.** `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:38-44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44`

## Prior checks retained for the corresponding v3 passages


| v3 lines | Claim checked | Opened original |
|---|---|---|
| [L29](PACKET_ROUND26_v3.md#L29) | Low-speed counts and zero-extended gain cells. | `cl254_training_split_bias/REPORT_CL254.md:37-38` · `cl254_training_split_bias/REPORT_CL254.md:124-129` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:9` |
| [L30](PACKET_ROUND26_v3.md#L30) | Middle-speed counts, both boundaries and gain cells. | `cl254_training_split_bias/REPORT_CL254.md:39-40` · `cl254_training_split_bias/REPORT_CL254.md:124-129` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:9` |
| [L31](PACKET_ROUND26_v3.md#L31) | High-speed counts including zero support and gains. | `cl254_training_split_bias/REPORT_CL254.md:41-42` · `cl254_training_split_bias/REPORT_CL254.md:124-129` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:9` |
| [L32](PACKET_ROUND26_v3.md#L32) | Counts, totals, bands and their populations. | `cl254_training_split_bias/REPORT_CL254.md:17-27` · `cl254_training_split_bias/REPORT_CL254.md:43-52` · `cl254_training_split_bias/REPORT_CL254.md:124-129` |
| [L34](PACKET_ROUND26_v3.md#L34) | Three nested means imply reciprocal product weight; cell contribution uses zero extension. Counts omit the within-day and within-recording breakdown. | `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71` · `cl254_training_split_bias/SPEC_CL254_v1_1.md:72-76` · `cl254_training_split_bias/REPORT_CL254.md:33-52` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:16-20` |
| [L44](PACKET_ROUND26_v3.md#L44)–[L52](PACKET_ROUND26_v3.md#L52) | Different checkpoints, disjoint shards and an oracle-headroom metric. The probe cannot estimate retrained-policy or held-out precision. | `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:9` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:48` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:77` · `cl197_womd_probe_stage1/REPORT_CL197.md:7-9` · `cl197_womd_probe_stage1/REPORT_CL197.md:136-140` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:104-109` |
| [L61](PACKET_ROUND26_v3.md#L61) | Development state B with the paired day band. | `cl259_direction_prior_selection_controls/REPORT_CL259.md:27` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:250` |
| [L81](PACKET_ROUND26_v3.md#L81) | Q5 sought held-out design; Q7(b) sought WOMD forecasts. The later ruling assigned roles on both. | `cl297_external_view_round21/PACKET_ROUND21_v1.md:96-98` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19` |
| [L103](PACKET_ROUND26_v3.md#L103)–[L107](PACKET_ROUND26_v3.md#L107) | Development refit and subsequently frozen parameters, analysis and single read. | `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:43` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:164` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:10` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:50-55` |
| [L109](PACKET_ROUND26_v3.md#L109)–[L111](PACKET_ROUND26_v3.md#L111) | Direct confirmation of order despite a pending marker in the other draft. | `cl236_followup_registration_drafts/RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:1-10` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:154-163` |
| [L109](PACKET_ROUND26_v3.md#L109)–[L111](PACKET_ROUND26_v3.md#L111) | All four labels, same-city qualification and marginal rather than causal interpretation. | `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145` |
| [L117](PACKET_ROUND26_v3.md#L117) | Omitted component belongs to T1/T2. | `cl290_own_swap_override/DESIGN_CL290_v0_1.md:51-52` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:62-64` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:18` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:203` |
| [L117](PACKET_ROUND26_v3.md#L117) | 67/2,915 rounds to 2.3%. CL290 zeroed those values while retaining all original weights. | `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:16-20` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:39-53` |
| [L119](PACKET_ROUND26_v3.md#L119) | Question preserves both open endpoint choices; the unlock sequence is an input. | `cl236_followup_registration_drafts/RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:4-10` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:50-55` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:216-225` |
| [L123](PACKET_ROUND26_v3.md#L123)–[L127](PACKET_ROUND26_v3.md#L127) | Both constructions and the donor rule predate CL290 results; the later descriptive list predates evaluation. | `cl290_own_swap_override/DESIGN_CL290_v0_1.md:3-7` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:57-60` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:90-101` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19` |
| [L123](PACKET_ROUND26_v3.md#L123)–[L127](PACKET_ROUND26_v3.md#L127) | The one-standard-error definition came after CL290, without a nuPlan development test. | `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:195-201` · `cl265_womd_addendum04/RULINGS_2026-11-18_2250_three_confirmations.md:16-20` |
| [L129](PACKET_ROUND26_v3.md#L129) | Matched donor shifts retained; stated forward count is marginal conditional on their availability. | `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65` · `cl265_womd_addendum04/RULINGS_2026-11-18_2250_three_confirmations.md:20` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:190` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:203` |
| [L140](PACKET_ROUND26_v3.md#L140) | 0.9553725446361911 rounds to 0.9554 for the N6 contrast. The nonzero-window restriction is confined to CL290’s ranking. | `cl314_interval_coverage_check/coverage_check.py:20-25` · `cl314_interval_coverage_check/coverage_check.py:39-43` · `cl314_interval_coverage_check/COVERAGE_CHECK.json:2-6` · `cl314_interval_coverage_check/COVERAGE_CHECK.json:14-22` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:16-20` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:45-53` |
| [L142](PACKET_ROUND26_v3.md#L142) | A statement about earlier endpoint events establishes no historic descriptive level. | `cl313_external_view_round23/PACKET_ROUND23_v1.md:29` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:91` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md:123` · `cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md:12` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:299` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:316-317` |

## Consistency across rounds

Both packets use 5,858 for the cached evaluation inventory before the 30-frame eligibility requirement. The 36,854 training ego records belong to a separate training inventory. The usability gate takes the 95% upper bound of mean paired native Top-1 ADE minus CV ADE over defined draws on the 2,000-row prefix. The new noise and endpoint analyses share 20,000 scenario resamples and use their own missing-draw rules. Noise sentences require all three usable seeds. Pooled endpoint and descriptive readings require at least two. On nuPlan the 40 development vehicle-days span 14 IDs and 34 dates. The four confirmation parameters, development noise ratios and WOMD endpoint or descriptive contrasts have distinct band rules. The 30-frame ADE horizon is separate from the 60-frame nuPlan replay check. Each packet defines its local use of S and identifies the N arms at first mention.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:115-117` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:121` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-217` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221-226` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:330` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:19` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:93` · `cl268_womd_training_ego_bias/SPEC_CL268_v1_1.md:31` · `cl268_womd_training_ego_bias/REPORT_CL268_STAGE1.md:49-51` · `cl234_prereg_drafts_before_cl231_results/EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md:17-24` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:19` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:48` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:216-225`

## Changed sentences and table labels

Each quoted sentence was checked against the originals listed for its passage. Historical rules retain their elicitation date and population.

**[Line 11](PACKET_ROUND26_v3.md#L11)**

> The label-free WOMD training inventory found 36,854 ego records across 48,379 scenarios, at most one per scenario.
>
> This count precedes the history, future-validity, constant-velocity and speed requirements for the fit.
>
> The number qualifying in each fitted decile is unknown.

`cl268_womd_training_ego_bias/REPORT_CL268_STAGE1.md:45-53` · `cl268_womd_training_ego_bias/SPEC_CL268_v1_1.md:31-33` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:153-159` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:328` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:342` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:153-157`

**[Line 17](PACKET_ROUND26_v3.md#L17)**

> **Selection policy S and one-forward correction N6.** S means S(F0).
>
> Set the pseudo-target to S0 − λr̂, where r̂ is the ridge-predicted residual.
>
> Score each legal single swap by native ADE to that target minus swap ADE to it.
>
> Among swaps take the first maximum in ledger order.
>
> Act only if its finite score exceeds the tuned threshold τ.
>
> A negative maximum can clear a lower threshold.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:165-176` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188-190` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:21-23` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188`

**[Line 25](PACKET_ROUND26_v3.md#L25)**

> The training column below uses CL254’s all-speed decile table, fitted separately for each seed on 51,814 training ego records and applied to all development windows.
>
> CL254 also measured a three-tier fit.

`cl254_training_split_bias/SPEC_CL254_v1_1.md:65-70` · `cl254_training_split_bias/REPORT_CL254.md:22-27`

**[Line 40](PACKET_ROUND26_v3.md#L40)**

> If changing W1, identify the new scientific claim, specify the corresponding fit of S and explain how you would label W2, W4 and the additive identity below.

`cl267_external_view_round16/PACKET_ROUND16_v1.md:51-59` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:159` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188` · `cl328_gate_after_precheck/GATE_RECORD_AFTER_PRECHECK.md:24-25`

**[Line 46](PACKET_ROUND26_v3.md#L46)**

> The original inventory contained 5,867 scenarios.
>
> Nine failed native preprocessing, leaving 5,858 cached scenarios before the future-validity filter.
>
> Scoring requires all 30 ego frames 21–50 to be valid.
>
> Among otherwise future-valid scenarios before native exclusions, native failures may number at most 1% of that population, rounded down.

`cl250_womd_eval_ledger_forward/REPORT_CL250.md:9-17` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:18-20` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl197_womd_probe_stage1/score_and_analyze.py:98` · `cl197_womd_probe_stage1/score_and_analyze.py:118-121` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-218` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:330` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:48-49` · `cl197_womd_probe_stage1/REPORT_CL197.md:7` · `cl197_womd_probe_stage1/REPORT_CL197.md:136-140` · `cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md:1` · `cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md:9`

**[Line 48](PACKET_ROUND26_v3.md#L48)**

> For each seed, the frozen usability gate uses the 2,000-row prefix on scenarios supporting constant-velocity (CV) extrapolation.
>
> A seed passes only if the upper end of the 95% band for mean paired native Top-1 ADE minus CV ADE exists and is strictly below zero.
>
> The gate takes quantiles over defined draws.

`cl250_womd_eval_ledger_forward/REPORT_CL250.md:9-17` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:18-20` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl197_womd_probe_stage1/score_and_analyze.py:98` · `cl197_womd_probe_stage1/score_and_analyze.py:118-121` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-218` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:330` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:48-49` · `cl197_womd_probe_stage1/REPORT_CL197.md:7` · `cl197_womd_probe_stage1/REPORT_CL197.md:136-140` · `cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md:1` · `cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md:9`

**[Line 52](PACKET_ROUND26_v3.md#L52)**

> An earlier probe used nuPlan-trained checkpoints on WOMD shards disjoint from the retrained evaluation shards and examined hindsight swap headroom relative to native error.

`cl250_womd_eval_ledger_forward/REPORT_CL250.md:9-17` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:18-20` · `cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md:89` · `cl197_womd_probe_stage1/score_and_analyze.py:98` · `cl197_womd_probe_stage1/score_and_analyze.py:118-121` · `cl197_womd_probe_stage1/statistics_core.py:106-118` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-218` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:330` · `cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md:48-49` · `cl197_womd_probe_stage1/REPORT_CL197.md:7` · `cl197_womd_probe_stage1/REPORT_CL197.md:136-140` · `cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md:1` · `cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md:9`

**[Line 56](PACKET_ROUND26_v3.md#L56)**

> Each resample reweights the stored paired scenario gains.
>
> Calibration, ridge models, axes, gates and donor selections stay fixed.
>
> The bands therefore quantify variation in the mean of those computed gains under scenario independence.
>
> Overlapping training folds and, for M2, reuse of donors can link different scenarios’ gains.
>
> The bands omit refitting variation and uncertainty in Δ_W.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:159-160` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:169` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:190-194` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:210-211` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221-226` · `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:16` · `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:19`

**[Line 77](PACKET_ROUND26_v3.md#L77)**

> For W2, first look for a one-forward comparator with paired upper bound on S minus comparator below Δ; among qualifiers choose largest gain over C-med, otherwise take the largest gain among correction arms N1–N6. v0.3, still before results, specified the largest three-seed point gain over C-med among those six, ignoring bands and distance from S, with gains within 0.000001 mm tied in favor of the lower arm number.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:165-176` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:188-190`

**[Line 97](PACKET_ROUND26_v3.md#L97)**

> The registered assumptions also require finite residual variance and no dominant day.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:235-239`

**[Line 101](PACKET_ROUND26_v3.md#L101)**

> Across 20 tested cases, estimated family noncoverage for the two-way band ranged from 0 to 0.0765.
>
> It exceeded the 0.0646 review line in three independent-residual cases.
>
> The method addresses additive vehicle-ID and date dependence.
>
> Other dependence, including across adjacent dates, remains unaddressed.
>
> Neither band was validated for the new N6/S contrasts.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:205-210` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:216-225` · `cl139_b_coverage_validation/REPORT_CL139.md:52-68`

**[Line 103](PACKET_ROUND26_v3.md#L103)**

> It retained three first-round references.
>
> H_cv extrapolates at constant velocity and, if its tuned gate opens, swaps the scorable included object with the largest predicted closest-approach distance to ego for the scorable outside object with the smallest.
>
> G_direct predicts each swap’s gain from history features and gates the best swap.
>
> P_del predicts deletion gain and gates the best deletion.
>
> Their first-round three-seed, day-equal development gains over native were +0.53, −1.58 and −1.01 mm, respectively.
>
> That round’s positive control failed.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:102-111` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:115-119` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:194` · `cl231_policy_stage_real_run/REPORT_CL231.md:87` · `cl231_policy_stage_real_run/REPORT_CL231.md:111` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:7-11` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48-55` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15-19` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:102-107`

**[Line 105](PACKET_ROUND26_v3.md#L105)**

> The second-round draft’s primary compared the challenger’s three-seed mean total gain over native with Δ, with nominal bands alongside the point.
>
> Its secondary was challenger minus G_direct.
>
> The current N6 − calibration contrast measures an incremental gain.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:102-111` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:115-119` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:194` · `cl231_policy_stage_real_run/REPORT_CL231.md:87` · `cl231_policy_stage_real_run/REPORT_CL231.md:111` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:7-11` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48-55` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15-19` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:102-107`

**[Line 111](PACKET_ROUND26_v3.md#L111)**

> Freeze the stratum definitions and their readings in the pre-unlock plan (7b).
>
> Show the full-set result first, then policy gain, hindsight headroom and native error by exposure, with unseen-minus-seen differences and nominal bands.
>
> After unlock, conduct the common-observation census and report the sensitivity analysis excluding matched windows.

`cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:156` · `cl236_followup_registration_drafts/RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:4-10` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:427` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440`

**[Line 113](PACKET_ROUND26_v3.md#L113)**

> The current order changes the old primary and secondary.
>
> Specify which provisions your choice retains.

`cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48-55` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15-19`

**[Line 125](PACKET_ROUND26_v3.md#L125)**

> Choose the donor from replaceable scenarios in the same speed tier, excluding the recipient’s scenario (its day on nuPlan), without a training-fold restriction.
>
> Choose the nearest speed rank, taking the lower rank first on a tie.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:190-194` · `cl259_direction_prior_selection_controls/code/cl240_core.py:101-117` · `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:16` · `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md:19` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65`

**[Line 129](PACKET_ROUND26_v3.md#L129)**

> It costs one native forward total per recipient given the stored donor library.

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:177`

**[Line 138](PACKET_ROUND26_v3.md#L138)**

> Widening a nested percentile band can turn a directional reading into an unresolved one.
>
> On the same rows, widening can only preserve or create P13 inclusion and can only preserve or remove P14 strict negativity.
>
> Either event can stay the same.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:282-286` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:299`

**[Line 140](PACKET_ROUND26_v3.md#L140)**

> CL314 resampled fixed nuPlan contrasts.
>
> It did not assess dependence from overlapping fits or donor reuse for M1/M2.

`cl314_interval_coverage_check/coverage_check.py:20-35` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:190-194` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:221-226`

**[Line 144](PACKET_ROUND26_v3.md#L144)**

> Even if you propose refitting N6 under Choices 1–2, Choice 4 refers to the originally C-eval-fitted N6, M1 and M2.

`cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:159` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:192-194` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:226` · `cl328_gate_after_precheck/GATE_RECORD_AFTER_PRECHECK.md:24-25`

**[Line 152](PACKET_ROUND26_v3.md#L152)**

> For P7, round 16 asked about application under the respondent’s chosen gate and left the training-fit gate unstated.
>
> The respondent chose application at v₀ ≥ 0.5 m/s and took +13.95 mm as a measured development gain when assigning 0.80.
>
> The cell sum above is a reconstruction.
>
> Keep P7 as elicited.

`cl267_external_view_round16/PACKET_ROUND16_v1.md:51-59` · `cl267_external_view_round16/PACKET_ROUND16_v1.md:79-82` · `cl267_external_view_round16/response_codex/RESPONSE_ROUND16.md:3` · `cl267_external_view_round16/response_codex/RESPONSE_ROUND16.md:13` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:268` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:309-315`

**[Line 154](PACKET_ROUND26_v3.md#L154)**

> Round 21 asked for WOMD W2 in A / C or D / “anything else”, then N6 over baseline in A, then S over baseline in A, using 98.33% scenario bands.

`cl297_external_view_round21/PACKET_ROUND21_v1.md:98` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:218` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:309-315`

**[Line 160](PACKET_ROUND26_v3.md#L160)**

> You may cite an unchanged numbered rule.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:38-44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51`

**[Line 162](PACKET_ROUND26_v3.md#L162)**

> If none, say so.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51`
