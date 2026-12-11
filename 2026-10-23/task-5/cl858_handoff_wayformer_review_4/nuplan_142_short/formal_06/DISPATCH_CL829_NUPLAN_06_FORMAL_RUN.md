# CL829 | Run MTR nuPlan seed 06 on 142
Tier 2 - One 40-epoch A100 run spends GPU time and archive space. Preserve the source checkpoint and attempt lineage on interruption.
Action: launch cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/submit_nas_after_release.sh

To the existing nuPlan 142 execution session. Run registered seed 20261006, attempt cl829-mtr-nuplan-s20261006-a0001, on full A100 GPU 1. The frozen formal config covers twenty training roots, 705832 records, microbatch 64 and accumulation four. The accepted short run supplies the numerical and resume evidence. Scope ends with seed 06. [C01][C05][C06]

**Submit once.** From the PC task-5 root, verify this dispatch against its adjacent PASS receipt and verify the submit script and SSH wrapper against C02 and C03. Use the existing CL635 v4 checking discipline [C07]. Inspect the exact attempt paths below through the wrapper before submission. If either exists, inspect its records and attach to the existing attempt or report its terminal state. With both paths absent and the released inputs intact, run the following PC command once. The submit script checks the mount and runner digest; the runner checks the installed config, card, local capacity and output at admission. [C01][C02][C03][C04]

```powershell
python cl471_wayformer_training/remote/ssh142.py 10.2.15.142 --script cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/submit_nas_after_release.sh
```

**Observe startup.** The runner directory is /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/runner-cl829-mtr-nuplan-s20261006-a0001. The run output is /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0001. Record the wrapper call ID, runner.json, admission.json and training.json. Match the child PID, start ticks and boot ID to the live process, and report the first observed training progress from stdout.log or the run records. A submitted PID alone establishes submission. Following an SSH interruption, reconnect and inspect the same runner, child and terminal.json before taking action. [C01][C03][C04]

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
RUN | 142 | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\formal_06\submit_nas_after_release.sh
RUN | 142 | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\formal_06\launch_06_nas.py
READ | 142 | /tmp3/thsxw_mtr_formal
READ | 142 | /tmp3/thsxw_cl722_mtr_trial_20261128/src
READ | 142 | /home/thsxw/cl464
NOWRITE | 142 | /tmp3/thsxw_mtr_formal # launch_06_nas.py:11,78 writes to listed descendants [C04]
NOWRITE | 142 | /home/thsxw/cl464/venv310/bin/python # launch_06_nas.py:68 executes interpreter [C04]
READ | 142 | /proc
READ | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006
WRITE | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/runner-cl829-mtr-nuplan-s20261006-a0001
WRITE | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0001
WRITE | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261006
```

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/RELEASE_NUPLAN_06_NAS.md | 33254a88c1255226ca5e32939cfa621003906df1c84b62d19ac226388c89d116
C02 | exec | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/submit_nas_after_release.sh | 16acb24b8c20b6f44c4aecd6a8f26a68ffbb9dab3fd97fc55a996e6b72376b58
C03 | exec | cl471_wayformer_training/remote/ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C04 | exec | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/launch_06_nas.py | da1896d5a25e03aceb12f22c2c9e476ac560d8512f7e2aa6541409e4c149ac4d
C05 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/WALK_EVIDENCE_NAS_06.md | 2e1d6dab137d17818a09a284224a86e59f109d2fd07f8f8581886d3a8d5965b5
C06 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/MTR_NUPLAN_S20261006_NAS_CANDIDATE.json | fd8f4c42855ba6a266ddfadadce5d9ec67acaa6c5f920e45b632142423f4de45
C07 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
