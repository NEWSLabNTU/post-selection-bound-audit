# CL1058 delivery, preparations: let seed 06's chain go on after a failure of seed 07, and the noise sets of seeds 07 and 08 from a sealed ledger [C01]

Tier 1 - if this is wrong seed 06's chain loses the rest of its one attempt, or a noise set is made from the wrong ledger; recovered by: nothing here ran for real, and the rehearsal can be repeated [N01].
Action: none

Written 2026-12-13 00:43, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under release CL1058 sections 3.3, 4.1 and 4.4 [C01], skills release `T5\cl635_skills_release_active`, reviewer tools v6.

**Result.** Both preparations hold their properties F-1 and Z-1 to Z-3 in the rehearsal [C02][C03]. The released bytes of the waiters, the hand-over program and the step program are unchanged [C04].

**What I need from you**
1. A release for `step_failed_let_go_241.sh` [C05]. It is final now. I would send it after you have decided on a failure of seed 07 [N01].
2. A release for the later steps of seeds 07 and 08, by the tool's digest [C06] and the rule in section 3, so that you need to release once.

**One thing to know before steps 1 to 3 of seed 07 are sent:** all three have to be there at the same time; with step 3 missing, seed 07's ledger does not start (section 4). Your release already sends them together. I will look that step 3 is there before segment 1 ends [N01].

Steps 1 to 3 have not been sent: seed 07's training has not ended [N01].

## 1 F-1: let go after a failure

One script, one program in tmux, `code\cl1058\let_go.py` [C07]. It calls the released resume step and puts another condition in front:

| At the moment it is sent | What it does | Rehearsed as |
|---|---|---|
| The start step (step 2) has ended "stopped" and no program of seed 07 can take the card | Gives the release file its name back; seed 06's chain goes on with its next segment | fa: segment 1 of seed 07 fails [C08]; fb: segment 2 fails [C09] |
| The start step still runs | Stops, renames nothing | fc [C10] |
| The start step has completed | Stops, renames nothing; step 3 still works afterwards | fd [C11][C12] |
| The start step has stopped, but a program of seed 07 is still at work | Stops, renames nothing; a second attempt after that program has ended lets go | fe [C13][C14] |

The last row was not in your property. The start step also stops when its hand-over cannot start, while segment 1 of seed 07 is already running. Letting seed 06 go on then could put two programs of ours on the card.

Each attempt has its own folder (`…_a1`, `…_a2`), because a step runs once.

## 2 Z: zero gates and positive sets from a sealed ledger

| Part | What it is |
|---|---|
| `code\cl1058\make_later_release.py` [C15] | The released tool `make_p7g_release.py` without the ledger segment: the ledger's seal digest is an argument. 14 changed places, by `scripts\patch_later_release.py` [C16] |
| `code\cl1058\later_step.py` [C17] | One step in tmux on 241. It waits until the start step of that seed has completed, the chain before has completed, and no other program of ours can start a segment. Then it checks the seals, forms the threshold by the released rule, and starts the released waiter |
| `code\cl1058\make_cl1058.py` [C06] | Writes both scripts on the PC |

| Property | Holds in | Found when broken |
|---|---|---|
| Z-1 like seed 06 | seeds 07 and 08 in the rehearsal [C18][C19]; seed 07 on the real material [C20] | windows, threshold, code, zero-gate seal, order, allocator, amplitude, checkpoint, one at a time [C21][C22] |
| Z-2 the ledger the start step sealed | seeds 07 and 08 [C23][C24] | another seal, another seed [C25][C26]. In action nothing was placed: ledger replaced [C27], ledger of another seed [C28], not sealed [C29] |
| Z-3 once, and one at a time | 38 runs of three seeds [C30] | a run twice [C31], an overlap [C32]; a second start is refused [C33] |

- **Order of the card.** Seeds follow one another: seed 07's noise after seed 06's chain, seed 08's after seed 07's. If seed 08's main steps are waiting or running when seed 06's chain ends, seed 07's noise waits for them [C34]. If they are set to hold seed 07's noise chain, they go in after its running segment [C35].
- **Real programs.** On 7 invented windows, with a stand-in model on the CPU, the released waiter ran the real zero gates and the ten positive sets from a ledger the real program had sealed: 11 segments sealed [C36][C37].
- If the start step stopped or the chain before failed, the later step stops and places nothing [C38][C39].

**A correction to my stand-ins.** The stand-in ledger of CL1038 wrote a field `segment` into its header. The real ledger header does not have it; it has `kind`, `seed` and `reference_seal_sha256` [C40]. The new step checks those three, and the new stand-in writes them [C41]. Nothing in CL1038 read that field.

## 3 Proposal for one release of the later steps

After a seed's main ledger is sealed I run the tool [C06] on its landed manifest, then `check_z.py` [C42]. The step may be sent if that ends with RESULT PASS [C20] and the programs packed in it have the digests listed here [C07][C15][C17]. For seed 07 the chain before is `waiter_s06_later`, for seed 08 `waiter_s07_later`. The step can be sent at any time after the start step; it waits by itself.

If the coordinator lets seed 07's failed segment be made again by another step, the later step needs that step's name in its config. The tool takes one name today; I would add it then [N01].

## 4 What went wrong on the way, and what it means for seed 07

- **tmux matches the beginning of a name.** `tmux has-session -t NAME` finds a session whose name begins with NAME; if two begin so, it finds none [C43][C44]. In rehearsal 02 the later step's own session was taken for the waiter's, and nothing was armed [C45]. I renamed the step and the new tool asks for the exact name [C46].
- **The same line is in the released tool for seed 07's ledger** [C47]. It asks for `wfp7_s07_main`. Steps 2 and 3 are called `wfp7_s07_main_first_2_start` and `wfp7_s07_main_first_3_resume`. With both there, the line finds none and the ledger starts. With step 2 alone it stops [C48]. No change of bytes is needed as long as the three are sent together. Should step 3 be gone before segment 1 ends, the ledger does not start, segment 1 stays sealed, and the chain stays held; I would report.
- **Rehearsal 03 failed at gate V** [C49]: my driver made the ledger with 1 CPU thread, the waiter runs its segments with 4, and gate V compares bit by bit. This concerns the CPU rehearsal. In production both are started by the released waiters with the same settings. I gave the driver the same settings (05 and 07); the gate was not touched.
- **Rehearsal 04 failed 3 of 46 checks** [C57]. All three causes were in my driver. 01 and 04 ran at the same time under the same tmux names [C58]. My driver waited for an event `segment_start`; the older waiter of segment 1 logs its launch and then runs the segment, with no such event in between [C60]. So the let-go step of case fc was sent four minutes late; by then the start step had completed, and the step refused for that reason [C61]. In za I took the moment of asking before the pause had been asked for; it is now the moment the pause takes the release file, as in CL1038. No check and no program under test was changed for this [C59]. 06 is the whole set again.
- **Rehearsal 01** ran with version 1 and failed for the tmux reason [C48]. Four of its steps were still waiting when I last looked [C58]. I sent no signal; they end by their own limit [N01].
- Earlier versions are kept in `code\superseded\cl1058_v1` to `_v3`; the changes and reasons are in `scripts\patch_cl1058_v2.py` [C50], `patch_cl1058_v3.py` [C51] and `patch_cl1058_v4.py` [C59].

The plan's digest was recorded at 00:27:51 [C52]; the first run began after that [C53].

## 5 The search without exclusions (your section 4, item 4)

The command, word for word, with its output, is in `records\FIRST_SEARCH_CALLS_6_7.txt` [C54], taken from this session's own log.
- **Directories, all recursive:** `cl992_wayformer_womd_training_package`, `cl443_wayformer_plan_v0_3`, `cl807_wayformer_noise_production`, `cl308_womd_noise_controls_presealing`, `cl471_wayformer_training`, `cl436_womd_reader_implementation\k31_cl1027\wf`, `cl1014_wfwomd_p5_and_n0_gates`, all under T5 [C54].
- **Files:** `*.py`, `*.md`, `*.sh`, `*.json`. Names with truth, sealed and the like were not excluded, so grep opened any such file there.
- **Correction:** I wrote in the CL1038 delivery that it printed file names only. The same command also printed lines of `WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md`, and would have printed matching lines of `*.py` in cl807 and cl992. None of the printed names carries a protected word.
- An earlier search of the same kind, for question 1, was refused by the permission check and did not run.
- I have not looked whether protected files exist in those directories: that would mean listing them [N01].

## 6 Also

- Rehearsals ran in `wf_p7_cl1020/rehearsal_cl1058_01` to `_07`, on the CPU. Nothing of the last two is left running [C55][C56].
- Nothing was placed in the real RELEASE folder. No evaluation label was read. No subagent was used. No waiting program was touched [N01].
- CL1055 reached me, and its digest fits. I have asked the owner whether to go ahead and have no answer yet, so I have not started [N01].

```access
READ   | pc  | T5\cl1058_gate_cl1038_wfwomd_main_first
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl1058_gate_cl1038_wfwomd_main_first\RELEASE_CL1058_WFWOMD_S07_MAIN_FIRST_r4.md | 50c609c990be52eeecd36658c183a951d1a4cb37b72e0d02ddf9a7d941229485
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 53 | contains "RESULT PASS"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_07_console.txt | 18 | contains "RESULT PASS 6/6"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 6 | contains "PASS"
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1058\s07_failed_let_go_a1\step_failed_let_go_241.sh | 4a0d086158161829b8a3867c8e63689014d570312abd21bade5ebf8bbdd3fcd7
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\make_cl1058.py | 7c976939740d3591c7cc1ae37060b0b494b99f5f418a96c8e604bb44d7d6dbdb
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\let_go.py | 586d8306052df9149037dd0296916354e1c0371af34c2d96962cf5057278b553
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 12 | contains "PASS []"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 19 | contains "PASS []"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 10 | contains "PASS the start step has not ended; nothing was moved"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 24 | contains "PASS the start step ended with status completed, not stopped; nothing was moved"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 25 | contains "PASS"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 23 | contains "PASS"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 47 | contains "PASS"
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\make_later_release.py | 0c81a4133bc560e6925c3df2d79e24f3af521b66ebc55422f0419c4895ff8cb2
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\patch_later_release.py | a4e0fd4f3b90f084d3aa97d07216cca81aee1101e5c8556c67257bb15f90ebad
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 7f0f82bc8d0041e271db50cb61167f16aeea5828738a5d2242f57c76a8933e0c
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 31 | contains "PASS []"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 33 | contains "PASS []"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_Z_2_console.txt | 12 | contains "RESULT PASS 11/11"
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | ea51c118bb0e6f8f088e74762244f2a8e91203fc02637d68f658965b57b23d8a
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_Z_2_console.txt | f233f0d05b092fcf190031af8eb3e890b229f13cf0e1a24eddfae16fabbf2f67
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 32 | contains "PASS []"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 34 | contains "PASS []"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 41 | contains "PASS"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 42 | contains "PASS"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 26 | contains "PASS the ledger: the seal is not the one the main step recorded"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 45 | contains "PASS segment 1 or the ledger is of another seed"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 48 | contains "PASS the ledger is not sealed"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 27 | contains "PASS"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 43 | contains "PASS"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 44 | contains "PASS"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 9 | contains "PASS"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 30 | contains "PASS"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 46 | contains "PASS"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_07_console.txt | 15 | contains "PASS"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_07_console.txt | 16 | contains "PASS"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 50 | contains "PASS the step that seals the main ledger did not complete"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 51 | contains "PASS the chain before this one ended with status failed"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\action_ledger.py | 152 | contains "kind='formal full-action ledger', seed=p['seed']"
C41 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058_rehearsal\stub.py | 78ec61e3aa6427c0c75e257b34e675f05108e875c75f9aad08b38bcd4efa652a
C42 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058_rehearsal\check_z.py | 80f006d59c1fe5d7a9dcd3e809129796c0affba124da1174c5788f684601b213
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\TMUX_PREFIX_241.txt | 6 | contains "ASK [x_s07_main] found"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\TMUX_PREFIX_241.txt | 9 | contains "ASK [x_s07_main] not found"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_C58_02_241.txt | 59 | contains "STOP tmux session exists"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\make_later_release.py | 78 | contains "tmux has-session -t '={session}'"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_release.py | 72 | contains "if tmux has-session -t {session} 2>/dev/null"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_C58_01_241.txt | 25 | contains "handover\": \"stopped"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_C58_03_241.txt | 22 | contains "trajectory differs from the formal ledger"
C50 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\patch_cl1058_v2.py | e41d2b2514af619df95791748aa3653d85a29b748ffc79b94974d462dcbaf5fc
C51 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\patch_cl1058_v3.py | 6d60421ca7460ff56b38f5d3895f645a30cf0e08b540df8f0e0c174aa87aa0ac
C52 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1058_Z.txt | 12 | contains "2026-12-13 00:27:51 +0800"
C53 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_CL1058_01.txt | 24 | contains "2026-12-13 00:28:15"
C54 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_SEARCH_CALLS_6_7.txt | 7bf51314020c3338c48f7c115dc053ff5a7ffa63f4bc8220272bda1005df541b
C55 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_06_console.txt | 52 | contains "PASS []"
C56 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_07_console.txt | 17 | contains "PASS []"
C57 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_CL1058_04_console.txt | 56 | contains "RESULT FAIL 43/46"
C58 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_C58_04_241.txt | 48729a9287e3fd8b24f79ef351b69ff5435cf35de0f2ae001c25fe3eae16c97e
C59 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\patch_cl1058_v4.py | 3b231bc9cc01675a6b3a8a46f19e0d41d185aacad9568010e3f0b3100340be32
C60 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 150 | contains "event('launch'"
C61 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_C58_04_241.txt | 123 | contains "the start step ended with status completed, not stopped; nothing was moved"
N01 | nocode | my statement of state, plan and choice at writing
```
