# Research execution delivery index — 2026-10-23

Root: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23`

Status: **CURRENT / PARTIAL RESULTS CLEARLY MARKED**. This index is based only on files verified to exist locally. It does not modify frozen material or claim that ongoing GPU collection or the same-anchor comparison has completed.

## 1. Anchor-81 engineering trial

Directory: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\server_audits\anchor_81_trial`

Verified state: the bounded trial published 30/30 items with zero failures. These are 15 overlap plus 15 stress trial items. The subsequent fixed 15-overlap comparison completed and **did not pass equivalence**.

Under the approved multi-target AutoBot configuration (`only_train_on_ego=false`), comparison was blocked before numerical comparison because the real anchor payloads lack both `tracks_to_predict` and `object_summary`; real UniTraj preprocessing raised `KeyError: object_summary`. The external summary mapping does not inject these fields, and nothing was synthesized. Formal multi-target compatibility therefore remains unpassed.

In the separately declared ego-only diagnostic, history trajectories and masks were equal in 15/15 cases. The original aggregate result reported `center_gt_trajs` equality in 0/15, but the retained attribution supplement localizes every difference to exactly two velocity components at future index 59, the final future step; all future positions and all preceding velocity steps agree within `atol=1e-5`. This is consistent with the converter's terminal forward-difference/copy rule when the new scene ends at `anchor+6s` but the old scene continues. It must be handled explicitly in any formal cache contract, not silently tuned here.

Map polylines are equal in only 1/15 cases; 14/15 tensors differ and one mask differs. Different iteration-0 centers can change candidate crop membership and Top-K ordering, while processed tensors lack source polyline IDs. The result establishes that actual map input tensors are generally not identical, but does not justify calling every difference a change in underlying road geometry. Raw agent sets differed in every case, but that fact alone does not prove the final selected/padded input differs—the diagnostic 15-agent history tensor was identical in all 15.

Trial-category coverage: 15/30 are missing-goal stress selections; 18/30 carry the DB first/last diagnostic label (`edge_scene`). Empty-route and route-`None` candidates were absent (0) and remain untested.

Key files:

- `ANCHOR_81_TRIAL_COMPLETION_REPORT_2026-10-23.md` — execution summary.
- `ANCHOR_81_TRIAL_FULL_RESULT.json` — 30-item result (`published=30`, `failed=0`).
- `ANCHOR_81_TIME_AUDIT.json` — sequence/time audit.
- `ANCHOR_81_TRIAL_MANIFEST_V0_1.json` — frozen engineering trial identities.
- `ANCHOR_81_TRIAL_SMOKE_V1_FAILURE.json` through `V4_FAILURE.json`, and `V5_RESULT.json` — retained failure/fix history.
- `ANCHOR_81_AND_H5_EXECUTION_ADDENDUM_2026-10-23.md` — combined execution addendum.
- `SHA256SUMS.txt` — directory evidence checksum list.
- `overlap_comparison_v0_1/UNITRAJ_OVERLAP_COMPARISON_REPORT_2026-10-23.md` — authoritative non-equivalence result and interpretation limits.
- `overlap_comparison_v0_1/UNITRAJ_OVERLAP_COMPARISON_EGO_ONLY.json` — 15-case diagnostic details.
- `overlap_comparison_v0_1/UNITRAJ_OVERLAP_ATTRIBUTION_SUPPLEMENT_2026-10-23.md` — refined terminal-velocity and map attribution; preserves rather than replaces the original report.
- `overlap_comparison_v0_1/UNITRAJ_OVERLAP_DIAGNOSTIC_V2.json` and `SHA256SUMS_V2.txt` — difference-index evidence and updated checksums.
- `overlap_comparison_v0_1/OVERLAP_OLD_FRAME_INDEX.json`, comparison scripts, and `SHA256SUMS.txt` — fixed old-frame identities and reproducibility evidence.

Acceptance-revision audit: the deployed bounded writer calls `ScenarioDescription.update_summaries(value)` before materialization, but the original anchor trial harness omitted that call. Applying the same call to old/new payload copies made real UniTraj multi-target preprocessing succeed in 15/15 cases. The earlier `object_summary` blocker was therefore a trial-tool contract omission, not a formal-writer defect. Old scenes selected 165 targets, new 81-frame scenes 125, with 89 shared identities; this is a real full-window `trajectory_filter` population difference and is not expected to reproduce the old target set.

Status: the finite tool-contract omission is repaired, but the overall formal method is **not accepted yet**. Converter source confirms velocity at frame `t` uses position at `t+1`; an 82nd derivative-guard frame could repair terminal velocity, but `update_summaries` over all 82 frames could also change eligibility. Summaries must be defined against the registered 81-frame window and target-ID invariance tested. Per-target map crop containment, semantic identity/topology, and processed-tensor coverage also remain to be defined and verified. This is not permission to regenerate the formal dataset or change the registered population.

Additional evidence files: `acceptance_revision_audit/ANCHOR_ACCEPTANCE_REVISION_AUDIT_2026-10-23.md`, `UNITRAJ_OVERLAP_SUMMARY_CONTRACT_TEST.json`, `compare_overlap_unitraj.py`, and `SHA256SUMS.txt`.

Backward-velocity adapter evidence: `backward_velocity_adapter_v0_1` contains the adapter source, bounded runner, unit tests, 30-scenario result, report, and deviation draft. The actual-`dt` 81-frame backward-difference adapter passed the finite conversion regression for 30/30 fixed trial scenes (15 overlap plus 15 stress), with 3/3 unit tests passing. This is **not** proof that real model history tensors are free of future perturbation or that per-target map containment passes; the two corresponding scripts are only prepared and were not run on the server. The 82-frame proposal is withdrawn. The 81-frame actual-`dt` backward-difference direction has user support, but the formal population and configuration remain unfrozen.

Key files: `backward_velocity_adapter_v0_1/ANCHOR_BACKWARD_VELOCITY_ADAPTER_REPORT_2026-10-23.md`, `anchor_backward_velocity_adapter.py`, `run_anchor_81_backward_trial.py`, `test_anchor_backward_velocity_adapter.py`, `anchor_backward_trial_result.json`, and `ANCHOR_BACKWARD_VELOCITY_DEVIATION_DRAFT_V0_1.md`.

## 2. Native UniTraj HDF5 CPU baseline

Directory: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\native_h5_baseline`

Verified state from local execution evidence:

- 96 source scenarios processed into 1,334 native target samples.
- Fixed timed-read manifest contains 1,024 samples.
- Three native HDF5 files; cache tree logical size 914,648,715 bytes and allocated size 914,673,664 bytes (about 914.65 MB decimal).
- Advisory-cold runs: 136.71, 129.43, and 142.51 samples/s.
- Repeat runs: 496.62, 503.78, and 496.95 samples/s.

This is a CPU-only, small-scale, concentrated-file native-layout baseline. `POSIX_FADV_DONTNEED` is advisory, so “cold” is not proven. These rates are not a GPU benchmark and must not be converted directly into a model-training duration.

Key files:

- `ANCHOR_81_AND_H5_EXECUTION_ADDENDUM_2026-10-23.md` — combined supplemental report.
- `execution_results/reports/writer_complete.json` — writer counts, HDF5 layout and sizes.
- `execution_results/reports/benchmark_complete.json` — three read pairs.
- `execution_results/reports/reads/pair_01_cold_request.json`
- `execution_results/reports/reads/pair_01_repeat.json`
- `execution_results/reports/reads/pair_02_cold_request.json`
- `execution_results/reports/reads/pair_02_repeat.json`
- `execution_results/reports/reads/pair_03_cold_request.json`
- `execution_results/reports/reads/pair_03_repeat.json`
- `execution_results/manifests/fixed_read_manifest.json`
- `execution_results/manifests/resolved_source_manifest.json`
- `native_h5_baseline.py` and `native_h5_baseline_executed_namespace_loader.py` — reviewed harness and executed namespace-loader variant.
- `autobot_native_config.json`, `engineering_input_manifest.json`, `EXECUTION_PLAN.md`.
- `SHA256SUMS_EXECUTION.txt` — execution evidence checksums.

## 3. Future16 donor reuse audit

Directory: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\donor_audit`

Verified state: **HOLD**. The local call path supports that labels are not directly passed into the donor observation, but the complete donor training/validation/tuning/checkpoint-selection identities are unavailable. Confirmation overlap therefore cannot be excluded.

Files:

- `FUTURE16_DONOR_REUSE_AUDIT_2026-10-23.md`
- `FUTURE16_DONOR_REUSE_AUDIT_SHA256SUMS_2026-10-23.txt`

## 4. Bounded local archive and revision history

Directory: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\archive_snapshot_2026-10-23`

Primary navigation and controls:

- `ARCHIVE_INDEX_V2.md` — latest archive index, including authoritative log links.
- `ARCHIVE_SUPPLEMENT_MANIFEST.json` — rev3/rev4/rev4_final2 revision-history manifest.
- `ARCHIVE_SUPPLEMENT_SHA256.txt` — 138 revision-history file checksums.
- `ARCHIVE_SUPPLEMENT_CONTROL_SHA256.txt` — hashes for V2 index/manifest/list.
- `ARCHIVE_INDEX.md`, `ARCHIVE_MANIFEST.json`, `ARCHIVED_FILES_SHA256.txt`, `ARCHIVE_CONTROL_SHA256.txt` — preserved first snapshot controls.
- `SUPPLEMENT_REVISION_HISTORY_2026-10-23` — version-specific source/report/test history; temporary test trees, pycache, model data and caches are excluded.

## 5. Training-budget and clean-donor candidate design

Directory: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\policy_design`

- `TRAINING_BUDGET_AND_CLEAN_DONOR_CANDIDATE_2026-10-23.md`
- `TRAINING_BUDGET_AND_CLEAN_DONOR_CANDIDATE_2026-10-23.sha256`
- `INTERNAL_MILESTONES_2026-10-23.md` — conditional Taipei-date early-warning milestones, not schedule promises or execution authorization.
- `INTERNAL_MILESTONES_2026-10-23.sha256`
- `INTERNAL_MILESTONES_V2_2026-10-23.md` and its `.sha256` �� interpretation correction: predictor selection uses train-internal grouped validation; deterministic CV is the default motion16 candidate; learned donor is optional rather than a default blocker. The previous milestone file remains preserved as history.
- `TRAINING_BUDGET_AND_DETERMINISTIC_MOTION16_CANDIDATE_V2_2026-10-23.md` — V2 candidate: independent fully scheduled traversal-budget runs, train-internal selection, and deterministic CV motion16 before any learned donor.
- `TRAINING_BUDGET_AND_DETERMINISTIC_MOTION16_CANDIDATE_V2_2026-10-23.sha256`
- `POLICY_INFORMATION_AND_LOW_MOTION_STRATUM_ADDENDUM_2026-10-23.md` and its `.sha256` — candidate-only clarification: the strict `<2 m` 81-frame ego-motion stratum is reporting-only and cannot enter policy decisions or alter the registered population; learned and deterministic donors add no decision-time scene observation, while learned weights still carry training-source information. The legacy donor HOLD remains.
- `POLICY_INPUT_DATA_COST_MATRIX_CANDIDATE_2026-10-23.md` and its `.sha256` — candidate matrix separating each strategy's decision-time inputs, extra component training/pretraining data, and incremental inference/evaluation cost. It distinguishes executable random swap from offline exact expectation, deterministic CV from learned donor, and deployable history policies from the retrospective oracle.
- `POLICY_INPUT_DATA_COST_MATRIX_CANDIDATE_V0_2_2026-10-23.md` and its `.sha256` — V0.2 adds dev-label grouped-OOF threshold selection for `H_cv`, preserves score-unit-specific grids, and records that v1.2 leaves `P_del` descriptive but operationally undefined.
- `MINIMAL_CONFIRMATORY_AMENDMENT_CANDIDATE_2026-10-23.md` and its `.sha256` — non-frozen candidate mapping the old four signed-response effects to proposed primary oracle-realization and gate-matched-random quantities, while preserving the original `B*`, oracle audits, and unresolved multiplicity decisions.
- `P_DEL_HISTORICAL_DEFINITION_AUDIT_2026-10-23.md` and its `.sha256` — bounded local evidence audit showing that old Q2 operationalized `P_del` as a learned K-to-K−1 deletion policy with 62D same-information features and a separate deletion oracle, while v1.2 retained it only descriptively and did not validate it on the new model chain.
- `CLAIM_AND_NOVELTY_DIFFERENCE_ONEPAGE_2026-10-23.md` and its `.sha256` — one-page, non-frozen claim boundary and novelty comparison against Selective Social-Interaction and Super Agents v2, with explicit limits on publishability, causal interpretation, training sufficiency, and learned-donor scope.

Status: **candidate, not frozen and not executed**. It proposes exposure/traversal-based finite learning curves, train-only donor fitting and train-OOF descriptors while retaining the old donor HOLD. It does not authorize GPU use, training, new hyperparameters or a protocol change.

## 6. GPU occupancy evidence (ongoing collection)

Directory: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\server_audits\gpu_occupancy`

Verified current snapshot:

- Eight samples are present.
- Latest included server time is `2026-10-23T04:16:02Z` (slot 7).
- The collector status is `running`; the planned 72-hour collection has not completed.
- The latest sample was not an idle candidate under the predefined rule.

Files: `GPU_SNAPSHOT_REPORT_2026-10-23.md`, `launch_receipt.json`, `metadata.json`, `samples.jsonl`, `status.json`, and `SHA256SUMS.txt`.

This is interim evidence only and must not be described as the final three-day GPU availability statistic.

## 7. Ongoing or unresolved evidence

- **Anchor acceptance:** the missing-summary tool omission is fixed and 15/15 multi-target preprocessing succeeds after the real writer call. Formal acceptance still awaits the 81-frame population/summary rule, derivative-guard decision, and per-target map validation.
- **Backward-velocity acceptance:** 30/30 finite conversion regression passed, but real-model history-tensor perturbation and per-target map-containment checks have not run. The 82-frame proposal is withdrawn; 81-frame actual-`dt` backward difference is directionally approved but not formally frozen.
- **Future16 donor:** HOLD until complete donor training identities and split isolation are established.
- **GPU collection:** eight samples are archived, but the planned 72-hour statistic remains ongoing.

## 8. Authoritative logs (links only)

- Research log: https://docs.google.com/document/d/13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk/edit — latest verified additions include §39 stop/coverage and §38 second-round mode results.
- Data log: https://docs.google.com/document/d/1jdg-eRN-tp7-cEwqMXCtAbfDXeORJulXuwrO9g5VHjA/edit — latest verified additions include 2026-10-23 stop acceptance and V3/V4 records.

The corresponding `DELIVERY_INDEX_2026-10-23_SHA256.txt` hashes this index and each key file listed above. Existing per-directory checksum manifests remain the authoritative exhaustive lists for their directories.

## 9. Old-ledger oracle pairability audit

Directory: `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\old_ledger_reanalysis`

Files: `HISTORICAL_ORACLE_AND_OLD_LEDGER_EVIDENCE_MEMO_2026-10-23.md`, `OLD_LEDGER_PAIRABILITY_AUDIT.json`, `audit_old_ledger_pairability.py`, `MINIMAL_LEDGER_RETRIEVAL_CHECKLIST_2026-10-23.md`, and `SHA256SUMS.txt`.

Status: **old dev80 exploration; the paired action-loss dependency has now been recovered and audited**. The original pairability memo is retained as pre-recovery history. The exact follow-up uses all 474 SF and 459 WF windows, with complete swap-action arrays and K deletion forwards per window. See `BRIDGE_AND_NUMERIC_PROVENANCE_NOTE_2026-10-23.md`, `BRIDGE_AND_PUBLISHED_ACTION_AUDIT.json`, and `EXACT_SAME_OUTGOING_UNIFORM_REPORT_2026-10-23.md`. These remain oracle/hindsight results for the old dev80 models, not deployable-policy or new-model evidence.

## 10. Preferred claim and novelty difference V2

File: `policy_design\CLAIM_AND_NOVELTY_DIFFERENCE_ONEPAGE_V2_2026-10-23.md` with adjacent `.sha256` sidecar.

Status: **candidate, not approved or frozen**. V2 narrows the preferred question to whether outside-agent retrieval adds implementable value beyond deleting the same outgoing agent under fixed `K`. It requires joint reporting of total utility `U`, same-outgoing insertion increment `F`, and `F` relative to uniform legal incoming agents; it does not claim neighbor selection, oracle-policy gaps, or fixed-`K` retrieval are unprecedented. The old paired ledger has since been recovered and evaluated; V2 is preserved unchanged as the pre-result claim document.

## 2026-10-23 legacy 48329 ledger recovery and exact old-ledger check

- Small-ledger backup: `legacy_48329_backup/2026-10-23T054838Z/h_run_v1/`. Remote manifest SHA256 `d294eafc88011b96b0c1170b342a33d1ffd0c38a9ff2a0b2916299c536d3ec43`; 227 files were materialized. A later ordinary readback, after the transient local handles released naturally, verified all 225 manifest payload entries with zero mismatches. The remaining two files are manifest/control files, not missing payloads. See `old_ledger_reanalysis/LEGACY_48329_BACKUP_STATUS_2026-10-23.md`.
- Large-ledger inventory: remote `data_size_learning_curve_v1` is 919,861,338 bytes / 30,431 files / 0 symlinks. A full transfer was stopped after measured transfer throughput implied roughly two hours; partial staging is not listed as a deliverable or verified backup. No remote write occurred. The complete swap cache needed for the present analysis was independently local and verified, so no indiscriminate download was resumed.
- Exact old dev80 reanalysis: `old_ledger_reanalysis/EXACT_SAME_OUTGOING_UNIFORM_REPORT_2026-10-23.md`, machine-readable summary/CSV, implementation, plus `BRIDGE_AND_NUMERIC_PROVENANCE_NOTE_2026-10-23.md`, `BRIDGE_AND_PUBLISHED_ACTION_AUDIT.json`, and `audit_bridge_and_published_actions.py`.
- Coverage: the 1,866 cache files are 933 windows × (`complete.json`, `gains.npz`), not swap-plus-delete file pairs: SF 474 windows / 59 recordings / 171,288 legal swaps and WF 459 / 58 / 171,475. Separate `h_run_v1/formal/records_{SF,WF}.csv` ledgers contain K deletion forwards per window. All 1,866 cache files passed size+SHA verification.
- Bridge: checkpoint hashes, source arrays, float32/eval configuration, target/window identities, agent tokens, and slot-order reconstruction agree across runs. Old Q2 formal actions recover cached values exactly; the historical fresh-forward bridge remains 6,531/6,531 within tolerance (maximum `7.68899917602539e-06 m`). WF `0.143340` versus `0.143209` is active-only (457) versus full-population (459, including two oracle no-ops), not numeric drift.
- Full-population recording-equal decomposition: SF `H=.112930816`, `G_del=.078341444`, `F=.034589372`, with `G_del/H=.693712`, `F/H=.306288`; WF `H=.143209049`, `G_del=.087599084`, `F=.055609965`, with `G_del/H=.611687`, `F/H=.388313`. The same-outgoing uniform-incoming expectation is exact over every legal incoming action for each active oracle outgoing, not Monte Carlo; it is undefined for the two WF no-op windows.
- Interpretation: old-model, old-mini, oracle/hindsight only—not a new-model probability or deployable-policy result. Oracle H has no training-seed averaging; registered learned Q2 policies used three seeds.

## Q2 historical OOF policy decomposition and backup-stream assessment

- Authoritative V2 report: `old_ledger_reanalysis/Q2_PSWAP_DECOMPOSITION_REPORT_V2_2026-10-23.md`; machine output `Q2_PSWAP_SAME_OUTGOING_REANALYSIS.json`, per-window CSV, and exact scripts are adjacent.
- Every active historical `P_swap` selected outgoing has all legal incoming losses. Abstentions remain zero in the denominator; three seeds are averaged within window before recording-equal aggregation.
- SF: `U=-.000366`, selected-delete `Gdel=-.000839`, gate-matched uniform-delete `-.000372`, selected-incoming `F=.000473`, exact uniform-incoming `F=-.003142`, excess `=.003615`, action rate `.988956`; independent `P_del=.002424` under its own gate.
- WF: `U=.012841`, selected-delete `Gdel=.021169`, gate-matched uniform-delete `.007187`, selected-incoming `F=-.008327`, exact uniform-incoming `F=-.013601`, excess `=.005274`, action rate `.986397`; independent `P_del=.012024` under its own gate.
- The adjacent `ORACLE_INCOMING_SEARCH_CURVE.json` is descriptive only. It quantifies expected maximum signed insertion F versus subset size after the full oracle already chose `o*`; it cannot separate noise from real structure or substitute for the planned scene-independent donor placebo.
- Wording correction: the oracle ledger supports only that about 30.6%/38.8% of the recorded selected-action oracle gain comes from the insertion step. It does not contradict the earlier random/mean-insertion result near zero and does not establish deployable insertion value.
- Large-directory backup remains incomplete. `LARGE_LEDGER_STREAM_BACKUP_STATUS_2026-10-23.md` records a completed 1 MiB tar-stream probe at `.102 MiB/s`; a full 919,861,338-byte single stream would take roughly 2.39 hours before verification and is not safely resumable. No full stream was started and no remote file was changed.
## Q2 recording-bootstrap component intervals

- Report: `old_ledger_reanalysis/Q2_PSWAP_COMPONENT_INTERVALS_NOTE_2026-10-23.md`; machine JSON and implementation are adjacent.
- The original frozen 10,000 recording-bootstrap index rows were reused (`SeedSequence` entropy 20261015 with stored model/scope spawn keys). Recomputed P_swap U intervals reproduce the original endpoints within `1.62e-7 m` for SF and `3.09e-8 m` for WF.
- WF descriptive 95% intervals in mm: U `[-9.02,39.00]`; selected deletion `[6.87,39.09]`; selected insertion `[-25.96,9.88]`; insertion excess over same-outgoing uniform `[-4.76,16.03]`; selected deletion minus gate-matched uniform deletion `[5.58,23.35]`; matched delete-only minus P_swap `[-9.88,25.96]`; selected deletion minus independently gated P_del `[1.33,18.05]`.
- SF component and paired-difference intervals all include zero; together with seed-direction instability this exploration is recorded as no signal, not as proof of zero effect.
- Recording-equal P_swap action rates are SF `.988956`, WF `.986397`. Raw active seed-window counts are SF `1414/1422=.994374`, WF `1355/1377=.984023`; the distinction is due to equal recording rather than equal window weighting.
- The same-scorer delete-only option is a post-hoc old-data candidate. A gate-matched diagnostic and a deployable independently calibrated policy are distinct. It retains swap-scoring cost and is not automatically cheaper than P_del.

## Resumable legacy large-directory backup (background, non-critical path)

- Control: `legacy_48329_backup/2026-10-23T054838Z/data_size_backup_control/`.
- Managed terminal session `62907`, runner PID `38580`. Manifest: 30,431 files. Initial verification reused 163 complete files; transfer started with 30,268 files / 901,397,444 bytes remaining.
- One low-load SFTP transfer uses per-file `.part` paths. Verified finals are skipped on restart; each part is SHA256-checked against the streamed read-only remote manifest before atomic publish. It requires this Windows host, VPN/network and the legacy instance to remain available. No remote source file is modified.