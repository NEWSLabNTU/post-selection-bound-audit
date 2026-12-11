# Source audit for consultation rounds 29–31

Version 2, revised under CL382 on 2026-11-20 (UTC+08:00). The v1 registry and evidence below are retained; their statements about the original 68-input verification describe the v1 drafting pass. This revision rechecked the dispatch/precheck, the five v1 input files, and 24 scientific source bindings used for the additions: 23 existing registry sources plus C253. All matched their expected hashes. The final section maps every addition/correction to precheck items 1–23, original excerpts and v2 locations. It governs the new material; no earlier audit statement constitutes approval of a v2 change.

This is the audit companion, not additional consultation material. Every bracketed packet citation resolves through the registry below. A citation KEY:line means that exact file's one-based text line; ranges are inclusive. T5 = D:/Codex/2026-10-23/task-5; NL = D:/Codex/NewsLab RTX5090. Relative paths in the registry are beneath T5 unless prefixed NL. Original excerpts below are deliberately short; separate quoted fragments are not represented as a continuous sentence. Mathematical implications and hypothetical examples are identified separately from empirical facts.

The dispatch SHA-256 was recomputed as d983980d8f9eae07a418f910ed7869b7d1703c8ee6115c8f224c7ba87194533c. All 68 mandatory input SHA-256 values were individually recomputed before substantive reading and matched the dispatch. Registry hashes below are those verified values. No optional report from REV section 7 was opened; no claim depends on independently inspecting those optional reports.

Earlier answer text is not quoted, including in this audit, under dispatch §1.5. A25C/A25F/A26C/A26F identify provenance of neutral paraphrases only; the underlying factual/rule excerpts are supplied from the question sources, packets and governing texts. No author attribution or preference from those answers appears in the consultation packets.

## Registry and verified SHA-256

| Key | Source path | SHA-256 |
|---|---|---|
| O | cl365_draft_heldout_registration_v0_2/out/OPEN_ITEMS_HELDOUT_ROUND2_v0_3.md | 4ee5e4e52098e5bda6a88359edd35ba1c56355d64e409f1efd30da5450762496 |
| REV | cl367_review_exposure_test_design_v0_3/out/REVIEW_EXPOSURE_TEST_DESIGN_v0_3.md | 8d4c31ee4a56d440ae56f42ea8fdda2bd941a2d58fe3f1d8fb3692a24f70bbf9 |
| P | cl366_draft_womd_addendum04_v0_11/out/PENDING_ITEMS_v0_11.md | 5399d672cac576c5af46ab152b7f8aa3df9fc2c65ff4fa0ef542f4adc4caf458 |
| HD | cl365_draft_heldout_registration_v0_2/out/HELDOUT_ROUND2_REGISTRATION_v0_3_DRAFT.md | 142013f3510e29b976893e76c874c63b1b7c810fa6a9382d3d7d02bb02699f12 |
| BIND | cl365_draft_heldout_registration_v0_2/out/BINDINGS_HELDOUT_ROUND2_v0_3.md | fe0ce669173a9b849231f536e5711685f6ba49567b845ae2b710660888cc007e |
| EXP | cl236_followup_registration_drafts/EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md | 79ed18c0216391b0c2e91aa7945a53824efe3a5dff39c17b58a61ea423ab3493 |
| WD | cl366_draft_womd_addendum04_v0_11/out/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_11.md | 233a4916f90f810a9a781f981acd09dc346d2c2ecf282b3ef84cfa539e02c774 |
| G370 | cl370_gate_cl365_v0_3/GATE_RECORD_CL365_DRAFT_v0_3.md | bc445dc35782c3f16dada260f44e4b5c43f68167d2ae1717de911263371a61c9 |
| G369 | cl369_gate_cl367_review/GATE_RECORD_CL367_REVIEW.md | 40f2f6c9451105b99f95fe601e1fc7aed9f204f115194ea008bd13b7892fa87f |
| G371 | cl371_gate_cl366_womd_v0_11/GATE_RECORD_CL366_WOMD_ADDENDUM04_v0_11.md | 9e41e5d6989e6f9d42f0c113de0edf5ffd9ed8442dc78216ce32a9aa9022e5f6 |
| R2152 | cl265_womd_addendum04/RULINGS_2026-11-18_2152_endpoints_after_cl290.md | 270ede6a291824db251debd28a9ce030622917c1c840eb35423a59e60956c5d4 |
| R2250 | cl265_womd_addendum04/RULINGS_2026-11-18_2250_three_confirmations.md | 42b51b549749c6dd2ace963a720d9e17127655900be029ca2f4a6b1514c819e9 |
| R1546 | cl336_rulings_rounds25_26/RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md | 0dff0c85c01dbeba53f2a5a2f9971a37da2dd9455f6db3669e4cdc63d7578f3e |
| R2115 | cl363_rulings_round27/RULINGS_2026-11-19_2115_round27.md | 7546d378aba821f25c72028255e966d3536e0e68376802cb7648a10299eea5ec |
| R2126 | cl364_rulings_round27_matching_unit/RULINGS_2026-11-19_2126_matching_unit.md | 5ef13900fe31b9885b4974bf925c0fe8d3d00f0b05b4ec98a87779dfba9d3257 |
| E01 | cl364_rulings_round27_matching_unit/ERRATUM_01_rulings_2115_2126_reviewer_additions.md | a7f491c5e910b4b0b7c79c35650168dbd2c21cce7d01bd3147ed8a94ca81be97 |
| R2139 | cl364_rulings_round27_matching_unit/RULINGS_2026-11-19_2139_erratum01_items_adopted.md | bb3ce7673283cc42e7afd8a6abbe835c48f9a19338376ce1fd589632dffcdf85 |
| E02 | cl364_rulings_round27_matching_unit/ERRATUM_02_more_reviewer_additions.md | 40c9153830fcae468907e87906efecc7caba33af6f7a590af171116365267464 |
| R2143 | cl364_rulings_round27_matching_unit/RULINGS_2026-11-19_2143_erratum02_items_adopted.md | 04a1edcb9269cfb80d0e834e059089f06de96d7d93628f0183fd4ee376796c91 |
| E03 | cl364_rulings_round27_matching_unit/ERRATUM_03_heldout_one_recording_per_day.md | 3f9d143e7a83235aa09a410ec2cd9d4daf3f0dd35a1a61f92812d7426e21d5d8 |
| R2246 | cl364_rulings_round27_matching_unit/RULINGS_2026-11-19_2246_erratum03_confirmed.md | e318789315f576e34185998815819887110177ef59782a0f4f1a39cc2a39f86d |
| R0021 | cl236_followup_registration_drafts/RULINGS_2026-11-17_0016_0021_noise_controls_and_retraining.md | 9aaf5a8fc34fb28dee02851b314649e9b58f23a848d5336ea73965a4fb4416cb |
| R0026 | cl236_followup_registration_drafts/RULINGS_2026-11-17_0026_four_layers_and_backup.md | 5cab3cf3aebef0983cd6eb8a64cbb273f836d627b7cb43017dab4c0968a801be |
| R0031 | cl236_followup_registration_drafts/RULINGS_2026-11-17_0031_backup_repo_and_three_items.md | 214f5f6feff3730ebff3497a46e763634586445824c8879e6d4030237e1a393d |
| R0036 | cl236_followup_registration_drafts/RULINGS_2026-11-17_0036_checkpoint_repo.md | 9ec613637333e66667f9a7eea390c7fc6534d35d0ff487c01ee3d20b422212f6 |
| R0940 | cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0940_external_round11_layer3_confirmation.md | 0c8ab8058869c78ce38eddbfd63489e66385c0ac5fdc2cd2e7f49f9518f193ff |
| R1040 | cl240_placebo_truth_and_round2/RULINGS_2026-11-17_1037_1040_round2_start.md | 3c50351bcd94a32392f76edf9bee76a12f9d48a84130b52dfb1b9c120d362533 |
| R1222 | cl320_rulings_round24/RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md | 57310db7877abaf5fdb598f4b1b936ac9353242946fa346e45cea06898bb8468 |
| R1304 | cl323_verify_audit_musts/RULINGS_2026-11-19_1304_reasks_and_must_verification.md | 09e8bb2bca3774f1fc5a270ed7d173964892d2351b809f55786fa945d91542a0 |
| R1553 | cl336_rulings_rounds25_26/RULINGS_2026-11-19_1553_option_C_and_round27.md | 9f80de30087e9d58545132750f86f7eef374aedd28c07351d088b8927c9c2301 |
| R1644 | cl336_rulings_rounds25_26/RULINGS_2026-11-19_1644_branch2_diagnostic_literal.md | d578998f5f364eb870d1481dad116bd06803341dd14eae51391651e26133daac |
| R1658 | cl336_rulings_rounds25_26/RULINGS_2026-11-19_1658_addendum03_freeze.md | e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc |
| ST | cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd |
| POL | cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de |
| PA2 | cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md | 6ca9028664c158db26b8ac9b533d0cdada21ba72021222a6c04b1b7d2e6324ef |
| PA4 | cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md | 68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc |
| SPL | NL/数据集/split_registration_v2/SPLIT_REGISTRATION_V2_REPORT.md | 87ebb9cf68b16a18d49d21a3901c1ae76c6b7dfe229968ed44effcde7a061dac |
| NREG | cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79 |
| N03 | cl337_noise_addendum03/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504 |
| WREG | cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313 |
| A05 | cl234_prereg_drafts_before_cl231_results/POLICY_ADDENDUM_05_DRAFT_v0_1.md | 5a819ce91b11107e15048525559ae12adc1e4b32e6012eb3c99346580017a540 |
| D290 | cl290_own_swap_override/DESIGN_CL290_v0_1.md | f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665 |
| SUP290 | cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md | 048ed675dcf4ba26cf77ffa75c65c44f138d748a3a3159391e55733d99e1e5bd |
| F290 | cl290_own_swap_override/part1/CODE_FREEZE_CL290_PART1.md | 0006e0828c2e0a6b34de891f27db62c8e99e4a0309687653c00d578ed5a4efd3 |
| REP290 | cl290_own_swap_override/part1/REPORT_CL290_PART1.md | 16dcb2a1b88653cb1c08fe5bf0ae41d5e31c96b6daaedac099f0e63e49c9ffa0 |
| C259 | cl259_direction_prior_selection_controls/SPEC_CL259_v1_2.md | bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254 |
| C259PY | cl259_direction_prior_selection_controls/code/cl259_run.py | f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291 |
| C254S | cl254_training_split_bias/SPEC_CL254_v1_1.md | a3828752ca8c4c3929af4e9a4affb68d9f4900c7c72cfc139c01fe61fdfabefb |
| C254R | cl254_training_split_bias/REPORT_CL254.md | b0e80f726d0e209629aeb7a31ce1ad296714a2082088a37d76d08a8f9621651d |
| C298S | cl298_womd_one_forward_port/SPEC_CL298_v0_2.md | ee74e296d142c1caca09cea2a0499a535e42fcbdb4d079703f5994dcfab0c487 |
| C298R | cl298_womd_one_forward_port/REPORT_CL298.md | 8371a071a31dc48d6e95e2ec8e7a0d7753a69eeeac871bb89c2830ded4194739 |
| C298PY | cl298_womd_one_forward_port/exec/code/cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6 |
| CARRY | cl337_noise_addendum03/WOMD_CARRYOVER_FOR_ADDENDUM04_v0_2.md | d481a2e1c5be74fe0534f2415c18d18fd18f14197830647f527a2993004b2057 |
| AM286 | cl337_noise_addendum03/SPEC_CL286_AMENDMENT_01_v1_0.md | c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85 |
| C168 | cl168_cross_seed_s2_s3/cl168_cross.py | ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902 |
| S308 | cl308_womd_noise_controls_presealing/SPEC_CL308_v0_2.md | 5e17c74b63200563d022682f3b3bcd22d02fe2ac136e584b7d89c6e81d43c88b |
| REP308 | cl308_womd_noise_controls_presealing/REPORT_CL308_WAVE1.md | 4e2547800305274843fef7cf4d92b3a5c4c4bd4c2122493b254074d3d8e28fd9 |
| P25 | cl334_external_view_round25/PACKET_ROUND25.md | 9d7f20864eb4c878eebdd6b0db938728ff2f6266215e6248129ac1b77d2046ad |
| A25C | cl334_external_view_round25/response_codex/RESPONSE_ROUND25.md | ad7ae5bd85fc36cf8a8c9a4bda89b18fb5ecc6f0e91e9804d5c85e8dcbf76992 |
| A25F | cl334_external_view_round25/response_fable52/RESPONSE_ROUND25.md | 6bb1ef2611787aa3140fd93b3ce6f79bd11061e9d7a3e7cf3b0b63680a3e9555 |
| P26 | cl335_external_view_round26/PACKET_ROUND26.md | f09c60e96ab008aa27575708cbf384c25c9f18b048429edcaaf9d11fa08f89c0 |
| A26C | cl335_external_view_round26/response_codex/RESPONSE_ROUND26.md | 54670998b32d6c71c71f4e77e17c499cc134edb3beb43df5b83e99f0fd5420fb |
| A26F | cl335_external_view_round26/response_fable52/RESPONSE_ROUND26.md | 27fe8820fef4f2f4fdcb401568b6b77624373fa1d49325cac0e4ca51d4adf2a0 |
| P27 | cl362_external_view_round27/PACKET_ROUND27.md | 9022640097e2ebb1e580eef1ca77b32843aab6a50507ac3f1159be9d372c31e1 |
| A27C | cl362_external_view_round27/response_codex/RESPONSE_ROUND27.md | f6dfa05b0152bd584f35b5263a1f78acb86ee1dd4ce83aedd458a9b5cef85372 |
| A27F | cl362_external_view_round27/response_fable52/RESPONSE_ROUND27.md | 7ae5ba48de47cb9fb645d2e52bff873d8f42422f1d45ec0dd0d0d4473ce0e48c |
| INDEX | cl365_draft_heldout_registration_v0_2/inputs/INDEX_SNAPSHOT_2026-11-19_2147.md | af3f643673545c4255e3a2b88dbaec0de878dac9ab1ec65f3aa14e25d8259457 |
| LEDGER | cl365_draft_heldout_registration_v0_2/inputs/LEDGER_SNAPSHOT_2026-11-19_2147.md | 0dcfc2b9352722104a855da133be985a67fbbc38cbedbe32a4391ad28e3a5319 |

REP290, A27C, A27F, INDEX and LEDGER were hash-checked only. Other entries were read in whole or in relevant excerpts; inclusion in the registry does not claim every line was read. Source code was printed as text only, never executed. Reported counts from REV were checked against its text and G369, not regenerated from restricted manifests.

## Common evidence: population, quantities, aggregation and access

| Packet statement/use | File:line and original excerpt |
|---|---|
| Metric, sign, legal action space; all backgrounds | P25:9–11: “from +0.1 to +3.0 s”, “the trajectory with the highest predicted mode probability”, “14L swaps”; ST:94 specifies removal followed by appending the replacement; ST:269 defines H with zero abstention. Positive gain follows the stated subtraction J(S0)−J(action), not an additional empirical claim. |
| Four frozen mm parameters; R29/R30/R31 | ST:70: “θ1 = U_Pdel；θ2 = Del_sel − Del_rand（gate 匹配的均匀随机删除）；θ3 = F_excess_Gdirect；θ4 = F_Gdirect”. |
| Hierarchical day aggregation | ST:71: “窗口差值先在 recording 内平均 → 同一 vehicle-day 的 recording 均值再平均 → vehicle-day 等权”. |
| Seed average, structural zeros and empty days | ST:77–83 distinguishes separate systems/arithmetic mean from ensemble and seed selection; ST:82: “记 NA 并报告数量，不记为收益 0”; ST:263 supplies the three-system summary. ST:269–274 distinguishes legal headroom and policy gain; ST:271: “N_w ≤ K 的窗口 H^del_w = 0”. |
| Development population | ST:111: “评估总体仍是冻结清单的 **2,915** 个 ego 窗口（40 个 vehicle-day，146 个 recording）。” SPL:29 independently reports 146 recordings and 40 days. |
| Confirmation one recording per day, unselected recordings | SPL:33 gives 243 recordings/243 days; SPL:39–40 gives 631 unselected and 243 selected. E03:17 contrasts this with multiple development recordings per day; E03:23–31 corrects matching/allocation interpretation. R2246:17–21 adopts it, including “录制内（留出集上即车日内）匹配” and “车日间分配”. These are pre-eligibility counts, not read from manifest entries. |
| Formal inference remains closed | ST:198–213: “不申请开放。正式总体推断保持关闭”; ST:238: “论文主句先报 A”; “措辞区分"留出的 recording"与"没见过的车辆或日期"，现有切分只支持前者”. ST:234–248 limits the target to realized eligible-day means conditional on fixed fits and observed composition. |
| Δ reference and precision | ST:73: “1% 是暂定的操作性参考，不是通用的实质收益标准。” ST:409 binds the three-system development baseline; PA4:44 gives “3.1852250056378315 mm” and strict greater-than handling. These do not define an exposure threshold. |
| Dual bands, four cases, cluster formula | ST:218 specifies V_ID+V_date−V_day, G/(G−1), df=min(effective IDs,effective dates)−1, 0.99375 and the maximum-component fallback when V≤0. ST:219: “文字结论以较宽的一条为准。” ST:220–223 supplies outside both/same side, day-only, inside both, cluster-only cases. ST:225 limits the old authorization; R1546:25 explicitly extends it to three new contrasts without validated coverage. |
| Missing day band, descriptive points and ratios | ST:237: “某个城市层的有效日数 ≤ 1 时，登记代码判该区间不可用，如实报告，不合并层、不填零。” ST:259 limits scalar bands and handles degeneracy; ST:261: “分母为 0 的比值记 NA，报告 NA 的个数，不填 0。” ST:262 fixes average ranks, constant-variable NA and pooled-window correlation. |
| Frozen speed and display precedent | ST:321: “静止 v0 < 0.5 m/s；低速 0.5 ≤ v0 < 5 m/s；行驶 v0 ≥ 5 m/s。” ST:323: “层内窗口少于 30 个或 vehicle-day 少于 5 个时只报窗口数与天数。” PA2:23: “满足 B5 的显示规则（≥ 30 个窗口且 ≥ 5 天）”. |
| Folds, final fit and exclusion sets | POL:39–40 uses vehicle-days; POL:40: “同一天的全部 recording 与窗口在同一折。” Its sort key is SHA256("selector-fold-v1\|" + vehicle_day), city-wise cyclic folds 0–4. POL:156–166 supplies nested exclusions; POL:164: “五折留出分数选 (T*, τ*)，再在 40 天上拟合，数值 τ* 原样带到 confirmation。” POL:166 identifies first-round candidate U, action-rate and selected-U outputs. |
| Unknown city, inputs, dependence | POL:51: “不当作一个城市，也不猜城市。” POL:52 excludes object IDs/absolute keys as learned features; POL:63 uses ego-relative histories and a nominal grid. POL:214–215 conditions fixed-OOF bands on the fits and distinguishes day grouping from vehicle-ID grouping. |
| 7b and freeze boundaries | POL:209: “全部在 confirmation 的任何输入被读取之前封存。” ST:74,424–430 places D2 execution/adjudication, model plans, supplemental registrations and “confirmation 的账本保留内容、预算与其余安排” before/in 7b. ST:440 forbids “在 7b 获批之前读取或列出 confirmation 的数据与结果”. HD:111–125 lists unresolved bindings; no completion is inferred. |
| H5 rebuilding and identity | ST:114 gives the ego sdc_id movement-filter exemption and unchanged other filtering. ST:122: “补齐走的是整份重建，不是向旧 H5 合并。” ST:125 binds base_dataset_provenance_cl133.py / 651d3030. ST:128: “同一份数据只在一台机器上构建，不跨机器拼接。” |
| WOMD replication and truth boundary | WREG:9–13 distinguishes the main nuPlan study and separately trained AutoBot WOMD replication; WREG:49 fixes one window per scenario; WREG:52,58 requires all three seeds to finish training before future-truth access. This supports neither a controlled dataset effect nor generalization to all models. |

## Governing rulings used across questions

| Scope/use | File:line and original excerpt |
|---|---|
| Development closure | R2152:15: “选择与一次前向修正这条线，在 nuPlan 开发集上不再做新实验。” The same clause separately retains frozen noise-control execution. |
| Endpoint hierarchy, descriptive arms, no extra development test | R2152:16–19 names N6/calibration, S/N6, M1/M2/N6-1se, excludes T1/T2 and says “写定后不在 nuPlan 开发集上验证”. R1546:24: “nuPlan 留出集以 N6 − 校准为主，S − N6 为关键次要。” R1546:26: “第二轮草稿原来的主终点（挑战者对原生的总收益）与次要终点（挑战者 − G_direct）作废。” R1546:27: “H_cv、G_direct、P_del 只作描述；冻结的四参数族不动；只读一次。” R1546:28 binds final fitting and exposure work before unlock. |
| N6-1se | R2250:18: “在同一 (α*, κ*) 的 12 个门槛里，取内层留出收益 U ≥ U* − SE 的那些当中出手率最低的一个（含全不出手）”; “出手率相同取网格号小的”. R2250:30 fixes the selected N6 row's SE and stopping for fewer than two scenario units. The nuPlan unit remains O3. |
| B1/B3 and post-development disclosure | R2115:19: “B1、B3 放到留出集上做”; “B1 的调整变量加入自车速度”. R2115:20: “全部标为"看过 dev 收益之后设计的次要描述"”. R2115:34–40 defines P_diff/reference additions, primary difficulty×L strata and its narrow fit exception. |
| Matching and action counts | R2126:26–40 specifies system-wide and within-recording W-N6/W-S plus A-S, with “报告录制内参照减系统级参照的差” at line 34. R2126:43–47 distinguishes matched within-recording rate, global count, raw-window action fraction, day-equal action mean and disagreement fraction. |
| Candidate pools, ties, seals | R2126:49: “投影非零，且训练分位桶非空”; R2126:51 requires reporting forced-abstention frequencies. R2126:53 uses byte-order ties; R2126:54 forbids label selection; R2126:55: “参照的选择与策略动作一起，在接入标签之前封存”. R2143:16 defines ungated N6/S actions; R2143:18: “留出集上零投影与空桶出现的频率在解封后报告，与选窗分歧率放在一起。” |
| Additional strata and B2 | R2139:19: “主分层仍是 P_diff 五分位 × L 档。” R2139:20–24 defines actual-J and P_diff AUC, hierarchical weights and half credit for ties. These do not settle B1 regression weights. |
| P_diff fit/output prohibition | R2139:27–30 fixes 20 inputs, native J/100, 3,000 updates and no inner search; line 29: “不读 P_diff 在 dev 上的任何结果，包括它自己的 dev 精度”. Parameters are sealed before unlock. |
| Reference contrasts' band scope | R2139:33 defines the exact legal-action mean for A-S. R2139:34–37 gives five contrasts both nominal 98.75% bands and the wider-band convention; line 37: “分层格子只报点值。” The allocation difference is separately requested, not automatically a sixth band-authorized contrast. |
| Exposure approvals and checkpoint preservation | R0021:24 protects original checkpoints. R0026:7–11 identifies census, “安慰剂校准” using “现有三颗种子的表”, core retraining, selector folds and held-out layers. R0031:10: “交叉重训只在拉斯维加斯做”; “先做一对种子、按精度规则决定是否追加”; “confirmation 的解锁排在暴露检验 dev 部分之后。” R0940:4,9–10 makes layer 3 optional while retaining pre-unlock development completion. |
| Exposure sequencing | R1546:48: “共同观察普查与安慰剂校准可先做；设计先送独立复审再冻结；重训等 WOMD 第三颗种子训完。” R1546:50–51 does not grant general development B-analysis permission. |
| WOMD roles and descriptive levels | R1546:21–22 defines W1=S−C-eval and W4 primary/W2 key secondary; R1546:30: “N6 − M1、M2 − C-eval 两个描述读法定在固定 95%，同一批行的 98.75% 带列在旁边。” R1546:31: “两个水平给出的读法不同时，标"取决于水平"”. P26:123 is explicitly titled “Which bands should select the two descriptive sentences on WOMD?” |
| WOMD noise levels and scoring | R1222:11 changes noise-control scenario rows from 2,000 to 20,000 at nominal 98.75%. R1222:12: “两者一致才记命中或不中，不一致记"取决于水平，不判分"。” Its historical “只用于判分的带” is the wording questioned in P6, not a different scoring rule. |
| Search sentences | R1546:35–38: “门槛与次序不变”; “带写明"名义 98.75%"。WOMD 再加"假定场景彼此独立"。” Equality at 0.50 fails high; at 0.20 passes low. These clauses do not settle the WOMD missing-band extension. |
| Retest sentences and step 1a | R1546:39–42 adopts literal branches 3–5 and removes the seed-specific-component/numerical-accident characterization. R1553:13–17 defines T′/S′ using original other-seed winners on the perturbed target, both S/S′ for later branches, and the any-negative-upper-bound diagnostic. R1644:15–18 approves exact diagnostics and ordering, with no statement about T from an S′-only witness. |
| Frozen scope | R1658:19–23 records the freeze and distinguishes unfrozen carryover. N03:3 gives the 16:59 text timestamp after 16:58 approval; N03:7: “适用对象为 nuPlan 三颗正式种子 20261006、20261007、20261008。” |

## Round 29: fact and option map

The O ranges below are the complete source-listed question/options, not approvals. Every option in each range is retained in the corresponding packet's (d). The additional evidence column maps its (b)/(c) and any concrete definitions needed to assess consequences.

| Question → option source/excerpt | Additional original evidence and packet use |
|---|---|
| O1 → O:5–16, “双门指仅用 v₀ ≥ 0.5 m/s 的训练记录拟表，再仅在 v₀ ≥ 0.5 m/s 的评估窗应用。” | C254S:65–79 defines tables from training records without that fitting-speed gate. C254R:11–12 reports no recording identity and 4,585 low-speed training records. C254R:1368 lists available fields. R1546:27 preserves old roles. No double-gated effect is established. |
| O3 → O:18–28, “以窗口为单位”, “以录制为单位”, “以车日为单位” | C298PY:74: “WOMD: one unit per kept scenario (all of them, zeros included).” C298PY:79–80: “nuPlan form (synthetic checks only): per recording the mean over its kept windows, per vehicle-day the mean over” / “its recordings with a kept window; one value per day with a kept window (zeros included).” C298PY:92–95 fixes U≥U*−SE, lowest rate then grid; C298PY:388–398 uses sample SD/√D and stops D<2. C298S:134–135 identifies synthetic checking/no real N6-1se development backtest; C298R:268 says the real nine-arm comparison excluded it. R2250:18,30 and R2152:18 govern. |
| O4 → O:30–40, “实际 J 无法作解封前的无标签变量。” | A05:46–51 gives pair-mean native-J quintiles for B1 and system-J difficulty for B2; R2139:19,27–30 forbids the P_diff development-cutoff option's necessary output read. The existence of reusable same-definition native-J cutoffs is unknown, not asserted. |
| O5 → O:42–54, “它只是候选值” | A05:48 has the B1 below-30-window exclusion and excluded-count reporting; ST:323 and PA2:23 give the separate 30-window/5-day B5 display precedent; R2139:37 restricts new cells to points. |
| O6 → O:56–66, “C-med、N6、S 的最终拟合已获准。” | POL:39–43,156–166 gives day folds, exclusions and final numerical-threshold transfer. C259:13–18,52–57 specifies residual exclusions and N6 fits; C259PY:212–233 supplies median tables/fallback, 277–291 OOF exclusions, 368–405 S grid/gate and 506–524 N6's own selection. The procedure's existence does not establish a final all-development entry. Neutral prior-answer provenance: A26C:11; A26F:33 (no quoted answer text). |
| O7 → O:68–78, “窗口等权”, “层级权重”, “平均秩”, “速度档指示量”, “连续速度” | A05:47: “H 的秩对三个协变量的秩（含截距）做最小二乘，取残差；报告两组残差的 Pearson 相关。” A05:47–48 identifies both J values and L, plus window-count weights for within-cell correlations. R2115:19 adds speed; R2139:20–24 separately fixes B2 AUC weights. |
| O8 → O:80–90, “沿用 v < 0.5、0.5 ≤ v < 5、v ≥ 5 m/s” | ST:321 gives the exact three speed boundaries; R2115:37 and R2139:19 fix primary difficulty×L strata. Including speed strata requires a choice; speed in B1 is already fixed. |
| O9 → O:92–103, “两组都须以合格录制为范围、给两个有符号点值” | ST:212–213,238 closes general inference and restricts wording to held-out recordings. A26F:35 and A26C:11 are the prior formulations' provenance; they are neutrally paraphrased, never quoted. O:97–98 is therefore intentionally not reproduced here. |
| O10 → O:105–116, “动作封存后是否在一次标签连接中报告 P_diff 与实际原生 J 的 Spearman。” | A05:20 is the older development-quality proposal; R2139:27–30 supersedes permission to read P_diff development outputs; R2126:52–55 requires label-free selection and sealing. ST:262 supplies average-rank/constant-variable/pooled-window conventions. |
| O11 → O:118–128, “新增描述量均不能恢复 v0.1 的总收益主终点” | R1546:24–27 fixes the new hierarchy and supersedes native-total priority. Native totals and three inter-policy/calibration contrasts are distinct displays, even where additive algebra relates them. |
| O12 → O:130–140, “两例均只作参照” | D290:59–60 defines M1/M2; D290:64,81 gives the historical development 98.75% convention. R1546:30–31 plus P26:123 establishes that the fixed-95% rule is WOMD-only. SUP290:19 shows M2 regating; no mechanism-only interpretation follows. |
| O13 → O:142–152, “在各系统同一支持上先取均值之比，分母为零记未定义” | A05:51's old B2 is G_direct, not a settled N6/S quantity list. R2139:34–37 restricts new strata to points. ST:261,263,269–274 supplies NA ratios, system summary and the distinction between native swap H and policy-specific actions. |
| O14 → O:154–164, “冻结 v0.2 本身不能代替 7b 批准” | ST:424–430,440; POL:207–209; HD:111–125 enumerate remaining evidence and input/label boundaries. EXP:140–145 and R1546:28 add exposure definitions/completion. |
| O15 → O:166–176, “发生该回退本身不等于带缺失。” | ST:218–225,237,259 gives the cluster fallback, paired reading, sparse-city and degenerate-band cases. Availability in actual held-out data is unknown. |
| O16 → O:178–189, “不能将没有训练主轴的空桶误作一次已测得的零投影。” | C259:52–55 fits the training-bin axis; R2126:48–51 fixes the candidate pool and reporting; R2143:18 requires frequencies alongside disagreement. |
| O17 → O:191–203, “0.851／0.830／0.823” | A05:46–49 supplies those three historical unadjusted development correlations and B1 definitions. R2115:19–20 moves B1 to held-out and fixes secondary-description status. No correlation was recomputed. |
| O18 → O:205–218, “同一支持上三个增量满足加法关系。” | EXP:13,143–145: “U、H̄、J(S0) 的分层值，以及"未见过 − 见过"的差”; R1546:24–28 fixes full-set roles but not all stratum quantities. REV:126 maps this to D1. City/route composition makes the strata observational. |
| O19 → O:220–231, “同速度层、异车日的秩近邻规则” | C259:18,65 defines label-free donor predictions, P3 speed tiers and speed key 1+abs(v0). SUP290:16: “不加同折或训练折的限制”; SUP290:19: “M2 取供体在同一 (a, α*) 下的 BASEB 元素，重新过 N6 的门，只做外折；没有供体的窗口不出手。” F290:36 confirms rank-nearest matching. |
| O20 → O:233–245, “额外给分配差配带需单独确定” | R2126:34 mandates the difference; R2139:34–37 authorizes five other paired contrasts' bands; E03:23–31 and R2246:17–21 correct allocation to between-day interpretation. |
| O21 → O:247–258, “dev 的窗口数不能作为留出资格数” | ST:111–128 documents development rebuild, exemption and writer; ST:430,440 preserves 7b/input rules. The two same-definition construction paths are proposals, not newly executed builds. |

The background N6/S/C-med definitions additionally map to C259:15–18,52–57,77; C259PY:212–233,368–405; HD:29–33; D290:59–60; SUP290:19. C259:77 retains original S(F0)'s λ≤2.0 grid. Native headroom's failure to bound a direct correction is a distinction between the stated action domains, not a measured counterexample.

## Round 30: counts, algebra and execution evidence

The registry supplies full file identities; this section maps all numerical/background assertions beyond the shared evidence. REV's audited counts are documentary evidence here. No manifest counting or experimental computation was repeated.

| Packet statement | File:line and original excerpt |
|---|---|
| Development IDs/dates/overlap | REV:81: “full 与 matched 都是 40/14/34（车日/ID/日期）”; “训练与 dev 同车日 0、同编号 14、同日期 13；14 个 dev 车日命中这些日期。” |
| Five verified same-city/same-date days, not eight | REV:82: “结果 5。若只比 city 字符串得到 8”; “5 是按登记城市可确认的数，不是所有真实同城日的上界。” G369:23–31 independently checks the required count corrections. POL:51 prohibits equating unknown origin with a city. |
| X/Y composition and geography | REV:74–75 gives X=12,16,17,26,38 and Y=35,47, development counts 16/46 and 10/35 (days/recordings). REV:84: “登记城市为拉斯维加斯的 dev 是 23 天，未知的 3 天都在 Y；其余 14 天包括 1 个未知日。” EXP:77–89 gives the proposed blocks and union deletion. |
| Deletion and retained counts | REV:85: “M_X 删 22/69/1006、留 117/495/4309；M_Y 删 23/81/1184、留 116/483/4131（车日/录制/分片）。这些均不是样本数。” G369:28,31–32 cross-checks counts/fields, not retained samples. |
| Training samples, H5 fields, unresolved lineage | C254R:1362 records 705,832 samples, identical file lists/20 roots across formal seeds; C254R:1368 identifies center_objects_id, scenario_id, dataset_name, kalman_difficulty and h5_path, without a recording key. REV:111: “未核两个过滤后样本数、百分差、训练步数、同配置可执行性、是否过门。” REV:151–152 makes sample→recording/day mapping a prerequisite. |
| Coverage after deletion and shared dates | REV:86: “M_X 的编号覆盖数为 0/10/14，同日数为 0/1/10；M_Y 的编号覆盖为 16/0/14，同日为 1/0/10。” “X 与 Y 自身有两个共同日期（06.12、06.15）。” EXP:150 and REV:108 leave physical identity/mechanisms unverified. |
| Crossing definitions | EXP:100–105 defines e_X, e_Y, e, δ and c; EXP:103: “暴露效应 e = (e_X + e_Y) ÷ 2”; EXP:104: “c 与 δ 应当相近”. REV:35–40 provides the corrected algebra and warns that agreement does not identify exposure mechanisms. |
| Algebra and weighting, not new data | REV:35–41 supplies e_X=m+τ_X, e_Y=−m+τ_Y, e=(τ_X+τ_Y)/2, δ=m+(τ_X−τ_Y)/2; interaction terms remain. Equal-block day weights 1/32 and 1/20, the 6/26 residual under 26-day weighting, the independent-block variance expression and the placebo identity are algebraic restatements of those definitions. G369:30 checks the estimand algebra. |
| Q sign | REV:19 distinguishes native error, room and gain; REV:112: “U 须指明策略、基线、系统、外折动作和适用日。” A positive deletion contrast raises Q; its desirability follows Q's definition, not one generic interpretation. |
| Placebo dependence and additions | REV:41 supplies the shared-model identity e_13=e_12+e_23. REV:113: “三颗组成三对”; “追加一对为 20261008、再 2 次”; “不得把天数翻倍作独立样本。” EXP:91 sets seed 20261007 first; EXP:119: “是否追加只看区间宽度，不看点估计的方向。” |
| Proximity scales and unknown matches | EXP:58: “(R, T) = (100 m, 10 s) 与 (300 m, 60 s)”; REV:109: “同时满足”; “两档阈值的实证依据、命中数、命中清单和除去后的数值。” These latter items are explicitly marked unverified in the source. |
| Anchor-only access | EXP:59: “只用时间戳与 ego 在锚点帧的位置，不读未来帧，不读任何模型输出”. The same line requires check_split and access logs. POL:52,63 gives ego-relative histories/nominal time; REV:129,155 requires compatible absolute anchors/time/city and an authorized access path. |
| Mixed-fold infeasibility | REV:83: “dev 为 4,2,1,3,6,6,4。” REV:24,115,132 and G369:27 show strict alternation cannot produce 16/10; sizes lie between 12/14 and 14/12. ID 17's one day cannot span both folds without splitting a day. EXP:131–138 defines 20 salted mixed partitions; REV:132: “20 张表共享数据，不能当作 20 份独立复制。” |
| Held-out exposure counts | REV:107: “27 个 confirmation 编号中训练见 26、dev 见 14，86 个日期中训练见 44、dev 见 29”; “未核同城日期在 confirmation 的交／并集数、各指标的有效车日数”. The packet's 14/13, 26/1 and 29/57 sides are complements of those reported totals, before eligibility. EXP:28,143–145 defines the four indicators. ST:228,241 separately describes dates seen in any city. |
| Resource, mapping and gate status | REV:147,151–157 explicitly leaves current state/access/lineage/compatibility unresolved; HD:111–125 leaves final bindings unresolved. EXP:92 requires usable filtered training; EXP:123: “重训的任何步骤不得覆盖、移动、重命名或删除它们。” No current server-state claim is made. |

## Round 30: complete question/options map

All options in the cited authoritative question-source row are preserved, including multiple choices within one D question. Numerical settings in those rows remain proposals unless identified above as settled.

| Question | Option source and original excerpt | Governing facts/rules used |
|---|---|---|
| D1 | REV:126: “第一层产出两档命中计数、覆盖日和集合”; “固定策略遇到预测器变化”; “若每个新预测器重新拟合，将连同重新适配的作用一起估计” | R0940:4; R1546:24–28; ST:271; EXP:13,100,131–145. Layer 1 counts/sensitivities; layer 2 predictor-only/frozen-policy/refit; layer 3 first/second-round chains; layer 4 all/subset new increments plus optional historical U. c on undefined support is NA. |
| D2 | REV:127: “窄读”, “宽读”, “有限例外”; “全 dev 最终拟合本身已有授权，不等于可报告它在同一数据上的新性能。” | R2152:15; R1546:28,48–51; R0031:10; R0940:4,9–10. The alternatives interpret scope and request an itemized decision; they do not assert contradictory authorizations. |
| D3 | REV:128: “保留获准的 7 个编号／26 天”; “若要将主对象改成严格的已知城市，须显式改域并重算分块、删日和所有分母。” | R0031:10; POL:51; REV:82–85. Preserve/disclose vs explicitly change domain; optional known-city sensitivity; unknown as indeterminate or predeclared bound. |
| D4 | REV:129: “若有经核准、只含历史锚点的绝对位置、统一时间与城市元数据”; “若必须打开受真值守卫保护的源” | R0026:7; R1546:48; EXP:58–60; POL:52,63. Both paths require source/access checks; REV:17,129,155 supplies match/causal limitations. Deduplication/common-window masks/reaggregation are specifications requested of the respondent, not claims that a source or procedure already exists. |
| D5 | REV:130: “可保留等块 e”; “可同时列两块点和条件描述带”; “若改报 26 天日等权主量”; “仅报点和覆盖数” | ST:71,225,259; POL:214–215; EXP:102–107,119; REV:35–41. Optional ID/date deletion sensitivities; conditional bands do not establish coverage. |
| D6 | REV:131: “三对正式种子作相同掩码上的描述性负对照”; “外部实质尺度／事前精度目标”; “另设匹配删量但不针对目标编号的伪删集” | R0026:8; R0031:10; R1546:48; EXP:91,105–119; C254R:1362; REV:41. Descriptive/mapped/external thresholds, approved precision-triggered second pair, and separately authorized sham deletion all retained. |
| D7 | REV:132: “跳过”; “保持 16/10 大小同时放宽编号内严格交替”; “保持逐号尽量平摊” | R0940:9; R2152:15; POL:39–43,156–164; REV:24,83,115. Undefined fits, inner folds, training support and salt averaging must be defined; twenty partitions are not independent replication. |
| D8 | REV:133: “四个边际二分”; “最多 16 格”; “v0.2 可并入 7b 或作 7b 引用附件” | ST:225,228,237,241,259,424–440; POL:209; R1546:24–28; EXP:143–145. Stratum-band scope and missing support remain choices; full-set authorization is not extended implicitly. |
| T1 | REV:140: “相对差门”; “绝对样本／更新步数差的门”; “仅披露构成失衡而不设硬停” | EXP:90: “两者相差超过 10% 即停止报告 [待裁定]”; EXP:123 protects checkpoints; REV:85,111 and C254R:1368 leave retained counts unknown. The packet requests value, denominator, equality, stage and uncomputable handling. |
| T2 | REV:141: “事前实质界值”; “三对安慰剂统计量→判读线”; “仅报告点与描述带、另定独立的精度追加线” | EXP:113; ST:73,409; REV:19,21,41. Concrete Q-specific thresholds or complete mappings are requested, not chosen here. |
| T3 | REV:142: “一个指定 Q 的宽度”; “多个 Q 的宽度组合”; “固定全宽或半宽、比较界值、等号、带缺失／F3 未过的处置” | R0031:10; EXP:91,119; REV:113. All touching/crossing/inside/outside/unavailable cases, maximum extra pair, synchronous shared-day resampling, final wide-band wording and adaptive limitations remain explicit requests. |
| T4 | REV:143: “固定并列报告紧／宽档”; “若要用几何命中数、c−δ 或跨档差别触发停止／降级” | EXP:58,104; R1546:48; REV:17,35–40,109. Numerical-only vs numerical triggers, and choosing/changing proximity scales, all retained with boundaries/NA/basis requested. |

## Round 31: definitions, literal sentences and execution facts

| Packet statement/use | File:line and original excerpt |
|---|---|
| N1/N1b definitions and amplitudes | NREG:28–33 defines translation of non-ego history with other attributes fixed, shared draws and own-native-baseline gains. NREG:39–49 specifies N1/N1b, 14L searches and √14 joint displacement. WD:131–136 transfers this to scenario means and amplitudes 0.1, 0.3, 1.0, 3.0 m; 0.1 m alone selects search wording. |
| N2 and normalized quantities | NREG:53–57 defines 0.01/0.1 m perturbations, shifts reused across actions and original winners retested on each perturbed ledger. NREG:93–95 defines R, T, S and undefined denominators. WD:137,140–141 supplies WOMD directions and step 1a. N03:35: “缺记录或缺动作键不能当作弃权。” N03:37 gives T′=(Q′_A+Q′_C)/2 and S′=(R−T′)/(1−T′). |
| Original winner, zero and tie semantics | N03:35: “同窗的合法替换收益最大且为正才选”; “正收益并列先按被替换槽号、再按换入 ID 的 UTF-8 字节序”; “正式弃权的窗（含 L=0）给 0。” N03:39–41 separates both amplitudes' values from the 0.1 m readings and handles zero denominators. |
| Search high sentence | N03:15: “For each of the three checkpoints, the best of 14L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits).” WD:150–164 reproduces the sentences and leaves qualifier placement pending. |
| Search geometry sentence | N03:21: “If only N1b qualifies as high, its √14-larger displacement prevents attributing the contrast to direction count.” |
| Search low sentence | N03:27: “With the same number of tries, 0.1 m translations of one object or of all objects together yield at most one fifth of mean H for each of the three checkpoints (nominal 98.75% upper limits).” |
| Search completeness and strict/non-strict inequalities | N03:11: “两个方法、三颗种子的六条所需带中任一缺失或为 NA，只报数值。” N03:13 fixes l>0.50; N03:25 fixes u≤0.20 after high fails. R1546:35–38 retains thresholds/order; WOMD's choice is explicitly unresolved in WD:148,282 and P:120–138. |
| Retest prerequisite | N03:33: “N2 零幅全账本逐动作逐位一致”; “R(0.01 m)≥R(0.1 m)。等号通过。” Missing R or failure stops interpretation. WD:168–188 preserves priority in the working draft. |
| Retest diagnostic witness and ordering | N03:43 requires a defined S or S′ u<0 after step 1. N03:45: “依次处理 20261006、20261007、20261008；同一颗先 S 后 S′。仅 S′ 触发时只输出第二句。” R1644:15–18 approved this wording/order at 16:44. |
| Exact S diagnostic | N03:47: “For checkpoint {B} at 0.1 m, the nominal 98.75% band for S has an upper limit below zero; this comparison indicates R below T and requires investigation.” |
| Exact S′ diagnostic | N03:49: “For checkpoint {B} at 0.1 m, the nominal 98.75% band for S′ has an upper limit below zero; this comparison indicates R below T′ and requires investigation.” |
| Exact branch 3 | N03:53 requires six l≥0.80; N03:55: “At the nominal 98.75% lower limits, each checkpoint's own winners keep at least 80% of their normalized excess over cross-seed transfer under a 0.1 m perturbation.” |
| Exact branch 4 | N03:59 requires six l≥0.50; N03:61: “At the nominal 98.75% lower limits, each checkpoint's own winners keep at least half of their normalized excess over cross-seed transfer under a 0.1 m perturbation.” |
| Exact branch 5 and fallback | N03:65 requires six l≤0≤u≤0.20; N03:67: “Under a 0.1 m perturbation, each checkpoint's own winners retain no more than other seeds' winners transfer, to within 0.20 on the normalized scale.” N03:71: “其余只报数值。两个幅度都不作“数值偶然”的判断。” |
| Scenario resampling and missing draws | R1222:11 supersedes NREG:112's 2,000-row noise rule. WD:133,286,289 specifies common 20,000 rows, preserved first 2,000, linear percentiles and ratio recomputation with multiplicity; WD:289: “任何一次所需的重抽无定义，该量的带报 NA。” WD:291–292 gives 0.00625/0.99375 for 98.75%. |
| Usability, missing source and point preservation | WD:275–281 requires at least two usable seeds for pooled descriptive readings, all three for noise readings; line 281: “缺一条时 T_B 与 S_B 记 NA，不用剩下的一条代替。” T′/S′ follows the same rule. WD:295: “带缺失只使依赖带的读法与预测不可用，点值照报”. WD:296: “带只含以这几颗 checkpoint 为条件的场景抽样误差，不含重新训练的差异。” |
| General missing-input predicate | WD:282: “若已有的输入足以在逻辑上判定它（"任一颗"型的已有一颗满足；"三颗都"型的已有一颗不满足），照判；否则该谓词无法判定，判读到此为止，只报数值。” P25:45–47 supplies the earlier WOMD usability/witness context. Neutral answer provenance: A25C:20 and A25F:16–19; no answer text is quoted. |
| C-eval and endpoint context | WD:224: “偏差表只在折号不在 K 里的可替换窗口上拟合”; WD:225 defines scenario folds; WD:234: “嵌套为场景五折”. R1546:21–22 fixes W4/W2 priority and W1/W3 secondary roles. WD:290 records marginal 95% endpoints. No endpoint-level decision is asked. |
| Two descriptive readings and forecast events | WD:347–352 gives zero containment, N6−M1's full-direction comparison, M2−C-eval's whole-policy comparison, fixed 95% with 98.75% alongside, and preserved points when bands are missing. WD:365 defines P13 zero-containing and P14 negative-upper-end events at both levels, with no score on disagreement. P:153 supplies the hypothetical positive-95%/zero-containing-98.75% example. |
| Freeze, sealing and single read | WD:124,392–397 requires timestamped freeze, integrated stand-in passage and pre-truth seals; WD:393: “第 9、10 项的全部正幅预测在读真值之前封存并取 SHA。” WD:395 uses one in-memory truth reading per seed and cross-seed key/scalar outputs; WD:397 stops a failed truth run without repairing/rerunning. WREG:52,58 remains binding. |
| Carryover is a checklist, not a freeze order already approved | CARRY:17: “采用同一组英文论文句及场景独立限定”; CARRY:19: “解决行键停止项、确认全部正幅封存，再冻结并打时间戳。” R1658:23 identifies the carryover as not frozen. P:83–100 distinguishes proposed relative order from the all-before-truth requirement. |
| CL308 records and yield | S308:11: “the early producer pin, individual data seals and final prospective code freeze as separate dated records.” REP308:7–18 records YIELD, return code 4, restartable Gate K, completed partitions passing and no positive-amplitude partitions/seed seals in that wave; REP308:151 requires restarting K from the beginning. P:87 explicitly says “不是核对失败”. Later state is unknown. |
| Missing action integrity | C168:211–216 raises Stop for action-length/identity mismatch; WD:140: “任何别的对账失败仍停止。” WD:141: “缺记录或缺动作键不能当作弃权。” AM286:11 distinguishes integrity failure from zero; AM286:45: “Missing input yields unavailable dependent quantities; an unexpected missing/duplicate action on a verified grid stops that affected computation and is reported.” WD:419–421 leaves the new interface/readers/fixtures as implementation work, not demonstrated completion. |

## Round 31: complete question/options map

| Question | Original question source/excerpts | Evidence and coverage |
|---|---|---|
| P3.1 | P:53–64: “只加在搜索句”; “加在第 3–5 支的论文句”; “也加在第 2 支的诊断句” | R1546:35–42; R1644:15–18; CARRY:17; N03:7,55,61,67; WD:164,189. All three scope options retained; extending branch-2 literal text requires an explicit wording amendment. |
| P3.3 | P:80–100: “封存只须先于读真值”; “全部正幅预测封存之后才冻结本补充说明”; “留给 CL308 规格”; gates “在读真值之前通过” or “在本补充说明冻结之前通过” | WREG:52; CARRY:19; WD:393; S308:11; REP308:7–18,151. Both sealing options and all three gate-timing options retained. A25F:19 is provenance for the neutral observation that an all-before-label condition does not specify internal ordering; no answer text is quoted. |
| P4 | P:102–118: “放进括号”; “放在括号之后、句号之前”; “另起一句”; “√14 句不加” / “√14 句也加” | R1546:37; N03:15,21,27; WD:164. Placement and scope are independent choices; all five source-listed alternatives retained. |
| P5 | P:120–138: “照现稿（补充说明 03 的专条）”; “照 v0.10 的一般规则” | N03:11; WD:148,281–282; R1546:35–38; P25:45–47. The known-high/missing-other-band example is predicate logic from P:131, not observed WOMD data. Both treatments retained. |
| P6 | P:140–158: “只给合并量；或每颗种子也给”; “维持第 365 行原文”; “另取的”; “维持现稿；或在第 350 行加一句区分两者” | R1222:12; R1546:30–31; WD:275–295,347–352,365. All three binary choices retained; no forecast-scoring rule changed. The example at P:153 distinguishes reading dependence from scoring dependence. |
| P9 | P:196–211: “停止整个 N2 的交付”; “停止受影响的 T′、S′ 计算并报告，其余量照报”; “相关的 T′_B、S′_B 记 NA 并报缺失个数” | N03:35; WD:140–142,170,281–282,421; C168:211–216; AM286:11,45. All three options retained, including their different consequences for a known negative witness. No actual missing-key event is alleged. |

## Additional original excerpts for compound factual summaries

These excerpts supply the original wording behind compound summaries in the preceding tables. Quoted prose omits surrounding Markdown emphasis/list markers where necessary; internal wording is preserved. Code fragments are evidence, not executable deliverables.

| File:line | Original excerpt and supported detail |
|---|---|
| ST:1 | “用户 2026-11-13 11:18（UTC+08:00）最终确认” — frozen timestamp in round 29. |
| ST:8 | “主终点（ego，Top-1 ADE，+0.1–3.0 s，mm，vehicle-day 等权，零扩展）” — metric and weight. |
| ST:218 | “V = V_token + V_date − V_day，各乘 G/(G − 1)”; “t 分布的 0.99375 分位数，自由度 = min(标识数, 日期数) − 1”; “V ≤ 0 时取三项中最大的一项，并报告发生次数。” The packets use ID for the token/vehicle-identifier component. |
| SPL:29,33,39–40 | Row beginnings: “development_v2_full”, 146, 40; “confirmation”, 243, 243; “confirmation_hash_not_selected”, 631; “confirmation_selected”, 243. The report table labels the units; no row identities were read. |
| WREG:11–13 | “不外推到其他模型或全量 WOMD”; “WOMD 场景等权，nuPlan vehicle-day 等权”; “跨数据集的结果是描述性的复现，不是对"数据集效应"的受控估计”; “结果不外推到被排除者”. |
| C254S:65,67–69 | “每颗种子用自己的模型在 TR 上的 e”; “每层的修正 = 该层 TR 记录的 e 的逐时刻逐分量中位数”; “用到 dev 的全部 2,915 个窗口”. These definitions contain no proposed double fitting/application speed gate. |
| C254R:11–12 | “训练记录所属的录制得不到，TR 只有窗口等权一套，没有录制等权。” “TR 中 v0 < 0.5 m/s（静止层）的记录有 4,585 条”. |
| C254R:1362,1368 | “样本数合计 705,832”; “各 20 个”; “逐项相同”; “训练记录所属的录制。得不到。” Field names are center_objects_id, scenario_id, dataset_name, kalman_difficulty, h5_path. These support the common-training-list and missing-recording-key statements, not an inferred filtering solution. |
| C259:53–57 | “不去均值”; “第一右奇异向量”; “mean_t \|v_k,t\| = 1”; “gate_score(r) 的中位数（mm）”; “内积为 0、或该层没有训练窗口时不出手”; “必须与岭回归用同一个排除集”. These bind N6's axis, scale, zero/empty-bin behavior and exclusions. |
| C259:65,77 | “只在可替换窗口之间配对”; “tiers 为 P3 速度层”; “排序键 J 一律取 1 + \|v0\|，不用任何真值”; “λ 网格到 2.0，不是 S⁺”. |
| C259PY:218,226–233 | “Q.stratum_median”; “q = pri3[K]”; “return MED[Z.resid_key(K, fold[k])][k]”; “E[k] - et(K, k)”. These show medians, fallback and exclusion-aware residual construction. |
| C298S:134–135 | “SE 始终来自 N6 入选行”; “不能要求在真 nuPlan 上跑一次予以印证”; “本项不含 N6-1se。” |
| C298R:268 | “N6-1se 在 B 中按规格不计算，没有 nuPlan 参照。” |
| A05:47–49,51 | “把 H_a、H_b 与协变量 J_a(S0)、J_b(S0)、L_w 各自转成平均秩”; “按 (J_a(S0) + J_b(S0)) ÷ 2 的五分位”; “按格内窗口数加权平均；少于 30 个窗口的格不计”; “0.851 / 0.830 / 0.823”; “G_direct 的出手指示量对 J_w(S0) 的 AUC”. |
| EXP:88–91 | “不分编号、不分城市”; “共去掉 22 个”; “共去掉 23 个”; “同一颗种子（20261007）、100 个 epoch、取最后一个 epoch”. The sample imbalance is not derived from those day counts. |
| EXP:100–105 | “对每个量 Q（J(S0)、H、Hdel；以及第三层产出的策略收益 U）”; “e_X = X 块的天上 [Q(M_X) − Q(M_Y)] 的均值；e_Y = Y 块的天上 [Q(M_Y) − Q(M_X)] 的均值”; “模型整体差 δ = (e_X − e_Y) ÷ 2；阴性对照 c = 其余 14 天上 [Q(M_X) − Q(M_Y)] 的均值”. The original naming of δ is qualified by REV:38. |
| REV:37–41 | “e_X = m + τ_X”; “e_Y = −m + τ_Y”; “e = (τ_X + τ_Y)/2”; “δ = m + (τ_X − τ_Y)/2”; “e 还含 (h_X − h_Y)/2”; “仍残留 (6/26)m”; “(s²_X/16 + s²_Y/10)/4”; “e_ij = a_i − a_j，所以 e_13 = e_12 + e_23”. |
| REP308:7,17–18 | “停止方式是任务自己写的 YIELD 文件”; “rc 4，可续”; “闸 K 已完成的 3 个分区全部通过”; “正幅预测零个分区；没有任何种子的封存清单。” |
| S308:11 | “The formal pre-read freeze additionally binds the timestamped, user-approved frozen addendum”; “Keep the early producer pin, individual data seals and final prospective code freeze as separate dated records.” “A failed opening/read consumes the access and stops the real task.” |
| C168:212–216 | “if len(rs) != len(rt):”; “if ident(x) != ident(y):”; “raise Stop”. The source explicitly stops on length and identity mismatch; its existence does not settle the new WOMD failure scope. |
| WD:224,234 | “偏差表只在折号不在 K 里的可替换窗口上拟合”; “嵌套为场景五折”; “不出手与不可替换的场景记 0”. Markdown emphasis around 可替换 is omitted from the first quotation. |

## Unknowns and interpretation of evidence

Unknown-fact sections are supported by O's unresolved questions; HD:111–125; REV:109–115,147,151–157; P:53–64,80–158,196–211; REP308:7–18,151; and WD:416,419–421. “Unknown here” means not established by the inspected authorized evidence. It does not assert that an artifact, event or approval does not exist elsewhere.

Option consequences such as extra columns, changed support, different weights, or a delayed freeze follow the option definitions. They are not results of an experiment. All numerical data in the packets are documented historical aggregate facts, fixed rule values, algebraic implications, or explicitly labelled hypothetical examples. No held-out result, per-window value, WOMD truth value or current execution state was obtained.

## Version 2 bindings

| Key | Exact path beneath T5 | Verified SHA-256 |
|---|---|---|
| DISP382 | cl382_revise_packets_r29_r31/DISPATCH_CODEX_REVISE_PACKETS_R29_R31_v2.md | be51427d62dc66311048146ed053c1e15d4276b39b158f34941c88f95ffb91a7 |
| PRE379 | cl379_precheck_rounds_29_31/PRECHECK_R29_R31_v1.md | 7f9ffd4fb5b58f7678e93904e3f45fc0f2e06531ff29f2c9481e188751c61be3 |
| C253 | cl253_swap_information_final_and_cg_f1/SPEC_CL253_v1_1.md | 722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154 |

C253's expected hash is already bound by HD:33; it was printed as text only. The 23 existing scientific sources rehashed in this revision were C254S, C254R, HD, C259, C259PY, C298PY, POL, PA4, ST, EXP, REV, WD, S308, WREG, D290, SUP290, AM286, R2139, R2152, R1546, A26C, NREG and P27. The v1 packet, source-audit and notes hashes matched the preceding delivery. The targets for v2 did not exist before creation; missing output targets were not missing source files.

## Version 2 additions: original evidence for all 23 findings

Locations below mean the corresponding PACKET_ROUNDxx_v2.md. The full paths of every scientific source are in the registry. Short quoted fragments are verbatim text with surrounding Markdown emphasis omitted; ellipses are not used to fabricate continuous quotations. Earlier answer prose is paraphrased only, including A26C in item 19.

| Precheck item / v2 location | Verified addition or correction → file:line and original evidence |
|---|---|
| 1 / R29:48, O1 | The table is the all-speed training-ego T10 estimator, not any training calibration. C254S:19: “记录的 center_objects_id 等于该场景的 sdc_id” (identifier code formatting omitted); C254S:20 gives the verified fixed ego identity; C254S:21: “评分用的 30 帧（第 21–50 帧，即未来的前 30 帧）全部有效；第 19、20 两个历史帧有效”. C254S:65: “每颗种子用自己的模型在 TR 上的 e”; C254S:67: “TR 的 v0”, “该层 TR 记录的 e 的逐时刻逐分量中位数（窗口等权”. HD:29: “所有可评分窗口从 S0 预测减去所在层的修正”. C254R:17: “TR = 51,814 条训练 ego 记录；dev = 2,915 个窗口”; C254R:23: “E_T = U(G_T10)，三系统平均（mm）” with “-18.34 [-26.03, -10.66]”; C254R:17,21 identifies nominal 98.75% day bands. This historical all-speed result does not establish proposed double-gated support/effect. |
| 2 / R29:64, O3 | HD:67: “以内层留出单位的对 C-med 增量算样本标准差（分母 m−1），再除以 √m；弃权、强制弃权和不可替换窗的零增量保留。” C298PY:388–398 constructs the selected row's gains and uses “np.std(zu, ddof=1) / math.sqrt(D)”. POL:147–152 gives +∞, ten rates “0.01, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.75, 1.00”, “Hyndman–Fan 第 7 型，窗口等权”, −∞ for 1.00, then zero; “重复的阈值保留各自的网格编号”; “s_w > τ，等于有限阈值时弃权”. C259PY:387 retains isfinite and strict >. HD:65 fixes the selected N6 row and inclusive U≥U*−SE without a new tolerance. |
| 3 / R29:26–28, shared contract for O6/O16/O19 | HD:29: “在训练侧可替换窗口内按自车速度十分位，以窗口等权取有符号原生误差轨迹逐时刻、逐坐标的中位数”; “P10 空层回退至相同训练集的 P3 层”. ST:321 supplies the 0.5 and 5 m/s boundaries. C259:52: “它的中位数修正已排除 K ∪ {fold(h)}”; C259:57: “必须与岭回归用同一个排除集”. C259PY:218–233 shows median/fallback and resid_key construction. POL:92,157 limits standardization to training. C259:14,56 gives α={0.1,10,1e3,1e5,1e7}, κ={0.05,0.1,0.2,0.3,0.5,0.75,1.0}, “先取较小 κ，再取较大 α，再照 P6”. C253:75–78 gives the same α and λ={0.1,0.2,0.3,0.5,0.7,1.0,1.5,2.0}, selection by each arm's own inner-held-out U, “先取较小 λ，再取较大 α，再照 P6（较低出手率，再较小网格点）”. POL:154 specifies 1e-6 mm tolerance; POL:159,164 fixes numerical-threshold transfer without evaluation-fold quantiles. HD:35 still does not certify a final executable. |
| 4 / R29:30, shared P_diff/B2 context | HD:73: “每个可替换窗口一行，按原三级权重抽样”; “输入为 18 个窗口上下文特征加 N/100、L/100，目标为原生 J/100”; N/L are defined there. HD:95: “以出手为二元标签，分别用实际原生 J、P_diff 为连续分数，计算加权 ROC AUC”; “正例与负例的分数并列记半分”. R2139:20–24 confirms hierarchical weighting and both scores; R2139:29 still forbids all development outputs. The difference between predicting difficulty and distinguishing action/abstention follows these different targets. |
| 5 / R29:32, shared reference definitions | HD:87: “N6 − W-N6（系统级、录制内）、S − W-S（系统级、录制内）和 S − A-S”. HD:85: “对全部合法替换在相同校准基线上的收益取等概率精确均值”; “其他窗口的动作增量为零”. Averaging gains differs algebraically from scoring an averaged correction. HD:77: “只去掉后者，非有限的最佳分数不构成可用动作”; C259PY:387 explicitly conjoins isfinite with score>τ. R2139:33–37 is the adopted A-S and five-band scope. |
| 6 / R29:34, conditional support and means | POL:177: “先定出窗口集合，再在每个 recording 内对留下的窗口取平均，在每天内对留下的 recording 取平均，最后对留下的天取平均”; “集合为空时条件均值、份额、分位数、最小值都记 NA；U、动作率与零扩展的分量仍为 0”. POL:175: “任一系统的值为 NA 时，平均记 NA，不丢掉该系统。” POL:176: “先把三个系统的逐日贡献配对取平均，再对平均后的逐日序列做同一重抽；不平均各系统带的端点。” PA4:42 and HD:53 give paired-difference/system-mean implementations; this does not extend band scope. |
| 7 / R29:278, O18 | HD:17 records 27 IDs, 26 training-seen and 14 development-seen; 86 dates, 44 training-seen and 29 development-seen. The complementary sides are 14/13, 26/1 and 29/57. REV:107 says same-city/eligible supports are unverified. HD:103: “先报全部合格录制的结果，再按车日的四个二值指标分别报告”; “解封后做共同观测普查，并给出去掉命中窗的敏感性结果”. EXP:143–145 gives same-city training-date meaning, post-unlock census and observational scope; REV:133 distinguishes marginal/joint supports and 7b. The paired common-window exclusion is a specified sensitivity, not an executed result. |
| 8 / R29:322, O21 | ST:112: “移动距离条件（< 2 m）”; ST:114 limits the exemption to ego. ST:120 identifies CPU sorting differences for tied map polylines. ST:126: “还取决于场景里预测中心的个数（地图处理把所有中心放在一起排序）”. ST:125 binds writer 651d3030; ST:127: “T1 的原生退路使用构建该 H5 的写入器”; ST:128 requires one machine. Preserving centers and the existing eligibility contract is the consequence of the two same-definition construction options, not a new held-out measurement. |
| 9 / R29:36, development-only selection/concentration | HD:129: “N6 六选一、S 三选一、21:52 的层级选择及 15:46 的审计重问裁定”; D290:83: “它是六个对照里事后最好的”. P27:21 independently describes N6 as largest among six and the retained S as largest among three feature versions on the same development days. HD:131: “dev 上 N6 相对 C-med 在 40 天中的 33 天为正”; “把 2,206 个非零窗口中加权贡献最大的 67 窗置零、保持分母，均值从 +5.118 降到 +0.264 mm”. P27:21 contains the same aggregate calculation. Net selection bias remains unknown. The packet explicitly labels every number development-only, not a prediction or band validation. No row-level contributions were opened or recomputed. |
| 10 / R30:68, D1 | POL:109: G_direct targets “D_w(o, i)”, chooses the highest predicted legal-swap score and acts for “s_w > τ”; POL:111: P_del targets “G_del,w(o)” and chooses the maximum among 14 slots. POL:115–116 sets gain zero when g=0 and U to the chosen native-relative gain otherwise. POL:124–128,168 binds fitting to each system's own labels. HD:29–33 defines predictor-specific calibration/residuals and second-round C-med-relative increments. Fixed fitted transfer and refitting are different operations by these definitions; the added paragraph grants neither permission. |
| 11 / R30:42, training contract | EXP:91: “同一份配置逐键相同、同一颗种子（20261007）、100 个 epoch、取最后一个 epoch、同样的 lineage 规则。只有训练清单不同。” ST:76 fixes the final epoch. REV:152 requires “两臂实际样本数、目标种类、步数／末批、原顺序与数据顺序种子”; REV:153 treats duration as unverified. Equal epochs need not produce equal updates after list filtering; equal-update training would change the stated contract. |
| 12 / R30:216, T3 | ST:79: “共同可比较子集加全名单覆盖；Top-1 ADE 优于 CV、minADE@6 优于 K=6；配对 vehicle-day bootstrap 双侧 95% 区间上界 < 0 才通过”. ST:81: “在 development matched 上过最低可用性门”; “未通过的模型不得用来证明"没有 headroom"”. REV:154 separately requires pipeline/numerical checks before interpretation. EXP:91 requires both new models to pass. Equality failure follows the strict <0 rule. |
| 13 / R30:126, D5 | EXP:105: “26 天的配对日级重抽，沿用登记的学生化重抽实现，名义 95%，只作描述。” REV:40 explains the block-weight repair. POL:176: “登记的城市分层日级学生化重抽，B ≡ 1，98.75%”; “带是在固定的 OOF 表上算的，不含重新拟合的不确定性”; “dev 不加双向聚类带。” ST:225 separately restricts the old cluster authorization. The packet retains D5's open choice. |
| 14 / R30:156–158, D7 | EXP:131: “三颗正式种子，以及 M_X、M_Y”; EXP:133 gives X/Y isolation; EXP:134 gives salted within-ID ordering and “盐取 0–19，共 20 个划分，结果取平均”; EXP:135 keeps fitting/selection in training and combines both held-out sides; EXP:136: “U(混合) − U(隔离)”; EXP:138: “不进 θ1–θ4、阳性对照、B*”. POL:126 gives action-row weights and whole-table normalization without per-day renormalization; POL:128 gives budgets 1,000/3,000/10,000; POL:145–154 gives the 12-row HF7 gate grid, strict action threshold, duplicate indices and the 1e-6 mm U / rate / budget / index selection order. POL:157–164 fixes training-only standardization/selection and numerical τ transfer. The proposal's infeasibility and missing compatible inner folds remain explicit. |
| 15 / R31:29, usability | S308:120: “The item-2 usability gate uses the 95% upper endpoint of model-minus-CV strictly below zero.” WREG:78: “按场景重抽 2,000 次的百分位区间”; “三颗种子共用同一批重抽索引”. WD:133: “冻结版第 1–8 项的带，包括第 2 项可用性门所用的那条带”; “每次重抽在有定义的场景上取均值，百分位用忽略缺失值的分位数”; “本稿不改它们”. WD:281,286 supplies the distinct seed-count and new-quantity scopes. No minADE criterion is imported. |
| 16 / R31:96–109,113, P3.3 | S308:9: “Complete P, T, U, K and the separately callable array-kernel part of pseudo-truth, then full R and V”; “Resolve any R investigation”; pin “before generating positive predictions”; first two may proceed without seed three under that qualified package. S308:41 requires full PASS receipts. S308:45–52 defines P (zero input), T (positive input), U (independent stream), K (round trip), R (zero predictions), V (zero ledger), pseudo-truth arithmetic and seals. K: “zero missing, extra, duplicate or transposed rows”. R: “≤ 0.001 m, and zero Top-1 changes”; “Above 0.0001 m, including exactly 0.001 m, stop before the code pin/freeze”; above 0.001 m or Top-1 change fails. V: “Gate V has no tolerance.” S308:11 adds complete three-seed evidence, approved addendum and integrated-reader/scorer/stand-in release. Gate B therefore restates an existing pre-truth requirement; Sealing B and Gate C add order relative to addendum freeze. |
| 17 / R31:111, P3.3 | WD:394: “C-train 的偏差表在读评估真值之前算好并取 SHA”; training-side numbers “在本补充说明冻结之前封存”; “执行方只回报记录数、v0 的分布与文件 SHA，审查方冻结之后才读”. S308:11: “Report only allowed counts, speed distribution and SHA for embargoed training tables until addendum freeze.” This is preserved current-document scope, distinct from positive-prediction ordering. |
| 18 / R31:173, P9 | AM286:11: “a genuine non-abstaining source winner is guaranteed an action key on B′ on the bound common window grid”; “A wrong binding, duplicate or missing action is an integrity failure, never a zero gain.” AM286:43–45 distinguishes authenticated abstention and missing inputs; S308:46,48–50 checks WOMD action identities. WD:140: “某一侧的场景等权事后收益均值 H̄ 为零时，要求该侧的自迁移均值也为零”; “依赖它的比值与带记 NA，其余有定义的量照报”; “原账本 H̄ = 0、扰动账本 H̄′ > 0 时 R(ε) = 0；H̄′ = 0 时 R(ε) 记 NA。” This is an undefined-ratio exception, not missing-key zero substitution or a choice of new join failure scope. |
| 19 / R31:155, P6 | WD:224 fits C-eval outside excluded evaluation folds; WD:258 keeps N6's windows/step for M1 and retains N6 correction at zero predicted norm; WD:259 freezes N6 parameters for M2, substitutes the donor prediction, retains recipient axis/scale and reapplies the gate. WD:275: “先在每个场景上对这些种子取平均，再做场景重抽”. WD:286 shares scenario rows; WD:296 excludes retraining variation. A26C:7,15 is used only as neutral provenance for the fixed-fit/refitting-uncertainty limitation, not as a recommendation or quoted answer. Dependence from shared fits/donor reuse follows the constructions in WD:224,259; changing percentile level cannot change those dependencies. WD:382 binds P13 to “N6 − M1 的带含 0”; WD:383 binds P14 to “M2 − C-eval 的带上端 < 0”. |
| 20 / R29:150, O9 | HD:51: “分别与 0、Δ 比较，严格大于写“超过”，其余有限值写“未超过”。” PA4:44: “严格 U > Δ”; “其余有限值”; “缺失写 NA”. The numerical point boundary is fixed; wording style/band qualification remains open. |
| 21 / R30:11 | R2152:18 excludes the CL290 policy arms/library; WD:268: “CL290 的 T1、T2 与偏移库”. The edit disambiguates those arm names from this packet's threshold questions T1/T2 without changing either scope. |
| 22 / R30:15 | ST:218: “t 分布的 0.99375 分位数，自由度 = min(标识数, 日期数) − 1；都在有效日上算”; “V ≤ 0 时取三项中最大的一项”. The variance fallback cannot supply missing effective clusters or positive degrees of freedom; ST:225 preserves scope. This does not authorize D8 strata. |
| 23 / R31:137, P5 | R1546:36: “门槛与次序不变”; R1546:38: “0.50 恰好不算过高分支，0.20 恰好算过低分支”. NREG:88–91 provides the existing search thresholds. The edit removes the implication that equality boundaries changed and explicitly writes l>0.50 / u≤0.20. |

The new text contains no recommendation, proposer attribution, user preference or quotation from a prior answer. Existing options/consequences remain verbatim except the item-16 correction to the final explanatory sentence of P3.3(d). All packet edits, including the three mechanical source-filename updates, appear in CHANGES_v1_to_v2.md's final full text comparison.
