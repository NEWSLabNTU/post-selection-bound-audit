# CL1020-30-R1: P6 and CPU preflight of seed 06 passed, P7 segment 1 release placed and waiting; waiter r2 changes for review; signature column changed [C01][C02][C03]

Tier 1 - if this is wrong P7 segment 1 runs on a wrong file or its speed report misses the other user's memory; recovered by: segment 1 reads no labels and can be redone on your order [C01].
Action: read-only [C04]

Written 2026-12-12 16:30, session 「Wayformer WOMD 缓存构建执行」, for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C05].

## 1 Results

| Step | Result |
|---|---|
| P6 send, 142 | 33 files, 183,141,851 bytes, every digest right before anything was sent [C06] |
| P6 landing, 241 | 6 chunks of one tar, 33 files read back with the listed digests; checkpoint c42d9f59... [C07][C08] |
| CPU preflight, 241 | pass: epoch 150 checkpoint loads strictly, 8 windows finite, second pass identical [C02] |
| P7 release | draft B (f1759020...) placed; the first waiter (code 1af7b766..., PID 260014) reads it as valid [C03][C09] |

The waiter now waits because the nuPlan fit is still on the card [C03]. Segment 1 starts by itself when the fit has exited and the card rule holds on two readings 60 s apart. No GPU has been used so far.

## 2 Waiter r2: what changed and why, for your review

The owner ruled today: use draft B and the first waiter, do not switch to r2; if r2 has changes that must be made, they go to you for review and a new release [C10]. I have not switched.
My supplement 01 asked for r2; that request is withdrawn. Its section 2 on the memory margin still stands [C11].

Full difference: `r2_review\waiter_v1_to_r2.diff` (waiter program alone; the other seven files are the same) [C12][C13].

| Change in r2 | Why |
|---|---|
| One line per decision: time, our process count, free memory, result | 30b section 2 item 3 asks for it; the first waiter writes a line on a state change or once an hour [C14][C15] |
| Every 5 s during a segment: each process on the card, its user and memory | 30b item 4 and R1 section 3 ask for the other processes' memory at start and end; the first waiter records process numbers and total free memory at start, nothing at end [C16][C17] |
| Wall time of the segment in the event line | convenience: the first waiter's two event times already give it |
| `no_process` must be enabled in the config | convenience: the placed release names the other rule |

**My view: r2 is not needed for segment 1.** Neither gap affects the forward or its result. Without r2 this is what the speed report will have:
- time and speed: from the segment's own header [C18];
- our peak memory on 241: from the same header [C19];
- other users' memory at start: total, from the free memory in the launch event;
- during the run: total free memory once a minute. The r2 copy I armed at 16:16, before the ruling, is still reading the card. It waits for a file name nobody will place, so it cannot start anything, and I stop no process [C20];
- at the end: a read-only `nvidia-smi` by me, only if I am there when it ends.

What stays missing: memory per process at the exact end, and the per-decision line in the first waiter. If you need either, please release r2 for a later segment.

## 3 Signature column of the to-do table

By the owner's ruling today, the signature that is needed is the truth read, P9 [C10]. This column replaces the one in `TODO_SERVER_CL992_TO_1229.md` section 2 [C21]; a "no" row still needs your dispatch or release.

| Row | Was | Now |
|---|---|---|
| 1, 3, 6 | no | no |
| 2 waiter for 08 | already given | done |
| 4 P1 and archive | uncertain | no |
| 5 P2 | yes, form uncertain | no |
| 7 P5 | yes | no |
| 8 P6 per seed | yes | no |
| 9 P7 | yes | no |
| 10 P9 truth read | yes | **yes** |
| 11 P10 | yes | no |

Rows 4, 5 and 11 follow from the owner's word "only"; they were not named one by one [N01]. Deletions still need the owner's own words (supplement 25) [N01].

## 4 Next

Batch 2 as R1 section 4 orders: the P5 builder extended to objects beyond the 32 slots, then the program for segment 2, both on stand-ins, each waiting for its own release [C22].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl1014_wfwomd_p5_and_n0_gates
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1020_30_WFWOMD_P6_P7SEG1_S06.md | 911296a0f00e1209b0748a6d93bbbe51510121f1f2d51a0cff1b2c716c6a28b5
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PREFLIGHT_S06_console.txt | 30 | contains "PREFLIGHT_PASS {"windows": 8, "parameters": 15184685, "epoch": 150"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PLACE_RELEASE_B_console.txt | 33 | contains ""card_rule": "ours_absent_free", "fit_exit": false"
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06\RELEASE_DRAFT_B_OURS_ABSENT_FREE.json | f17590200c67588214e2fecdacd5759e2b05e5fefc46f5065fa9eb9a1dd6e3b9
C05 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C06 | line | T5\cl471_wayformer_training\remote\ssh142_log\2677_10.2.15.142\stderr.txt | 39 | contains "EMITTED files=33 bytes=183141851"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\P6_S06_LAND_console.txt | 26 | contains "LANDED files=33"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\P6_S06_LAND_console.txt | 27 | contains "c42d9f59b74e8158a52234086d173d074c1e1167736c05619e0769a0376b9326  182659548"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PLACE_RELEASE_B_console.txt | 31 | contains ""pid": 260014"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OWNER_RULING_20261212_P6_P7_SIGNATURE.md | 7 | contains "不要换成 r2"
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_BATCH1_SUPP01_20261212.md | 7c92fa9d7331b1ba623f3042f8bdcc46be4b4c091c71e0608eb304aaab77e2ab
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\r2_review\waiter_v1_to_r2.diff | 51 | contains "def sampler(cfg, path, stop):"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\r2_review\code_folder_compare.txt | 1 | contains "waiter.py differ"
C14 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_30B_241GPU1_SHARE_RULING.md | 23 | contains "每次判定都写一行日志"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 136 | contains "if state != last or time.monotonic() - beat > 3600:"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 53 | contains "seen = dict(compute_pids=pids, free_mib=free)"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 160 | contains "event('segment_end', n=n, segment=p['segment'], rc=rc, sealed=sealed)"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\ref_xy30.py | 165 | contains "comparisons=passes, seconds=seconds"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\ref_xy30.py | 169 | contains "peak_reserved_bytes=torch.cuda.max_memory_reserved() if cuda else None"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ARM_241_R2_console.txt | 42 | contains ""free_mib": 22403, "ours": [3628197]"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\TODO_SERVER_CL992_TO_1229.md | 25 | contains "| # | what | where | precondition | time and basis | truth | signature |"
C22 | line | T5\cl1020_mtr_resume_release\RELEASE_CL1020_30_WFWOMD_P6_P7SEG1_S06.md | 52 | contains "第二批交付时，带上第二段的程序和彩排结果"
N01 | nocode | my reading of the owner's words and a standing rule of supplement CL1017-25
```
