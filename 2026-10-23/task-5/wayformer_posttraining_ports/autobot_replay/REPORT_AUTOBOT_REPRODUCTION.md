# AutoBot stored-score reproduction of the Wayformer analysis ports
Tier 1 - an incorrect comparison would overstate computational coverage; recovered by inspecting the preserved inputs, replay and table differences.
Action: none

Release: research-core and the active research check discipline, reviewer tools v6 r3.

## Result

The approved bounded adapter reproduced the numerical contents, support and missing states of all 20 CSV files: 18 analysis tables and two per-window tables. All 148715 finite numeric cells compared by the independent local audit have identical CSV strings. All 7041 reference missing cells retain their original strings. CL152 BANDS.json is also byte-identical. This is computational reproduction under the historical AutoBot configuration, not verification of the native Wayformer input entry. [C01][C02][C03]

Raw text is not identical: 47 cells in three tables differ. Three CL158 note cells retain the Wayformer threshold 31 even though this replay used threshold 14. These notes are incorrect descriptions of this AutoBot replay. The other 44 cells are generalized completion/cohort labels. No output or scientific calculation was adjusted to remove these differences. [C02][N01]

The remote comparator reports 20 matched tables after its predeclared wording normalization, including normalization of 14/31 in notes. That flag is therefore a numerical/support comparison result, not evidence of verbatim or fully correct text reproduction. The independent local audit preserves every raw difference and establishes the stronger numerical equality without that normalization. [C01][C02][C04]

## Input identity and execution

Read-only presence inspection on 241 found the archived score store, historical ledger/cache headers, scoring tables, city/completion membership and reference outputs. No required input was absent. INPUT_BINDINGS.json lists the exact remote paths and hashes; all were checked before kernel computation. The old score store is `/home/thsxw/cl131/cl169_posthoc_s3/store/store_s2.npz`, associated with `formal_s20261007/ledger` and `formal_s20261007/cache_v2`. [C05][C06][N01]

The identity pass covered 2915 windows and 1688922 actions. It verified the score-store ledger-header binding, ledger/cache support, verified ledger shard bytes, action counts, cache-shard bindings and every stored prediction fingerprint against the corresponding trajectory and probabilities. The computation pass additionally verified cache bytes, archived scoring action order/identity and stored top-mode, Top-1 and minimum ADE values against the historical scoring table. Replay consumed the original action order and checked per-mode scalar consistency. [C04][C06][C07]

Execution used the preserved command in EXECUTION_COMMAND.txt and exited with code 0, with results in `/home/thsxw/cl131/wayformer_autobot_replay_20261205_r1/wayformer_posttraining_ports/autobot_replay/output`. All 29 output files were retrieved under `results/` [C10]; RETRIEVED_SHA256.json records their hashes. This was a foreground CPU replay using archived scores, predictions and historical features. No predictor was run and no label file was opened; the adapter also installed a rejecting hook for H5/HDF5 opens. [C04][C08][C09][C10][N01]

## Per-table comparison

Each row below has equal field order, equal row support/order, equal support counts, equal missing states and equal numerical cells. Counts are data rows, excluding the CSV header. The full semantic-key comparison is in results/COMPARISON.json; the independent row-order comparison is in LOCAL_AUDIT.json. [C01][C02]

| Stage / CSV | Rows | Support | Missing | Numbers | Raw text differences |
|---|---:|---|---|---|---:|
| CL152 / T1_B1 | 7 | equal | equal | exact | 0 |
| CL152 / T2_B2 | 38 | equal | equal | exact | 0 |
| CL152 / T3_B4 | 22 | equal | equal | exact | 0 |
| CL152 / T4_B5 | 45 | equal | equal | exact | 20 |
| CL152 / T5_B9 | 6 | equal | equal | exact | 0 |
| CL152 / window_quantities | 2915 | equal | equal | exact | 0 |
| CL155 / T1_A1_good_action_width | 51 | equal | equal | exact | 0 |
| CL155 / T2_A2_candidate_count | 73 | equal | equal | exact | 0 |
| CL155 / T3_A3_optimal_action | 26 | equal | equal | exact | 0 |
| CL155 / T4_A4_cross_metric | 35 | equal | equal | exact | 0 |
| CL155 / T5_A5_concentration | 28 | equal | equal | exact | 0 |
| CL155 / T6_extreme_cases | 60 | equal | equal | exact | 0 |
| CL158 / T1_A_swap_vs_deletion | 39 | equal | equal | exact | 25 |
| CL158 / T2_B_worst_swap | 67 | equal | equal | exact | 2 |
| CL158 / T3_C_constrained_headroom | 99 | equal | equal | exact | 0 |
| CL160 / T1_spearman | 58 | equal | equal | exact | 0 |
| CL160 / T2_capture | 183 | equal | equal | exact | 0 |
| CL160 / T3_strata_spearman | 69 | equal | equal | exact | 0 |
| CL160 / T4_conditional_means | 124 | equal | equal | exact | 0 |
| CL160 / window_uncertainty | 2915 | equal | equal | exact | 0 |

Specific differences, using one-based data-row numbers: [C02]

- CL152 T4_B5, rows 36-45: `item` drops the literal `783` from completion-window labels; `stratum` changes `in 783` to `filled history coverage` and `not in 783` to `original history coverage`. The underlying membership is unchanged.
- CL158 T1_A_swap_vs_deletion, rows 6-17: `caliber` changes `support (2,455)` to `support` [C02].
- CL158 T1_A_swap_vs_deletion, rows 28-39: `caliber` changes `all windows (2,915)` to `all windows` [C02]. The explicit support columns remain identical [C02].
- CL158 T1_A_swap_vs_deletion, row 23, `note`: historical `H_w = 0 on N_w <= 14`; replay `H_w = 0 on N_w <= 31`.
- CL158 T2_B_worst_swap, rows 5-6, `note`: historical `0 when W_w = 0 or N_w <= 14`; replay `0 when W_w = 0 or N_w <= 31`.

The stage reconciliation checks all return true. Their residuals against independent historical targets and rounded dispatch constants are retained in results/SUMMARY.json. Those within-stage reconciliation residuals are distinct from the table-to-table comparison, where no numerical cell differs. [C07][C02]

## Actual adapter substitutions

The following substitutions occur at runtime in replay_archive.py. HISTORICAL_CONSTANTS.json records every extracted historical value [C11]; results/SUBSTITUTIONS.json records the values and loaded kernel hashes actually used. The extraction preceded execution. Existing port files and their dependency manifest remain unchanged, and the post-run digest check found no dependency mismatch. [C04][C11][C12][C03]

| Runtime location | Historical replacement |
|---|---|
| wf_compat.A and each imported kernel.A | 15 total slots |
| CL158/CL160 K_SLOTS | 14 non-target slots |
| CL152 LW_LAYERS | L=0; 1-26; 27-52; at least 53 |
| CL152 CL151 | Historical H_top1, S0_top1, S0_min and n_H_pos targets |
| CL155 RECON | Historical H, probability-weighted and minimum-ADE targets |
| CL155/158/160 M_REF | Original AutoBot scale, with its full binary-float value in the constants record |
| CL160 build dispatched argument | Original CL155 shares for top 5, 10 and 25 percent |
| Historical input adapter | Original ledger/cache readers, original city/completion membership, original action sequence and stored metric rows |
| CL158 read_targets | Archived CL152 BANDS/T2 and CL155 T4, independently of newly generated outputs |

Tolerances, calculation rules, action ranking/tie rules and aggregation functions were not changed. Historical constants were extracted from the archived source literals, not fitted to the reproduced tables. The label-normalization map is confined to the remote comparator; raw output strings remain preserved. [C04][C11][N01]

## Executed and excluded paths

| Component | Actual executed migrated call path |
|---|---|
| Dependency loading | run_ports.dependencies with the delivered dependency manifest |
| Stored-score projection | score_store.ScoreStore.legacy_actions, using an archive-adapted actions mapping |
| Score replay | run_ports.Replay.begin / multimodal_metrics / finish for CL152, CL155 and CL158 |
| CL152 | cl152_kernel.window_row / build_tables / write_tables / write_csv / reconcile |
| CL155 | cl155_kernel.window_calc / build / write_outputs |
| CL158 | cl158_kernel.window_calc / read_targets / build / write_outputs |
| CL160 | cl160_kernel.process / build / write_csv, including uncertainty and rank/capture calculations |
| Aggregation | The delivered scorer.aggregate and statistical-inference dependency loaded by run_ports.dependencies |

These calls are in the executed adapter; actual loaded kernel hashes are in results/SUBSTITUTIONS.json. The historical readers supply arrays, metadata and cached features; the historical analysis scripts themselves were not run as replacements for the migrated kernels. [C04][C12]

Coverage excludes the public Wayformer CLI orchestration, native Wayformer ledger/history readers and feature construction, ScoreStore constructor/CL812 production receipt ingestion, native Wayformer slot-count consequences, CL169 export publication, and model scoring. CL160 was invoked per window before its full-cohort build; whole-cohort public-entry resource behavior was not measured. This archived positive case does not constitute a new mutation-test campaign. [C04][C13][N01]

Wayformer native input identity remains due at its first real use. CL168/176 left/right real seed, checkpoint, ledger and score receipt binding remains due at each respective first real read. This reproduction imposes no F3 dependency. No complete paired rehearsal was rerun. [C14][N01]

## Evidence and reading record

Premise files closed: governing handoff and approved proposal; input bindings and archive identity record; delivered dependencies/kernels/Replay/projection; literal historical constants and historical CSV outputs; execution command/log; server comparison and independent local audit. Tooling: preparation, transfer/retrieval and comparison scripts, active research skills and reviewer tools. No label files were read. Native Wayformer production inputs and CL168/176 real identities remain deliberately unread for this task. [C04][C05][C06][C08][C09][C11][C13][C14][N01]

The acceptance plan digest was recorded before the first replay. The initial sandbox SSH connection failed before remote work; the authorized escalated connection succeeded. There was one remote computational attempt, which completed. A local supplemental JSON read initially used the Windows default encoding and was repeated with UTF-8; this did not rerun or modify the computation. [C08][C13][N01]

```claims
C01 | sha | wayformer_posttraining_ports/autobot_replay/results/COMPARISON.json | 3c33a3d017f7dffcbea0fd31264e2ef1266578f6d08f5cb624f0484c538e950f
C02 | sha | wayformer_posttraining_ports/autobot_replay/LOCAL_AUDIT.json | db672ee9d382f173e8b8c8ee517bf18de6cbad261e64c82aec597f6fb7ddd6c2
C03 | sha | wayformer_posttraining_ports/autobot_replay/EXTRA_AUDIT.json | 374b6a4f2810874362a82e3b4adecb6552ed360fe18ff936ea2b372a2d69f66f
C04 | sha | wayformer_posttraining_ports/autobot_replay/replay_archive.py | 8c48b9a885cd468a29bfea94f41a04483d45e854c98ff47178f3a3abdc09fb28
C05 | sha | wayformer_posttraining_ports/autobot_replay/INPUT_BINDINGS.json | 9fb13fbd2f62a3eabdd3065b5a7e4e44b8787c8bbd614f8c1dab94b7d780a624
C06 | sha | wayformer_posttraining_ports/autobot_replay/results/IDENTITY.json | d0edffbd23df2c37966f71241d144fe95f98faf967defc1e1c55d5a0230098cf
C07 | sha | wayformer_posttraining_ports/autobot_replay/results/SUMMARY.json | 61a62c1f615006d1a433cf5fcc2ebb67711f982e638fbc03c0929708f7e29eee
C08 | sha | wayformer_posttraining_ports/autobot_replay/EXECUTION_LOG.txt | b6dc10eb919fc1133cd77ba10df71075365ef960208b98795554fdaf256cab3b
C09 | sha | wayformer_posttraining_ports/autobot_replay/EXECUTION_COMMAND.txt | d622fb5d79d73fef5a7f4d4e657bb635a47d17bec9f648bb24f1a4cb9cfd0b3b
C10 | sha | wayformer_posttraining_ports/autobot_replay/RETRIEVED_SHA256.json | d3c9d77f0b6c89b5166e724f32353f8d759508d29a401ad152c561605e58c6c4
C11 | sha | wayformer_posttraining_ports/autobot_replay/HISTORICAL_CONSTANTS.json | 1791a1133bf5c1226699515e68103ffd1a74fdd30b5f26d394e7bd7b71d3e636
C12 | sha | wayformer_posttraining_ports/autobot_replay/results/SUBSTITUTIONS.json | ecd4154e1962894754d4791ff325e8c1b342730857574d8ba85bbe810407ffc9
C13 | sha | wayformer_posttraining_ports/autobot_replay/ACCEPTANCE_PLAN.json | 88105a64b6fb9a96d7f73e525a1e3fe3bbf6874f31e0fec875fa58a4e35a50ec
C14 | sha | wayformer_posttraining_ports/HANDOFF_AUTOBOT_STORED_SCORE_REPRODUCTION.md | 695bc97900bde943fd3eb10a1fa7fc39b611a073c13d6d176fd4062878e02c66
N01 | nocode | Executor attestation of authorized scope, observed chronology, unchanged implementation, raw difference disposition and unexercised paths.
```
