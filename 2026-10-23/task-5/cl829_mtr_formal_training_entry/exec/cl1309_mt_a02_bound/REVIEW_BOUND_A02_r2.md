# MT-CL1308-a02 | Bound CPU replacement for independent delta review
Tier 3 - Preserve a01 permanently. Hold a02 on any failure or uncertain outcome. No third attempt.
Action: none

CL635 release, research-core and research-analysis, v6 [C09][C10][C11]. New owner decision and recovery r2 lines 14–20 govern the 241 replacement [C04][C05][C06]. Preserve the original scientific requirements, process separation and priority [C01][C02][C03]. No connection, placement, metadata check, issuance or real input access in this delivery [N01]. The earlier static verdict covered a different package and withheld issuance [C07][C08][C12][C13]. A01 remains locked with input consumption unknown [C14].

## Exact review target

- Full 22-entry CHAIN.tsv SHA256 1e1e674efbe71329e35135e08e64f2f79c14a1cbf28176683e696491f3431748 [C15]. Its 14-member code/PACKAGE.tsv SHA256 28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86 [C16]. Review changes.diff against the earlier static chain [C12][C13][C17].
- The sole changed code member is launch_cpu.py. It pins OWNER, REQUEST and recovery receipt together with the original decision, scientific request and receipt [C01][C02][C03][C04][C05][C06][C17][C23]. It rejects the old static review and its receipt as release evidence [C07][C08][C23].
- The assembly binds the package in the staging template and expanded stage.sh, verifies every chain item and checks the expanded bytes before materializing issue and collect [C15][C16][C18][C19][C20]. The two templates also require this package, chain and external release digest [C21][C22]. The issue supervisor and collector remain in the review target [C20][C21][C22].
- No change to the original 407 logical names and digests. The sole historical relocation affects the 100 identity paths, preserving 307 other names [C24][C26][C27][C28][C29]. Inspect metadata under the verified release after the no-input isolation probe and before START. Reject any unapproved link, alias, path, missing input or permission error. Bind physical objects read-only under their original logical names and verify mounted identities before reconciliation [C23][C24][C25].
- Require linked completion and actual exit evidence before accepting a roster [C22][C23][C25]. Recovery r2 line 20 conditions the downstream rebind on successful acceptance and retains the original budget [C02][C05]. The separate local downstream supplement is outside the CPU package [C02][C05][C30].

## Runtime values deliberately absent

The independent delta verdict and receipt must cover this chain. They do not exist at assembly time [C07][C08][C20][C23][N01]. Before any site action the original executor checks them against the exact bytes [C05][N01]. The runtime release binds the two review digests, chain, package, decisions, scope, resource and isolation evidence, exclusive placement, stability controls and expiry [C20][C21][C23]. The supervisor PID is returned at submission [C21]. The only later template substitutions are canonical release bytes and the verified arguments for package, release, device, inode, PID when collecting, and chain [C20][C21][C22]. No self-issued verdict or blank authorization is included [N01]. The exact materialized commands require a separate digest check against those actual values [C20][N01].

```claims
C01 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C02 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C03 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C04 | sha | T5\cl1309_keyan10\OWNER_MT_A02_CL1309.txt | 0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b
C05 | sha | T5\cl1309_keyan10\REQUEST_MT_RECOVERY_CL1309_r2.md | b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7
C06 | sha | T5\cl1309_keyan10\CLAIMS_REQUEST_MT_RECOVERY_CL1309_r2.txt | 23542887e7561970ad1a388a9e126511125db7d520ce424cfa1e16a6c52bc4b0
C07 | sha | T5\cl1309_mt_independent_review\REVIEW_MT_CL1308_A02_STATIC.md | f1433dc2a51731829c0d3507815fd7ba46b0b222af4221a43ef2df3459a6aaf1
C08 | sha | T5\cl1309_mt_independent_review\CLAIMS_REVIEW_MT_CL1308_A02_STATIC.txt | aacb54ef75807d0ee055833fdab0243716bf50d0f7c9ef305bc2b65b5af37c3d
C09 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C10 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C11 | sha | T5\cl634_replay_case_e2\SKILLS\pre-launch-gate.md | 7547992648e6fe18053c54ddb4039ba8012a07c84c31984b2b6a8e5ce6ec6b74
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\CHAIN.tsv | 97441f9d1cca3451a9dd8745b2f492aec61b8cd693e02eddf718df1429008079
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\PACKAGE.tsv | a15ac82c86900fdf2607a2ee2e7fc9b8267e2bf668a680d885e37f9fbfd4ed66
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\REPORT_MT_HOLD.md | 68f86d6ab6f32de4e9b3981f8a7a93f4ff1bddd260cb0632d7a680f80d2869ed
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CHAIN.tsv | 1e1e674efbe71329e35135e08e64f2f79c14a1cbf28176683e696491f3431748
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\PACKAGE.tsv | 28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\changes.diff | 8ed766be47c7dab23bd3eea1fca30bad0c814c22958eaadaf2042de54236a978
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\stage.template | 6264f861af73ea2e25c5d79f12f0569d9bf2e4d17c63037ce160dda3c80c4da8
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\stage.sh | 6d2a38177ee43770f870396d587f870c8530a673d7a9762f282faa59f3c3b341
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\call_chain.py | e4ce9853f9f5da602a316ad7cc7abfb59643681a28b52fd7b0b7ad91baf3c20a
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\issue.sh | 2ad2f5c32fd6de4ee8550ef54a082dd6b623232a1473c6004dee4cfe40eaf368
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\collect.sh | 75916483b042a16c77c0b95718602dcf3a7ec7997e52f0b4647228dd347fa4ea
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\launch_cpu.py | 2f9fa1230f38d0bd867e560b44a8e29055df14809ce94afe691814511edd806e
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\metadata_only.py | 88fb6714f1d4d21a8631a3830e5588bd1e52dfce378e43f9bef8db1a9c09ac14
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\cpu_origin.py | 415711a75133c7e0a9309f76fe1c0c49501fb25e1a824bdb5cbcc7c887f99bf8
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\PHYSICAL_SCOPE.json | 7039cdc8a1ddb96fc30a9e2b302a56e09506276ae4946890a931aaad6f76a358
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\EXPECTED_SCOPE.json | 25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\MIGRATION_COMPLETION_SUMMARY.json | 9048bf53b03a410478f4195ed33c0d938061f1db428bc190f316e10999b96326
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\completion_readback\COMPLETION_READBACK.json | 1eca843df879848b7a6603bbf123865b1d54896b471bbeb08623eda2ef349d7d
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\REVIEW_DOWNSTREAM.md | 8fb2bc3d84d7b0a49fde1832d89d938d01149faa2b15161b767486c79f3cc217
N01 | nocode | Scope, administrative limits and remaining conditions
```
