"""Build the 271-row implementation table for REPORT_CL436.md from the spec's quantity table.

usage: python make_rowtable.py <SPEC.md> <out.md>
Columns: spec row | spec comparison class | module / function | stand-in evidence (check names) | status.
Status codes:  D = independent per-value comparison in the single stand-in invocation passed;
               B = branch / unit / literal check passed (exact strings, stop categories, boundary cases);
               X = executed through the production entry on every stand-in cohort, no independent per-value comparison.
"""
import re
import sys

MOD = [  # (first, last, module/function)
    (1, 4, 'receipts.bind_controls; seed_main (stage receipts); readings rows 001-004'),
    (5, 5, 'census.prepare_mapping / census.eligibility; seed_main CENSUS/MAPPING/FINAL_IDS'),
    (6, 6, 'scoring.cv_ade; items18.window_row_items18 (CL197 statistics_core)'),
    (7, 7, 'items18.cl197_bootstrap / usability_gate'),
    (8, 8, 'joint_main (gate census, missing pairs, label)'),
    (9, 17, 'items18.cl152_quantities / boundary_swap / window_row_items18'),
    (18, 24, 'items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999)'),
    (26, 36, 'items18.window_row_items18 -> statistics_core.additive (CL172 fit)'),
    (37, 50, 'items18.window_row_items18 -> statistics_core.candidate_alignment (CL155)'),
    (51, 53, 'scoring.order_control_ades; items18.window_row_items18'),
    (54, 72, 'wrappers.cl168_run / reconcile168 (CL168 WOMD port)'),
    (73, 85, 'wrappers.cl176_run (CL176 WOMD port)'),
    (86, 127, 'items18.label_values_formal / signed_grade / absolute_grade'),
    (128, 128, 'seed_main counts (annotation coverage / abstentions)'),
    (129, 140, 'noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout)'),
    (141, 141, 'readings.search_reading'),
    (142, 148, 'joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities'),
    (149, 156, 'step1a.step1a / read_winners / join_source'),
    (157, 157, 'readings.retest_reading'),
    (158, 158, 'readings.three_seed_means'),
    (159, 162, 'item11.item11'),
    (163, 175, 'item12.Item12Hook (12a) + readings 12a pooled'),
    (176, 176, 'readings (12a donor reading)'),
    (177, 177, 'item12.Item12Hook (12a empty pool)'),
    (178, 178, 'readings (12a donor reading)'),
    (179, 196, 'item12.Item12Hook (12b evaluation profile)'),
    (197, 201, 'inputs.Cl429Tables + item12 (training rows copied from bound table)'),
    (202, 208, 'item12 bias_direction + readings.bias_reading'),
    (209, 210, 'arms.ArmsHook (C-train via CorrectionTable / C-eval)'),
    (211, 223, 'arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms'),
    (224, 227, 'readings pooled contrasts (A95)'),
    (228, 229, 'readings descriptive companion (A95 + A98)'),
    (230, 231, 'joint_main thresholds (Delta_W, m_mm)'),
    (232, 235, 'readings endpoints (cl253_core.state, A95 + AF)'),
    (236, 256, 'readings.forecasts (P list)'),
    (257, 267, 'readings.forecasts (F list A1-C1, hit count)'),
    (268, 268, 'seed_main counts / items18'),
    (269, 269, 'receipts.bind_population; readings.population'),
    (270, 270, 'readings.Frozen.disclosures'),
    (271, 272, 'readings.forecasts (P1 archival, item counts)'),
]

# row -> (status, evidence) ; filled from the stand-in evidence; rows absent here are X
EVID = {}


def ev(rows, status, text):
    for r in rows:
        EVID[r] = (status, text)


ev([1, 2, 3, 4], 'D', 'rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access')
ev([5], 'D', 'eligibility_counts; final_list_order; branch_cap_fail/empty_final/unrecognized_failure/missing_source')
ev([6], 'D', 'cv_unavailable_count_*; gate_point_* (CV ADE per scene)')
ev([7], 'D', 'gate_point_*; unit gate_upper_zero_fails / gate_upper_negative_passes / gate_all_undefined_fails')
ev([8], 'D', 'two_pass_passers; two_pass_missing_pairs; one_pass_*; zero_pass_reference_archive')
ev([9], 'D', 'item_E_mean_n_*; E_mean_mm_*')
ev([10], 'D', 'item_H_mean_n_*; H_Hdel_J0')
ev([11], 'D', 'item_Hdel_mean_n_*')
ev([12], 'D', 'item_Hdelall_mean_n_*')
ev([13], 'D', 'item_Hcomb_mean_n_*')
ev([14], 'D', 'item_W_mean_n_*')
ev([15], 'D', 'item_random_swap_mean_n_*')
ev([26], 'D', 'R2_mean_*')
ev([27], 'D', 'R2_above_09_fraction_*')
ev([32], 'D', 'holdout_R2_mean_*')
ev([34], 'D', 'full_fit_undefined_count_*')
ev([46], 'D', 'U32_abstain_mean_*')
ev([51], 'D', 'item_order_mean_mean_n_*')
ev([52], 'D', 'item_order_absolute_mean_mean_n_*')
ev([53], 'D', 'item_order_max_mean_n_*')
ev([54], 'D', 'T1_rep_*')
ev([55], 'D', 'T1_all_*')
ev([58], 'D', 'T3_st_* / T3_ts_*')
ev([61], 'D', 'T4_same_*')
ev([82, 83], 'D', 'CL176_sum5_equals_T3_*; branch_positive_tie')
ev([87], 'D', 'label_in_main_*')
ev([109], 'D', 'label_out_absolute_formal_direction_*')
ev([104, 105, 126, 127], 'B', 'unit grade_n149 / grade_n150_criterion / grade_lower_equals_half / grade_no_signal_endpoints')
ev([129, 135], 'D', 'P_bar_*; draw_rows_bitwise')
ev([131, 137], 'D', 'signed_*')
ev([132, 138], 'D', 'worst_*')
ev([134, 140], 'D', 'aligned_*')
ev([141], 'B', 'search_both_high / n1_only / n1b_only_sqrt14 / boundary_l_equals_0_50 / low_u_equals_0_20 / '
               'numbers_only_missing_band / search_sqrt14_text')
ev([142], 'D', 'R_*_* (step 1a reference); n2_zero_Hprime_R_NA; n2_other_eps_unaffected')
ev([147], 'D', 'N2_native_error_change_*')
ev([149, 150], 'D', 'T_ordinary_*; two_pass_T_*_from_both_sources')
ev([151], 'D', 'S_*')
ev([152], 'D', 'Tprime_*; draw_components; zero_Hprime_invalidates_Tprime; two_pass_Tprime_*')
ev([153], 'D', 'Sprime_*')
ev([156], 'D', 'integrity_clean; tamper_*_counts / _stop_status / _retest_suppressed')
ev([157], 'B', 'retest_branch2..5, step1_fail, step1_equal_passes, integrity_stop, missing_band, witness')
ev([158], 'D', 'three_seed_means_row158; two_pass_three_seed_means_na')
ev([165], 'D', '12a_swap_sign_*')
ev([167], 'D', '12a_swap_rot_*')
ev([183], 'D', '12b_top1_3s_high_mean_*; 12b_small_cell_count_only_*')
ev([209], 'D', 'C_train_gain_*; pooled_C-train-S0_point_A95')
ev([213], 'D', 'row213_equals_W1; W1_point_pooled_before_draw; W1_A95_band_independent; zero_increment_non_replaceable_*')
ev([230], 'D', 'two_pass_delta; one_pass_delta_na')
ev([231], 'D', 'two_pass_m_mm_lowest_passer; zero_pass_reference_archive')
ev([234], 'D', 'W1_point_pooled_before_draw; W1_A95_band_independent; W1_eq_W2_plus_W4_every_draw')
ev([236, 237, 239, 241, 242, 246, 247, 254, 256], 'D', 'forecast_P* (independent tabulation from readings values)')
ev([269], 'D', 'population_row269')
ev([270], 'B', 'disclosures_exact_order')
ev([18], 'D', 'H_over_E_* (value and 2,000-draw band)')
ev([19], 'D', 'Hcomb_over_E_* (value and band)')
ev([20], 'D', 'top_5pct_H_share_* (value and band)')
ev([21], 'D', 'median_E_* (median and median band); mean_band_E_*')
ev([22], 'D', 'median_H_*; mean_band_H_*')
ev([23], 'D', 'median_Hdel_*; mean_band_Hdel_*')
ev([24], 'D', 'median_W_*; mean_band_W_*')
ev([29], 'D', 'interaction_rms_*')
ev([30], 'D', 'row_only_rmse_*')
ev([31], 'D', 'col_only_rmse_*')
ev([37], 'D', 'alignment_raw_D_*')
ev([38], 'D', 'alignment_raw_U1_*')
ev([39], 'D', 'alignment_raw_U32_*')
ev([40], 'D', 'alignment_raw_Uall_*')
ev([41], 'D', 'alignment_raw_U1_minus_D_*')
ev([42], 'D', 'alignment_raw_U32_minus_U1_*')
ev([43], 'D', 'alignment_raw_Uall_minus_U32_*')
ev([44], 'D', 'alignment_abstain_D_*')
ev([45], 'D', 'alignment_abstain_U1_*')
ev([46], 'D', 'alignment_abstain_U32_*; U32_abstain_mean_*')
ev([47], 'D', 'alignment_abstain_Uall_*')
ev([48], 'D', 'alignment_abstain_U1_minus_D_*')
ev([49], 'D', 'alignment_abstain_U32_minus_U1_*')
ev([50], 'D', 'alignment_abstain_Uall_minus_U32_*')
ev([86], 'D', 'label_in_selected_rate_*')
ev([87], 'D', 'label_in_main_*')
ev([89], 'D', 'label_in_absolute_*')
ev([91], 'D', 'label_in_distance_*')
ev([93], 'D', 'label_in_type_VEHICLE_*')
ev([94], 'D', 'label_in_type_PEDESTRIAN_*')
ev([95], 'D', 'label_in_type_CYCLIST_*')
ev([106], 'D', 'label_out_selected_rate_*')
ev([107], 'D', 'label_out_main_*')
ev([109], 'D', 'label_out_absolute_*; label_out_absolute_formal_direction_*')
ev([111], 'D', 'label_out_distance_*')
ev([113], 'D', 'label_out_type_VEHICLE_*')
ev([114], 'D', 'label_out_type_PEDESTRIAN_*')
ev([115], 'D', 'label_out_type_CYCLIST_*')
ev([130, 136], 'D', 'rho_*')
ev([133, 139], 'D', 'P_vs_H_spearman_*')
ev([143], 'D', 'N2_H_vs_Hprime_*')
ev([146], 'D', 'N2_same_winner_*')
ev([148], 'D', 'N2_Hprime_over_H_*')
ev(list(range(179, 191)), 'D', '12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only)')
ev([210], 'D', 'pooled_C-eval-S0_point_A95')
ev([211], 'D', 'pooled_C(F0)-C-eval_point_A95')
ev([217], 'D', 'pooled_N4-C-eval_point_A95')
ev([220], 'D', 'pooled_S_donor-C-eval_point_A95')
ev([222], 'D', 'pooled_M2-C-eval_point_A95; zero_increment_non_replaceable_*')
ev([223], 'D', 'pooled_N6-1se-C-eval_point_A95; N6_1se_example_UStar1_SE1_all_off')
ev([88], 'D', 'label_in_matched_*')
ev([90], 'D', 'label_in_absolute_matched_*')
ev([92], 'D', 'label_in_distance_matched_*')
ev([96, 97, 98], 'D', 'label_in_history_1/2/3_* (cuts recomputed from the final roster)')
ev([99], 'D', 'label_in_permutation_* (same per-window stream, in-side first)')
ev([100], 'D', 'label_in_swap_endpoint_hit_*')
ev([101], 'D', 'label_in_swap_hit_difference_*')
ev([102], 'D', 'label_in_distance_endpoint_hit_*')
ev([103], 'D', 'label_in_distance_endpoint_difference_*')
ev([108], 'D', 'label_out_matched_*')
ev([110], 'D', 'label_out_absolute_matched_*')
ev([112], 'D', 'label_out_distance_matched_*')
ev([116, 117, 118], 'D', 'label_out_history_1/2/3_*')
ev([119], 'D', 'label_out_permutation_*')
ev([120], 'D', 'label_out_swap_endpoint_hit_*')
ev([121], 'D', 'label_out_swap_hit_difference_*')
ev([122], 'D', 'label_out_distance_endpoint_hit_*')
ev([123], 'D', 'label_out_distance_endpoint_difference_*')
ev([124], 'D', 'label_out_deletion_endpoint_hit_*')
ev([125], 'D', 'label_out_deletion_hit_difference_*')
ev([28], 'D', 'R2_median_*')
ev([33], 'D', 'holdout_R2_median_*')
ev([35], 'D', 'holdout_unavailable_count_*')
ev([36], 'D', 'holdout_undefined_count_*')
ev([128], 'D', 'coverage_counts_* (annotated, annotated fit, swap/deletion abstention)')
ev([268], 'D', 'final_candidate_counts_*; eligibility_counts')
ev([77, 78, 79, 80, 81], 'D', 'CL176_five_terms_*_23 / _32 (own grid decomposition at the source winner)')
ev([159], 'D', 'item11_partial_*; item11_uncontrolled_*')
ev([160, 161, 162], 'D', 'item11_undersized_*; item11_constant_stratified_* (stand-in: every cell < 30, stratified NA)')
ev([166, 168], 'D', '12a_pooled_swap|sign / swap|rot (mean of independently checked seed ratios)')
ev([164, 170, 172, 174], 'B', '12a_pooled_* (average of seed ratios; seed ratios not independently recomputed)')
ev([176, 178], 'B', '12a_reading_swap|donor / native|donor')
ev([197, 198, 199, 200, 201], 'D', '12b_training_rows_copied (every cell/horizon/statistic vs bound synthetic table; <=4 count only)')
ev([202, 203, 204], 'D', '12b_E_T_T_over_E')
ev([205, 206, 207, 208], 'D', '12b_bias_reading (E_bar, T_bar, branch)')
ev([238], 'D', 'forecast_P3')
ev([212], 'D', 'pooled_CG(F0)-C-eval_point_A95; zero_increment_non_replaceable_*')
ev([214], 'D', 'pooled_N1-C-eval_point_A95')
ev([215], 'D', 'pooled_N2-C-eval_point_A95')
ev([216], 'D', 'pooled_N3-C-eval_point_A95')
ev([218], 'D', 'pooled_N5-C-eval_point_A95')
ev([219], 'D', 'pooled_N6-C-eval_point_A95; zero_increment_non_replaceable_*')
ev([221], 'D', 'pooled_M1-C-eval_point_A95; zero_increment_non_replaceable_*')
ev([224], 'D', 'contrast_C-eval-C-train_point_A95')
ev([225], 'D', 'contrast_N6-M1_point_A95')
ev([226], 'D', 'contrast_N6-M2_point_A95')
ev([227], 'D', 'contrast_N6-1se-N6_point_A95')
ev([228], 'D', 'companion_N6-M1_A98; forecast_P13')
ev([229], 'D', 'companion_M2-C-eval_A98; forecast_P14')
ev([232], 'D', 'endpoint_W4_point_A95_AF; W1_eq_W2_plus_W4_every_draw')
ev([233], 'D', 'endpoint_W2_point_A95_AF; W1_eq_W2_plus_W4_every_draw')
ev([235], 'D', 'endpoint_W3_point_A95_AF')
ev([56], 'D', 'CL168_T2|mean_*')
ev([57], 'D', 'CL168_T2|excluded_*')
ev([59], 'D', 'CL168_T3|st|Hbar_dst_* / T3|ts|Hbar_dst_*')
ev([60], 'D', 'CL168_T3|st|ratio_* / T3|ts|ratio_*')
ev([62], 'D', 'CL168_T4|both_abstain_*')
ev([63], 'D', 'CL168_T4|same_incl_abstain_*')
ev([64], 'D', 'CL168_T4|st|>m / within / <-m (and ts)')
ev([65], 'D', 'CL168_T4|st|eq_m / T4|ts|eq_m')
ev([67], 'D', 'CL168_T4|st|gd_mean / T4|ts|gd_mean')
ev([68], 'D', 'CL168_T4|st|Hdel_dst / T4|ts|Hdel_dst')
ev([69], 'D', 'CL168_T4|st|gd_ratio / T4|ts|gd_ratio')
ev([70], 'D', 'CL168_T4|absdJ0|scene_*')
ev([71], 'D', 'CL168_T4|absdJ0|wmean_*')
ev([72], 'D', 'CL168_T4|absdJ0|median_*')
ev([144], 'D', 'N2_within_D_agreement_*')
ev([145], 'D', 'N2_D_exclusions_*')
ev([66], 'D', 'CL168_transfer_distribution_* (five-number, both directions)')
ev([73, 74, 75, 76], 'D', 'CL176_T1_* (r_out, r_in, d means and L_w strata on the common support)')
ev([154, 155], 'D', 'rows_154_155_numeric_only (1-R per target and amplitude; R(0.1)-T; numeric only)')
ev([244, 245, 248, 251], 'B', 'forecast_P9/P10.1/P11.1/P12.1_categorical_not_scored (observed AF W2 category, not scored)')
ev([249, 252], 'D', 'forecast_P11.2 / forecast_P12.2 (W4 AF state)')
ev([250, 253], 'D', 'forecast_P11.3 / forecast_P12.3 (W1 AF state)')
ev(list(range(257, 267)), 'D', 'forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds)')
ev([267], 'D', 'forecast_F_count')
ev([271], 'B', 'forecast_P1_archival_not_scored')
ev([272], 'D', 'forecast_item_counts_17 (tally of the 17 independently checked binary items)')
ev([240], 'D', 'forecast_P5')
ev([243], 'D', 'forecast_P8')
ev([255], 'D', 'forecast_P14')

ev([1, 2, 3, 4], 'D', 'rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access; real_cl250_controls_* (real CL250 receipts on 241)')
ev([16], 'D', 'boundary_swap_mean_n_* (own CL152 endpoint rule)')
ev([17], 'D', 'boundary_absolute_mean_n_*')
ev([84], 'D', 'CL176_acted_counts_* (all four directions)')
ev([85], 'D', 'CL176_same_both_abstain_* (with CL168 T4 reconciliation)')
ev([160], 'D', 'item11_large_stratified_defined_*; item11_large_at_least_one_counted_cell; item11_constant_stratified_* (base: NA branch)')
ev([161, 162], 'D', 'item11_undersized_*; item11_large_cells_*')
ev([163], 'D', '12a_swap_donor_* (own CL240 pools and WOMD stream; point, A95, supports); 12a_large_swap_donor_*')
ev([165], 'D', '12a_swap_sign_*; 12a_swap_sign (band)')
ev([167], 'D', '12a_swap_rot_*; 12a_swap_rot (band)')
ev([169], 'D', '12a_native_donor_*; 12a_large_native_donor_*')
ev([171], 'D', '12a_native_sign_*')
ev([173], 'D', '12a_native_rot_*')
ev([164, 166, 168, 170, 172, 174], 'D', '12a_pooled_* (mean of independently recomputed seed ratios)')
ev([175], 'D', '12a_empty_pool_swap_*; 12a_large_empty_pool_swap_*; 12a_large_empty_pool_exercised')
ev([177], 'D', '12a_empty_pool_native_*; 12a_large_empty_pool_native_*; 12a_large_empty_pool_exercised')
ev(list(range(191, 197)), 'D', '12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_*')
ev(list(range(179, 191)), 'D', '12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_*')
ev([269], 'D', 'population_row269_from_receipts; branch_population_mismatch; branch_registered_mismatch; real_population_receipts_reconcile_with_registered_counts')
ev([129, 135], 'D', 'P_bar_*; draw_rows_bitwise; early_array_zero_native_loss; early_array_no_positive_gain')


def module_of(r):
    for a, b, m in MOD:
        if a <= r <= b:
            return m
    return '?'


def main(spec, out):
    rows = []
    for line in open(spec, encoding='utf-8'):
        m = re.match(r'^\| (\d{3}) · ([^|]+?) \|', line)
        if m:
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            rows.append((int(m.group(1)), m.group(2).strip(), cells[-1]))
    assert len(rows) == 271, len(rows)
    lines = ['| 行 | 规格名称 | 比较类 | 模块／函数 | 替身证据（检查名） | 状态 |', '|---|---|---|---|---|---|']
    cnt = {'D': 0, 'B': 0, 'X': 0}
    for r, name, cls in rows:
        st, txt = EVID.get(r, ('X', '生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条'))
        cnt[st] += 1
        lab = {'D': 'D 已实现，独立比较通过', 'B': 'B 已实现，分支／单元检查通过', 'X': 'X 已实现，仅执行'}[st]
        lines.append('| %03d | %s | %s | %s | %s | %s |' % (r, name.replace('|', '/'), cls, module_of(r), txt, lab))
    open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    print(cnt, len(rows))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
