# CL1020-30 batch 1, supplement 01: the 241 GPU1 waiter replaced by r2 after ruling 30b; P6 package and reference program unchanged [C01][C02][C03]

Tier 1 - if this is wrong the waiter enters the card with too little memory, or idles after the fit; recovered by: nothing starts without the coordinator's release file [C01].
Action: run [C04]

Written 2026-12-12 16:18, session 「Wayformer WOMD 缓存构建执行」, for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C05].
Supplements the batch 1 delivery 77e45b53... and answers CL1020-30b, which had arrived at 15:56 but which I read at 16:13, after that delivery was handed over [C06][C01]. It replaces section 4, section 5 item 1 and the two P7 release drafts of that delivery. Sections 2 and 3 and the open items on candidate objects, the V ledger and the two extra 142 read paths stand.

## 1 What r2 does for 30b

| 30b item | r2 |
|---|---|
| One card rule by default | no process of ours on the card, and free memory at or above the number in the release; `no_process` stays as a parameter that the armed config switches off [C07][C08] |
| A line per decision | `decisions.jsonl`: time, number of our processes, free memory, result; one reading every 60 s [C09] |
| Too little free memory | it keeps waiting; another user's process is never touched [C10][C11] |
| Report after segment 1 | wall time of the segment, and every 5 s each process on the card with its user and memory [C12] |

Rehearsed again on 241 with stand-ins: 51 of 51 checks passed, on the same code bytes as armed (manifest e6343348...) [C02][C13]. `ref_xy30.py` is the same file as in batch 1 [C14].

**Armed** 2026-12-12 16:16:44 in tmux `wfp7_s06_r2`, PID 1168751, work folder `wf_p7_cl1020/waiter_s06_r2`. It waits for `RELEASE/RELEASE_P7_S06_R2.json` with its `.sha256` file [C03].
The first waiter (PID 260014) is still running and idle, because I stop no process. It reads another file name, `RELEASE_P7_S06.json`, and refuses a release that names other code [C15]. Please never place a file under that name.

## 2 Peak memory and margin

- **Peak:** 27,913,093,120 bytes reserved (26,620 MiB), 22,907,785,728 allocated (21,847 MiB). Measured by CL807 on the 142 MIG card with the nuPlan checkpoint of the same architecture, batch 128, in the zero-amplitude pass [C16][C17][N01].
- **It is not a measurement on 241.** The model source arrives with P6. While the fit runs, GPU1 has 22,403 MiB free, less than the peak, so a trial there could take memory from the fit. I have not tried [C03][N01].
- **Margin: 1,380 MiB, so 28,000 MiB in the release.** Between CL807's runs the reserved peak moved by 4 MiB [C16][C18]. The rest is my allowance for the CUDA context and for the different card; it is a judgement, not a measurement [N01].
- **It will be tight, and batch 1 had this number too high.** The waiter reads 22,403 MiB free now, so about 28,689 MiB once the fit leaves, not 29,146. If the other user's process grows by more than about 689 MiB, the waiter keeps waiting [C03][N01].
- Segment 1 records its own peak on 241; that number should set the rule for the later segments [C19].

## 3 Speed report after segment 1

I will give windows per second over 5,858 windows for each of the three passes, the wall time, and the other process's presence and memory from the samples. There is no exclusive-card measurement on 241, so the report will say "no comparison" unless you order one [N01].

## 4 For the P7 release

1. Draft: `release_s06_r2\RELEASE_DRAFT_R2.json` (d7641458...), placed by `place_release_R2_241.sh` (e3213d8e...) [C20][C21].
2. Order: P6 landed, then `release_s06_r2\preflight_241.sh` (3411cd76...) passed, then the release file [C22].
3. The preflight in `release_s06` points at the first code folder; please use the one in `release_s06_r2`.

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_30B_241GPU1_SHARE_RULING.md | 0adb4d61820361f13de54a47a285667ac7aaa47963d7f4b82be957c2d16cb5c0
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_03_console.txt | 87 | contains "RESULT PASS 51/51"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ARM_241_R2_console.txt | 42 | contains ""free_mib": 22403, "ours": [3628197]"
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_r2\arm_241.sh | bca48fc8975dc86d21723eab13ced5d1cad4897cf69cea8236030f562165398d
C05 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_BATCH1_20261212.md | 77e45b5302fd683892aaac8297a2833bd00b5e60da82d48b682086380477ed36
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_r2\WAITER_CONFIG_S06_R2.json | 2 | contains ""allow_no_process": false"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_03_console.txt | 38 | contains "CHECK w14_no_process_not_enabled_only_waits        PASS"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_03_console.txt | 70 | contains "CHECK one_line_per_decision_w06_foreign_free_below PASS"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_03_console.txt | 40 | contains "CHECK w06_foreign_free_below_only_waits            PASS"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7_r2\waiter.py | 8 | contains "It sends no signal to any process and deletes nothing."
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_03_console.txt | 66 | contains "CHECK w21_samples_the_foreign_process              PASS"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ARM_241_R2_console.txt | 38 | contains "e6343348f734c45ee609bb47ab58e388ee37449202552c4fd937983ebba8f886  /mnt/evo"
C14 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7_r2\ref_xy30.py | e5e30cf44a05cec987a11a800134f5578d23ff79d4e648e344c68ca64d3b7393
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 83 | contains "return None, 'release names other code'"
C16 | line | T5\cl807_wayformer_noise_production\final_delivery_20261203\FINAL_EVIDENCE.json | 845 | contains ""peak_reserved_bytes": 27913093120"
C17 | line | T5\cl807_wayformer_noise_production\final_delivery_20261203\FINAL_EVIDENCE.json | 844 | contains ""peak_allocated_bytes": 22907785728"
C18 | line | T5\cl807_wayformer_noise_production\final_delivery_20261203\FINAL_EVIDENCE.json | 805 | contains ""peak_reserved_bytes": 27908898816"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7_r2\ref_xy30.py | 169 | contains "peak_reserved_bytes=torch.cuda.max_memory_reserved() if cuda else None"
C20 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_r2\RELEASE_DRAFT_R2.json | d764145828efda18cc78f69258c700f6c1bef9fa6dbb0ad95a4d1a70fdb1f83c
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_r2\place_release_R2_241.sh | e3213d8e982a30dfde1018e97782c35c78aaa46d162d2ab9bca4e1c19e166805
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_r2\preflight_241.sh | 3411cd76bb510f42e8e7c62a4d1046c5e7d96bf4d0767e78fec33a834a504650
N01 | nocode | arithmetic and judgement: 22,403 + 6,286 = 28,689; 28,689 - 28,000 = 689; 28,000 - 26,620 = 1,380; bytes / 1,048,576 for MiB; nothing was run on a GPU for this
```
