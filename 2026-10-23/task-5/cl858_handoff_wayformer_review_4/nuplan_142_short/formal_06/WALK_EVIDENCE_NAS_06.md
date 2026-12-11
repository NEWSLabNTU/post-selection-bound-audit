# Seed 06 NAS launch review: updated WALK and EVIDENCE
Tier 2 - An incorrect storage binding could interrupt a forty-epoch run. Preserve the original and resolve publication against the last completed lineage.
Action: none

CL635 research-core. For this seed, replace the PC receiver and D-volume admission sections of the previous WALK and EVIDENCE with the mounted route below. The same 142 registration, formal application, local budget, training configuration and accepted short comparisons carry forward. No additional scientific run is required. [C01][C02][C03]

| Step | Evidence and outstanding decision |
|---|---|
| Admit | Stock sshfs under the owner identity on arm-a100, bound to the NAS home. The 142 parse verified this mount, a distinct device from the original, and the canonical seed archive. An exclusive temporary file was written, flushed, fsynced and compared after reopening; its removal left an empty archive. The mount ID stayed constant. [C01][C04] |
| Space | statvfs returned 20624209715200 available bytes and 113997365571584 total bytes. Forty observed-size checkpoints need about 31.36 GB, plus the NAS digest receipts and any interrupted write. Volume availability is measured. A separate user or shared-folder hard quota was not returned; a strict noninteractive SSH query ended at authentication. Close with the account's effective remaining quota or owner/admin confirmation that no tighter quota applies. No password belongs in the review packet. [C01][C02][C05][N01] |
| Bind and start | The actual target resolver, train flow, MTR options and application loader parsed the NAS candidate. Inputs covered twenty roots and 705832 records; anchor, order, frozen membership, source/import/entry identities were verified. The staged launch_06_nas.py refers to the installed NAS config and checks its digest before launch. The old PC submit script explicitly pins a different runner. On release the executing session must bind its submission to the NAS runner digest, verify the mount immediately before submission and admit the assigned idle full GPU 1. No PC polling service is part of this launch. [C01][C03][C04][C06] |
| Publish | Each epoch saves and rehashes the 142 original; then the existing mounted publisher checks the mount/device, copies to an exclusive NAS replica, fsyncs, reloads and compares component digests and mount identity. Receipt copies go to the source and archive. Only after publication returns and the local budget guard succeeds does the callback append checkpoint_complete [C08]. No advance on a missing or incomplete replica. Original full-file SHA and mounted replica component readback are distinct evidence. [C07][C08] |
| Recover and finish | A lost password-established mount may need the owner to restore it. Preserve partial replica, original and receipts; reconcile against the last complete lineage and registered recovery reason. Exclusive creation prevents blindly overwriting a partial replica. At completion require forty published epochs, both copies and their receipts. First full checkpoint publication and actual sustained NAS throughput are future observations. [C02][C07][C08][N01] |

Independent review scope: actual mounted publish path, seed/config and launcher identities, target parse, crash boundary, capacity and operator recovery. The account quota item is open. No launch decision is asserted by the successful parse or this record. [N01]

```claims
C01 | sha | cl471_wayformer_training/remote/ssh142_log/1623_10.2.15.142/stdout.txt | 50c472efa940c49e0ffe6221cbd29749c720273fad81b23c51051c26c2a44f83
C02 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/GATE_CL829_NUPLAN_142_SHORT.md | 236e9a8fd3fdf289e8ceca0201a8b8b01038d0003bf8b0f40b8580f852218685
C03 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/MTR_NUPLAN_S20261006_NAS_CANDIDATE.json | fd8f4c42855ba6a266ddfadadce5d9ec67acaa6c5f920e45b632142423f4de45
C04 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/parse_nas_142.py | 6e289b8b97faf2fdee15838b90eb6a8e0f7130d0ed4b7d3468d01b8ad6bf10fa
C05 | sha | cl471_wayformer_training/remote/ssh142_log/1623_10.2.15.142/stderr.txt | fb02ca95a53129eefb447a2d78073f4d3ac24a45d1fc150e9c46452f1940bad0
C06 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/launch_06_nas.py | da1896d5a25e03aceb12f22c2c9e476ac560d8512f7e2aa6541409e4c149ac4d
C07 | sha | cl829_mtr_formal_training_entry/exec/entry_r3/mtr_runtime.py | 30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b
C08 | sha | cl829_mtr_formal_training_entry/exec/entry_r3/entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
N01 | nocode | Scope of inference and pending operational evidence.
```
