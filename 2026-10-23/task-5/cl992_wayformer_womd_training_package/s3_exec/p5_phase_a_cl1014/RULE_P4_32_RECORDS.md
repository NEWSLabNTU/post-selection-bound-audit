# CL1014-01 P4 cross-host check: the rule that fixes the 32 training records (written before any cache record is read)

Population: training shard 00008 of this line's cache on 142, `/tmp3/thsxw_wf/womd_v1/cache_raw/training-00008/0.h5`
(the shard every earlier step of this line rehearsed on).

1. From 241 `converted_v2/00008/raw_identity.jsonl` take every scene row with `sdc_current_valid` true:
   (scenario_id, sdc_id, converted_file).
2. Order those scenes by the hexadecimal SHA-256 of the UTF-8 scenario_id, ascending.
3. Walk that order. A scene contributes the training record in `0.h5` whose `scenario_id` equals the scene's
   scenario_id and whose `center_objects_id` equals the scene's sdc_id (the ego as centre). A scene with no such
   record contributes nothing; a scene with two such records stops the run (not expected).
4. The first 32 contributions are the set. Fewer than 32 in shard 00008: stop and report; no second shard is added.
5. For each record of the set, the per-field digest of the 14 stored fields (the MTR evaluation allow-list, which
   the builder stores) is computed by `fingerprint.py`:
   sha256(json([field, dtype.str, shape, nbytes]) + b"\n" + C-order bytes) of `numpy.asarray(group[field][()])`.
   The builder output on 241 is digested by the same file.
