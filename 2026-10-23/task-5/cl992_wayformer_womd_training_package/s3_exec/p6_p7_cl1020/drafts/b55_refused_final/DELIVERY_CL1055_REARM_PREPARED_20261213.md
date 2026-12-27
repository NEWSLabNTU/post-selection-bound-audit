# CL1055 delivery: start seed 06's first segment again, as it was, after lack of memory on GPU1 [C01]

Tier 1 - if this is wrong a real failure is run again as a memory failure, or the card stays empty until a release; recovered by: nothing here ran for real, the failed files are kept, and the rehearsal can be repeated [N01].
Action: none

Written 2026-12-13 01:40, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under dispatch CL1055 [C01], skills release `T5\cl635_skills_release_active`, reviewer tools v6. The owner's word to start reached me at 00:47 on 12-13 [N01].

**Result.** The method holds R-1 to R-6 in the rehearsal [C02][C03]. The waiting program, its release file and its threshold were not touched [N01].

**How it works.** After a failure for lack of memory, the failed folders are renamed. Then the same waiter is started by the same command with the same config and the same release file. So every name stays as it was, and the hand-over, the later segments and your three steps for seed 07 need no change.

**What I need from you**
1. A release for `segment_1\step_rearm_241.sh` [C04]. It can be sent before the failure (then it watches) or after it [C05]. Before the nuPlan fit ends is best; the earliest time for that is 07:33 [N01].
2. A release for `ledger\step_rearm_241.sh` [C06], the same for seed 06's ledger. It probably runs longer than segment 1, so it meets the other user for longer; I have no timing on the card [N01].
3. The hold of 300 seconds in section 2 [C07].

Until then your present rule stands: a failure stops the line and I report [N01].

## 1 Step 0: two points where the dispatch and the files differ

- **The waiter that waits for segment 1 is not the file you read.** It runs `code\p7\waiter.py` [C08], the one its code list names [C09]. The file you bound is the later chain's waiter.
- **One good reading is not enough for it.** It starts after two in a row [C10], 15 seconds apart [C11]. Your decision in section 2 does not depend on this.
- This older waiter keeps no card readings while a segment runs. The step does that itself, every 5 seconds [C12].

## 2 R-3: how long to wait, and why

Source: my idle waiter `waiter_s06_r2`, which has written the free memory once a minute since 16:16:44 [C13]; 512 readings, taken without our own fit's memory [C14][C15].

| What | Value |
|---|---|
| Time in which the card would have held the threshold | 460 of 512 minutes [C15] |
| Length of the lows between two highs less than 10 minutes apart | 2 to 4 minutes [N02] |
| A 15-minute run would have survived, after a hold of 1 / 5 / 15 minutes | 0.83 / 0.86 / 0.86 [C16][C17][C18] |
| A 60-minute run, after a hold of 1 / 5 / 15 minutes | 0.60 / 0.62 / 0.63 [C19][C20][C21] |

- **Proposal: 5 minutes.** It passes over every short low in the record. A longer hold gains next to nothing: the other user's next rise does not depend on how long it has been quiet.
- **The limit of any hold.** It cannot see the next job coming. If the 8.5 hours of the long record are typical, a segment of one hour fails in about four of ten starts, and two further starts can be used up. I have not measured how long segment 1 or the ledger takes [N01].
- **Checked against a reading every 5 seconds**, 00:49:53 to 01:39:56 [C52]. Four lows between two highs, the longest 51 s [C53]. A hold of 60 s or more takes none of them for a start [C54]; a hold of 30 s takes one [C55].
- **The card is fuller now than in the long record.** In these 50 minutes it would have held the threshold for 83 seconds in all [N03]; the other user had two processes. If that lasts, segment 1 waits; I report if it has not started two hours after the fit ends, as you asked.
- **The first start has no hold.** The waiter starts after two good readings 15 s apart, so it can start in a low of 51 s and fail. That uses up the first start, not one of the two further ones. I changed nothing there, because its bytes are released.

## 3 The real order, step by step

| Step | Who runs | Reads | Leaves | Can fail here, and what is lost |
|---|---|---|---|---|
| 1 | waiter of segment 1 (as now); the re-arm step beside it, or not yet sent | fit exit, release, card | `launch` with its reading | nothing new |
| 2 | segment 1 on the card; the step reads the card every 5 s [C12] | - | `card.jsonl` | out of memory: the card time so far |
| 3 | waiter writes `EXIT.json` failed and ends; the hand-over sees that, stops and ends | - | as today | - |
| 4 | the step judges | last error of the console, seal, readings before and after, release file | event `failed` with both readings | any other failure, or the third: it stops, nothing is renamed, I report |
| 5 | the step waits until both programs and their tmux sessions have ended, renames the release aside, then the folders | config and release digests | event `moved_aside` with old and new names | a name taken or a digest differs: it stops before it renames |
| 6 | the same waiter and hand-over start again, without a release file | - | fresh folders under the old names | other code, config or allocator: it stops; the release stays aside, so nothing can start |
| 7 | the step holds | card every 5 s | - | the card falls: the count begins again, without end |
| 8 | after 300 s without a break the release gets its name back | release digest | event `moved_back` | the card falls before the launch: the release is taken away again [C22] |
| 9 | the waiter takes its two readings and starts segment 1 | release, card | `launch` | as step 2; at most two further starts [C23] |
| 10 | sealed: hand-over, then the later chain | as today | as today | the step ends when the hand-over is done |

In steps 5 to 8 no program of ours is on the card. The time between a failure and the next start is at least 300 s plus about half a minute.

**Files of failed attempt N** (N = 1, 2), all in `wf_p7_cl1020` [C24]:

| What | Kept as |
|---|---|
| Output folder `sets/s06_reference_xy30` (START.json, FAILED.json, what was written by then) | `sets/s06_reference_xy30.failed_N` |
| Waiter folder `waiter_s06_x` (events, parameters, console, EXIT.json) | `waiter_s06_x.failed_N` |
| Hand-over folder `handover_s06` | `handover_s06.failed_N` |
| For the ledger: `sets/s06_full_actions`, `waiter_s06_later` | the same ending; no hand-over folder is renamed |
| Release file while the card is held | `RELEASE_P7_S06_X.json.waits_for_rearm`, and back |
| The step's own record | `s06_rearm_segment_1/events.jsonl`, `card.jsonl` |

Files of a third failure stay under their plain names.

## 4 The properties

| Property | Holds in | Found when broken |
|---|---|---|
| R-1 only this failure | one failure, three failures, the ledger [C25][C26][C27] | another error [C28], alone on the card [C29], the other user had left [C30], sealed and then out of memory [C31] |
| R-2 the same start | one digest each for parameters, code, config, release [C32]; commands equal to those run on 241 [C33] | parameters, code, allocator, a missing failed folder [C02] |
| R-3 not in a low | lows of 2 s and 3 s with a hold of 4 s: no start [C34]; by the driver's own timeline [C35] | a start on one reading [C36] |
| R-4 at most two | stops after the third failure [C23] | a fourth start [C37] |
| R-5 one program, and the rest goes on | hand-over and twelve later segments once each [C38] | overlap [C39], no hand-over [C40] |
| R-6 in tmux | parent is the tmux server [C41]; a run whose connection was closed finished by itself [C42] | - |

Also: without any failure the step changes nothing [C43]. If another step holds the release file, it stops [C44].

## 5 What is covered and what is not

- **Covered:** segment 1 of seed 06, and seed 06's ledger, because it is the first segment of its chain.
- **Not covered: zero gates and positive sets.** The segments before them are sealed, so the same release file cannot be used again. After such a failure you would have to release the remaining segments anew.
- **Not covered: seed 07's two main segments.** Step 2 stops at the first failure, and step 3 with it. The waiter could be started again in the same way, but the two steps could not. After such a failure seed 06's chain stays held until you decide, as you ruled.
- **Seed 07's step 1 and the ledger.** If step 1 is waiting when seed 06's ledger fails, it stops and the three steps must be sent again. If it already holds the release file, the re-arm step stops.

No released byte had to be changed for any property.

## 6 Differences between the rehearsal and the real case

- The segment, the card and the other user's memory are stand-ins. The lack of memory is torch's own exception class with a text I wrote; I have no console of a real one on this card. If the real last line is worded differently, the step stops and starts nothing.
- The hold was 4 s in the rehearsal, 300 s in the package. The waiters read every 0.5 s or 3 s, in the real case every 15 s.
- The other user was played by two processes of root.

**What went wrong on the way.** Rehearsal 01: 19 of 23 [C45]; my stand-in segment ended before the driver raised the memory. Rehearsal 02: 47 of 48 [C46]; one altered log had three faults where it was to have one. Both were in my driver; the checks and the step are unchanged since the first run [C47]. 03 and 04 passed [C48][C42]. In 05 I added the case "sent after the failure", which is not in the plan [C05]. Two stand-in waiters of 01 were left waiting; I freed their stand-in card and they ended by themselves [C49].

**One write outside this dispatch's folders.** Since 01:07 a read-only recorder of GPU1 runs in tmux on 241 and writes to `wf_p7_cl1020/observer_gpu1_a01` [C51]. The ground is the owner's word of 00:47 to move waiting tasks into the server's tmux, and the write line for `wf_p7_cl1020` in release CL1058 [N01]. It ends by itself after 72 hours. Nothing else of mine on 241 hung on an SSH connection.

The plan's digest was recorded before the first run [C50]. No subagent was used. No evaluation label was read [N01].

```access
READ   | pc  | T5\cl1055_wfwomd_gpu1_cotenant_oom_rearm
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1055_*
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/observer_gpu1_a01
```

```claims
C01 | sha | T5\cl1055_wfwomd_gpu1_cotenant_oom_rearm\DISPATCH_CL1055_WFWOMD_GPU1_COTENANT_OOM_REARM.md | d74e3a25ec22ee852a48d784d4aaf66988d39b5cfff882bd7fec38ff9beaccca
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 59 | contains "RESULT PASS 53/53"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_04_RESULT_console.txt | 24 | contains "RESULT PASS 23/23"
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1055\segment_1\step_rearm_241.sh | 153fc3fe399d1718e33a212a5d7dac81097e586ded3e953877fb2e6b9fb8ca60
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 47 | contains "PASS"
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1055\ledger\step_rearm_241.sh | d0292cde0623008367b79273f41ddd08811cd70ef91f01d6df5688d2551d33a3
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1055\segment_1\STEP_REARM.json | 13 | contains "300"
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 896d36d039faaf7c52d8f45928a47bef6b54905231437937b76ea3fb7cb39930
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06\CODE_MANIFEST.sha256 | 4 | contains "896d36d039faaf7c52d8f45928a47bef6b54905231437937b76ea3fb7cb39930"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 140 | contains "if held == 2"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\WAITER_CONFIG_S06_X.json | 7 | contains "15"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1055\segment_1\STEP_REARM.json | 18 | contains "5"
C13 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\GPU1_DECISIONS_241.txt | 6c03eb2f196e0cd89744d91da0d4d8ceb6a282502da18eaeac1e1b980b2c9a15
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOLD_PERIOD.txt | 1 | contains "readings 512 usable 512 2026-12-12T16:16:44"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOLD_PERIOD.txt | 3 | contains "460 of 512"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOLD_PERIOD.txt | 36 | contains "0.83"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOLD_PERIOD.txt | 38 | contains "0.86"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOLD_PERIOD.txt | 40 | contains "0.86"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOLD_PERIOD.txt | 52 | contains "0.60"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOLD_PERIOD.txt | 54 | contains "0.62"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOLD_PERIOD.txt | 56 | contains "0.63"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 52 | contains "PASS"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 13 | contains "PASS failure 3 for lack of memory; 2 re-arms are the limit"
C24 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_C55_04_241.txt | 976818b1573142f047f1f2c8ce74349853519393e26d81a2d07be36f9a288af1
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 27 | contains "PASS []"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 14 | contains "PASS []"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 21 | contains "PASS []"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 10 | contains "PASS"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 9 | contains "PASS"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 12 | contains "PASS"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 8 | contains "PASS"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 28 | contains "PASS []"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_PC_CL1055_2.txt | 11 | contains "RESULT PASS 10/10"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 11 | contains "PASS"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 29 | contains "PASS []"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 40 | contains "PASS"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 41 | contains "PASS ['4 starts']"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 31 | contains "PASS []"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 43 | contains "PASS"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 44 | contains "PASS"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 7 | contains "PASS ['tmux: server', 'tmux: server', 'tmux: server']"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_04_RESULT_console.txt | 24 | contains "RESULT PASS 23/23"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 45 | contains "PASS"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_05_console.txt | 19 | contains "PASS"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_01_console.txt | 29 | contains "RESULT FAIL 19/23"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_02_console.txt | 54 | contains "RESULT FAIL 47/48"
C47 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1055\rearm.py | e042e9f11f51a572ea376aa281744353e9f09532f800e663e63b7c89eac20948
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1055_03_console.txt | 54 | contains "RESULT PASS 48/48"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FREE_C55_01_241.txt | 14 | contains "completed"
C50 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1055_PC.txt | 9836557bf3fc51db5d418c9d1d621bcf807aba049faf797de797cda048dda26c
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_RECORDER_241.txt | 42 | contains "parent tmux: server"
C52 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIVE_SECOND.txt | 1 | contains "from 2026-12-13 00:49:53 to 2026-12-13 01:39:56"
C53 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIVE_SECOND.txt | 12 | contains "lows between two highs: 4, longest 51.0 s"
C54 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIVE_SECOND.txt | 14 | contains "0 of 4"
C55 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIVE_SECOND.txt | 13 | contains "1 of 4"
N01 | nocode | my statement of state, plan and choice at writing
N02 | nocode | read from the list of stretches in records\HOLD_PERIOD.txt
N03 | nocode | sum of the four good stretches in records\FIVE_SECOND.txt: 51 + 11 + 16 + 5
```
