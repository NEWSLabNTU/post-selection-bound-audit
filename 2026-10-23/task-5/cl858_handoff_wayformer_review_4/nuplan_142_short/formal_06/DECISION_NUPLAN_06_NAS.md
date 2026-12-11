# MTR nuPlan 06 replica destination
Tier 1 - An incorrect mount could place checkpoint copies on the source host. Resolve the actual owner mount before target parsing and launch review.
Action: none

Under CL635 research-core, adopt the owner's direct lab-drive route for the nuPlan 06 replica. The prepared config uses the existing mounted branch. Its proposed owner mount and destination follow the established lab-drive layout. Bind the actual writable owner mount, filesystem type and NAS source if different. Keep training roots local on 142. [C01][C02][N01]

The native publisher takes the source checkpoint, verifies the replica destination is a distinct mounted device, copies directly to a fresh replica on the NAS, flushes and reads it back, compares component digests and records the replica receipt. The PC receiver, poller and shared D payload allocation leave the nuPlan route. The source-to-NAS write still carries checkpoint bytes over the network. [C02][N01]

On 142 the mount inventory exposed a separate user's SSHFS mount. The thsxw direct connection reached the known NAS endpoint but strict SSH checking stopped before authentication because the ED25519 host key was not known on that route. This does not establish thsxw write permission, a trusted host key, or quota. Use an existing owner-authorized writable share or owner-established mount. An alternate native NAS mount is equally usable when its exact observed mount identity is bound. [C03][C04][N01]

Next evidence: actual owner mount and writable seed archive, quota covering forty replicas and working space, new config SHA in both the parse and launcher, and the mounted publication path in WALK/EVIDENCE. The earlier PC-oriented parse must be replaced. The held PC config and runner remain historical. Remove PC-service activation from the nuPlan launch instructions. Credit existing short scientific results. Reconcile WOMD archiving with its owner separately; this decision changes no running WOMD configuration. [C01][C02][C05][N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/MTR_NUPLAN_S20261006_NAS_CANDIDATE.json | fd8f4c42855ba6a266ddfadadce5d9ec67acaa6c5f920e45b632142423f4de45
C02 | sha | cl829_mtr_formal_training_entry/exec/entry_r3/mtr_runtime.py | 30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b
C03 | sha | cl471_wayformer_training/remote/ssh142_log/1622_10.2.15.142/stdout.txt | 90b1f586aa3eea18cd50e2ae2952e801953993dfeac2bff4cb33711013957d73
C04 | sha | cl471_wayformer_training/remote/ssh142_log/1622_10.2.15.142/stderr.txt | b6f19f404bfb625947caac6767bf7170b1b1f2bec63ec8214d27317ff8ae66ae
C05 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/GATE_CL829_06_ARCHIVE_CAPACITY.md | 986018e738af4f5f3d4c09beb446127d19260964efbb82717ce2660be1162667
N01 | nocode | Owner direction, proposed placement and target evidence still pending.
```
