# WALK for MTR nuPlan seed 06 on 142
Tier 2 - A wrong launch can lose training time and checkpoint custody. Recover from the last published lineage and registered restart basis.
Action: none

CL635 research-core. Scope is a single native 40-epoch run with the frozen nuPlan training inputs. This is a pre-launch walk. [C01][C02]

| Execution step | Evidence and remaining transition |
|---|---|
| Admit | On 142, check the assigned GPU 1 UUID and idle full A100 at actual start, task space and absence of the attempt output. On PC, account for concurrent archive commitments. The target parse and PC readiness are observations at preparation time. [C02][C03][C04] |
| Start | Bind the executor's exact long-run wrapper to the installed full entry_launcher.py, target interpreter, environment and config SHA. The launcher checks the source and environment before entering train_entry.py. The attempt is cl829-mtr-nuplan-s20261006-a0001. [C02][C03][N01] |
| Initialize | The formal loader uses the accepted twenty roots, 705832 examples, seed-specific order and anchors. Entire formal root checks still occur in the normal runtime. A failed full read preserves the input evidence. [C01][C02][C03] |
| Train | Native attention v2, seed 06, microbatch 64, accumulation four, forty epochs. Preserve launch record, actual loss/step, sample order and budget/lineage records. The independent starts, S1, S2 and reference resume already have target evidence. [C01][C02] |
| Publish each epoch | The source saves its original and creates a digest-bound request. The owner of PC receipt service invokes pc_archive_one.py on the actual request and SHA, verifies whole-file and tensor identity and writes the acknowledgement. The trainer waits up to 1200 seconds from request publication. Receipt service must be available across night, session exits and simultaneous WOMD transfers. Bind the operating arrangement before launch. [C01][C02][C04][C05][N01] |
| Interrupted publication | Preserve original, partial PC data, request, ack and lineage. Reconcile an outstanding publication before restart. Receiver record creation is exclusive; blindly replaying the same request can fail. Resume only from the complete admissible published checkpoint with registered reason and bound parent [C01][C02]. [C01][C05][N01] |
| Finish | Verify the terminal record, forty published epochs, PC replicas and budget settlement. Stop this dispatch at seed 06. Actual lineage becomes a later input for the subsequent seeds. [C01][C02][N01] |

Outstanding for independent launch review: actual launch/control and PC-service commands, service lifetime and recovery, shared capacity and reviewer disposition. [N01]
```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/GATE_CL829_NUPLAN_142_SHORT.md | 236e9a8fd3fdf289e8ceca0201a8b8b01038d0003bf8b0f40b8580f852218685
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/MTR_NUPLAN_S20261006_CANDIDATE.json | 91b0e98c012f2f2fd334af7a51227cd1ac95b8175b9fb3fbe83859a840d25a06
C03 | sha | cl471_wayformer_training/remote/ssh142_log/1618_10.2.15.142/stdout.txt | ac1fc2803199a3ed555c0623b0d6ddc4c495def086cf28392b945a9515dd7088
C04 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/receiver_ready.json | 9e28fa14a8e1758f19c45f0ea86cad8031ea8c9976e2010ad1c9164d6bb57303
C05 | sha | cl829_mtr_formal_training_entry/exec/pc_archive_one.py | 295d1f9befccf5aef1abf0d59523e62965407cdda4b0e4040b02c979b61026f2
C06 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/parse_formal_142.py | e093b3d016b54950dc285b2819f4f369ae7e2db7e827f5165b9112f7c0eece8c
N01 | nocode | Review scope, operating dependencies and sizing inference.
```
