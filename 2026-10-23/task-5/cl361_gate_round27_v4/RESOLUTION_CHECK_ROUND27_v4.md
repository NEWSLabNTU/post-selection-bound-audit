1. **NOTE — G_direct's counts, rates and positive-infinity thresholds match the originals.** Packet line 15.

   The system order is 20261006, 20261007, 20261008. The counts are 211, 135 and 595 out of 2,915 windows per system. Their mean count fraction is 0.1076043453401944, or 10.76%; the mean of the three all-window day-equal action-indicator means is 0.12547916666666667, or 12.55%. These are distinct rates, correctly labelled.

   A.7 selects +∞ on outer folds {1, 3, 4}, {0, 1, 2} and {1}, respectively: 3 + 3 + 1 = 7 of 15 system-by-outer-fold fits. The registration defines +∞ as all-abstain, uses the strict rule score > threshold, and carries the selected numeric threshold to the outer test fold. Thus the seven stated folds necessarily have no test actions. The tally excludes final-fit rows and does not misread A.7's selection-side action counts as test counts. Positive infinity must be distinguished from the grid's negative-infinity all-on setting. The sentence does not claim that every finite-threshold fold necessarily acted.

   Evidence: [REPORT_CL231.md:162](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:162), [action counts and rates:211](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:211), [A.7 header and rows:1534](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:1534), [threshold definitions:148](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:148), and [outer-fold application:158](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:158).

   Smallest fix: none.

2. **NOTE — N6/S frequencies and acted-window summaries use the stated populations, baseline and weights.** Packet line 23.

   The report identifies S(F0) and N6(F0) as the policies with increments over C-med(P10) of +7.620 and +5.118 mm. On 2,455 replaceable windows per system, N6's counts 1,525/1,529/1,668 give 62.1%/62.3%/67.9%, with a mean of 64.1%. S's counts 1,840/1,451/1,360 give 74.9%/59.1%/55.4%, with a mean of 63.2%. Recalculation from the integer counts agrees with every displayed percentage.

   The acted-window increments are relative to C-med, not native forecasts. Each acted window has equal weight within its system; the three system-specific means and positive-increment shares are then averaged equally. The original rows give N6 +8.546 mm and 50.1%, and S +12.446 mm and 56.2%. “Positive” means increment strictly greater than zero. These are neither pooled three-system window means nor the hierarchical conditional means used for the draft reporting rules at line 48. Line 23 explicitly identifies its different historical reporting convention, so the two are not silently conflated.

   Evidence: [REPORT_CL259.md:11](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/REPORT_CL259.md:11), [S identity:43](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/REPORT_CL259.md:43), [N6 identity:49](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/REPORT_CL259.md:49), [S frequencies:113](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/REPORT_CL259.md:113), [N6 frequencies:119](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/REPORT_CL259.md:119), [acted-window definition:131](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/REPORT_CL259.md:131), [S acted-window results:137](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/REPORT_CL259.md:137), [N6 acted-window results:143](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/REPORT_CL259.md:143), and [explicit aggregation rule:442](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/REPORT_CL259.md:442). The baseline and increment support also agree with [SPEC_CL259_v1_2.md:16](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:16).

   Smallest fix: none.

3. **NOTE — All six stratum summaries and their weighting match the originals.** Packet line 60.

   The checked values are:

   | Stratum | Windows per system | Three-system mean H, mm | Three-system mean native error, mm | Original report lines |
   |---|---:|---:|---:|---|
   | L = 1–26 | 837 | 51.17 | 330.28 | [REPORT_CL231.md:176](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:176), through line 181 |
   | L = 27–52 | 818 | 69.42 | 314.52 | [REPORT_CL231.md:182](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:182), through line 187 |
   | L ≥ 53 | 800 | 89.34 | 321.47 | [REPORT_CL231.md:188](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:188), through line 193 |
   | v < 0.5 m/s | 966 | 11.99 | 92.77 | [REPORT_CL231.md:194](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:194), through line 199 |
   | 0.5 ≤ v < 5 m/s | 698 | 97.30 | 465.80 | [REPORT_CL231.md:164](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:164), through line 169 |
   | v ≥ 5 m/s | 1,251 | 98.59 | 440.43 | [REPORT_CL231.md:200](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:200), through line 205 |

   Arithmetic means of the original system-specific values reproduce the reported mean columns and the packet's rounding. The report also contains the stated L = 0 group: [REPORT_CL231.md:170](D:/Codex/2026-10-23/task-5/cl231_policy_stage_real_run/REPORT_CL231.md:170). The three positive-L counts sum to 2,455; the speed counts sum to all 2,915 windows. They are different marginal partitions, not joint strata on a common replaceable-only subset.

   The means re-average retained windows within each represented recording, represented recordings within each day, then represented days equally. They do not use all 40 days with empty strata filled by zero. The three systems are averaged arithmetically. Evidence: [POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:175), its [conditional-mean definition:177](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:177), and [ADDENDUM_02:23](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:23), which explicitly applies conditional means to these stratum outputs. The native Top-1 ADE definition and mm unit agree with [REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:8](D:/Codex/2026-10-23/task-5/cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:8).

   Smallest fix: none.

4. **NOTE — The speed variable and unit are established by the registration.** Packet line 60.

   The strata use cached anchor-frame ego speed v0 in m/s, with boundaries v0 < 0.5, 0.5 ≤ v0 < 5 and v0 ≥ 5. They do not use the separate history-difference speed in the policy feature construction. The packet's wording and inequalities match these definitions.

   Evidence: [REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:321](D:/Codex/2026-10-23/task-5/cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:321) explicitly states anchor-frame ego speed and m/s; [POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:189](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:189) specifies the cached v0 and excludes the P3 difference-derived speed. This resolves the source question left open at [GATE_RECORD_ROUND27_v4.md:27](D:/Codex/2026-10-23/task-5/cl361_gate_round27_v4/GATE_RECORD_ROUND27_v4.md:27).

   Smallest fix: none.

5. **NOTE — Question 1 can be answered procedurally; the supplied totals do not determine every numerical matching budget.** Packet lines 15, 17, 19, 23, 29, 37–48, 58, 60 and 64.

   For G_direct, the packet supplies the actual action-count scale, both rate conventions, seven guaranteed all-abstain folds, the per-fold top-n rule, deterministic ties, and the n = 0 fallback. For N6 and S it supplies the action counts and replaceable-window shares, their different action definitions, calibration baseline, abstention conditions and eligible population. Together with the common weighting and label-free batch rules, these facts let a respondent specify what is matched and how, without treating a native random swap as an already-defined reference for N6's direct correction.

   The packet does not give all system-by-fold test counts or N6/S day-weighted action rates. These cannot be reconstructed from the total counts. Nor does the +∞ tally prove that the remaining eight finite-threshold folds all acted. These limits do not prevent specification of a matching rule: realized batch targets come from each frozen policy's label-free decisions, while an individual-arrival gate needs its budget or threshold fixed beforehand. A proposed weighted-rate match must state its support, weights and handling of discrete attainable rates; matching raw counts alone does not ensure it. Exact numerical allocations would require those additional label-free decisions and support weights. No additional observed result is necessary to answer the procedural question as worded.

   The added strata identify existing unadjusted marginal evidence. They do not supply the joint adjustment or conditional cross-seed result that B1 proposes. The packet explicitly leaves the adaptation's choices open; these are specifications requested from the respondent, not existing results that can be filled in from the additions.

   Evidence: [POLICY_ADDENDUM_05_DRAFT_v0_1.md:24](D:/Codex/2026-10-23/task-5/cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:24), its [joint-adjustment specification:46](D:/Codex/2026-10-23/task-5/cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md:46), [POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:181](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:181), its [sealing rule:209](D:/Codex/2026-10-23/task-5/cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209), [SPEC_CL259_v1_2.md:17](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:17), its [N6 abstention rule:55](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md:55), and [the question itself:64](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/PACKET_ROUND27_v4.md:64).

   Smallest fix: none for the requested procedural answer. Do not present the supplied total counts as exact per-fold or day-weighted matching targets.

6. **NOTE — The added facts and their placement do not endorse a disposition.** Packet lines 15, 23 and 60, in the context of lines 21, 62, 64 and 111.

   G_direct's action facts sit with its original results. N6 and S receive the same frequency and acted-window measures, after their aggregate gains and concentration checks. The 50.1% N6 positive-increment share appears with its positive mean increment and S's corresponding figures; it is not described as a chance test or a reason to retain or drop an analysis. The L-bin and speed figures are explicitly unadjusted marginal summaries, placed with the existing conditional-analysis background. They are not presented as evidence that adjustment is unnecessary or that candidate count has an independent causal effect. The unchanged questions and paired run/drop consequences remain open.

   Evidence: [PACKET_ROUND27_v4.md:15](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/PACKET_ROUND27_v4.md:15), [line 23](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/PACKET_ROUND27_v4.md:23), [line 60](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/PACKET_ROUND27_v4.md:60), [line 111](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/PACKET_ROUND27_v4.md:111), and the fact-only instruction in [DISPATCH_CODEX_REVISE_ROUND27_v4.md:17](D:/Codex/2026-10-23/task-5/cl349_gate_round27_v3/DISPATCH_CODEX_REVISE_ROUND27_v4.md:17). The underlying win-share definition is [REPORT_CL259.md:442](D:/Codex/2026-10-23/task-5/cl259_direction_prior_selection_controls/REPORT_CL259.md:442).

   Smallest fix: none.

7. **NOTE — V3 and v4 differ only in the requested A, B and C additions.** Packet lines 15, 23 and 60; full-file comparison.

   The complete comparison found three added sentences within line 15, the four-sentence paragraph at line 23, and the two-sentence paragraph at line 60, with their paragraph separators. Removing precisely those additions reproduces every v3 line; there is no other textual change. Both decision questions, both standing questions and the reply format are unchanged. Every inserted sentence is recorded in the change log.

   Evidence: [PACKET_ROUND27_v3.md:15](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/PACKET_ROUND27_v3.md:15), [PACKET_ROUND27_v4.md:15](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/PACKET_ROUND27_v4.md:15), [CHANGES_ROUND27_v3_to_v4.md:5](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/CHANGES_ROUND27_v3_to_v4.md:5), and the three authorized addition groups at [DISPATCH_CODEX_REVISE_ROUND27_v4.md:30](D:/Codex/2026-10-23/task-5/cl349_gate_round27_v3/DISPATCH_CODEX_REVISE_ROUND27_v4.md:30), [line 39](D:/Codex/2026-10-23/task-5/cl349_gate_round27_v3/DISPATCH_CODEX_REVISE_ROUND27_v4.md:39) and [line 51](D:/Codex/2026-10-23/task-5/cl349_gate_round27_v3/DISPATCH_CODEX_REVISE_ROUND27_v4.md:51).

   Smallest fix: none.

8. **NOTE — The 1,100-word reply limit still permits a complete compact answer.** Packet lines 64, 113 and 117–120.

   The additions provide premises without adding questions or requested deliverables. The format still permits bullets or a compact table, limits only each reason to five sentences, and excludes the complete missing-facts list from both caps. A respondent can allocate roughly 550 words to Question 1, 450 to Question 2 and 100 to the two change-condition facts, referring to supplied rules rather than reproducing the new counts and strata. The additions therefore do not require a larger answer allowance.

   Evidence: [PACKET_ROUND27_v4.md:64](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/PACKET_ROUND27_v4.md:64), [Question 2:113](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/PACKET_ROUND27_v4.md:113), [reply format:117](D:/Codex/2026-10-23/task-5/cl338_draft_packet_round27/PACKET_ROUND27_v4.md:117), and [DISPATCH_CODEX_REVISE_ROUND27_v4.md:76](D:/Codex/2026-10-23/task-5/cl349_gate_round27_v3/DISPATCH_CODEX_REVISE_ROUND27_v4.md:76).

   Smallest fix: none.

Scope: The dispatch hash, all nine specified input hashes, and the two original-report hashes supplied by the revision dispatch matched. Checks used original local reports and registrations, plus arithmetic on their published aggregate values and a complete document comparison. I did not recompute study estimates from data, run study code, open per-window files, scored tables, ledgers or truth files, read/list/search for WOMD evaluation labels, connect to servers, contact anyone, use workflow skills or delegate work. I did not conduct a fresh pre-check of every unchanged premise. Only this report was created; no existing file was edited.

No MUST finding
