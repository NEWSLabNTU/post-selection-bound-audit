# CL602: measure the initial weights in a replay that reproduces M_X bit for bit (and the same for M_Y). Design and build now; no GPU launch yet

Clock read before writing: 2026-11-23 19:10 (UTC+08:00). From the reviewer, to the session that delivered `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\REPORT_CL417_CL587_REPLICATION.md` (`509c43cc6e1837448c25900bc3d5e6eb50616117b8d0969111b7ffa0edebc6ae`).

Sending this file approves sections 3 and 4 only: design, build, local test, deliver, stop. **It approves no launch on 241.** The installer of M_Y is still not released. My file `D:\Codex\2026-10-23\task-5\cl601_cl417_replication_gate_and_my_release\RELEASE_CL417_MY_INSTALLER_r2.md` was never sent and is void.

## 0 Reviewer's error, and what this repairs

On 11-20 I wrote "另核实际初始化" into the frozen design (`D:\Codex\2026-10-23\task-5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md`, `bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e`, line 116) without checking that the formal flow keeps initial weights. It does not (`train_entry.py:845-850` saves them only in the `segment` flow). The lead does not accept an inference in place of that measurement. Your CL587 result (accepted: E1-E4 and E5′ hold for both pairs; my gate record is in the cl601 folder) makes a real measurement possible, because launches of one configuration on 241 are now shown to be bit-identical.

Paper sentence served: the two arms of the exposure test start from the same initial parameters, verified by measurement.

## 1 The measurement (what, not how)

For each arm's configuration (M_X, then M_Y):

1. Launch the registered entry once more on 241 under a new run identity, with the arm's formal configuration changed only in run names and directories (as v1 → v2 was), through the registered job and entry bytes.
2. In that launch, record the model's parameters after the entry has built the model and before the first training step: the per-parameter digest in the format of the 11-22 rebuild (`param_bytes_sha256`), and the state file itself. The entry's bytes are not changed; the recording is added from outside (for example a launcher that wraps the module-level `run_fit`, `train_entry.py:411, 853`, and calls the original unchanged). You own this pipeline: choose the hook after walking the real code, and say why it cannot change any number the run produces.
3. Let it train exactly one epoch and end by the registered controlled stop at the epoch boundary (`train_entry.py:826`; `entry_stop.py:129-159`; job exit code 12, `job_formal_local.py:770`), so that it publishes its own epoch-1 checkpoint.
4. Compare, read-only, with your CL587 tools:
   - the replay against the arm's real run: E1, E2, E3 and E4 over the replay's whole epoch (4,137 rows for M_X), and E5′ at epoch 1;
   - the recorded parameter digest against the 11-22 rebuild's (`D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\records\rebuild_01\verdict_AB.txt`, `8d8b53b28321179e66c5cd932683d7e11023d3301a8f47c10daea7ea1d7d3f85`; your script reads the value from that file);
   - M_X's replay digest against M_Y's replay digest.

Why this is a measurement about the real runs: the real run's own records (every step's loss bytes over an epoch, and its own epoch-1 checkpoint with weights, optimiser state and random states) are then shown equal to what the measured initial weights produce under the registered procedure. What stays unmeasured, and will be disclosed: the memory of the real M_X process at its start.

For M_Y the real run does not exist yet: its replay can run before the real launch, and the comparison of step 4 against the real M_Y is made after M_Y's first epoch (it replaces section 4 of the void cl601 file).

## 2 Facts I checked on the PC today, and what I did not

- `train_entry.py` (`a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592`, in `checks\20261123_cl574\records\decoded_01\`): the model is built at line 699, a second model for the optimiser check at 702, `run_fit` is a module-level function (411) called once (853); the formal branch refuses any `max_epochs` other than the fixed one (824-825) and arms the stop watch (826); the entry records a bus check (392).
- `job_formal_local.py` (`a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533`): `TERMINAL_BY_RC = {0: 'finished', 12: 'controlled_stopped'}` (770); a stop request already present at start is refused (901-902).
- GPU 1 at 18:50:20 (your reading): 25,065 MiB used, M_X's entry 10,258 of it; about 7,500 MiB free. A second run of this size does not fit beside M_X.
- Not checked by me: whether the entry's own code-digest checks accept an outside launcher; how the stop request must be written and when the watch reads it; the memory a one-epoch run needs; whether the job's card gate (16,384 MiB) applies to the replay; whether the configuration binds the run to GPU 1's bus. These are yours to establish from the code, with `file:line`.

## 3 Scientific constraints (not negotiable)

- No truth, label or score is read. No dev log is touched.
- M_X v2 is not signalled, slowed or changed. **No replay starts on GPU 1 while M_X v2 is alive** unless you show from measured numbers that both fit with room to spare; my reading is that they do not. No replay on another card or host unless you first show from the code that the configuration allows it; a replay that cannot be compared row for row with the real run is worthless.
- The entry, the job and the configuration fields that affect numbers are the registered bytes and values. The difference list between the arm's formal configuration and its replay is produced by script and contains only names and directories, as `launch\CONFIG_DIFF_restart_r2.json` does for v1 → v2.
- The recording must not consume random numbers, move the model, or change any state: show this by the comparison itself (E1-E4 and E5′ equal), which is the test of the hook.
- Expectations are written before any run; nothing is edited after an output is seen.
- Other users' processes and `nvidia-cuda-mps-server` are not touched; no sudo; `nvidia-smi` first in everything sent.

## 4 What to deliver now, then stop

1. A plan: the hook and its justification; the replay's configuration difference list for M_X and for M_Y; how the one-epoch stop is requested; measured or derived memory and time; **when** the two replays can run (my proposal, for you to check against the watcher: after M_X v2 ends and before the installer is released, M_X's replay then M_Y's, then the installer; say what this costs in hours and whether the watcher v4 package needs any change, which I expect it does not); the disk it writes to and how much.
2. The scripts, frozen by SHA, with a local test whose cases and expected lines are written first (the hook on a stand-in entry: digest recorded, rows unchanged against a run without the hook; a hook that perturbs is caught).
3. The comparison scripts: your CL587 builder with only the run table changed, and the digest comparisons of section 1 step 4, each printing observed beside expected.
4. Anything in sections 1-3 that the code contradicts: say so with `file:line` and propose the nearest thing that still measures the weights in a launch shown bit-identical to the real run. Do not weaken the measurement to make it easier.

I read the plan and every script line by line before any launch is approved. Guard against: starting anything on 241's GPUs under this file; reusing a run identity or directory of v1, v2, b1 or M_Y; a hook that edits registered files.

## 5 Discipline

Check discipline v3 and its three application texts stay in force, unchanged:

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

Subagents and workflows are allowed as before; an agent's conclusion enters a delivery only after a saved script re-derives it. If any sentence here does not match what you see, stop and ask.
