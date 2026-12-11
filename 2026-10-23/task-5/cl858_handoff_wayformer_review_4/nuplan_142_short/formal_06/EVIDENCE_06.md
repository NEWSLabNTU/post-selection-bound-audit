# EVIDENCE for MTR nuPlan seed 06 on 142
Tier 2 - Incorrect assumptions about capacity or receipt service can interrupt the formal run. Use dated measurements, admitted inputs and actual launch records.
Action: none

CL635 research-core. The formal target parse used the 142 interpreter and the digest-bound full entry. The configuration resolver, train-flow checks, MTR options and application loader completed. The stored SSH stdout names the run, accepted config, registration, application and real PC readiness digests. No model was constructed. [C02][C03][C06]

| Premise | Evidence and scope |
|---|---|
| Scientific configuration | Three-seed registration context is retained. Only seed 06 enters this application [C02][C03]. Short-run acceptance includes independent starts, reference recovery, numerical and native checks, and eleven archived checkpoints. S4 remains at evaluation. [C01][C02] |
| Input and operator identity | The parse validated entry files, bound source/import files, formal frozen manifest, root record, anchor and order digests. Each root had the required H5 and file list. Stage selection uses mtr_training in configuration and wayformer_training in the application loader. [C02][C03][C06] |
| Target budget | Reservation and stage cap each 64 GiB for this single run. Save hard limit 2 GiB, logs 16 GiB, recovery copy and failure retention 2 GiB each, verification 16 MiB. Local budget floor 20 GiB. The measured target free space was 2882603540480 bytes. These are proposed allocations for launch review. [C02][C03] |
| PC capacity | Formal archive directory was empty. The actual receiver and protocol digests matched and the CPU runtime imported. PC observed free space 111525740544 bytes. Forty copies at the largest observed short checkpoint need about 31.36 GB, leaving about 58.69 GB for other commitments after retaining the 20 GiB PC floor. This estimate excludes any new concurrent consumption and transfer overhead. [C01][C04][N01] |
| Transfer continuity | The PC receiver records one request at a time. Eleven successful short receipts establish the data path. The readiness snapshot does not establish continuous service for forty epochs. The executor supplies real service ownership, request detection, acknowledgement timing and recovery before a launch decision. [C01][C04][C05][N01] |
| Resource admission and status | GPU 1 matched the required UUID and non-MIG mode at parse. The observed 40443 MiB free is a snapshot. Actual card admission, first native step, first formal checkpoint and terminal state are future runtime observations. [C03][N01] |

No extra short run is required. Cross-family review remains open until the actual launch and receiver paths and resource evidence are available. [N01]
```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/GATE_CL829_NUPLAN_142_SHORT.md | 236e9a8fd3fdf289e8ceca0201a8b8b01038d0003bf8b0f40b8580f852218685
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/MTR_NUPLAN_S20261006_CANDIDATE.json | 91b0e98c012f2f2fd334af7a51227cd1ac95b8175b9fb3fbe83859a840d25a06
C03 | sha | cl471_wayformer_training/remote/ssh142_log/1618_10.2.15.142/stdout.txt | ac1fc2803199a3ed555c0623b0d6ddc4c495def086cf28392b945a9515dd7088
C04 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/receiver_ready.json | 9e28fa14a8e1758f19c45f0ea86cad8031ea8c9976e2010ad1c9164d6bb57303
C05 | sha | cl829_mtr_formal_training_entry/exec/pc_archive_one.py | 295d1f9befccf5aef1abf0d59523e62965407cdda4b0e4040b02c979b61026f2
C06 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/parse_formal_142.py | e093b3d016b54950dc285b2819f4f369ae7e2db7e827f5165b9112f7c0eece8c
N01 | nocode | Review scope, operating dependencies and sizing inference.
```
