# CL722 Phase B release: R1 to R5 on the GPU 0 MIG of 142, under launcher trial_segment_r4.sh; gate of the Phase A pre-run delivery (r3; the two earlier files of the same name, without suffix and r2, were refused by the commit check and are void)

Tier 2 - if this is wrong, a trial segment disturbs the formal Wayformer run in training on the same host (restart from step 0, about four days, as in the dispatch), or a reading the owner's two decisions wait for is taken wrongly; recovered by the guards in the released scripts, the readbacks of sections 2 and 3, and by repeating a segment under a new label.
Action: release [C01][C02]
Written 2026-11-29 00:20 by the reviewer (the session that wrote dispatch [C07]; skills release `T5\cl635_skills_release_active`). To: the executor session that delivered `DELIVERY_CL722_PHASE_A_PRE_RUN_20261128.md` [C03]. Read with the dispatch, supplement 01 [C08], the native-metrics ruling [C09] and the GPU 0 ruling [C10]; none is changed. Inputs: the task-folder copies of the two training products and the formal run's training cache of batch 0001, as bound in the input plan [C04]. Write targets: the task folder on /tmp3. Possible spend: segment labels, minutes of the idle MIG instance. Pre-launch files: walk [C20], evidence inventory [C21].

## 1 Check table (what I read and what it showed)

Read whole, in the local copies whose digests the r4 binding lists [C05]: the delivery, the launcher, the driver, both guards, the import route, `trial_train.py`, `trial_data.py`, `trial_eval.py`, `trial_stats.py`, `timing_windows.py`, `trial_formal_config.py`, `memory_envelope.py`, the input plan, the acceptance plan r4 [C06], the command scan, the review copy, and receipts 0063, 0066, 0067 (request, status, output). Read in part: the revisions patch (file headers), the synthetic acceptance output (last 12 lines), `check_trial_properties.py` and the two finalizers (not opened; they produce the binding and the plan, whose content I read directly). Not reachable from this PC: the state of 142.

| # | Item | Source | Result |
|---|---|---|---|
| 1 | Delivery digest and receipt | recomputed [C03] | match; receipt ends in RESULT: PASS |
| 2 | Launcher, driver and plan digests named in the delivery | recomputed locally [C01][C02][C04]; deployed copies in receipt 0067 | local match; the deployed readback is your reading |
| 3 | GPU binding | driver `launch()`, guard r3 | MIG UUID, single instance, no compute process on the parent or the instance, capacity equal to the plan, status 14 accepted with that one warning and no other; the process then sees the MIG UUID alone |
| 4 | Formal run protection | `active_wayformer`, driver `finally` [C16] | identity, process number, state and card read before and after and compared; the trial sends no signal and writes nothing outside the task folder; the formal run's files are opened read-only |
| 5 | Inputs and labels | `trial_data.py`, `require_files`, `configure_wayformer` | the two training products in the task folder and the formal run's training cache of batch 0001; the dataset constructor of UniTraj is bypassed, so no cache rebuild or folder removal can run; no validation set, no checkpoint, no scoring |
| 6 | Native step | `trial_train.py` [C19] | Lightning `fit` on the unmodified model; the first step is traced for the seven calls and refused on any difference; values of loss and metrics are not collected |
| 7 | R1, R2, R3 settings | driver, plan | batch 256, 128, 256; 768, 768, first 256 polylines; 8 workers, prefetch 2; 24 steps of which 4 warm-up; memory bounds recomputed by me from the row bytes and equal to the plan |
| 8 | Out-of-memory in a training segment | `trial_train.py` [C18] | caught and recorded with the peaks; this is a reading, not a failure |
| 9 | R4, R5 | `trial_eval.py` | eval mode, no gradients, batch 1 and 128, full deployed forward and predictions-up-to-loss, GPU-resident and RAM-to-device, synchronised; as the ruling asks |
| 10 | R6, R7 | driver, `timing_windows.py` | MIG total from nvidia-smi and torch; formal run's per-step record, same number of rows before, file identity compared |
| 11 | Process names, wall cap | launcher | names match none of the three watched patterns; 1200 s cap on the child group |
| 12 | The smoke label | receipt 0063 [C11]; r3 and r4 launchers [C12][C13] | ran once, ended at an import before data and CUDA; its log files exist, and the launcher does not overwrite, so the smoke label cannot run again under r4. The guard with status 14 did pass live in that attempt |
| 13 | r4 import route | receipt 0066 [C15] | selected modules and the two operators import on 142 from the task copy with CUDA hidden, digests equal |
| 14 | Sampler command of R1 to R3 | driver [C17]; receipt of 11-23 [C14] | a failed sample discards the segment's result after its steps ran. The same selector in query mode returned status 0 with no warning on this card on 11-23; the exact field with that selector has no stored output. Closed by section 2, item 3 |
| 15 | No process left after Phase A | receipt 0067 | no task process; the formal run on GPU 1 under the same process number; your reading |

Findings that change how the readings are to be read (none blocks the release): (a) `compute_s` begins after the batch is on the device, so the host-to-device copy is in neither `wait_s` nor `compute_s`; (b) the input file was written to 142 a few hours ago and may sit in the page cache, in which case `wait_s` says nothing about loading from the disk; (c) R3 reads the 768-polyline records and slices them, so its `wait_s` is not the loading time of a 256-polyline file; (d) R4 and R5 run on untrained weights.

## 2 What is released

1. Phase B, segments R1, R2, R3, R4, R5, in that order, one at a time, each through `bash /tmp3/thsxw_cl722_mtr_trial_20261128/trial_segment_r4.sh <segment> <plan digest> --phase-b-release <absolute task-folder path of a byte-identical copy of this file> --phase-b-release-sha256 <its digest>`, launched detached in its own session. The smoke label is not run again. The three digests:
   - launcher [C01]: efdf4bda1900909cde80ce0012d6c37f09f21223c6239ec4c49384741fcf566c
   - driver [C02]: 28bde701e1a3ad18490ad27cbf9be63d72da97e0e1a26b608a26847d2d5de42d
   - input plan [C04]: b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc
2. Before each segment, a read-only readback, recorded: the formal run's identity, process number, state and card; no compute process on GPU 0; no task process; the previous segment's terminal file.
3. Before R1, once: run the sampler's own command (`nvidia-smi -i 0 --query-gpu=memory.used --format=csv,noheader,nounits`) and record status, stdout and stderr. If it is not status 0 with an integer on stdout and empty stderr, treat it as a tooling failure under section 5 before R1 starts.
4. Before each of R1, R2, R3: record how much of the task-folder HDF5 is in the page cache, by a read-only means of your choice. If no means is available on 142, say so; do not drop caches.
5. After each segment: the terminal file and status, the JSON files, no task process left, GPU 0 idle, the formal run under the same identity and process number.

## 3 What counts as a reading and what as a failure

- An out-of-memory result in R1, R2 or R3 is a reading. Continue with the next segment.
- A segment whose terminal status is 0 and whose result file exists is done; do not repeat it to obtain other numbers.
- A segment that ended before writing its result file, for a reason inside your own tooling, is a tooling failure (section 5).

## 4 Stops (report and wait)

a. The formal run's identity, process number, state or card differs from the pre-segment readback, or its process is gone. Stop every segment, start nothing, change nothing on the formal line, report at once with the readbacks.
b. The guard refuses on the MIG UUID, on occupancy, on capacity, or on any nvidia-smi status or warning other than the recorded one.
c. A correction would touch any item of section 5's list, or any constraint of dispatch section 4.
d. /dev/shm or host memory bound refused.

## 5 Tooling failures: your authority

You correct them yourself, without a new release from me, under these conditions. New file names (never an edit in place), a new label for the repeated segment, a new binding with the reason first, the diff kept. Because the driver looks for the launcher's digest in the release text, write an addendum file in the task folder that contains this file's digest, the revised launcher's digest, the diff's digest and one paragraph of reason, and pass that addendum as the release; put a copy in the delivery. At most two revisions; a third failure is a stop. The corrected flow keeps all of the following:

1. It uses the bound MIG instance alone and checks UUID, idleness and capacity before CUDA is initialised.
2. The formal run's identity is read before and after and compared; no signal goes to a process the segment did not start.
3. It reads the two training products in the task folder and, for R5, the formal run's training cache of batch 0001; nothing from development, validation, held-out or WOMD data, and no checkpoint.
4. The training step is the deployed one, unmodified, with the seven-call check in force; batch sizes, polyline counts, workers, prefetch, step and warm-up counts as in section 1, row 7.
5. Writes stay in the task folder; /home is not written; no external logging; no checkpoint.
6. Process names match none of the three watched patterns; the wall cap stays at or below 1200 s; nothing is left running.
7. R4 and R5 keep both forward boundaries, both batch sizes, both input representations and synchronised timing.
8. R7 is taken from the per-step record with file identity compared.
9. Loss and metric values are not collected.
10. A sampler error may be turned into a recorded field so that it no longer discards a finished segment's result; this is the one change of behaviour I name in advance as inside your authority.

## 6 Delivery

One report with, per segment: the result files' digests, the terminal status, the readbacks before and after. For the readings: the two memory peaks against the MIG total for R1, R2, R3; `wait_s` and `compute_s` summaries, with the page-cache state beside `wait_s`; beside `compute_s`, the difference between the RAM-to-device and GPU-resident loops of R4 at batch 128 as the available estimate of collation plus host-to-device copy, labelled as a derivation; R4 and R5 throughput, all eight rows per model, labelled as measured on untrained weights; the R7 table per segment. R3's `wait_s` is reported as measured and marked as not representing a 256-polyline file. Any projection (steps per epoch, hours for 40 epochs) is labelled an estimate with its basis. No recommendation on the map scheme or on evaluation batching is asked of you; the owner decides both.

```claims
C01 | exec | T5\cl722_mtr_trial_dispatch\trial_segment_r4.sh | efdf4bda1900909cde80ce0012d6c37f09f21223c6239ec4c49384741fcf566c
C02 | exec | T5\cl722_mtr_trial_dispatch\trial_run_r4.py | 28bde701e1a3ad18490ad27cbf9be63d72da97e0e1a26b608a26847d2d5de42d
C03 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_A_PRE_RUN_20261128.md | 422394850e774c6ec75fca1c3be10d6dc6422c9ba7bea66115de6009cf40a926
C04 | sha | T5\cl722_mtr_trial_dispatch\trial_input_plan_142_r3_20261128.json | b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc
C05 | sha | T5\cl722_mtr_trial_dispatch\trial_script_binding_r4_20261128.json | c641e6fd15eb14e099861b2a2d9cac97dee739f65fd787968b380dd6f62d4f89
C06 | sha | T5\cl722_mtr_trial_dispatch\ACCEPTANCE_PLAN_CL722_PHASE_A_r4_20261128.md | b908da6515847697d358cc9d99967cbfcb6af2ea8ee68721223077a80b0547e1
C07 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | e4fa4cf97569948cdc61ce4a2b6d5194bba1f395f0828f5daad9eb269d7360d8
C08 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_01_CL722_DISK_CONTENTION_READING_r2.md | 75c5c7e3afc56bb5f59b7422e8170c68286c5019f4fbaec03635b30e036d444f
C09 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_STEP0_NATIVE_METRICS_r2.md | 0fddbafcc11a2f8ca3c8ea3f54fa2102dcb8175096f63152c486080f1b8d00fc
C10 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_GPU0_INFOROM_STATUS.md | 04a3150e5c006e819050a8420f435000a59180ff31d4c0a2045a512eb55160e5
C11 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0063_10.2.15.142\stdout.txt | regex SMOKE_TERMINAL .*rc=1 | exactly 1
C12 | line | T5\cl722_mtr_trial_dispatch\trial_segment_r3.sh | 20 | contains "trial_${segment}_stdout.log"
C13 | line | T5\cl722_mtr_trial_dispatch\trial_segment_r4.sh | 17 | contains "set -C"
C14 | output | T5\cl471_wayformer_training\remote\ssh142_log\0124_10.2.15.142\stdout.txt | regex rc=0 | exactly 2
C15 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0066_10.2.15.142\stdout.txt | regex CL722_R4_CPU_IMPORT_PASS | exactly 1
C16 | line | T5\cl722_mtr_trial_dispatch\trial_run_r4.py | 205 | contains "if activity_after != activity_before:"
C17 | line | T5\cl722_mtr_trial_dispatch\trial_run_r4.py | 29 | contains "--query-gpu=memory.used"
C18 | line | T5\cl722_mtr_trial_dispatch\trial_train.py | 113 | contains "except torch.cuda.OutOfMemoryError"
C19 | line | T5\cl722_mtr_trial_dispatch\trial_train.py | 84 | contains "check_native_step(self.calls)"
C20 | sha | T5\cl756_cl722_prelaunch\WALK_CL722_20261129.md | 24a79a944f8ef20cbdeac1b14442366716c1982e238ec848ffa231c20fa599f3
C21 | sha | T5\cl756_cl722_prelaunch\EVIDENCE_CL722_20261129.md | a2dd1faaa210a6484fc66689d7574bce47b7b708f4ad7437fda05f8d653ea978
```
