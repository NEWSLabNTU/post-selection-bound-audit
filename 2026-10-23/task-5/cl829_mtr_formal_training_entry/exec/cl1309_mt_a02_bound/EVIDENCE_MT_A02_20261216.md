# MT-CL1308-a02 | Bound 241 CPU replacement
Tier 3 - Permanent hold on a01. Stop on failure or uncertainty and preserve the record. No third attempt.
Action: none

CL635 release, research-core, research-analysis, pre-launch-gate and v6 [C10][C11][C12]. Original scope and later recovery r2 lines 14–20 govern [C01][C02][C03][C04][C05][C06]. Effective CPU review and exact source chain [C07][C08][C09]. A01 may have already read input. Preserve that uncertainty without any a01 access [C04][C05][C25].

| Needed by | Evidence | Producer | Deadline | Comparison | Status |
|---|---|---|---|---|---|
| Recovery 14–18 | new owner, recovery and original constraints | owner and review records | before site action | PC and fixed launcher pins | verified [C01][C02][C03][C04][C05][C06][C07][C08][C19] |
| Exclusive placement and resources | #9523 stdout lines 2, 3, 5 including LF | expanded stage and logger | before issue | original executor checks free disk and memory, exclusive device and inode, modes and isolated probe | observed, individual quota unknown [C13][C14][C15] |
| Source stability | original 407 commitments, physical map for 100 registered relocations and 307 unchanged paths | metadata_only and launcher | pre-START and before binds | literal link target, logical and physical inode, no other links, nonempty, effective permissions, uniqueness, same fingerprint | fixed maps and controls, actual verification pending [C19][C20][C23][C24] |
| In-use stability | mounted fingerprint, descriptor identity, byte hashes | worker and reconciliation | before and during use | immutable byte commitments, read-only individual mounts, stable metadata and same-descriptor H5 check | no claim of live equality until verified [C19][C20][C21][C22] |
| Training identity | 100 roots, 48379 scenes, 486484 members, 507 exclusions and independent roster | origin reconciliation and private commit | before closure | reject any missing or duplicate identity and disagreement | private projection and roster retained on success [C21][C22] |
| Acknowledgement | PRECHECK or START, bound worker EXIT, CLOSED, PARENT and absence of HOLD | launcher and observer | during and immediately after execution | collector verifies ordered linkage and counts | require successful status with no failed check [C16][C17][C19] |

DESIGN. The metadata fingerprint is a commitment to the ordered inventory. It does not supply individual descriptors to later stages [C20][N01]. No fallback, score, scientific direction or downstream issuance [C02][C05][N01].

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
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\stage.sh | 6d2a38177ee43770f870396d587f870c8530a673d7a9762f282faa59f3c3b341
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\issue.sh | 2ad2f5c32fd6de4ee8550ef54a082dd6b623232a1473c6004dee4cfe40eaf368
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\collect.sh | 75916483b042a16c77c0b95718602dcf3a7ec7997e52f0b4647228dd347fa4ea
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\call_chain.py | e4ce9853f9f5da602a316ad7cc7abfb59643681a28b52fd7b0b7ad91baf3c20a
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\launch_cpu.py | 2f9fa1230f38d0bd867e560b44a8e29055df14809ce94afe691814511edd806e
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\metadata_only.py | 88fb6714f1d4d21a8631a3830e5588bd1e52dfce378e43f9bef8db1a9c09ac14
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\cpu_origin.py | 415711a75133c7e0a9309f76fe1c0c49501fb25e1a824bdb5cbcc7c887f99bf8
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\origin241.py | 05a63fe7343fee59f023715b4e1430cbdbe59b90962423b5094405ac94dcc3f4
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\PHYSICAL_SCOPE.json | 7039cdc8a1ddb96fc30a9e2b302a56e09506276ae4946890a931aaad6f76a358
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\EXPECTED_SCOPE.json | 25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\REPORT_MT_HOLD.md | 68f86d6ab6f32de4e9b3981f8a7a93f4ff1bddd260cb0632d7a680f80d2869ed
N01 | nocode | Scope, administrative limits and remaining conditions
```
