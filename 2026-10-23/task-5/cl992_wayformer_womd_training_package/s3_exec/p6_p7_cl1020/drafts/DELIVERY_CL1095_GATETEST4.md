# CL1095 sent; CL1063 return (b): seed 06's chain is complete, seed 07's later chain runs [C01][C02]

Tier 1 - if this is wrong a re-arm program stands on a wrong chain; recovered by: its records on 241, where every move is a rename that keeps the files.
Action: none

Written 2026-12-13 19:48, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under release CL1095 r2 [C01] and release CL1063 section on seed 07's later step [C02], skills release `T5\cl635_skills_release_active`, reviewer tools v6.

**Result.** Both scripts were sent once each on the owner's own word, 06 first, then 07 [N01]. Seed 06's chain had already completed at 19:42:06 without a failure [C03], so its re-arm program found nothing to do and ended by itself [C04]. Seed 07's later chain started at 19:42:38 [C05] and its re-arm program now watches it [C06].

Nothing here needs a ruling [N01].

## 1 The two sends, 12-13

| Script | Sent | What it did |
|---|---|---|
| seed 06, 84d28a54… [C07] | 19:46:16 | read the chain's release of 12 segments, then `chain complete`, `rearms` 0, status completed [C04] |
| seed 07, d628104f… [C08] | 19:46:34 | armed as pid 3674238 [C09]; read the release of 11 segments [C10]; no exit record at 19:46:55 [C06] |

- **A first try at 18:24 did not reach 241:** the connection timed out before any byte of the script was passed [C11]. 241 could not be reached from the PC until 19:45 [N01].
- **Order of events:** I read 241 before sending; both target folders were absent [C12][C13].
- Seed 06's script was sent although its chain was complete: the owner's word named both, and the program reads the records and ends in that case [N01].
- No re-arm has happened, so there are no `failed` or `moved_aside` events to hand in [N01].

## 2 CL1063 return (b)

| Item | Value |
|---|---|
| `threshold` event | 19:42:07.574; min_free_mib 22,944 = peak 23,093,837,824 bytes with context 652 and margin 256 [C14] |
| Placed release `RELEASE_P7_S07_LATER.json` | 38037683…, read from the file; in full in the claim [C15]; the same in the step's end event [C16] |
| Launch | 19:42:38, 32,129 MiB free, no compute process on the card [C05] |
| First `segment_start` | number 0, zero gates, output `sets/s07_zero_gates`, 19:42:38 [C17] |

The card stood free for 32 seconds between the two chains [N02].

## 3 Seed 06's chain

- The chain ended completed, the last segment with return code 0 and a seal [C03][C18]. With the separate reference there are 13 sealed folders, mode 444; their digests are in the raw text [C19].
- The last two sets took 3,431 and 4,731 seconds [C20][C21]; numbers 6 to 9 between 2,796 and 3,711 [C22][C23]. I did not look for the reason of the longest one [N01].

## 4 What comes now

- **Seed 07:** zero gates, then ten positive sets. At seed 06's 47 to 79 minutes per set they end on 12-14 between about 04:00 and 09:30 [N02].
- **A failure overnight:** the program goes on only for lack of memory beside another user's process, at most twice for one segment [C28][C29]. For anything else it stops and I report; no rerun and no skipping [N01].
- **Disk:** 219.5 GB free at 19:46 [C24].
- The PC reads the status every 30 minutes until 09:30, if the network holds; the chain and the re-arm program run in 241's tmux and do not depend on it [N01].

## 5 Raw text

`records\READ_BEFORE_CL1095_241_r2.txt` [C25], `records\SEND_CL1095_S06_console_r2.txt` [C26], `records\SEND_CL1095_S07_console.txt` [C27], `records\READ_AFTER_CL1095_241.txt` [C19].

```claims
C01 | sha | T5\cl1095_release_cl1064_chain_rearm_wfwomd\RELEASE_CL1095_WFWOMD_CHAIN_REARM_r2.md | a5714ad4fa3884066e9d4610c20676dac89d916f025065c4dd9b16201ef9516d
C02 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\RELEASE_CL1063_WFWOMD_LET_GO_AND_LATER.md | 01d4b7b79bcb0e7d22023d14f2fa6cd3af792a9b3e33da93f278a6502dee5480
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 19 | contains ""status": "completed", "time": "2026-12-13T19:42:06+08:00""
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_CL1095_S06_console_r2.txt | 39 | contains ""rearms": 0, "result": "chain complete", "status": "completed""
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 30 | contains ""compute_pids": [], "free_mib": 32129, "ours": []}, "segments": 11, "time": "2026-12-13T19:42:38+08:00""
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_CL1095_241.txt | 16 | contains "exit: none"
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1064\s06_chain\step_rearm_chain_241.sh | 84d28a54cac9ae475c833e453590b2cf85627ddff50028891a6b1a4cd7faaee3
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1064\s07_chain\step_rearm_chain_241.sh | d628104f9c804ac722882eaa5e491ea0287f44a87d88ec43afb17de0bc79f6a5
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_CL1095_S07_console.txt | 35 | contains ""pid": 3674238"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_CL1095_S07_console.txt | 37 | contains ""segments": 11, "time": "2026-12-13T19:46:34.288+08:00""
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_CL1095_S06_console.txt | 1 | contains "Connection timed out"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 34 | contains "ABSENT"
C13 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 7a9f72f0a911d65fdc4bcd422fcc883586962f29b72bb6ee2bf71671de62bd2b
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 22 | contains ""min_free_mib": 22944, "peak_reserved_bytes": 23093837824"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_CL1095_241.txt | 40 | contains "380376834d1bd766e069eccf065c52a04ed5685905fc67c948f0dcc7ec7148e1"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 27 | contains "380376834d1bd766e069eccf065c52a04ed5685905fc67c948f0dcc7ec7148e1"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 31 | contains "sets/s07_zero_gates"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 16 | contains ""rc": 0, "sealed": true"
C19 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_CL1095_241.txt | 418a0b93e7694433d95880e905b7c2e3cc9af25b2c3410f5599b57e348bad5aa
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 14 | contains ""wall_seconds": 3431.4"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 16 | contains ""wall_seconds": 4730.9"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 6 | contains ""wall_seconds": 2796.0"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 12 | contains ""wall_seconds": 3710.8"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_AFTER_CL1095_241.txt | 41 | contains "219455021056"
C25 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_CL1095_241_r2.txt | 7a9f72f0a911d65fdc4bcd422fcc883586962f29b72bb6ee2bf71671de62bd2b
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_CL1095_S06_console_r2.txt | 85fedcb752ce5f497a93dd187a0671688433f08f12fb06194b0d2c5ad882827b
C27 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_CL1095_S07_console.txt | 2fd1aef652eff6a2d1f26b99b686ca5f750e38cdc72e59308fe287469f9e058c
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 23 | contains "LIMIT = 2"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 97 | contains "not started again"
N01 | nocode | my statement on what I did, the owner's word, the network, the rules in force or what I did not look at
N02 | nocode | computed from the times quoted, or estimated from seed 06's wall times
```
