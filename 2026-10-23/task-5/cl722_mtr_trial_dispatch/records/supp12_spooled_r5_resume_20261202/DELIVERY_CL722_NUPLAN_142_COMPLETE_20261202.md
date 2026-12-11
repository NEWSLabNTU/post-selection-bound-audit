# CL722 nuPlan training-input landing on 142

Tier 1 - The verified physical-path table binds a later training dispatch to the certified source products.
Action: none

## Landing

At 2026-12-02T23:02:01+08:00, 142 read-back confirmed **20 batches and 60 files**, totaling **306,985,329,597 B**. All file sizes and SHA-256 digests agree with the original 243 certificates. The path table gives each actual 142 path, byte count, file digest, batch receipt digest and receipt time for CL829 [C01][C02][C03][C04][C05][C18].

## Continuation and recovery

The bound third Wayformer seed's normal completion preceded the r3 continuation. r3 accepted batch 0012. r4 accepted batches 0013–0016 with the user-cleared 32 MiB/s ceiling. Repeated short streams, timeouts and orphaned receivers interrupted batch 0017. The historical ledgers and first r5 error retain those failures [C11][C12][C15][C16][C17][C20][C21][C22][C23].

The user-cleared r5 controller cached a complete source range locally before sending it to 142 and bounded its remote calls. After another disconnection, the first r5 run exited with its 128 MiB cache intact. Both endpoints were quiet before the identical controller resumed at 2026-12-02T17:58:57.1149435+08:00. The cache was copied and its SHA-256 compared. The attempted local hardlink had returned WinError 5, and exclusive byte copying succeeded. Previously certified ranges and old partial receiver objects were preserved [C06][C07][C08][C09][C10][C12][C13][C14][C19].

The final run accepted batches 0017–0020. Source-to-PC and PC-to-142 transport was serial in r5. The configured ceiling remained **32 MiB/s**. The r4/r5 ledgers together contain 970 accepted range receipts, 1,940 assembly/read-back windows and 9 transport retry events. The receiver recorded normal-completion mode for those verification windows [C01][C05][C09][C10][C11][C21][C22][C23].

## Evidence scope

The final read-back inspected completion certificates, physical file identities and sizes. Actual range and whole-file digests were computed by the transfer/assembly/read-back entries and matched the original source digests. The final local join compares all sixty entries across the source manifest, receiver certificates and terminal controller ledger. The archived requests and historical ledgers retain process observations, authorized signal targets and intermediate failures [C02][C03][C04][C05][C18][C19].

| Claim | Artifact | Supports |
| --- | --- | --- |
| C01 | [nuplan_final_summary.json](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/nuplan_final_summary.json>) | Final reconciled file and batch counts [C01] |
| C02 | [nuplan_final_142_paths.tsv](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/nuplan_final_142_paths.tsv>) | The sixty physical paths and source digests for CL829 [C02] |
| C03 | [142_final_r4_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/142_final_r4_stdout.txt>) | Final 142 completion certificate and file metadata read-back [C03] |
| C04 | [243_r2_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp07_20261201/243_r2_stdout.txt>) | Original 243 source manifests [C04] |
| C05 | [relay_resume_r5_events.jsonl](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/relay_resume_r5_events.jsonl>) | Final accepted batches, receiver identity and terminal marker [C05] |
| C06 | [nuplan_r5_launch.json](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/nuplan_r5_launch.json>) | Successful final launch identity [C06] |
| C07 | [cache_reuse_record.json](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/cache_reuse_record.json>) | 128 MiB source cache copied and SHA-256 compared on reconnect [C07] |
| C08 | [PROPOSAL_CL722_R5_SPOOLED_RELAY.md](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_20261202/PROPOSAL_CL722_R5_SPOOLED_RELAY.md>) | r5 cached transport and bounded receiver entry [C08] |
| C09 | [relay_pc_r5.py](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/relay_pc_r5.py>) | Executed local controller [C09] |
| C10 | [relay_receipt_142_r4.py](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/relay_receipt_142_r4.py>) | Bound remote receiver [C10] |
| C11 | [relay_resume_r5_events.jsonl](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_20261202/relay_resume_r5_events.jsonl>) | First r5 transfer receipts and retries [C11] |
| C12 | [nuplan_r5.stderr.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_20261202/nuplan_r5.stderr.txt>) | First r5 interrupted receiver timeout [C12] |
| C13 | [142_r5_evening_reconnect_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_20261202/142_r5_evening_reconnect_stdout.txt>) | 49 existing ranges and quiet 142 before the final restart [C13] |
| C14 | [243_r5_evening_reconnect_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_20261202/243_r5_evening_reconnect_stdout.txt>) | 243 source identity and quiet sender before restart [C14] |
| C15 | [SUPPLEMENT_12_CL722_R3_RELEASE.md](<D:/Codex/2026-10-23/task-5/cl858_handoff_wayformer_review_4/gate_cl722_s11/SUPPLEMENT_12_CL722_R3_RELEASE.md>) | Original scope, source population and normal-completion gate [C15] |
| C16 | [PROPOSAL_CL722_NUPLAN_32MIB_R4.md](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_20261202/PROPOSAL_CL722_NUPLAN_32MIB_R4.md>) | Bound 32 MiB/s r4 speed proposal [C16] |
| C17 | [142_supp12_requested_resume_mark_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/142_supp12_requested_resume_mark_stdout.txt>) | Bound Wayformer normal completion before any data continuation [C17] |
| C18 | [validate_landing.py](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/validate_landing.py>) | Source, completion receipt and physical-path reconciliation [C18] |
| C19 | [command_scope.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_spooled_r5_resume_20261202/command_scope.txt>) | Execution record and residual evidence scope [C19] |
| C20 | [relay_resume_r3_events.jsonl](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/relay_resume_r3_events.jsonl>) | r3 historical continuation ledger [C20] |
| C21 | [relay_resume_r4_events.jsonl](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_20261202/relay_resume_r4_events.jsonl>) | r4-first historical continuation ledger [C21] |
| C22 | [relay_resume_r4_events.jsonl](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_reconnect_20261202/relay_resume_r4_events.jsonl>) | r4-reconnect historical continuation ledger [C22] |
| C23 | [relay_resume_r4_events.jsonl](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp12_fast_batch17_retry_20261202/relay_resume_r4_events.jsonl>) | r4-retry historical continuation ledger [C23] |

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_resume_20261202\nuplan_final_summary.json | c349759fa22506b2196958b1dccd9143d7b5b35c99dcb5b8ed9ca62da198f6eb
C02 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_resume_20261202\nuplan_final_142_paths.tsv | 620791695c5cd70b2564fbc6bc7d91cf61fdd1bf2168cab0a0ff76caf6e17948
C03 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_resume_20261202\142_final_r4_stdout.txt | a2eb6b8e757a30d679396b6e3bb5487aeb4f4f61e6a5643ca4a9bd47735a5440
C04 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\243_r2_stdout.txt | a161fca59da8fed9c842325a7c41ed65a7a67ec5b05554549fcc650c5f17f42f
C05 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_resume_20261202\relay_resume_r5_events.jsonl | 8aabfe828fae7a632e5280bf3df43d3ae30668f6c2e53a68bd5c11e0e2af56fa
C06 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_resume_20261202\nuplan_r5_launch.json | 705b4fc157084059fe9c3350b457cfde65576c3144eb3e6538863f9196e59fa8
C07 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_resume_20261202\cache_reuse_record.json | e628da8dd60a5fa6bb5fbec8d012e4249c0c9a3702057d6a642862ed85c6f2dd
C08 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_20261202\PROPOSAL_CL722_R5_SPOOLED_RELAY.md | ba981a4389e431c40c82701f940e640d853fc75e278637791e4347e4dc370b0d
C09 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_resume_20261202\relay_pc_r5.py | 3025f2da65f01b6cfcf5b85aa141c9391bf56782e419582403ec132b07b3b0bc
C10 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_resume_20261202\relay_receipt_142_r4.py | fabce2b24b5bf2fce7158df718a9c36f897c93e4f2b2443b269a382bceae0e93
C11 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_20261202\relay_resume_r5_events.jsonl | 61d36a7a1d92e8b188c3464dd151ee88a08efafc1f8fe149c218588a5878eb05
C12 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_20261202\nuplan_r5.stderr.txt | 928a2c2f46b73eff2441d8613b3db35a4efed0e3101b15fd78bed6bbb42289f5
C13 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\142_r5_evening_reconnect_stdout.txt | e4962fdcfc2551b9e658aa23d9612cc16b624c750d0a5cc1aac3cb4c39b856c4
C14 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\243_r5_evening_reconnect_stdout.txt | db034bdb5fe091629f952a01a9294b8b4d400f95ab80ee1b6d93f37f89d41959
C15 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl722_s11\SUPPLEMENT_12_CL722_R3_RELEASE.md | 8be987fec36cc2ad3b4d52a6311a07cfaa810126e4a8aa7c38e0da09c7200994
C16 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\PROPOSAL_CL722_NUPLAN_32MIB_R4.md | 60a0a54b9e1b4a8469ace4a40459f36c06f196d7c442e4b5762b458b7e8235ff
C17 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\142_supp12_requested_resume_mark_stdout.txt | 93b7481a9196bcd59ff21bcee2efa2923153e7ccc75fa08d9e354136643d0bcf
C18 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_resume_20261202\validate_landing.py | 1e3e8b90185524b22e027a422778d5829f6333beb9a87853db0c6d68d33a3d5a
C19 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_spooled_r5_resume_20261202\command_scope.txt | 22005a849a6aa4d724304ae16dea660148203b9ef4150986f23726da7350bff1
C20 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\relay_resume_r3_events.jsonl | 64c90d84807603a3e247a8015baa5c543f1ffe02e4ac572453de797eb0e4d580
C21 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_20261202\relay_resume_r4_events.jsonl | 5092d5ac05c5408275c999f27cba1e186cf87112587699ad8643929be5738e55
C22 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_reconnect_20261202\relay_resume_r4_events.jsonl | e38459dcf296ae46ae6d2d035020224f7d316ab170699d1aef3907e62b10581b
C23 | sha | T5\cl722_mtr_trial_dispatch\records\supp12_fast_batch17_retry_20261202\relay_resume_r4_events.jsonl | f90818f8535472e0568e439df02cfb8ed97f1d5d6a1eda8feac8316a2c71e716
```
