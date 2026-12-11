# CL750 · task-5 文件索引交付

**验收停在 P1。保留首次原始输出与本轮快照。**

## 1. 快照

- 开始 2026-11-28T23:19:56+08:00，结束 2026-11-29T00:11:19+08:00，耗时 3083.156 秒。
- 文件 358,137 个，共 17,303,585,888 字节。其中 13,168 个受保护路径仅列元数据。
- 摘要缓存命中 0 个，本次计算 344,967 个。
- 本轮只测得首次构建耗时。后续每日重建所需时间尚未实测。
- 负责人已明确文档原文栏照录。小型 JSON 仅按文本提取派工指定的字段，结果与数据文件名用于反查文档引用。
- 接收派工时，文件摘要、配套回执末行及两项 sha 前提均相符。报告落点采用负责人确认的第 6 节路径。
- 最终报告生成于本轮快照与验收之后，下次重建时将纳入清单。

|表|行数（不含表头）|
|---|---:|
|INVENTORY.csv|358,137|
|CATALOG.csv|219,749|
|EDGES.csv|10,701|
|SUPERSEDES.csv|15,977|
|MENTIONS.csv|58,068,909|
|HEX_INDEX.csv|2,368,504|

本轮没有可索引的台账导出文本。

|种类|全清单|CATALOG|
|---|---:|---:|
|addendum|3,711|3,444|
|derivation|13|10|
|dispatch|8,827|8,355|
|gate|926|831|
|handoff|161|147|
|other|321,126|185,482|
|plan|624|588|
|push|3,008|3,008|
|receipt|559|555|
|registration|2,326|2,256|
|report|5,687|5,365|
|review|2,786|1,729|
|ruling|6,972|6,710|
|signed_page|1,303|1,171|
|void|3|3|
|walk_evidence|105|95|

## 2. P1 至 P5

预先记录的验收计划及其摘要见 [cl750_t5_index\\out\\ACCEPTANCE_PLAN.md](out/ACCEPTANCE_PLAN.md) 和 [cl750_t5_index\\out\\records\\PLAN_BEFORE_RUN.txt](out/records/PLAN_BEFORE_RUN.txt)。

|性质|结果|首次原始记录|
|---|---|---|
|P1|FAIL|[cl750_t5_index\\out\\records\\P1.txt](out/records/P1.txt)|
|P2|未运行|—|
|P3|未运行|—|
|P4|未运行|—|
|P5|未运行|—|

Expected independently enumerated files=358329; observed CSV rows=358137; unique paths=358137; equal=False

本轮独立枚举独有的 192 个路径，在构建器的收尾枚举中已全部标为 ADDED_DURING_RUN。清单独有路径为 0 个。构建期目录发生变化，验收判据保持原样。

路径集合差异共 192 项，逐项原始清单同时保存在 P1.txt 中。

- FILESYSTEM_ONLY cl754_gate_cl753_review\CLAIMS_GATE_CL753_CODEX_FINAL_REVIEW.txt
- FILESYSTEM_ONLY cl754_gate_cl753_review\CLAIMS_GATE_CL753_CODEX_FINAL_REVIEW_2.txt
- FILESYSTEM_ONLY cl754_gate_cl753_review\CLAIMS_RULINGS_2026-11-28_2228_backfill.txt
- FILESYSTEM_ONLY cl754_gate_cl753_review\GATE_CL753_CODEX_FINAL_REVIEW.md
- FILESYSTEM_ONLY cl754_gate_cl753_review\GATE_CL753_CODEX_FINAL_REVIEW.md.nowfill
- FILESYSTEM_ONLY cl754_gate_cl753_review\RULINGS_2026-11-28_2228_backfill.md
- FILESYSTEM_ONLY cl754_gate_cl753_review\RULINGS_2026-11-28_2228_backfill.md.nowfill
- FILESYSTEM_ONLY cl753_supp07_final_review\CLAIMS_DISPATCH_CL753_CODEX_FINAL_REVIEW_SUPP07.txt
- FILESYSTEM_ONLY cl753_supp07_final_review\DISPATCH_CL753_CODEX_FINAL_REVIEW_SUPP07.md
- FILESYSTEM_ONLY cl753_supp07_final_review\DISPATCH_CL753_CODEX_FINAL_REVIEW_SUPP07.md.nowfill
- FILESYSTEM_ONLY cl753_supp07_final_review\REVIEW_CL753_CODEX.md
- FILESYSTEM_ONLY cl752_supp07_judgement_s\JUDGEMENT_CL753_REVIEW_QUESTIONS.md
- FILESYSTEM_ONLY cl752_supp07_judgement_s\JUDGEMENT_SUPP07_PRIORS.md
- FILESYSTEM_ONLY cl750_neff_recompute\CLAIMS_GATE_SUPP05_SUPP06_AND_RULINGS_2332.txt
- FILESYSTEM_ONLY cl750_neff_recompute\CLAIMS_PROMPT_CL739_r2_SUPPLEMENT_06.txt
- FILESYSTEM_ONLY cl750_neff_recompute\CLAIMS_RULINGS_2026-11-28_2319.txt
- FILESYSTEM_ONLY cl750_neff_recompute\cross_role_coverage.py
- FILESYSTEM_ONLY cl750_neff_recompute\cross_role_coverage_run1.txt
- FILESYSTEM_ONLY cl750_neff_recompute\GATE_SUPP05_SUPP06_AND_RULINGS_2332.md
- FILESYSTEM_ONLY cl750_neff_recompute\GATE_SUPP05_SUPP06_AND_RULINGS_2332.md.nowfill
- FILESYSTEM_ONLY cl750_neff_recompute\PROMPT_CL739_r2_SUPPLEMENT_06.md
- FILESYSTEM_ONLY cl750_neff_recompute\PROMPT_CL739_r2_SUPPLEMENT_06.md.nowfill
- FILESYSTEM_ONLY cl750_neff_recompute\recompute_neff.py
- FILESYSTEM_ONLY cl750_neff_recompute\recompute_neff_run1.txt
- FILESYSTEM_ONLY cl750_neff_recompute\RULINGS_2026-11-28_2319.md
- FILESYSTEM_ONLY cl750_neff_recompute\RULINGS_2026-11-28_2319.md.nowfill
- FILESYSTEM_ONLY cl750_neff_recompute\__pycache__\recompute_neff.cpython-310.pyc
- FILESYSTEM_ONLY cl747_addendum07_draft\CLAIMS_DESIGN_SUPP07_20261128.txt
- FILESYSTEM_ONLY cl747_addendum07_draft\CLAIMS_DESIGN_SUPP07_20261128_r2.txt
- FILESYSTEM_ONLY cl747_addendum07_draft\CLAIMS_POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_5.txt
- FILESYSTEM_ONLY cl747_addendum07_draft\CLAIMS_POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_6.txt
- FILESYSTEM_ONLY cl747_addendum07_draft\CLAIMS_POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_7.txt
- FILESYSTEM_ONLY cl747_addendum07_draft\CLAIMS_POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_7_2.txt
- FILESYSTEM_ONLY cl747_addendum07_draft\DESIGN_SUPP07_20261128.md
- FILESYSTEM_ONLY cl747_addendum07_draft\DESIGN_SUPP07_20261128.md.nowfill
- FILESYSTEM_ONLY cl747_addendum07_draft\DESIGN_SUPP07_20261128_r2.md
- FILESYSTEM_ONLY cl747_addendum07_draft\DESIGN_SUPP07_20261128_r2.md.nowfill
- FILESYSTEM_ONLY cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_5.md
- FILESYSTEM_ONLY cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_5.md.nowfill
- FILESYSTEM_ONLY cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_6.md
- FILESYSTEM_ONLY cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_6.md.nowfill
- FILESYSTEM_ONLY cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_7.md
- FILESYSTEM_ONLY cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_7.md.nowfill
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\ACCEPTANCE_PLAN_CL739_SUPP03.md
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP05_CL739.md
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3_CANDIDATE_r2.md
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\SHA256SUMS_CL739_SUPP05.txt
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\SHA256SUMS_CL739_SUPP06.txt
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate_r2.tar
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\V1_3_R2_FILE_SHA.txt
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\tools\grid_check_real.py
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\tools\neff_by_recording.py
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\structure_fetch\home\thsxw\cl131\policy_pipeline_v1_0\features\eval_windows.csv
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\structure_fetch\home\thsxw\cl131\policy_pipeline_v1_0\features\MANIFEST.json
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\structure_fetch\home\thsxw\cl131\policy_pipeline_v1_0\features\windows_index.csv
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\structure_fetch\home\thsxw\cl131\planted_signal_cl739\inputs\object_ids_cache.json
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\remote\s_structure_fetch_01.sh
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\remote\s_supp05_tests_01.sh
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\records\acceptance_plan_digest_r4.txt
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\records\local_tests_supp05_run1.out
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\records\NEFF_BY_RECORDING.md
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\records\neff_by_recording_run1.json
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\records\neff_by_recording_run1.out
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\records\structure_fetch_01.out
- FILESYSTEM_ONLY cl739_v1_3_and_stage0_dispatch\records\supp05_tests_241.out
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\ACCEPTANCE_PLAN_CL722_PHASE_A_r2_20261128.md
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\ACCEPTANCE_PLAN_CL722_PHASE_A_r3_20261128.md
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\ACCEPTANCE_PLAN_CL722_PHASE_A_r4_20261128.md
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\check_142_trial_imports_r4.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\check_gpu0_inforom_r3.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\check_gpu0_inforom_r3_output.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\check_trial_formal_config_r2.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\check_trial_formal_config_r2_output.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\CL722_PHASE_A_COMMAND_SCAN_20261128.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\CL722_PHASE_A_REVIEW_REVISIONS_20261128.patch
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\CLAIMS_DELIVERY_CL722_PHASE_A_PRE_RUN_20261128.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\CLAIMS_DELIVERY_CL722_PHASE_A_PRE_RUN_20261128_2.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\CLAIMS_RULING_CL722_GPU0_INFOROM_STATUS.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\CLAIMS_STOP_CL722_TRIAL_BINDING_GPU0_R2_20261128.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\CLAIMS_STOP_CL722_TRIAL_BINDING_GPU0_R2_20261128_2.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\closeout_142_phase_a_r4.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\closeout_142_phase_a_r4_before_send.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\collect_142_phase_a_r3.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\collect_142_phase_a_r3_before_send.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\completed_relay_readback_20261128.json
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_A_PRE_RUN_20261128.md
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\diagnose_142_formal_config_shape.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\diagnose_142_formal_config_shape_before_send.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\diagnose_142_gpu0_plan_stop.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\diagnose_142_gpu0_plan_stop_before_send.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\diagnose_142_trial_imports.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\diagnose_142_trial_imports_before_send.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\export_142_trial_input_plan.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\export_142_trial_input_plan_before_run.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\export_142_trial_input_plan_output.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\finalize_trial_bindings_r2.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\finalize_trial_bindings_r3.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\launch_142_trial_smoke_r3.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\launch_142_trial_smoke_r3_before_send.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\prepare_trial_binding_r2.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\prepare_trial_binding_r2_output.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\prepare_trial_binding_r3.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\prepare_trial_binding_r3_output.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\prepare_trial_import_r4.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\prepare_trial_import_r4_output.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\prepare_trial_upload_output_20261128.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\read_142_formal_namespace_setup.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\read_142_formal_namespace_setup_before_send.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\record_cl722_phase_a_review.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\record_cl722_phase_a_review_before_run.txt
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\relay_progress_complete_20261128.json
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\RULING_CL722_GPU0_INFOROM_STATUS.md
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\RULING_CL722_GPU0_INFOROM_STATUS.md.nowfill
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\STOP_CL722_TRIAL_BINDING_GPU0_R2_20261128.md
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\TRIAL_BINDINGS_R2_REASON.md
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\TRIAL_BINDINGS_R3_REASON.md
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_formal_config.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_guard_r3.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\TRIAL_IMPORT_R4_REASON.md
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_import_route_r4.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_input_plan_142_r3_20261128.json
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_run_r2.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_run_r3.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_run_r4.py
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_script_binding_r2_20261128.json
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_script_binding_r3_20261128.json
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_script_binding_r4_20261128.json
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_segment_r2.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_segment_r3.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\trial_segment_r4.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\upload_142_trial_bindings_20261128.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\upload_142_trial_bindings_r2_20261128.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\upload_142_trial_bindings_r3_20261128.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\upload_142_trial_import_r4_20261128.sh
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\formal_config_fixture_r2_20261128\unwrapped.json
- FILESYSTEM_ONLY cl722_mtr_trial_dispatch\formal_config_fixture_r2_20261128\wrapped.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0067_10.2.15.142\meta.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0067_10.2.15.142\request.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0067_10.2.15.142\stderr.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0067_10.2.15.142\stdout.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0066_10.2.15.142\meta.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0066_10.2.15.142\request.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0066_10.2.15.142\stderr.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0066_10.2.15.142\stdout.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0065_10.2.15.142\meta.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0065_10.2.15.142\request.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0065_10.2.15.142\stderr.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0065_10.2.15.142\stdout.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0064_10.2.15.142\meta.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0064_10.2.15.142\request.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0064_10.2.15.142\stderr.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0064_10.2.15.142\stdout.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0063_10.2.15.142\meta.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0063_10.2.15.142\request.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0063_10.2.15.142\stderr.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0063_10.2.15.142\stdout.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0062_10.2.15.142\meta.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0062_10.2.15.142\request.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0062_10.2.15.142\stderr.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0062_10.2.15.142\stdout.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0061_10.2.15.142\meta.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0061_10.2.15.142\request.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0061_10.2.15.142\stderr.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0061_10.2.15.142\stdout.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0060_10.2.15.142\meta.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0060_10.2.15.142\request.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0060_10.2.15.142\stderr.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0060_10.2.15.142\stdout.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0059_10.2.15.142\meta.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0059_10.2.15.142\request.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0059_10.2.15.142\stderr.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0059_10.2.15.142\stdout.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0058_10.2.15.142\meta.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0058_10.2.15.142\request.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0058_10.2.15.142\stderr.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0058_10.2.15.142\stdout.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0057_10.2.15.142\meta.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0057_10.2.15.142\request.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0057_10.2.15.142\stderr.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0057_10.2.15.142\stdout.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0056_10.2.15.142\meta.json
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0056_10.2.15.142\request.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0056_10.2.15.142\stderr.txt
- FILESYSTEM_ONLY cl447_wayformer_train_h5_build\remote\ssh142_log\0056_10.2.15.142\stdout.txt
- FILESYSTEM_ONLY cl131_post_seed2_tools\phase_b\ssh_log\3120_10.4.42.241\meta.json
- FILESYSTEM_ONLY cl131_post_seed2_tools\phase_b\ssh_log\3120_10.4.42.241\request.txt
- FILESYSTEM_ONLY cl131_post_seed2_tools\phase_b\ssh_log\3120_10.4.42.241\stderr.txt
- FILESYSTEM_ONLY cl131_post_seed2_tools\phase_b\ssh_log\3120_10.4.42.241\stdout.txt
- FILESYSTEM_ONLY cl131_post_seed2_tools\phase_b\ssh_log\3119_10.4.42.241\meta.json
- FILESYSTEM_ONLY cl131_post_seed2_tools\phase_b\ssh_log\3119_10.4.42.241\request.txt
- FILESYSTEM_ONLY cl131_post_seed2_tools\phase_b\ssh_log\3119_10.4.42.241\stderr.txt
- FILESYSTEM_ONLY cl131_post_seed2_tools\phase_b\ssh_log\3119_10.4.42.241\stdout.txt

## 3. PROBLEMS.md

|问题|数量|
|---|---:|
|引用目标缺失或摘要不同的条目|165|
|同摘要异路径的组|25,822|
|根目录散文件|217|
|最新回执末行不为 RESULT: PASS 的文档|77|
|无法读取、变动或遍历有异常的路径|196|

引用问题中，缺失目标 161 条，摘要不同 4 条。逐项位置见 [cl750_t5_index\\out\\PROBLEMS.md](out/PROBLEMS.md)。

## 4. other 类最常见的文件名开头

范围为全清单的 other 类。同一开头合并大小写，取文件名开头连续的字母、数字或标点，遇到下划线分词。

|开头|文件数|
|---|---:|
|`historical`|12,966|
|`expected`|11,145|
|`sample`|11,120|
|`identities`|9,084|
|`poll`|8,953|
|`w`|7,957|
|`rows`|6,048|
|`state`|5,830|
|`stdout`|5,551|
|`stderr`|5,434|
|`meta`|5,052|
|`index`|4,933|
|`test`|4,856|
|`0`|4,715|
|`header`|4,712|
|`request`|4,664|
|`1`|4,600|
|`5`|4,598|
|`2`|4,592|
|`3`|4,584|

## 5. T5 外已知的本机研究文件位置

- C:\Users\12254\.codex\skills\research-core

## 6. 前提、工具与覆盖范围

- 第 1、2 节的前提为派工 r2、同名回执、C01 核对纪律和 C02 工具说明。工作路径与输出均由构建脚本绑定。
- 第 1、3、4 节的生成记录为 build_index.py、INVENTORY.csv、RUN_LOG.txt 和 records/BUILD_FIRST.txt。输入文件逐个列在 INVENTORY.csv。
- 第 2 节的前提为验收计划、预记录摘要、检查程序及运行到停止点时已有的 P*.txt。适用的未运行项已逐项标出。
- 查询的引用数按 claims 目标、文件名提及和完整摘要提及去重统计出处文件。同名结果文件在 MENTIONS 中分别列出。
- 工具记录见 records/SESSION_SCAN.txt。扫描源为本 Codex 会话，记录命令参数摘要和风险词命中。构建器包含 out 内临时文件发布、更换缓存和可选台账输出清理的调用。
- 受保护文件只取文件系统元数据。数据文件只计算摘要；文档提取范围及台账输入条件见派工第 2 节。

## 7. 输出路径与 SHA-256

|路径（相对 T5）|SHA-256|
|---|---|
|[cl750_t5_index\\out\\ACCEPTANCE_PLAN.md](out/ACCEPTANCE_PLAN.md)|`aebdf04cab55f19b54f2cc5bef5060a8c78c46fcb1c869545a7304659e2a3fd2`|
|[cl750_t5_index\\out\\BUILD.lock](out/BUILD.lock)|`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`|
|[cl750_t5_index\\out\\build_index.py](out/build_index.py)|`90cb3498f1af3aa98ec3a03d53957d748579a9345a70197273a50420807b9aee`|
|[cl750_t5_index\\out\\BY_CL.md](out/BY_CL.md)|`4a5edd48137b8bee17b2ca06bd378acfeadc5c2771b0e9b915d063df070d5dd2`|
|[cl750_t5_index\\out\\BY_KIND.md](out/BY_KIND.md)|`f9561793837bab9e98228ff8871e04655f04c9802c1f7226ffb93c6047a2d723`|
|[cl750_t5_index\\out\\CATALOG.csv](out/CATALOG.csv)|`0b109f4a805f7ce957922a1497e87869e4386bf33c6999d917538dd7f375ef3b`|
|[cl750_t5_index\\out\\EDGES.csv](out/EDGES.csv)|`d99a18a287b629a362524bc162803b3c599017a2c0bfe8703823f80a8c96de60`|
|[cl750_t5_index\\out\\find_t5.py](out/find_t5.py)|`f0870911dd1118079fb6587e15e5810505f0bfec87e69a8d951e335f1f07b7c1`|
|[cl750_t5_index\\out\\FROZEN_AND_SIGNED.md](out/FROZEN_AND_SIGNED.md)|`fcb5a771bae70bf52131c83582751422377a107bcb0a25387d7c63f4a82bb56d`|
|[cl750_t5_index\\out\\HASH_CACHE.sqlite3](out/HASH_CACHE.sqlite3)|`5c4fc0a07dac2e2ca171078432a51768456b60a3c943a5743b1b744ab535b1ed`|
|[cl750_t5_index\\out\\HEX_INDEX.csv](out/HEX_INDEX.csv)|`e63b2cd74dd1bc3c7ea3ccf593dbb8ac8d5fa39c730de8b60a2862bc86a08c3d`|
|[cl750_t5_index\\out\\INVENTORY.csv](out/INVENTORY.csv)|`5a459bde6400bc34079eb3a717697cef30dcb3d6c533ef2c6354ec31dd55e673`|
|[cl750_t5_index\\out\\MENTIONS.csv](out/MENTIONS.csv)|`c4668162bd6be25655c468c310b9d46297a3ac633bdad17dbab919b541864e6f`|
|[cl750_t5_index\\out\\PROBLEMS.md](out/PROBLEMS.md)|`8a9b45d9eb2033905b5f589383322aa3cde4a600ed667093470066823c8c109e`|
|[cl750_t5_index\\out\\QUERY.sqlite3](out/QUERY.sqlite3)|`d57ab6376d700ccbb2036dc2c49d5985408a04c83939934af0d13b8d817a137b`|
|[cl750_t5_index\\out\\README_HOW_TO_FIND.md](out/README_HOW_TO_FIND.md)|`e7a92d029822c6b303397f5c7b04634727295d496fe44316d8bec5057eb04bf5`|
|[cl750_t5_index\\out\\records\\BUILD_FIRST.txt](out/records/BUILD_FIRST.txt)|`c1127dcc3255748ad0ae64c78c6b7c7b90a38e9f9806e131e3c7eadead363d0e`|
|[cl750_t5_index\\out\\records\\check_index.py](out/records/check_index.py)|`8855a485417267390a20d498a7dcd51094d8154b3bc8c25a93b1994bfcbae214`|
|[cl750_t5_index\\out\\records\\check_windows.ps1](out/records/check_windows.ps1)|`088dce9a7aa595acbf6ce1158d1ffbdb2736a61390d70f29c1be415a9cbbb7ad`|
|[cl750_t5_index\\out\\records\\P1.txt](out/records/P1.txt)|`b0be96cdf3761aeaa3c0bd4a7ddc73b3e163fd1cda6565ea8c5f9b8ba9da7e2f`|
|[cl750_t5_index\\out\\records\\PLAN_BEFORE_RUN.txt](out/records/PLAN_BEFORE_RUN.txt)|`0a5a243d7b75a160769af81ab218724b6c00cffb80f471ea9da6f02c57af32f9`|
|[cl750_t5_index\\out\\records\\run_acceptance.py](out/records/run_acceptance.py)|`6c08cce426cbfc397f9be4f798b516581206f493a6013badd78f8f52e4dd15ee`|
|[cl750_t5_index\\out\\records\\scan_own_session.py](out/records/scan_own_session.py)|`ec1a2004ec36d84283fec360f92639becbe78c0d38c2778faaf3f60b565fbbc1`|
|[cl750_t5_index\\out\\records\\SESSION_SCAN.txt](out/records/SESSION_SCAN.txt)|`b747a3f9a3af26bff88cbbf5173d537a5e6de31c09d69ebd8f7c21d9b547bc0e`|
|[cl750_t5_index\\out\\records\\write_report.py](out/records/write_report.py)|`6c6b4da3c2590d33e6aae2090a09958d7abf5be8e9f5dd1039cdaf1d1f369cf7`|
|[cl750_t5_index\\out\\RUN_LOG.txt](out/RUN_LOG.txt)|`11a968f8b473fd9d505d5fe401631adc258d461e8fc4dee59532df648e82ee15`|
|[cl750_t5_index\\out\\SUPERSEDES.csv](out/SUPERSEDES.csv)|`dcff87538b59f363251787fb73642a3f3208004ea66b168763614504f7a359ef`|

本报告的完整文件摘要随聊天交付。
