# CL1247 Wayformer WOMD 08 | 241 live inventory [C16]
Tier 1 - An incorrect inventory could delay deployment. Keep activation on hold.
Action: none

Written 2026-12-15 10:20 Taipei for 科研（9） under CL635 and reviewer tools v6 [N01].

The 241 snapshot covers all 95 rows of the final table. Of these, 66 hashes match, 26 files are staged on the PC and absent on 241, one directory needs creation and two existing files lack independent digest baselines. No conflict was observed. No preflight or activation was performed [C01][C02][C03][C17][N01].

- The 07 exit hash is reconstructed from the completion record and the deployed producer's serialization. The 07 release and input gate hashes come from earlier readbacks. The 07 status is completed [C01][C02][C06][C11][C12][C13][C15].
- Row 31 is the fit exit. Its returncode was 0 with the same digest on both reads. The two waiter programs require presence. Row 33 is the executable interpreter resolving to the Python 3 interpreter. Supply the fit producer receipt and 241 environment digest or an explicit disposition of the two observations. No independent baseline was identified in the allowed package records [C01][C02][C04][C14][C15][N01].
- GPU1 had 30365 MiB free with high utilization. The listed tmux session was wf31_cl1019_a01. No 08 conflict appeared. Available bytes were 87631437824 on /mnt/evo and 1546321227776 on /home. The production sets root is absent. Defer creation, placement and post-placement hashes to separate authorization [C02][C16][N01].
- SSH logs 9320 and 9321 record the inventory and return-code read. The first local parser stopped before comparison on a repeated historical line. The corrected copy requires one distinct hash across all matching lines. Both attempts are retained. The fit status projection added returncode after the initial projection gave no status. No payload was opened [C02][C03][C04][C05][C06][C07][C08][C09][C10][C12][N01].

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\live.tsv | 3a0da53a4de0c00b9573bcdc2f9a060cef388b672e6457a9ce8fba831794ae0a
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\live.txt | 1dd50c18d1c876bf6e2cbba445d286cc94b109060b69a6f42bbba84844ce6fcb
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\compare_r2.txt | 04b87bc2168c99231ff18fe213f4486b2b3e7236468736514798f5944515b93f
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\fit_status.txt | b47d8eb9d7687c58f069e4b4fed7e086b208b5f6dc63fbe32d9839ba6567355c
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\inventory.py | de70db746bf81fe30d059311aaaa51aab2aed4a13441dc2fbd8d56d0a10e6a0e
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\inventory_r2.py | 52321f8fcd817295459df122544692e35d0d4bd4c29a2b8e2947b89cebc1cdf1
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\read_241.sh | cfb847bc1607e820cbd4b83bc0ba952ceddc9b2b1a0a3b552c22c7315ca87f5e
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\fit_status.sh | b0e0a958d8911ed27e29ac8b3dd37bec1cbf8dc443b93d2d7f59928778b2e225
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\compare.txt | 534027347cccb352ce3a26a7394afe09610610ca04ecdb38dcb132ed469ce1a5
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\fix.txt | dec5557de50c71ae7b70bfa90525c5fa450542081f760aa95f42346029b87ccd
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | db480c5d3c6338a0e32078b985b2fab1f92b46d4e641ad9e6ecc6145916ac967
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\INPUT_GATES_console.txt | 90e55f3039e372cb9846a159fac3b3b295e1eeeb53562720a2bde9ca39342e33
C13 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_CL1095_241.txt | 418a0b93e7694433d95880e905b7c2e3cc9af25b2c3410f5599b57e348bad5aa
C14 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 896d36d039faaf7c52d8f45928a47bef6b54905231437937b76ea3fb7cb39930
C15 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c
C16 | sha | T5\cl1247_wayformer08_p7_gate\DISPATCH_CL1247_WF08_DEPENDENCY_READ_r2.md | e76529c74ad0c2a3eafde947db40da02206f6a999774564935dd19bc46fb34bb
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\dependencies.tsv | 10b60c73a2e6f51270babe0abb493e594c38654d28228a80bf959de322402d2c
N01 | nocode | Scope, limits and outstanding decisions
```
