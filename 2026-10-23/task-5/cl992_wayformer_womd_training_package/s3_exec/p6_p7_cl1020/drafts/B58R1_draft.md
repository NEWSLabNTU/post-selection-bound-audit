# CL1058 first return, with CL1063 return (a): seed 07's three steps and its later step are on 241 and armed [C01][C02]

Tier 2 - if this is wrong seed 07's main ledger comes late or seed 06's chain stays held; recovered by: the release file held under another name, and a decision of 科研（8）.
Action: none

Written {{NOW}}, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under release CL1058 r4 section 5 item 1 [C01] and release CL1063 section 5 [C02], skills release `T5\cl635_skills_release_active`, reviewer tools v6. It also holds the lines that gate CL1065 r2 asked for [C03].

**Result.** Seed 07's training ended, its checkpoint landed on 241 [C04][C05], all four conditions held, and the three steps went out in one send at 14:02:28 [C06]. Step 1 moved seed 06's release file aside while segment 7 of seed 06's chain was running [C07]; that segment is not touched by it. Seed 07's later step followed at 14:03:13 [C08]. Nothing of seed 07 had used the card at 14:04 [N01].

Two things for you, neither stops the work: the disk of 241 (section 5) and whether the later chains, which run tonight without anyone, shall get the extended re-arm (section 6).

## 1 P1 and P6 of seed 07

| Item | Value |
|---|---|
| End record on 142 | finished, epoch 150, step 570,150; the checkpoint was hashed there again [C04] |
| Checkpoint digest | begins with 5930d135; the same on 142, on landing and in the preflight, in full in the cited lines [C04][C05][C16] |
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
@@M6@@
```

## 3 The send and the three event files

One connection carried all three scripts, ssh_log #7299 [C26]; the return codes were 0, 0, 0 [C23][C24][C25]. Console: `records\SEND_S07_MAIN_FIRST_console_LF.txt` [C26]. Step 1 is lines @L1, step 2 lines @L2, step 3 lines @L3 [N02]. At the end of the same send the sessions of steps 2 and 3 were both there [C27][C28], and again at 14:04:00 [C29].

The content of the event files as it stood at 14:04:00 (ssh_log #7302) is in `records\WATCH_S07_READ1.txt`, lines @EVL, in full but for state lines before the last one [C30]. In short:

| Step | Events by 14:04:00 |
|---|---|
| 1 pause | armed 14:02:28; release file moved aside 14:02:28, during segment 7, last ended 6 [C07] |
| 2 start | armed 14:02:33; waits for step 1 [C64] |
| 3 resume | armed 14:02:38; waits for step 2 [C65] |
| seed 07's later step | armed 14:03:14; waits for seed 06's chain and for step 2 [C66] |

I look again before segment 1 ends that step 3 is there: a reading every 5 minutes until 14:35, then every 30 minutes. It returns at once if a step, a waiter or the hand-over ends in any state but completed, a FAILED file appears, or step 3's session is gone [N01].

## 4 Seed 07's later step (CL1063 sections 3 and 5 (a))

| Condition | Result |
|---|---|
| `check_z.py` on the landed manifest | RESULT PASS 11/11 [C31] |
| Packed card_step, later_step, handover, make_later_release | as released, RESULT PASS 4/4 [C32] |
| Chain before | waiter_s06_later [C33] |
| Seed 07's three steps sent before it | yes [C06][C08] |

- Digests: step_later_241.sh 044450e4026134dc1aa73530ea9bd128930ecb9c9da6cd2b15e91d4624f3a304 [C34]; STEP_LATER.json 4eb5f4a67fbc21fd9df9ef084eac20b42130e9963997775a0079875e6e9c694f [C35].
- Console: `records\SEND_S07_LATER_console_LF.txt` (ssh_log #7300) [C36], return code 0 [C37]. Its events are the last row of the table in section 3.

Full output of the check tool:

```
@@Z@@
```

**Leftover steps of rehearsal CL1058_01:** none [N03]. At 13:41:54 the processes of mine on 241 that match a step, a waiter or a hand-over were the three waiters of seed 06 [C38][N03].

## 5 Seed 06's chain, and the disk of 241

- **Chain.** Seven of the 12 segments were sealed at 13:32:52, with no failure; segment 7 was running [C39][C18].
- **Disk.** 275.7 GB were free at 13:41:54 [C40]. N2 is larger than I wrote in my second return under CL1028: 23.7 GB for each of its two sets, against 4.8 GB for N1 and N1b [C41]. One seed needs 109.5 GB in all [C42]. If nobody else writes there, 142.8 GB are left after seed 07 and 33.3 GB after seed 08 [C43]. I have not looked at who else uses that disk. I propose nothing be done before seed 07's sets are sealed; before seed 08 starts I would read the free space again and report if it is under 130 GB.

## 6 What gate CL1065 r2 asked me to add

**Will seed 07's two main segments run without anyone tonight?** No, if the card stays free: the segment now running ends at about 14:19, segment 1 takes about 4 minutes and seed 06's ledger took 1 h 44 min [C44], so seed 07's ledger would be sealed at about 16:15 [N04].

**What does run tonight:** the last four sets of seed 06, then seed 07's chain from the ledger on, about @H h of card time [C45]. Those are later segments, the case your gate CL1064 r2 left to the extension. I prepare it now, as that gate ordered it. Until it is released, a failure stops the chain and I report it.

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
C01 | sha | T5\cl1058_gate_cl1038_wfwomd_main_first\RELEASE_CL1058_WFWOMD_S07_MAIN_FIRST_r4.md | @SHA
C02 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\RELEASE_CL1063_WFWOMD_LET_GO_AND_LATER.md | 01d4b7b79bcb0e7d22023d14f2fa6cd3af792a9b3e33da93f278a6502dee5480
C03 | sha | T5\cl1065_gate_cl1028_second_return_wfwomd\GATE_CL1065_CL1028_SECOND_RETURN_WFWOMD_r2.md | fad512287bd421cf5ea3beb26ccd7ffc0c523a7829a64392d5a7cdda8ed97cbf
C04 | line | @R\P1_S07_console_1.txt | @LINE:P1_TERMINAL_CKPT_VERIFIED { | contains ""epoch": 150, "step": 570150"
C05 | line | @R\P6_S07_LAND_console.txt | @LINE:checkpoint/epoch=150 | contains "5930d1359f27b6541625049c5e9976e8d7920f320ba7e6016522f439f8fee1bb"
C06 | line | @R\SEND_S07_MAIN_FIRST_console_LF.txt | @LINE:SEND 2026 | contains "SEND 2026-12-13 14:02:28"
C07 | line | @R\SEND_S07_MAIN_FIRST_console_LF.txt | @LINE:"moved_aside" | contains ""during_segment": 7"
C08 | line | @R\SEND_S07_LATER_console_LF.txt | @LINE:SEND 2026 | contains "SEND 2026-12-13 14:03:13"
C09 | line | @R\P6_S07_LAND_console.txt | @LINE:LANDED files | contains "LANDED files=33"
C10 | line | @R\P6_S07_RUN_console.txt | @LINE:2026-12-13T14:01:42 | contains "2026-12-13T14:01:42"
C11 | sha | @P\p6_s07\MANIFEST.json | d087f542228786ec213c7b3927be003af102f077f1428df251c1e2a99152325d
C12 | line | @R\M6_S07_LANDED_console.txt | @LINE:RESULT | contains "RESULT PASS 9/9"
C13 | exec | @P\release_cl1058\s07_main_first\step_1_pause_241.sh | af609a08c790b4ae069ad508e4fa4c30470ab044ea9a2490185637d6eaa8a9ee
C14 | exec | @P\release_cl1058\s07_main_first\step_3_resume_241.sh | 3230c4cb4d019fb053c905d254b372dbba59653607e212851e6ad80ac4caa578
C15 | line | @R\COMPARE_PACKED_S07_MAIN.txt | @LINE:RESULT | contains "RESULT PASS 5/5"
C16 | line | @R\PREFLIGHT_S07_console_LF.txt | @LINE:PREFLIGHT_PASS | contains ""torch": "2.11.0+cu128""
C17 | line | @R\PREFLIGHT_S07_console_LF.txt | @LINE:PREFLIGHT_RC | contains "PREFLIGHT_RC 0"
C18 | line | @R\READ_BEFORE_S07_241_LF.txt | @LINE:"n": 7 | contains ""kind": "segment_start", "n": 7"
C19 | sha | @R\PRE_RUN_SHA_S07_MAIN.txt | @SHA
C20 | exec | @P\release_cl1058\s07_main_first\step_2_start_241.sh | d701c341fb33ae6f0da8e8b21be71acca849b89ea6e4dedc62f08d2cbae013c8
C21 | sha | @P\release_cl1058\s07_main_first\RELEASE_P7_S07.json | dda74c813165378c2e3c11b2ddfc684a7b682e824a495acdeab7baaf36a3fbc9
C22 | sha | @P\release_cl1058\s07_main_first\HANDOVER_CONFIG_S07.json | c5ff00a3a8144146bc34120e7c34a5b83828a2a0f40a1d72c367e96bfdfe5981
C23 | line | @R\SEND_S07_MAIN_FIRST_console_LF.txt | @LINE:RC_1 | contains "RC_1 0"
C24 | line | @R\SEND_S07_MAIN_FIRST_console_LF.txt | @LINE:RC_2 | contains "RC_2 0"
C25 | line | @R\SEND_S07_MAIN_FIRST_console_LF.txt | @LINE:RC_3 | contains "RC_3 0"
C26 | sha | @R\SEND_S07_MAIN_FIRST_console_LF.txt | @SHA
C27 | line | @R\SEND_S07_MAIN_FIRST_console_LF.txt | @LINE:wfp7_s07_main_first_2_start | contains "14:02:33"
C28 | line | @R\SEND_S07_MAIN_FIRST_console_LF.txt | @LINE:wfp7_s07_main_first_3_resume | contains "14:02:38"
C29 | line | @R\WATCH_S07_READ1.txt | @LINE:wfp7_s07_main_first_3_resume | contains "wfp7_s07_main_first_3_resume created"
C30 | sha | @R\WATCH_S07_READ1.txt | @SHA
C31 | line | @R\Z_S07_LANDED_console.txt | @LINE:RESULT | contains "RESULT PASS 11/11"
C32 | line | @R\COMPARE_PACKED_S07_LATER.txt | @LINE:RESULT | contains "RESULT PASS 4/4"
C33 | line | @P\release_cl1058\s07_later\STEP_LATER.json | @LINE:"chain" | contains "waiter_s06_later"
C34 | exec | @P\release_cl1058\s07_later\step_later_241.sh | 044450e4026134dc1aa73530ea9bd128930ecb9c9da6cd2b15e91d4624f3a304
C35 | sha | @P\release_cl1058\s07_later\STEP_LATER.json | 4eb5f4a67fbc21fd9df9ef084eac20b42130e9963997775a0079875e6e9c694f
C36 | sha | @R\SEND_S07_LATER_console_LF.txt | @SHA
C37 | line | @R\SEND_S07_LATER_console_LF.txt | @LINE:RC_1 | contains "RC_1 0"
C38 | line | @R\READ_BEFORE_S07_241_LF.txt | @LINE:PROC 1959006 | contains "waiter_s06_later.json"
C39 | line | @R\FETCH_CHAIN_LOG_console.txt | @LINE1:SEALED_COUNT 7 | contains "SEALED_COUNT 7"
C40 | line | @R\READ_BEFORE_S07_241_LF.txt | @LINE:275688755200 | contains "275688755200"
C41 | line | @R\READ_BEFORE_S07_241_LF.txt | @LINE:s06_N2_a1 | contains "23720800256"
C42 | line | @R\DISK_PROJECTION.txt | @LINE:one seed | contains "one seed 109.5 GB"
C43 | line | @R\DISK_PROJECTION.txt | @LINE:free after 06 | contains "after 07 142.8, after 08 33.3 GB"
C44 | line | @R\S07_FIRST_RETURN_NUMBERS.txt | @LINE:ledger wall | contains "1:44:16"
C45 | line | @R\S07_FIRST_RETURN_NUMBERS.txt | @LINE:from the ledger on | contains "@H h of card time"
C46 | line | @R\STATUS_142_S07_END_LF.txt | @LINE:CHECKPOINTS 78 | contains "CHECKPOINTS 78"
C47 | line | @R\READ_CKPT_TIMES_S07_END.txt | @LINE:1797139584 2026 | contains "2026-12-13 13:26:24"
C48 | line | @R\S07_FIRST_RETURN_NUMBERS.txt | @LINE:epochs 76 to 78 | contains "2026-12-14T22:13"
C49 | line | @R\S07_FIRST_RETURN_NUMBERS.txt | @LINE:epochs 2 to 78 | contains "2026-12-14T23:09"
C50 | sha | @R\READ_118_ONCE_r2_LF.txt | @SHA
C51 | line | @R\READ_118_ONCE_r2_LF.txt | @LINE:ENV /home | contains "torch-2.11.0+cu128"
C52 | line | @R\READ_118_ONCE_r2_LF.txt | @LINE:cl820/src/unitraj | contains "/home/thsxw/cl820/src/unitraj"
C53 | line | @R\READ_118_ONCE_r2_LF.txt | @LINE:FIND /home | contains "rc 1"
C54 | line | @R\READ_SIZES_FOR_118_LF.txt | @LINE:wf_eval_inputs_cl1014 | contains "1083756544"
C55 | line | @R\READ_SIZES_FOR_118_LF.txt | @LINE:action_cache | contains "8940457984"
C56 | line | @R\READ_SIZES_FOR_118_LF.txt | @LINE:files/checkpoint | contains "182659548"
C57 | line | @R\READ_118_ONCE_r2_LF.txt | @LINE:142:22 | contains "142:22 rc 0"
C58 | line | @R\READ_118_ONCE_r2_LF.txt | @LINE:rtt min | contains "0.138"
C59 | line | @R\SEG1_NUMBERS.txt | 7 | contains "234 s"
C60 | line | @R\READ_118_ONCE_r2_LF.txt | @LINE:19816MiB | contains "19816MiB /  24564MiB"
C61 | line | @R\READ_118_ONCE_r2_LF.txt | @LINE:19725MiB | contains "19725MiB /  24564MiB"
C62 | line | @R\READ_118_ONCE_r2_LF.txt | @LINE:/dev/nvme0n1p2 | contains "108G"
C63 | line | @R\READ_BEFORE_S07_241_LF.txt | @LINE:s06_full_actions | contains "23243599872"
C64 | line | @R\WATCH_S07_READ1.txt | @LINE:"step": "start" | contains "14:02:33"
C65 | line | @R\WATCH_S07_READ1.txt | @LINE:"step": "resume" | contains "14:02:38"
C66 | line | @R\WATCH_S07_READ1.txt | @LINE:"step": "later" | contains "14:03:14"
N01 | nocode | my statement at writing; the reading of 14:04:00 shows waiter_s07 absent
N02 | nocode | line ranges counted by the expander in the cited copy
N03 | nocode | the reading looks at the command lines of processes of this account for card_step, later_step, waiter and handover
N04 | nocode | estimate, from 14:19 plus the two times given; it does not count waits for the card
```
