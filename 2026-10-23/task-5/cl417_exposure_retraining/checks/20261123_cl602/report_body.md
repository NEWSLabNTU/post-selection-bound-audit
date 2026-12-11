# CL417 / CL602: init-weight capture by replay: plan, scripts, local tests

Dispatch: `T5\cl602_cl417_init_capture_replay\DISPATCH_CL417_INIT_CAPTURE_REPLAY.md`, SHA-256 7c0b32d3e25d584a4525536dfb138c241d9f279e45daff86583480b975203153.
Work folder: `cl417_exposure_retraining\checks\20261123_cl602\` (below: `G2\`). Everything below is local work. **Nothing was sent to 241 under
CL602, no replay was launched, and the M_Y installer stays unreleased.** The only contact with 241 in this period is poll4's read-only probe
(cl574 rules), whose waiter keeps running. Latest tick: 80, at 11-23 19:56:36, with M_X v2 at 270,671 steps and GPU 1 at 25,233 MiB.
Stopped after this delivery (dispatch section 4).

## 0. Rulings asked of the reviewer

| # | Question | My proposal |
|---|---|---|
| R1 | The hook. With the registered bytes, no launcher can wrap `run_fit` (section 4, C1). Can the init capture use the environment hook described in section 3 instead? | Yes. It is the nearest thing that still measures, at the same program point. |
| R2 | The send route for the two replay start scripts. Like the installer, each contains `nvidia-cuda-mps-server` (start_241.sh:23, the start script's own MPS check), so ssh_log.py's DENY refuses them. | The route the release file sets for the installer (a pinned wrapper by SHA), with these SHAs added. No reshaping. |
| R3 | The M_Y replay starts from the generated script (out_r2 basis, the pinned 7ece89f9). The real M_Y starts from CL526's `start_241_my_cl526.sh`, whose step 6b runs a CPU probe and a rebuild in subshells before deployment (section 2.3). | Keep the generated replay script. Step 6b changes no byte of the entry, job or config, and no variable of the entry's environment. Alternative: an adapted 6b writing to `my_rp1/prestart`. It costs one more rebuild and up to 15 min; its own timeouts are 300 s and 600 s. |
| R4 | A real user site on 241 (`~/.local/lib/python3.10/site-packages`) would be on the real runs' `sys.path` but not on the replay's. I cannot know whether it exists without a query. | A read-only check as the first step of each launch. Stop if it exists. |
| R5 | Order and timing (section 7), and the fallback when the stop request is not placed (section 5). | As proposed in those sections. |
| R6 | `check_start_diff_cl602.py` reported `UNEXPECTED 2` (section 2.2). The follow-up r2 shows both lines are the job-start line, which differs only in the SHA-256 of the two config files it passes. | Accept as explained. The check itself stays as it ran. |

## 1. Scope (check discipline rule 3)

**Read.**
- The decoded registered code in my own record folder `checks\20261123_cl574\records\decoded_01\`: `train_entry.py`, `entry_env.py`, `entry_launcher.py`, `entry_stop.py`, `entry_determinism.py`, `job_formal_local.py`.
- Generated configurations in `launch\out_r2\` and `G2\records\replay_cfg_01\out\`.
- `package_my\watch_241_v4.py` and `package_my\DIFF_start_my_to_cl526.diff`.
- CL587's builder, judge, local test and send record in `checks\20261123_cl587\`.
- `checks\20261122_cl526\records\rebuild_01\verdict_AB.txt`.
- poll4 ticks 1 and 80.
- Two restart scripts in `launch\`, read for how inputs were laid out.

**Content searches.** All were within this task's folder, which is rule 13's default scope (CL530):
- Grep over `decoded_01\` for `initial_model_state|param_bytes_sha256`, then `sys\.path|getusersitepackages|USER_SITE|PYTHONUSERBASE|meta_path`;
- grep over `decoded_01\` and the CL587 send record for named patterns;
- grep over `cl417_exposure_retraining\*.md` and `REPORT_CL417_STEP4_MY_PACKAGE.md` for `peak`.

**Not touched.**
- No SEALED file was opened, listed or hashed.
- No dispatch folder was listed.
- No server path was read.

**Ran.** Windows Python and WSL only. The WSL runs used user, mount and PID namespaces with every tmpfs read-only, as in CL587.

## 2. The measurement (dispatch section 1)

### 2.1 New run identities, changed only in names and directories

| Arm | Replay identity | Folders | Real run compared with |
|---|---|---|---|
| M_X | `cl417-mx-s20261007-rp1` | `/home/thsxw/cl417_exposure/mx_rp1/{inputs,code,runtime,cl602}` | v2, `cl417-mx-s20261007-v2` (`mx_r2`) |
| M_Y | `cl417-my-s20261007-rp1` | `/home/thsxw/cl417_exposure/my_rp1/{inputs,code,runtime,cl602}` | `cl417-my-s20261007-v1` (`my_r2`), after its epoch 1 |

None of these names or folders belongs to v1, v2, b1, b2, b3 or M_Y.

**How the replay configs were made.** The registered generator `launch\make_payload_cl417.py` (d7775971…) was run with the out_r2 arguments, changing only `--arm-dir` and `--version`.
- `regen_check_cl602.py` (ad0505d0…) first showed that the generator, run with the out_r2 arguments, reproduces all 12 out_r2 files byte for byte: `REGEN BYTE-EQUAL`, 0 differing (`records\regen_01`).
- `gen_replay_configs_cl602.py` (1a70964b…) then made both replays.

| Replay file | M_X rp1 | M_Y rp1 |
|---|---|---|
| start_241.sh | f048aaeacccdac4f960702bd93c11f512166e9c005bd821084f89b8ef54bea2f | 61dfb879e7153e3b113dc3809f56c83a9c076e21eafbc14f7364ce241d427943 |
| job_payload.json | 804a26e25d5b351433b29c18d346dc4eefe02c5c86fec9db9f1b95e074833a9b | ad13a3b2544f9669f1de6211c3e583998e4592cf802b611791b88f4054601b18 |
| job.json | 9a2e0abd97a076d6297deed42e2c4d8526a46cf6e43380e9f12fd2536e2ca6f6 | 325ba74a6a77bfa8a8db2793ba1f69c1c4c544aef0331d225593084d6a4894f6 |
| formal_application.json | d4b1ccc13c4548d836393876053b02ae94e0146be7ba092e468dc056eed9675d | 2ac57226ff2646120f36ed63ceb85f5f192f33694a28f7a06fb96aaa0d425091 |
| frozen_roots.json | 0d9b1ac3a845a93cc452683ea3985d018e6adc21419e0d378fbf6dfbf0a7eb51 | 17ddf99b3502767147f2cf72d0399f224fea7ce67ef3b54d8019c17fd47eed39 |

### 2.2 The difference lists (made by script; Appendix B has them verbatim)

**The four config files, per arm, against its real run.** 76 leaves differ, 73 of class N and 3 of class D, with **0 unexpected**. The list is in `REPLAY_CONFIG_DIFF.json` (0e64c65f82eaff2a564a25dd0b9725afa47697626c3634dcadbae39e8f1df40b).

N leaves are names and directories only:
- `job_payload.json`:
  - `.cl417.inputs`
  - `.common.{cache_path, exp_name, h5_path_map.to_prefix, write_domain}`
  - `.deploy_dir`
  - for each of the 20 roots, `.roots[*].basis.path` and `.roots[*].h5_dir`
  - `.runs[0].{control_path, id}`
  - `.steps[0].id`
  - `.write_domain`
- `formal_application.json`: `.runs[0].{controlled_stop.control_path, output_dir, run_identity}`
- `frozen_roots.json`: `.roots[*].acceptance.basis.path`, for each of the 20 roots

D leaves are the three digests `job.json` holds of the changed files: `.frozen_sha.formal_application.json`, `.frozen_sha.frozen_roots.json` and `.job_payload_sha256`.

No numeric value, seed, flag, code SHA, data path under `/mnt/evo`, or GPU binding differs.

**The start scripts, line by line** (`check_start_diff_cl602.py`, `records\start_diff_01`). Each arm has 185 shell lines and 19 embedded files.
- 156 shell lines are equal.
- 24 shell lines are class N:
  - the comment line;
  - DDIR, WD and INPUTS;
  - 20 symlink lines, whose targets under `/mnt/evo` are unchanged.
- 4 are class D: the DEPLOY_WANT digests of the four config files.
- The 15 embedded code files (train_entry.py a93c6010…, job_formal_local.py a85d4d20…, entry_*.py, lineage_check.py and the signed addendum) are byte-identical.
- The 4 embedded config files decode to exactly the generated files above.

The check reported **`UNEXPECTED 2`**, one line per arm. Shell line 181 is the job start line:
`nohup setsid env -u ATEN_CPU_CAPABILITY -u MKL_CBWR "$PY" -B -I -S … job_payload.json <sha> … job.json <sha> …`
I left the check as it ran. The follow-up `explain_start_line181_cl602_r2.py` (`records\start_line181_02`, NOT_EXPLAINED 0) shows the line differs in exactly two tokens:
- the SHA-256 of `job_payload.json`;
- the SHA-256 of `job.json`.

Both are the arm's file against the replay's. (Its r1 read the wrong line; see section 12.)

### 2.3 M_Y: generated replay script vs the CL526 script that will start the real M_Y (R3)

`package_my\DIFF_start_my_to_cl526.diff` adds step 6b to the pinned 7ece89f9 and extends one record line:
- **Step 6b, before deployment.** It runs a CPU probe in a command substitution and the 11-22 rebuild in a subshell, both under `CUDA_VISIBLE_DEVICES=` (empty). It writes only to `my_r2/prestart`. It stops if either result differs from 11-22.
- **The record line.** `start_gpu.txt` gets the two records as well. The job reads that file "once and only shown; it decides nothing" (job_formal_local.py:974-976).

Neither part exports a variable or changes a deployed byte. The job is started by the same `nohup setsid env …` line. So the M_Y replay starts the entry exactly as the real M_Y will, without the pre-start record.

### 2.4 Where the steps of dispatch section 1 are

| Step | Section |
|---|---|
| Launch | 9 |
| Record (the hook) | 3 |
| One epoch, ended by the controlled stop | 5 |
| Comparisons | 10 |

## 3. The hook, and why it cannot change any number the run produces

**Files.** `G2\replay\usercustomize.py`, SHA-256 fe9d1bd84be899124fff1b731889e4f78f5928ea5e4aa7a87f8f65b7cbb326f9.

**Two environment variables are added for the replay only.** No registered file is edited.
- `PYTHONUSERBASE=/home/thsxw/cl417_exposure/<arm>_rp1/cl602/userbase` holds only `lib/python3.10/site-packages/usercustomize.py`. The server's Python is 3.10.22, read from CL587's R_PY line.
- `CL602_CAPTURE_DIR=/home/thsxw/cl417_exposure/<arm>_rp1/cl602/capture` is an empty folder outside the run's output root and outside the deploy folder.

**How the hook gets into the entry, and only there.**
- **The environment reaches the entry.** The start script launches the job with `nohup setsid env -u ATEN_CPU_CAPABILITY -u MKL_CBWR "$PY" -B -I -S …`. The job's child environment is `os.environ` minus the bound names and the CPU-numerics keys (job_formal_local.py:923-924). The launcher keeps everything else ("Nothing else in the environment is removed or changed", entry_launcher.py:7, 77) and execve's the entry (entry_launcher.py:126, 133).
- **Only the entry runs `site`.** The job and the launcher run `-I -S`, so they have no site and ignore the environment. The entry runs `-B` under normal site (entry_launcher.py:22). So only the entry imports `usercustomize`.
- **The hook is inert everywhere else.** It does nothing unless `CL602_CAPTURE_DIR` is set and argv names `train_entry.py`.
- **At import it loads only `os` and `sys`.** It adds one `sys.meta_path` finder that answers only for the name `pytorch_lightning`.

**Where it records.**
- The entry imports Lightning at train_entry.py:250. The finder then removes itself and lets the normal machinery find the same package files. After the package has executed, it wraps `Trainer.fit` once.
- The entry calls fit only through `run_fit` (train_entry.py:411-413, `trainer.fit(model=model, …)`). That call happens once, at 853, with the model built at 699.
- On that call the wrapper:
  1. puts the original `fit` back;
  2. records;
  3. calls the original with the same arguments.
- This is the program point where the entry itself saves `initial_model_state.pt` in its segment flow (train_entry.py:845-850). That is after the trainer is built (837) and after `assert_strict` (842), just before `run_fit`.

**What it records.** In the 11-22 format (diag_init.py:34-40), and comparable with `verdict_AB.txt`:
- `param_sha.json` and `param_bytes_sha256`;
- `initial_model_state.pt`, written by the entry's own `entry_budget.save_state_bounded(torch, state, path, 134217728, None)`;
- the random-state digests immediately before and after the recording, using the entry's own digest functions (entry_determinism.py:65-78) plus the loader generator.

**Why no number can change.** The run's numbers are the parameters, the sample order, the steps and the checkpoints.
1. **It draws no random number.** It reads tensors (`detach().cpu().contiguous().numpy().tobytes()`) and hashes bytes. Nothing it calls draws from any generator. Python, numpy, torch-CPU and the loader generator are digested before and after. The CUDA generator is not digested, but the hook makes no CUDA call; `devices` is recorded, and the model is still on the CPU at fit entry.
2. **It moves nothing and changes no attribute** of the model, trainer or loader. The only attribute it touches is `Trainer.fit`, and that is the original function object again before Lightning's fit begins.
3. **The entry's environment checks do not see it.**
   - `check_startup` checks the launch record, flags, interpreter, `orig_argv` and the required variables (entry_env.py:61-103). All are unchanged.
   - Neither new variable is in `ENV_WHITELIST` (entry_determinism.py:13-18), so the entry's environment snapshot does not record them.
   - The import report reads named modules only: KEY_MODULES, PTH_MODULES and `unitraj` (entry_env.py:175-231). `usercustomize` is not among them. Lightning's files stay in purelib with their SHAs.
   - The heavy-module list at the first line stays empty (entry_env.py:56; local case `hooked`).
   - The launcher checks `.pth` files in purelib only (entry_launcher.py:53-70). The user base holds no `.pth`, and judge item D1 checks this on 241.
4. **No CUDA allocation**, so no GPU memory changes.

**What does differ, and how the comparison covers it.**
- **`sys.path`.** It gains the user-base folder ahead of purelib. That folder holds only `usercustomize.py`, so no other module resolves differently. If 241 has a real `~/.local` user site, the real runs had it and the replay does not; that is R4.
- **Wall time.** A few seconds pass before the first step. The run is deterministic (`assert_strict` at 842 and 856).
- **Disk.** Free space on `/home` falls by about 18 MB. That could matter only within 18 MB of the 150 GB floor, which the start script checks first (start_241.sh:27-28).

**The test is the comparison.** Section 10 compares the replay's step rows, its exposure (sample order) and its epoch-1 checkpoint, including every random state in `cl89_rng`, bit for bit with the real run.

**Local test** (`localtest\`, frozen in `records\frozen_local_01`, run `records\local_01_output.txt`): **LOCALTEST hook=8 site=2 stop=4 failed=0**. The cases and expected lines were written first.
- A stand-in entry starts with the real decoded `entry_env.capture_startup` (9f2eff16…) and uses a stand-in torch and Lightning.
- `baseline`, `hooked`, `hooked_again`: the hooked runs give step and checkpoint bytes equal to the baseline. The capture equals the model the stand-in itself recorded as built. The random states are unchanged. The recorded hook SHA is the real hook's.
- `not_the_entry` and `no_capture_dir` record nothing.
- `capture_file_exists` stops before any step.
- **Perturbing hooks are caught:**
  - `perturb_numpy_draw` changes the rows and the checkpoint, and `rng_unchanged` is false;
  - `perturb_parameter` changes the rows and the checkpoint while the random states stay unchanged.
- The site cases show the user base is imported under `-B` and not under `-B -I -S`, the job's and launcher's flags.

## 4. What the code contradicts, and the nearest thing that still measures

**C1. "A launcher that wraps `run_fit`" is not possible with the registered bytes.**
- The job builds the launch command itself: `[interpreter, '-B','-I','-S', DDIR+'/entry_launcher.py', …]` (job_formal_local.py:927).
- The launcher replaces itself with `interpreter -B <deploy>/train_entry.py` (entry_launcher.py:22, 123, 126, 133).
- `run_fit` is a module-level function of `train_entry.py` (411-413), called inside the entry's own process (853).

Nothing outside that process can wrap it without editing a registered file, and the deploy check forbids that (start_241.sh DEPLOY_WANT; entry_launcher.py:92-98). **Nearest thing:** the environment hook of section 3. It records at the same program point without changing a registered byte or config value. The recording is then tested by the comparison, as the dispatch asks.

**C2. The entry's own initial-state record cannot be switched on.**
- The entry writes `initial_model_state.pt` only when `flow == 'segment'` (train_entry.py:845-850).
- The formal flow is `args.mode` (931), and the payload says `"mode": "train"`.
- Changing it would change a config value, which is not allowed. So the hook writes the same file, with the same writer, to its own folder.

**C3. The replay start scripts cannot go through ssh_log.py as they are.** Their own MPS check contains a DENY word (start_241.sh:23). This is the same situation as the installer. See R2. I did not reshape them.

**C4. The 11-22 rebuild and the entry build the model in different CUDA states.**
- The rebuild built the model with CUDA hidden.
- The entry builds it after CUDA is initialised: the import report runs with `cuda_device` true (648), `check_gpu_bus` runs at 693, and the build is at 699, immediately after `seed_all` at 690.

This is not a contradiction of the dispatch. If D5 (replay against rebuild) differs, it is the first difference to look at. D6 (M_X replay against M_Y replay) and E5′ still measure.

## 5. How the one-epoch stop is requested

**Files.** `G2\replay\stop_after_epoch1.py`, SHA-256 8c23445af8a6ba51ae7b041430a9c9c60971ef8f2e40e94e1fac659369d01df6. Standard library only; runs detached under `python3 -I -S`.

**The registered mechanism, unchanged.**
- A request is one plain JSON file at the run's bound control path, `<arm>_rp1/code/control/<identity>.stop_request.json` (payload `.runs[0].control_path`).
- It has schema `cl99-stop-request-v1` (entry_stop.py:20). It names the run identity and the `run_id`/`branch_id` the entry draws at start (train_entry.py:674-675).
- A request present at start refuses the run (job_formal_local.py:901-902; train_entry.py:671).
- It is read once per complete epoch, after that epoch's checkpoint (entry_stop.py:137-161). The run then ends `controlled_stopped`, exit 12 (job_formal_local.py:770).

**What the writer does.**
1. It waits for the run's own `run_start` lineage row (train_entry.py:814), which is written after both start checks.
2. It checks `branch_id == 'b' + run_id[:16]`.
3. It refuses if the control path exists.
4. It writes a new temporary file in the control folder, fsyncs it and renames it onto the control path. It then reads the file back and checks there is one link.
5. It logs to `<arm>_rp1/cl602/stop_writer.log`.

A request placed during epoch 1 stops the run after epoch 1. **Limit:** 90,000 s, the job's card-wait limit of 86,400 s (payload `.wait.limit`) plus one hour, so the writer outlives a wait for the card. **Local cases** use the real decoded `entry_stop.read_request` and `judge` (6dece0b7…): placed, placed after a late lineage, control path exists (rc 6, nothing changed), no `run_start` (rc 4, nothing written). All 4 pass.

**If no request is placed** (writer rc ≠ 0, seen in the post-start check), the replay trains on. Proposed fallback: start the same writer again with a new request id. It stops the run after the next complete epoch, at about +45 min per extra epoch. The epoch-1 rows and checkpoint stay comparable; E3/E4 then cover more rows, and E5′ every common epoch. Nothing is signalled.

## 6. Memory and time

All figures come from saved records, via `numbers_cl602.py` (`records\numbers_01`, Appendix C).

**GPU 1** (32,607 MiB), from CL587's own nvidia-smi block at 11-23 18:45:43:

| Figure | MiB |
|---|---|
| Used | 25,057 |
| M_X v2's process (pid 3012027) | 10,258 |
| Others | 14,799 |
| Free after M_X ends | 17,808 |
| Job start gate | 16,384 |
| Margin | 1,424 |

At 19:56:36, 7,374 MiB were free, against about 10,258 MiB for a replay of the same configuration. **Both do not fit.** Independently, the job's card check ends a run with `own_process` if any process of this account is on the card before the run (job_formal_local.py:239-241, 298), and M_X v2 is such a process. So no replay can start on GPU 1 while M_X v2 is alive.

**Steps.**

| Figure | Value |
|---|---|
| M_X v2 rate, poll4 ticks 1→80 (13:13:23–19:56:36) | 36,697 steps in 6.7203 h = **5,460.6 steps/h** (0.6593 s/step, epoch-boundary costs included) |
| One M_X epoch | 4,137 steps (v2's epoch-1 `global_step`) ≈ **45.5 min** |
| M_X v2's end | 143,029 steps left of 413,700 → about **11-24 22:08** at this rate (the reviewer's estimate is ~21:00) |
| One M_Y epoch | a similar step count; the exact count is not in my records |

**Replay duration.** I have not measured start-up (checks, data build) and the epoch-1 publish here. I allow 15 min, so each replay takes about 1 h. If GPU 1 is short when a replay's job starts, the job waits in 1,800 s intervals (`.wait.interval`).

**Comparisons.** CL587's comparison took 81.4 s for three checkpoints. The digest reader takes seconds, reads files only and loads no tensor.

**Host memory.** The comparisons load two 18 MB checkpoints per epoch under the quarter-of-MemAvailable rule; 55.4 GB was available at 18:45.

## 7. When the replays run, the cost, and watcher v4

**Order, as the reviewer proposes:**
1. M_X v2 writes its terminal record.
2. M_X replay, then its digest read and its comparison against v2.
3. M_Y replay, then its digest read and the D6 cross-check.
4. The installer, per the release file.
5. After the real M_Y's epoch 1: the M_Y comparison (rp vs my).

**Cost to the installer:** about 2 to 2.5 h of GPU 1 (two replays of about 1 h each, plus waits of up to 30 min if the card is short). The real M_Y then starts about that much later.

**Watcher v4 needs no change.**
- At start it reads only `mx_r2/code/job/terminal.json` and `job.pid`. If M_X ended `completed_finished`, it goes straight to `do_arm('my')` (watch_241_v4.py:331-349).
- `wait_card` (251-260) waits until GPU 1 qualifies: free ≥ 16,384 MiB, no MPS, and no process of this account.
- It names only `mx_r2`, `my_r2` and `smoke/my_r2_b2|b3`. It never names `mx_rp1`, `my_rp1` or the `-rp1` identities.
- It is installed only after the replays end. If a replay were still on the card, v4's smoke would wait, not fail.

## 8. Disk written

Writes go only to `/home/thsxw/cl417_exposure/<arm>_rp1/`. Nothing on `/mnt/evo` is written; the H5 files are read through symlinks.

Per M_X epoch, scaled from v1's files (numbers_01):

| File | Bytes |
|---|---|
| sample manifest | 107,199,991 |
| step log | 1,903,253 |
| exposure | 3,880,656 |
| events | 9,017 |
| checkpoint | 18,228,455 |
| capture state file | at most 18,228,455 |
| **Total** | **≈ 149.4 MB** |

On top of that:
- the code deployment, under 0.6 MB (the start script that carries it is 598,284 bytes), plus job logs;
- the inputs copy. Its size is not known here; step 1 measures it with `du` on the source before copying.

**Two replays: about 0.3 GB plus two input copies.** The start script requires `avail − 4 GiB ≥ 150 GB` on `/home` (start_241.sh:27-28). Each run reserves 4 GiB of budget for accounting.

## 9. Launch procedure

This is not yet a script. I will build and rehearse it after R2, and send nothing before a ruling. For each arm, M_X first, then M_Y:

**Step 0.** `nvidia-smi` first.

**Step 1. Read-only checks; stop on any failure.**
- M_X v2's terminal record exists, and no process of this account names `mx_r2/code`.
- GPU 1 is on bus 00000000:04:00.0 with ≥ 16,384 MiB free, no MPS and no process of this account.
- `<arm>_rp1` does not exist.
- `~/.local/lib/python3.10/site-packages` does not exist (R4).
- `du` of `<arm>_r2/inputs` is measured, and `df /home` holds it plus 4 GiB above the 150 GB floor.

**Step 2. Copy the inputs.**
- `mkdir <arm>_rp1`, then `cp -a <arm>_r2/inputs <arm>_rp1/inputs`. The source is only read; symlinks are kept as links with their `/mnt/evo` targets.
- Compare the two trees: relative path, type, link target or SHA-256.
- The start script's steps 4 to 6 check H5 size and mtime, the links, the file lists and the manifest again.

**Step 3. Install the hook.**
- Create `<arm>_rp1/cl602/{userbase/lib/python3.10/site-packages,capture}`.
- Write `usercustomize.py` (fe9d1bd8…) and `stop_after_epoch1.py` (8c23445a…), each checked by SHA.

**Step 4. Start.** `env PYTHONUSERBASE=<arm>_rp1/cl602/userbase CL602_CAPTURE_DIR=<arm>_rp1/cl602/capture bash start_241.sh`. This is the generated replay script, checked by SHA (f048aaea… or 61dfb879…). It does its checks, deploys, starts the job detached and prints `job_pid`.

**Step 5. Start the stop writer detached.**
`nohup setsid /usr/bin/python3 -I -S <arm>_rp1/cl602/stop_after_epoch1.py <arm>_rp1/runtime/<id>/RUN_LINEAGE.jsonl <arm>_rp1/code/control/<id>.stop_request.json <id> cl602-<arm>-rp1 90000 <arm>_rp1/cl602/stop_writer.log`

**Step 6. Post-start read-only check, after about 10 min.**
- The stop log has its `placed` line.
- The job and entry are alive.
- The capture folder holds its three files; the capture comes before the first step.
- The GPU 1 lines.

**Step 7. After exit 12.** Send the digest reader and the arm's comparison script, each once.

## 10. The comparisons (dispatch section 1 step 4); expectations written before any run

### 10.1 Replay vs the real run: the CL587 builder with only the run table changed

`derive_compare_builders.py` (9a883d76…) reads `build_replication_cl587_r2.py` (8695ffa5…, checked by SHA). It replaces only lines 52-56, the RUNS, PAIRS and GROWING table, and prints the diff (`records\compare_builders_01`, Appendix D):

| Arm | Builder | Its diff | RUNS | PAIRS | GROWING |
|---|---|---|---|---|---|
| M_X | `build_replication_cl602_mx.py` (a23157b4…) | 5 changed lines | `('rp', H+'/mx_rp1/runtime', 'cl417-mx-s20261007-rp1'), ('v2', H+'/mx_r2/runtime', 'cl417-mx-s20261007-v2')` | `(('rp','v2'),)` | `('v2',)` |
| M_Y | `build_replication_cl602_my.py` (b8778637…) | 9 changed lines | `('rp', H+'/my_rp1/runtime', 'cl417-my-s20261007-rp1'), ('my', H+'/my_r2/runtime', 'cl417-my-s20261007-v1')` | `(('rp','my'),)` | `('my',)` |

**Scripts built** (`records\compare_scripts_01`):

| Script | Bytes | SHA-256 |
|---|---|---|
| `compare\mx_replication_cl602_mx_241.sh` | 15,889 | fa6a5e82d8c0e086839b7422ff708334a928680a322754db28c3d6d291bf7e61 |
| `compare\mx_replication_cl602_my_241.sh` | 15,889 | 5cb7e22a01ffee5e593742d66f7be19dc6b0900ae58e55acbc17f7337d265cc1 |

For both, `WRAPPER_RULES deny=[] rm=[]` and the copied `compare_runs.py` text is BYTE-EQUAL (`check_copied_text.py`). Each line prints observed beside expected. They are judged by the **unchanged** CL587 judge r2 (e6e7ee0d…), with E5′ governing (CL589).

**Local test** (`compare\localtest\`, frozen in `records\frozen_compare_01`, run `records\compare_local_01_*`): **6/6 PASS**, expected lines written first, CL587's method with the new runs.

| Case | Result |
|---|---|
| `mx_equal`, `my_equal` | E5 FAIL on the binding path alone, E5′ PASS |
| `mx_step_row2_differs` | E3 FAIL at row 2 |
| `mx_rp_absent` | NOT_COMPARED |
| `my_ck_tensor_differs` | E5′ FAIL with `$.state_dict.w` |
| `my_seeded_differs` | E1 FAIL |

**Expected on 241.**
- M_X (`rp-v2`):
  - `E1 PASS`, `E2 PASS`;
  - `E3 PASS K=4137 equal=4137 first_diff_row=none`, `E4 PASS K=4137 equal=4137 first_diff_row=none`;
  - `E5 FAIL epochs=[1] differences={"1": 1}`, `E5_PRIME PASS epochs=[1] other_paths={"1": []}`;
  - `JUDGE NOT_ALL_HOLD`, `JUDGE_E5_PRIME ALL_HOLD`.

  The single E5 difference is `$.cl89_meta.binding_config_sha256`, as for v1-v2 in CL587. The replay's binding config differs by names and directories.
- M_Y (`rp-my`, after the real M_Y's epoch 1): the same lines, with K equal to the replay's complete step rows (one M_Y epoch) and `equal=K`.

### 10.2 The digest comparisons: replay vs the 11-22 rebuild, and M_X replay vs M_Y replay

**The reader.** `script\read_init_capture_cl602_241.sh` (7,307 bytes, ca8efe83beecb3f8c543d5e0a6a96dda188e8c253ba365c9dd8db7d26eba4fc5), built by `initread\build_init_read_cl602.py` (2d6349b1…). `WRAPPER_RULES deny=[] rm=[]`.
- It starts with `nvidia-smi`, then runs the env's Python under `-I -B` and `nice 19` with CUDA hidden.
- It reads files only: standard library, no tensor loaded.
- For each arm it prints:
  - the user-base tree, the installed hook's SHA and the stop writer's SHA;
  - the three capture files with their sizes and SHAs;
  - every recorded field;
  - `param_bytes_sha256` recomputed from `param_sha.json`;
  - every per-entry SHA;
  - the job's terminal record, the lineage's `run_start` and checkpoint rows, and the stop log.

**The judge.** `initread\judge_init_capture_cl602.py` (2630e125…) checks `verdict_AB.txt` against its bound SHA (8d8b53b2…) first. It then reads the expected digests from that file's `RECORD mx_v2` and `RECORD my` lines; nothing is typed in. Every check prints one `CHECK … observed=… expected=…` line, and the items are:

| Item | Checks |
|---|---|
| D1 hook | user base holds only the hook; the hook and stop writer are the frozen files; the recorded hook SHA matches |
| D2 files | exactly three capture files; schema; the state file's SHA matches the record; `param_bytes_sha256` recomputed from the file matches the record; counts agree |
| D3 rng | the four digests are complete, identical before and after, and `rng_unchanged` is true |
| D4 argv | the capture was made in `<arm>_rp1/code/train_entry.py` |
| D5 rebuild | both digests match the rebuild's |
| D6 cross | M_X replay and M_Y replay: both digests and every per-entry SHA equal |
| D7 stop | terminal `completed_controlled_stopped`/`controlled_stopped`; one `run_start`; one checkpoint, at epoch 1; the request placed whole |

**Local test** (`initread\localtest\`, frozen in `records\frozen_initread_01`, run `records\initread_local_01_*`, Appendix E): **13/13 PASS**, with expected lines written first. The reader runs unchanged in WSL namespaces over stand-in replay folders, and the judge runs against a STAND-IN verdict file made from the fixture.
- `all_hold`.
- One case per failure:
  - parameters differ from the rebuild;
  - random state changed;
  - state file tampered;
  - hook file differs;
  - extra user-base file;
  - record inconsistent with `param_sha.json`;
  - capture made in another folder;
  - not a controlled stop;
  - stop request never placed;
  - M_Y absent;
  - malformed record, which gives INCOMPLETE;
  - wrong verdict SHA, which gives INCOMPLETE.

**Expected on 241.** All 13 SUMMARY lines PASS and `JUDGE ALL_HOLD`. In particular, D5 for both arms expects:
- `param_bytes_sha256=b8b01e0d7ce9d9a52f36a9d26d915be77ddb3bd0b0f13e132b301bf4a904679e`
- `initial_model_state_sha256=24bee7861a57784ddb01181387191a03aef1c721896f4a65705756a7d99f54e7`

These are the values `verdict_AB.txt` lines 32 and 48 hold, which the judge reads itself. A difference is a result, reported as it is, with C4 first in line.

## 11. Files

Every file under `checks\20261123_cl602\` is in the manifest.

| Role | File | SHA-256 (first 16) |
|---|---|---|
| hook | `replay\usercustomize.py` | fe9d1bd84be89912 |
| stop writer | `replay\stop_after_epoch1.py` | 8c23445af8a6ba51 |
| replay start M_X / M_Y | `records\replay_cfg_01\out\241\00000000_04_00.0\cl417-{mx,my}-s20261007-rp1\start_241.sh` | f048aaeacccdac4f / 61dfb879e7153e3b |
| comparison M_X / M_Y | `compare\mx_replication_cl602_{mx,my}_241.sh` | fa6a5e82d8c0e086 / 5cb7e22a01ffee5e |
| digest reader | `script\read_init_capture_cl602_241.sh` | ca8efe83beecb3f8 |
| digest judge | `initread\judge_init_capture_cl602.py` | 2630e12584944fa2 |
| comparison judge | unchanged `checks\20261123_cl587\judge_replication_cl587_r2.py` | e6e7ee0deff8dd85 |

Freeze lists:
- `records\frozen_local_01\frozen.sha256`: the hook test;
- `records\frozen_initread_01\frozen.sha256`: the reader, judge, their tests, the comparison scripts and builders;
- `records\frozen_compare_01\frozen.sha256`: the comparison test.

All checked unchanged after each run.

## 12. Disclosures

- **A stray inline Python check.** I ran `python -I -B -c "pass"` as part of a reading command. It is an inline `python -c`, which breaches rule 10. It did nothing and its output was not used.
- **A placeholder digest.** My first draft of `initread\build_init_read_cl602.py` carried a placeholder SHA for the stop writer, typed in rather than copied. I replaced it with the value from `records\frozen_local_01\frozen.sha256` before the file was ever run. The builder now also stops when the stop writer differs.
- **Own-tool fault 1** (note 02 r2). `explain_start_line181_cl602.py` r1 read file line 181, but the check counts shell lines without the embedded blocks. So r1 compared two identical base64 lines, and its `NOT_EXPLAINED 0` says nothing. The output is kept as the diagnostic in `records\start_line181_01`. I wrote r2 as a new file and ran it once (`records\start_line181_02`).
- **A check that did not pass.** `check_start_diff_cl602.py` reported `UNEXPECTED 2` and is left as it ran (R6).
- **Draft fixes before first runs.**
  - The `gen_replay_configs_cl602.py` draft called an undefined function.
  - The wording of the cases file was corrected before its freeze.
  - The WSL runner gained SHA checks of the decoded modules before its freeze.

  None of these files had run, had a recorded digest or had been referenced (CL571).

## 13. Rule 12: destructive-command scan

Appendix F: `scan_commands_v12.py`, which is v11 with this delivery's predecessor manifest `SHA256SUMS_CL417_CL587.txt` added. The window opens after the Write of memory note `cl417-cl587-replication-done.md` and closes when the finishing script runs.
