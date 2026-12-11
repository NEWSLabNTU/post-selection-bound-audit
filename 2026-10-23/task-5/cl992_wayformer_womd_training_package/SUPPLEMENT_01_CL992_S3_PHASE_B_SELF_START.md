# CL992-S3 supplement 01: start phase B on your own phase A pass; the reviewer checks afterwards

Tier 2 - if this is wrong, phase B writes about a terabyte on 142 and spends CPU hours on 142 and 241 before a defect in phase A is seen; recovered by: phase B writes into new directories, changes no existing file and can be redone; the reviewer's later check can stop it at a step boundary; no training follows from it.
Action: run [C01][C02]

Written 2026-12-06 16:02, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C03].
Recipient: the executor of `DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md` [C04]. The owner forwards the two together. Read the dispatch first, then this supplement.

- Inputs: the dispatch and the files it binds. Write targets: as the dispatch, plus the go record of section 2. Downstream use: phase B starts without waiting for the reviewer; the reviewer gates phase A and the go record while phase B runs. Possible spend: as the dispatch.

The owner's words: “phase A 机检全过、盘线达标、没有停报项即进 phase B，审查方事后核；有停报项照旧停” [C05]. S1 is signed on package r3 with no change to its text: “负责人签 S1（r3，第 9 条那句保留）” [C06]. The cache specification is therefore r3 section 1.4 items 3–6 as bound in the dispatch, and the dispatch's condition for a changed S1 text does not arise [C07][C08].

## 1 What this replaces

In the dispatch, three passages tie phase B to the reviewer's written acceptance of phase A: the sending condition [C09], the closing line of step 1 [C10] and the heading of phase B [C11]. They are replaced by sections 2 to 4 below. The owner forwarding this supplement approves phase B under the conditions of section 2 [C05]. Nothing else in the dispatch changes: constraints, steps, properties, throttle, running rules, write paths and the access block stay as written [N01].

## 2 Start phase B yourself when all three hold

Deliver phase A as section 6 of the dispatch describes. Then check the three conditions below. If all three hold, write the go record and start phase B step 2 [N01].

1. **Machine checks all pass** [N01]:
   - step 0 passed: every digest of dispatch section 2 equal, the dispatch CLAIMS file ends in `RESULT: PASS` and records the digest of the bytes you received, and no contradiction was found [N01];
   - every check of your acceptance plan that can run in phase A has run on its stand-ins, each case written to pass passed, and each single-field violation was detected [N02];
   - the plan's digest was recorded before its first run;
   - your phase A report passed commit_gate.
2. **Disk lines met** [N01]:
   - for 142 `/tmp3`, 241 `/mnt/evo`, and the PC relay disk if you use one, a `df -B1` reading taken after the phase A delivery shows available bytes of at least your peak-space estimate plus your pause line for that disk [C12];
   - a `free -b` reading on 142 taken at the same time shows available memory of at least your reserve [C12];
   - nothing is planned on 142 `/home` [C13].
   The estimates, lines and reserve are those of your phase A delivery, each with its basis. Neither the 243 limit nor the 241 pause line of earlier builds is borrowed [C14].
3. **No stop item.** A stop item is any of the following [N01]:
   - a step-0 contradiction backed by a file or raw output;
   - a Class A failure of dispatch section 7 [C15];
   - a stop class of check discipline v4 [C16];
   - the 142 config digest or `unitraj_root` differs from the reading the dispatch records [C17];
   - in the 142 tree, the two exception locations or the `base_dataset.py` counting lines differ from the registration's (r3 says to stop and report in that case) [C18];
   - a throttle baseline that cannot be established, which the dispatch already treats as a stop [C19];
   - a new directory of dispatch section 8 that already exists [C20].
   These are reported in the phase A delivery but do not stop phase B, because they bear on training and not on the cache [N01]:
   - how the OneCycleLR total steps and any termination condition are derived in the 142 tree; r3 stops a hard-coded value before training [C21];
   - other files on the writer's call path that differ between the 142 tree and the tree CL211 used, each with its diff.

**Go record.** Before phase B writes anything on a server, write `T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\GO_PHASE_B.md` [N01]. It holds:
- one row per condition above, with the evidence path, the observed value and the value it was held against;
- the SSH log numbers of the disk and memory readings, and the clock time;
- the digest of the phase A report.
Its claims block passes commit_gate. Then start phase B step 2.

## 3 With a stop item

Phase A ends as the dispatch says: deliver and stop. Phase B waits for the reviewer's written acceptance [C10][C11]. A stop item met during phase B stops it as before [C15].

## 4 The reviewer's check afterwards

- The reviewer gates the phase A delivery and the go record while phase B runs. Keep reading the reviewer's records for this line at each step boundary [N01].
- If a reviewer record names a defect, stop phase B where that record says, or at the end of the current step if it names no point. Keep everything and wait for the ruling. Do not undo or delete anything [N01].
- Phase B is accepted, and the training dispatch is written, after the reviewer has accepted phase A and gated phase B, not before [N01].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl211_womd_train_repilot
READ   | pc  | T5\cl447_wayformer_train_h5_build\code
READ   | pc  | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md
READ   | pc  | T5\cl465_a100_repack\remote
READ   | pc  | T5\cl205_womd_training_registration
READ   | pc  | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2
READ   | 142 | /home/thsxw/cl464
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1
READ   | 241 | /mnt/evo/thsxw/womd_train/raw/training
READ   | 241 | /mnt/evo/thsxw/womd_train/converted_v2
READ   | 241 | /mnt/evo/thsxw/womd_train/cache_v2
READ   | 241 | /mnt/evo/thsxw/womd_train/cl211_logs
READ   | 241 | /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
WRITE  | 241 | /mnt/evo/thsxw/womd_train/cl992_s3
FORBID | 241 | /mnt/evo/thsxw/womd_eval
FORBID | 243 | *
FORBID | 118 | *
FORBID | pc  | T5\cl992s_wayformer_womd_sealed_prior
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl149_seed2_usability_gate
```

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15 with a prefix allow-list; the general 241 wrapper is still ssh_log.py, as the dispatch binds. Do not send with the variant.

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C04 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C05 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_3.txt | 3 | contains "phase A 机检全过、盘线达标、没有停报项即进 phase B，审查方事后核；有停报项照旧停"
C06 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_3.txt | 3 | contains "负责人签 S1（r3，第 9 条那句保留）"
C07 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 1ade79da6afde119f66dad306c8e112977e8009f6744ff08813df966c4714d69
C08 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 13 | contains "If the S1 text finally signed changes the cache specification"
C09 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 11 | contains "approval of phase A now and of phase B after the reviewer's written acceptance of the phase A delivery"
C10 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 73 | contains "Deliver phase A (section 6) and stop."
C11 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 75 | contains "Phase B (after the reviewer's written acceptance of phase A reaches you, not before"
C12 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 71 | contains "a peak-space estimate and a pause line for 142 `/tmp3`, 241 `/mnt/evo` and the PC relay disk if used; a memory reserve on 142"
C13 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 88 | contains "Write nothing on 142 `/home`"
C14 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 71 | contains "The 243 limit and the 241 pause line of earlier builds do not carry over"
C15 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 124 | contains "Class A (stop)"
C16 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C17 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 48 | contains "recheck both on 142 at step 1"
C18 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 79 | contains "不同就先停报，不按相似报错放行"
C19 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 86 | contains "With no valid baseline, stop and report"
C20 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 124 | contains "a new directory already exists"
C21 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 57 | contains "开训前停报，由负责人裁定，执行方不猜步进单位"
N01 | nocode | a requirement on the executor or the reviewer's procedure, not an assertion about what existing code does
N02 | nonacceptance | refers to the must-fail column of the executor's own acceptance plan; the cases are written in that plan, not here
```
