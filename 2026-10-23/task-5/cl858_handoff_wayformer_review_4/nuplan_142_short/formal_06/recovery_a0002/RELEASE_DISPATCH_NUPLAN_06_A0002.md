# CL829 | Run MTR nuPlan seed 06 on 142
Tier 2 - One 40-epoch A100 run spends GPU time and archive space. Preserve the source checkpoint and attempt lineage on interruption.
Action: launch cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/submit_a0002_after_release.sh

To the existing nuPlan 142 execution session. Run registered seed 20261006, attempt cl829-mtr-nuplan-s20261006-a0002, on full A100 GPU 1. The frozen formal config covers twenty training roots, 705832 records, microbatch 64 and accumulation four. The accepted short run supplies the numerical and resume evidence. Scope ends with seed 06. [C01][C05][C06]

**Recovery release.** Release one fresh attempt a0002 from the frozen initialization. The registered cause was a runtime entry error before the first microbatch. Attempt a0001 ended with rc -9. Its eight workers and GPU process were gone at the follow-up check. Keep its records for lineage. The target parsed the separate registration and application, with the same scientific inputs and archive. The runner now creates /tmp3/thsxw_mtr_formal/tmp-n06-a2 for TMPDIR, TMP and TEMP. Confirm that short path is absent before submission; if it exists, preserve it and inspect the attempt identity. Record the first actual microbatch as evidence of recovery. [C04][C06][C08][C09][C10]

**Submit once.** From the PC task-5 root, verify this dispatch against its adjacent PASS receipt and verify the submit script and SSH wrapper against C02 and C03. Use the existing CL635 v4 checking discipline [C07]. Inspect the exact attempt paths below through the wrapper before submission. If either exists, inspect its records and attach to the existing attempt or report its terminal state. With both paths absent and the released inputs intact, run the following PC command once. The submit script checks the mount and runner digest; the runner checks the installed config, card, local capacity and output at admission. [C01][C02][C03][C04]

```powershell
python cl471_wayformer_training/remote/ssh142.py 10.2.15.142 --script cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/submit_a0002_after_release.sh
```

**Observe startup.** The runner directory is /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/runner-cl829-mtr-nuplan-s20261006-a0002. The run output is /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002. Record the wrapper call ID, runner.json, admission.json and training.json. Match the child PID, start ticks and boot ID to the live process, and report the first observed training progress from stdout.log or the run records. A submitted PID alone establishes submission. Following an SSH interruption, reconnect and inspect the same runner, child and terminal.json before taking action. [C01][C03][C04]

**Follow training through completion.** After epoch 1, capture the checkpoint_complete lineage row, source checkpoint path and SHA, the NAS replica path and the local and NAS tensor-digest receipt paths. The mounted publisher copies directly to /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006 and verifies each replica before the callback records completion. The owner accepted unknown account quota. Use the existing publisher and monitoring records; omit the PC receiver, separate copy jobs, quota lookup and additional test runs. [C01][C05]

**Deliver.** Report launch, first successful NAS publication, and completion or the first blocking failure. For completion return the terminal exit code, 40 distinct completed epochs in order, source/replica receipt index and final budget/lineage record. Keep checkpoint payloads on 142 and the NAS. Save the concise report and evidence index under the PC records root below. On admission or publication failure preserve the attempt, source, partial replica, receipts and original error. Report the last completed epoch and whether the child is still running. A further attempt requires separate registration and release. [C01][C04][C05]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short
READ | pc | /home/thsxw/cl464/
NOWRITE | pc | /home/thsxw/cl464/ # ssh142.py:12,38 command string comparison [C03]
READ | pc | /tmp3/thsxw_wf/
NOWRITE | pc | /tmp3/thsxw_wf/ # ssh142.py:12,38 command string comparison [C03]
READ | pc | T5\cl471_wayformer_training\remote
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl471_wayformer_training\remote\ssh142_log
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\records\nuplan_142_formal06_run
RUN | pc | T5\cl471_wayformer_training\remote\ssh142.py
RUN | 142 | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\formal_06\recovery_a0002\submit_a0002_after_release.sh
RUN | 142 | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\formal_06\recovery_a0002\launch_06_nas_a0002.py
READ | 142 | /tmp3/thsxw_mtr_formal
READ | 142 | /tmp3/thsxw_cl722_mtr_trial_20261128/src
READ | 142 | /home/thsxw/cl464
NOWRITE | 142 | /tmp3/thsxw_mtr_formal # launch_06_nas_a0002.py:11,78 writes to listed descendants [C04]
NOWRITE | 142 | /home/thsxw/cl464/venv310/bin/python # launch_06_nas_a0002.py:68 executes interpreter [C04]
READ | 142 | /proc
READ | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006
WRITE | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/runner-cl829-mtr-nuplan-s20261006-a0002
WRITE | 142 | /tmp3/thsxw_mtr_formal/tmp-n06-a2
WRITE | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
WRITE | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006
```

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/RELEASE_NUPLAN_06_NAS.md | 33254a88c1255226ca5e32939cfa621003906df1c84b62d19ac226388c89d116
C02 | exec | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/submit_a0002_after_release.sh | c540c8158f3bf20d09f52add86956eafca5a949378fff81f92d2bc8cf305b62b
C03 | exec | cl471_wayformer_training/remote/ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C04 | exec | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/launch_06_nas_a0002.py | 0d10b05b48a03886ceac2c76661a27e646ecabd63d4773a62bf7a8166bc5d636
C05 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/WALK_EVIDENCE_NAS_06.md | 2e1d6dab137d17818a09a284224a86e59f109d2fd07f8f8581886d3a8d5965b5
C06 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/MTR_NUPLAN_S20261006_NAS_A0002.json | 844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24
C07 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_run/STOP_CL829_NUPLAN_06_A0001.md | f4632434f94419c9b1b4566d20b6ed79c9df278a18ee9d2a220ef54d017ef96b
C09 | sha | cl471_wayformer_training/remote/ssh142_log/1660_10.2.15.142/stdout.txt | 0ded3883911c59b5cfdf5e37391f6e280349a39660f9ba6032ffac8c70d632e3
C10 | sha | cl471_wayformer_training/remote/ssh142_log/1667_10.2.15.142/stdout.txt | bc66fa97697fe51823061c837b614e0a626a0d47d3a17a3293a7d86826f82180
```
