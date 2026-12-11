# Supplement 06 WOMD evaluation input method awaiting disposition

## Bound population and storage

- 241 receipt 0188 verified the registered `cache/WINDOWS.jsonl` digest, 5,858 unique window keys and their equality to `scenario_id`. The process access log referenced by CL250 is present. Its published precedent is the native input cache start/end pair in `cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md`. That record separates scene deserialization for input construction from future-label access for scoring.
- CL250's published inputs used the SDC as the sole center, start frame 0, a single window per scene, 21 history frames and 60 future slots, masking the input beyond the history immediately after scene deserialization. Its cache writer skipped future-derived native difficulty/type postprocessing and stored history and map inputs.
- The proposed MTR evaluation product uses only the exactly registered keys and changes `only_train_on_ego` to true for the evaluation branch. `is_validation` is true and `starting_frame` is 0. The frozen CL680 MTR numerical settings stay at 32 slots, 768 polylines, 21 history frames, 60 future slots and interval 1. The output keeps the 14 declared history/map/identity fields and writes LZF arrays as one chunk per field. Its digest uses the in-memory payload before writing. Reopen and compare only after confirming the saved field names equal the allowed set.
- The proposal writes a continuation `INPUT_PROCESS_ACCESS.jsonl` in the new 241 task directory using the precedent's start/end, file-set, PID, purpose and deserialization count. The original CL250 log remains the historical source. The evaluation inputs and converted shards stay on 241. The new ledger and report expose aggregate counts and digests.

## Native interface constraint

241 receipts 0191 and 0192 confirmed the deployed MTR model digest and the decoder's actual order. The decoder copies `center_gt_trajs`, `center_gt_trajs_mask`, `center_gt_final_valid_idx`, `obj_trajs_future_state`, and `obj_trajs_future_mask` from the memory batch before the evaluation prediction branch. The outer `MotionTransformer.forward` also calculates loss in eval mode. The prior CL722 predictions-before-loss entry used an explicit encoder/decoder path. A future evaluation release can use that path with the required empty placeholders synthesized in memory. This build prepares the history/map product and does not execute a forward.

## Proposed acceptance

| Check | Passing case | Failure that refuses |
| --- | --- | --- |
| Registered set | Source mapping and HDF5 group keys both equal the 5,858 entries of the bound window list. | Remove one mapped scene or add one HDF5 group. |
| Center and dimensions | Each scene yields one native MTR record for its registered SDC, `obj_trajs` begins with `(32, 21)` and `map_polylines` begins with `(768, 20)`. | Change one center key or one shape dimension. |
| Future-field exclusion | Open only the fields on the explicit allow-list and fail on another name before opening a dataset. | A future-field name appears in the group. |
| LZF byte integrity | Reopen every saved record and recompute its field-byte, dtype and shape fingerprint. | Flip a byte of an allowed history field. |
| Input access logging | Record start and end, the count of deserializations, the count of stored windows and zero saved evaluation future fields. | The terminal count differs from the bound population. |
