# CL1064 section 4: the rest of a later chain goes on after lack of memory - prepared and rehearsed, nothing of it has run on a real chain [C01]

Tier 1 - if this is wrong a real fault is run again as if it were lack of memory, or the card stays empty until a release is written; recovered by: no label is read, and every segment can be made again by a release of 科研（8）.
Action: none

Written 2026-12-13 14:30, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under dispatch CL1055 [C02] and gate CL1064 r2 section 4 [C01], check discipline v4, skills release `T5\cl635_skills_release_active`, reviewer tools v6.

## What I ask for

1. **A release of two scripts, if you want tonight covered**, each to be sent once:
   - `release_cl1064\s06_chain\step_rearm_chain_241.sh`, 84d28a54cac9ae475c833e453590b2cf85627ddff50028891a6b1a4cd7faaee3 [C03]: the rest of seed 06's chain, segments 8 to 11.
   - `release_cl1064\s07_chain\step_rearm_chain_241.sh`, d628104f9c804ac722882eaa5e491ea0287f44a87d88ec43afb17de0bc79f6a5 [C04]: seed 07's chain from the ledger on, eleven segments.
2. **The hold of 300 seconds**, which you left open [C05]. Its ground is in my delivery CL1055 and in `records\HOLD_PERIOD.txt` [C06]; it has not changed.

Both may be sent at any time. A step that comes before its chain exists waits for it [C07]; one that comes while another step holds the chain waits until it was let go [C08]. Until a release comes, a failure stops and I report, as now.

**How likely it is to be needed:** low. Seed 06's chain has sealed eight segments since 03:25 without one failure [C09]. Since 14:28 seed 07's first main segment is on the card and seed 06's chain is held, as planned [C29].

## 1 What the step does

One program per chain, in tmux on 241. It watches the chain's waiter and reads its records. It uses no card.

| Moment | What it does | What is left behind, if it ends there |
|---|---|---|
| The chain is complete | ends | nothing was changed [C10] |
| A segment failed | reads the card, the segment's console and the seals. Goes on only if all of R-1 holds, else stops [C30] | nothing renamed; the chain stands as it does today [C11] |
| Third failure of the same segment | stops | nothing renamed at this failure [C12] |
| Goes on | renames with the ending `.failed_N`: the release file, its sidecar, the failed output folder, the waiter's folder [C31] | all of them kept; without a release file nothing can start [C28] |
| Then | writes the release of the rest under an aside name, starts the same waiter with the same config file | a waiter without a release waits |
| Then | looks at the next seed's later step. If that stopped because it saw this chain fail, its folder gets the ending `.stopped_N` and it is started again by its own command | see X-3 |
| It stops or is killed after the renaming | - | the rest stays under the aside name, the waiter waits without a release, nothing is on the card; every sealed folder is where it was. Lost: time, until a person looks |
| The card has held the release's own rule for 300 s without a break | gives the release file its name; takes it away again if the card falls below before the waiter starts | [C13] |

**The release of the rest** is the launched one without the sealed segments. A reference to a sealed segment becomes the digest of its SEAL.json on disk; a reference to one still to come is renumbered. Nothing else changes. The waiter, the threshold, the allocator and the programs are the released ones.

**Why the next seed's step is in it (X-3).** Seed 07's later step, which is on 241 since 14:03, stops for good when it sees seed 06's chain end as failed. The released program does that within seconds [C14]. Without X-3 seed 06 would go on after a failure, but seed 07's chain would not start behind it that night.

**What is lost at a failure that is covered:** the card time of the failed segment, as today, then the hold and the time until the card is free. The failed files are `RELEASE_P7_SNN_LATER.json.failed_N` with its sidecar, `sets\<name>.failed_N` and `waiter_sNN_later.failed_N`, which holds the console and the state file [C28]. A restart of 241 ends tmux and with it this step and the chains, as today.

## 2 Checks

The plan is `ACCEPTANCE_PLAN_CL1064.md` [C15]; its digest and those of all scripts were recorded before each run [C16][C17][C18].

| Run | Result |
|---|---|
| PC, real material: both commands against what the released tools write, the config of the chain that runs now, seed 06's real release cut after a failure at each of its 12 segments | PASS 17/17 [C19] |
| 241, rehearsal 01, stand-ins, 13 scenes | PASS 79/79 [C20] |
| 241, rehearsal 02, the same and scene cp (sent while the chain is held) | PASS 86/86 [C21] |
| 241, rehearsal 03, scene ca, the connection closed after 5 seconds, read by a later one | PASS 29/29 [C22] |

The program under test had the same digest in all three rehearsals, and the two scripts for release carry it [C23][C24][C25]. Between 01 and 02 I added scene cp and property X-4 to the driver and the plan; the first versions are in `code\superseded\rehearse_cl1064_v1`.

| Property | Passes in | Found when broken |
|---|---|---|
| R-1 only after lack of memory beside another user, nothing sealed | seven scenes with a failure that qualifies [C20] | n01, n02, n03; in action cb, cc, cs [C20] |
| R-2 same waiter, config, card rule, allocator; failed files kept | the same | n04 to n07 [C20] |
| R-3 no start in a low | ca: lows of 2 s and 3 s; ct | n08 [C20] |
| R-4 two further starts of a segment at most | cd, cg | n09, n10 [C20] |
| R-5 one program of ours at a time, each segment sealed once, in order | all that complete | n11 [C20] |
| R-6 lives in tmux on 241 | ca; rehearsal 03 | no case; see the plan |
| R-7, your three cases: a sealed segment in the rest or run again; one parameter changed; a digest that is not on disk | all that go on; PC | n12 and n13; n14 and n15; n16. In action ck: a seal on disk was altered, the step stops [C20] |
| X-1 does not touch a release another step holds | - | ch [C20] |
| X-3 the next seed's step | ca, cz | co: it had stopped for another reason and is left alone [C20] |

**Stand-ins and real things.** Real: the waiter, the hand-over, the released release tools, the later step, the step program. Stand-ins: the programs on the card, which raise torch's own exception class; nvidia-smi; the other user's memory; hold 4 s instead of 300 s. Not shown by this: how a real program of ours behaves at a real lack of memory on that card. None has failed so yet.

## 3 What it does not cover

- **Seed 07's two main segments.** Your decision in CL1064 and CL1065 stands.
- **A failure while another step holds the release file**, such as the minutes in which seed 07's step 1 waits for the running segment: it stops, as ch shows.
- **Seed 08's three steps.** If they are on 241 and seed 07's chain fails, seed 08's step 1 stops. The step for seed 07 does not start it again. When you release seed 08, I would make seed 07's step anew so that it knows seed 08's later step.
- **The reading of the chain.** My recorder on 241 ends when a waiter ends. After a failure the step's own events hold the times and card readings; I start a new recorder when I see it.

## 4 Files

- Program `code\cl1064\rearm_chain.py` [C24], generator `code\cl1064\make_rearm_chain.py` [C26], card readings and hold from `code\cl1055\rearm.py` [C25].
- Consoles: `records\CHECK_PC_CL1064_1.txt`, `REHEARSAL_CL1064_01_console_LF.txt`, `REHEARSAL_CL1064_02_console_LF.txt`, `READ_LONG_CL1064_241.txt` (ssh_log #7305, #7307, #7309, #7311) [N01].
- The rehearsals wrote to `rehearsal_cl1055_chain_01`, `_02` and `_03` under the task folder on 241 [N01]. No program of them is left [C27].

```claims
C01 | sha | T5\cl1064_gate_cl1055_rearm_wfwomd\GATE_CL1064_CL1055_REARM_WFWOMD_r2.md | 86eccec961482b5ebac8b8b6c5422fb8f9e649ca1c6d04e282a97023caf4edac
C02 | sha | T5\cl1055_wfwomd_gpu1_cotenant_oom_rearm\DISPATCH_CL1055_WFWOMD_GPU1_COTENANT_OOM_REARM.md | d74e3a25ec22ee852a48d784d4aaf66988d39b5cfff882bd7fec38ff9beaccca
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1064\s06_chain\step_rearm_chain_241.sh | 84d28a54cac9ae475c833e453590b2cf85627ddff50028891a6b1a4cd7faaee3
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1064\s07_chain\step_rearm_chain_241.sh | d628104f9c804ac722882eaa5e491ea0287f44a87d88ec43afb17de0bc79f6a5
C05 | line | T5\cl1064_gate_cl1055_rearm_wfwomd\GATE_CL1064_CL1055_REARM_WFWOMD_r2.md | 20 | contains "现在不定"
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\HOLD_PERIOD.txt | dd330fde189447fe4817c455ae1382639fb331692a72bd658ee759caab568328
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1064_02_console_LF.txt | 70 | contains "PASS"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1064_02_console_LF.txt | 84 | contains "PASS"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WATCH_S07_READ_1429.txt | 44 | contains ""sealed": true"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1064_02_console_LF.txt | 54 | contains "PASS []"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1064_02_console_LF.txt | 9 | contains "PASS"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1064_02_console_LF.txt | 14 | contains "PASS failure 3 of this segment"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1064_02_console_LF.txt | 56 | contains "PASS"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 57 | contains "S.need(chain in (None, 'completed')"
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\ACCEPTANCE_PLAN_CL1064.md | 20b790d213508cb96751b116e3b44a9a794ff2c356d4ba47978ec538e5039d39
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1064_01.txt | 28 | contains "2026-12-13 14:13:02"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1064_02.txt | 28 | contains "2026-12-13 14:16:16"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1064_03.txt | 28 | contains "2026-12-13 14:19"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_PC_CL1064_1.txt | 18 | contains "RESULT PASS 17/17"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1064_01_console_LF.txt | 85 | contains "RESULT PASS 79/79"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1064_02_console_LF.txt | 92 | contains "RESULT PASS 86/86"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_LONG_CL1064_241.txt | 31 | contains "RESULT PASS 29/29"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1064_03.txt | 18 | contains "1d9e2aa0fd018674b453c1122b0d47a1fa601677def4fca611c20223247e1657"
C24 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 1d9e2aa0fd018674b453c1122b0d47a1fa601677def4fca611c20223247e1657
C25 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1055\rearm.py | e042e9f11f51a572ea376aa281744353e9f09532f800e663e63b7c89eac20948
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\make_rearm_chain.py | adad5c7be4e9ffc9a2210a67281a49638cbf79c3bb23e4acf30d1b74e44974c8
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1064_02_console_LF.txt | 91 | contains "PASS []"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1064_02_console_LF.txt | 28 | contains "PASS"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WATCH_S07_READ_1429.txt | 35 | contains ""kind": "launch""
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 180 | contains "judge_chain(n, before, launch)"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1064\rearm_chain.py | 125 | contains "os.rename(x, x + end)"
N01 | nocode | where files are; my statement at writing
```
