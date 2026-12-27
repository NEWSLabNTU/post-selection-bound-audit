# MT-CL1308-a02 | Independent review of current_snapshot.py
Tier 3 - Preserve a01 permanently. Hold the affected stage on a mismatch or uncertain exit [C01][C02][C04][C05].
Action: none

**Static PASS for the live metadata method. No required change to this file** [C19][C21][C22][C43][N01]. It supplies the missing provider logic identified at line 20 of the descriptor review [C44][C45]. The real Site must resolve this method ahead of any older adapter and supply the bound pins and table bytes. Actual integration and current host state remain unverified [C19][C43][N01].

I rechecked the original and replacement documents and receipts under CL635 research-core, research-analysis and v6 [C01][C02][C03][C04][C05][C06][C10][C11][C12]. This single-file delta uses the reviewed descriptor manifest and bound CPU package [C07][C08][C09][C17][C37][C38][C39]. The supervisor PID 223947, package and release match record 9524 line 2. The START digest and parent PID match record 9525 lines 3–4 [C13][C14][C21][C32][C43][C46]. These records do not establish successful CPU closure [C13][C19].

- Calls and order. Under the controller lock, accepted_origin returns START, CLOSED and its digest. The second check reads START, EXIT, CLOSED and PARENT again [C19][C43]. Both origin_pins and bound_table_bytes are called twice on this path. The latter must return the three byte strings in a tuple in BINDINGS, ROOTS, IDENTITY241 order [C19][C21][C25][C26][C27][C40][C41][C42][C43]. The tables function returns pins, rows and identities. The second output of spec is the 407-path map. inspect returns state then counts. The provider returns just state, as the bridge expects [C21][C22][C24][C43][C47][C48].
- Scope. The host inspection uses mounted=False. It checks the exact logical and physical maps, including the sole registered relocation of 100 identity paths, with logical Path keys retained [C05][C22][C43]. It checks metadata without enumerating siblings or opening any of the 407 input contents. The imported identity projection is never invoked by this path [C22][C24][C43][C47][C48][C49]. The administrative receipt reads and the request for the three bound tables are additional to the metadata checks [C19][C43].
- Failure timing. A missing entry, permission or mapping failure, alias, incomplete count, key mismatch or any changed field of the seven-field fingerprint including st_dev after reboot prevents the method from returning a state [C22][C23][C43]. The bridge verifies it again before deriving the 100 five-field descriptors [C20][C21]. These errors propagate before the stage grant, resource check, directory, START and worker invocation. The later stage HOLD writer does not cover this early failure. The outer caller must preserve the failure and stop without retry [C02][C05][C19][C43].
- Invocation count. Each call reaching controller.py line 72 performs a fresh metadata pass, including calls that later return queued. This also precedes the pair check of the previous prediction. A queued return consumes no stage. The method neither polls nor caches [C19][C43]. This review grants no additional access [C02][C05][N01].

No host connection, real metadata collection, private input access, candidate execution, issuance or modification of the original job occurred [N01].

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
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\STARTED_A02.md | 4069e89bdddaee77c0cb2d86108fdac033ce9dc122a1cbaba453837a68b6d8bf
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9525_10.4.42.241\stdout.txt | 68871e32df252eecaa26ca6227d20f3ba7d671bb6675753d620c04e02971125f
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\DESCRIPTOR.tsv | d43d41b0719a108ae31e8e9537adbbf39a9e3bd0ece5c96faef82d3ebd5b2c7f
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\controller.py | bc916a23d67c1dfea17048779b1e9e6dcbd850685fdd7d7ac9236fb3df1ad403
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\roles.py | 80e8ab31fc02acda1f045416fca1cb630e44fbbc3ce043e61cffefd3e01f1741
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\descriptor_bridge.py | b1d89eb552dfdaeab727357922aaa38d8478abed8b5362e63f3b77f925416596
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\metadata_only.py | 88fb6714f1d4d21a8631a3830e5588bd1e52dfce378e43f9bef8db1a9c09ac14
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\launch_cpu.py | 2f9fa1230f38d0bd867e560b44a8e29055df14809ce94afe691814511edd806e
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\cpu_origin.py | 415711a75133c7e0a9309f76fe1c0c49501fb25e1a824bdb5cbcc7c887f99bf8
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\ROOTS.tsv | de1128a8f41fe98db3270e5487892eb228cf72044d51369217d21c99a02bcac2
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\IDENTITY241.tsv | 11a159e8ff7cfb1be64f942639c29f665acc766398bf5871e010b2f39ad7dada
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\release02.json | f00cc746f58cbd00e48259875e5d3d5de84b41ee94346cfa34712dde1996b15c
C37 | sha | T5\cl1309_mt_independent_review\REVIEW_MT_CL1308_A02_STATIC.md | f1433dc2a51731829c0d3507815fd7ba46b0b222af4221a43ef2df3459a6aaf1
C38 | sha | T5\cl1309_mt_independent_review\CLAIMS_REVIEW_MT_CL1308_A02_STATIC.txt | aacb54ef75807d0ee055833fdab0243716bf50d0f7c9ef305bc2b65b5af37c3d
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\PACKAGE.tsv | 28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86
C40 | sha | T5\cl1308_keyan10\mtr\IDENTITY241.tsv | 11a159e8ff7cfb1be64f942639c29f665acc766398bf5871e010b2f39ad7dada
C41 | sha | T5\cl1308_keyan10\mtr\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C42 | sha | T5\cl1307_keyan10\mtr\ROOTS.tsv | de1128a8f41fe98db3270e5487892eb228cf72044d51369217d21c99a02bcac2
C43 | sha | T5\cl1309_keyan10\mtr\current_snapshot.py | 345bd47d0b1492722e81f4f3d805cf45154b8b1fccee70d6f4a3e87c82a3e63f
C44 | sha | T5\cl1309_mt_independent_review\DESCRIPTOR_MT_CL1308_A02.md | d5369813014cca22cc07e8c937fb09f4078ab60ae03f44d2f1e8764fe2821391
C45 | sha | T5\cl1309_mt_independent_review\CLAIMS_DESCRIPTOR_MT_CL1308_A02.txt | 5a2fa3d079502fb9596e972ebbf2d159fa354049b6d7cd16ab4794e8db5a0b00
C46 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9524_10.4.42.241\stdout.txt | eafccd279c3db90062eaece12faeda0a57aac9a5a550b21d8d1b3e0e9fbf0fd3
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\origin241.py | 05a63fe7343fee59f023715b4e1430cbdbe59b90962423b5094405ac94dcc3f4
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\history.py | 46f08aba655ade38e6a39cc2286e83158f700137f99fd85875305369dc7c9ccd
C49 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\projection.py | 4e267a98eb37c5c47d52917edc926c6e34726ac0e7de596c47bcb08ad6e505fc
N01 | nocode | Independent technical judgment and limits of observation
```
