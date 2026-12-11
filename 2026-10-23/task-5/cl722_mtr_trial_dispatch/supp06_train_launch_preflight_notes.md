# Supplement 06 training launch bindings and acceptance plan

The dispatch SHA-256 and eight-claim PASS receipt match. This preflight covers the two training-split build lanes. The WOMD evaluation lane has a separate pending decision about the CL250 input-only preprocessing and packing route.

## Observed sources and settings

- 243 receipt 3214 found all 69,149 scene paths for the 20 Wayformer training batches, verified the 20 scene-manifest and mapping digests against `wf_config_v4.json`, and found the original batch 0001 product and verified LZF copy. The later Wayformer config variants carry the same scene roots, manifest digests and mapping digests. The accepted Wayformer file-list digest prefixes and row counts come from its 20-batch final table. They identify the reference attempt for each batch.
- 241 receipt 0188 verified the CL211 identity manifest, its 486,484 rows across 100 designated training shards, and the conversion metadata for 48,379 scenes. The training build uses the exact CL680 read config for all numerical settings and the successful Supplement 04 native one-shard invocation. The runtime-only `PYTHONPATH` comes from the successful Supplement 04 r2 request and CL211. The C02 request from Supplement 04 lacks those paths and stopped at the import. The current SSH shell has `PYTHONHASHSEED` unset, as in that successful request. The bound MTR cap is 32 total slots. The AutoBot 15-slot cap in the history-length source is not inherited.
- 142 receipt 0171 found 3,470,689,497,088 B available on `/tmp3` and formal Wayformer PID 1040823, with a readable timing file. Transfer preparation is separate from the two build processes.
- The build environment hides CUDA, sets one thread for each numerical library, and uses `nice=19` and idle I/O. Batches run in order on 243. Shards run in order on 241. Each process writes only its task directory. Existing training products and inputs are retained.

## Checks

| Property | Passing evidence | Single-field violation that refuses |
| --- | --- | --- |
| Bound native path and settings | Recheck executable, config, source inputs and per-batch plan digests. The native command runs the CL680 entry or the Supplement 04 MTR training subclass route with its registered data scope. | Change `max_num_roads` by one. The executable or config SHA check refuses before it reads a scene. |
| nuPlan key equality | The native output and the accepted Wayformer file list have equal key sets and the published count for the particular batch. | Remove one key from the in-memory comparison. It produces a local key-mismatch receipt and no completed batch certificate. |
| WOMD training source and observations | Bound training-only converted shards, with a native designator, visited-scene count, emitted sample count and comparison to the separate identity manifest. | Supply an unlisted shard path or an unexpected `tracks_to_predict` marker. The guarded reader refuses. |
| LZF verification | Reopen every packed training HDF5 record and compare its ordered field-byte, dtype and shape SHA-256 with the stored record digest. Arrays use one whole-field chunk. | Flip one value in a packed training test fixture. Its record digest differs. |
| Resource and progress boundaries | Read back each task's process, nice, I/O class and GPU visibility. Each completed certificate names the native and packed results. | Change the I/O class from idle. The runner refuses before starting a build. |

## Local preparation correction

The first local generator stopped when strictly decoding the saved Wayformer final table as UTF-8. Where the table abbreviates SHA-256 prefixes, its PC copy contains a legacy-encoded ellipsis byte. The r2 generator tolerates undecodable characters in that source and validates the same ASCII batch IDs, counts and 16-hex SHA prefixes. The expected values and checks are unchanged. The first generator and error are retained, and the correction concerns a local parser before either remote request.
