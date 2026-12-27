# CL1246 | CL1201 S0 reference and host route [N01]
Tier 2 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: read-only

科研（9） · 2026-12-15 10:15 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

To the existing NDPNet executor. Both original MTR queues ended with NONE_LEFT. The owner has authorized the original numerical stage on 133 first and 139 once ready. Keep CL1201 section 3 in full, use both research skills, observe CL1220 and the existing stop rules. No production or scoring release [C01][C02][C03][C04][C05][N01].

The CL1180 verification receipt lines 4–5 and plan S-2 bind the following existing two prediction files on 243 for the full 60 frames. Read only these additional source files for the requested comparison [C06][C07]. Validate their original digests at source and after any permitted staging. Use existing CL1201 destinations, unique new files, no overwrite or deletion. No additional research input. The 30-frame comparator alone is insufficient. No new thresholds or tests [C01][C05][C06][C07][N01].

```text
/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/s0/formal_s0_20261008.npz bb4d1bf85239659bd888c494e50cd0d344f6537a6bd2a0c7149e3c8c1e81894b
/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/s0/formal_s0_20261008.json 841b0e986310801165733ca7a582ae49cfda47a63c0a21daf01fca159c6dd216
```

Direct from PC to thsxw@10.4.42.139, standard SSH identity and pinned host. No MTR key or relay. Stop if mismatched, inaccessible or over the authorized transfer budget. Return per-host receipts immediately. The existing CL1201 scope remains in force except for the two added read paths [C01][C04][C08][N01].

```access
READ | pc | T5\cl1246_recovery_queue
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ | pc | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139
READ | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/s0/formal_s0_20261008.npz
READ | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/s0/formal_s0_20261008.json
```

```claims
C01 | sha | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139\DISPATCH_CL1201_NDPNET_08_NOISE_ON_133_139.md | c31cd53e7d7ee0a8bac31462bf9178af3cd333d5ebabc2589a40b6589a1b428e
C02 | sha | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139\CLAIMS_DISPATCH_CL1201_NDPNET_08_NOISE_ON_133_139.txt | a3791e2ef33cd0146e35026ed41b4a2e92f9095752a81134b4345ee2b0a6211b
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1246_last01 | 906363b1a4e70ffd4e1e954c1763965d192352a2c84713998b593693214b6aee
C04 | sha | T5\cl1246_recovery_queue\last01_139.txt | 801fab23fda0a6d318c4e0208185d0eb5d423bd9f5391793f45a709f20e0f8f5
C05 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\outputs\verify243_s0_08.txt | 3a402a51c1fd1009a6100b96bfdb2a9c87ebdcd13052bb4980da250265cacb37
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\ACCEPTANCE_PLAN_CL1180_A_S0.md | 9ed93936454bcb53fcb90744ba71d0cb64248b30990bd3bf8f143015b84ca99f
C08 | sha | T5\cl1246_recovery_queue\snap01_139.txt | 2de7237061f6034e56b52757dd19b1139c01928866d0b82c6e3039841e62f275
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
