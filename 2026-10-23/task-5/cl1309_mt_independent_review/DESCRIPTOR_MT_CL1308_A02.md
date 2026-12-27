# MT-CL1308-a02 | Independent review of the descriptor patch
Tier 3 - Keep a01 locked. Hold the affected stage on any mismatch or unverified exit [C01][C02][C04][C05].
Action: none

**Static PASS for reconstructing the 100 H5 descriptors from a complete matching 407-path metadata snapshot. Actual downstream entry remains on HOLD** [C19][C20][C21][C22][C33][N01]. I found no required edit to the projection, reader or CPU package under that condition [C07][C08][C09][C19][C20][C21][N01]. This review grants no authority to acquire metadata or issue a job [C02][C05][N01].

## Version

I checked the original approval and request lines 10–22, recovery r2 lines 14–20, both receipts and the prior reviews [C01][C02][C03][C04][C05][C06][C07][C08][C35][C36][C37][C38]. The local CL635 review used research-core, research-analysis and v6 [C10][C11][C12]. The previous six files and all eight entries of DESCRIPTOR.tsv match their manifests [C15][C16][C17][C33][C34]. I reproduced DESCRIPTOR.diff byte for byte. Four files remain unchanged, controller.py and roles.py changed, and the two additions are descriptor_bridge.py and the diff [C16][C17][C18][C19][C20][C21]. The bound START digest matches the local administrative record at line 3. The package and release hashes match the bound files [C13][C14][C21][C32][C39]. A START record alone cannot establish CPU acceptance [C19][C23].

## Why the reconstruction works

- I recomputed both path maps from the three fixed tables. The 407 logical and 407 physical entries have 307 paths in common. The sole relocation covers the 100 registered identity paths. Both hashes match the CPU constants [C21][C22][C24][C25][C26][C27][C40][C41][C42].
- metadata_only.py lines 27–81 check the mapping and file metadata without opening input contents. The fingerprint hashes seven integers per entry in sorted logical Path order. The fixed key set and order give each row its path identity [C22][C24]. The launcher commits this fingerprint to START and the mounted worker checks it again. The origin handles the content hashes in the original CPU stage [C23][C24].
- descriptor_bridge.py lines 17–47 require the same table bytes, exact path set, regular nonempty files, unique device and inode pairs and full fingerprint equality. Thus the first five fields for each H5 recover device, inode, size, mtime_ns and ctime_ns in exactly the order of stable [C21][C22][C24]. This validates descriptor continuity under the original immutable binding. Metadata does not independently establish a content digest [C02][C24][N01].
- controller.py lines 15–30 and 66–102 check linked origin acceptance, commit the projected digest before stage reservation and require the same prediction request for pairing. The proof payload is designated for the history or pair reader [C19]. roles.py lines 35–47 and 58–75 check the full proof digest at reader setup, then the path and five fields before opening each H5 and the live descriptor before and after use [C20].

## Open integration point

The patch consumes site.existing_metadata_snapshot. It includes no site provider or acquisition operation [C19][C21][C33]. The site must supply a trusted current state with logical Path keys, seven integer fields and the original mapping checks. The bound metadata_only.inspect interface returns the state and counts separately. Only a complete 407-success state can serve this purpose [C05][C19][C21][C22]. A historical cache can still hash correctly after a reboot. It cannot certify the current 407 objects, and the later reader checks only the H5 files it uses [C19][C20][C21][N01]. Any change including st_dev must stop the stage before reservation when the current snapshot is compared. No normalization or substitution is supported [C02][C05][C19][C21][C22].

No server contact, real input or metadata access, candidate execution, issuance or modification of the original task occurred in this review [N01]. The earlier site evidence requirements remain open. No real closure, descriptor capture or runtime outcome is asserted [C33][C35][N01].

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
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\REVIEW_DOWNSTREAM.md | 8fb2bc3d84d7b0a49fde1832d89d938d01149faa2b15161b767486c79f3cc217
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\LOCAL.tsv | dd94ebac541d16f562610dd2392fc2443c0a7ea661a6e7e50ed8db22b3a0fcf5
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\DESCRIPTOR.tsv | d43d41b0719a108ae31e8e9537adbbf39a9e3bd0ece5c96faef82d3ebd5b2c7f
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\DESCRIPTOR.diff | 9be2721a3feedb95abc990fbcc2c6073d2a032feb266eeb53ee7c42f37af5f73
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
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\REVIEW_DESCRIPTOR.md | d04707f3e0869c317bf58cec0171bd7b40730803ae0facf2cefc2892c795c38e
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\CLAIMS_REVIEW_DESCRIPTOR.txt | 4803e748a5db581f97034b90f627d32bf1e7a063c4253f2f820299cf02576369
C35 | sha | T5\cl1309_mt_independent_review\DOWNSTREAM_MT_CL1308_A02.md | 647bef80a5f4132beba78cc09a95e9e7652e8597fa4b86de685f9436f3f7e0b9
C36 | sha | T5\cl1309_mt_independent_review\CLAIMS_DOWNSTREAM_MT_CL1308_A02.txt | 7bc7fe56386dd3a6b177df31a53056fad10d3683b7abcad431cdd3ce07498856
C37 | sha | T5\cl1309_mt_independent_review\REVIEW_MT_CL1308_A02_STATIC.md | f1433dc2a51731829c0d3507815fd7ba46b0b222af4221a43ef2df3459a6aaf1
C38 | sha | T5\cl1309_mt_independent_review\CLAIMS_REVIEW_MT_CL1308_A02_STATIC.txt | aacb54ef75807d0ee055833fdab0243716bf50d0f7c9ef305bc2b65b5af37c3d
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\PACKAGE.tsv | 28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86
C40 | sha | T5\cl1308_keyan10\mtr\IDENTITY241.tsv | 11a159e8ff7cfb1be64f942639c29f665acc766398bf5871e010b2f39ad7dada
C41 | sha | T5\cl1308_keyan10\mtr\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C42 | sha | T5\cl1307_keyan10\mtr\ROOTS.tsv | de1128a8f41fe98db3270e5487892eb228cf72044d51369217d21c99a02bcac2
N01 | nocode | Independent technical assessment and limits of observation
```
