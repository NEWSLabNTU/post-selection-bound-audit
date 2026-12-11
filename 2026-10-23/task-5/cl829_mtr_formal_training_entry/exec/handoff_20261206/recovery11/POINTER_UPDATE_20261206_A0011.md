# Live pointer updated to a0011

Recorded 2026-12-06 21:47 +0800 (clock read 21:47:42 in the preceding call). User approval in this session: "Yes, update it".

Supersedes the last line of LAUNCH_RECORD_20261206_2133_A0011.md, which said the pointer was not changed.

- Pointer: exec\CURRENT_WOMD_241_NAS.json changed from sha 065d94b5 (a0010) to sha 91dab7bf (a0011).
- Script: update_pointer_a0011.py.
- Copy of the a0010 version: recovery11\CURRENT_WOMD_241_NAS.before_a0011.json.
- Sources of the new values: #6151 (receipt, restart evidence), #6153 (readback, serial_launch) and #6150 (archive
  completions for epochs 22 to 25).
- Left out of last_complete_checkpoint because I have no observed source for them at epoch 25: prev_same_branch, and
  publication allocated_bytes and sha_readback. The latest_timing_* fields are unchanged, so they still describe
  epoch 16.
