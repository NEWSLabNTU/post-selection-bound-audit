# PRECHECK_ROUND27_v1

The dispatch SHA-256, all eight specified input hashes and all 40 source-manifest hashes matched. I read the packet alone before opening its supporting documents. Packet references below use the unchanged v1's one-based lines.

On that first reading, Question 1 required the current policy definitions, eligible populations, calibration and gain baselines, the constraints on matching gates and actions, and the existing held-out fitting and reporting contract. Question 2 required the actual inherited learner and feature sets, the draft's proposed claims, and the precise contrasts and limitations of the later evidence. Both questions required a neutral account of the consequences of retaining, adapting or dropping the work. The missing or misleading premises found on source checking follow.

1. **MUST — The N6/S adaptation lacks the policy definitions needed to construct its reference.** Packet lines 17, 50 and 54.

   The packet identifies a direct correction versus a swap, but does not give the correction's two possible directions, its magnitude rule, S's calibrated output, or the support of their increments. It also omits that both use the same 36-column F0 residual predictor, rather than G_direct's 111-column action-gain learner. These omissions affect whether a proposed difficulty reference holds information, actions, calibration and eligibility fixed. In particular, a one-forward correction is not automatically applied to every scorable window in these experiments.

   Evidence: [SPEC_CL259_v1_2.md:17](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:17), [SPEC_CL259_v1_2.md:52](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:52), [SPEC_CL248_v1_1.md:17](D:/Codex/2026-10-23/task-5/cl248_forward_information/SPEC_CL248_v1_1.md:17), [cl253_run.py:220](D:/Codex/2026-10-23/task-5/cl253_swap_information_final_and_cg_f1/code/cl253_run.py:220), [cl253_run.py:265](D:/Codex/2026-10-23/task-5/cl253_swap_information_final_and_cg_f1/code/cl253_run.py:265), and [DESIGN_CL290_v0_1.md:48](D:/Codex/2026-10-23/task-5/cl290_own_swap_override/DESIGN_CL290_v0_1.md:48).

   Smallest fix: expand line 17 with: “C-med subtracts a signed error vector, taking window-equal medians separately at each time and coordinate within speed deciles fitted on training-side replaceable windows; it is applied to all scorable windows. S and N6 add increments only on replaceable windows and otherwise retain C-med. Both predict the 30-by-2 calibrated residual by ridge regression from 36 window features: context (18), N/100, L/100, ego speed and native-output summaries (15). S applies a chosen swap's output displacement to the calibrated forecast. N6 subtracts one of two opposite corrections, ±κm_kv_k: v_k is the normalized first uncentered residual singular-vector direction and m_k the median residual magnitude in training speed decile k. Its predicted-residual projection selects the sign; its absolute projection gates action. κ and the gate are tuned on training folds.” State explicitly that the packet's native-swap H is not an oracle denominator for either a calibrated-swap increment or N6's correction.

2. **SHOULD — “Use the G_direct network … rules” refers to information outside the packet.** Packet lines 15, 29, 60 and 62.

   The budget and threshold selection are supplied, but the inherited representation and fitting procedure are only called “111 history features” and a “small neural network.” A respondent evaluating a learner limitation should not have to infer whether these are raw histories, summaries, or a temporal model.

   Evidence: [POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:63](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:63), [POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:88](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:88), [POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:124](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:124), and [POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:9](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:9).

   Smallest fix: add a compact inherited-method note: “The 111 columns summarize 21 history frames: object ranks/counts, outgoing/incoming object summaries and their differences, and window context; there are no maps or raw temporal-sequence inputs. After training-side weighted standardization and clipping to [−10,10], the network is LayerNorm → 64 → 32 → 1, with SiLU hidden activations. Training samples 8,192 action rows per update by hierarchical weights, uses MSE on gain/100 and AdamW at 0.001, and has no gradient clipping. P_diff uses the same procedure with its 20 window columns.”

3. **MUST — The table substitutes a weaker interpretation for B's actual draft.** Packet lines 76 and 80.

   “Future proximity information helps this learner realize gain” is not the full interpretation proposed in the original. The original additionally attributes the missing information to future proximity that history cannot predict. That stronger inference is precisely something a respondent could reject when deciding whether to run B “as drafted.” The packet silently repairs it, although line 76 says it is reporting the draft's readings.

   Evidence: [INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:9](D:/Codex/2026-10-23/task-5/cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:9) and [INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:38](D:/Codex/2026-10-23/task-5/cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:38).

   Smallest fix: replace that interpretation cell with: “The draft attributes the gain to missing future-proximity information and claims that history cannot predict it.” Keep the packet's learner-specific qualification in line 85, explicitly identifying it as a limitation on that proposed inference, not as the draft's own wording.

4. **MUST — The CL253 summary does not identify the feature contrasts needed to judge overlap with B.** Packet line 93.

   “Linear features for selection or gated correction” does not tell a respondent what additional information was tested. CL253's two learned-policy endpoints added pooled summaries of swap displacements to an existing native-output feature set. B instead supplies per-action columns to an action-gain MLP. Conversely, both S feature versions in CL253 still use the full swap menu for action selection. Without these distinctions, retaining or dropping L1/L2 can rest on an incorrect equivalence between the experiments.

   Evidence: [SPEC_CL248_v1_1.md:18](D:/Codex/2026-10-23/task-5/cl248_forward_information/SPEC_CL248_v1_1.md:18), [SPEC_CL248_v1_1.md:20](D:/Codex/2026-10-23/task-5/cl248_forward_information/SPEC_CL248_v1_1.md:20), [SPEC_CL253_v1_1.md:83](D:/Codex/2026-10-23/task-5/cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:83), [SPEC_CL253_v1_1.md:99](D:/Codex/2026-10-23/task-5/cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:99), [SPEC_CL253_v1_1.md:116](D:/Codex/2026-10-23/task-5/cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md:116), and [REPORT_CL253.md:22](D:/Codex/2026-10-23/task-5/cl253_swap_information_final_and_cg_f1/REPORT_CL253.md:22).

   Smallest fix: add: “E1 and E2 compare S and gated correction with versus without 120 pooled swap-output features: mean and standard deviation of displacement at each time and coordinate. Both versions already receive native multimodal-output features; both S versions still score the full swap menu. E3 compares swap voting with native probability-gap mode selection at a 5% quota. E4/E5 compare adding flip-rank or displacement-rank to a native-output gate with that native gate alone, at the same quota and fixed correction.” Retain the reported bounds and explicitly distinguish these inputs and learners from B's rows.

5. **MUST — Relevant CL259 information controls are omitted.** Packet lines 91, 95 and 99.

   The packet asks which B levels still buy information, but reports CL259's complete-policy contrasts without its more direct controls on residual information and menu size. These results can affect whether a respondent considers a reduced ladder sufficient. They do not constitute B's matched-learner comparison, but that limitation does not make their results dispensable.

   Evidence: definitions in [SPEC_CL259_v1_2.md:61](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:61), [SPEC_CL259_v1_2.md:66](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:66) and [SPEC_CL259_v1_2.md:67](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:67); results in [REPORT_CL259.md:66](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/REPORT_CL259.md:66).

   Smallest fix: add three compact results: “Using only the predicted residual's direction rather than its fitted magnitude changed S's gain by −5.317 [−8.737, −1.898] mm. Replacing its residual prediction with another window's prediction in the same fold and speed tier gave −0.445 [−1.214, +0.324] mm over C-med; S minus that control was +8.065 [+4.974, +11.156]. Restricting S to up to 58 randomly sampled legal swaps retained 89.4% of its mean increment over C-med (+6.815 [+4.041, +9.590] mm). These are controls of the specified policies, not results for B's feature ladder.”

6. **MUST — The concentration result omits its prewritten reading and counterbalancing measurements.** Packet line 19.

   The 67-window calculation is numerically accurate, but the source's rule did not classify it as a reason to discount N6's planning gain: its trigger was a remaining mean at or below zero. None of the seven N6 breadth/concentration flags fired, and neither did the S−N6 flags. Omitting this outcome while emphasizing the collapse to +0.264 mm can change the perceived need for the proposed conditional work. The rule is a planning rule, not proof that concentration is harmless.

   Evidence: [DESIGN_CL290_v0_1.md:37](D:/Codex/2026-10-23/task-5/cl290_own_swap_override/DESIGN_CL290_v0_1.md:37), [DESIGN_CL290_v0_1.md:39](D:/Codex/2026-10-23/task-5/cl290_own_swap_override/DESIGN_CL290_v0_1.md:39), and [REPORT_CL290_PART0.md:39](D:/Codex/2026-10-23/task-5/cl290_own_swap_override/part0/REPORT_CL290_PART0.md:39).

   Smallest fix: append: “The prewritten concentration rule required discounting the planning gain if any specified flag fired; none did for N6−C-med or S−N6. The window-removal trigger was a remaining mean ≤0. Removing N6's two largest-gain days retained 87.95% of its original mean, and seven of ten speed strata contributed positively. These checks do not establish independence from native error or candidate count.”

7. **MUST — The inherited rank-correlation definition omits an amendment.** Packet lines 15 and 74.

   Line 74 gives the fewer-than-two-scored-actions and constant-variable exclusions, but omits Addendum 02's restriction to L≥2. A window with L=1 has 14 scored swaps, so the supplied rule includes windows that the inherited rule excludes. The reported original correlations also are hierarchical means of within-window correlations, not a single pooled correlation or an unspecified window average.

   Evidence: [POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:22](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:22), [REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:262](D:/Codex/2026-10-23/task-5/cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:262), and [REPORT_CL231.md:1082](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:1082).

   Smallest fix: add to line 74: “Inherited E-sel correlations use only L≥2 windows; compute Spearman within each window, omit undefined correlations, and aggregate valid windows through recording and day, reporting valid window/day counts.” In line 15 identify the three figures as those day-equal summaries, each using 2,432 windows.

8. **MUST — The held-out option points outside the packet for constraints that a respondent needs.** Packet lines 23, 50 and 54.

   “Exposure strata have their own pre-unlock plan” does not provide that plan. Nor does asking what “must be fixed before unlock” state the existing prohibition on confirmation-side fitting/selection or the requirement to seal actions before reading labels. A respondent could propose incompatible fitting or stratum definitions, or mistake the proposed repeatability test for separation from selector exposure.

   Evidence: [POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:164](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:164), [POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209), [ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:10](D:/Codex/2026-10-23/task-5/cl240_placebo_truth_and_round2/ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:10), [EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:28](D:/Codex/2026-10-23/task-5/cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:28), [EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:143](D:/Codex/2026-10-23/task-5/cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:143), and [RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:28](D:/Codex/2026-10-23/task-5/cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:28).

   Smallest fix: add: “Existing policy rules fit final policies on all 40 development days and freeze features, fitting outputs, thresholds and analysis before confirmation inputs; confirmation actions are generated and sealed before labels, with no confirmation-side policy selection. Any departure needs an explicit amendment. The exposure plan separately reports U, H and native error by whether the vehicle ID appeared in development or predictor training and whether the date appeared in development or same-city predictor training; these comparisons are observational. Fourteen of confirmation's 27 IDs appeared in development; 44 of its 86 dates appeared in training and 29 in development.” Distinguish these existing obligations from the still-open definitions of added difficulty analyses.

9. **MUST — Repeated unmeasured-comparison language gives the retention case disproportionate emphasis.** Packet lines 52, 91, 93, 95 and 97.

   The successive endings emphasize what the later experiments did not measure; line 52 separately emphasizes what dropping an analysis would leave unmeasured. The opposite-side facts—post-result design, repeated development use, fixed learner, cost and closure—are dispersed. This is a cumulative framing issue, not a finding that any one of those limitations is false. It can steer the disposition toward running the work without an equivalent reminder of what running it still cannot establish.

   Evidence: the repetition is in the cited packet lines; the competing limitations are in [INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:12](D:/Codex/2026-10-23/task-5/cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:12), [INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:16](D:/Codex/2026-10-23/task-5/cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:16), [INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:47](D:/Codex/2026-10-23/task-5/cl238_post_policy_rulings_and_B/INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md:47), and [RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15](D:/Codex/2026-10-23/task-5/cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15). This addresses [GATE_RECORD_ROUND27_v1.md:26](D:/Codex/2026-10-23/task-5/cl340_precheck_round27/GATE_RECORD_ROUND27_v1.md:26).

   Smallest fix: consolidate the repeated limitations into one paragraph after the later-experiment evidence: “These experiments constrain the specified policy mechanisms but do not supply B's matched feature-level results. B would supply results for its fixed learner on already-used development data; it would not establish an information-theoretic limit or held-out performance, and requires the stated compute, future-feature read and resolution of the development closure. Omitting B leaves its particular comparisons unmeasured; it does not undo the reported evidence.” Delete the duplicate endings, and state once that dropping 05 leaves its named diagnostics unmeasured without changing the frozen results. No explicit author preference or settled-answer instruction was found in the provisional-status paragraph itself.

10. **SHOULD — Reporting supports and averaging conventions remain underspecified.** Packet lines 40, 47 and 74.

   “U / mean H,” “action rate” and “predicted versus realized means on acted windows” do not specify all inherited denominators. Conditional means re-average the retained windows within retained recordings and days; they are not obtained by dividing all-window U by the raw action fraction. The inherited policy report gives both count-based and day-weighted action rates, and averages per-system ratios. CL240 instead explicitly uses a ratio of three-system means. These conventions should not be silently conflated.

   Evidence: [POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175), [POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:177](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:177), [POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:181](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:181), [REPORT_CL231.md:217](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:217), and [REPORT_CL240.md:55](D:/Codex/2026-10-23/task-5/cl240_placebo_truth_and_round2/REPORT_CL240.md:55).

   Smallest fix: add these inherited conventions in one reporting note, state that each gain/oracle ratio uses the same support, and label the three-system policy ratio as the arithmetic mean of the per-system ratios. State that an undefined system makes that summary undefined. Keep CL240's ratio-of-means label separate.

11. **SHOULD — B2's AUC is not an unambiguous computation.** Packet line 47.

   “Relating its action indicator to native error” does not assign the binary label and continuous score, or specify weighting. The original draft is also terse; it does not resolve these details. This is a draft ambiguity, not an established calculation that the packet may silently complete.

   Evidence: [POLICY_ADDENDUM_05_DRAFT_v0_1.md:51](D:/Codex/2026-10-23/task-5/cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:51).

   Smallest fix: append: “The draft does not specify the AUC label/score orientation or weighting; these remain to be fixed if B2 is retained.”

12. **SHOULD — Distinguish batch dependence from access to held-out outcomes.** Packet line 50.

   The top-n difficulty rule depends on the eventual evaluation-batch action count, but that count comes from the frozen policy's decisions, not from realized gains. Calling it “retrospective” without this distinction can suggest outcome leakage and obscure the difference between an offline reference and a gate for individual arriving windows.

   Evidence: [POLICY_ADDENDUM_05_DRAFT_v0_1.md:24](D:/Codex/2026-10-23/task-5/cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:24) and the action-before-label rule in [POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209).

   Smallest fix: replace the two gate-timing sentences with: “Matching the eventual action count is a batch-dependent reference: it needs the whole batch's label-free policy decisions and difficulty scores, but not its outcomes. A gate for individual arriving windows requires its budget or threshold in advance; any held-out reference must preserve the action-before-label rule.”

13. **SHOULD — The rotation percentage averages two rotations.** Packet line 91.

   The reported approximately 17% is the result of averaging headroom after 90° and 270° rotations, rather than a specified single rotation.

   Evidence: [REPORT_CL240.md:73](D:/Codex/2026-10-23/task-5/cl240_placebo_truth_and_round2/REPORT_CL240.md:73).

   Smallest fix: replace “rotating it by a right angle retained about 17%” with “averaging the headroom after 90° and 270° rotations retained about 17%.”

14. **SHOULD — The five-sentence instruction conflicts with the requested answer's structure.** Packet lines 54, 99, 103, 105 and 106.

   The respondent must cover both 05 components, the consequences of every offered course, adaptation details, retained-level comparisons and positive/negative/inconclusive readings, then list every missing fact. Line 103 can be read as limiting this entire substantive response to five sentences per question. The standing drafting instruction limits the reason, not all requested specifications. The alternatives are open-ended, but “each option” should refer to the listed alternatives plus any alternative the respondent proposes, rather than every imaginable course. A compact answer can fit 1,100 words; the unrestricted missing-facts list cannot be guaranteed to fit a fixed remainder.

   Evidence: [DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51](D:/Codex/2026-10-23/task-5/cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51), [DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:42](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:42), and [DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:57](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:57).

   Smallest fix: “Use at most 1,100 words for the two numbered answers and change-condition facts. Limit each choice's reason to five sentences; use bullets or a compact table for the required specifications and consequences of the listed alternatives and any alternative you propose. The complete missing-facts list is outside those limits.”

15. **SHOULD — State what the 1% margin means.** Packet lines 13, 40 and 76.

   The formula and numerical value of Δ are supplied, but its registered status as a provisional operational reference is omitted. A respondent should not infer that crossing it establishes a generally meaningful practical improvement.

   Evidence: [REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:73](D:/Codex/2026-10-23/task-5/cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:73).

   Smallest fix: append to line 13: “The 1% margin is a provisional operational reference, not a universal standard of practically meaningful gain.”

16. **NOTE — The chronology correction is supported by the originals.** Packet lines 27 and 58.

   The drafting dispatch's assertion that both items preceded the first policy result is wrong. The 23:56 ruling authorized 05; its draft distinguishes the pre-policy-result difficulty reference/B2 from post-oracle-result B1/B3. The first policy-gain read was at 09:16, and B was authorized at 09:33 afterward. The packet and drafting notes use this corrected chronology.

   Evidence: [RULINGS_2026-11-16_2356_four_followups.md:18](D:/Codex/2026-10-23/task-5/cl234_prereg_drafts_before_cl231_results/RULINGS_2026-11-16_2356_four_followups.md:18), [POLICY_ADDENDUM_05_DRAFT_v0_1.md:9](D:/Codex/2026-10-23/task-5/cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:9), [REPORT_CL231.md:97](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:97), [RULINGS_2026-11-17_0931_0933_venue_and_AB.md:11](D:/Codex/2026-10-23/task-5/cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0931_0933_venue_and_AB.md:11), and the contrary [DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:27](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:27).

   Smallest fix: none to the packet; retain the correction.

17. **NOTE — One exact wording overlap is technical, not an established model-family identifier.** Packet line 13; identifier check also covers lines 1, 89, 93, 95 and 97.

   A nine-token English overlap check against the two final answers in each of rounds 11, 14, 15, 19, 20, 21, 25 and 26 found the aggregation phrase “average windows within recording, recordings within day, then days” in one earlier Codex answer. This describes the registered computation and is not by itself distinctive advice or proof of source attribution. No explicit earlier-model name, earlier-answer filename or single-respondent consultation round is supplied in the packet. CL240/253/259/290 are experiment identifiers, and round 27 is the present consultation.

   Evidence: [RESPONSE_ROUND20.md:3](D:/Codex/2026-10-23/task-5/cl291_external_view_round20/response_codex/RESPONSE_ROUND20.md:3), the underlying [REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71](D:/Codex/2026-10-23/task-5/cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71), and the two-respondent dispatch at [DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:7](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md:7).

   Smallest optional fix: “Use equal weights for days, equal weights for recordings within each day, and equal weights for windows within each recording.” Do not add the earlier answer's attribution to the packet.

What I did not check: I did not recompute study estimates, rerun models or statistical procedures, inspect per-window/per-scene result files, scored tables or action ledgers, open result directories, access WOMD evaluation labels, connect to servers, or contact respondents. Numerical checks used the original local reports and registrations, with selected implementation files read as text. The access log was used for governance, its 46-entry count and the recorded timing of its final entry, not to validate every access. I did not establish the completeness of unlisted later amendments, independently verify all underlying data or remote execution claims, or conduct exhaustive semantic/stylometric attribution across every earlier answer. I found no additional numerical contradiction within the packet beyond the definition and interpretation issues identified above. Only this report was written; the packet was not edited.

8 MUST findings
