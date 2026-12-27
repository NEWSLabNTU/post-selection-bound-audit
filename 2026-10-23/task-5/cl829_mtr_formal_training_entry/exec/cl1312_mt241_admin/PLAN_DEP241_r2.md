# CL1312 | MT-CL1308-a02 host dependency identity
Tier 2 - Preserve the active workers and hold the pending preparation on conflict.
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

SUPERSEDED-OK ssh_log.py Original 241 route retained. The CL447 branch expands unrelated removal paths [C14][N01].

CL635 release, research-core and research-analysis, v6 [C10][C11][C12]. Administrative read only under owner and request lines 12 and 18–22, recovery r2 line 20, accepted origin and original directive line 62 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C25]. Verify prediction environment configuration, binary, path file, exact source table and four original code dependencies using host file digests. Confirm the literal registered parent link without descending into it. No target interpreter invocation, guest probe, input or private files, stage reservation, deployment or GPU operation [C13][C14][C15][C16][C17][C18][C19][C20][C21][C22][C23][C24][N01].

```access
READ | pc | T5\cl1309_keyan10
READ | pc | T5\cl1308_keyan10
READ | pc | T5\cl131_post_seed2_tools\phase_b
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1312_mt241_admin
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1312_mt241_admin\*
READ | 241 | /bin/bash
READ | 241 | /usr
READ | 241 | /home/thsxw/cl870_mtr_5090_short/venv
READ | 241 | /home/thsxw/cl870_mtr_5090_short/src/unitraj/datasets/MTR_dataset.py
READ | 241 | /home/thsxw/cl870_mtr_5090_short/src/unitraj/datasets/base_dataset.py
READ | 241 | /home/thsxw/cl870_mtr_5090_short/src/unitraj/models/mtr/ops/attention/attention_cuda.cpython-310-x86_64-linux-gnu.so
READ | 241 | /home/thsxw/cl870_mtr_5090_short/src/unitraj/models/mtr/ops/knn/knn_cuda.cpython-310-x86_64-linux-gnu.so
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
READ | 241 | /mnt/evo/thsxw/womd_train
```

```claims
C01 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C02 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C03 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C04 | sha | T5\cl1309_keyan10\OWNER_MT_A02_CL1309.txt | 0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b
C05 | sha | T5\cl1309_keyan10\REQUEST_MT_RECOVERY_CL1309_r2.md | b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7
C06 | sha | T5\cl1309_keyan10\CLAIMS_REQUEST_MT_RECOVERY_CL1309_r2.txt | 23542887e7561970ad1a388a9e126511125db7d520ce424cfa1e16a6c52bc4b0
C07 | sha | T5\cl_mainline_next_20261216\NEXT_KEYAN10_20261216.md | 0d4b4e8a6b60f4edae265effae0c823439cde2800847507a70ceeb2d07e52cb8
C08 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\REPORT_MT_A02_CLOSED.md | b4a277056f903b863abeefd70944d1cb41376e1316383743b65c3cb7ad950e2e
C10 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C11 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C12 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
C13 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1312_mt241_admin\identity.sh | 0496616cb3179663be0959387920d824e323348f9086449cd12ed48973a17e3a
C14 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\FILES.tsv | 738866f14dc92e93fce3d9b74a67082f1f2706f16ea6076b1a602c80d458e66b
C16 | sha | T5\cl1311_keyan10\work\mt_delta_review.txt | fd50aa6ddb91f2d0c511a61ab36c42f0d8b1d5c37f1b76db005691f820a74d79
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\deps241.py | 9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\site241.py | ffa37c4571db526afaa6da2f0fa744ab35014c60a740c590fc45c11467b971a6
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mt241_local_r2\code\EDITABLE241.tsv | ef9d27aabcbd682ccb7a6f4a5defe36f88fbf61b406501a091ef029422d494b7
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\startup_s20261006\MTR_WOMD_S20261006_FINAL.json | b45939c5ea7d4fa35451febc0efd11b9506172f48b6f43faf201c50ff8e0c34f
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\runtime.sha256 | ceb40b0c084a102b1882fda74e38b7226ef9a863d5597e8910901fcf0746a8fe
C22 | sha | T5\cl870_mtr_241_5090_short_test\exec\build_241.py | d011fe8068468d29dd9793029e500bde23f9f6d3eae576b7110918692adeb108
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\metadata_only.py | 88fb6714f1d4d21a8631a3830e5588bd1e52dfce378e43f9bef8db1a9c09ac14
C24 | sha | T5\cl1309_keyan10\mtr\current_snapshot.py | 345bd47d0b1492722e81f4f3d805cf45154b8b1fccee70d6f4a3e87c82a3e63f
C25 | plan | CL1312.MT241.ReadOnlyDependencyIdentity
N01 | nocode | Scope, operator responsibility and unresolved conditions
```
