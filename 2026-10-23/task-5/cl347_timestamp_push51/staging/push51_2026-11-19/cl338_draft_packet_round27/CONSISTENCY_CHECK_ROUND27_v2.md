# Round 27 v2 · Consistency check

One-based lines refer to PACKET_ROUND27_v2.md. Each block reproduces the passage it checks. The citations identify the governing text or measurement, with qualifications where a later rule or the choice of denominator affects its reading.

## Packet line 1

> # Consultation round 27 · Which nuPlan analyses would change the paper’s claims?

`cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:25-57`

## Packet line 3

> Two decisions are open. One concerns whether a policy earns its gain by choosing difficult scenes or by choosing useful actions within them. The other concerns what information a learner needs to select a useful swap. Please consider each decision separately.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:5-9` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:5-12` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:37-57`

## Packet line 5

> **Decision status at 15:53 on 19 November 2026 (UTC+8).** Addendum 05 and Experiment B were draft designs. Neither had been frozen or run. At 15:46 the lead provisionally chose to move the conditional analyses into the held-out report, with no separate development run of Addendum 05, and to leave Experiment B unrun. At 15:53 the lead requested this consultation before deciding whether to change either entry. The disposition of the difficulty-only reference under a held-out adaptation is part of Question 1.

`cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:45-57` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1553_option_C_and_round27.md:7-8` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1553_option_C_and_round27.md:23` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:25-31` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:59-67` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:22-42` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:1-9` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:1-12`

Dated disposition; the ruling names conditional analyses but does not specify the fate of D1–D3.

## Packet line 7

> Two other commitments on that list are proceeding under separate plans. At the same cutoff, the exposure study could begin its common-observation census and placebo calibration. Independent review precedes design freeze, and the Las Vegas predictor retraining waits for the third WOMD training seed to finish. The selector-exposure comparison is optional. Development exposure work precedes the single confirmation read. The non-ego experiment follows its frozen registration and tests hindsight headroom, structure and transfer with other vehicles as prediction targets. That experiment concerns hindsight, while the proposed policies here make decisions.

`cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:24-28` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:45-57` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:45-54` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145` · `cl236_followup_registration_drafts/RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:4-10` · `cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0940_external_round11_layer3_confirmation.md:4-10` · `cl225_nonego_feasibility/NONEGO_ORACLE_REGISTRATION_v1_0_FROZEN.md:9-18`

Execution authorization is distinguished from completion.

## Packet line 9

> ## What was measured on development

`cl231_policy_stage_real_run/REPORT_CL231.md:100-111`

## Packet line 11

> AutoBot predicts the ego vehicle’s trajectory. Native input S0 includes up to K = 14 surrounding objects. In a window with more objects than slots, L = N − K is the number outside the input. A legal single swap replaces one included object with one outside candidate, giving 14L alternatives. J is the average Euclidean displacement error of the highest-probability trajectory at +0.1 through +3.0 seconds. A swap’s gain is native J minus J after the swap, in millimetres. H is the maximum of zero and the best swap gain evaluated against the observed future. U is the policy’s mean realized gain. Knowing H requires hindsight.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:8` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:162-163` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:267-271` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:13-15` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:42` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:48-49` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:7` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:21`

## Packet line 13

> There were 2,915 scorable windows, including 2,455 with a legal swap, across 146 recordings and 40 vehicle-days. For all-window development gains, each day has equal weight. Within a day each recording has equal weight, and within a recording each window has equal weight. Swaps contribute zero when unavailable or declined. Each of three systems pairs a predictor checkpoint with its own fitted policy. For the shared-support means below, brackets are nominal 98.75% city-stratified studentized day-resampling bands on fixed out-of-fold outcomes. Pair differences first and average systems within day before resampling. Δ = 3.18523 mm was fixed at 1% of three-system mean native error before policy gains were viewed. The 1% margin is a provisional operational reference. Crossing it alone does not establish practical importance.

`cl290_own_swap_override/part0/REPORT_CL290_PART0.md:12-20` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:35-42` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175-182` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md:11-17` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71-74` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:409` · `cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:11-16` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:73`

## Packet line 15

> The first policy learner, G_direct, scored each swap from 111 history features. It selected the best predicted gain, breaking ties by ledger order, and acted only above its fitted threshold. Its development gain over native was −1.58 [−4.06, +0.91] mm. The day-equal summaries of its within-window score-versus-gain rank correlations were approximately 0.010, 0.025 and 0.007, each from 2,432 valid windows across 40 days. The positive control required at least one registered policy’s three-system point gain to exceed Δ strictly. The best was the closest-approach rule at +0.53 mm. The control failed. All four frozen parameter estimates were negative and their band upper ends were below Δ.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:88-92` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:98-111` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:152-160` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:194` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:200-203` · `cl231_policy_stage_real_run/REPORT_CL231.md:87` · `cl231_policy_stage_real_run/REPORT_CL231.md:97-111` · `cl231_policy_stage_real_run/REPORT_CL231.md:208-210` · `cl231_policy_stage_real_run/REPORT_CL231.md:1082` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:22` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:262` · `cl231_policy_stage_real_run/REPORT_CL231.md:1082-1083`

Rounded three-system mean and endpoints; rank correlations are separate seed summaries.

## Packet line 17

> C-med calibrates every scorable window by subtracting a signed error trajectory. In each speed decile, training-side replaceable windows have equal weight in the median taken separately at each time and coordinate. S and N6 add increments only on replaceable windows and retain C-med elsewhere or when they abstain. Both use ridge regression to predict the 30-by-2 calibrated residual from 36 window features (18 context features, N/100, L/100, ego speed and 15 native-output summaries). Each policy tunes its own parameters on training folds.

`cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:7-21` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:44-57` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:43-53` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:15-18` · `cl248_forward_information/SPEC_CL248_v1_1.md:17` · `cl253_swap_information_final_and_cg_f1/code/cl253_run.py:219-236` · `cl253_swap_information_final_and_cg_f1/code/cl253_run.py:262-270` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:7-17`

The common residual model specification allows policy-specific tuning. Calibration is fitted on replaceable windows and applied to all scorable windows.

## Packet line 19

> S scores the full swap menu against its predicted target. When its best swap clears the gate, it adds that swap’s trajectory displacement to the calibrated forecast. N6 needs one predictor forward. In training speed decile k, let vₖ be the first right singular vector of the uncentered residual trajectories, scaled to unit mean displacement magnitude, and mₖ their median trajectory magnitude. N6 subtracts a correction of +κmₖvₖ or −κmₖvₖ from the calibrated forecast, in consistent distance units. The sign comes from the projection of the predicted residual onto vₖ. Its absolute value must exceed the tuned gate. A zero projection or an empty training decile yields abstention. The step multiplier κ is tuned on training folds. Native-swap H bounds gains over the native forecast for legal swaps. It does not bound either S’s gain over calibration or N6’s direct correction.

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:15-18` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:52-57` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:43-49` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:17-23` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:182` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:187` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:267-271`

The two calibrated increments use different actions from the native-swap oracle comparison.

## Packet line 21

> On the same development windows, S − C-med was +7.62 [+4.74, +10.50] mm, N6 − C-med was +5.12 [+2.44, +7.80], and S − N6 was +2.50 [+0.63, +4.37]. N6 had the largest point gain among six one-forward correction variants. The S version used here also had the largest point gain of three feature versions compared on these development days. N6’s gain over calibration was positive on 33 of 40 days. Zeroing the largest 67 weighted contributions among 2,206 nonzero windows, keeping the aggregation denominator fixed, reduced +5.118 mm to +0.264 mm. Those 67 windows are about 2.3% of all windows. The prewritten window-removal flag required a remaining mean ≤0. Removing N6’s two largest-gain days retained 87.95% of the original mean, and seven of ten speed strata contributed positively. None of the planning flags fired for N6 − C-med or S − N6, so both planning gains kept their original point values. These checks leave the association with native error and candidate count unresolved.

`cl259_direction_prior_selection_controls/REPORT_CL259.md:19-35` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:37-49` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:12-20` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:35-53` · `cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:392-399` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:29-39` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:35-53`

Concentration is a sensitivity calculation for N6 minus calibration on the original development support.

## Packet line 23

> At 21:52 on 18 November, after the later comparisons described below, the lead closed new development experiments on the selection and one-forward-correction line. The frozen noise controls have their own authorization. The 15:46 ruling on 19 November retained N6 − calibration as the primary held-out contrast and S − N6 as key secondary. S − calibration is also reported. The previous draft’s challenger total gain over native and challenger minus G_direct lost their primary and secondary roles. The older reference policies remain descriptive and the original four-parameter family stays in place.

`cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:1-7` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48-55` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23-28`

## Packet line 25

> For those three new contrasts the held-out report will show nominal 98.75% day-resampling and vehicle-ID/date cluster bands. Their coverage for these contrasts is unvalidated. Wording follows the wider-band rule for comparisons with zero and Δ, without population-significance claims. The split contains 243 confirmation vehicle-days before eligibility filtering, with 26 of its 27 IDs already in predictor training. The unit held out is the recording. The held-out gain averages eligible days, whose count is unknown. Fourteen of the 27 IDs occurred in development. Of the 86 dates, 44 occurred in predictor training and 29 in development.

`cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23-28` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:19-32` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:216-225` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:235-239` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:5-9` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:237-238` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:22-32`

The extension applies only to the named three contrasts. A new stratum or reference has no automatic two-band rule.

## Packet line 27

> The exposure plan separately reports U, mean H and native error by four indicators. They record whether the vehicle ID occurred in development, whether it occurred in predictor training, whether the date occurred in development, and whether it occurred in same-city predictor training. It also reports unseen-minus-seen contrasts with nominal bands. Differences in routes and cities limit these comparisons to observational evidence. Under the existing policy rules, final policies are fitted on all 40 development days. Features, fitted parameters, thresholds and analysis code are sealed before any confirmation input is read. Generate and seal all confirmation actions before joining labels. Confirmation-side fitting or policy selection would require an explicit amendment. The existing plan leaves the support, comparison and reading for any added difficulty analysis to be specified before unlock.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:164` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:207-209` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:7-11` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:22-32` · `cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23-28` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:7-9`

The overlap counts refer to calendar dates. The training-date stratum additionally requires the same city.

## Packet line 29

> ## 1 · Conditional analyses and the difficulty-only reference

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:1-9`

## Packet line 31

> At 23:56 on 16 November the lead agreed to control native error and excess object count in cross-seed and policy-gain analyses and to register a difficulty-only decision reference in a later addendum. Draft 05 preserved the frozen policy stage, including its four parameters, positive control and descriptive best reference. The draft allowed confirmation use only if separately written into the pre-unlock analysis plan (7b). The difficulty reference and B2 below were drafted before anyone viewed the first-round policy gains at 09:16 on 17 November. The unadjusted cross-seed headroom results were already known when B1 and B3 were proposed.

`cl234_prereg_drafts_before_cl231_results/RULINGS_2026-11-16_2356_four_followups.md:15-21` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:1-9` · `cl231_policy_stage_real_run/REPORT_CL231.md:93-98` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:35-44` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:194-196`

## Packet line 33

> **Predicting difficulty.** Fit one regressor per system to native J/100, one hierarchically weighted row per replaceable window. Its 20 inputs are 18 window-context features plus N/100 and L/100. The context summarizes object histories and ego motion. No feature identifies which swap to make. P_diff uses the network, fitting and seed rules described for G_direct below, sampling window rows and predicting difficulty. With the proposed fixed budget of 3,000 updates, fit on four folds of days and score the fifth. The count-matched reference needs no inner threshold search. Report the Spearman correlation of predicted and actual difficulty across the pooled held-out windows. Realized native error is available as a training label or reporting variable, while the policy at decision time would have only its prediction.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:11-24` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:39-42` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:84-92` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:122-134` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:124-134` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:7-12`

## Packet line 35

> For each outer fold let n be the number of windows on which G_direct actually acted. The difficulty gate takes the n highest predicted difficulties on replaceable windows, breaking ties by window-ID byte order. The three references cross window choice with action choice.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:22-32`

## Packet lines 37–42

> | Policy | Windows acted on | Action on those windows |
> |---|---|---|
> | G_direct | Its own gate | Its highest-scoring swap |
> | D1 | Difficulty gate | G_direct’s highest-scoring swap in that window |
> | D2 | Difficulty gate | Uniform legal swap, evaluated by the exact mean gain |
> | D3 | G_direct’s own gate | The same uniform-swap expectation |

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:22-38` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:98-109`

## Packet line 44

> A fold with n = 0 contributes zero for all three references. Report each U for all windows with abstentions at zero, per system and averaged across systems, with the registered nominal bands. G_direct − D1 changes which windows are selected at the same count and action rule. G_direct − D3 changes the action on the same windows. D1 − D2 measures action selection under the difficulty gate. A zero-containing band for the window contrast leaves window superiority unresolved. If the G_direct − D3 band contains zero, the draft withholds a claim that G_direct knows which object to swap. The draft says to give only numbers for these readings when G_direct’s three-system U fails to exceed Δ. The observed −1.58 mm already fixes that branch on development. Matching raw counts within fold also need not match day-weighted action rates.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:24-42` · `cl231_policy_stage_real_run/REPORT_CL231.md:208-214` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175-181`

Application of an explicit gate to observed U; distinction between count and weighted rate follows from the weights.

## Packet line 46

> **Reporting conventions for both drafts.** Report action rate both as acted windows divided by evaluated windows and as the all-window day-equal mean of the action indicator. For a conditional mean, select the eligible windows first, then re-average within the remaining recordings and days and give the counts at all three levels. Dividing all-window U by the raw action fraction need not give that mean. For a policy realization ratio, divide mean gain by mean oracle headroom on the same support within each system. The three-system summary is the arithmetic mean of those ratios. A zero denominator makes the system ratio undefined, and any undefined system makes the summary undefined.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175-182` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:184` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:187-188` · `cl231_policy_stage_real_run/REPORT_CL231.md:217` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:30-32` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:39-42` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:51` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md:13-15`

The policy ratio and CL240 donor headroom ratio use different averaging conventions.

## Packet line 48

> **Conditional analyses using existing tables.** These produce descriptive point estimates without training another selector. Their B1–B3 labels are local to Addendum 05.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:44-55`

## Packet lines 50–54

> | Analysis | Proposed computation on replaceable windows |
> |---|---|
> | B1 · Does headroom rank similarly across seeds after adjustment? | For each seed pair, average-rank both H values, both native errors and L. Regress each H rank on the three covariate ranks and an intercept. Correlate the two residuals by Pearson correlation. Also cross quintiles of the pair’s mean native error with L bins 1–26, 27–52 and ≥53. Compute within-cell Spearman correlations and average by cell window counts. Omit cells with fewer than 30 windows and report how many windows were excluded. Compare with the three unadjusted correlations, 0.851, 0.830 and 0.823. |
> | B2 · Where does G_direct act? | Per system, report the area under the ROC curve relating its action indicator to native error. By native-error quintile report U, mean H and the realization ratio U / mean H on common support. A zero denominator gives an undefined ratio. The draft leaves the AUC’s binary label, continuous score and weighting unspecified. |
> | B3 · How does hindsight headroom vary with each covariate? | Per seed report Spearman correlations of H with native error and of H with L. |

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:44-55` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:36-40` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:318-324` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:179-189` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:51`

## Packet line 56

> The original request named both covariates for policy gain. In the written draft B2 stratifies by native error alone. B3 reports separate marginal associations. B1 is the joint adjustment. The draft also leaves open fixed versus inner-fold-selected training budget, matching action counts versus fitting separate thresholds, and independent review before freeze. Matching the eventual action count requires the entire batch’s label-free policy decisions and difficulty scores. It needs no outcomes. A gate for individual arriving windows needs a budget or threshold set in advance. Held-out references must preserve the action-before-label rule.

`cl234_prereg_drafts_before_cl231_results/RULINGS_2026-11-16_2356_four_followups.md:16-21` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:22-42` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:44-61` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:52-57` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23-28` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:23-30` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:52-55`

Design implications and gaps, not additional registered requirements.

## Packet line 58

> Pre-specifying conditional summaries on held-out recordings would test repeatability there. Sparse cells or constant ranks may leave some contrasts undefined. The 15:46 ruling names the conditional analyses but supplies no new difficulty reference, cell rule or cutoff for N6 and S.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:7-9` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:22-55` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:235-238` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:318-324` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23-28` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:45-57` · `cl265_womd_addendum04/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:127-132` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:45-57`

The disposition of the two components remains open. Development-run and omission consequences are consolidated after the evidence for both items.

## Packet line 60

> **Question 1.** Would you run Addendum 05 on development as drafted, adapt it to the held-out report or to N6 and S, drop it with disclosure, or choose another course? Give a disposition for both the conditional analyses and the difficulty reference. For an adaptation, specify the population, policies and baseline, what is conditioned on, how actions or rates are matched, the gain and denominator, and what must be fixed before unlock. For each option, say what the paper could establish and which alternative explanation would remain open.

`cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:29-42` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:5-9` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:34-61`

## Packet line 62

> ## 2 · What would an information ladder add?

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:5-16`

## Packet line 64

> The first policy results were opened at 09:16 on 17 November. At 09:33 the lead approved a mechanism study and Experiment B after the failed positive control. The B draft explicitly discloses that its designers had seen those development results. The 09:31 decision changed the submission-target consequence of failure while retaining the original policy results. At 10:40 the lead also authorized the donor-placebo audit and a second policy family. Thus B was proposed to distinguish an information limitation from a limitation of the learner or of the predictor’s response to swaps.

`cl231_policy_stage_real_run/REPORT_CL231.md:93-111` · `cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0931_0933_venue_and_AB.md:3-17` · `cl240_placebo_truth_and_round2/RULINGS_2026-11-17_1037_1040_round2_start.md:9-17` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:3-12`

The dated originals correct the broad timing in the dispatch.

## Packet line 66

> **Proposed comparison.** Hold the G_direct learner, loss, training/threshold selection and nested day folds fixed. Add the specified features to its 111 history columns at each level. Fit each policy on the training days and evaluate on the outer days. Each swap receives a score, and the highest-scoring swap is executed only above the tuned gate. L4 explicitly combines L2 and L3. The table gives the draft’s inputs rather than assuming every successive row includes every preceding block.

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:14-28` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:88-92` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:109` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:122-129` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:147-160`

## Packet line 68

> G_direct’s 111 columns summarize 21 history frames through ranks and counts, outgoing and incoming object summaries, their differences, and window context. The network receives neither maps nor raw temporal sequences. Training-side weighted standardization clips standardized inputs to [−10, 10]. Layer normalization precedes fully connected layers of 64, 32 and one unit, with SiLU activation in the two hidden layers. Each update draws 8,192 action rows with replacement using hierarchical weights, then applies ordinary batch mean-squared error to gain/100. AdamW uses a learning rate of 0.001 without gradient clipping. The candidate training budgets are 1,000, 3,000 and 10,000 updates. For each outer fold, inner out-of-fold predictions select budget and gate by all-window day-equal U. The 12 gate settings include all-off, rate-based thresholds through all-on, and a zero threshold. Within 0.000001 mm of the best U, ties favor lower action rate, fewer updates and then the earlier grid entry. Refit on the outer training days and carry the numeric threshold onto the test days.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:122-129` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:145-160` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:14-16` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:63` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:79-92` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:124-134` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:7-12` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:9`

Sampling carries the weights. Addendum 02 fixed the previously open gradient-clipping setting. P_diff substitutes window rows and its own target.

## Packet lines 70–76

> | Level | Additional information available to the learner | What obtaining it entails |
> |---|---|---|
> | L0 | None. The original history-based G_direct. | History is available at decision time. |
> | L1 | Native Top-1 mode probability, mode entropy, spread of six endpoints, and each outgoing/incoming object’s anchor-position distance to the native Top-1 trajectory at closest approach. | One native predictor forward. |
> | L2 | Per swap, mean displacement of the Top-1 trajectory from native, change of Top-1 mode, L1 change in mode probabilities, and change in entropy. | Available without truth. Using it live requires evaluating the full swap menu. The development outputs are already stored. |
> | L3 | For both outgoing and incoming objects, closest distance and time to the **actual ego trajectory** over the next three seconds, plus future validity. | Privileged. Constructing these columns uses observed ego and other-object futures. Neither ego error nor action gain is an input feature. |
> | L4 | L2 swap-output features and L3 future-geometry features together. | Privileged, with the full swap menu. |

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:14-28`

L3’s short label excludes ego future as a feature block; the feature calculation and access rule explicitly use its positions.

## Packet line 78

> The comparison would use only development data. Stored outputs avoid new motion-predictor forwards or retraining for the proposed experiment. Extracting future geometry requires a development-truth read, the split check and an access-log entry. At the 19 November 15:53 cutoff the log contained 46 numbered entries. Reads are recorded by purpose, fields, window count and registration/unlock record. The draft estimated about three GPU hours for the G_direct part of one run and 12–15 hours of compute for the five levels. L3 also needs one read to generate future features. These are planning estimates. Exact feature definitions, whether to add a deletion learner, and independent review before freeze were left open.

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:12-16` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:26-28` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:45-53` · `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md:3-4` · `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md:456` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1553_option_C_and_round27.md:23`

The count is of numbered entries, not new or independent datasets. No log contents are reproduced.

## Packet line 80

> **What each level would report.** Give U with its nominal band, action rate, fraction harmful among actions taken, U / mean H, within-window rank correlation of predicted scores with actual gains, and predicted versus realized means on acted windows. Report per system and across three systems. In the inherited rules, a zero headroom denominator or empty conditional support is undefined. For the inherited E-sel rank measure, use only windows with L ≥ 2. Compute average-rank Spearman within each window, omitting undefined cases (fewer than two scored actions or a constant variable). Aggregate the valid correlations within recordings, then days, with equal weight at each level. Report valid window and day counts. When acted-window support differs across systems, its conditional means have per-system bands and a three-system point summary. Also report forced-action U with the threshold at −∞ and paired differences between levels on the same days. Forced action tests ranking without the abstention gate.

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:30-43` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175-189` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:200-203` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md:11-17` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:22` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:262` · `cl231_policy_stage_real_run/REPORT_CL231.md:1082-1083`

Addendum 02 restricts E-sel to L ≥ 2. Addendum 01 governs acted-window conditional bands.

## Packet line 82

> **How the draft would read the results.** “Clearly exceeds Δ” requires the lower end of the nominal band for three-system mean U to exceed Δ. A point above Δ alone receives a point-only description. This is stricter than the first-round positive control. The draft specifies these patterns.

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:34-43` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:194`

The frozen positive control uses a point criterion, while B proposes a lower-bound criterion for U.

## Packet lines 84–89

> | Observed pattern | Interpretation proposed in the draft |
> |---|---|
> | L3 clears Δ and L0–L2 do not | The draft attributes the missing information to which objects will approach the ego vehicle and claims that history cannot predict this proximity. |
> | L3 does not clear Δ, but L2 or L4 does | The draft interprets the result as support for dependence on the predictor’s action-specific response. L4 alone combines two sources of information. |
> | L1 clears Δ | Low-cost native-output information warrants testing a deployable policy in a later registration. |
> | No level clears Δ | Examine learner adequacy, including its in-sample L4 fit. This outcome alone cannot identify the reason for failure. |

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:34-43` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:7-12` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:38`

Interpretations are candidate readings to judge. The four lines are not an exclusive decision tree.

## Packet line 91

> A band that fails to clear Δ can still admit gains above it. Some patterns overlap and others have no specified reading. A paired difference addresses the increment from a feature change. A gain for this learner with privileged inputs cannot establish that another learner could not predict proximity from history. In particular, L3 geometry can carry information about the ego future through the distance calculation, and success at L4 alone does not separate the two feature blocks.

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:16-28` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:34-43` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:9` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:16` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:38-43`

Logical implications of the recorded feature sets, inequalities and pairwise contrasts.

## Packet line 93

> ### What the later experiments tested

`cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:44-57`

## Packet line 95

> **Donor placebo (CL240).** Keep the native forecast and every swap’s output displacement fixed. Replace the native error trajectory with a same-seed donor error from another day in the same speed tier, scale it to the recipient’s error magnitude and construct a pseudo-future. Draw 20 times with replacement from the 20 closest eligible native-error ranks, re-maximize over swaps each time and average. The three-system mean H was 63.90 mm on actual futures and 49.61 mm on donor targets. The donor-to-actual ratio of those three-system means was 0.7764 (the mean of per-system ratios was 0.7775), with a paired difference of 14.29 [10.25, 18.33] mm. The ratio fell between the prewritten 0.60 and 0.85 cutoffs, where the rule calls for reporting the fraction without either qualitative conclusion.

`cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:20-32` · `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:49-55` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:9-21` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:55-68` · `cl240_placebo_truth_and_round2/FINDINGS_CL240_2026-11-17.md:3-7` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:19` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:53-55`

## Packet line 97

> With actual error direction supplied retrospectively, a first-order projection of each swap’s output displacement against that direction closely tracked the action-gain ranks. Median within-window Spearman correlations were 0.9999, 1.0000 and 0.9999 across the three systems. Reversing the error direction retained about 71% of headroom and averaging headroom after 90° and 270° rotations retained about 17%. This establishes sensitivity to the scoring target.

`cl240_placebo_truth_and_round2/REPORT_CL240.md:13-21` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:206-212` · `cl240_placebo_truth_and_round2/PLACEBO_TRUTH_SPEC_v1_0.md:22-32` · `cl240_placebo_truth_and_round2/FINDINGS_CL240_2026-11-17.md:10-14` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:73` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:157-167`

## Packet line 99

> **Uses of swap outputs (CL253).** On all windows, E1 compared two S policies and E2 two gated corrections. Each pair used ridge predictions with the same native multimodal-output features. One version also received 120 pooled swap features, the mean and standard deviation of displacement for each time and coordinate across all legal swaps. Both S versions still scored the full swap menu. Experiment B instead gives its gain network separate features for each candidate action. On replaceable windows E3 compared swap votes for a mode change with switching to the runner-up mode using the native probability gap. Both had a 5% quota, with the voting arm restricted to windows with a positive flip fraction. At the same quota and with a fixed correction, E4 added flip-fraction rank and E5 displacement-magnitude rank to the native-output gate rank. Each used the native gate alone as comparator. All five paired band upper bounds were below Δ, and none had a positive lower bound. The prewritten rule closed these three uses for this predictor on nuPlan development. S nevertheless gained over calibration using a predicted error direction to score the swap menu.

`cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:9-29` · `cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:392-399` · `cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:73-84` · `cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:86-112` · `cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:131-151` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:17-23` · `cl248_forward_information/SPEC_CL248_v1_1.md:17-24` · `cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:73-83` · `cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:88-116` · `cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:18-29` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:14-26`

The 5% quota is a cap for the voting arm when fewer eligible windows have a positive flip fraction.

## Packet line 101

> **One forward versus a swap menu (CL259 and CL290).** In CL259, S exceeded N6 by +2.50 [+0.63, +4.37] mm, with Δ inside the band. It also exceeded a policy using a speed-rank-matched other day’s stored swap menu by +3.24 [+0.86, +5.62] mm. In three additional CL259 controls, keeping only the predicted residual direction changed S’s gain by −5.317 [−8.737, −1.898] mm relative to S. Substituting another window’s residual prediction from the same fold and speed tier gave −0.445 [−1.214, +0.324] mm over C-med. S exceeded that control by +8.065 [+4.974, +11.156] mm. Sampling up to 58 legal swaps without replacement gave +6.815 [+4.041, +9.590] mm over C-med, retaining 89.4% of S’s mean increment.

`cl259_direction_prior_selection_controls/REPORT_CL259.md:19-35` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:41-53` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:43-55` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:62-78` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:32-46` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:62-64` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:14-28` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:61-69` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:55` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:63-69`

## Packet line 103

> CL290 then allowed a tuned donor-menu rule (T1) to override N6, and a rule using the recipient’s own swaps (T2) to override T1. T1’s point gain exceeded N6’s, so T1 was the pre-specified comparator for T2. T2 − T1 was +1.36 [−0.03, +2.76] mm and T1 − N6 was +0.15 [−1.18, +1.49] mm. Both upper ends were below Δ and both bands contained zero. The carry rule kept N6 and dropped T1 and T2.

`cl259_direction_prior_selection_controls/REPORT_CL259.md:19-35` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:41-53` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:43-55` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:62-78` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:32-46` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:62-64` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:14-28` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:65`

The tested sequence and its carry rule are unchanged. The interpretation shared with the other controls now appears in the consolidated paragraph.

## Packet line 105

> Two further CL290 controls help delimit the mechanism claim. M1 kept N6’s firing and step sizes and changed the direction to the full predicted residual. N6 − M1 was −0.27 [−0.82, +0.29] mm. M2 substituted a donor’s predicted residual and reapplied the recipient’s gate. M2 − calibration was −6.74 [−10.20, −3.28] mm. Replacing the prediction can change both sign and firing.

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:43-55` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:57-60` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:66-85` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:14-28`

## Packet line 107

> Running Addendum 05 as drafted would measure adjusted headroom associations and compare window and action choices for G_direct on reused development data. It could not establish held-out repeatability or explain gains of the later N6 and S policies. Dropping 05 leaves its adjusted associations and difficulty-gate comparisons unmeasured and preserves the frozen policy results. Running B as drafted would measure gains from its specified feature sets with a fixed learner on reused development data, subject to the stated compute cost, future-feature read and resolution of the development closure. It could not establish an information-theoretic limit or held-out performance. Dropping B leaves its matched feature-level comparisons unmeasured and preserves the findings for the policies, menus and gates already tested.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:5-9` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:22-55` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:12-28` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:30-47` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-16` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:7-10` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:45-57` · `cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:18-29` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:63-69` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:32-46` · `cl343_gate_round27_after_precheck/GATE_RECORD_ROUND27_AFTER_PRECHECK.md:34-38`

Paired run and omission consequences for each draft. The later experiments are evidence about particular comparisons.

## Packet line 109

> **Question 2.** Would you run Experiment B as drafted, reduce it to specified levels, drop it with disclosure, or handle it another way? For each option, state what the paper could establish and what would remain unresolved. If retaining levels, identify the comparison each one buys, the learner and information available at decision time, and how you would interpret a positive, negative or inconclusive result. Explain how the work fits the 21:52 closure or what change of scope it would require. If dropping levels, identify the evidence that bears on them and the claim the paper would forgo.

`cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:44-57` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:14-47` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-16`

## Packet line 111

> ## Reply format

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:50-54` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:95-102`

## Packet line 113

> Give two numbered answers in question order. Use at most 1,100 words for those answers and the change-condition facts. Limit only the reason for each choice to five sentences. Use bullets or a compact table for the requested specifications and the consequences of each listed alternative and any alternative you propose. You may cite a rule or table row by name. Finish with the two standing answers below. The complete missing-facts list is outside both limits.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:50-54` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:37-42` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:52-57` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:95-102` · `cl343_gate_round27_after_precheck/DISPATCH_CODEX_REVISE_PACKET_ROUND27_v2.md:22-26`

The existing 1,100-word limit is retained for the choices and change-condition facts. The sentence limit applies only to each reason.

## Packet lines 115–116

> 1. For each choice, which one fact absent from this packet would most change your answer, and how?
> 2. Which facts did you need and fail to find anywhere in the packet? List every one, or write “none”.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:95-102`

## Changed-sentence checks

Each entry identifies the exact changed text or its immediate context from the indicated v2 line and the original for that check. Text removed to resolve the repeated omission claims is accounted for in the changes table.

**Line 13** For all-window development gains, each day has equal weight. Within a day each recording has equal weight, and within a recording each window has equal weight.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71`

**Line 13** The 1% margin is a provisional operational reference. Crossing it alone does not establish practical importance.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:73`

**Line 15** The day-equal summaries of its within-window score-versus-gain rank correlations were approximately 0.010, 0.025 and 0.007, each from 2,432 valid windows across 40 days.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:22` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:262` · `cl231_policy_stage_real_run/REPORT_CL231.md:1082-1083`

**Line 17** C-med calibrates every scorable window by subtracting a signed error trajectory. In each speed decile, training-side replaceable windows have equal weight in the median taken separately at each time and coordinate.

`cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:7-11` · `cl253_swap_information_final_and_cg_f1/code/cl253_run.py:219-236`

**Line 17** S and N6 add increments only on replaceable windows and retain C-med elsewhere or when they abstain.

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:15-18` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:43-49`

**Line 17** Both use ridge regression to predict the 30-by-2 calibrated residual from 36 window features (18 context features, N/100, L/100, ego speed and 15 native-output summaries).

`cl248_forward_information/SPEC_CL248_v1_1.md:17` · `cl253_swap_information_final_and_cg_f1/code/cl253_run.py:262-270`

**Line 17** Each policy tunes its own parameters on training folds.

`cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:73-79` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:52-57`

**Line 19** S scores the full swap menu against its predicted target. When its best swap clears the gate, it adds that swap’s trajectory displacement to the calibrated forecast.

`cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:17-21` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:45-49`

**Line 19** N6 needs one predictor forward. In training speed decile k, let vₖ be the first right singular vector of the uncentered residual trajectories, scaled to unit mean displacement magnitude, and mₖ their median trajectory magnitude. N6 subtracts a correction of +κmₖvₖ or −κmₖvₖ from the calibrated forecast, in consistent distance units. The sign comes from the projection of the predicted residual onto vₖ. Its absolute value must exceed the tuned gate. A zero projection or an empty training decile yields abstention. The step multiplier κ is tuned on training folds.

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:48` · `cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:52-57` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:43`

**Line 19** Native-swap H bounds gains over the native forecast for legal swaps. It does not bound either S’s gain over calibration or N6’s direct correction.

`cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:267-271` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:182` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:7-11` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:43-49`

**Line 21** The prewritten window-removal flag required a remaining mean ≤0.

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:37` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:39` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:45`

**Line 21** Removing N6’s two largest-gain days retained 87.95% of the original mean, and seven of ten speed strata contributed positively.

`cl290_own_swap_override/part0/REPORT_CL290_PART0.md:40` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:42` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:49-50`

**Line 21** None of the planning flags fired for N6 − C-med or S − N6, so both planning gains kept their original point values. These checks leave the association with native error and candidate count unresolved.

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:29-39` · `cl290_own_swap_override/part0/REPORT_CL290_PART0.md:37-53` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:44-55`

**Line 25** Fourteen of the 27 IDs occurred in development. Of the 86 dates, 44 occurred in predictor training and 29 in development.

`cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:22-32`

**Line 27** The exposure plan separately reports U, mean H and native error by four indicators. They record whether the vehicle ID occurred in development, whether it occurred in predictor training, whether the date occurred in development, and whether it occurred in same-city predictor training. It also reports unseen-minus-seen contrasts with nominal bands. Differences in routes and cities limit these comparisons to observational evidence.

`cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140-145`

**Line 27** Under the existing policy rules, final policies are fitted on all 40 development days.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:164`

**Line 27** Features, fitted parameters, thresholds and analysis code are sealed before any confirmation input is read. Generate and seal all confirmation actions before joining labels.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209`

**Line 27** Confirmation-side fitting or policy selection would require an explicit amendment. The existing plan leaves the support, comparison and reading for any added difficulty analysis to be specified before unlock.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:164` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:10` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:7-9` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:23-28` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:45-57`

**Line 33** P_diff uses the network, fitting and seed rules described for G_direct below, sampling window rows and predicting difficulty.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:13-20` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:124-134`

**Line 46** Report action rate both as acted windows divided by evaluated windows and as the all-window day-equal mean of the action indicator.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:181`

**Line 46** For a conditional mean, select the eligible windows first, then re-average within the remaining recordings and days and give the counts at all three levels. Dividing all-window U by the raw action fraction need not give that mean.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175-177` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:181`

**Line 46** For a policy realization ratio, divide mean gain by mean oracle headroom on the same support within each system. The three-system summary is the arithmetic mean of those ratios. A zero denominator makes the system ratio undefined, and any undefined system makes the summary undefined.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:182` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:187` · `cl231_policy_stage_real_run/REPORT_CL231.md:217`

**Line 53** The draft leaves the AUC’s binary label, continuous score and weighting unspecified.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:51`

**Line 56** Matching the eventual action count requires the entire batch’s label-free policy decisions and difficulty scores. It needs no outcomes. A gate for individual arriving windows needs a budget or threshold set in advance. Held-out references must preserve the action-before-label rule.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:22-32` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209`

**Line 58** Pre-specifying conditional summaries on held-out recordings would test repeatability there. Sparse cells or constant ranks may leave some contrasts undefined. The 15:46 ruling names the conditional analyses but supplies no new difficulty reference, cell rule or cutoff for N6 and S.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:7-9` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:46-55` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:235-238` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:262` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:45-57`

**Line 68** G_direct’s 111 columns summarize 21 history frames through ranks and counts, outgoing and incoming object summaries, their differences, and window context. The network receives neither maps nor raw temporal sequences.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:63` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:84-88` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:9`

**Line 68** Training-side weighted standardization clips standardized inputs to [−10, 10]. Layer normalization precedes fully connected layers of 64, 32 and one unit, with SiLU activation in the two hidden layers.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:92` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:124`

**Line 68** Each update draws 8,192 action rows with replacement using hierarchical weights, then applies ordinary batch mean-squared error to gain/100. AdamW uses a learning rate of 0.001 without gradient clipping.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:125-128` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:7-12`

**Line 80** For the inherited E-sel rank measure, use only windows with L ≥ 2. Compute average-rank Spearman within each window, omitting undefined cases (fewer than two scored actions or a constant variable). Aggregate the valid correlations within recordings, then days, with equal weight at each level. Report valid window and day counts.

`cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:22` · `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:262` · `cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:200-203`

**Line 86** The draft attributes the missing information to which objects will approach the ego vehicle and claims that history cannot predict this proximity.

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:9` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:38`

**Line 91** A gain for this learner with privileged inputs cannot establish that another learner could not predict proximity from history.

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:9` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:16` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:38-43`

**Line 95** The donor-to-actual ratio of those three-system means was 0.7764 (the mean of per-system ratios was 0.7775), with a paired difference of 14.29 [10.25, 18.33] mm.

`cl240_placebo_truth_and_round2/REPORT_CL240.md:17-20` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:53-55`

**Line 97** Reversing the error direction retained about 71% of headroom and averaging headroom after 90° and 270° rotations retained about 17%.

`cl240_placebo_truth_and_round2/REPORT_CL240.md:71-73` · `cl240_placebo_truth_and_round2/REPORT_CL240.md:157-167`

**Line 99** On all windows, E1 compared two S policies and E2 two gated corrections. Each pair used ridge predictions with the same native multimodal-output features. One version also received 120 pooled swap features, the mean and standard deviation of displacement for each time and coordinate across all legal swaps. Both S versions still scored the full swap menu.

`cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:73-84` · `cl248_forward_information/SPEC_CL248_v1_1.md:17-22` · `cl248_forward_information/SPEC_CL248_v1_1.md:33-38` · `cl282_codex_definition_memo_cl253/DEFINITION_MEMO_CL253_F0.md:21`

**Line 99** Experiment B instead gives its gain network separate features for each candidate action.

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:14-28`

**Line 99** On replaceable windows E3 compared swap votes for a mode change with switching to the runner-up mode using the native probability gap. Both had a 5% quota, with the voting arm restricted to windows with a positive flip fraction.

`cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:88-102`

**Line 99** At the same quota and with a fixed correction, E4 added flip-fraction rank and E5 displacement-magnitude rank to the native-output gate rank. Each used the native gate alone as comparator.

`cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:104-116`

**Line 99** All five paired band upper bounds were below Δ, and none had a positive lower bound. The prewritten rule closed these three uses for this predictor on nuPlan development. S nevertheless gained over calibration using a predicted error direction to score the swap menu.

`cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:18-29` · `cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:392-399`

**Line 101** In three additional CL259 controls, keeping only the predicted residual direction changed S’s gain by −5.317 [−8.737, −1.898] mm relative to S.

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:61-62` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:66`

**Line 101** Substituting another window’s residual prediction from the same fold and speed tier gave −0.445 [−1.214, +0.324] mm over C-med. S exceeded that control by +8.065 [+4.974, +11.156] mm.

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:66` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:67-68`

**Line 101** Sampling up to 58 legal swaps without replacement gave +6.815 [+4.041, +9.590] mm over C-med, retaining 89.4% of S’s mean increment.

`cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:67` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:55` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:69`

**Line 103** CL290 then allowed a tuned donor-menu rule (T1) to override N6, and a rule using the recipient’s own swaps (T2) to override T1. T1’s point gain exceeded N6’s, so T1 was the pre-specified comparator for T2. T2 − T1 was +1.36 [−0.03, +2.76] mm and T1 − N6 was +0.15 [−1.18, +1.49] mm. Both upper ends were below Δ and both bands contained zero. The carry rule kept N6 and dropped T1 and T2.

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:43-55` · `cl290_own_swap_override/DESIGN_CL290_v0_1.md:62-78` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:32-46` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:62-64` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-19`

**Line 105** Two further CL290 controls help delimit the mechanism claim. M1 kept N6’s firing and step sizes and changed the direction to the full predicted residual. N6 − M1 was −0.27 [−0.82, +0.29] mm. M2 substituted a donor’s predicted residual and reapplied the recipient’s gate. M2 − calibration was −6.74 [−10.20, −3.28] mm. Replacing the prediction can change both sign and firing.

`cl290_own_swap_override/DESIGN_CL290_v0_1.md:57-60` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:66-85`

**Line 107** Running Addendum 05 as drafted would measure adjusted headroom associations and compare window and action choices for G_direct on reused development data. It could not establish held-out repeatability or explain gains of the later N6 and S policies. Dropping 05 leaves its adjusted associations and difficulty-gate comparisons unmeasured and preserves the frozen policy results.

`cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:5-9` · `cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:22-55` · `cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:7-10` · `cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:45-57`

**Line 107** Running B as drafted would measure gains from its specified feature sets with a fixed learner on reused development data, subject to the stated compute cost, future-feature read and resolution of the development closure. It could not establish an information-theoretic limit or held-out performance. Dropping B leaves its matched feature-level comparisons unmeasured and preserves the findings for the policies, menus and gates already tested.

`cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:12-28` · `cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:30-47` · `cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:14-16` · `cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:18-29` · `cl259_direction_prior_selection_controls/REPORT_CL259.md:63-69` · `cl290_own_swap_override/part1/REPORT_CL290_PART1.md:32-46`

**Line 113** Give two numbered answers in question order. Use at most 1,100 words for those answers and the change-condition facts. Limit only the reason for each choice to five sentences. Use bullets or a compact table for the requested specifications and the consequences of each listed alternative and any alternative you propose. You may cite a rule or table row by name. Finish with the two standing answers below. The complete missing-facts list is outside both limits.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:37-42` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:52-57` · `cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:95-102` · `cl343_gate_round27_after_precheck/DISPATCH_CODEX_REVISE_PACKET_ROUND27_v2.md:24` · `cl340_precheck_round27/PRECHECK_ROUND27_v1.md:111-117`
