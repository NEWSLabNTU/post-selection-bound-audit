# Independent verification of the packet audit

All supplied SHA-256 values matched, including the brief, its four inputs and the 39 source files identified in the earlier dispatch. I count a finding as MUST when the missing information could plausibly have changed advice used in a decision or forecast scoring still in force. “Possibly” describes a counterfactual inference. An answer to a different question is not a vote.

**Source key.** Citations use original one-based lines. P/C/F followed by a round number mean `PACKET_ROUND<n>_v1.md`, `response_codex/RESPONSE_ROUND<n>.md` and `response_fable52/RESPONSE_ROUND<n>.md` in that round’s `cl*_external_view_round<n>` directory. A2–A10 mean CL265’s `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_<n>.md` (A2 and A3 end in `_SKELETON.md`). W is CL205’s frozen WOMD training registration. N01/N02 are the CL236/CL275 noise-registration drafts v0.1/v0.2. N and NA are CL275’s frozen noise registration and frozen Addendum 01. D, K and KS are CL290’s `DESIGN_CL290_v0_1.md`, `part1/REPORT_CL290_PART1.md` and `SUPPLEMENT_01_CL290_PART1.md`. Stage 2 is CL134’s `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md`. R plus a time identifies the ruling with that time in its filename in CL265, CL275 or CL318. J22/J23/J24 are the round rulings in CL311/315/320. Times are UTC+8.

## 16.1 · Which W1 baseline was being compared?

| Claim | Verification and original source |
|---|---|
| The packet separated the baseline choice from the speed gate. | Verified. A3 described a training fit without its restrictions. B2 gave an application gate but omitted the training-fit gate. The draft restricted both to initial speed ≥0.5 m/s and kept S0 below it. P16:17–29,42,51–59. A2:37–48. |
| The harm and the projected benefit came from a different fit. | Verified. CL254 fitted deciles on all training egos. Its −32.75 mm was one cell’s contribution to the all-window mean. Discarding both low-speed cells leaves 3.02 − 0.07 + 11.00 = +13.95 mm. No band or rerun of the doubly gated fit accompanied that sum. SPEC_CL254_v1_1.md:65–70. REPORT_CL254.md:23–52. A2:68. |
| Training support and the 0.93 ratio were mischaracterised. | Verified. Of 51,814 training egos, 4,585 started below 0.5. The filter uses whole-clip displacement. The error ratio was 403.72/435.30 = 0.9274 for high-speed training versus high-speed filter-passing development egos. The 0.9392 bias ratio concerns the 3 s longitudinal error. REPORT_CL254.md:12–17,58–65,87–95. P16:17,28. |

**Chronology.** Commit `a725576` records A2 at 11:44:49. The 11:46 ruling commissioned the consultation. A3 records the reply before its 12:00:57 commit. R1146:7–17. A3:3–11. R1202:11–16.

**Consequence.** Codex **possibly** changes A2 versus A3 or its 0.80 W3 forecast. It used the excluded cell against A3 and treated +13.95 as measured. It also gave an independent reason for C-eval: direct replication of the increment after evaluation-fold calibration. C16:1–3,13.

**Verdict.** Confirmed as MUST.

**Handling.** Covered by the **W1 baseline re-ask**. Give the S0, C-eval and C-train alternatives, both gates, training counts, filter definition, six cell contributions, their weights and the two restricted ratios above. Distinguish measured all-speed training −18.34, evaluation-fold correction +13.66, selection over that correction +7.62, filter-passing cells’ +14.48 contribution and reconstructed +13.95 mm. Explain that C-eval fits all-speed deciles on replaceable scenarios in other folds and applies the table to all, with the specified sparse-stratum fallback. Each choice defines a different residual. Selection still fits its ridge and tunes on nested scenario folds. Give the 11:46 and 12:02 decisions, W3’s separate role, the descriptive C-eval−C-train contrast and the original P7 event. A2:50–56. A10:151–169,249–254,310. REPORT_CL253.md:392.

## 16.2 · The W2 comparator rule already existed

| Claim | Verification and original source |
|---|---|
| The packet presented an unnamed comparator as an open specification issue. | Verified. It identified the pending six-arm comparison and asked for the most damaging omission. A2 already carried all six and the donor arm, prioritised any K_j with upper bound below Δ, selected the largest gain among qualifiers, then defaulted to maximum gain among N1–N6 if none qualified. P16:31,40,78. A2:53–55. |
| Both rules pick N6. | Verified for the delivered data. No K_j qualified and N6 gained 5.118 mm. “Deterministic” is slightly overstated for arbitrary data: A2 did not resolve equal largest gains. A3 added the lower-number tie-break within 0.000001 mm. REPORT_CL259.md:27–35,44–49. A3:62–63. |

**Chronology.** A2 preceded consultation, A3 followed it, and both preceded the real CL259 run at 13:06:37. A3:3–11. REPORT_CL259.md:9.

**Consequence.** Codex **possibly** changes what it names as missing. It could still prefer its simpler maximum-gain rule. C16:9.

**Verdict.** Confirmed as MUST for the adopted designation procedure.

**Handling.** Disclose in WOMD Addendum 04. “Before CL259 results, v0.2 prioritised comparators whose paired upper bound against selection was below Δ. After round 16, v0.3 chose the largest three-seed increment among N1–N6, resolving ties within 0.000001 mm by lower arm number. Both rules select N6 on the delivered results.”

## 16.4 · The placebo event and forecast population

| Claim | Verification and original source |
|---|---|
| “Another window’s future” changed the meaning of the placebo. | Verified. The recipient prediction and menu stay fixed. A same-seed donor residual comes from another day in the same speed tier among 20 nearest error ranks. Its mean norm is scaled to recipient error, a pseudo-future is constructed, swaps are maximised again, and 20 draws are averaged. WOMD uses other scenarios. CL240’s ratio of means was 0.7764 and mean of ratios 0.7775. P16:30,82. PLACEBO_TRUTH_SPEC_v1_0.md:22–32. REPORT_CL240.md:11–19,55. A2:24–28. |
| Population and external calibration were missing. | Verified. The question explicitly specified three seeds. A2 allowed two passers. Earlier nuPlan-trained probe checkpoints on disjoint WOMD shards gave H/native error of 13.8% and 15.4%, versus about 20% and 22% on nuPlan. Training examples and updates were each 68.9% of nuPlan. The label-free superset had 2,344,300 swaps over 5,858 scenarios, about 400 each before eligibility. P16:35–38,79–82. W:48–50,66. A2:60–62. REPORT_CL197.md:136–140. WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md:7–9. REPORT_CL250.md:3,11–19. |
| Three checkpoints had already finished. | Not verified. The packet blurred the plan with completion. CL250’s 06:39 status in A2 was already stale: the resumed job verified two final checkpoints shortly after its 10:25 start while the third seed was running. REPORT_CL250_PHASE_B.md:3,9–22. |

**Chronology.** A2 cites CL240 and the earlier CL250 aggregate before dispatch. The probe and training addendum date to November 15. The Phase B observations predate the question, but its completed report postdates it. Two-passer *forecast scoring* was specified later. A2:11–14,24–28. A10:218,299.

**Consequence.** Codex **possibly** changes 0.70 for the placebo or 0.65 for selection. Its reasons were similarity between futures and availability of aligned shifts. The probe measured hindsight headroom on other checkpoints. C16:14–15.

**Verdict.** Confirmed as MUST.

**Handling.** Disclose in WOMD Addendum 04. “Round 16 elicited three-seed point probabilities of 0.65 for W1 ≥ Δ_W, 0.80 for W3 ≥ Δ_W and 0.70 for a swap-placebo ratio in [0.6, 0.9], describing the placebo as another matched future. The registered procedure re-maximises the recipient menu against a scaled donor residual and averages the passing seeds’ ratios. Scoring with two passers is a later extension, identified with the original probabilities in P6–P8.” A10:141–144,210–218,309–311.

## 17.1 · Thresholds and their interval level

| Claim | Verification and original source |
|---|---|
| The packet omitted the level, aggregation and three-seed paper rule. | Verified. The 80% intervals requested for forecasts were distinct from the sampling bands used for paper sentences. N01 specified nominal 98.75%. N02 specified city-stratified day-studentized means, paired percentile ratios, per-seed decisions and agreement across all three. P17:22–36. N01:23. N02:24–25,66–81. REPORT_CL183.md:58–63. |
| The earlier alternatives and unresolved margin were available. | Verified. N1 used upper ≤0.25 or point ≥0.50. N2 used R ≥0.85 or R ≤T+0.10. The lead explicitly asked about the unsupported margin. R1242:5–9. N02:72–81. |
| The frozen rule was externally endorsed at its final level. | Not verified. The lead approved the merged thresholds. Subsequent review specified precedence and boundaries. Round 24 addressed the WOMD level and explicitly amended its draw count. R1242:13–20. R1352:9–13. N:86–103. J24:7–12,23–25. |

**Chronology.** R1352:9 establishes N02 → round 17 → v0.3 → review → freeze. N02 shared a commit with v0.3. N1b and the final merged branches came later.

**Consequence.** Codex **possibly** revises its 0.20/0.50 and 0.80/0.20 cutoffs. It gave no level and allowed a wholly negative S band in its low branch. Fable **yes** on procedure, **possibly** on numbers. It specified paired 95%, a 0.25 upper limit for weak retention, a negative-band warning and monotonicity within uncertainty. C17:29–45. F17:37–43,49–64.

**Verdict.** Confirmed as MUST.

**Handling.** Covered by the **noise-threshold re-ask**. Include the earlier alternatives, both answers’ levels and cutoffs, their wording, the lead’s approval and subsequent review. Give 2,915 windows, 40 vehicle-days, window→recording→day weighting, 10,000 common city-stratified day draws, studentized mean and paired ratio bands, and every denominator and support in 17.3. At 0.1 m, check first for either method with all three lower bounds >0.50, then both methods with all three upper bounds ≤0.20, otherwise report numbers. Explain N1b’s equal search count and √14 joint displacement. For N2, require bitwise zero replay and R(0.01) ≥ R(0.1) by point for each seed. Then check any upper <0 (report R<T and investigate), all lower ≥0.80, all lower ≥0.50, then all containing zero with upper ≤0.20, else numbers only. Give the corresponding readings: at least 80% retained by the lower bounds, a majority stable, indistinguishable from sensitivity at 0.1 m, or numerical reporting only. Reserve numerical-accident language for 0.01 m. Explain zero denominators, T=1, undefined draws, missing predicates and the all-three gate. WOMD uses scenario-equal paired percentile bands on 20,000 rows, first 2,000 shared with frozen items, nominal 98.75% for alignment. Ask about the thresholds at that level. N:39–49,86–103,112–114. NA:38–43. A10:216–228. J24:11.

## 17.2 · Two targets for the forecasts

| Claim | Verification and original source |
|---|---|
| The packet specified a per-seed ratio but left the forecast target ambiguous. | Verified. It asked for one median and 80% interval per quantity. N02 reported both individual seeds and their arithmetic mean and scored the reviewer per seed. P17:22,33–34. N02:35,56–66. |
| The two answers committed to different populations. | Verified. Codex specified one seed. Fable specified the three-seed mean with a separate approximate ×1.3 spread. The freeze scores that spread relative to the observed mean. C17:3. F17:1. N:65,82. |

**Chronology.** N02 preceded the question. The respondents’ targets and separate hit conventions came afterwards. R1352:9. N:65–82.

**Consequence.** Codex **no** on changing to an explicitly individual-seed target. Fable **yes** on the target under that instruction. Neither text establishes what new medians it would give.

**Verdict.** Confirmed as MUST for interpreting the live forecast scores.

**Handling.** Disclose through a new addendum to the frozen noise-controls registration. “The packet requested one forecast per quantity. Codex’s intervals apply to individual seeds and Fable’s to the arithmetic mean of three, with a separate factor-of-1.3 check against the observed mean. Hit counts use those respective populations.” N:82 already records the scoring convention.

## 17.3 · What transfer and retest divide by

| Claim | Verification and original source |
|---|---|
| The two ratios have different numerical denominators. | Verified. T averages two incoming ratios into the original target, whereas R scores its original winner on the perturbed target relative to perturbed S0 and divides by perturbed H. Qualification: the packet actually stated both definitions. Its equivalence language and three-part interpretation obscured the distinction. P17:13,24,29. N02:24–25,47–51,77–81. |
| Support and winner conventions were incomplete. | Verified. Signed losses are retained, source abstention and nonreplaceable windows contribute zero to search means, and the means cover 2,915 windows/40 days. Same-action share uses candidate-bearing windows, deterministic ties and both-abstain in the denominator only. Constant or too-short lists give undefined rank correlations. PROMPT_CL168_cross_seed_s2_s3.md:13–30. cl168_cross.py:91–100,179–191,354–357. N:57–60. |
| Calibration and placebo details were available. | Verified. Averaging the two incoming ratios for each target gives 0.5561, 0.5454 and 0.51445 approximately. P17 repeated the matched-future shorthand from 16.4. REPORT_CL183.md:58–63. P17:17. PLACEBO_TRUTH_SPEC_v1_0.md:22–32. |

**Chronology.** CL168/183 and CL240 supplied the comparisons already quoted in P17. N02 supplied retest and the approximate bookkeeping before consultation. R1352:9.

**Consequence.** Codex **possibly** qualifies its recovered-fraction interpretation or calibration around T=0.54. Fable **yes** on its assertion of a common denominator, **possibly** on its stability rule. It explicitly queried clipping, support, placebo re-maximisation and denominator variation. C17:12,23,39–45. F17:47–58,72–77.

**Verdict.** Confirmed as MUST.

**Handling.** Covered by the **noise-threshold re-ask**. Include the original and perturbed references, signed numerator, abstentions, ties, support, weighting, ranks, target-specific T values, the true placebo construction and its two 78% summaries. Define S=(R−T)/(1−T) on common resamples. The three shares are descriptive approximations. The experiment does not score the ordinary cross-seed winner on the perturbed target, including when R<T. N:93–103.

## 17.4 · Numerical evidence available to forecasters

| Claim | Verification and original source |
|---|---|
| The median L was wrong for the population named. | Verified. With 1+14L full forwards, medians of 435 overall and 533 on candidate-bearing windows imply 31 and 38 respectively. P17:8. REPORT_CL248.md:248. |
| Empirical scales for the answers’ assumptions existed. | Verified. On 2,455 candidate-bearing seed-1 windows the best-to-runner-up gap had quartiles 0.057, 0.499 and 2.718 mm. Legal deletion headroom averaged 27.71 and 32.27 mm for seeds 1 and 2. Top-1 uses maximum predicted probability. A seed-2 slot-order comparison saw zero Top-1 changes over 69,776 swaps in 100 windows. REPORT_CL182.md:114,875–879. REPORT_CL152.md:42. CL131 model_adapter.py:65–67. REPORT_CL137.md:9–12,48. |

**Chronology.** The nuPlan reports preceded the consultation on the same models. Stage 2:94–98 already recorded the slot-order check. The later N1b intervention was added at 13:22. N:43.

**Consequence.** **Possibly for both.** Codex used 31 draws to derive 5.6° and assumed three close rivals. Fable assumed a 40–60 mm removal benefit and roughly 1 mm top gaps. Slot-order invariance does not measure jitter-induced mode flips. C17:12,23,49. F17:13–18,29–33,68,79–80.

**Verdict.** Confirmed as MUST for the registered forecasts.

**Handling.** Disclose through a new addendum to the frozen noise-controls registration. “The median candidate-bearing window had 38 candidates, and available development measurements included a 0.499 mm median seed-1 winner gap and legal deletion gains of 27.71 and 32.27 mm on seeds 1 and 2. The slot-order check observed no Top-1 changes under its own intervention. The original forecasts apply to N1 and N2, while N1b has a separate reviewer forecast, the same draw count and √14 times N1’s joint displacement at equal per-object amplitude.”

## 18.1 · Boundary of the action digest

| Claim | Verification and original source |
|---|---|
| Option W implied that a digest authenticated the complete input. | Verified for the implication. It spoke of each action’s input tensor. The digest hashes name, dtype, shape and bytes of four object arrays. The adapter also receives map polylines, their mask and a target index. The object trajectory mask **is** covered. P18:7–9,37–38. CL131 common.py:21, semantics.py:108–114, ledger.py:89–99. |
| Separate checks were already specified. | Verified. CL286 required map and index checks, ordered keys, batch shape, offset and row position. Its seven open issues preceded the proposed amendment. SPEC_CL286_v0_1.md:52–56. NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_DRAFT_v0_1.md:3. |

**Chronology.** The old code and CL286 draft preceded consultation. R1538:10–14 places the answers before freeze and corrects the draft clock estimates.

**Consequence.** Codex **no** on full replay V, **possibly** on how much its extra digest proves. Fable **yes** under the existing digest: it explicitly required V if either full model-boundary coverage or the layout condition failed. The order check was feasible. The map was outside the digest. C18:17,27. F18:48–59.

**Verdict.** Confirmed as MUST.

**Handling.** Disclose through a new addendum to the frozen noise-controls registration. “The action digest covers the four object arrays, including the trajectory mask. The map, map mask and prediction-target index require separate checks. Codex selected full N2 replay, and Fable prescribed it when the digest lacks complete model-input coverage.” NA:13,20,24.

## 18.2 · A permutation can change a reported maximum

| Claim | Verification and original source |
|---|---|
| The packet omitted two order-sensitive subsets. | Verified. On L≥32, N1 takes draws 0–31 **from each slot** and N1b takes the first 448 draws **of the full sequence**. Moving a maximum across either boundary changes that statistic while preserving the full-window maximum. P18:15–18,31–36. N:30,41–49. |
| No individual draw requires a corresponding swap. | Verified. The comparison is between aggregate maxima on matched support. The CL286 synthetic fixture places peaks inside and outside the prefixes. SPEC_CL286_v0_1.md:62–64. N:49. |

**Chronology.** The frozen registration (`876ad09`) and fixture specification preceded round 18. The subsequent U32 reference correction does not create the prefix requirement. NA:13,34–36.

**Consequence.** Codex **no** on K: its independent tag check already covers each key, including later and short batches. Fable **possibly** changes its minimum checks. It required its positive-amplitude replay only for draw-to-swap pairing and reasoned that permutations leave pooled quantities invariant. Prefix membership supplies a different reason to check identity. C18:13. F18:23–25,42.

**Verdict.** Confirmed as MUST.

**Handling.** Disclose through a new addendum to the frozen noise-controls registration. “The tagged round trip includes later and partial batches because row permutations can change the candidate-count-matched maxima. Prefix fixtures check the first 32 draws per slot for N1 and the first 448 draws per window for N1b.” NA:18–19.

## 18.4 · Prior variation above the investigation threshold

| Claim | Verification and original source |
|---|---|
| The packet underspecified the observed range. | Verified. P18 gave an order of 0.00001 m. At highest precision the epoch-48 checkpoint had shown about 0.19 mm from changing batch position. Stage 2 also records a batch-flip bound of 0.000187 m. These may describe the same underlying check. P18:9,47. Stage 2:135–143. |
| The decision has two thresholds. | Verified. A difference above 0.0001 m requires investigation. The changed-batch tolerance is ≤0.001 m across trajectories with identical Top-1. Matched N2 replay is bitwise. NA:19–20. |

**Chronology.** Stage 2:134–140 records the November 13 precision and tolerance decisions. The investigation threshold was proposed in round 18 and then adopted.

**Consequence.** Codex **no** on the pass/fail tolerance. Fable **possibly** changes the investigation trigger or how it explains an exceedance. It explicitly distinguishes an unknown tail from a registered limit. It gives no formula deriving its trigger from the earlier observation. C18:31. F18:63–71.

**Verdict.** Confirmed as MUST for the live investigation rule.

**Handling.** Disclose through a new addendum to the frozen noise-controls registration. “The earlier highest-precision batch-position check on an intermediate checkpoint reached about 0.19 mm, and Stage 2 records a 0.187 mm batch-flip bound. An exceedance of 0.1 mm requires investigation before freeze. The changed-batch pass criterion remains at most 1 mm with identical Top-1.”

## 20.1 · Donors in the library and in M2

| Claim | Verification and original source |
|---|---|
| “Nearest in speed” omitted how donors were actually selected. | Verified. The pool uses replaceable windows in the same P3 tier on other days, sorted with the recipient by 1+abs(v₀) and window ID, then by rank distance with the lower rank first on a tie. It has no training-fold restriction. P20:22,42–47,54,58. SPEC_CL259_v1_2.md:65–66. REPORT_CL259.md:438. CL259 code/cl240_core.py:101–117. |
| Donor choice affects predictions and firing membership. | Verified, with distinct uses. T1 takes menus from the first K donors. M2 uses the first donor’s ridge prediction, the recipient’s axis and step, and a recomputed gate. Its model excludes the recipient outer fold and the donor fold when different. M1 fixes the original membership and length. D:51,59–60. KS:16,19. SPEC_CL290_PART1_v0_1.md:106. |

**Chronology.** CL259 was the completed experiment described in P20. The inherited pool existed then. The exact T1/M2 implementation and the reviewer’s choice of partner for M2 followed consultation. D:3–7,51,60. KS:16,19.

**Consequence.** **Possibly for both.** Codex proposed a nearest-speed training-day donor for the library and warned that exchanging predictions changes both sign and membership. Fable proposed training-fold/decile library donors, estimated about 32 training days, and proposed a same-decile other-day M2 partner. A restricted pool actually was part of its proposal. C20:9,41–43. F20:29–32,105–107,132.

**Verdict.** Confirmed as MUST for the transferred control and its attribution. The development library comparison is closed.

**Handling.** Disclose in WOMD Addendum 04. “The reviewer chose the existing rank-neighbour P3 donor pool for M2, using other eligible scenarios on WOMD without a training-fold restriction. M2 keeps the recipient’s step and frozen parameters, substitutes the donor prediction, which can use a different fitted ridge, and reapplies the gate. Its signed gain describes the resulting donor policy against C-eval.” A10:190–194,284.

## 21.2 · The WOMD hierarchy was never put to a vote

| Claim | Verification and original source |
|---|---|
| Q5 asked for a nuPlan held-out primary and Q7(b) asked for WOMD probabilities. | Verified. Neither solicited a WOMD hierarchy. The lead subsequently adopted the Fable ordering for both datasets and added W4. P21:92–98. R2152:5–10,14–19. |
| The earlier WOMD design and selection histories were omitted. | Verified. P21 described nuPlan C-med and best-of-six N6. It omitted the earlier W1–W3 design, pre-result W2 comparator rule, WOMD C-eval and separate training-only W3. S(F0) had beaten F1 and F3 on the same development data, a qualification P19/P20 had supplied. P21:9–30,98. A3:46–65,69–82. P19:22–23,121. P20:36. REPORT_CL253.md:392–399. |

**Chronology.** Commit `449a4a8` preceded CL259 results. CL290’s design and D/D outcome preceded P21. The W4 designation followed the answers at 21:52 and preceded WOMD evaluation truth. K:40–45,62–64. R2152:14–19. A8:73–82.

**Consequence.** **Possibly for both** if asked a new WOMD design question. Codex kept N6 as a method but proposed E1 first on held-out days. Fable put N6 first after refitting on the 40 development days and cited only N6 selection when discussing downward bias. Its WOMD probabilities cannot establish its WOMD design choice. C21:19–27,47–55. F21:15,51–62,83–87.

**Verdict.** Confirmed as MUST.

**Handling.** Covered by the **WOMD hierarchy re-ask**. Give the original three endpoints, pre-result comparator rule and tie-break, timing of N6’s selection and W4’s promotion, and S’s own feature-set selection. Give both baseline fits and gates from 16.1, retraining, nested scenario fitting, the passing-seed mean and Δ_W, and the four separate A–E readings. On nuPlan W4’s analogue was +5.12 mm, W2 +2.50 (B), W1 +7.62 and W3’s +13.95 was reconstructed. W1=W2+W4 on shared scenarios. E1 was a different nested comparison, D, with E2 also D. Give the carry default, descriptive arms, previous 98.33%/98.75% decisions and current marginal 95%, and ask whether W4 should lead and W2 be key secondary. Identify Q5’s dataset and the later cross-dataset ruling. A10:186–203,210–225,245–268. A8:247–257.

## 21.3 · Held-out population, permissible claims and WOMD forecasts

| Claim | Verification and original source |
|---|---|
| The two 40-day assumptions had no basis in the split. | Verified. Development had 40 vehicle-days, 14 IDs and 34 dates. Confirmation had 243 scheduled vehicle-days, 27 IDs and 86 dates. Of those IDs, 26 occurred in training and 14 in development. Of those dates, 44 occurred in training and 29 in development. The estimand uses eligible days. EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md:15–24. Stage 2:233–238. P21:9,96–98. |
| The standing reporting and unlock provisions were omitted. | Verified. Formal population inference was closed. Two nominal bands and wording governed by the wider band applied expressly to the **original four** parameters. The earlier draft proposed one challenger, three named references and specified primary and secondary comparisons. The lead separately confirmed unlock after the development exposure work. Stage 2:198–201,212–225. ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48–55. RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:4–10. |
| WOMD forecast context was also incomplete. | Verified. P21 omitted P19’s explicit baseline, the passing-seed definition of Δ_W and the distinct probe evidence in 16.4. The scenario count was a maximum and could not determine the uncertainty of the contrast. P19:121. P21:98. A3:69–77. W:48–52. REPORT_CL197.md:136–140. |

**Chronology.** The November 13 Stage 2 ruling, November 17 exposure and challenger documents, A3 and CL290’s realised default all preceded P21. The subsequent P11/P12 scoring convention was unavailable to respondents. K:62–64. A10:218,299,314–315.

**Consequence.** Both **yes** on their stated sample assumption and **possibly** on forecasts or the primary choice. Codex assumed comparable precision and used the development half-width. Fable explicitly used 40 days, computed state probabilities from those widths and treated about 5,900 WOMD scenarios as guaranteeing tight bands. The 40-day statements were explicit assumptions for forecasts, not express conditions for choosing the primary. C21:25–27,37–55. F21:57–63,73–87.

**Verdict.** Confirmed as MUST.

**Handling.** Covered by the **nuPlan held-out hierarchy re-ask**. Include the split and overlap counts, unknown eligible-day denominator, held-out recordings, conditional estimand, day weighting and the closed-inference wording. Give both original nominal bands (city-stratified day and vehicle-ID/date two-way cluster) and their limited scope. Identify the earlier maximum nested-gain challenger, fewer-forwards tie-break, H_cv/G_direct/P_del references, challenger gain versus Δ, challenger−G_direct secondary, negative-result carry, refit/freeze, single read, confirmed unlock order and exposure strata. State CL290’s conditional default and both D outcomes, the surviving baseline, N6 and S, descriptive M1/M2/N6-1se, both selection histories, the competing E1 and N6-first proposals and the lead’s reason for dropping T1/T2. Ask which primary and key secondary govern this family and which prior provisions they supersede. Separate WOMD’s retraining, C-eval, passer-based Δ and probe from nuPlan precision. P11/P12 retain Q7(b)’s explicit 98.33% events and probabilities, with any two-passer score identified as a later extension. D:79–83. R2152:15–19. A10:218,299,314–315.

## 21.4 · CL290 had no sentence for its negative M2 band

| Claim | Verification and original source |
|---|---|
| Both prewritten branches were inapplicable. | Verified. One required positive M2−C-med. The other required a band containing zero and positive N6−M2. The observed M2 band was [−10.20, −3.28] mm. The report explicitly recorded neither branch. P21 supplied the number and recomputed gate, but omitted the branch history. D:81. K:85–86. P21:55–56,77–80,94. |
| The interpretation transferred to WOMD. | Partly verified. M2 can change the fitted model, sign and acted set. M1 fixes length and membership. The first WOMD rewrite **did** infer a mechanism from M2’s sign, then independent review removed that inference. KS:16,19. SPEC_CL290_PART1_v0_1.md:106. A4:83,107. REVIEW_CODEX_ADDENDUM04_v0_4.md:9. A5:30,211. A10:282–286. |

**Chronology.** The design, fitted-model rule and negative result all preceded P21. A4 and its correction followed P21.

**Consequence.** Codex **no** on its N6/M1 choice and recognised the gate ambiguity. Fable **possibly** qualifies its mechanism and 11.86/0.56 per-acted-window arithmetic: the arms need not act on the same windows. It still explicitly retained N6. C21:15–21. F21:34–40,51.

**Verdict.** Confirmed but should be **SHOULD**. The affected mechanism sentence was superseded. The present reading describes the donor policy against C-eval, and the live choice of band level is assessed in 23.3.

**Handling.** Disclose in WOMD Addendum 04. “Neither registered CL290 branch applied to the wholly negative M2 band. The WOMD sign reading was written after CL290 and describes the donor policy’s gain against C-eval. Donor substitution can change both model and membership.”

## 22.1 · The wrapper margin’s documentary basis

| Claim | Verification and original source |
|---|---|
| The packet gave the number and its origin but omitted the instruction. | Verified. CL168 specified 3.2495481599264366 mm. CL189 explicitly described it as 0.01 × seed 2’s S0 and made it a parameter, leaving subsequent pairs to CL183. CL183 reused the number for comparability. The wrapper accepts and checks a supplied value. None specifies a WOMD fallback. P22:27–41. PROMPT_CL168_cross_seed_s2_s3.md:27–32. PROMPT_CL189_cross_seed_wrappers.md:21–23. PROMPT_CL183_seed1_cross_seed_and_slices_v5.md:13. wrap_cl168.py:137–154. |
| Fable voted for B. | Partly verified only as the reviewer’s conditional inference. Fable actually chose D. Its switch condition referred specifically to the frozen wrapper or supplement. The reviewer treated the wrapper-producing dispatch as sufficient. J22:9–13. F22:3–23. |

**Chronology.** The dispatches and wrapper already governed completed nuPlan pairs. The fallback was the reviewer’s provisional WOMD rule before consultation and its retained choice afterwards. CL309 RULINGS_BY_REVIEWER_CL306_CL307_CL308_v0_1.md:3,13–15. J22:7–13.

**Consequence.** Codex **no**: it already chose B and would move to A on evidence of a fixed cross-dataset tolerance. Fable **yes conditional on accepting that document as satisfying its test**. Its unconditional answer and its zero-passer suggestion were different from the adopted rule. C22:3–7. F22:3–7,23.

**Verdict.** Confirmed as MUST for the recorded basis of the choice.

**Handling.** Disclose in WOMD Addendum 04. “CL189 described the nuPlan margin as 1% of seed 2’s native error and exposed the value as a parameter. The reviewer treated this instruction as satisfying Fable’s stated condition for switching from D to B. After all gates, every pair and noise run uses 1% of seed 20261007’s final all-scenario error if it passes, otherwise the lowest-numbered passer’s, with 20261007 used for archive only if none pass.” A10:120.

## 22.3 · Ordinary wrapper bands and N2 draw values

| Claim | Verification and original source |
|---|---|
| The inherited gate’s operative level was omitted. | Verified. P22 mentioned the probe’s 95% and named the gate but omitted its upper-95%-bound-below-zero criterion for model minus constant velocity. CL197 supplements 02–04 changed the action domain, exclusions/handling and scoring interface. The implemented gate uses the 2.5th/97.5th percentiles. P22:7–8,46–50. W:63–78. score_and_analyze.py:115–121. statistics_core.py:106–118. PROMPT_CL197_SUPPLEMENT_02.md:5–17, SUPPLEMENT_03:5–29, SUPPLEMENT_04:3–14. |
| The ordinary ratio’s point-only convention hid a related resampled calculation. | Verified. The two incoming original-seed ratios feed T and S and are paired with retest draws. They use the same original-pair draw values on common rows. A reported item-7 band is **not** an input to S. The nuPlan wrapper delegated band endpoints to its resampling routine. P22:20,25,46–52. N:93–95,112–114. A7:86,90. REVIEW_CODEX_CL306_v0_1.md:15. cl168_cross.py:309–315. |

**Chronology.** CL197 and W preceded retraining. A7 was committed at 23:52 on November 18. The pre-round-22 review identified the incoming-ratio issue. The 20,000-row extension came later. J22:7,15–20. A10:119–121,221.

**Consequence.** Codex **possibly** adds an auxiliary band for level alignment. This is a weaker inference than changing its primary, for which it explicitly required a frozen item-7 instruction. Fable **no**: it already selected both, and neither a superseding probe level nor hard-coded endpoint calculation was found. C22:11–15. F22:27–36.

**Verdict.** Confirmed as MUST for the secondary display choice. The reviewer expressly relied on the shared wrapper in choosing it. J22:18.

**Handling.** Disclose in WOMD Addendum 04. “The inherited gate uses the upper 95% bound and ordinary item 7 reports 95% primary and nominal 98.75% auxiliary bands in separate fields of one row for level alignment. Its transfer ratio is point-only. N2 recomputes the two incoming ratios, R, T and S on paired scenario draws, matching ordinary calculations on the common 2,000-row prefix.” A10:119–121.

## 23.1 · Standing endpoint ruling and replication wording

| Claim | Verification and original source |
|---|---|
| The packet omitted two earlier level rulings. | Verified. It mentioned 98.33% forecast scoring and nuPlan’s nominal 98.75%, but omitted the lead’s three-endpoint 98.33% and replacement four-endpoint 98.75% WOMD rulings. R1146:13. R2152:6–10,16–17. P23:20,24–30. A8:202–205. |
| Some states license replication wording. | Verified. A alone allows that extra sentence for W1 and W4. W2’s nuPlan analogue was B. W3’s +13.95 has no matching band. There was no four-contrast table of replicated/failed states. A8:224–245,247–257. |

**Chronology.** Both rulings preceded A8. A8 was committed at 11:08:39, before the 11:10 request for round 23. J23:7–13. The 11:42 lead ruling adopted marginal 95%. R1142:9–14.

**Consequence.** Codex **no** on a required switch: its condition was a requirement for simultaneous coverage. The previous Bonferroni decision is relevant history, but the recorded reading has no joint success rule. Fable **possibly** qualifies or changes its answer: only part of its explicit same-four-contrasts **and** state-by-state replication condition held. C23:5–7. F23:6–16. J23:26.

**Verdict.** Confirmed as MUST for the basis and description of the live endpoint-level decision.

**Handling.** Disclose in WOMD Addendum 04. “The earlier WOMD decisions specified 98.33% for three endpoints and then 98.75% for four. The lead subsequently adopted marginal 95% for each endpoint, with replication wording available only for W1 or W4 in A. For nested percentiles on the same draws a narrower band preserves an existing A and can newly admit A, so each dataset’s displayed level matters.”

## 23.3 · Two descriptive contrasts have their own readings

| Claim | Verification and original source |
|---|---|
| P23 omitted the sign/zero rules. | Verified. It correctly said that descriptive quantities do not combine with the endpoints. It omitted the separate interval-driven sentences for N6−M1 and M2−C-eval. N6−M2 and N6-1se−N6 are displays. Bias direction and placebo readings depend on points. P23:20,30,38. A8:205–207,259–272. |
| The earlier level and current scoring rule have distinct provenance. | Verified. A8 set descriptive bands at 98.75%. The reviewer treated silence as acceptance of 95% for ordinary descriptive bands. P13/P14 had no recorded elicitation level. The lead later required dual-level agreement for scoring them. A4:91,123. A8:205. R1151:11–13. J24:7–13. |

**Chronology.** The two three-way readings and A8 level preceded P23. The acceptance-by-silence record and dual-level scoring followed it. J23:7–13. A10:282–286,299.

**Consequence.** **Possibly for both.** Codex reasoned from precision alone, but its switch condition of selecting the observed winner does not apply. Fable assumed there was no reading. Its stronger switch condition concerned qualifying an endpoint, which neither contrast does. C23:23–27. F23:42–50.

**Verdict.** Confirmed as MUST.

**Handling.** Covered by the **sign/zero band-level re-ask**. Ask which marginal level governs each contrast. Supply the fixed descriptive list (C, CG, N1–N5, S_donor, M1, M2, N6-1se and the specified paired displays), both constructions and their timing. For N6−M1, positive/negative means higher gain for axis/full direction at matched length and membership. For M2−C-eval, positive/negative means the donor policy gains/loses against C-eval. For each, a band touching or crossing zero leaves the comparison unresolved. A missing or nonfinite band makes the reading NA, with a finite point still reported. Give the earlier 98.75%, later 95%, separate W1–W4 states, 20,000 common rows, passer and undefined-draw rules, and the independent P13/P14 scoring agreement at both levels. Include the point-only and display-only distinctions above. A10:190–195,210–228,282–299,316–318.

## 23.5 · What the resampling recommendation covered

| Claim | Verification and original source |
|---|---|
| The count question was narrower than the adopted rule. | Verified. Q2 asked for W1–W4 and Q3 asked for descriptive **levels**. Fable explicitly extended 20,000 to all addendum bands. Codex said every seed and paired contrast while reserving the prefix for frozen analyses. Its intent for every unpaired sparse descriptive statistic is unverified. P23:24–30,34–38. C23:17. F23:23–27,48. |
| The old missing-draw rule and nuPlan method mattered. | Verified. In A8 one required undefined draw makes the whole addendum band NA, so appending rows can suppress a formerly finite band. Frozen items use finite support and missing-aware quantiles. On nuPlan means used studentized day bands and ratios paired percentiles. “Matches nuPlan” was too broad for the endpoint means. A8:96,202–208. statistics_core.py:105–118. N:33. |
| CL314 resolved the stated change conditions. | Partly verified. After P23 it checked three empirical nuPlan contrasts under independent sampling at n=5,858, with 2,000 simulated datasets and 2,000 bootstrap draws. Maximum single-tail error was 3.2%, below the 4% switch threshold. It did not test W3, WOMD coverage, sparse-support availability or independent-run bound jitter. CL314 COVERAGE_CHECK.json:2–6,13–46. coverage_check.py:21–35. J23:34–48. |

**Chronology.** A8 and the CL197 routine preceded the round. The CL314 criterion was recorded after Fable answered and before the check. The lead later adopted 20,000 and explicitly amended the frozen noise count. J23:34–38. R1151:7–12. J24:11.

**Consequence.** Codex **no** on switching ordinary finite endpoints on this evidence, **possibly** on a blanket extension. Its stated switch required negligible independent-run jitter. Fable **possibly** qualifies its nuPlan rationale and extension to descriptive bands. Its BCa switch required a tail error exceeding its criterion. C23:11–19. F23:20–38,48.

**Verdict.** Confirmed as MUST for the scope of the adopted draw-count rule.

**Handling.** Disclose in WOMD Addendum 04. “Round 23 asked about the draw count for W1–W4, and the adopted extension uses 20,000 shared scenario rows for addendum quantities with an asserted exact 2,000-row prefix for frozen items 1–8. Any required undefined draw suppresses an addendum band, so the extension can change band availability as well as percentile stability. CL314 checked independent sampling for three nuPlan contrasts and addressed Fable’s coverage condition.” A10:221–224.

## Cross-check A · SHOULD and NOTE findings

I found no additional independent MUST. The closest is **21.1**. P21:70–71 actually printed both D outcomes. What it withheld was their already-written consequence for carry. Codex proposed an E1 primary requiring the excluded T arms, while Fable’s arm choice already followed the default. The lead expressly rejected the conflicting proposal on that ground. The omission belongs in the 21.3 re-ask, but the adopted carry decision has its own pre-result basis. D:79–83. K:40–45,62–64. C21:25–27. F21:59–62. R2152:16–19.

**23.2** had a material consequence at round 23. Later consultation and an explicit ruling resolved both WOMD noise level and draw count, including the change to frozen §7. Fable’s round-24 choice depended on 20,000 rows and would reverse at 2,000. The nuPlan cutoff question remains open under 17.1. **23.4** likewise concerns a superseded scoring convention. N:86–114. F24:3–12. J24:11–12. A10:299,316–318. The superseded three-endpoint level in 16.3, the closed development recommendations in rounds 19–20 and the misreported training fraction in 22.2 supply context to existing re-asks without establishing another live choice. C16:5. C19:40–50. F19:145–164. D:5–13. C22:5–15. F22:10–23,29–36.

## Cross-check B · Corrections for the re-ask packets

- **Unlock authority.** The audit’s references to an earlier *draft* understate the status of the unlock order. The 00:31 lead confirmation specifically included completing development exposure work first. The one-challenger and reference-arm plan was in a draft. The two-way nominal band was expressly limited to the original four confirmation parameters. Ask how the new family relates to each provision. ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:50–55. RULINGS_2026-11-17_0031_backup_repo_and_three_items.md:4–10. Stage 2:216–225.
- **Stored shifts.** The audit’s decisions table says the library was omitted alongside T1/T2. That was CL290’s tuned override library. The separate S_donor display still uses another scenario’s stored shifts, and one forward is its marginal cost given the library. D:51–52. R2152:18. R2250:20. A10:190,203.
- **Forecast levels.** Audit 23.4 makes P23:29 sound like a general promise. That passage explicitly concerned earlier *endpoint* forecasts at 98.33%. It supplied no historical level for the descriptive P13/P14. A4:91,123 recorded their events while limiting 98.75% to endpoints and noise. The later rule was adjudication by agreement at two levels. J24:12. A10:299.
- **Concentration.** Keep the population with the number. CL290 removed the top 67 of 2,206 nonzero contributions, about 2.3% of all 2,915 windows. CL314 separately ranked windows in an equally weighted empirical population and reports 0.9554 of the N6 sum for its top 3%. Those are different calculations. P21:43,94. K:5. CL314 COVERAGE_CHECK.json:2–5,14–22. coverage_check.py:20–25,39–42.

## Summary

| Finding | Verdict | Handling |
|---|---|---|
| 16.1 | MUST | W1 baseline re-ask |
| 16.2 | MUST | Disclose in WOMD Addendum 04 |
| 16.4 | MUST | Disclose in WOMD Addendum 04 |
| 17.1 | MUST | Noise-threshold re-ask |
| 17.2 | MUST | New noise-controls addendum |
| 17.3 | MUST | Noise-threshold re-ask |
| 17.4 | MUST | New noise-controls addendum |
| 18.1 | MUST | New noise-controls addendum |
| 18.2 | MUST | New noise-controls addendum |
| 18.4 | MUST | New noise-controls addendum |
| 20.1 | MUST | Disclose in WOMD Addendum 04 |
| 21.2 | MUST | WOMD hierarchy re-ask |
| 21.3 | MUST | nuPlan held-out hierarchy re-ask |
| 21.4 | SHOULD | Disclose in WOMD Addendum 04 |
| 22.1 | MUST | Disclose in WOMD Addendum 04 |
| 22.3 | MUST | Disclose in WOMD Addendum 04 |
| 23.1 | MUST | Disclose in WOMD Addendum 04 |
| 23.3 | MUST | Sign/zero band-level re-ask |
| 23.5 | MUST | Disclose in WOMD Addendum 04 |

## What I could not establish

The documents establish order more often than exact send, receipt or first-view times. CL254’s present report is a later rendering with the same numerical tables. CL250 Phase B records an observation before round 16 and a report completed afterwards. I could not establish when the reviewer learned that updated checkpoint status or exactly when CL279’s later superset counts became available relative to rounds 19–21. REPORT_CL254.md:12–13. REPORT_CL250_PHASE_B.md:3–16. REPORT_CL279.md:13–24. A8:9–20,83. The local Git log now reaches push 50 (`d9b5642`), beyond the audit’s recorded snapshot.

The eligible held-out day count, WOMD passers, retrained evaluation scale and counterfactual votes are undetermined. The documents establish neither that Fable accepted the reviewer’s equivalence between a dispatch and frozen text nor that Codex would add an auxiliary band. The counts below count findings, so the single noise-threshold re-ask covers both 17.1 and 17.3.

Confirmed as MUST: 18
Covered by the five re-asks: 6
Needing a re-ask not among the five: 0
