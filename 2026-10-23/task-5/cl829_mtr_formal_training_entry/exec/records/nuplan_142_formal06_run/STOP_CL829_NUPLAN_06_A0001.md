# CL829 nuPlan seed 06 formal attempt blocked before the first training step
Tier 2 - A registered formal attempt has been spent. Retain the process identity, original error and lineage for disposition.
Action: none

Submission occurred once. CL471 SSH 1626 found both attempt paths absent; 1627 ran the released submit bytes and returned runner PID 3085098. GPU 1 passed admission. SSH 1628 matched the live training PID 3085109 by boot ID and start ticks. The submission index names the raw commands, stdout, stderr and receipt hashes. The user-authorized resumption record preserves the earlier discovery command, scope and exact output. [C01][C02][C03]

At 01:21:31 Taipei the formal process was reading H5 17 of 20, with 49,037,479,155 bytes remaining in the ordered scan. It subsequently created the training lineage. The startup delay therefore had two phases: full input binding and failure to deliver the first training batch. [C04][C05]

At 01:29:02 Taipei, SSH 1658 found the same child alive. Its original stderr contained 16 AF_UNIX path-too-long errors from the multiprocessing queue feeder, through PyTorch storage sharing to SocketListener.bind. Its configured TMPDIR was 101 bytes before the multiprocessing listener suffix. This points to the formal runner's temporary-directory choice. The run ID was 58a708b99bb442a59188bb5079a037a2, with a single run_start row, zero recorded microbatches, zero completed epochs, empty checkpoint and NAS directories and no terminal record [C05][N01]. The first epoch had not reached publication. The original process, logs, and lineage were preserved. No remote signal or second submission was issued. [C05][C01][N01]

The read-only observer was corrected before publication to use the mounted publisher's .replica naming. The release restricts a further start to a separately registered and released attempt. The engineering correction for that review is a short task-owned temporary path on 142. Disposition of the live blocked child remains open. [C01][C05][C06][N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/DISPATCH_CL829_NUPLAN_06_FORMAL_RUN.md | 7618905c9dc6f2407af3fea795c292a85b455586b294a3fb4426cf3d8f35176c
C02 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_run/submission_index.json | 0007b6bf5a4ff83fa18ad7ecef8813f62b66c82583afe14136ed0c66c820467a
C03 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_run/discovery_and_resumption.txt | fb9283eb3622b877fff2d2a830ef686850c4e5216073d6cf2c5b0cb23921c065
C04 | sha | cl471_wayformer_training/remote/ssh142_log/1649_10.2.15.142/stdout.txt | c22eef5e9981316dba34aac32333bef589f3ad79e87a85ab98786effc29fc4df
C05 | sha | cl471_wayformer_training/remote/ssh142_log/1658_10.2.15.142/stdout.txt | 874bca31232e510c4c9ea073a66eef1f396785ef2810c9198d66b374589d4471
C06 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_run/observer_revision.txt | eecacd0ba87a6090e3c7f99e893d8a417b8550aa45a950b482b2fb0e7bf5f3b4
N01 | nocode | Scope of the observation, error interpretation and operator disposition.
```
