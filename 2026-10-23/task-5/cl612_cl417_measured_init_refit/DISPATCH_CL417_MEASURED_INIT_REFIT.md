# CL612: record the initial parameters inside both arms' formal runs; retrain M_X as v3. Design, build, local test now; no launch

Clock read before writing: 2026-11-23 20:13 (UTC+08:00). From the reviewer, to the session working on `D:\Codex\2026-10-23\task-5\cl602_cl417_init_capture_replay\DISPATCH_CL417_INIT_CAPTURE_REPLAY.md` (`7c0b32d3e25d584a4525536dfb138c241d9f279e45daff86583480b975203153`), whose last delivery was `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\REPORT_CL417_CL587_REPLICATION.md`.

**Sending this file is the lead's approval** of the plan in section 1 under his four conditions (`D:\Codex\2026-10-23\task-5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md`, section 1). It approves design, build and local tests only. **No launch, deployment, signal or write on 241.**

It replaces CL602. Keep what you built for CL602 as a record; do not continue it. The M_Y installer `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\package_my\install_watch4_241.sh` (`cd256a0e750cc78e1fb0b34f6170e140481c28a9532ab236d8d9261aa953ad0d`) is void and must never be sent.

## 0 Why CL602 is dropped

- Two independent consultants (`D:\Codex\2026-10-23\task-5\cl610_cl417_init_remedy_consultation\response_fable52\RESPONSE_CL610.md`, `a89792887f47c82966f7e0208adcf1a24854d03fd8d1afde257d474a352005d7`; `...\response_codex\RESPONSE_CL610.md`, `db5e3558cbef14fdfc081c32ddec60ae8be91156615759f4dafb59365d20f54d`) and the reviewer agree: a replay measures another launch's start. Inferring M_X v2's start from equal records needs injectivity of the training map, which is not shown. The lead does not accept an inference.
- The outside hook of CL602 cannot reach the entry: the job runs `entry_launcher.py` with `-B -I -S` (`job_formal_local.py:927`) and the launcher `execve`s the bound interpreter on the entry (`entry_launcher.py:126, 133`); a fifth `.pth` refuses the launch (`entry_launcher.py:53-72`).

## 1 The plan (approved by sending)

1. One **recording-only entry revision**, used unchanged by both arms (and later by the second pair, seed 20261008).
2. **v3**: M_X's formal configuration, seed 20261007, changed only in run names and directories, a new run identity, through the revision, 100 epochs. **M_Y**: its formal configuration, through the same revision. They run one after the other on GPU 1 (bus `00000000:04:00.0`), after M_X v2 has ended. Order to be fixed by the lead (reviewer proposes v3 first; build so that either order works).
3. **M_X v2** is not touched; it runs to its end and is an audit run only. It is never scored and never enters any analysis.
4. **v3 vs v2**: all 100 epoch checkpoints compared by the registered `deep_compare` with its registered `VOLATILE_PATHS`, label-free.

Paper sentence served: the two arms of the exposure test start from the same initial parameters, verified by measurement in the runs that are analysed.

## 2 Scientific constraints (not negotiable)

1. **What is recorded.** The parameters and buffers of the model object that the first training forward pass uses, as they are before that pass: a per-parameter digest in the format of the 11-22 rebuild (`param_bytes_sha256`, names, shapes, dtypes), the full state file, and the torch, NumPy and Python random-state digests at the recording point. Written into the run's own reserved output root.
2. **Where.** You walk the real code from `train_entry.py:699` (model built) to the first training forward pass — the entry, the bound Lightning and the AutoBot code — and list with `file:line` every call that could write, move, re-create, reset or re-initialise parameters or buffers (trainer construction, `configure_optimizers`, `setup` / `on_fit_start` hooks, lazy modules, device moves, sanity steps). Then choose the recording point and show from that walk that what is recorded is what the first pass uses. If the walk cannot show it, record at the first pass itself (a one-shot hook that removes itself), and say why. Reusing the registered save path of the segment flow (`train_entry.py:845-850`) with its condition widened is the reviewer's suggestion, not a requirement.
3. **Numerics unchanged.** The revision adds recording only. It must not consume random numbers, move the model, change any value, dtype, device placement, order of operations or data order. No numeric config field changes. The difference list between v2's configuration and v3's, and between M_Y's packaged configuration and its new one, is produced by script; it may contain only names, directories, identities and the entry-code digests the launcher checks. Any field added for the revision is listed and justified.
4. **Same code both arms.** Both arms run byte-identical entry code, launcher and bound sources; only the arm's own configuration differs as it did between M_X v2 and M_Y.
5. **Expected difference paths, fixed now** (ruling section 2): in v3 vs v2, every checkpoint may differ only at `$.cl89_meta.binding_config_sha256`. Anything else, `$.cl89_meta.source_sha256` included, is a stop.
6. No truth, label or score is read; no dev log is touched; M_X v2 is not signalled, slowed or changed; nothing is started on 241 under this file.

## 3 What to build, and the local tests

1. The entry revision, its config bindings, and a short design note: the walk of constraint 2 with `file:line`, the recording point and why, what is written and where, and the disk cost.
2. A local test of the revision on a stand-in model and data (CPU), with cases and expected lines written first: (a) a run with recording and a run without produce byte-identical step rows and checkpoints; (b) the recorded digest equals a digest taken independently from the same model object at the first forward; (c) a recorder that perturbs a parameter, consumes a random number, or records a different object is caught by (a) or (b). Print observed beside expected.
3. Launch packages for v3 and for M_Y through the revision, built from the registered job, payload builder and watcher logic, with only what the revision requires changed, and the scripted config difference lists of constraint 3. The new watcher must not start any arm while M_X v2 is alive and must start nothing by itself without the lead's release; how the two arms are chained is your design, written in the note.
4. Comparison scripts, label-free, each printing observed beside expected, local test on synthetic run folders with cases written first:
   - v3 vs v2 checkpoints, per epoch, as soon as each v3 checkpoint exists, with the expected path of constraint 5;
   - v3 vs v2 step and exposure logs, row by row over the common length (as CL587 E3/E4);
   - the two arms' recorded initial parameter files and digests against each other, and each against the 11-22 rebuild (`D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\records\rebuild_01\verdict_AB.txt`, `8d8b53b28321179e66c5cd932683d7e11023d3301a8f47c10daea7ea1d7d3f85`; read by your script);
   - optional, if cheap: M_Y's start checks (smoke runs, not the arm's formal run, so constraint 4 does not apply to them) on the unrevised entry against M_Y's formal first 64 step rows.
   Which of these become rules is the lead's decision (ruling section 3); build them all.

## 4 Deliver, then stop

The note, the revision and every script with SHA-256, the local test outputs, the config difference lists, the measured or derived GPU memory and disk need of one formal run with recording, and a list of anything in sections 1-3 that the code contradicts (`file:line`). Then stop. The reviewer reads all of it line by line, writes the pre-launch walk and evidence files, and the lead releases any launch separately.

Guard against: anything that changes a number in training; different code in the two arms; reusing a run identity or directory of v1, v2, b1 or the old M_Y package; editing registered files in place; starting anything on 241.

## 5 Discipline

Check discipline v3 and its three application texts stay in force:

```text
D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md
e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9
D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md
7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d
D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md
60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185
D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md
d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1
```

Engineering problems inside these constraints are yours to solve and log. Subagents are allowed; a conclusion of theirs enters the delivery only after a saved script re-derives it, with a scope record of their tool calls. If a sentence here does not match what you see, stop and ask.
