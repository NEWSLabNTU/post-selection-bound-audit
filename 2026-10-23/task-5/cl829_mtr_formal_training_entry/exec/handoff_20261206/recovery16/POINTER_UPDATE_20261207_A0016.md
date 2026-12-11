# Live pointer updated to a0016

Recorded 2026-12-07 13:59 +0800 (clock read 13:59:11 in the preceding call; the update itself ran at 13:59:02). User
approval in this session: "更新指针" (USER_INSTRUCTION_20261207_1357_POINTER_A0016.md).

Supersedes the last line of LAUNCH_RECORD_20261207_1350_A0016.md, which said the pointer was not changed. Also
supersedes the "ready for that approval" line of recovery13/LAUNCH_RECORD_20261207_0351_A0013.md:
update_pointer_a0013.py was never run and is not to be run now.

- Pointer: exec\CURRENT_WOMD_241_NAS.json changed from sha d7fd28dd (a0012, written at 12-07 00:15) to sha 1d587f3a
  (a0016).
- Script: update_pointer_a0016.py (sha eed43dc7). Dry run first (POINTER_UPDATE_DRY_1.txt), wrote nothing; the real
  run (POINTER_UPDATE_1.txt, sha b5bd0d48) printed the same pointer digest and the same changed fields.
- Copy of the a0012 version: recovery16\CURRENT_WOMD_241_NAS.before_a0016.json (sha d7fd28dd).
- Sources of the new values: #6249 (a0016 receipt, a0015 restart evidence), #6252 (readback, serial_launch, receipt
  equal to #6249), #6213 (a0012 epoch-30 lineage row, archive completions 28 to 30), #6233 (a0013 epoch-35 lineage
  row, archive completions 31 to 35), #6246 (a0015 end), and the restart evidence of #6214, #6235 and #6241 for the
  a0012, a0013 and a0014 ends.
- Checks inside the script: the old pointer digest; the lineage a0011 epoch 27 -> a0012 epoch 30 -> a0013 epoch 35;
  receipt resume equal to the epoch-35 row; launch config digest equal to the staged config; first step epoch 36 at
  global step 66535; no serial exit or native end; entry code and binding unchanged.
- One update spans four attempts, so the pointer gains two fields: failures_since_previous_pointer (a0012 and a0013
  AcceleratorError, a0014 and a0015 OutOfMemoryError, each with exit time and restart evidence) and gpu_fallback_limit
  (the note showing that GPU0 is blocked by the binding). failure_type now names the out-of-memory starts; a
  pointer_update_approval field names the instruction record. status_handoff_rules, cuda_root_cause,
  gpu_assignment_rule and the latest_timing_* fields are unchanged (the timing fields still describe epoch 16).
