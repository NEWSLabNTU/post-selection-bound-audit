# CL812 | Seed 20261006 full paired synthetic rehearsal
Tier 1 - A seed mismatch or incomplete pair would invalidate this rehearsal. [C01][C02]
Action: none

Both accepted entries ran on CPU on 241 in /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run. All targets, unlocks and access entries belonged to the private synthetic fixture. Both production gate files were read as bytes on 142 and verified against their individual FINAL_EVIDENCE digests. [C02][C03][C04]

## Input identities

The tables give 12-character prefixes. Each adjacent evidence tag binds the full SHA-256 in the claims appendix.

| Input | SHA-256 |
|---|---|
| Checkpoint | aee1b31ce302 [C13] [C02][C03][C04] |
| Formal INDEX | 0010142df508 [C14] [C02][C03][C04] |
| Certificate INDEX | f695e7267eb4 [C15] [C02][C03][C04] |
| RANK | bed878e8b237 [C16] [C02][C03][C04] |
| B10 | a4f2445a014d [C17] [C02][C03][C04] |
| Formal window set | eca005f9d6fd [C18] [C02][C03][C04] |
| Cache INDEX | 7f5ba0c4f391 [C19] [C02][C03][C04] |
| Matched identities | e20e418b8c7f [C20] [C02][C03][C04] |
| Groups | 9fad0f6727af [C21] [C02][C03][C04] |
| Private targets | cab9885b6e21 [C22] [C02][C03][C04] |
| F3 sources | 56e7527fdb2d [C23] [C02][C03][C04] |
| A1 | 5b9acfa2865f [C24] [C02][C03][C04] |
| F3 | ae8820c4095f [C25] [C02][C03][C04] |
| Packing | 03cc9b95659f [C26] [C02][C03][C04] |
| Disposition | 7facdba8f6e3 [C27] [C02][C03][C04] |

## Execution and comparison

A1, F3 and score each exited 0. A1 matched 795 windows across 40 vehicle days. F3 passed both registered comparisons. The two scoring passes shared the targets from 2,915 single-window reads. [C02]

| Ledger | Windows | Action rows | Residual-flagged rows | Score receipt SHA-256 | Radii |
|---|---:|---:|---:|---|---|
| formal | 2915 | 2563170 | 0 | 509b277baae1 [C28] | passed [C02] |
| certificate | 2915 | 2563170 | 0 | bf6862da4258 [C29] | passed [C02] |

The primary and backup action and window files agreed byte for byte by SHA-256. The recorded sequence was formal_committed, formal_radii_completed, certificate_committed, certificate_f3_committed. [C02]

The source packing comparison recorded 2,563,170 actions, 3 top-1 flips and maximum xy deviation 0.0951819553384599 mm. The paired disposition was settled/include. [C04][C08]

Certificate F3 descriptive comparisons (mm), paired with formal F3. [C02]

| Comparison | Formal mean / upper | Certificate mean / upper |
|---|---|---|
| minade6_vs_k6 | -480.6157543854977 / -435.9508247906133 | -480.61510378118237 / -435.95017416512974 [C02] |
| top1_vs_cv | -667.907419428592 / -593.3075851641711 | -667.9067688242766 / -593.3069481291345 [C02] |

Stage failures: {}. Score receipt statuses: certificate=passed, formal=passed. [C02]

## Transfer and remaining review

The original submission checker resolved relative evidence paths against its default mount. This revision sets the workspace root and binds each table digest to its recorded output. The scoring artifacts are those from the original run. [C02]

The interrupted relay resumed after the first 3,300 verified files were rechecked. The final receiver verified 5,835 ledger and receipt files plus the separate differences file. The PC retained zero ledger payload copies and had 105,680,060,416 free bytes on D at completion. [C05][C06][C07]

The reviewer still needs to update the 06 WALK and EVIDENCE against this run and the production preparation evidence, submit them for independent GPT-side review and record the owner’s release before real access. This rehearsal supplies engineering evidence only. [C01][C09]

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/DISPATCH_S06_FULL_PAIR_SYNTHETIC_20261205.md | 64fcfa50d97c4db2807f2790897d81d76d0adfdab11bb0c3fc6e73214b953b70
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | 98a822e9c3edfe8688a8f7532b2a001aa29227d0ff6e05088ecd209f64373332
C03 | sha | cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json | 1895ae799d500c75665d586f5293ec09aa5ae27a381d367c9f13f95977e210c1
C04 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/PAIR_INPUT_BINDINGS.json | c0d18ea83d2421f579cf30f270bf1137475fe74cdc74a61592b22d7d6170bdcb
C05 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_LOCAL_CLEANUP.json | 60b01838cf69b9bd9d0b791a2aa7597c5dbeb68c990cdcd0873783ee6c690cf3
C06 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_TRANSFER.txt | a04c55fca970195dbb7a57f7de1267733e800b14fd3d7d05948a4c84dc81501d
C07 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_DIFF_VERIFIED.txt | a7ed2b371999412ad5022b4fb70383bdfb1fed5d0d930b99a6e41934233def3e
C08 | sha | cl471_wayformer_training/remote/ssh142_log/2114_10.2.15.142/stdout.txt | ebeeb9cf639b34f7661c799df43aa6c069aafb083583eed8debf90e28f70e468
C09 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/GATE_CL812_DELIVERY_S06.md | 87adfb5248a3fbcb3d2121db9c08cb1c2ddfac1aa2586c2f7679f183afd568fd
C10 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_PLAN.txt | 386ed980b4d58a48e3f383c8c62aeadde240a06bd62096f12fb75873b4be3494
C11 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_BEFORE.json | 84c7584a285228ded149881b4c45dbdeefdbad0cf4499625367e7f7cf7b8ccba
C12 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
C13 | output | cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json | regex aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f | exactly 1
C14 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex 0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95 | exactly 1
C15 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex f695e7267eb4c7720dbfd97dc10a0a4c5b301213e4539f47d09ad240732d2d09 | exactly 1
C16 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex bed878e8b237d03083577d8aa277e9342cb7fd808422adde9b9cc98a4a4b9a67 | exactly 1
C17 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex a4f2445a014dd2e0f3e2fb6b3d795eb9a64f1bbfbc11eb04af6cd5534c948886 | exactly 1
C18 | output | cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json | regex eca005f9d6fd9b929cfe270bb1f6a7319a29314ac4842b4ee4171eed8448e3a6 | exactly 1
C19 | output | cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json | regex 7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d | exactly 1
C20 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35 | exactly 1
C21 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex 9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c | exactly 1
C22 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex cab9885b6e2152723a35862b213f4ef8f15dc361bfea2d34c66e723df94729fb | exactly 1
C23 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex 56e7527fdb2db98f58fb2b1314dccbd59bfa53d8f5ec675986c7ba85ef1a9af9 | exactly 1
C24 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex 5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9 | exactly 1
C25 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex ae8820c4095ff07c28209f99d08e946444fa641c390755dbadc309c622230193 | exactly 1
C26 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex 03cc9b95659f1ae4efc15584fcc43279adaae6676f444515ed39b9c4d37800cf | exactly 1
C27 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex 7facdba8f6e367609ccda6de696aa5540353e8b02f7ee1933c5f3b14d62068b7 | exactly 1
C28 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex 509b277baae16397d97e6a0c0080bc78a40f76b2706dd2e8743406c47fcfc544 | exactly 1
C29 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/DEC05_AUDIT_RESULT.txt | regex bf6862da42585c90c8be2e996c216ba9cc6ebfaeedd8b7b6f83c66a4c8a85c61 | exactly 1
```
