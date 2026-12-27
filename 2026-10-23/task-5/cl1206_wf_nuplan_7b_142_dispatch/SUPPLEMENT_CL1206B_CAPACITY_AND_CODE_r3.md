# CL1206B | Capacity and source scope for Wayformer [C01][C02]
Tier 1 - Estimate before requesting space. Missing room stops the build.
Action: read-only

科研（9） · 2026-12-14 20:54 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]
To the CL1206 executor. Keep working under both prior scopes. The 142 home reading of 142435663872 available bytes cannot alone establish room for the build, caches and ledgers [C03][C09]. For the storage check [C03][N01], report filesystem capacity and mount identity using df in bytes and inode mode for /home, /tmp3, /tmp, / and /mnt on 142 [C03][N01]. Report sharing, projected peak and unknowns. Do not list directories, access data, probe protected paths, reserve space, clean, mount, write or move anything on the server. Keep the same SSH logging and local output limits [C01][N01].

On PC consult CL447 writer source, CL491 development code, CL999 generator, enumerator, eligibility source and original task configuration only. Inspect the listed public source as text, trace actual production identities before claiming equivalence and report mismatches. No raw inputs, lists, decrypting, importing, private values or execution. The older implementation is a reference. Bind the Wayformer frozen rules and independent comparator before use. Same checks and stops, no added tests. Return capacity and gaps with the existing package [C01][C02][C04][C05][C06][C07][C08][C09][N01].

```access
READ | pc | T5\cl447_wayformer_train_h5_build\code
READ | pc | T5\cl491_wayformer_dev_h5_host
READ | pc | T5\cl999_heldout_protected_build_prep\exec_build\prod
READ | pc | T5\cl999_heldout_protected_build_prep\exec_build\originals\task_B_config.json
READ | pc | T5\cl999_heldout_protected_build_prep\exec_build\registered
READ | pc | T5\cl1206_wf_nuplan_7b_142_dispatch
WRITE | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b\*
WRITE | pc | T5\cl471_wayformer_training\remote\ssh142_log\*
READ | 142 | /home
READ | 142 | /tmp3
READ | 142 | /tmp
READ | 142 | /
READ | 142 | /mnt
```

```claims
C01 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\DISPATCH_CL1206_WF_NUPLAN_7B_BUILD_KEYS_AND_MASKS_142.md | 32a56fd160123cf627927cd0df62255e5f4812212a5ced544e9596bf1efc535a
C02 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\SUPPLEMENT_CL1206A_PUBLIC_BINDINGS.md | 9f98447c622cde0b455ae2332b62111488e44bd9ae10e2a410d68a37df0bde46
C03 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2867_10.2.15.142\stdout.txt | 6fcad21c2cf7f8d5f570680bb4edaf5fa2df11242e7d737990e12316ea7c06a2
C04 | sha | T5\cl447_wayformer_train_h5_build\code\wf_native.py | cb660212e6e3434d929a10f609ed4fc4ccce131204fee399ff953c14e40211db
C05 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\enumerate_anchors_param_v1.py | 4b18235731854a3737c3ea0c01ac4cb2e9809c50a9df46b38e140f5f4ef5e823
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\protected_eligibility_param_v1.py | d6881880b6024da25c830df2a4423f9a79986826521c5e4545bffb9cc20dc2b0
C07 | sha | T5\cl999_heldout_protected_build_prep\exec_build\originals\task_B_config.json | 8d4c91fdeb0989b4abc69476614140d02eb9a4c842f0504db50ab4039459833a
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_build\registered\eligibility_v1_0_1.py | 0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945
C09 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
