# CL1249 | Owner decision on NDPNet WOMD 08 and existing 243 checks [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 11:35 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

Owner instructions as received in 科研（9）, message 01a277bc-8151-7cf3-babb-88618a19c919. Source file C01 preserves the original words. This records a scheduling decision only [C01][C02][C03].

- Keep the existing 08 ledger on GPU0 host 243 as the reference. Do not launch positive amplitude. No combining predictions from different hosts, no change of settings, registration, comparison or tolerance. No additional scientific access [C01][C02][C12][C13][N01].
- The live N1 order lists 06, 07 and 08. The existing N2 switch and release cover 06 only. At host time 11:17:49 N1 was at 30/48 on 06 and 06 N2 had zero complete shards. Retain the existing automatic switch. Do not start a second copy or infer 08 approval from the 06 job [C04][C05][C06][C07][C09][C10][C11][C14][C15].
- For the approved 06 zero N2, use the existing per-action check already in the job. Report identity, ordered key coverage and any nonzero first-30 coordinate or score difference or nonmatching top index from the existing receipts. The 60-frame maximum is additional information. If any registered field differs, stop scientific interpretation and report. Do not infer bit equality from a floating-point zero count. If the available receipts cannot establish equality, mark it unverified. Do not change or stop the approved computation. A new 08 N2 job still needs its own package review [C01][C02][C07][C08][C09][C11][C12][C13][N01].
- This record authorizes no new access, deployment, polling job, extra forward, data movement or deletion. No inference from the result of one seed to any other seed [C01][C02][N01].

```claims
C01 | sha | T5\cl1249_ndpnet08_host_placement\OWNER_CL1249.txt | 1d16c7b80195299f6cb5677260fb5e473dea2051db72fb53f4db249c4e0d097f
C02 | sha | T5\cl1249_ndpnet08_host_placement\ADVICE_CL1249_NDPNET_WOMD08_HOST_r2.md | 36130c7eca1ba1ae8879c17bd2a3f5c1819cf858260a34c0ec76404d6b11ecfc
C03 | sha | T5\cl1249_ndpnet08_host_placement\CLAIMS_ADVICE_CL1249_NDPNET_WOMD08_HOST_r2.txt | 19a89bc58c4787fa47cad89c29293a62416073e1d52893855ce4937e67845524
C04 | sha | T5\cl1249_ndpnet08_host_placement\queue243.sh | 3284a68e505cc96eb4ad2857c7745ea72bb6af7be6946c908eb66508da5d2804
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9351_10.4.42.243\stdout.txt | e6c44483ea8510dd4e88c0f5efb0e87a175a7e65b84aabef85d8c81d745ed55a
C06 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\config_N1_02.json | 17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\config_N2_06.json | 90931def7626e7acc7b8e16e4da51a538d27f113c6f231b22058b61ee76edc74
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\switch_n2_06.sh | c9eee9ec911438119868dfe3567a9922a98f8402a8e1738e632000c74a21ced3
C11 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\APPROVAL_CL1199_NDPNET_07_N1_118_AND_06_N2_243_BY_SHA.md | 76376b921e11dd163f0321f88a66b793a8fbac9c0c29cc2c14aba7fc0dba5a2c
C12 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C13 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9351_10.4.42.243\meta.json | 54d70dae7415e4fb9947e3e6b5f25b5eb83839fcd7328b513fc79f8b3391f89c
C15 | sha | T5\cl1249_ndpnet08_host_placement\QUEUE243_ESTIMATE_r2.txt | 5e5ae1c370918f863a1c6e12c60aa5446fe60e8be0cba72fbce67cb9aade04cc
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
