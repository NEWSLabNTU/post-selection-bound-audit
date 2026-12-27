# CL1308 Wayformer training table parent r2 · independent follow-up
Tier 3 - A mismatch could spend a reservation or invalidate return acceptance. Preserve the earlier decision for its exact bytes.
Action: none

**PASS for r2.** Both previously identified path errors are resolved in this revision [C013][C014][C015][C016][C017]. No remaining material correction identified in this delta. The earlier parent remains REVISE for its own bytes [C004][C005][C006][C007][C011][C012]. The independent PASS on the table package remains unchanged [C008][C009][C010].

PC static review under cl635_skills_release_active, v6 [C001][C002][C003][C018][C019]. Output is this review and the adjacent verification receipt. No server, real receipts, private records, weights, seals, candidate execution, activation, signature or changes to original work.

## Resolution

- Admission. In contract.py line 79, both remote paths now use as_posix in the original source-then-destination order [C013][C014][C015][C016]. The PC and Linux checks compare the same ordered scope. Exact equality and the single-attempt restriction remain intact [C014]. The local collector log path remains native to the PC [C013][C015].
- Return. In pc.py lines 121–122, the PC builds argv element 3 with as_posix [C013][C014]. It matches the Linux supervisor.py lines 158–160 and the interface [C015][C016]. Both the full argument list and its digest are still checked [C014].
- Independent check. I compared the three literal paths with PureWindowsPath and PurePosixPath and reconstructed the argument encoding with a fixed placeholder in place of a real claim. The revised ordered scope and argument digest match across platforms. Native Windows separators, reversed scope or a changed child path still differ. No candidate was imported or run [C013][C014][C015][C016].
- Packaging. I reproduced CHANGES.diff byte for byte from the two review archives. The changed sources are contract.py and pc.py [C004][C013][C014]. In the deployed archive only contract.py and FILES.json changed [C006][C016]. All nine manifest members, the entry digest, the invocation manifest argument and the six previously reviewed table members agree [C010][C013][C015][C016][C017]. The shell, supervisor, receipt order, isolation, closure checks and exit checks are unchanged [C004][C006][C013][C016].
- Scope. The operator still authenticates the actual decision, binds the r2 hashes and POSIX scope in the record, verifies the deployed bytes and retains the actual shell exit and administrative receipts [C015]. This review attests to the static correction. It makes no finding about live readiness or execution.

## Evidence

```claims
C001 | sha | T5\cl1308_keyan10\OWNER_CONTACT_CL1308.txt | c01d3bc12092d0704e38dd0757e1411f15c9de55286834e935bd21ceb64e145e
C002 | sha | T5\cl1308_keyan10\LOCAL_CL1308_r3.md | f2f604a06f9144e9e1d9b53872a7619b55644d028550d55db1df6c42a692d9a7
C003 | sha | T5\cl1308_keyan10\CLAIMS_LOCAL_CL1308_r3.txt | 71cf26b493bf9df5462589426c2a8943fe7d90a95c2d832ab0e9c6838a3ca797
C004 | sha | T5\cl1308_wf_tables_parent\WF_TABLE_PARENT_REVIEW.zip | 996a7b1c65c357721f3631abbc6187db7f40bb43a8d5bc0acdfb3c9f8388db9e
C005 | sha | T5\cl1308_wf_tables_parent\INTERFACE.json | a0c8ee1c15fc8de82b370c261942b4891de7cad597d214ca838a14090a6a1393
C006 | sha | T5\cl1308_wf_tables_parent\PARENT_ENTRY.zip | 3ba8179730191b9a07306cbb0ed6d9799b1c3580aaac3b3860a27c5ebbbd9ac3
C007 | sha | T5\cl1308_wf_tables_parent\FILES.json | 6202991954e17d1bd9fb7e618d3d5e190dd89d87ecdb41fb0023dd247642e47a
C008 | sha | T5\cl1308_wf_tables_independent_review\REVIEW_WF_TABLE_CL1308_r2.md | 196c1202706d798a740864243a2065cd6a474d132b5cb97c8e555abd088be9d1
C009 | sha | T5\cl1308_wf_tables_independent_review\CLAIMS_REVIEW_WF_TABLE_CL1308_r2.txt | ef80b7e02faa00441211a29ea0ff456b1e0beb20d2bfbb89ff0d6c44ef11f3e2
C010 | sha | T5\cl1308_wf_womd_tables\WF_TABLE_REVIEW_CL1308.zip | d6cb8fde29e2955d939801e844f6c80c084c580181f7204f34be3701e340bfbc
C011 | sha | T5\cl1308_wf_parent_independent_review\REVIEW_WF_PARENT_CL1308.md | 01232bf671df52e90d8f1bda7f129bf0cd94d03bd2afce3b84fe1690e1fa42ad
C012 | sha | T5\cl1308_wf_parent_independent_review\CLAIMS_REVIEW_WF_PARENT_CL1308.txt | d89ba4a6b0c22714c0ac33623e9e85bbf3824d15021d05c9fd3be96e88905364
C013 | sha | T5\cl1308_wf_tables_parent_r2\WF_TABLE_PARENT_REVIEW_r2.zip | 75ca9f084a4ab316901c98ee5dced08d365cc3ea1cffc42eb921162302f87747
C014 | sha | T5\cl1308_wf_tables_parent_r2\CHANGES.diff | 304c9aad4081214a0b26cd103af1cc526d8c44a2e946dd4b753168671adfd03e
C015 | sha | T5\cl1308_wf_tables_parent_r2\INTERFACE.json | 8d5a518028dd070342b16d5d20c9d12cf39dc6146db9bdcba4247aa5fe980155
C016 | sha | T5\cl1308_wf_tables_parent_r2\PARENT_ENTRY.zip | 7eb7d46ee99575e6f51563a2fe0bc2e44ca639984e9b3fb3cf32fb5a58e5e3a7
C017 | sha | T5\cl1308_wf_tables_parent_r2\FILES.json | 3076f5af4cde4bb6f6dbde64a57f5742f9b319b256fe69402dd6acb0788177a4
C018 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C019 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
```
