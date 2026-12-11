| 行 | 规格名称 | 比较类 | 模块／函数 | 替身证据（检查名） | 状态 |
|---|---|---|---|---|---|
| 001 | 1 · Native input | Receipts | receipts.bind_controls; seed_main (stage receipts); readings rows 001-004 | rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access; real_cl250_controls_* (real CL250 receipts on 241) | D 已实现，独立比较通过 |
| 002 | 1 · Repeat forward | Receipts | receipts.bind_controls; seed_main (stage receipts); readings rows 001-004 | rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access; real_cl250_controls_* (real CL250 receipts on 241) | D 已实现，独立比较通过 |
| 003 | 1 · Write-back | Receipts | receipts.bind_controls; seed_main (stage receipts); readings rows 001-004 | rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access; real_cl250_controls_* (real CL250 receipts on 241) | D 已实现，独立比较通过 |
| 004 | 1 · Slot identity | Receipts | receipts.bind_controls; seed_main (stage receipts); readings rows 001-004 | rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access; real_cl250_controls_* (real CL250 receipts on 241) | D 已实现，独立比较通过 |
| 005 | 1/2 · Eligibility and exclusion census | Scalar / draws | census.prepare_mapping / census.eligibility; seed_main CENSUS/MAPPING/FINAL_IDS | eligibility_counts; final_list_order; branch_cap_fail/empty_final/unrecognized_failure/missing_source | D 已实现，独立比较通过 |
| 006 | 2 · CV ADE | Scalar | scoring.cv_ade; items18.window_row_items18 (CL197 statistics_core) | cv_unavailable_count_*; gate_point_* (CV ADE per scene) | D 已实现，独立比较通过 |
| 007 | 2 · Usability | Scalar / draws | items18.cl197_bootstrap / usability_gate | gate_point_*; unit gate_upper_zero_fails / gate_upper_negative_passes / gate_all_undefined_fails | D 已实现，独立比较通过 |
| 008 | 2 · Gate census | Census | joint_main (gate census, missing pairs, label) | two_pass_passers; two_pass_missing_pairs; one_pass_*; zero_pass_reference_archive | D 已实现，独立比较通过 |
| 009 | 3 · E | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_E_mean_n_*; E_mean_mm_* | D 已实现，独立比较通过 |
| 010 | 3 · H | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_H_mean_n_*; H_Hdel_J0 | D 已实现，独立比较通过 |
| 011 | 3 · Hdel | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_Hdel_mean_n_* | D 已实现，独立比较通过 |
| 012 | 3 · Hdelall | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_Hdelall_mean_n_* | D 已实现，独立比较通过 |
| 013 | 3 · Hcomb | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_Hcomb_mean_n_* | D 已实现，独立比较通过 |
| 014 | 3 · W | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_W_mean_n_* | D 已实现，独立比较通过 |
| 015 | 3 · Random swap | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_random_swap_mean_n_* | D 已实现，独立比较通过 |
| 016 | 3 · Boundary swap | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | boundary_swap_mean_n_* (own CL152 endpoint rule) | D 已实现，独立比较通过 |
| 017 | 3 · Absolute boundary gain | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | boundary_absolute_mean_n_* | D 已实现，独立比较通过 |
| 018 | 3 · H/E | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | H_over_E_* (value and 2,000-draw band) | D 已实现，独立比较通过 |
| 019 | 3 · Hcomb/E | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | Hcomb_over_E_* (value and band) | D 已实现，独立比较通过 |
| 020 | 3 · Top 5% share | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | top_5pct_H_share_* (value and band) | D 已实现，独立比较通过 |
| 021 | 3 · Median E | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | median_E_* (median and median band); mean_band_E_* | D 已实现，独立比较通过 |
| 022 | 3 · Median H | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | median_H_*; mean_band_H_* | D 已实现，独立比较通过 |
| 023 | 3 · Median Hdel | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | median_Hdel_*; mean_band_Hdel_* | D 已实现，独立比较通过 |
| 024 | 3 · Median W | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | median_W_*; mean_band_W_* | D 已实现，独立比较通过 |
| 026 | 4 · Full R² mean | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | R2_mean_* | D 已实现，独立比较通过 |
| 027 | 4 · R² >0.9 fraction | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | R2_above_09_fraction_* | D 已实现，独立比较通过 |
| 028 | 4 · Full R² median | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | R2_median_* | D 已实现，独立比较通过 |
| 029 | 4 · Interaction RMS | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | interaction_rms_* | D 已实现，独立比较通过 |
| 030 | 4 · Row-only error | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | row_only_rmse_* | D 已实现，独立比较通过 |
| 031 | 4 · Column-only error | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | col_only_rmse_* | D 已实现，独立比较通过 |
| 032 | 4 · Held-out R² mean | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | holdout_R2_mean_* | D 已实现，独立比较通过 |
| 033 | 4 · Held-out R² median | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | holdout_R2_median_* | D 已实现，独立比较通过 |
| 034 | 4 · Full-fit undefined count | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | full_fit_undefined_count_* | D 已实现，独立比较通过 |
| 035 | 4 · Unavailable holdout count and rate | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | holdout_unavailable_count_* | D 已实现，独立比较通过 |
| 036 | 4 · Undefined holdout count and rate | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | holdout_undefined_count_* | D 已实现，独立比较通过 |
| 037 | 5 · signed D | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_D_* | D 已实现，独立比较通过 |
| 038 | 5 · signed U1 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_U1_* | D 已实现，独立比较通过 |
| 039 | 5 · signed U32 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_U32_* | D 已实现，独立比较通过 |
| 040 | 5 · signed Uall | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_Uall_* | D 已实现，独立比较通过 |
| 041 | 5 · signed U1−D | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_U1_minus_D_* | D 已实现，独立比较通过 |
| 042 | 5 · signed U32−U1 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_U32_minus_U1_* | D 已实现，独立比较通过 |
| 043 | 5 · signed Uall−U32 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_Uall_minus_U32_* | D 已实现，独立比较通过 |
| 044 | 5 · abstaining D | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_D_* | D 已实现，独立比较通过 |
| 045 | 5 · abstaining U1 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_U1_* | D 已实现，独立比较通过 |
| 046 | 5 · abstaining U32 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_U32_*; U32_abstain_mean_* | D 已实现，独立比较通过 |
| 047 | 5 · abstaining Uall | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_Uall_* | D 已实现，独立比较通过 |
| 048 | 5 · abstaining U1−D | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_U1_minus_D_* | D 已实现，独立比较通过 |
| 049 | 5 · abstaining U32−U1 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_U32_minus_U1_* | D 已实现，独立比较通过 |
| 050 | 5 · abstaining Uall−U32 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_Uall_minus_U32_* | D 已实现，独立比较通过 |
| 051 | 6 · Order gain | Scalar | scoring.order_control_ades; items18.window_row_items18 | item_order_mean_mean_n_* | D 已实现，独立比较通过 |
| 052 | 6 · Absolute order gain | Scalar | scoring.order_control_ades; items18.window_row_items18 | item_order_absolute_mean_mean_n_* | D 已实现，独立比较通过 |
| 053 | 6 · Maximum order gain | Scalar | scoring.order_control_ades; items18.window_row_items18 | item_order_max_mean_n_* | D 已实现，独立比较通过 |
| 054 | 7 · CL168 H agreement, replaceable | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | T1_rep_* | D 已实现，独立比较通过 |
| 055 | 7 · CL168 H agreement, all | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | T1_all_* | D 已实现，独立比较通过 |
| 056 | 7 · CL168 D agreement | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T2|mean_* | D 已实现，独立比较通过 |
| 057 | 7 · CL168 D exclusions | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T2|excluded_* | D 已实现，独立比较通过 |
| 058 | 7 · CL168 Signed swap transfer | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | T3_st_* / T3_ts_* | D 已实现，独立比较通过 |
| 059 | 7 · CL168 Destination H | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T3|st|Hbar_dst_* / T3|ts|Hbar_dst_* | D 已实现，独立比较通过 |
| 060 | 7 · CL168 Swap transfer ratio | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T3|st|ratio_* / T3|ts|ratio_* | D 已实现，独立比较通过 |
| 061 | 7 · CL168 Same-action count/share | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | T4_same_* | D 已实现，独立比较通过 |
| 062 | 7 · CL168 Both abstain | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|both_abstain_* | D 已实现，独立比较通过 |
| 063 | 7 · CL168 Agreement including abstentions | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|same_incl_abstain_* | D 已实现，独立比较通过 |
| 064 | 7 · CL168 Transfer bins | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|st|>m / within / <-m (and ts) | D 已实现，独立比较通过 |
| 065 | 7 · CL168 Boundary count | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|st|eq_m / T4|ts|eq_m | D 已实现，独立比较通过 |
| 066 | 7 · CL168 Transfer distribution | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_transfer_distribution_* (five-number, both directions) | D 已实现，独立比较通过 |
| 067 | 7 · CL168 Deletion transfer | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|st|gd_mean / T4|ts|gd_mean | D 已实现，独立比较通过 |
| 068 | 7 · CL168 Destination Hdel | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|st|Hdel_dst / T4|ts|Hdel_dst | D 已实现，独立比较通过 |
| 069 | 7 · CL168 Deletion transfer ratio | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|st|gd_ratio / T4|ts|gd_ratio | D 已实现，独立比较通过 |
| 070 | 7 · CL168 Absolute native difference | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|absdJ0|scene_* | D 已实现，独立比较通过 |
| 071 | 7 · CL168 Flat native difference | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|absdJ0|wmean_* | D 已实现，独立比较通过 |
| 072 | 7 · CL168 Median native difference | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|absdJ0|median_* | D 已实现，独立比较通过 |
| 073 | 7 · CL176 Agreement support | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_T1_* (r_out, r_in, d means and L_w strata on the common support) | D 已实现，独立比较通过 |
| 074 | 7 · CL176 r_out | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_T1_* (r_out, r_in, d means and L_w strata on the common support) | D 已实现，独立比较通过 |
| 075 | 7 · CL176 r_in | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_T1_* (r_out, r_in, d means and L_w strata on the common support) | D 已实现，独立比较通过 |
| 076 | 7 · CL176 r_out−r_in | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_T1_* (r_out, r_in, d means and L_w strata on the common support) | D 已实现，独立比较通过 |
| 077 | 7 · CL176 Split grand mean | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_five_terms_*_23 / _32 (own grid decomposition at the source winner) | D 已实现，独立比较通过 |
| 078 | 7 · CL176 Split outgoing effect | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_five_terms_*_23 / _32 (own grid decomposition at the source winner) | D 已实现，独立比较通过 |
| 079 | 7 · CL176 Split incoming effect | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_five_terms_*_23 / _32 (own grid decomposition at the source winner) | D 已实现，独立比较通过 |
| 080 | 7 · CL176 Split interaction | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_five_terms_*_23 / _32 (own grid decomposition at the source winner) | D 已实现，独立比较通过 |
| 081 | 7 · CL176 Split L=1 remainder | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_five_terms_*_23 / _32 (own grid decomposition at the source winner) | D 已实现，独立比较通过 |
| 082 | 7 · CL176 Sum of five means | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_sum5_equals_T3_*; branch_positive_tie | D 已实现，独立比较通过 |
| 083 | 7 · CL176 Observed transfer total | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_sum5_equals_T3_*; branch_positive_tie | D 已实现，独立比较通过 |
| 084 | 7 · CL176 Acted counts | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_acted_counts_* (all four directions) | D 已实现，独立比较通过 |
| 085 | 7 · CL176 Same selected / both abstaining checks | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_same_both_abstain_* (with CL168 T4 reconciliation) | D 已实现，独立比较通过 |
| 086 | 8 · incoming Selected fraction | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_selected_rate_* | D 已实现，独立比较通过 |
| 087 | 8 · incoming Signed probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_main_* | D 已实现，独立比较通过 |
| 088 | 8 · incoming Signed matched probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_matched_* | D 已实现，独立比较通过 |
| 089 | 8 · incoming Absolute probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_absolute_* | D 已实现，独立比较通过 |
| 090 | 8 · incoming Absolute matched probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_absolute_matched_* | D 已实现，独立比较通过 |
| 091 | 8 · incoming Distance probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_distance_* | D 已实现，独立比较通过 |
| 092 | 8 · incoming Distance matched probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_distance_matched_* | D 已实现，独立比较通过 |
| 093 | 8 · incoming Signed, vehicle | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_type_VEHICLE_* | D 已实现，独立比较通过 |
| 094 | 8 · incoming Signed, pedestrian | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_type_PEDESTRIAN_* | D 已实现，独立比较通过 |
| 095 | 8 · incoming Signed, cyclist | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_type_CYCLIST_* | D 已实现，独立比较通过 |
| 096 | 8 · incoming Signed, history lower | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_history_1/2/3_* (cuts recomputed from the final roster) | D 已实现，独立比较通过 |
| 097 | 8 · incoming Signed, history middle | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_history_1/2/3_* (cuts recomputed from the final roster) | D 已实现，独立比较通过 |
| 098 | 8 · incoming Signed, history upper | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_history_1/2/3_* (cuts recomputed from the final roster) | D 已实现，独立比较通过 |
| 099 | 8 · incoming Permutation | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_permutation_* (same per-window stream, in-side first) | D 已实现，独立比较通过 |
| 100 | 8 · incoming Swap endpoint hit | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_swap_endpoint_hit_* | D 已实现，独立比较通过 |
| 101 | 8 · incoming Swap endpoint hit difference | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_swap_hit_difference_* | D 已实现，独立比较通过 |
| 102 | 8 · incoming Distance endpoint hit | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_distance_endpoint_hit_* | D 已实现，独立比较通过 |
| 103 | 8 · incoming Distance endpoint difference | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_distance_endpoint_difference_* | D 已实现，独立比较通过 |
| 104 | 8 · incoming Signed signal grade | Annotations | items18.label_values_formal / signed_grade / absolute_grade | unit grade_n149 / grade_n150_criterion / grade_lower_equals_half / grade_no_signal_endpoints | B 已实现，分支／单元检查通过 |
| 105 | 8 · incoming Absolute signal grade | Annotations | items18.label_values_formal / signed_grade / absolute_grade | unit grade_n149 / grade_n150_criterion / grade_lower_equals_half / grade_no_signal_endpoints | B 已实现，分支／单元检查通过 |
| 106 | 8 · outgoing Selected fraction | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_selected_rate_* | D 已实现，独立比较通过 |
| 107 | 8 · outgoing Signed probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_main_* | D 已实现，独立比较通过 |
| 108 | 8 · outgoing Signed matched probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_matched_* | D 已实现，独立比较通过 |
| 109 | 8 · outgoing Absolute probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_absolute_*; label_out_absolute_formal_direction_* | D 已实现，独立比较通过 |
| 110 | 8 · outgoing Absolute matched probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_absolute_matched_* | D 已实现，独立比较通过 |
| 111 | 8 · outgoing Distance probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_distance_* | D 已实现，独立比较通过 |
| 112 | 8 · outgoing Distance matched probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_distance_matched_* | D 已实现，独立比较通过 |
| 113 | 8 · outgoing Signed, vehicle | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_type_VEHICLE_* | D 已实现，独立比较通过 |
| 114 | 8 · outgoing Signed, pedestrian | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_type_PEDESTRIAN_* | D 已实现，独立比较通过 |
| 115 | 8 · outgoing Signed, cyclist | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_type_CYCLIST_* | D 已实现，独立比较通过 |
| 116 | 8 · outgoing Signed, history lower | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_history_1/2/3_* | D 已实现，独立比较通过 |
| 117 | 8 · outgoing Signed, history middle | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_history_1/2/3_* | D 已实现，独立比较通过 |
| 118 | 8 · outgoing Signed, history upper | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_history_1/2/3_* | D 已实现，独立比较通过 |
| 119 | 8 · outgoing Permutation | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_permutation_* | D 已实现，独立比较通过 |
| 120 | 8 · outgoing Swap endpoint hit | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_swap_endpoint_hit_* | D 已实现，独立比较通过 |
| 121 | 8 · outgoing Swap endpoint hit difference | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_swap_hit_difference_* | D 已实现，独立比较通过 |
| 122 | 8 · outgoing Distance endpoint hit | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_distance_endpoint_hit_* | D 已实现，独立比较通过 |
| 123 | 8 · outgoing Distance endpoint difference | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_distance_endpoint_difference_* | D 已实现，独立比较通过 |
| 124 | 8 · outgoing Deletion endpoint hit | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_deletion_endpoint_hit_* | D 已实现，独立比较通过 |
| 125 | 8 · outgoing Deletion hit difference | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_deletion_hit_difference_* | D 已实现，独立比较通过 |
| 126 | 8 · outgoing Signed signal grade | Annotations | items18.label_values_formal / signed_grade / absolute_grade | unit grade_n149 / grade_n150_criterion / grade_lower_equals_half / grade_no_signal_endpoints | B 已实现，分支／单元检查通过 |
| 127 | 8 · outgoing Absolute signal grade | Annotations | items18.label_values_formal / signed_grade / absolute_grade | unit grade_n149 / grade_n150_criterion / grade_lower_equals_half / grade_no_signal_endpoints | B 已实现，分支／单元检查通过 |
| 128 | 8 · Coverage and abstention counts | Annotations | seed_main counts (annotation coverage / abstentions) | coverage_counts_* (annotated, annotated fit, swap/deletion abstention) | D 已实现，独立比较通过 |
| 129 | 9 · N1 P̄ | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | P_bar_*; draw_rows_bitwise; early_array_zero_native_loss; early_array_no_positive_gain | D 已实现，独立比较通过 |
| 130 | 9 · N1 ρ | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | rho_* | D 已实现，独立比较通过 |
| 131 | 9 · N1 Signed gain | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | signed_* | D 已实现，独立比较通过 |
| 132 | 9 · N1 Worst loss | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | worst_* | D 已实现，独立比较通过 |
| 133 | 9 · N1 P versus H | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | P_vs_H_spearman_* | D 已实现，独立比较通过 |
| 134 | 9 · N1 Aligned maximum | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | aligned_* | D 已实现，独立比较通过 |
| 135 | 9 · N1b P̄ | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | P_bar_*; draw_rows_bitwise; early_array_zero_native_loss; early_array_no_positive_gain | D 已实现，独立比较通过 |
| 136 | 9 · N1b ρ | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | rho_* | D 已实现，独立比较通过 |
| 137 | 9 · N1b Signed gain | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | signed_* | D 已实现，独立比较通过 |
| 138 | 9 · N1b Worst loss | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | worst_* | D 已实现，独立比较通过 |
| 139 | 9 · N1b P versus H | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | P_vs_H_spearman_* | D 已实现，独立比较通过 |
| 140 | 9 · N1b Aligned maximum | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | aligned_* | D 已实现，独立比较通过 |
| 141 | 9 · Search reading | Literals | readings.search_reading | search_both_high / n1_only / n1b_only_sqrt14 / boundary_l_equals_0_50 / low_u_equals_0_20 / numbers_only_missing_band / search_sqrt14_text | B 已实现，分支／单元检查通过 |
| 142 | 10 · R(ε) | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | R_*_* (step 1a reference); n2_zero_Hprime_R_NA; n2_other_eps_unaffected | D 已实现，独立比较通过 |
| 143 | 10 · H versus H′ | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | N2_H_vs_Hprime_* | D 已实现，独立比较通过 |
| 144 | 10 · Within-scene D agreement | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | N2_within_D_agreement_* | D 已实现，独立比较通过 |
| 145 | 10 · D agreement exclusions | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | N2_D_exclusions_* | D 已实现，独立比较通过 |
| 146 | 10 · Same winner | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | N2_same_winner_* | D 已实现，独立比较通过 |
| 147 | 10 · Native error change | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | N2_native_error_change_* | D 已实现，独立比较通过 |
| 148 | 10 · Perturbed/original headroom | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | N2_Hprime_over_H_* | D 已实现，独立比较通过 |
| 149 | 10 · Incoming original Q | Step 1a | step1a.step1a / read_winners / join_source | T_ordinary_*; two_pass_T_*_from_both_sources | D 已实现，独立比较通过 |
| 150 | 10 · T_B | Step 1a | step1a.step1a / read_winners / join_source | T_ordinary_*; two_pass_T_*_from_both_sources | D 已实现，独立比较通过 |
| 151 | 10 · S_B | Step 1a | step1a.step1a / read_winners / join_source | S_* | D 已实现，独立比较通过 |
| 152 | 10 · 1a T′_B | Step 1a | step1a.step1a / read_winners / join_source | Tprime_*; draw_components; zero_Hprime_invalidates_Tprime; two_pass_Tprime_* | D 已实现，独立比较通过 |
| 153 | 10 · 1a S′_B | Step 1a | step1a.step1a / read_winners / join_source | Sprime_* | D 已实现，独立比较通过 |
| 154 | 10 · Optional numeric 1−R | Step 1a | step1a.step1a / read_winners / join_source | rows_154_155_numeric_only (1-R per target and amplitude; R(0.1)-T; numeric only) | D 已实现，独立比较通过 |
| 155 | 10 · Optional numeric R−T | Step 1a | step1a.step1a / read_winners / join_source | rows_154_155_numeric_only (1-R per target and amplitude; R(0.1)-T; numeric only) | D 已实现，独立比较通过 |
| 156 | 10 · Join integrity | Step 1a | step1a.step1a / read_winners / join_source | integrity_clean; tamper_*_counts / _stop_status / _retest_suppressed | D 已实现，独立比较通过 |
| 157 | 10 · Retest reading | Literals / step 1a | readings.retest_reading | retest_branch2..5, step1_fail, step1_equal_passes, integrity_stop, missing_band, witness | B 已实现，分支／单元检查通过 |
| 158 | 9/10 · Three-seed arithmetic means | Census / draws | readings.three_seed_means | three_seed_means_row158; two_pass_three_seed_means_na | D 已实现，独立比较通过 |
| 159 | 11 · Partial rank correlation | Pair | item11.item11 | item11_partial_*; item11_uncontrolled_* | D 已实现，独立比较通过 |
| 160 | 11 · Stratified rank correlation | Pair | item11.item11 | item11_large_stratified_defined_*; item11_large_at_least_one_counted_cell; item11_constant_stratified_* (base: NA branch) | D 已实现，独立比较通过 |
| 161 | 11 · Undersized cells | Pair | item11.item11 | item11_undersized_*; item11_large_cells_* | D 已实现，独立比较通过 |
| 162 | 11 · Constant cells | Pair | item11.item11 | item11_undersized_*; item11_large_cells_* | D 已实现，独立比较通过 |
| 163 | 12a · Swap donor ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_swap_donor_* (own CL240 pools and WOMD stream; point, A95, supports); 12a_large_swap_donor_* | D 已实现，独立比较通过 |
| 164 | 12a · Swap pooled donor ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (mean of independently recomputed seed ratios) | D 已实现，独立比较通过 |
| 165 | 12a · Swap sign ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_swap_sign_*; 12a_swap_sign (band) | D 已实现，独立比较通过 |
| 166 | 12a · Swap pooled sign ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (mean of independently recomputed seed ratios) | D 已实现，独立比较通过 |
| 167 | 12a · Swap rotation ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_swap_rot_*; 12a_swap_rot (band) | D 已实现，独立比较通过 |
| 168 | 12a · Swap pooled rotation ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (mean of independently recomputed seed ratios) | D 已实现，独立比较通过 |
| 169 | 12a · Native modes donor ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_native_donor_*; 12a_large_native_donor_* | D 已实现，独立比较通过 |
| 170 | 12a · Native modes pooled donor ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (mean of independently recomputed seed ratios) | D 已实现，独立比较通过 |
| 171 | 12a · Native modes sign ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_native_sign_* | D 已实现，独立比较通过 |
| 172 | 12a · Native modes pooled sign ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (mean of independently recomputed seed ratios) | D 已实现，独立比较通过 |
| 173 | 12a · Native modes rotation ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_native_rot_* | D 已实现，独立比较通过 |
| 174 | 12a · Native modes pooled rotation ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (mean of independently recomputed seed ratios) | D 已实现，独立比较通过 |
| 175 | 12a · Swap empty-pool count | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_empty_pool_swap_*; 12a_large_empty_pool_swap_*; 12a_large_empty_pool_exercised | D 已实现，独立比较通过 |
| 176 | 12a · Swap donor reading | Literals | readings (12a donor reading) | 12a_reading_swap|donor / native|donor | B 已实现，分支／单元检查通过 |
| 177 | 12a · Native modes empty-pool count | Placebo | item12.Item12Hook (12a empty pool) | 12a_empty_pool_native_*; 12a_large_empty_pool_native_*; 12a_large_empty_pool_exercised | D 已实现，独立比较通过 |
| 178 | 12a · Native modes donor reading | Literals | readings (12a donor reading) | 12a_reading_swap|donor / native|donor | B 已实现，分支／单元检查通过 |
| 179 | 12b · Top-1 1 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 180 | 12b · Top-1 1 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 181 | 12b · Top-1 2 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 182 | 12b · Top-1 2 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 183 | 12b · Top-1 3 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 184 | 12b · Top-1 3 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 185 | 12b · Probability-weighted trajectory 1 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 186 | 12b · Probability-weighted trajectory 1 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 187 | 12b · Probability-weighted trajectory 2 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 188 | 12b · Probability-weighted trajectory 2 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 189 | 12b · Probability-weighted trajectory 3 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 190 | 12b · Probability-weighted trajectory 3 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 191 | 12b · Constant velocity 1 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_* | D 已实现，独立比较通过 |
| 192 | 12b · Constant velocity 1 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_* | D 已实现，独立比较通过 |
| 193 | 12b · Constant velocity 2 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_* | D 已实现，独立比较通过 |
| 194 | 12b · Constant velocity 2 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_* | D 已实现，独立比较通过 |
| 195 | 12b · Constant velocity 3 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_* | D 已实现，独立比较通过 |
| 196 | 12b · Constant velocity 3 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_* | D 已实现，独立比较通过 |
| 197 | 12b · Training error means | Profile | inputs.Cl429Tables + item12 (training rows copied from bound table) | 12b_training_rows_copied (every cell/horizon/statistic vs bound synthetic table; <=4 count only) | D 已实现，独立比较通过 |
| 198 | 12b · Training error medians | Profile | inputs.Cl429Tables + item12 (training rows copied from bound table) | 12b_training_rows_copied (every cell/horizon/statistic vs bound synthetic table; <=4 count only) | D 已实现，独立比较通过 |
| 199 | 12b · Training u_x means | Profile | inputs.Cl429Tables + item12 (training rows copied from bound table) | 12b_training_rows_copied (every cell/horizon/statistic vs bound synthetic table; <=4 count only) | D 已实现，独立比较通过 |
| 200 | 12b · Training u_x medians | Profile | inputs.Cl429Tables + item12 (training rows copied from bound table) | 12b_training_rows_copied (every cell/horizon/statistic vs bound synthetic table; <=4 count only) | D 已实现，独立比较通过 |
| 201 | 12b · Training u_x half-sample modes | Profile | inputs.Cl429Tables + item12 (training rows copied from bound table) | 12b_training_rows_copied (every cell/horizon/statistic vs bound synthetic table; <=4 count only) | D 已实现，独立比较通过 |
| 202 | 12b · E | Profile / census | item12 bias_direction + readings.bias_reading | 12b_E_T_T_over_E | D 已实现，独立比较通过 |
| 203 | 12b · T | Profile / census | item12 bias_direction + readings.bias_reading | 12b_E_T_T_over_E | D 已实现，独立比较通过 |
| 204 | 12b · T/E | Profile / census | item12 bias_direction + readings.bias_reading | 12b_E_T_T_over_E | D 已实现，独立比较通过 |
| 205 | 12b · Ē | Profile / census | item12 bias_direction + readings.bias_reading | 12b_bias_reading (E_bar, T_bar, branch) | D 已实现，独立比较通过 |
| 206 | 12b · T̄ | Profile / census | item12 bias_direction + readings.bias_reading | 12b_bias_reading (E_bar, T_bar, branch) | D 已实现，独立比较通过 |
| 207 | 12b · Bias-direction reading | Profile / census | item12 bias_direction + readings.bias_reading | 12b_bias_reading (E_bar, T_bar, branch) | D 已实现，独立比较通过 |
| 208 | 12b · Pooled T̄/Ē | Profile / census | item12 bias_direction + readings.bias_reading | 12b_bias_reading (E_bar, T_bar, branch) | D 已实现，独立比较通过 |
| 209 | 13 · C-train−S0 | Arms | arms.ArmsHook (C-train via CorrectionTable / C-eval) | C_train_gain_*; pooled_C-train-S0_point_A95 | D 已实现，独立比较通过 |
| 210 | 13 · C-eval−S0 | Arms | arms.ArmsHook (C-train via CorrectionTable / C-eval) | pooled_C-eval-S0_point_A95 | D 已实现，独立比较通过 |
| 211 | 14 · C(F0)−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_C(F0)-C-eval_point_A95 | D 已实现，独立比较通过 |
| 212 | 14 · CG(F0)−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_CG(F0)-C-eval_point_A95; zero_increment_non_replaceable_* | D 已实现，独立比较通过 |
| 213 | 14 · S(F0)−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | row213_equals_W1; W1_point_pooled_before_draw; W1_A95_band_independent; zero_increment_non_replaceable_* | D 已实现，独立比较通过 |
| 214 | 14 · N1−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N1-C-eval_point_A95 | D 已实现，独立比较通过 |
| 215 | 14 · N2−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N2-C-eval_point_A95 | D 已实现，独立比较通过 |
| 216 | 14 · N3−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N3-C-eval_point_A95 | D 已实现，独立比较通过 |
| 217 | 14 · N4−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N4-C-eval_point_A95 | D 已实现，独立比较通过 |
| 218 | 14 · N5−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N5-C-eval_point_A95 | D 已实现，独立比较通过 |
| 219 | 14 · N6−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N6-C-eval_point_A95; zero_increment_non_replaceable_* | D 已实现，独立比较通过 |
| 220 | 14 · S_donor−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_S_donor-C-eval_point_A95 | D 已实现，独立比较通过 |
| 221 | 14 · M1−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_M1-C-eval_point_A95; zero_increment_non_replaceable_* | D 已实现，独立比较通过 |
| 222 | 14 · M2−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_M2-C-eval_point_A95; zero_increment_non_replaceable_* | D 已实现，独立比较通过 |
| 223 | 14 · N6-1se−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N6-1se-C-eval_point_A95; N6_1se_example_UStar1_SE1_all_off | D 已实现，独立比较通过 |
| 224 | 14/15 · C-eval−C-train | Arms / draws | readings pooled contrasts (A95) | contrast_C-eval-C-train_point_A95 | D 已实现，独立比较通过 |
| 225 | 14/15 · N6−M1 | Arms / draws | readings pooled contrasts (A95) | contrast_N6-M1_point_A95 | D 已实现，独立比较通过 |
| 226 | 14/15 · N6−M2 | Arms / draws | readings pooled contrasts (A95) | contrast_N6-M2_point_A95 | D 已实现，独立比较通过 |
| 227 | 14/15 · N6-1se−N6 | Arms / draws | readings pooled contrasts (A95) | contrast_N6-1se-N6_point_A95 | D 已实现，独立比较通过 |
| 228 | 15 · N6−M1 companion and reading | Literals / draws | readings descriptive companion (A95 + A98) | companion_N6-M1_A98; forecast_P13 | D 已实现，独立比较通过 |
| 229 | 15 · M2−C-eval companion and reading | Literals / draws | readings descriptive companion (A95 + A98) | companion_M2-C-eval_A98; forecast_P14 | D 已实现，独立比较通过 |
| 230 | 15 · Δ_W | Census | joint_main thresholds (Delta_W, m_mm) | two_pass_delta; one_pass_delta_na | D 已实现，独立比较通过 |
| 231 | 7/10 · m_mm | Census / pair | joint_main thresholds (Delta_W, m_mm) | two_pass_m_mm_lowest_passer; zero_pass_reference_archive | D 已实现，独立比较通过 |
| 232 | 15 · W4 | Arms / draws / literals | readings endpoints (cl253_core.state, A95 + AF) | endpoint_W4_point_A95_AF; W1_eq_W2_plus_W4_every_draw | D 已实现，独立比较通过 |
| 233 | 15 · W2 | Arms / draws / literals | readings endpoints (cl253_core.state, A95 + AF) | endpoint_W2_point_A95_AF; W1_eq_W2_plus_W4_every_draw | D 已实现，独立比较通过 |
| 234 | 15 · W1 | Arms / draws / literals | readings endpoints (cl253_core.state, A95 + AF) | W1_point_pooled_before_draw; W1_A95_band_independent; W1_eq_W2_plus_W4_every_draw | D 已实现，独立比较通过 |
| 235 | 15 · W3 | Arms / draws / literals | readings endpoints (cl253_core.state, A95 + AF) | endpoint_W3_point_A95_AF | D 已实现，独立比较通过 |
| 236 | 15 · P1 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 237 | 15 · P2 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 238 | 15 · P3 | Forecasts | readings.forecasts (P list) | forecast_P3 | D 已实现，独立比较通过 |
| 239 | 15 · P4 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 240 | 15 · P5 | Forecasts | readings.forecasts (P list) | forecast_P5 | D 已实现，独立比较通过 |
| 241 | 15 · P6 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 242 | 15 · P7 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 243 | 15 · P8 | Forecasts | readings.forecasts (P list) | forecast_P8 | D 已实现，独立比较通过 |
| 244 | 15 · P9 | Forecasts | readings.forecasts (P list) | forecast_P9/P10.1/P11.1/P12.1_categorical_not_scored (observed AF W2 category, not scored) | B 已实现，分支／单元检查通过 |
| 245 | 15 · P10.1 | Forecasts | readings.forecasts (P list) | forecast_P9/P10.1/P11.1/P12.1_categorical_not_scored (observed AF W2 category, not scored) | B 已实现，分支／单元检查通过 |
| 246 | 15 · P10.2 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 247 | 15 · P10.3 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 248 | 15 · P11.1 | Forecasts | readings.forecasts (P list) | forecast_P9/P10.1/P11.1/P12.1_categorical_not_scored (observed AF W2 category, not scored) | B 已实现，分支／单元检查通过 |
| 249 | 15 · P11.2 | Forecasts | readings.forecasts (P list) | forecast_P11.2 / forecast_P12.2 (W4 AF state) | D 已实现，独立比较通过 |
| 250 | 15 · P11.3 | Forecasts | readings.forecasts (P list) | forecast_P11.3 / forecast_P12.3 (W1 AF state) | D 已实现，独立比较通过 |
| 251 | 15 · P12.1 | Forecasts | readings.forecasts (P list) | forecast_P9/P10.1/P11.1/P12.1_categorical_not_scored (observed AF W2 category, not scored) | B 已实现，分支／单元检查通过 |
| 252 | 15 · P12.2 | Forecasts | readings.forecasts (P list) | forecast_P11.2 / forecast_P12.2 (W4 AF state) | D 已实现，独立比较通过 |
| 253 | 15 · P12.3 | Forecasts | readings.forecasts (P list) | forecast_P11.3 / forecast_P12.3 (W1 AF state) | D 已实现，独立比较通过 |
| 254 | 15 · P13 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 255 | 15 · P14 | Forecasts | readings.forecasts (P list) | forecast_P14 | D 已实现，独立比较通过 |
| 256 | 15 · P15 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 257 | Separate forecasts · A1 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 258 | Separate forecasts · A2 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 259 | Separate forecasts · A3 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 260 | Separate forecasts · B1 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 261 | Separate forecasts · B2 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 262 | Separate forecasts · B3 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 263 | Separate forecasts · B4 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 264 | Separate forecasts · B5 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 265 | Separate forecasts · B6 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 266 | Separate forecasts · C1 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 267 | Separate forecasts · hit count | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_count | D 已实现，独立比较通过 |
| 268 | Base census · Final candidate counts | Census | seed_main counts / items18 | final_candidate_counts_*; eligibility_counts | D 已实现，独立比较通过 |
| 269 | Base census · Population and exposure | Receipts / census | receipts.bind_population; readings.population | population_row269_from_receipts; branch_population_mismatch; branch_registered_mismatch; real_population_receipts_reconcile_with_registered_counts | D 已实现，独立比较通过 |
| 270 | Appendix A · Paper disclosures | Literals | readings.Frozen.disclosures | disclosures_exact_order | B 已实现，分支／单元检查通过 |
| 271 | 15 · P1′ archival entry | Forecasts | readings.forecasts (P1 archival, item counts) | forecast_P1_archival_not_scored | B 已实现，分支／单元检查通过 |
| 272 | 15 · Forecast item counts | Forecasts / census | readings.forecasts (P1 archival, item counts) | forecast_item_counts_17 (tally of the 17 independently checked binary items) | D 已实现，独立比较通过 |
