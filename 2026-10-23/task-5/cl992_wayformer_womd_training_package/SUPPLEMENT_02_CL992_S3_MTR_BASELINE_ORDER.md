# CL992-S3 supplement 02: order of phase B against the CL807 seed 07 and 08 CPU gates, and the MTR and CL807 baselines

Tier 2 - if this is wrong, phase B's MTR throttle is measured against a baseline that already holds the CL807 CPU-gate load, so MTR can lose more than the accepted 10% to the two jobs together, or phase B waits longer than it needs to; recovered by: phase B has written nothing on a server yet (prep record 01), the rule acts at root boundaries, and a later reviewer record can change it.
Action: approve [C01]

Written 2026-12-06 19:29, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C02].
Recipient: the executor session 「Wayformer WOMD 建缓存执行」. The owner forwards this supplement. It amends phase A acceptance S1 (the MTR baseline and the CL807 seed-07 baseline) and adds three items to GO_PHASE_B.md; everything else in the acceptance and in supplement 01 stands.
Revised before sending, as 科研（4） asked: section 1 item 3 is added; the earlier filling of this file (510dd043…) was not sent [C29].

- Inputs: the owner's message of 2026-12-06 on the CL807 07 gates, recorded word for word in `T5\cl807_wayformer_noise_production\records\OWNER_MESSAGE_2026-12-06_S07_GATES.txt` [C03]; the CL807 07/08 gate dispatch [C04]; phase A acceptance S1 [C05]; phase B prep record 01 [C06]. Write targets: GO_PHASE_B.md and phase B records under `s3_exec\`. Downstream use: phase B step 3 and its throttle. Possible spend: at most the length of one CL807 CPU gate of waiting before step 3, and the same again for seed 08.

## 0 Why

Tonight the owner asked for the CL807 seed-07 full CPU gate to start at once, and asked me to align phase B's MTR baseline with it [C03]. The CL807 dispatch runs that gate as eight CPU processes on 142 [C07] and records a baseline B0 for MTR from the latest complete hour before its first shard [C08]. At prep record 01 no seed-07 CL807 root existed (18:15:52) [C09], phase B had written nothing on a server [C10], and the go record waits for 241 [C11][C12]. Acceptance S1 takes the MTR baseline from the latest complete hour before step 3 [C13]; if the CL807 gate is running in that hour, its load sits inside the baseline, and MTR can then lose its 10% to phase B on top of whatever the gate costs it [C08].

## 1 Order on 142

1. While a CL807 CPU-gate shard process of seed 07 or seed 08 runs on 142, phase B starts no new step or root and lets running roots finish [C07]. The shard processes and their start and end are in the CL807 launch receipt and the merge receipt under `/tmp3/thsxw_wf/cl807/s07_gates_r1` (seed 08: `s08_gates_r1`) [C14]. Reason: CL807 goes first on 142 (S2 final, plan 乙 [C15]); at eight processes each gate should take about four hours, from seed 06's single-process production scope of 111,342.31 s for 2,915 windows [C16]; and while phase B adds no root, its I/O does not compete with the gate's shards, which run in the idle I/O class [C17].
2. This is the same pause that acceptance S1 already uses to measure a CL807 production baseline [C18].
3. Item 1, and the shard condition of section 2, apply to a CPU gate that runs in shards. If the CL807 gate falls back to one process under the CL807 dispatch's section 1 step 3, phase B does not wait for it, its MTR baseline is the latest complete hour before step 3 as acceptance S1 has it, and GO_PHASE_B states that one CL807 single-process CPU gate was running at that time [C28][C13][C29].

## 2 MTR baseline (replaces the MTR baseline sentence of acceptance S1 [C13])

- Baseline: the latest complete hour before step 3 in which no CL807 CPU-gate shard ran. If no complete hour lies between the end of the seed-07 gate and step 3, use B0 as the CL807 07 launch receipt records it [C08]. The measure is unchanged (acceptance S1 [C19]). This refines the CL807 dispatch's sentence that phase B yields "against the same B0" [C08]: a later clean hour, nearer step 3, takes B0's place when one exists.
- The CL807 GPU segments on the MIG (R/V, rehearsal, access, production) may run in the baseline hour, and their load stays in the baseline as acceptance S1 had it; GO_PHASE_B names which of them ran. Reason: they run for hours to days, while the CPU gate is a burst of up to eight processes that ends within hours, so a baseline taken during it would be too high for most of phase B.
- Rule unchanged: when the MTR median rises more than 10% above the baseline, one fewer writer process per breach window, pause at 0 [C20][C21].

## 3 CL807 seed-07 baseline (amends the CL807 part of acceptance S1 [C22])

The first-choice baseline, seed 06's pace on the same MIG, applies when the seed-07 release binds a prediction entry that differs from seed 06's (prefix a0df1c7c) in the seed checks, the source root and the training-control binding, with a share worker that is AST-identical to seed 06's; the CL807 dispatch asks for that candidate [C23]. Read it from the CL807 seed-07 candidate delivery. Where the delivery shows any other difference, the acceptance's fallback stands [C24]. Reason: the seed-07 entry cannot carry seed 06's digest, because seed 06's entry refuses every seed other than 20261006 [C25]; the share computation stays the same.

## 4 GO_PHASE_B.md adds

- the MTR baseline hour, its value, and the server-clock start and end of every CL807 CPU-gate shard read from the CL807 receipts, or a statement that none ran before step 3;
- the CL807 segment, if any, that ran on the MIG during the baseline hour;
- the six complete hours before the baseline hour, as prep record 01 listed them [C26].

P10 is not ruled here; prep record 01 section 2 stays open with the reviewer [C27].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/cl807
READ   | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
```

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C03 | line | T5\cl807_wayformer_noise_production\records\OWNER_MESSAGE_2026-12-06_S07_GATES.txt | 2 | contains "若 07 CPU 门比 phase B 第 3 步先开，phase B 取 MTR 基线时这份 CPU 负载已经在内，请在派发和 GO_PHASE_B 里把顺序对齐"
C04 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C05 | sha | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 7ff9cd058af6d85c6942531fda8afa6b94007ada7b4cfbe59df3db56054cc8dd
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_01.md | 729f9be2a32bb4dd9bf4059d13b846063bf683259b560635098cee5b2a30c14c
C07 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 71 | contains "Shard count: eight."
C08 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 73 | contains "Baseline B0: the latest complete hour before the first shard starts"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_01.md | 21 | contains "At 18:15:52 there was no seed-07 attempt directory"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_01.md | 3 | contains "nothing has been written on any server in phase B"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_01.md | 58 | contains "The go record is written when 241 is reachable"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_241_NETWORK.txt | 2 | contains "241目前网络有点问题，不要尝试连241了"
C13 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 23 | contains "Baseline: the latest complete hour before phase B's first step on 142 (step 3), read just before step 3."
C14 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 23 | contains "Build the seed-07 gate root `/tmp3/thsxw_wf/cl807/s07_gates_r1`"
C15 | line | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_3.txt | 3 | contains "S2 采用排期表乙案、CL807 在先"
C16 | output | T5\cl807_wayformer_noise_production\records\CL807_STATUS_20261203_170551_RAW.txt | regex "position": 2915, "scope": "production", "seconds": 111342\.31 | exactly 1
C17 | line | T5\cl807_wayformer_noise_production\records\start_cl807_s4_cpu_142.sh | 20 | contains "/usr/bin/nice -n 15 /usr/bin/ionice -c 3"
C18 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 27 | contains "phase B starts no new step or root on 142 and lets running roots finish"
C19 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 22 | contains "the median step interval over the window, where the interval includes the data-supply wait"
C20 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 86 | contains "reduce the number of writer processes or pause"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 37 | contains "one fewer process per 10%% breach window, pause at 0"
C22 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 26 | contains "It applies when the seed-07 release binds the same prediction entry digest as seed 06 (prefix a0df1c7c)"
C23 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 85 | contains "The share worker stays AST-identical to seed 06's"
C24 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 27 | contains "Baseline, otherwise: seed 07's first complete hour of commits before phase B step 3"
C25 | line | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | 15 | contains "doc['seed']!=20261006"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_01.md | 20 | contains "0.827, 0.894, 0.994, 0.934, 0.868 and 0.836 s"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_01.md | 23 | contains "P10 through `--stop-after data`: not runnable as specified"
C28 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 24 | contains "If it fails, run the seed-07 CPU gate in one process with the seed-bound revision"
C29 | line | T5\cl992_wayformer_womd_training_package\records\COORDINATOR_MESSAGE_2026-12-06_S3_SUPP02.txt | 2 | contains "第 1 节的让行只对分片运行的 CPU 门；若按派发第 1 节第 3 步退回单进程，phase B 不等"
```
