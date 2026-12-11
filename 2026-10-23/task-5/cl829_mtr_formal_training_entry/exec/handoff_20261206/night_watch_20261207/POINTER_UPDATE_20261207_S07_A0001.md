# Pointer update 06 a0016 → 07 a0001 (record, 2026-12-07 21:40)

- Approval: user in chat about 21:38, "更新指针：指到 07 a0001（pid 3177161）" (USER_INSTRUCTION_20261207_2138_POINTER_S07_PS.md).
- Tool: handoff_20261206/update_pointer_s07_a0001_r2.py (fe030cc9…c5d8). r1 (update_pointer_s07_a0001.py) crashed in its
  dry run on one-word lines of #6337 before writing anything (IndexError); r2 changes only that filter and the usage line.
- Dry run: POINTER_UPDATE_S07_DRY_2.txt (r1 dry output POINTER_UPDATE_S07_DRY_1.txt, the traceback). Real run 21:40:2x:
  POINTER_UPDATE_S07_1.txt (38478b50…be71).
- Before: exec/CURRENT_WOMD_241_NAS.json 1d587f3a…7a6c (a0016), byte copy CURRENT_WOMD_241_NAS.before_s07_a0001.json here.
- After: a25fc0d0…e364.
- Sources (digest-checked by the tool): #6329 stdout ae7c06cd… (06 exit 0 at 13:14:03Z, seed_complete, 07 started
  3177161), #6331 stdout 8447f4f1… (07 epoch 1 batch 286 step 71 at 13:20:08Z), #6337 stdout d7ced8b2… (07 child
  command line: train_entry.py --mode train, config 770006…147d, parent = driver 322219; co-tenant 3178547 another account).
- Content: top-level per-seed fields now describe seed 07 (active attempt a0001, pid 3177161, no checkpoint yet,
  future_seeds_serial [20261008], completed_seeds [20261006]); the seed-06 values (epoch-35 origin, publications 4–35,
  attempts a0001–a0015, failures, recovery records) moved unchanged into completed_seed_20261006 with the exit/seed_complete
  evidence. The epoch-40 lineage row of 06 was not read into the pointer (stated in the block).
