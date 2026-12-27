# CL1058 first return, with CL1063 return (a): seed 07's three steps and its later step are on 241 and armed [C01][C02]

Tier 2 - if this is wrong seed 07's main ledger comes late or seed 06's chain stays held; recovered by: the release file held under another name, and a decision of 科研（8）.
Action: none

Written 2026-12-13 14:06, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under release CL1058 r4 section 5 item 1 [C01] and release CL1063 section 5 [C02], skills release `T5\cl635_skills_release_active`, reviewer tools v6. It also holds the lines that gate CL1065 r2 asked for [C03].

**Result.** Seed 07's training ended, its checkpoint landed on 241 [C04][C05], all four conditions held, and the three steps went out in one send at 14:02:28 [C06]. Step 1 moved seed 06's release file aside while segment 7 of seed 06's chain was running [C07]; that segment is not touched by it. Seed 07's later step followed at 14:03:13 [C08]. Nothing of seed 07 had used the card at 14:04 [N01].

Two things for you, neither stops the work: the disk of 241 (section 5) and whether the later chains, which run tonight without anyone, shall get the extended re-arm (section 6).

## 1 P1 and P6 of seed 07

| Item | Value |
|---|---|
| End record on 142 | finished, epoch 150, step 570,150; the checkpoint was hashed there again [C04] |
| Checkpoint digest | 5930d1359f27b6541625049c5e9976e8d7920f320ba7e6016522f439f8fee1bb [C05] |
| Landed on 241 | 33 files, the last call returned 0 at 14:01:42 [C09][C10] |
| Manifest digest | d087f542228786ec213c7b3927be003af102f077f1428df251c1e2a99152325d [C11] |

## 2 The four conditions of CL1058 r4 section 2

| Condition | Result |
|---|---|
| (a) `check_m6.py` on the landed manifest | RESULT PASS 9/9 [C12] |
| (b) steps 1 and 3 byte-identical to the released ones | same digests [C13][C14] |
| (c) the programs packed in step 2 | card_step, handover, make_main_release as released; RESULT PASS 5/5 over (b) and (c) [C15] |
| (d) CPU preflight on 241 | PREFLIGHT_PASS, 8 windows, return code 0 [C16][C17] |

CL1063's rule for the order was looked at before the send: seed 06 has no later step of this kind, its later chain was already running [C18], so there was no threshold event to wait for.

**Digests of the generated files** (`release_cl1058\s07_main_first`): the list is `records\PRE_RUN_SHA_S07_MAIN.txt` [C19]. The main ones:
- step 2: d701c341fb33ae6f0da8e8b21be71acca849b89ea6e4dedc62f08d2cbae013c8 [C20]
- RELEASE_P7_S07.json: dda74c813165378c2e3c11b2ddfc684a7b682e824a495acdeab7baaf36a3fbc9 [C21]
- HANDOVER_CONFIG_S07.json: c5ff00a3a8144146bc34120e7c34a5b83828a2a0f40a1d72c367e96bfdfe5981 [C22]

**Full output of the check tool:**

```
CHECK M6_seed_07_like_seed_06                        PASS []
CHECK code_folders_are_the_released_ones             PASS 
CHECK allocator                                      PASS {'actions': ['expandable_segments:True'], 'reference': ['expandable_segments:True']}
CHECK tool_of_the_hand_over_is_bound                 PASS ['later_waiter', 'p6_manifest', 'p6_manifest_sha256', 'reference', 'release_out', 'seed', 'segment_1_exit', 'site', 'ss', 'tool', 'tool_sha256', 'work']
CHECK n09_M6_another_code_manifest                   PASS ['actions: another code manifest']
CHECK n10_M6_another_batch                           PASS ["reference: parameters differ beyond the seed's own"]
CHECK n11_M6_another_threshold                       PASS ['reference: another threshold']
CHECK n12_M6_another_allocator                       PASS ['actions: another allocator setting']
CHECK n13_M6_checkpoint_of_seed_06                   PASS ["actions: not the seed's own checkpoint, config and manifest"]
RESULT PASS 9/9
```

## 3 The send and the three event files

One connection carried all three scripts (ssh_log #7299); the return codes were 0, 0, 0 [C23][C24][C25]. Console: `records\SEND_S07_MAIN_FIRST_console_LF.txt` [C26]. Step 1 is lines 34-72, step 2 lines 73-118, step 3 lines 119-155 [N02]. At the end of the same send the sessions of steps 2 and 3 were both there [C27][C28], and again at 14:04:00 [C29].

The events as they stood at 14:04:00 (ssh_log #7302) [C30]; state lines before the last one are left out there:

```
== s07_main_first_1_pause
{"config_sha256": "16b9ecf5c238a963d7e06adbeecf2ef080703f6dfaa7c4de03bae9340c0db028", "kind": "armed", "pid": 3567419, "program_sha256": "2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095", "step": "pause", "time": "2026-12-13T14:02:28.551+08:00"}
{"during_segment": 7, "kind": "moved_aside", "last_ended": 6, "release_sha256": "31429a339c74a81c50b648ff48cc02fd06c95e8e80c3a91ed6aa7701424f7a5f", "time": "2026-12-13T14:02:28.557+08:00"}
LAST {"chain_exit": null, "held": false, "kind": "state", "segment_ended": 6, "segment_started": 7, "time": "2026-12-13T14:02:28.560+08:00"}
== s07_main_first_2_start
{"config_sha256": "0d2f6742794da4866318c49ca7348a0bc50953600120311e551d3afdd9b3bc96", "kind": "armed", "pid": 3567463, "program_sha256": "2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095", "step": "start", "time": "2026-12-13T14:02:33.727+08:00"}
LAST {"kind": "state", "step_before": null, "time": "2026-12-13T14:02:33.737+08:00"}
== s07_main_first_3_resume
{"config_sha256": "add326b1c9af78876beded7cacd365428f5dfab1cce63fcf651d3278dd82af30", "kind": "armed", "pid": 3567567, "program_sha256": "2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095", "step": "resume", "time": "2026-12-13T14:02:38.859+08:00"}
LAST {"kind": "state", "step_before": null, "time": "2026-12-13T14:02:38.868+08:00"}
== s07_noise_from_ledger
{"config_sha256": "4eb5f4a67fbc21fd9df9ef084eac20b42130e9963997775a0079875e6e9c694f", "kind": "armed", "pid": 3567936, "program_sha256": "2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095", "step": "later", "time": "2026-12-13T14:03:14.118+08:00"}
LAST {"chain_before": null, "kind": "state", "main_step": null, "others_at_work": null, "time": "2026-12-13T14:03:14.128+08:00"}
```

I look again before segment 1 ends that step 3 is there: a reading every 5 minutes until 14:35, then every 30 minutes. It returns at once if a step, a waiter or the hand-over ends in any state but completed, a FAILED file appears, or step 3's session is gone [N01].

## 4 Seed 07's later step (CL1063 sections 3 and 5 (a))

| Condition | Result |
|---|---|
| `check_z.py` on the landed manifest | RESULT PASS 11/11 [C31] |
| Packed card_step, later_step, handover, make_later_release | as released, RESULT PASS 4/4 [C32] |
| Chain before | waiter_s06_later [C33] |
| Seed 07's three steps sent before it | yes [C06][C08] |

- Digests: step_later_241.sh 044450e4026134dc1aa73530ea9bd128930ecb9c9da6cd2b15e91d4624f3a304 [C34]; STEP_LATER.json 4eb5f4a67fbc21fd9df9ef084eac20b42130e9963997775a0079875e6e9c694f [C35].
- Console: `records\SEND_S07_LATER_console_LF.txt` (ssh_log #7300) [C36], return code 0 [C37]. Its events are the last block in section 3.

Full output of the check tool:

```
CHECK Z1_seed_07_like_seed_06                        PASS []
CHECK Z1_setting_is_the_released_one                 PASS {'expandable_segments:True'}
CHECK step_config_like_the_hand_over_of_seed_06      PASS context_mib margin_mib fit_exit input_gates input_gates_code_sha256 max_polls
CHECK step_config_binds_tool_and_manifest            PASS 
CHECK waiter_config                                  PASS ['release', 'seed', 'work']
CHECK n01_batch_of_windows                           PASS ['segment 0: order or shared parameters differ']
CHECK n02_amplitude                                  PASS ['segment 3: order or shared parameters differ']
CHECK n03_code                                       PASS ['another code manifest']
CHECK n04_threshold                                  PASS ['the threshold does not follow the rule']
CHECK n05_checkpoint_of_seed_06                      PASS ["segment 5: not the seed's own checkpoint, config and manifest"]
CHECK n06_allocator                                  PASS 
RESULT PASS 11/11
```

**Leftover steps of rehearsal CL1058_01:** none. At 13:41:54 the processes of mine on 241 that match a step, a waiter or a hand-over were the three waiters of seed 06 [C38][N03].

## 5 Seed 06's chain, and the disk of 241

- **Chain.** Seven of the 12 segments were sealed at 13:32:52, with no failure; segment 7 was running [C39][C18].
- **Disk.** 275.7 GB were free at 13:41:54 [C40]. N2 is larger than I wrote in my second return under CL1028: 23.7 GB for each of its two sets, against 4.8 GB for N1 and N1b [C41]. One seed needs 109.5 GB in all [C42]. If nobody else writes there, 142.8 GB are left after seed 07 and 33.3 GB after seed 08 [C43]. I have not looked at who else uses that disk. I propose nothing be done before seed 07's sets are sealed; before seed 08 starts I would read the free space again and report if it is under 130 GB.

## 6 What gate CL1065 r2 asked me to add

**Will seed 07's two main segments run without anyone tonight?** No, if the card stays free: the segment now running ends at about 14:19, segment 1 takes about 4 minutes and seed 06's ledger took 1 h 44 min [C44], so seed 07's ledger would be sealed at about 16:15 [N04].

**What does run tonight:** the last four sets of seed 06, then seed 07's chain from the ledger on, about 11.2 h of card time [C45]. Those are later segments, the case your gate CL1064 r2 left to the extension. I prepare it now, as that gate ordered it. Until it is released, a failure stops the chain and I report it.

**Seed 08 on 142:** 78 of 150 epochs complete at 13:40, the last one at 13:26 [C46][C47]. Epoch 150 falls at about 12-14 22:13 at the speed of the last three epochs, and 23:09 at the average since epoch 1 [C48][C49]. Its P6 takes a few minutes after that; seed 07's took from 13:59:29 to 14:01:42. Seed 08's three steps still need the exact-match change, its rehearsal and your supplement.

## 7 Seed 08 on 118: your four questions

One read-only connection on 12-13 at 11:21, allowed by the owner for that one time [C50]; nothing was written, copied or started there.

1. **Environment.** There is one with torch 2.11.0+cu128, numpy 2.2.6, h5py 3.16.0, hydra and omegaconf, in /home/thsxw/cl820/venv [C51]. torch is the version seed 07's preflight reported on 241 [C16]. UniTraj source lies under cl820/src and cl820/cl823/src [C52]. Not verified: whether the Wayformer code is in it, and whether a forward runs. The search by name ended with code 1 for the home folder [C53], so it may have missed folders.
2. **Input.** Small enough to copy: 1.1 GB of evaluation inputs [C54] and 8.9 GB of action cache [C55].
3. **Checkpoint from 142 to 118.** 183 MB [C56]. Port 22 of 142 answers from 118 [C57], round trip 0.14 ms [C58]. Not verified: a login between the two. The way used for 241, through the PC, needs no login between them, but needs leave for writing on 118.
4. **Time of a card-change comparison.** The full ledger took 1 h 44 min on 241's card [C44]; the speed of a 4090 is not measured, so I give no figure for 118. A shorter comparison is possible: the xy30 reference alone took 234 s from launch to seal on 241 [C59]. Whether agreement on that is enough for you is your decision.

Two limits: both 4090 were in use at 11:21, 19,816 and 19,725 of 24,564 MiB, by programs of cl820/cl823 [C60][C61]; and the disk had 108 GB free [C62], less than the 109.5 GB of one seed. The main ledger alone, 23.2 GB, would fit [C63].

## 8 Next

- Second return of CL1058 after seed 07's two segments are sealed and step 3 completed.
- Return (b) of CL1063 when seed 07's later chain starts.
- Meanwhile the extension of the re-arm, for your gate.

```claims
C01 | sha | T5\cl1058_gate_cl1038_wfwomd_main_first\RELEASE_CL1058_WFWOMD_S07_MAIN_FIRST_r4.md | 50c609c990be52eeecd36658c183a951d1a4cb37b72e0d02ddf9a7d941229485
C02 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\RELEASE_CL1063_WFWOMD_LET_GO_AND_LATER.md | 01d4b7b79bcb0e7d22023d14f2fa6cd3af792a9b3e33da93f278a6502dee5480
C03 | sha | T5\cl1065_gate_cl1028_second_return_wfwomd\GATE_CL1065_CL1028_SECOND_RETURN_WFWOMD_r2.md | fad512287bd421cf5ea3beb26ccd7ffc0c523a7829a64392d5a7cdda8ed97cbf
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\P1_S07_console_1.txt | 1 | contains ""epoch": 150, "step": 570150"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\P6_S07_LAND_console.txt | 27 | contains "5930d1359f27b6541625049c5e9976e8d7920f320ba7e6016522f439f8fee1bb"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_S07_MAIN_FIRST_console_LF.txt | 30 | contains "SEND 2026-12-13 14:02:28"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_S07_MAIN_FIRST_console_LF.txt | 69 | contains ""during_segment": 7"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_S07_LATER_console_LF.txt | 30 | contains "SEND 2026-12-13 14:03:13"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\P6_S07_LAND_console.txt | 26 | contains "LANDED files=33"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\P6_S07_RUN_console.txt | 91 | contains "2026-12-13T14:01:42"
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s07\MANIFEST.json | d087f542228786ec213c7b3927be003af102f077f1428df251c1e2a99152325d
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\M6_S07_LANDED_console.txt | 10 | contains "RESULT PASS 9/9"
C13 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1058\s07_main_first\step_1_pause_241.sh | af609a08c790b4ae069ad508e4fa4c30470ab044ea9a2490185637d6eaa8a9ee
C14 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1058\s07_main_first\step_3_resume_241.sh | 3230c4cb4d019fb053c905d254b372dbba59653607e212851e6ad80ac4caa578
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\COMPARE_PACKED_S07_MAIN.txt | 12 | contains "RESULT PASS 5/5"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PREFLIGHT_S07_console_LF.txt | 31 | contains ""torch": "2.11.0+cu128""
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PREFLIGHT_S07_console_LF.txt | 32 | contains "PREFLIGHT_RC 0"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_S07_241_LF.txt | 45 | contains ""kind": "segment_start", "n": 7"
C19 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_S07_MAIN.txt | 9d141a5196f33b9a51a20587442a7bf4ac029787f2cdf0697d3236ed74a3bdb3
C20 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1058\s07_main_first\step_2_start_241.sh | d701c341fb33ae6f0da8e8b21be71acca849b89ea6e4dedc62f08d2cbae013c8
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1058\s07_main_first\RELEASE_P7_S07.json | dda74c813165378c2e3c11b2ddfc684a7b682e824a495acdeab7baaf36a3fbc9
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1058\s07_main_first\HANDOVER_CONFIG_S07.json | c5ff00a3a8144146bc34120e7c34a5b83828a2a0f40a1d72c367e96bfdfe5981
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_S07_MAIN_FIRST_console_LF.txt | 72 | contains "RC_1 0"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_S07_MAIN_FIRST_console_LF.txt | 118 | contains "RC_2 0"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_S07_MAIN_FIRST_console_LF.txt | 155 | contains "RC_3 0"
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_S07_MAIN_FIRST_console_LF.txt | 0eb0c5483f267aeb33cb0f938dcdec8ba5ea01f753f39de955f18a74a8d06187
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_S07_MAIN_FIRST_console_LF.txt | 161 | contains "14:02:33"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_S07_MAIN_FIRST_console_LF.txt | 162 | contains "14:02:38"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WATCH_S07_READ1.txt | 12 | contains "wfp7_s07_main_first_3_resume created"
C30 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WATCH_S07_READ1.txt | 546ca7f6f3c3b6c735f32b1953156d5de426fb7a6308eddadd1eb02cac1d6603
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\Z_S07_LANDED_console.txt | 12 | contains "RESULT PASS 11/11"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\COMPARE_PACKED_S07_LATER.txt | 10 | contains "RESULT PASS 4/4"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1058\s07_later\STEP_LATER.json | 2 | contains "waiter_s06_later"
C34 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1058\s07_later\step_later_241.sh | 044450e4026134dc1aa73530ea9bd128930ecb9c9da6cd2b15e91d4624f3a304
C35 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1058\s07_later\STEP_LATER.json | 4eb5f4a67fbc21fd9df9ef084eac20b42130e9963997775a0079875e6e9c694f
C36 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_S07_LATER_console_LF.txt | 59330e0fcbc7c8f03dfda92f46fda125c189a2c3c95d9d83fa2b730e901fa358
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEND_S07_LATER_console_LF.txt | 72 | contains "RC_1 0"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_S07_241_LF.txt | 52 | contains "waiter_s06_later.json"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FETCH_CHAIN_LOG_console.txt | 263 | contains "SEALED_COUNT 7"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_S07_241_LF.txt | 32 | contains "275688755200"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_S07_241_LF.txt | 39 | contains "23720800256"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\DISK_PROJECTION.txt | 13 | contains "one seed 109.5 GB"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\DISK_PROJECTION.txt | 14 | contains "after 07 142.8, after 08 33.3 GB"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_FIRST_RETURN_NUMBERS.txt | 2 | contains "1:44:16"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_FIRST_RETURN_NUMBERS.txt | 7 | contains "11.2 h of card time"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\STATUS_142_S07_END_LF.txt | 124 | contains "CHECKPOINTS 78"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_CKPT_TIMES_S07_END.txt | 38 | contains "2026-12-13 13:26:24"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_FIRST_RETURN_NUMBERS.txt | 6 | contains "2026-12-14T22:13"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_FIRST_RETURN_NUMBERS.txt | 1 | contains "2026-12-14T23:09"
C50 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_118_ONCE_r2_LF.txt | c927d510e0bd894c46e626ba1496bcee6aca125ce4c97c2676a4a4ceafc4fed7
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_118_ONCE_r2_LF.txt | 50 | contains "torch-2.11.0+cu128"
C52 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_118_ONCE_r2_LF.txt | 53 | contains "/home/thsxw/cl820/src/unitraj"
C53 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_118_ONCE_r2_LF.txt | 56 | contains "rc 1"
C54 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SIZES_FOR_118_LF.txt | 5 | contains "1083756544"
C55 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SIZES_FOR_118_LF.txt | 21 | contains "8940457984"
C56 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SIZES_FOR_118_LF.txt | 18 | contains "182659548"
C57 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_118_ONCE_r2_LF.txt | 60 | contains "142:22 rc 0"
C58 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_118_ONCE_r2_LF.txt | 62 | contains "0.138"
C59 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_NUMBERS.txt | 7 | contains "234 s"
C60 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_118_ONCE_r2_LF.txt | 14 | contains "19816MiB /  24564MiB"
C61 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_118_ONCE_r2_LF.txt | 18 | contains "19725MiB /  24564MiB"
C62 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_118_ONCE_r2_LF.txt | 41 | contains "108G"
C63 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_BEFORE_S07_241_LF.txt | 34 | contains "23243599872"
N01 | nocode | my statement at writing; the reading of 14:04:00 shows waiter_s07 absent
N02 | nocode | line ranges counted by the expander in the cited copy
N03 | nocode | the reading looks at the command lines of processes of this account for card_step, later_step, waiter and handover
N04 | nocode | estimate, from 14:19 plus the two times given; it does not count waits for the card
```
