# Seed 06 formal launch decision for the 142 execution session
Tier 2 - One forty-epoch A100 run can consume GPU time and archive space. Retain the original and reconcile published lineage on interruption.
Action: release cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/submit_nas_after_release.sh

Release the single registered nuPlan seed 20261006 attempt a0001 to the designated 142 execution session. Use the CL471 ssh142.py wrapper with host 10.2.15.142 and --script pointing to the C01 submit script. That script checks the mounted destination and runner digest before submission. The runner enforces the parsed formal config digest and actual card admission. Credit the accepted short results. The owner accepts the unknown effective personal quota. [C01][C02][C03][C04]

Independent verdict was CONDITIONAL. Conditions 1 and 3 close against the actual target card UUID, PCI ID, model, MIG string and config environment. Condition 2 closes against the target entry launcher, runtime and checkpoint digests in the directory checked by the target parser. The earlier SSH 1623 was a parse, so the fresh 1625 card query supplies the missing admission strings. [C02][C05][C06]

Condition 4 decision: if submission creates the runner directory and admission fails, preserve a0001, its admission and terminal records; stop there. Record the actual failure and obtain a separately registered attempt and newly bound runner/config/submit decision before retry. No automatic retry or reuse of a0001. An absent admission record after a disconnect calls for inspection of this same runner before any action. [C05][N01]

At handoff the most recent occupancy check showed GPU 1 idle, archive empty and both attempt paths absent. At launch inspect runner/admission/training records and child status, then follow the first actual mounted publication through checkpoint_complete. Verify forty epoch receipts at completion. A publication failure preserves the local original. [C02][C04][C07]

```claims
C01 | exec | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/submit_nas_after_release.sh | 16acb24b8c20b6f44c4aecd6a8f26a68ffbb9dab3fd97fc55a996e6b72376b58
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/WALK_EVIDENCE_NAS_06.md | 2e1d6dab137d17818a09a284224a86e59f109d2fd07f8f8581886d3a8d5965b5
C03 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/OWNER_NAS_CAPACITY_06.md | 887e33dccc53b5b6aa594fcdf53df096b6b0203de18d9ae374361a119d2479eb
C04 | exec | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/launch_06_nas.py | da1896d5a25e03aceb12f22c2c9e476ac560d8512f7e2aa6541409e4c149ac4d
C05 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/CROSS_FAMILY_NAS_06_R2.md | 21f9489fd9c1e2726e738331681ca14f625e317d9063edcb513cf27a8421b537
C06 | sha | cl471_wayformer_training/remote/ssh142_log/1625_10.2.15.142/stdout.txt | 1c54bac4d83701aaf1fa67588aa49143856dcc69b9459569e7be34522f719c5d
C07 | sha | cl471_wayformer_training/remote/ssh142_log/1624_10.2.15.142/stdout.txt | 2948e137008026cac6e358ead411d117f2f2725f8a05cd52bc4579d8f7ebb635
N01 | nocode | Scientific owner-side retry disposition; future attempts require separate release.
```
