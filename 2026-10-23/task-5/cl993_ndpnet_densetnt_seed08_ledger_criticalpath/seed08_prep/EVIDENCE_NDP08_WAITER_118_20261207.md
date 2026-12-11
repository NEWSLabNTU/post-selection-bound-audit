# Evidence inventory: NDPNet seed 20261008 on 118 GPU1

What the dispatch (200c9c2e) and later checks will need from this run, where it is written, and whether the run keeps it
(delivery item "a list of what each new run keeps and where"). Paths on 118: R = /home/thsxw/ndpnet_womd_prep_20261202,
L = R/seed08_launcher, O = R/formal_08. Line numbers as in WALK_NDP08_WAITER_118_20261207.md ("heredoc n" =
prepare_launcher_118_r2.sh line n).

| Needed by | Evidence | Written by | Exists only at | Compared by | Status |
|---|---|---|---|---|---|
| Property 1 same recipe: entry, runner, order, store receipt digests | O/identity.log `sha256` (the six config digests, checked equal before the start) | ndp08_waiter.py:265-267 after IDENTITY_OK | written once at the start | reviewer against launch_118_r2.sh 21/23/24, seed_windows_118.txt 73 (check_static.py did this for the config) | kept by the run |
| Property 1 order of 20261008 | O/20261008/training_config.json `order_sha256`, `members`, `batch_size` 8, `accumulate` 4 | train_womd.py:221, 232 | written at entry start | first status reading against 9e516fca... (seed_windows_118.txt 73) | kept by the run |
| Property 1 / 8 stores unchanged since the 06/07 hashing | waiter.log IDENTITY_AT_DEPLOY_OK and IDENTITY_OK (stores 100, rule, seconds, bytes); O/identity.log `identity` | ndp08_waiter.py:215, 262, 265-267 | store ctimes at those moments | the waiter itself (refuses otherwise); reviewer reads the events | kept by the run |
| Property 1 completion | O/supervisor.log `SEED_COMPLETE {...}` from verify | run_seed08.sh:20-21 → heredoc 35 | after training | the existing verify rule (heredoc 18-35) | kept by the run |
| Property 2 card | O/20261008/gpu_memory.jsonl `gpu_uuid` per epoch (= CUDA_VISIBLE_DEVICES when it starts with GPU-) | train_womd.py:156-157, 174 | each epoch end | status reading: must be GPU-911e7491-... | kept by the run |
| Property 2 binding set inside the tree | environment of the training processes (CUDA_VISIBLE_DEVICES, TMPDIR, caches) | run_seed08.sh:13-15 | while the training processes live | scripts/status_ndp08.sh reads /proc/<pid>/environ | captured by the first status reading after the start (not kept by the run) |
| Property 3 start condition | waiter.log RECEIPT_OK (full receipt), GPU1_BUSY (if any), GPU1_FREE; O/identity.log `receipt07` | ndp08_waiter.py:228, 236, 238, 265-267 | at those moments | reviewer | kept by the run |
| Property 3 refusal reasons | waiter.log REFUSED_* / SUPERVISOR_ENDED_WITHOUT_RECEIPT / RECEIPT_FAIL / IDENTITY_OR_GUARD_FAIL / PRE_STEP_DIGEST_MISMATCH / CRASH, then EXIT with the code | ndp08_waiter.py:139-143, 55-61 | when it happens | status reading | kept by the run |
| Property 5 nothing written under formal_06_07 or serial_20261006_20261007 | no write path in the waiter or runner (WALK W1-W16, N1-N5); rehearsal c01-c18 protected-tree comparison | - | - | check_cases_r2.py common checks | established by code and rehearsal; not measured on 118 (both trees are being written by the running 07 runs, so a before/after listing there would not separate writers) |
| Property 6 identity of the waiter and of the runner | waiter.log WAITER_START (pid, start ticks, boot id, config and waiter sha256); L/state/waiter.json; L/state/started.json and O/supervisor.pid (runner pid, start ticks, boot id) | ndp08_waiter.py:201-204, 271-274 | at start | status reading (ps, boot id) | kept by the run |
| Property 6 every state change with time | waiter.log lines (JSON, `time` field) | ndp08_waiter.py:51-52 | - | check_cases_r2.py (rehearsal) | kept by the run |
| Property 7 resources at deploy and at start | waiter.log RESOURCES stage deploy / start | ndp08_waiter.py:105-114, 216, 263 | at those moments | reviewer | kept by the run |
| Property 8 identity check duration and disk read | IDENTITY_AT_DEPLOY_OK / IDENTITY_OK `seconds`, `bytes_hashed` | ndp08_waiter.py:177-199 | at those moments | reviewer; pre-deploy measurement on 118 with the same code: records/identity_probe118_01.txt (0.083 s, 111,064,602 bytes) | kept by the run |
| Property 9 first optimizer update | O/20261008.log first `ADAMW_UPDATED` (update 1, then every 1000) | heredoc 44-51 (train_seed.py) | written at update 1 | status reading | kept by the run |
| Property 9 per-epoch memory | O/20261008/gpu_memory.jsonl `epoch_end` records (peaks allocated/reserved), `fit_end` | train_womd.py:158-163, 174, 178-182 | each epoch end | status reading | kept by the run |
| Property 9 first-epoch peak on GPU1 (to report against 06's 22.92 GiB reserved on GPU0 and 16.573/22.691 GiB measured for 08 on GPU0) | first `epoch_end` line of gpu_memory.jsonl: `peak_reserved_GiB`, `peak_allocated_GiB` | train_womd.py:162-163 | after epoch 1 | first status reading after epoch 1 | kept by the run |
| Property 9 per-epoch time | none: the formal scope writes no time field (training_seconds only in the four-update measurement, train_womd.py:169-173); last.ckpt is overwritten each epoch | - | each epoch end | - | not kept by the run; bracketed only by readings (gpu_memory.jsonl line count at each reading time). Remedy without changing the entry: a read-only PC watcher that reads the line count every N minutes; not built here, for the coordinator to decide |
| Property 9 completion receipt | O/supervisor.log SEED_COMPLETE (checkpoints epoch, global_step, bytes); O/20261008/last.ckpt, epoch32.ckpt | heredoc 35; train_womd.py:236, 247 | after training | verify | kept by the run |
| Deploy record | PC: records/deploy_ndp08_01.txt (script sha, ssh command, output incl. sha256sum -c OK lines and the first waiter.log lines) | tools/remote118.py | at deploy | reviewer | captured at deploy by remote118.py |

## What the run keeps and where

- PC: `seed08_prep/records/deploy_ndp08_01.txt`, later status readings `status_ndp08_NN.txt`.
- 118 `L` (seed08_launcher): ndp08_waiter.py, run_seed08.sh, ndp08_config.json; state/waiter.log, waiter.out,
  waiter.json, started.json.
- 118 `O` (formal_08): identity.log, supervisor.log, supervisor.pid, 20261008.log, 20261008.pid, tmp/, cache/
  (torch, mpl), 20261008/ (training_config.json, gpu_memory.jsonl, last.ckpt, epoch32.ckpt).
