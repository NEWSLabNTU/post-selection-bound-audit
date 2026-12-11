# Pointer update 07 a0001 → 07 a0002 (record, 2026-12-08 19:43)

- Approval: user in chat about 19:4x, "Update the pointer" (USER_INSTRUCTION_20261208_194x_POINTER_S07_A0002.md).
- Tool: handoff_20261206/update_pointer_s07_a0002.py (14ab1af1…09e1), derived from update_pointer_s07_a0001_r2.py.
- Dry run POINTER_UPDATE_S07_A0002_DRY_1.txt; real run 19:43 POINTER_UPDATE_S07_A0002_1.txt (3f083c59…bdc6).
- Before: exec/CURRENT_WOMD_241_NAS.json a25fc0d0…e364 (a0001); byte copy CURRENT_WOMD_241_NAS.before_s07_a0002.json here.
- After: 4c5f56c4…eb96.
- Sources, digest-checked by the tool: #6501 stdout 2a302c76… (a0001 failure: AcceleratorError launch timeout, exit 1 at
  10:02:57Z; lineage epochs 1–15; NAS publications 1–15), #6504 stdout a6221593… (receipt feb77994…, resume origin =
  epoch-15 row, restart document equal to the local copy s07_a0002/observed_6504/restart_s20261007_nas.json f53de1fc…),
  #6505 stdout 2e70de9b… (submission pid 3592210, child 3592234, first step epoch 16 at step 28515, bindings equal,
  parent chain 1–15 verified, rng_restored 15).
- Changed: active attempt/pid, server serial pid, package root evo_nas_s07_a0002, work root f702, status, observed time
  and last step, last complete checkpoint (a0001 epoch 15, archived), publications [1..15], historical attempts
  [a0001], failure fields, recovery readback/record, status script poll_s07_a0002.sh, co-tenant (3689883, 1834 MiB,
  not this run). completed_seed_20261006 and all other fields unchanged.
