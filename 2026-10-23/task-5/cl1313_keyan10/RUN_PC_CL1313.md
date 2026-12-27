# CL1313 · Wayformer artificial control
Tier 1 - A misbound input invalidates this one diagnostic. Preserve the attempt and report the discrepancy.
Action: run pc_once.py [C01]

Owner permits one local CPU call WF-PC-CL1313-a01 under lines 13–19. No network, experiment data, labels, training files, other model or GPU. [C02][C04]
Research-core CL635. Use python -IB on the approved synthetic runner. Arguments in order are the verified runner, owner and review digests. The coordinator compares the review and manifest before invocation. [C01][C02][C03][C05]
Check the null, planted and grouped permutation arms using independently fitted discrete choices and eight paired quantities. Retain all results without adjustment. [C06][C07][C08][C09][C10]
Write once in cl1313_keyan10/WF-PC-CL1313-a01. Keep administrative stdout, stderr and the outer exit under work. No repeat on error. This is a diagnostic only. [C01][C04]

```claims
C01 | exec | T5\cl1313_keyan10\wf\pc_once.py | 329af29334e8482fbec2f15eb3bf785947f5fd7e4b445dee5b77cd285e9a3bff
C02 | sha | T5\cl1313_keyan10\OWNER_PC.txt | 82f680055889b5785b68e5ffa8b48099fcb95310d8f34aadbd79f2f8bf35d7b5
C03 | sha | T5\cl1313_keyan10\work\review_pc.txt | a21ce47714cb2d09ae05a91547a5fd33face6cca58e8dad34962107aad734578
C04 | sha | T5\cl1313_keyan10\REQUEST_WF_CL1313.md | 4e561176eb8240fd0c3ab438a10033db3c8c60522c21622b130afa0e281f4bfa
C05 | sha | T5\cl1313_keyan10\wf\SOURCE.tsv | 8b6eec20822e9c72ce5476bc68ac1c0063fbf07daef1c8c0c0b16b68b4dd3b50
C06 | sha | T5\cl1313_keyan10\work\wf_review.txt | 1aede6cddfcb021ead465e97f988bda44466c1ff8b8bd39ca647309c9a5eba3c
C07 | sha | T5\cl1313_keyan10\wf\ingress_r3.py | ed0c07e0ffd2714503b7f9a2905e1172c020ef400ee61629b824d2859c3f7672
C08 | sha | T5\cl1312_keyan10\wf\artificial_r2.py | 01f4fdf5489afd41f651dd232cfa00c7bb5d824091806cf495a7913fcc736020
C09 | sha | T5\cl1312_keyan10\wf\positive_r2.py | cd6e815d773d8385da77b9ca17853cd3c6f0c39c72c65692359c672d71abba26
C10 | sha | T5\cl1311_keyan10\reading\r2\same_pass.py | ca6a1f34fb8b3013810d8f97f00fc6869f155dfa15fc606d237bd7f9b920cf21
```
