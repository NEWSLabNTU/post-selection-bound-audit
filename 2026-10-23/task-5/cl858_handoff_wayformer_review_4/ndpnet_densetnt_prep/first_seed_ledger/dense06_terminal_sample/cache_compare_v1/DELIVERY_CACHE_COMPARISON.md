# DenseTNT window-history cache: bounded comparison delivery

Tier 1 - Incorrect equivalence would invalidate this optimization decision; recover by retaining the unchanged production entry.
Action: none

## Result and scope

The requested window 637f20cafde22ff8, SDC 2406, seed 20261006 was run in the order S0, D:1, R:1:0, O:1 with the original terminal checkpoint. The old and cached measured entries each produced four rows and exited successfully [C01]. The comparison returned PASS [C01]. Ordered physical objects, captured encoder-boundary inputs and complete model inputs match between versions [C01]. The six world-coordinate trajectories, six native scores and Top-1 match byte-for-byte between versions and the previously accepted r2 sample; Top-1 is index 0 for each action [C01]. Both closed databases were retrieved to the PC and their four complete prediction rows compared again [N01]. Database file hashes differ because adapter metadata differs; prediction equality is the row-level result [C01][N01].

The cache is scoped to one window, stores history and fixed-center parameters, and retains independent protobuf-derived reference values [C03]. Object selection follows the action's ordered ID list and produces private copies for the mutating native encoder [C04]. Native road encoding remains in the per-action path [C05]. Model weights, precision, single-action invocation, native NMS and action enumeration were retained [C03][N01].

## Actual elapsed time

Units below are microseconds, rounded to the nearest integer; sums cover the same four actions [C02].

| Measurement | Old | Cached | Evidence |
|---|---:|---:|---|
| Window preparation, including cache/reference construction | 55759 | 48421 | [C02]
| Four input preparations, including unchanged road encoding | 8732 | 7448 | [C02]
| Four ordered-input verifications | 1605 | 337 | [C02]
| Four model calls, including synchronization and native CPU postprocessing | 613726 | 497728 | [C02]
| Input digest instrumentation | 1945 | 1965 | [C02]
| Post-initialization wall time | 700327 | 574368 | [C02]
| Whole subprocess wall time | 6217540 | 1976062 | [C02]

The isolated preparation and verification sums were lower for the cached invocation [C02]. This pair does not establish a sustained throughput multiplier: old ran first, initialization differed, the GPU was shared, and individual model-call durations varied substantially [C01][N01]. Window preparation includes loading/map conversion and, for cached, building the full eligible-object cache plus independent reference; it is not a pure cache-construction timer [C02][N01]. The timing probe adds input hashing and synchronization equally to both measured copies [N01]. Do not apply the subprocess time ratio to the production ETA [N01].

## Locations and disposition

133 isolated directory:

`/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime/cache_compare_v1_attempt2`

It contains the clean cached entry, cached bridge, two instrumented entries, comparison script, invocation receipt, logs, and old_output / cached_output directories. Each output directory contains a closed SQLite, rehearsal evidence, writer receipt, input trace and timing record [C01]. Local sources are in bundle, changes in entry.diff and bridge.diff, and retrieved artifacts in readback [C03][C06][N01].

The first isolated attempt failed importing the existing roster dependency before model loading or forward. Its directory was retained; the retry added the original entry directory as a read-only import search path and used a fresh output directory [C07][C01]. The successful pair contained eight model invocations, four per version [C01].

Production PID 631116 retained the same start ticks, command line and original entry/bridge hashes before and after this comparison [C01]. The running full-ledger task was not stopped, restarted, replaced or written to by this work [N01]. These were short additional jobs on the same GPU, so transient resource contention is possible [N01]. No switch has been made; this delivery ends at sample review [N01]. The clean cached entry has not been run over the full ledger [N01].

## Evidence scope

Producer evidence: actual 133 entry/bridge snapshots, the two local diffs and build script. Consumer evidence: measured entry input traces and closed SQLite comparison. Resource evidence: invocation receipt with before/after production identity. The pre-execution acceptance plan is retained beside the scripts [C01][C03][C06][C08]. No additional windows, labels, scoring, full-run resume or throughput benchmark were executed [N01].

```claims
C01 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/cache_compare_v1/readback/comparison.json | 4bca5224213d9647100ac2cfc6fb29f3f486104e6020c962952177af9bde3c73
C02 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/cache_compare_v1/readback/timing_summary.json | c4cd0a2e8f4ac7001c797aef7948fb3ed7085a96715f975ae9c57bf2fd3fbf0a
C03 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/cache_compare_v1/entry.diff | 830568f181db62ffc7b86c8b0cf649f164733a7e022caca041c67fde6500f828
C04 | line | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/cache_compare_v1/bundle/scenario_to_m2i_cached.py | 79 | contains "return self.state[slots].copy()"
C05 | line | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/cache_compare_v1/bundle/scenario_to_m2i_cached.py | 115 | contains "utils_cython.get_roads(map_fields, normalizer, args)"
C06 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/cache_compare_v1/bridge.diff | beb9a8218079e4d4e80c5f773c7be5cdd997802248de3b1224ed81987b06e168
C07 | output | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/cache_compare_v1/stage_and_run.txt | regex ModuleNotFoundError: No module named 'womd_roster' | exactly 1
C08 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/cache_compare_v1/acceptance_plan_attempt2.json | 140fbeb112637df79977fd50e4a684eb6759858313c59ec0790b3b8946587ebb
N01 | nocode | Execution account, local readback observation, timing interpretation and scope limits; not a general correctness or acceleration guarantee.
```
