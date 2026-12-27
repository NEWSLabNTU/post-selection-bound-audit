# CL1308 Wayformer training table parent · independent difference review
Tier 3 - A cross-platform mismatch can spend a single reservation or lose acceptance of a completed private run. Hold this parent until corrected.
Action: none

**REVISE** for the parent bytes in [C004][C005][C006][C007]. One material defect at two boundaries. Original table review stands [C008][C009][C010]. PC static review under cl635_skills_release_active, v6 [C001][C002][C003][C018][C019]. No host, actual receipts, archive data, weights, candidate execution, signature, reservation or original job changes. Local output is this review and its verification receipt.

## Required correction before reservation

1. In contract.py lines 12–16 and 79, Path takes the host convention. Windows pc.prepare at lines 87–95 and Linux supervisor.common at lines 57–61 both validate the same scope in the authenticated record. The record and its hash pass unchanged. A slash path fails on the Windows side. A backslash path can pass the PC check and consume its exclusive reservation but fails on 142 before the child starts [C004][C005][C006]. Compare scope against [RECORDS.as_posix(), OUTPUT.as_posix()] and encode the authenticated remote paths in that exact order. Preserve the one-attempt check and exact equality [C004].
2. In pc.py lines 103–104 and 121–122, the return claim precedes the argv comparison. The PC reconstruction uses Windows separators for supervisor.py. Linux wrote the slash form at supervisor.py lines 158–160. Fixing scope alone would still reject a successful return after the private invocation [C004][C006]. Use (ENTRY / 'supervisor.py').as_posix() for that argv element. Keep the exact argv and digest comparisons [C004].

I checked all three remote path literals using the standard library PureWindowsPath and PurePosixPath without importing the candidate. Each native string pair differs and each as_posix pair matches. Keep the collector's local SSH log path native to the PC. Rebind the changed source, manifest, archives, interface and dependent authorization hashes before use. No change to the scientific module or training algorithm follows [C004][C005][C006][C007][C008].

## Other findings within scope

- All four supplied hashes match. The embedded archives and interface match their external copies. All nine manifest members match, including the six original table package members byte for byte [C004][C005][C006][C007][C010].
- The original dispatch, collection scripts, SSH metadata writer and administrative writer agree with pc.py lines 23–57 and contract.py lines 59–72 on receipt layout, raw status, public chunks, administrative bytes and intent reconstruction [C004][C013][C014][C015][C016][C017]. Live values, hard-coded launch evidence and original log contents remain for the authenticated operator to verify [C005][C011][C012].
- The proposed path uses the PC reservation, outer.sh, a supervisor and a single isolated CPU child. The exclusive control directory, runtime checks, claim before private inventory, descriptor checks on closure, suppressed diagnostics and child exit requirement remain present. Missing evidence, nonzero exit or mismatched digests cannot establish acceptance. The intended return comprises the outer status and seven administrative receipts. The operator still authenticates authorizations, deployment and actual shell return outside this package [C004][C005][C006][C011]. No further material correction identified in this difference review.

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
C011 | sha | T5\cl1308_wf_womd_tables\APPLICATION_r2.md | dfdd08e0240efbaca25c6474c73af603eb327c08e407027599d81305bca61f8e
C012 | sha | T5\cl1308_wf_womd_tables\CLAIMS_APPLICATION_r2.txt | 6ba1d77867163f1a3ddda9eadbf3a34b160fbf299efef77f6c7d92b6e411e988
C013 | sha | T5\cl1307_wf_womd_origin\a01\dispatch_once.sh | fff7ed82350baeea4ee778eb6a45dcf776bdbc361f0d61ee25f2bb4838c99ae8
C014 | sha | T5\cl1307_wf_womd_origin\a01\collect.sh | 298528cbe132593873714c56ebae7ca52b630ab4720bb53e000898fb86dd303a
C015 | sha | T5\cl1307_wf_womd_origin\a01\collect.py | 077ce65935b54f8048d5224f2b3124368827715235afd066cc1a233487baf879
C016 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C017 | sha | T5\cl1307_keyan10\wft\submit.py | b05e5de79ea8d81897d0b7b64b3b5934abda23af00039c3fbc354a3fc904f06c
C018 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C019 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
```
