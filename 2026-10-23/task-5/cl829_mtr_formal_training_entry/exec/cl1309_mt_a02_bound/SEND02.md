# MT-CL1308-a02 | SEND02
Tier 3 - Preserve failures and hold the affected stage on wrong or duplicate data access.
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

SUPERSEDED-OK ssh_log.py Original 241 route retained. The CL447 branch expands unrelated removal paths [C14][N01].

CL635 release, research-core and research-analysis, v6 [C10][C11][C12][N01]. Owner lines 1–5 and request lines 10–22 [C01][C02][C03]. Recovery r2 lines 14–20 and final delta review govern this CPU replacement [C04][C05][C06][C07][C08][C09].
Single 241 CPU replacement through the reviewed assembler and original route [C09][C13][C14][C15][C16][C20][C21]. Site evidence binds #9523 lines 2, 3 and 5 with terminal LF [C15][C18][C19]. Verify isolation and 407 metadata identities before the single START. The two exact maps limit all input access, with descriptor and byte checks during reconciliation [C17][C22][C23][C24][C25][C26]. Preserve all failures and stop without replay [C05][N01].

```access
READ | pc | T5\cl1309_keyan10
READ | pc | T5\cl1308_keyan10
READ | pc | T5\cl1309_mt_independent_review
READ | pc | T5\cl131_post_seed2_tools\phase_b
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\*
READ | 241 | /proc/meminfo
READ | 241 | /usr
READ | 241 | /bin/bash
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a02
WRITE | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a02
READ | 241 | /home/thsxw/mtr_formal_241/membership_v1
READ | 241 | /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/MTR_WOMD_S20261006_NAS.json
READ | 241 | /home/thsxw/mtr_formal_241/evo_nas_s07_a0008/MTR_WOMD_S20261007_NAS.json
READ | 241 | /home/thsxw/mtr_formal_241/evo_nas_s08_a0004/MTR_WOMD_S20261008_NAS.json
READ | 241 | /home/thsxw/cl722_supp06_20261129/products
READ | 241 | /mnt/evo/thsxw/womd_train/converted_v2/*/raw_identity.jsonl
READ | 241 | /home/thsxw/cl829_evo_relocated_20261202/womd_train/converted_v2/*/raw_identity.jsonl
```

```claims
C01 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C02 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C03 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C04 | sha | T5\cl1309_keyan10\OWNER_MT_A02_CL1309.txt | 0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b
C05 | sha | T5\cl1309_keyan10\REQUEST_MT_RECOVERY_CL1309_r2.md | b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7
C06 | sha | T5\cl1309_keyan10\CLAIMS_REQUEST_MT_RECOVERY_CL1309_r2.txt | 23542887e7561970ad1a388a9e126511125db7d520ce424cfa1e16a6c52bc4b0
C07 | sha | T5\cl1309_mt_independent_review\BOUND_MT_CL1308_A02.md | a4bd87cf66b635b59a7e26939776cae5b84b7c5888a539a3ac04d5a50f884d72
C08 | sha | T5\cl1309_mt_independent_review\CLAIMS_BOUND_MT_CL1308_A02.txt | 0046c5ed331212b45d5d5dd6e20f3c724e4c0f2a8876c3db7dbe312b3edb064a
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CHAIN.tsv | 1e1e674efbe71329e35135e08e64f2f79c14a1cbf28176683e696491f3431748
C10 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C11 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C12 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
C13 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\send02.sh | 1b3d45a9f18c54ac6870993ce184f458fe1e6152d43f069ce76123f6f4866160
C14 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\release02.json | f00cc746f58cbd00e48259875e5d3d5de84b41ee94346cfa34712dde1996b15c
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\WALK_MT_A02_20261216.md | 5a316d5b14d863b2427f990a98170becc475eeaf497bd3704e92d18333ffce52
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\EVIDENCE_MT_A02_20261216.md | bb7ea2e58b12f058238a825e7c466d2ef0ed7ceba3a869658386bc0ed1de7040
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9523_10.4.42.241\stdout.txt | bdbcdf02dd488ca2606447f33d3a6d673c2b79216a1b8611d2f16464d5079954
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9523_10.4.42.241\meta.json | 92f0ce9e5177996926a5a90e99d137ac9e1dd43ec13eb6f2c2333ca34b57d096
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\call_chain.py | e4ce9853f9f5da602a316ad7cc7abfb59643681a28b52fd7b0b7ad91baf3c20a
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\issue.sh | 2ad2f5c32fd6de4ee8550ef54a082dd6b623232a1473c6004dee4cfe40eaf368
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\launch_cpu.py | 2f9fa1230f38d0bd867e560b44a8e29055df14809ce94afe691814511edd806e
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\metadata_only.py | 88fb6714f1d4d21a8631a3830e5588bd1e52dfce378e43f9bef8db1a9c09ac14
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\cpu_origin.py | 415711a75133c7e0a9309f76fe1c0c49501fb25e1a824bdb5cbcc7c887f99bf8
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\PHYSICAL_SCOPE.json | 7039cdc8a1ddb96fc30a9e2b302a56e09506276ae4946890a931aaad6f76a358
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\EXPECTED_SCOPE.json | 25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05
N01 | nocode | Scope, administrative limits and remaining conditions
```
