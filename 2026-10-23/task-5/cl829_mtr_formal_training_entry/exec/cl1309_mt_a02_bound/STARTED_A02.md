# MT-CL1308-a02 | 241 CPU origin
Tier 3 - Preserve a01 permanently. Hold on failure or uncertain exit. No third attempt.
Action: none

CL635 release, research-core and research-analysis, v6 [C10][C11][C12]. Original science preserved under the replacement authority at recovery r2 lines 14–20 and the final independent review [C01][C02][C03][C04][C05][C06][C07][C08][C09]. A01 input consumption remains unknown [C27].

The exact stage was placed under the separate a02 inode on 241. Runtime identity checks and no-input isolation passed at #9523. Individual quota unknown [C13][C14][C19]. The reviewed submission returned supervisor PID 223947 at 14:54:07 Taipei, #9524, exit zero for submission [C15][C16][C20][C24][C25].

START at 14:54:08.180306 follows successful 407-item metadata inspection and release recheck [C17][C23]. At 14:54:46 #9525 showed the active worker with 2933321728 storage read bytes and no HOLD or closure [C17][C18][C22]. This counter cannot establish a completed root count or finish time [N01]. The collection command is bound to the same 241 release, PID, device, inode, package and chain, and requires the final linked receipts [C21][C26]. No GPU reservation or later input opening [C20][C23][N01].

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
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9523_10.4.42.241\stdout.txt | bdbcdf02dd488ca2606447f33d3a6d673c2b79216a1b8611d2f16464d5079954
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9523_10.4.42.241\meta.json | 92f0ce9e5177996926a5a90e99d137ac9e1dd43ec13eb6f2c2333ca34b57d096
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9524_10.4.42.241\stdout.txt | eafccd279c3db90062eaece12faeda0a57aac9a5a550b21d8d1b3e0e9fbf0fd3
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9524_10.4.42.241\meta.json | ae032af62af8ab829c573d5d1d664f47ac21e8e304c7ffa8103074f3bd5207c2
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9525_10.4.42.241\stdout.txt | 68871e32df252eecaa26ca6227d20f3ba7d671bb6675753d620c04e02971125f
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9525_10.4.42.241\meta.json | f85df3cd0f26c45248dbb3edc1f070e2f3717cb67dab3a3c1374b3da94e673d6
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\stage.sh | 6d2a38177ee43770f870396d587f870c8530a673d7a9762f282faa59f3c3b341
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\send02.sh | 1b3d45a9f18c54ac6870993ce184f458fe1e6152d43f069ce76123f6f4866160
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\receive02.sh | 8cc26f73475440850ece4c09c99ac627d813d44beafa67ca7702a5dbbb81598c
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\status02.sh | 35d5d31dc66d8b7a3df0bfb1e7b395083ab74f67ea32bc30edb5c52c0462e3e7
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\launch_cpu.py | 2f9fa1230f38d0bd867e560b44a8e29055df14809ce94afe691814511edd806e
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\release02.json | f00cc746f58cbd00e48259875e5d3d5de84b41ee94346cfa34712dde1996b15c
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CLAIMS_SEND02.txt | 605557dbd13370048d9dc111723cace3ed0184cdde944cfc31fa5cd7083e7faa
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CLAIMS_RECEIVE02.txt | 507bd0cb954ce39ff85bbbf85794b001b99f7d415741529f2065f0ab4963f28c
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\REPORT_MT_HOLD.md | 68f86d6ab6f32de4e9b3981f8a7a93f4ff1bddd260cb0632d7a680f80d2869ed
N01 | nocode | Scope, administrative limits and remaining conditions
```
