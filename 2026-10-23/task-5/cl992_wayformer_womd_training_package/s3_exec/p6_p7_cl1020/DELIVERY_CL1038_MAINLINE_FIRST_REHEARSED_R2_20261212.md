# CL1038 delivery: seed 07's two main segments can run ahead of seed 06's noise; rehearsed on stand-ins, nothing run for real [C01]

Tier 1 - if this is wrong seed 07's main ledger starts late, or seed 06's chain loses its one attempt; recovered by: nothing here has touched a waiting program or a release file, and the rehearsal can be repeated [N01].
Action: none

Written 2026-12-12 22:58, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under dispatch CL1038 [C01], skills release `T5\cl635_skills_release_active`, reviewer tools v6. The owner's go-ahead reached me at 21:20: "照 CL1038 做" [N01].

**Result.** All six properties hold in the rehearsal, without changing a released byte of the waiters or of the hand-over program [C02][C03][C04]. Your idea of moving the release file aside works, with one condition: the file may be moved only while the waiter is not reading it [C29] (section 2).

**What I need from you:** one release for the order in section 4, row by row. It can be given before seed 07's training ends; section 3 says which digests are final now and which rule covers the rest [N01].

**Also new, and more urgent than this dispatch:** another user keeps starting jobs on 241 GPU1 this evening [C56][C69]. It can cost seed 06 its segment 1; see section 6, first point.

## 1 The three steps

Each is one script that starts one program in tmux. All three can be started one after the other; each waits for the one before it, so the card has no gap that depends on me [C05].

| Step | What it does | It stops and changes nothing further if |
|---|---|---|
| 1 pause | renames `RELEASE_P7_S06_LATER.json` to `….held_for_s07`, then waits until seed 06's waiter has logged the missing file | the chain has failed, its waiter is gone, or the file is not the launched one |
| 2 start | checks P6 and the CPU preflight, arms segment 1 of seed 07, then the released hand-over program for segment 2, then waits for both seals | the chain is not held, P6 or preflight is missing, or either main segment stops |
| 3 resume | renames the same file back and waits until seed 06's waiter accepts it | step 2 did not complete, or the file's digest is not the launched one |

- No step sends a signal, deletes anything or judges the card. A second start of any step is refused [C06].
- **If seed 07 fails, the chain of seed 06 stays held** and the card is idle until you decide. I chose that over letting the chain go on, because a failure may come from the card.
- Stop after a named segment (M-4) is a separate pair, `hold` and `let go`. Number 5 is the last 0.1 m set [C07].

## 2 Properties

Plan: `ACCEPTANCE_PLAN_CL1038.md` [C08]; its digest was recorded at 21:32:22, before the first run at 21:32:50 [C09][C10]. Each check ran on one case that holds and on one with a single change; the second kind was found every time.

| Property | Holds in | Found when broken |
|---|---|---|
| M-1 main segments first | pause during the action ledger, before segment 1 ends, during a positive set, between two segments [C11][C12][C13][C14] | the chain as released today [C15]; one start time moved [C16] |
| M-2 each rest once, same release | the same four [C17] | a segment started twice [C18]; another release in place [C19] |
| M-3 one program of ours | the same four [C20] | two runs that overlap [C21] |
| M-4 stop after number 5 | chain stands after 5, later goes on to the end [C22] | segment 6 started [C23] |
| M-5 the waiter outlasts the hold | 65 minutes with the production intervals [C24] | the same waiter with a limit on its readings [C25] |
| M-6 seed 07 like seed 06 | code manifests, parameters, allocator, threshold rule [C26] | five fields changed one at a time [C27] |

Properties you did not list:
- **X-1** seed 07's segment 1 fails: nothing is run again and the chain stays held [C28].
- **X-2** the file is renamed only while a segment runs or the waiter sleeps [C05]. The waiter checks that the file exists and then reads it; if it vanishes in between, the waiter ends and the chain is lost. Under constant renaming that happened in 6,162 of 1,109,797 readings [C29]. Please do not move the file by hand.
- **X-3** the scripts for seed 07 ran with the released programs (stand-in model, 7 windows, CPU): CPU preflight, both segments sealed, headers name seed 07 [C30][C31].

Your rejected variant, both waiters released at once: two programs of ours ran at once [C32]. This is shown, not judged.

Runs: 01 ended 52 of 53 [C33], 02 and 03 passed in full [C34][C35], 04 ended 6 of 9 [C60] and passed when checked again after its chain had ended [C36].

- **The three failures in 04 were my wait limit.** The release file went back at 22:45:24 [C61]. My driver then waited 400 s and ran its checks, with 5 of seed 06's stand-in segments still to come [C62]; these have 30 s of run and 15 s of gap each. The chain went on by itself and ended at 22:53:43 [C63]. I applied the same check code, same digest, to the finished output: 7 of 7, no program left [C36][C64]. The 65-minute hold had passed in the run itself [C24]. I did not repeat the 65 minutes; say so if you want that.
- **The one failure in 01 was mine:** the pause program wrote its times to the second, so a rename at 21:33:24.x lay before a segment start at 21:33:24.344 [C37]. Times are now written to the millisecond; the check was not touched. Version 1 is kept in `code\superseded\cl1038_v1`, the changes are in `scripts\patch_cl1038_v2.py` [C38].

**Stand-ins against the real case**

| | Rehearsal | Real |
|---|---|---|
| Waiters, hand-over, release tool, the three steps | same bytes | same bytes |
| Segments | programs that sleep 2 to 60 s; in run 03 the real ones for seed 07, on 7 invented windows | hours, on GPU1 |
| nvidia-smi | a script that lists the running stand-ins | the card |
| Peak of reserved memory | fixed at 22,024 MiB, the value measured at batch 128 [C39] | read from segment 1's header |
| Intervals | 0.2 to 0.5 s; run 04 as in production, 5 and 15 s | 5 and 15 s |

Idle time of the card in run 04, with production intervals: about 30 s from the start of step 2 to seed 07's segment 1 [C65][C66], 38.3 s from there to segment 2 [C40], 23.1 s back to seed 06's zero gates [C67]. The real segments also need time to load, which the stand-ins do not.

## 3 Draft material for seed 07

| File | State |
|---|---|
| `release_cl1038\s07_EXAMPLE\step_1_pause_241.sh` [C41], `step_3_resume_241.sh` [C42] | **final now** |
| `release_cl1038\hold_after5\step_hold_241.sh` [C43], `step_let_go_241.sh` [C44] | **final now** |
| the other files of `s07_EXAMPLE` | examples: the checkpoint digest is still 64 zeros |
| the tool that writes them, `code\cl1038\make_main_first.py` [C45] | final; the same tool serves seed 08 |

The P6 manifest of seed 07 names the same 30 code files with the same digests as seed 06's [C46]. Its config is the launched one, 6a2fa28e… [C47].

**Has to wait for the end of training** (12-13 about 13:38 [C48]):
1. The end record and the digest and size of the last checkpoint (142, read-only).
2. P6: manifest, emit script, transfer, landing receipt.
3. From that manifest: segment 1's release, the preflight parameters, the hand-over config and step 2.
4. The CPU preflight.

**Proposal so that you need to release only once:** bind the tool's digest [C45] and this rule: after P6 I run the tool on the landed manifest and then `check_m6.py` [C49]; step 2 may start only if that says RESULT: PASS [C49]. I report the new digests at once.

## 4 The real order, step by step

| # | Who, where | Reads | Leaves | Can fail by | Lost then |
|---|---|---|---|---|---|
| 1 | me, 142 | seed 07's end record and last checkpoint | nothing on 142 | training not finished | nothing, read again later |
| 2 | me, 142 to PC to 241 | 33 files | `wf_p6_cl1020/s07` with receipt | a digest differs, network drop | a chunk is sent again; a receipt is written once |
| 3 | me, PC | landed manifest | package for seed 07, M-6 record | M-6 not PASS | nothing; I stop and report |
| 4 | me, 241 CPU | P6, evaluation inputs | `preflight_s07_console.txt` | strict load fails | nothing on the card; I stop |
| 5 | step 1, tmux | seed 06's waiter log | release file renamed, "held" | see section 1 | the file was not moved, or the chain is held and safe |
| 6 | step 2, tmux | exit of step 1, P6, preflight | segment 1 and 2 of seed 07 sealed | a segment fails, too little memory | that segment's one attempt; chain held |
| 7 | step 3, tmux | exit of step 2 | release file back, chain goes on | digest differs | nothing; chain held |

I send steps 5 to 7 after step 4 has passed [N01]. Sent earlier, step 2 would stop for lack of the preflight and the card would stand idle.

**Where seed 06 may stand when I send them**

| Seed 06 at that moment | What happens | Rehearsed as |
|---|---|---|
| Segment 1 has not started (the fit still runs) | Step 1 waits. Seed 06 runs segment 1 and its action ledger; the file is moved during the ledger; then seed 07's two; then seed 06's zero gates | b [C12] |
| The action ledger runs | The file is moved at once; the ledger runs to its seal; then seed 07's two | a [C11] |
| A positive set runs | The same, at the end of that set; the sets before it stay as they are | c [C13] |

- If seed 06's segment 1 or its hand-over fails in the first state, step 1 waits without end and seed 07 does not start. I would see that in my readings and report.
- If seed 06's running segment fails after the file was moved, steps 1 to 3 stop and seed 07 does not start.
- Do not use `hold` after 5 and step 1 for the same segment: whichever comes second finds the file gone and stops. If the chain already stands after 5 when seed 08 is ready, step 2 needs another predecessor in its config; I would make and rehearse that then.

**Not covered by this dispatch:** the zero gates and sets of seeds 07 and 08. Today's tool writes them only together with the action ledger [C07]. After this change they need a release that starts from a sealed ledger. It is a small change to the tool; tell me when you want it.

## 5 Your three questions

1. **Private sealing of the training-side arrays: 没有找到.** I searched the .py and .sh files under `cl992_wayformer_womd_training_package`, `cl807_wayformer_noise_production` and `k31_cl1027\wf` [C50]. No program computes a native error per training record. On 142 I searched the 332 .py and .sh files under `/tmp3/thsxw_wf/womd_v1`: no match [C55]. My own list of 12-11 says the same: no dispatch located, time not estimated [C51]. For your dispatch: one training epoch on 142 takes 1,665 s for seed 07 [C48], forward and backward over the training set; a forward pass alone should not take longer. That is an inference, not a measurement.
2. **Order control O: 没有** for WOMD. Seed 06's chain writes actions, zero gates and the N1, N1b and N2 sets [C07], and the search finds no writer of `order_traj` [C50]. The nearest thing is a nuPlan gate in `cl807_gpu.py` that checks slot order on a sample with four orders [C52]; it produces no set. I wrote no code for it.
3. **Speed.** Seconds and rows per second of the three passes will come with the second return. What exists so far, from the memory test on the shared GPU0, expandable setting, batch 128 [C53]: 42.1 s = 139 rows/s for the first pass, 23.6 s = 248 rows/s for the repeat, 96.8 s = 61 rows/s one window at a time. Your 233 rows/s [C54] is close to the repeat. Reading the inputs is part of these times, and the action ledger builds its rows differently, so its speed is still open.

## 6 Please note

- **Another user's jobs on GPU1.** They come one after the other, and their memory goes up and down. One (PID 1664113, started 21:24:31 [C56]) held 9,668 MiB at 21:38:48 [C58] and 6,428 MiB at 21:42:55 [C57]. At 22:57:48 that one was gone and two others, started 22:23:08 [C69] and 22:29:33 [C70], held 3,426 MiB [C71] and 5,092 MiB [C72]. Segment 1 of seed 06 needs 22,670 MiB as a process [C39]. With 9,668 MiB beside it, the highest I have seen, that makes 32,338 MiB, and the card can give about 32,150 MiB (free plus all processes [C59]). So the waiter may find 22,928 MiB free while the other user's jobs are low or between two of them, start, and run out of memory when the next one grows. A segment has one attempt. I changed nothing. The fit still holds the card, so this matters from the moment it ends [N01]. The simplest remedy is that the owner asks this user to keep GPU1 free from then on, or tells us how high the jobs go together; a higher threshold would need your release and a new waiter.
- The rehearsals ran in one-off folders `wf_p7_cl1020/rehearsal_cl1038_01` to `_04`, tmux names `c38…`. Your access block lists `wf_p7_cl1020` as READ; section 2 of the dispatch asks for one-off folders. I took that as leave to write there, as before. Nothing of the rehearsals is left running [C68].
- One of my searches for question 2 did not exclude protected names. It looked for the three field names in .py, .md, .sh and .json files and printed file names only. It also covered `cl471_wayformer_training` and `cl1014_wfwomd_p5_and_n0_gates`, which this dispatch does not list. I repeated the search with a saved script that skips protected names and unlisted folders; the answers above rest on that one [C50].
- No subagent was used. No evaluation label was read. The waiting programs were not touched.

I stop here and wait for your release.

```access
READ   | pc  | T5\cl1038_wfwomd_mainline_first
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl308_womd_noise_controls_presealing
READ   | pc  | T5\cl443_wayformer_plan_v0_3
READ   | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\wf
READ   | pc  | T5\cl1033_mtr06_cert_and_wf08_margin
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
READ   | 142 | /tmp3/thsxw_wf/womd_v1
```

```claims
C01 | sha | T5\cl1038_wfwomd_mainline_first\DISPATCH_CL1038_WFWOMD_MAINLINE_FIRST.md | 321add405746e431a4e1095b7e593b17d7c22baf105fb516755dfb7317b36a77
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 6 | contains "PASS"
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 3431505206ec72a0a2a28b94f8cc382b61aa485b3333e8d0223158ef59766ba2
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 26 | contains "PASS"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\make_p7g_release.py | 23 | contains "ORDER = [('N1', 0), ('N1b', 0), ('N2', 0), ('N2', 1), ('N1', 1), ('N1b', 1), ('N1', 2), ('N1b', 2), ('N1', 3), ('N1b', 3)]"
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\ACCEPTANCE_PLAN_CL1038.md | b942b78a1b0673b5dcc999d35b061d9d7d792d742312f8bfb92abe2df91827ba
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1038_M6.txt | 1 | contains "2026-12-12 21:32:22 +0800"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_01_console.txt | 4 | contains "21:32:50"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 14 | contains "PASS"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 41 | contains "PASS"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 35 | contains "PASS"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 29 | contains "PASS"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 45 | contains "PASS"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 18 | contains "PASS"
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | ab7fe25596d30bb84e5b26476fb7cf90e2679f1ef30666f8c7cc18af4fd91347
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 19 | contains "PASS"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 20 | contains "PASS"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 37 | contains "PASS"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 21 | contains "PASS"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 47 | contains "PASS"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 48 | contains "PASS"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LONG_241.txt | 5 | contains "PASS"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 60 | contains "PASS"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\M6_2_console.txt | 1 | contains "PASS"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\M6_2_console.txt | 10 | contains "RESULT PASS 9/9"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 50 | contains "PASS"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 57 | contains "raises in"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_03_console.txt | 11 | contains "PASS"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_03_console.txt | 10 | contains "PASS"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 58 | contains "overlaps"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_01_console.txt | 62 | contains "52/53"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 62 | contains "RESULT PASS"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_03_console.txt | 14 | contains "RESULT PASS"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\RECHECK_LONG_241.txt | 17 | contains "RECHECK PASS 7/7"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_C_M1_241.txt | 11 | contains "1797082404.344"
C38 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\patch_cl1038_v2.py | 55285af0822e3dbe2b73859f3b3e782bf3a773d6504afb7babce9f3e5e77e829
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 24 | contains ""reserved_mib": 22024.0"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\RECHECK_LONG_241.txt | 19 | contains "38.3 s"
C41 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1038\s07_EXAMPLE\step_1_pause_241.sh | af609a08c790b4ae069ad508e4fa4c30470ab044ea9a2490185637d6eaa8a9ee
C42 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1038\s07_EXAMPLE\step_3_resume_241.sh | 3230c4cb4d019fb053c905d254b372dbba59653607e212851e6ad80ac4caa578
C43 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1038\hold_after5\step_hold_241.sh | 04f41373ddcd7de16bc4e6f0bdc24496ec631f8c46fe6b27dbea946c8401e947
C44 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1038\hold_after5\step_let_go_241.sh | 9767200fe914ef39902521201542cf39a11e04e994370ef12b67933009390dad
C45 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_first.py | 28a45f7d587cf9869cf67c78ce7b9b78f0d2281ab0eaa08812ee18a503fc7c26
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\COMPARE_P6_MANIFESTS.txt | 2 | contains "CODE_FILES 30 30 SAME []"
C47 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\DRAFT_womd-s20261007-v1_with_womd_application.json | 6a2fa28e5c4e3ab29c1e7faebe5d468682142cada239cc46a0484813b7ce0460
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ETA_0708.txt | 1 | contains "1665 s per epoch over the last 12, end about 12-13 13:38"
C49 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038_rehearsal\check_m6.py | 6e7309533371494322c2eece032ee8061cf2ff4c8b2222a501c7a4d26f4eea34
C50 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEARCH_Q1_Q2.txt | f6317d0074e123f87a57c933e9388bec5f4dee4b7dbafad849ad69a3d079f060
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\TODO_SERVER_CL992_TO_1229.md | 31 | contains "yes, uncertain which form (no dispatch located)"
C52 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu.py | 156 | contains "rng.permutation(occupied)"
C53 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ROWS_PER_SECOND_MEMTEST.txt | 1fc566b77ed1abd158fe658c80990e8fe61ccfd7d59afbad1c0ca054fe5de3c6
C54 | line | T5\cl1033_mtr06_cert_and_wf08_margin\MARGIN_S08_01.txt | 2 | contains "at 233 rows/s: segment 2 3.8"
C55 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEARCH_Q1_142.txt | 339 | contains "rc=0"
C56 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\GPU1_OTHERS_241.txt | 11 | contains "Sat Dec 12 21:24:31 2026"
C57 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\GPU1_OTHERS_241.txt | 7 | contains "1664113, 6428 MiB"
C58 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1038_02_console.txt | 25 | contains "9668MiB"
C59 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\GPU1_OTHERS_241.txt | 3 | contains "32607 MiB, 12743 MiB, 19407 MiB"
C60 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LONG_241.txt | 13 | contains "RESULT FAIL 6/9"
C61 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LONG_241.txt | 48 | contains "2026-12-12T22:45:24.891"
C62 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LONG_241.txt | 9 | contains "segments started: [0, 1, 2, 3, 4, 5, 6]"
C63 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\RECHECK_LONG_241.txt | 55 | contains "2026-12-12T22:53:43"
C64 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\recheck_long_241.sh | b64e599d3f37669557f7f91ab88013e5afef592c646a9b07f471b579d8ceb500
C65 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LONG_241.txt | 35 | contains "2026-12-12T22:43:09.175"
C66 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LONG_241.txt | 16 | contains ""start": 1797086619.4151547"
C67 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\RECHECK_LONG_241.txt | 20 | contains "23.1 s"
C68 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\RECHECK_LONG_241.txt | 16 | contains "PASS []"
C69 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\GPU1_OTHERS_02_241.txt | 16 | contains "Sat Dec 12 22:23:08 2026"
C70 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\GPU1_OTHERS_02_241.txt | 17 | contains "Sat Dec 12 22:29:33 2026"
C71 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\GPU1_OTHERS_02_241.txt | 10 | contains "3426 MiB"
C72 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\GPU1_OTHERS_02_241.txt | 11 | contains "5092 MiB"
N01 | nocode | my statement of state, plan and choice at writing
```
