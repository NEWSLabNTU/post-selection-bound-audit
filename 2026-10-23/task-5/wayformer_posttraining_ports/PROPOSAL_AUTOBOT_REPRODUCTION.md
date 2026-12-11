# AutoBot stored-score reproduction proposal
Tier 1 - An incomplete replay could overstate preservation of historical analyses. Recovery is a bounded replay against archived reference tables.
Action: none

## Finding

The received handoff and its adjacent PASS receipt bind the supplied digest. Its compatibility branch applies. The delivered generator has fixed substitutions from the AutoBot constants to Wayformer constants and has no model-configuration parameter. wf_compat fixes the total slot count at 32. The historical AutoBot common module defines 14 non-target slots and 15 total slots. A local shape-only probe passing 15 identities to the delivered n_valid function returned its Wayformer slot-count ValueError. [C01][C02][C03][C04][N01]

The main consumer imports wfledger Ledger and history readers directly. Its run entry loads the Wayformer ledger/cache and the CL812 score directory through ScoreStore. The historical CL169 storage loader reads a packed NPZ representation with window IDs, offsets, masks and per-action metrics. Changing a single slot constant cannot make the current public entry accept those archived input formats. [C05][C06]

## Proposed minimal alternative for owner review

Use one isolated AutoBot replay harness against the already generated CL152/155/158/160 kernel files. Keep the generated file bytes bound by SOURCE_MANIFEST.json. In the harness process, supply the historical total-slot constant to the kernel globals and compatibility helper, and the historical non-target constant to the CL158/160 derived globals. Supply historical cuts, seed-specific scales and reconciliation targets from their archived inputs. Record these runtime substitutions explicitly alongside the loaded-file digests. This is a proposed bounded validation adapter. [C02][C03][C05][N02]

The proposed input adapter reads the archived AutoBot ledger predictions and history cache, original actions/windows tables, and CL169 per-action stored scores. Verify the stored prediction fingerprints against the ledger before presenting the metrics to the existing port Replay object. Project the original identities and stored scores into the port ScoreStore interface in memory, retaining its input-identity checks where the original artifacts provide the corresponding binding. Record the original AutoBot manifest binding separately from the synthetic CL812-shaped envelope used by the adapter. Preserve the historical sorted window ordinal, action ordering, masks, city mapping, completion membership, units and full precision. [C05][C06][N02]

The migrated computational path to exercise is as follows. [C05][N02]

| Stage | Actual delivered code used by the proposed harness |
|---|---|
| Shared replay | run_ports.Replay and score_store.ScoreStore.legacy_actions, after archive-format adaptation |
| CL152 | cl152_kernel.window_row, build_tables, write_tables and write_csv |
| CL155 | cl155_kernel.window_calc, build and write_outputs |
| CL158 | cl158_kernel.window_calc, read_targets, build and write_outputs |
| CL160 | cl160_kernel.process, build and write_csv |
| Aggregation | The same bound scorer aggregation and statistical inference dependencies loaded by run_ports.dependencies |

For the comparison, align semantic table/row/metric keys using an explicit display-label map where the port changed model-specific wording. Report missing and extra keys separately. Compare window/day/recording support, layer membership, action counts, missing-value states and band status before numerical cells. Report exact equality, absolute differences and the original precision or applicable historical tolerance for each numerical mismatch. Keep the archived reference quantities independent from the replayed quantities used to construct the new tables. [N02]

This exercises the delivered computation kernels, score replay/projection, aggregation and table writing under the historical configuration. Coverage excludes the current public run orchestration, native Wayformer cache/ledger ingestion, CL812 production receipt format, and the numerical consequences of the Wayformer slot count. Report those exclusions beside the comparison. The historical kernels alone would not satisfy the proposed path. [C05][N02]

## Archive route and remaining binding work

The existing seed-2 reference table directories are present locally under the following paths. File enumeration was performed. Their full reference digest manifests and numerical contents are due at replay preparation. [N01]

```text
cl152_seed2_oracle_descriptives/results/out/
cl155_seed2_posthoc_analyses/results/out/
cl158_seed2_posthoc_round2/results/out/
cl160_seed2_uncertainty_vs_headroom/results/out/
```

The historical CL176 execution record names the seed-2 stored-score input at the following server path. Current existence and bytes have not been verified during this compatibility review. The proposed replay would first verify that stored-score input together with its matching historical ledger/cache, scoring tables, city/completion membership, baselines and reference outputs. An unavailable prerequisite would produce a specific missing-input report before replay. [C07][N01][N02]

```text
/home/thsxw/cl131/cl169_posthoc_s3/store/store_s2.npz
```

## Decision requested

Approve the bounded kernel-and-replay harness described above for the AutoBot archive comparison. The next deliverable would contain exact input and implementation bindings, a per-table comparison of support, missingness and values, and the executed migrated call paths. This proposal records a compatibility finding. Reproduction remains pending owner review of the alternative, as required by the handoff. F3 remains independent. Actual left/right seed, checkpoint, ledger and score receipt bindings for CL168/176 remain due at their respective first real reads. [C01][N02]

Read roles closed in this review are the governing handoff and receipt, generator, compatibility constants, primary consumer and replay, historical AutoBot constants and storage reader, and archive path references. Full archive data verification and comparison remain pending. [N01]

```claims
C01 | sha | wayformer_posttraining_ports/HANDOFF_AUTOBOT_STORED_SCORE_REPRODUCTION.md | 695bc97900bde943fd3eb10a1fa7fc39b611a073c13d6d176fd4062878e02c66
C02 | sha | wayformer_posttraining_ports/build_ports.py | 67758a0ceba9edf46f23f0276b3ff19eb08fee61fd05e48d472e60fd92fa9f58
C03 | sha | wayformer_posttraining_ports/wf_compat.py | 73ab6c5b75a6edcf269edf285b313a6177a720d3fa227ac2f2516bc773be6378
C04 | sha | cl131_post_seed2_tools/tools/cl131/common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C05 | sha | wayformer_posttraining_ports/run_ports.py | 6314dc735f629bc010211e0f0bd532e113b23581abc76656aa7b0f28bf62f08e
C06 | sha | cl169_seed3_posthoc_replication/cl169_store.py | cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959
C07 | sha | cl176_cross_seed_additivity/results/run.sh | db151ec747825a60477b08227e486cb9b55183a8461486156109017f2c3f3dc4
N01 | nocode | Observed local compatibility probe, file enumeration and limits of the archive lookup performed in this review.
N02 | nocode | Proposed bounded validation method and requested owner decision, with coverage limits explicitly retained.
```
