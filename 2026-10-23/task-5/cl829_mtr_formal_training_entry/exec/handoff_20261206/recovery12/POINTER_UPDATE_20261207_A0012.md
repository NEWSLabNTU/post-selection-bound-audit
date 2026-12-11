# Live pointer updated to a0012

Recorded 2026-12-07 00:15 +0800 (clock read 00:14:46 in the preceding call). User approval in this session: "Yes, update it".

Supersedes the last line of LAUNCH_RECORD_20261207_0009_A0012.md, which said the pointer was not changed.

- Pointer: exec\CURRENT_WOMD_241_NAS.json changed from sha 91dab7bf (a0011, the version written at 12-06 21:47) to
  sha d7fd28dd (a0012).
- Script: update_pointer_a0012.py.
- Copy of the a0011 version: recovery12\CURRENT_WOMD_241_NAS.before_a0012.json.
- Sources of the new values: #6181 (receipt, restart evidence), #6184 (readback, serial_launch) and #6179 (RUN_LINEAGE
  epoch-27 row, archive completions for epochs 26 and 27).
- last_complete_checkpoint is the epoch-27 lineage row as read back, so this time it includes prev_same_branch and the
  publication readback, plus the NAS archive receipt. status_handoff_rules is unchanged. The latest_timing_* fields are
  unchanged, so they still describe epoch 16.
