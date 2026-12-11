# CL1008 side B r2 (Wayformer WOMD 08): W1 three-strike change rehearsed on 142, waiter ARMED 12-11 14:46

Tier 2 - if this is wrong the 08 read check or training starts on GPU1 in the wrong order, collides with side A, or GPU1 stays idle after 06; recovered by: the waiter stops on every failed step with a record and calls nothing else [C01], the deadline ends it at 12-13 00:00 [C02], and the morning read-back shows its state [C03].
Action: launch [C04][C05][C06][C07][C08][C09]

Written 2026-12-11 14:47, session 「Wayformer WOMD 缓存构建执行」 (side B executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C10].
Recipient: 科研（6）. Supersedes for the waiter, driver, mutants, plan and arm command the r1 delivery `REPORT_CL1008_SIDE_B_S08_WAITER.md` (c8e55324...) [C11]; its other parts stand. Basis: the coordinator's message of 12-11, saved verbatim [C12], with WALK 367c4989... and EVIDENCE fb2855dd... read on disk at those digests [C13].

## 1 The one change (W1)

`s08_waiter_r2.py` (e862867a...) [C04] differs from r1 only in the header comment and in W1 [C14]:
- a nonzero P1 exit is recorded (`w1_nonzero` event; its output kept as `W1_p1_nonzero_<n>.out`), and P1 is rerun after the poll interval (30 s) [C15];
- the third nonzero exit in a row stops W1; `STOP.json` holds the three exit codes as a list [C16];
- an exit 0 ends the run of nonzero exits [C17]; exit 0 without either marker still stops at once (line unchanged) [C18].
Nothing else changed: W2-W7 and the digest check are byte-identical to r1 [C14].

## 2 Rehearsal on 142 (stand-ins), 14:41-14:46

- Placement #2604 added five new files beside the r1 files (none overwritten; each name refused if present) and checked `ARMED_FILES_r2.sha256` [C19]. "Updating ARMED_FILES.sha256" was done as a new file `ARMED_FILES_r2.sha256` (r1 file kept, read-only): the r2 arm command checks that one [C20].
- **Main, #2605:** 17 of 17 cases PASS [C21]. A02 now expects three P1 calls at least the poll interval apart and stop rc [1,1,1]; **A16** (requested: exit 1, exit 1, WAIT, VERIFIED) went on to done; **A17** (my addition: three nonzero exits separated by WAIT) went on to done.
- **Violations, #2605:** 17 of 17 detected [C22]: **M_W1_rc3** (requested: continues after three nonzero exits in a row) fails A02; my additions M_W1_first (stop at the first nonzero, the r1 rule) fails A16, M_W1_reset (no reset on exit 0) fails A17, M_W1_gap (no 30 s gap) fails A02 [C30]; the other 13 as in r1.
- Same results under WSL on the PC first [C23][C24]. Plan r2 with digests recorded before any r2 run [C25][C26].

## 3 Armed

`arm_s08_waiter_142_r2.sh` [C08] ran once at 14:46:30 (#2606): all six armed digests OK, `run_r1` absent before [C29], waiter PID 4124362 in its own session [C27]; its first P1 call returned exit 0, `WAIT_FINAL_RECEIPT 130` (06 at epoch 130) [C28]. It is now in W1, polling every 30 s.
Morning: `ssh142.py ... --script .../read_s08_waiter_142.sh --timeout 60`, read-only, unchanged from r1 [C03]; I run it once tomorrow morning and hand back its output.

## 4 Notes

1. The real P1 script was not rerun before arming (unchanged bytes, X2 in r1); the arm's own first call is that check [C28].
2. Two ASCII-only edits to the r2 waiter comments (Chinese name replaced) before its digest was recorded, so that the mutant script's text read cannot depend on 142's locale.

```access
READ   | pc  | T5\cl1008_gpu1_handover_20261212
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/womd_v1
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1/launch
```

```claims
C01 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter_r2.py | 54 | contains "with open(os.path.join(a.run_dir, 'STOP.json'), 'x') as f:"
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter_r2.py | 18 | contains "DEADLINE_DEFAULT = datetime.datetime(2026, 12, 12, 16, 0, 0, tzinfo=datetime.timezone.utc).timestamp()"
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\read_s08_waiter_142.sh | 6955e1e0a9629525e5a0ff2dccb0210e71ee06db0a6a06a63e8c50273dce2c1e
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter_r2.py | e862867a2e63bc450c471749948eead8e36b9af149351ec86db38add14e46188
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\rehearse_s08_waiter_r2.py | 82d1ffb582fa7200bfef6d4a242e6c784b678da557d516aa03e44863fab582f8
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\mutants_s08_waiter_r2.py | bae02f00ec4b43ad5e4923ef5e972c97d9014c43c1042c67339ba98fda51b2e1
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\make_deploy_cl1008_r2.py | 37694616a25162149b502e2c1eb5d553b90f53e2001aef02940e74e11207dca6
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\arm_s08_waiter_142_r2.sh | 6b7126632f5fb95de9bf45bef8b4efaf1b3c4f097a06e8a4f10c54ef8b9734ba
C09 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\rehearse_main_r2_142.sh | 9a72b26d2a7f17c8566edca91250672be6d6e5207e40a23e9e98668b456071cc
C10 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\CLAIMS_REPORT_CL1008_SIDE_B_S08_WAITER.txt | 2 | contains "c8e55324a6a69ebf01c474d14fc4e52b4544a9b0ac2626b87a6cd0c95d874d64"
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\MESSAGE_2026-12-11_SCIENCE6_CL1008_R2_RELEASE.txt | b10f657175d0f9bdf3e57aede262820d9909c3e4ec481235556ca402b8d69044
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\MESSAGE_2026-12-11_SCIENCE6_CL1008_R2_RELEASE.txt | 7 | contains "WALK 367c4989ffccb0e6d09ce2463c717bda6742c825b9aba53786dc6e3d7266a3a8 and EVIDENCE fb2855ddde41bccaf72c89cdd76dffcbccd2efde8a75f8844bdcf31281bc12b6 read on disk"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter_r2.py | 2 | contains "only W1 changed.  Supersedes s08_waiter.py (8842c805...)."
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter_r2.py | 129 | contains "time.sleep(a.p1_poll)  # retry gap after a nonzero exit"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter_r2.py | 128 | contains "stop('W1', fails, 'P1 script exit nonzero %d times in a row' % len(fails))"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter_r2.py | 131 | contains "fails = []  # an exit 0 ends the run of nonzero exits"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter_r2.py | 137 | contains "stop('W1', rc, 'P1 output holds neither P1_TERMINAL_CKPT_VERIFIED nor WAIT_FINAL_RECEIPT')"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2604_stdout.txt | 39 | contains "DEPLOY_CL1008_R2_OK"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\arm_s08_waiter_142_r2.sh | 8 | contains "sha256sum -c ARMED_FILES_r2.sha256"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2605_stdout.txt | 43 | contains "REHEARSAL PASS 17/17"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2605_stdout.txt | 62 | contains "MUTANTS PASS 17/17 detected"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\LOCAL_WSL_REHEARSAL_r2.txt | 35 | contains "REHEARSAL PASS 17/17"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\LOCAL_WSL_MUTANTS_r2.txt | 18 | contains "MUTANTS PASS 17/17 detected"
C25 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\ACCEPTANCE_PLAN_CL1008_S08_WAITER_r2.md | 0e7c69ddeba51cc6a5adf71dfc4dec5744cc9bb289d2ccebedf6051f7b0deb33
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\PRE_RUN_SHA_cl1008.txt | 20 | contains "r2 appended 2026-12-11 14:36:07 +0800 (clock read in this call), before any r2 run:"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2606_stdout.txt | 13 | contains "4124362 4124359 4124362 Ss"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2606_stdout.txt | 11 | contains "WAIT_FINAL_RECEIPT 130"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2605_stdout.txt | 64 | contains "RUN_R1_ABSENT"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2605_stdout.txt | 48 | contains "MUTANT M_W1_gap (W1 reruns without the gap) case A02: CASE A02 FAIL"
```
