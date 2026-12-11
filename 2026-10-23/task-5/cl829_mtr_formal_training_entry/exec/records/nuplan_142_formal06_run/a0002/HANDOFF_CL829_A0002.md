# CL829 MTR nuPlan formal training handoff
Tier 2 - continuation of the released seed 20261006 on host 142, full A100 GPU 1.
Action: none

## Last observation
At 00:43 Taipei on 6 December 2026, the original a0002 training process was live in epoch 23 of 40, with 8,160 of 11,029 microbatches recorded and global optimizer step 62,716. CL471 record 2153 contains the snapshot. Epochs 1 through 22 each had a completed publication, a lab drive replica and matching source and replica tensor-digest receipts. Training completion remains open. The four latest publication intervals averaged 3 h 21 min (record 2154), giving an estimated finish around 10:25 Taipei on 8 December if throughput holds.

## Attempt and evidence
a0001 ended with rc=-9. The a0002 release reused the accepted short run and used a shorter temporary path. The single submission is CL471 record 1669. Runner PID 632315 and trainer PID 632320 are bound to boot ID and start ticks in the observer output. Record 1692 captured the first real microbatch. Record 1879 confirmed epoch 1 NAS readback. These milestones were reported. The local polling process has been stopped by agreement. The server runner continues independently.

## On-demand read from the task-5 workspace
```powershell
python -B cl471_wayformer_training/remote/ssh142.py 10.2.15.142 --script cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_run/a0002/observe.sh --timeout 75
```
Read the wrapper's remote rc and OBS JSON. If the connection drops, reconnect to this same attempt with the same read command. Keep polling on demand. The single submission has already been consumed.

Source checkpoints are under /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/checkpoints. Replicas are under /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006. At terminal, reconcile runner exit, end record, budget settlement and the ordered 40 epoch publications with matching receipts. Report actual completion or the first blocker. On archive failure, preserve the original checkpoint, partial copy and on-site records. Keep checkpoint payloads on 142 and lab drive. The original release governs recovery and scope.

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/RELEASE_DISPATCH_NUPLAN_06_A0002.md | 6cf2b059985c9c5f5d3d53e2d0abf242476335c73bb2b41e58353cd5ed377a07
C02 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_run/a0002/submission_index.json | 80aef22a0e6d6328e5684dcec0d404f92ddb96ff09ca994dcd074f9c69dd3a19
C03 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_run/a0002/milestones.jsonl | a56a39d082af767f18cd238891f5b73f90fd4e552e669a658108ea37b811fcbe
C04 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_run/a0002/observe.sh | 11df8d7959f7e95f43aa32e3a28b6142aa40664946caf27ac9a27f666febeb2f
C05 | sha | cl471_wayformer_training/remote/ssh142_log/2153_10.2.15.142/stdout.txt | 8aee7d193a6bc2a7098b09d4c934a94b49df98fdd8a031747508b3e0dae65ad0
C06 | sha | cl471_wayformer_training/remote/ssh142_log/2154_10.2.15.142/stdout.txt | 2d442339182071d0bca8e85b6c0fe182c11b4426b32c07f8d3b801331a5547f9
```
