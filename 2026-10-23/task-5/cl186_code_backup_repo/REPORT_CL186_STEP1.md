# CL186 第一步清点回报

清点源为 T5。本阶段仅本地读取源文件并生成清单、扫描脚本和报告。仓库初始化、配置与推送留待第二步确认。

## 汇总

| 分类 | 记录数 | 已知字节数 |
| --- | --- | --- |
| 收入文件 | 24,738 | 822,043,524 |
| 排除条目 | 6,404 | 3,306,565,513 |
| 待审文件（去重） | 7,918 | 499,294,875 |
| 合计 | 39,060 | 4,627,903,912 |

待审清单共 9,676 条。凭据模式命中 868 个文件，共 2,626 个文件内行号与模式组合。清单只记录路径、行号和模式标签。普通技术词汇及示例也可能匹配。
读取或元数据失败 5 条，详见排除清单。5 个排除条目的字节数未知，合计不计入其体积。目录读取失败和未跟随的重解析点以单个排除条目计数。

## 范围判定

- 20 MB 按 20,000,000 字节计算，无扩展名的小文本采用 64 KiB 上限。严格使用派发列出的扩展名，因此 .sha256 扩展名在排除清单，.txt 形式的 SHA 清单按文本规则清点。
- 排除的目录只遍历路径和大小，不读取内容。按各次登记推送目录识别其 staging、verify；登记仓库 repo 下已签入的工作树文件适用普通规则。
- 按文件名和字段识别疑似原始轨迹、场景及原始会话日志。可能涉及原始场景、实体标识加时间戳、或文本编码不明的候选项交待审。明确标为 synthetic 的文件仍检查轨迹字段。这是启发式清点，收入清单仍需审查方复核。
- 本步骤生成的交付物不计入源清点。

## 本机 checkpoint 候选

未识别出三颗种子的最终 checkpoint 本机副本。以下为本机发现的模型或 checkpoint 候选，其中以 initial_model_state 命名的是初始模型状态。未连接实验服务器。

| 相对路径 | 字节数 | SHA-256 |
| --- | --- | --- |
| cl123_seed2_139_prep/evidence/139_diag/init_01/nocuda_default/initial_model_state.pt | 6,070,601 | a0752038d27352214fe89e609cb3febfb962695e4775b8597b511aaeda83adfd |
| cl123_seed2_139_prep/evidence/241_diag/nocuda/initial_model_state.pt | 6,070,601 | d19ee90cd4de500fc16ad08262dec6e4f3cf94f8b90a3686c917b01b3c869edb |
| cl123_seed2_139_prep/evidence/243_init/initial_model_state.pt | 6,070,601 | 85e6b420c82a4ae1c88ed40e253510cc56c7be36882ddf0af252d1bd226211cd |

## 最大的 20 个收入文件

| 相对路径 | 字节数 |
| --- | --- |
| cl107_formal_v3/evidence/formal/status_read_03/retry_01/attempt_01/files/53b79c0421e3e71f_exposure_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_03/retry_01/attempt_01/files/904342df118b5cee_step_log_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_04/attempt_01/files/53b79c0421e3e71f_exposure_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_04/attempt_01/files/904342df118b5cee_step_log_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_04/attempt_01/files/99976ad90576957a_timing_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_04/attempt_01/files/d941d396b64118cb_rows.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_05/attempt_01/files/53b79c0421e3e71f_exposure_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_05/attempt_01/files/904342df118b5cee_step_log_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_05/attempt_01/files/99976ad90576957a_timing_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_05/attempt_01/files/d941d396b64118cb_rows.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_06/retry_01/attempt_01/files/53b79c0421e3e71f_exposure_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_06/retry_01/attempt_01/files/904342df118b5cee_step_log_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_06/retry_01/attempt_01/files/99976ad90576957a_timing_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_06/retry_01/attempt_01/files/d941d396b64118cb_rows.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_07/attempt_01/files/53b79c0421e3e71f_exposure_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_07/attempt_01/files/904342df118b5cee_step_log_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_07/attempt_01/files/99976ad90576957a_timing_rank0.jsonl | 16,777,216 |
| cl107_formal_v3/evidence/formal/status_read_07/attempt_01/files/d941d396b64118cb_rows.jsonl | 16,777,216 |
| task_D_batch6_recovery_approval_final_v0_2/execution_01/snapshot_20261025T134950Z/raw.stdout.json | 14,981,411 |
| cl137_inplace_equivalence/results/inplace_vs_compact.csv | 13,023,082 |

## 按顶层目录分布

| 顶层目录 | 收入字节数 | 排除已知字节数 | 待审已知字节数 |
| --- | --- | --- | --- |
| cl107_formal_v3 | 350,268,577 | 465,828,916 | 792,078 |
| cl98_server_test_d0_tools | 69,583,313 | 91,108,013 | 14,800,080 |
| cl172_additivity_and_cheap_estimators | 47,998,517 | 910,325,700 | 0 |
| task_D_batch6_recovery_glue_v0_5 | 30,130,599 | 4,856,594 | 8,981,415 |
| cl112_lit_review | 29,293,848 | 430,169,531 | 22,638,702 |
| cl139_b_coverage_validation | 23,400,571 | 2,130 | 0 |
| task_D_batch6_recovery_approval_final_v0_2 | 19,741,699 | 92,130,948 | 9,457,855 |
| cl123_seed2_139_prep | 17,458,929 | 69,543,764 | 16,051,633 |
| cl61_h5_contract | 14,671,526 | 64,717,708 | 6,828,298 |
| cl137_inplace_equivalence | 13,096,164 | 0 | 0 |
| cl63_serial_driver | 12,043,916 | 12,839,108 | 6,333,602 |
| cl162_policy_pipeline_code | 9,883,610 | 21,549,319 | 0 |
| task_D_v0_27_production_contract | 9,615,622 | 68,525,721 | 12,059,380 |
| task_D_v0_47_scene_structure_readonly | 8,702,810 | 0 | 102,571 |
| task_D_recovery_morning_snapshot_20261026 | 6,802,896 | 56,288,951 | 35,930,015 |
| cl125_transfer_139_to_241 | 6,677,330 | 97,677 | 258,135 |
| glue_v04_local_suite | 6,519,610 | 494,274 | 840,870 |
| cl135_seed2_formal_labelfree | 5,653,454 | 421,627 | 1,319,145 |
| task_D_batch6_index_gate_native_v0_6_execution_01 | 5,350,476 | 5,740,747 | 4,548 |
| autobot_comparison_candidate_v0_1 | 4,873,681 | 439,072 | 7,521,096 |
| cl90_c2r_0001_readonly_check | 4,833,337 | 343,833 | 740,862 |
| task_D_v0_9_missing_root_close_recovery | 4,585,894 | 18,883 | 97,133 |
| cl82_dev_v1_evidence | 4,089,288 | 23,496,768 | 1,864,029 |
| real_candidate_v0_5 | 4,019,784 | 21,090,400 | 1,073,852 |
| task_D_v0_23_frozen_ordinary_samples | 3,732,437 | 0 | 5,665,885 |
| task_D_batch6_index_gate_native_v0_6 | 3,613,963 | 13,311,752 | 1,435,745 |
| cl117_port_entry | 3,470,363 | 8,314,181 | 6,516,862 |
| real_candidate_v0_7 | 3,363,927 | 197,426 | 3,393,640 |
| first_scene_diagnostic_candidate_v0_1 | 3,054,006 | 1,972,186 | 1,234,895 |
| real_candidate_v0_4 | 2,946,788 | 346,190 | 22,557 |
| h5_native_baseline_inputs_draft_v0_3 | 2,876,388 | 116,615,233 | 3,299,950 |
| cl167_seed3_scoring_and_descriptives | 2,777,610 | 3,454,937 | 0 |
| cl131_post_seed2_tools | 2,634,898 | 82,007,679 | 160,572 |
| cl104_repack | 2,364,407 | 1,411,261 | 943,540 |
| task_D_batch6_index_gate_native_v0_4 | 2,359,414 | 12,975,676 | 581,679 |
| real_candidate_v0_3_retry1 | 2,225,567 | 148,423 | 10,390 |
| cl141_timestamp_repo | 2,224,549 | 3,184,836 | 0 |
| real_candidate_v0_2 | 2,175,599 | 224,292 | 53,743 |
| cl152_seed2_oracle_descriptives | 2,080,728 | 1,938,478 | 0 |
| cl94_ledger_a_entrypoint_rev | 2,065,682 | 23,877 | 884,866 |
| cl176_cross_seed_additivity | 2,032,263 | 2,732,221 | 0 |
| cl165_seed3_formal_labelfree | 1,821,008 | 6,055 | 0 |
| cl83_4_c2_tools | 1,665,903 | 3,020,751 | 250,294 |
| autobot_counterexample_diagnostic_v0_1 | 1,643,600 | 410,125 | 405,822 |
| task_D_batch6_index_gate_native_v0_5 | 1,642,537 | 13,028,948 | 550,053 |
| cl88_1_c2r_tools | 1,590,442 | 3,246,212 | 264,828 |
| cl168_cross_seed_s2_s3 | 1,495,195 | 3,049,196 | 0 |
| cl133_dev_to_241_and_783 | 1,364,912 | 16,707 | 4,264,796 |
| cl84_r14_r2 | 1,357,208 | 0 | 74,875 |
| cl129_seed3_launch_241 | 1,310,811 | 141,021 | 0 |
| task_D_v0_25_actual_cli_preparation | 1,301,584 | 32,611 | 42,583 |
| cl75_driver_v4 | 1,283,031 | 3,649,145 | 15,290,443 |
| real_candidate_v0_6 | 1,281,525 | 61,689 | 73,341 |
| cl149_seed2_usability_gate | 1,263,124 | 65,649 | 0 |
| cl128_seed2_launch_241 | 1,233,026 | 28,270 | 0 |
| cl166_seed3_usability_gate | 1,219,516 | 1,015,139 | 0 |
| task_D_v0_46_c1103_final_isolated_acceptance | 1,216,862 | 733,912 | 1,167,398 |
| cl102_postrun | 1,206,865 | 13,314 | 43,218 |
| task_D_v0_26_actual_adapters | 1,150,419 | 51,523,290 | 529,526 |
| cl160_seed2_uncertainty_vs_headroom | 1,107,066 | 1,036,147 | 0 |
| cl173_label_converter | 1,065,406 | 1,076,623 | 0 |
| real_candidate_v0_1 | 1,042,580 | 105,967 | 164,098 |
| cl187_third_model_candidates | 1,007,748 | 0 | 42,745 |
| cl124_ba_repo_additivity | 939,706 | 936,117 | 428,622 |
| cl83_3_c2_tools | 939,151 | 1,751,580 | 143,175 |
| task_D_v0_49_memory_tensor_compare | 934,180 | 240,508 | 238,017 |
| readonly_consumer_binding_20261026 | 933,602 | 1,052,046 | 33,220 |
| real_candidate_v0_3 | 891,392 | 345,344 | 148,546 |
| h5_native_baseline_inputs_draft_v0_1 | 884,250 | 76,129,122 | 2,260,069 |
| cl169_seed3_posthoc_replication | 880,985 | 1,670,766 | 0 |
| lit_jerry_v2_cc | 847,746 | 0 | 0 |
| cl92_server_env_read | 847,084 | 91,995 | 1,902,916 |
| cl83_3_stage_b | 780,206 | 0 | 0 |
| cl175_v1_1_two_fixes | 750,058 | 439,235 | 0 |
| cl93_registration_fill | 719,383 | 53,831 | 0 |
| cl83_4_stage_c | 701,839 | 0 | 0 |
| autobot_native_baseline_h5_candidate_v0_3 | 701,506 | 0 | 643,628 |
| cl151_seed2_dev_scoring | 697,343 | 21,751 | 0 |
| plan_2026-10-31_first_training | 691,346 | 0 | 184,867 |
| cl111_launch_review | 689,122 | 0 | 0 |
| task_D_v0_34_c19_real_index_integration | 668,605 | 259,569 | 151,450 |
| cl156_policy_stage_registration | 667,148 | 432,235 | 0 |
| task_D_v0_28_production_launch_batch2 | 654,408 | 16,585 | 602,784 |
| cl83_4_preflight | 641,788 | 0 | 0 |
| cl87_c2_0003_readonly_check | 641,544 | 217,474 | 118,846 |
| task_D_order_compare_kernel_candidate_v0_2 | 609,742 | 20,266 | 21,262 |
| cl108_cross_review | 609,358 | 0 | 678,491 |
| task_D_batch6_recovery_approval_final_v0_1 | 569,842 | 0 | 0 |
| cl134_registration_amendment | 558,742 | 0 | 0 |
| task_D_v0_48_streaming_feasibility | 550,279 | 206 | 4,913 |
| h5_native_baseline_inputs_draft_v0_2 | 541,417 | 76,129,276 | 75,736,504 |
| task_D_v0_24_frozen_sample_runtime_binding | 537,410 | 16,266,364 | 83,388 |
| cl86_training_gate_prep | 536,888 | 0 | 0 |
| task_D_order_compare_kernel_candidate_v0_3 | 525,632 | 14,832 | 10,251 |
| task_D_v0_22_server_isolated_integration | 519,279 | 13,600,300 | 72,893 |
| task_D_v0_7_first_batch_limited_plan | 495,450 | 292,271 | 43,253 |
| task_D_v0_11_sync_evidence_recovery | 495,218 | 22,761 | 131,021 |
| cl83_2_c2_tools | 493,018 | 215,178 | 144,110 |
| glue_v03_regular_regression_copy | 478,971 | 14,544 | 68,280 |
| task_D_v0_12_held_preserving_gate_recovery | 468,789 | 730 | 99,239 |
| cl81_b0_supplement | 463,512 | 5,916,553 | 29,389,221 |
| task_D_v0_8_gate_only_recovery | 462,163 | 21,496 | 89,959 |
| cl89_training_entrypoint | 444,579 | 0 | 27,047 |
| task_D_v0_6_batch_plan_and_tiny_tests | 414,801 | 13,164,316 | 214,043 |
| task_D_v0_10_gate_only_recovery | 393,353 | 20,529 | 24,320 |
| task_D_v0_37_commit_snapshot_experiment | 393,270 | 40,080 | 25,627 |
| cl96_g2_preflight_tool | 367,689 | 213,393 | 991,653 |
| task_D_order_compare_kernel_candidate_v0_1 | 359,144 | 14,837 | 108,548 |
| cl95_0001_residual_acceptance_prep | 349,049 | 2,612 | 40,294 |
| cl97_0001_accept_g1_g3 | 339,545 | 6,949,561 | 5,087,994 |
| cl76_supplement_6_7 | 334,860 | 206,310 | 5,553,730 |
| task_D_v0_41_c1101_real_acceptance | 297,947 | 933,268 | 1,042,719 |
| readonly_h5_inputs_and_filelock_20261026 | 282,676 | 223,367,735 | 167,407,281 |
| task_D_v0_43_c1102_full_isolated_acceptance | 267,258 | 500,724 | 1,019,383 |
| cl143_t3_supplement | 258,859 | 1,476 | 0 |
| cl155_seed2_posthoc_analyses | 250,581 | 125,166 | 0 |
| task_D_v0_42_fontconfig_readonly_evidence | 234,642 | 0 | 2,713 |
| cl83_driver_v4_1 | 231,839 | 0 | 245,598 |
| task_D_v0_21_c17_local_integration | 229,504 | 7,132,575 | 0 |
| task_D_v0_53_v0_only_candidate_v0_2 | 228,708 | 31,140 | 7,434 |
| cl83_stage_b | 218,950 | 0 | 18,014 |
| cl158_seed2_posthoc_round2 | 217,344 | 114,843 | 0 |
| cl83_1_c2_tools | 206,885 | 0 | 66,675 |
| task_D_v0_18_autobot_close_and_continuation_rehearsal | 203,279 | 6,593,585 | 64,340 |
| cl80_local_prep | 186,112 | 0 | 0 |
| task_D_v0_5_batch_plan | 184,406 | 13,157,197 | 4,866 |
| cl145_closing_review_fable | 182,399 | 0 | 0 |
| cl81_c2_resume | 179,210 | 0 | 0 |
| cl88_c2r_tools | 175,997 | 0 | 0 |
| cl185_seed1_consistency_review | 174,989 | 0 | 0 |
| task_D_v0_4_batch_plan | 167,430 | 13,160,476 | 2,600 |
| task_D_v0_45_map_store_readonly_chain | 155,482 | 0 | 6,132 |
| autobot_native_baseline_h5_candidate_v0_2 | 154,217 | 15,610 | 252,725 |
| task_D_v0_53_v0_only_candidate_v0_1 | 143,997 | 19,666 | 7,434 |
| task_D | 143,030 | 147,956 | 83,229 |
| h5_native_baseline_inputs_draft_v0_4 | 132,512 | 76,129,510 | 4,243,180 |
| cl81_dev_v1 | 128,268 | 0 | 385,372 |
| cl60_readonly_checks | 111,334 | 239,805 | 2,385 |
| readonly_selected_model_imports_20261026 | 108,051 | 120,383 | 6,023 |
| cl179_ego_preprocessing_parity | 105,246 | 0 | 0 |
| cl126_external_views | 100,139 | 0 | 0 |
| cl74_contract_revision | 93,710 | 0 | 0 |
| cl159_policy_registration_cross_review | 93,600 | 0 | 0 |
| cl178_b6_ego_vs_nonego | 89,056 | 85,543 | 0 |
| cl136_external_views_inference | 86,472 | 0 | 0 |
| cl113_lit_crosscheck | 78,247 | 0 | 0 |
| cl91_pretraining_plan | 76,696 | 0 | 0 |
| cl67_training_gate_inventory | 75,857 | 0 | 0 |
| cl110_order_review | 74,115 | 0 | 164,058 |
| cl100_f3_scorer | 72,122 | 0 | 0 |
| cl68_training_gates | 65,135 | 0 | 0 |
| readonly_h5_four_indices_20261027 | 61,725 | 58,970,637 | 2,861 |
| cl127_external_views_ego | 61,120 | 0 | 0 |
| cl157_external_view_seed2_posthoc | 59,738 | 0 | 0 |
| task_D_v0_32_index_ceiling_diagnosis | 59,629 | 0 | 306,435 |
| cl115_port_prep | 57,226 | 0 | 0 |
| task_D_v0_38_lifecycle_acceptance_preparation | 56,964 | 0 | 0 |
| autobot_native_baseline_h5_plan_v0_1 | 55,074 | 0 | 90,433 |
| task_D_v0_29_completion_monitor | 51,290 | 1,101 | 3,730 |
| cl114_new_servers_survey | 49,213 | 0 | 0 |
| cl122_wayformer_readiness | 45,913 | 0 | 0 |
| (T5 root) | 45,793 | 1,207,973 | 17,858 |
| cl174_external_view_v11_and_additivity | 41,904 | 4,644 | 0 |
| autobot_native_baseline_h5_candidate_v0_1 | 41,211 | 0 | 35,534 |
| task_D_v0_14_ego_gate_readonly_diagnosis | 38,431 | 0 | 37,651 |
| cl109_ruling_audit | 37,701 | 0 | 0 |
| cl116_transfer_243_to_241 | 36,366 | 25,556 | 55,915 |
| cl77_training_approval | 36,256 | 0 | 0 |
| h5_native_baseline_inputs_draft_v0_5 | 35,671 | 0 | 0 |
| task_D_v0_44_maplock_readonly_classification | 35,649 | 0 | 3,223 |
| cl81_local_prep | 32,798 | 0 | 0 |
| task_D_v0_36_postcommit_scope_readonly | 32,133 | 0 | 44,864 |
| cl101_eval_entry | 30,943 | 0 | 0 |
| task_D_v0_20_final_controller_preparation | 29,827 | 0 | 0 |
| cl154_external_view_seed2_oracle | 28,394 | 0 | 0 |
| task_D_v0_33_index_recovery_integration | 28,025 | 0 | 2,350,513 |
| task_D_v0_13_stale_socket_restart_and_gate_failure | 26,728 | 4,373 | 8,192 |
| task_D_v0_40_c110_real_acceptance | 25,385 | 0 | 3,239 |
| cl120_port_probe_241 | 24,545 | 25,086 | 0 |
| cl121_trainspeed_241 | 24,489 | 4,894 | 0 |
| task_D_v0_35_rec0_aux_readonly | 23,717 | 0 | 91,392 |
| lit_jerry_efficient_oracle | 23,699 | 0 | 0 |
| cl140_amendment_cross_review | 21,746 | 0 | 0 |
| task_D_v0_17_autobot_writer_identity_close_review | 20,692 | 0 | 0 |
| cl170_external_view_two_seeds | 19,916 | 0 | 0 |
| cl138_external_views_estimand | 19,327 | 0 | 48,704 |
| cl132_code_verify_ego_samples | 18,733 | 0 | 0 |
| cl146_external_view_coverage | 18,236 | 0 | 0 |
| task_D_v0_19_continuation_integration_preparation | 18,085 | 0 | 0 |
| cl119_readbench | 17,926 | 1,872 | 0 |
| cl70_stage2_protocol | 14,702 | 0 | 0 |
| cl142_external_view_t3 | 13,939 | 0 | 0 |
| cl103_key_usage | 13,103 | 0 | 0 |
| cl144_closing_review_codex | 10,853 | 0 | 0 |
| task_D_v0_15_new_autobot_held_close_readonly_review | 9,995 | 0 | 0 |
| cl85_dev_confirm | 9,692 | 0 | 0 |
| task_D_v0_16_close_held_process_scan_semantics_review | 9,290 | 0 | 0 |
| task_D_v0_39_full_recording_test_lock | 9,036 | 0 | 120,669 |
| readonly_pidfd_binding_20261026 | 8,296 | 0 | 1,407 |
| cl64_training_prep | 7,625 | 0 | 0 |
| gpu_usage_3day_readback_20261026 | 7,512 | 596,861 | 446,238 |
| cl118_transfer_243_to_139 | 6,045 | 8,638 | 23,095 |
| cl188b_lit_round3_claudecode | 6,007 | 0 | 0 |
| cl188a_lit_round3_codex | 6,001 | 0 | 0 |
| cl180_timestamp_push6 | 5,831 | 4,175,989 | 0 |
| cl171_timestamp_push4 | 5,742 | 3,613,113 | 0 |
| cl177_timestamp_push5 | 5,557 | 3,358,441 | 0 |
| cl161_timestamp_push3 | 5,468 | 2,739,776 | 0 |
| cl184_seed1_status_read_07 | 5,453 | 0 | 0 |
| cl148_timestamp_push2 | 5,123 | 2,016,225 | 0 |
| cl150_seed1_status_read_06 | 5,065 | 0 | 0 |
| cl130_seed1_status_read_05 | 4,878 | 0 | 0 |
| task_D_v0_31_one_time_progress_snapshot | 4,763 | 0 | 0 |
| task_D_v0_30_two_hour_monitor_policy | 4,641 | 0 | 0 |
| cl181_seed1_labelfree_and_gate | 3,820 | 0 | 0 |
| task_D_connectivity_diagnostic_20261026 | 3,661 | 0 | 849 |
| cl183_seed1_cross_seed_and_slices | 3,321 | 0 | 0 |
| cl182_seed1_scoring_store_b6 | 2,842 | 0 | 0 |
| cl147_fix_confirmation | 2,311 | 0 | 0 |
| cl163_seed3_status_read_05 | 1,996 | 0 | 0 |
| cl164_seed3_status_read_06 | 1,852 | 0 | 0 |
| cl153_seed3_status_read_03 | 1,785 | 0 | 0 |
| cl186_code_backup_repo | 0 | 0 | 4,088 |
