# Acceptance plan: NDPNet seed 20261008 waiter on 118 GPU1 (the NDPNet half of dispatch 200c9c2e)

Written 2026-12-07, finished 19:34 +08:00 (clock read at 19:33:58), by the NDPNet/DenseTNT coordination session (executor of this half). Dispatch:
`T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DISPATCH_118_SEED08_LAUNCHER_PREP.md`
(200c9c2eaf2f69165693c587b504a8cca0ef0c01672a85ece19e46dd16719e38). Coordinator ruling of 12-07 (relayed by the user):
do the NDPNet 08 (GPU1) half now; DenseTNT 08 (GPU0, property 4) later. Property 4 has no row here.
The digest of this file is recorded in `records/ACCEPTANCE_PLAN_DIGEST.txt` before the first rehearsal run. A change
after that is a new file naming this one.

## Files under test (sha256 at the time of writing; the checks recompute them)

| File | sha256 |
|---|---|
| launcher/ndp08_waiter.py | e428e236ef642c97e19f005da1c08edc4b918ce58873e746452951083a4b721c |
| launcher/run_seed08.sh | 2008bd310c969d26a397e23a494df40e6e36a1b6224bfe818ce078e834fb6562 |
| tools/make_config.py | 1c5f18ccbd9eae229d2afe256a408383b22969ee840d5322be0674cf08346416 |
| tools/make_deploy_ndp08.py | 2d5e295559ae636754ed3e4567306db3fa67f562b4011cb30ef0605e0268e6bb |

## Check scripts (fixed before they run)

| Script | sha256 |
|---|---|
| tools/check_static.py | aeb642bead54a58bed37757f5346cf474bdc053b6f2b092103b7f95d991c80a1 |
| tools/run_static_cases.py | 1ce067f1845db372649a9483f7b53b2ef7858dab70a909287db482db30a9891c |
| rehearsal/run_cases.sh (case driver) | 4c92fe3054eaaf632303df15c277b913afc41be461f7ef93d7feaea2eb6ce3c4 |
| rehearsal/check_cases.py | 5ac026b33eafdfe1d01c87e02474c12a057bfd7585bb75f5ce6f177eac0f5dac |
| rehearsal/setup_tree.sh | b6f03cf3bcd4a296228bb3f16c86b7115143bdc16b31861d463193124758f897 |
| rehearsal/make_fixture.py | d0eabd3d9605765b608fc85137bb1383a9a561eb355734fa89833cdebf80e664 |
| rehearsal/mutate_config.py | e9347674e644b90ce9f67a5e246b5ef4f43287cc27e9d4137fa6215ba6c652a3 |
| rehearsal/alter_sums.py | 272070cffe55d703d97c8138a1e50f894d1592684013c6bff20d8ea4e5a5ff8b |
| rehearsal/standin/nvidia-smi | 3a3a8e2a148ab6df07defcddb3a09b952b76790c96a124bb8fea16dcbbf7fb42 |
| rehearsal/standin/python | 6c72da12a53ecf87d3caf38b6fc53dd67843824d5a46d373b489010b5894a42f |
| rehearsal/standin/write_receipt.py | 29a7e37afbfc8a3f63bb4939572fbeac68bf3ec00b911881adbc9b3aa087729f |
| rehearsal/standin/write_identity_log.py | 1d2ddaddace37cfadb49fee6fb1781ffc482d038556271850354efdf9026b977 |
| rehearsal/standin/write_launch_json.py | 4746c3bc161e4c0d6f0f2e578eee8442d3a42871abe3373491ae1aaa373bcc78 |
| rehearsal/standin/train_seed.py | 9f4ac01d243ab9ee4b43736ddf4cc741428ed7fb7c68a5bb174c390ccebf490c |
| rehearsal/standin/run_serial.sh | 1259b5df9de52d129bdbdd95e1b750c8c92cbd364157c1f9a3cfaac977dd7a28 |
| rehearsal/standin/pre_ok.sh | 44c72c419670f3a9522e6f2568428f1ed1cc60e39f124f1862cb344458b6f324 |
| rehearsal/standin/pre_slow.sh | 8773d30b4a28cf09775428c418323d29a6c099dd0c1b1c100744d33d41f0d4de |
| tools/make_identity_probe.py | 7b58463b4115b177468e18437d4f004db1007a2f28db1088475330398bb67856 |

## Rows (one per property; c-numbers are cases of rehearsal/run_cases.sh, checked by rehearsal/check_cases.py)

| Row | Property (dispatch) | Check | Expected value and its origin | Must pass | Must fail (one field changed) |
|---|---|---|---|---|---|
| P1 | 1 Same recipe; seed, card, output root, private caches the sole differences | tools/check_static.py via tools/run_static_cases.py; check_cases.py c01 argv | Runner = run_serial.sh heredoc of prepare_launcher_118_r2.sh 57-81 (sha = launch_118_r2.sh line 22 = 118 reading) with only the listed changes; config digests = launch_118_r2.sh lines 21, 23, 24, seed_windows_118.txt line 73, womd_data.py from the 118 reading; argv `--batch-size 8 --accumulate 4 --workers 2 --accelerator gpu`; completion = existing `train_seed.py verify` | static pass_real exit 0; c01 argv equal, SEED_COMPLETE | static fail_runner_batch16 exit 1; c02 order file changed: exit 2 REFUSED_IDENTITY_AT_DEPLOY, no formal_08; c04 train_womd.py changed: exit 2; c03 store touched while waiting: exit 5 (also P8); c17 training exit 1: FAILED_SEED, no SEED_COMPLETE |
| P2 | 2 NDPNet 08 on GPU1 by UUID only, set inside the launched tree | check_static.py; check_cases.py c01 env | GPU1 = UUID that nvidia-smi on 118 reports as index 1 (read118_01); runner exports it; the training process shows it although the deploy shell exported the GPU0 UUID | c01 CUDA_VISIBLE_DEVICES = GPU1 UUID in the training process | c05 config gpu = GPU0 UUID: exit 2 REFUSED_GPU_NOT_GPU1; static fail_config_gpu0 exit 1 |
| P3 | 3 Start only after a valid 07 receipt (exit 0, epoch 30, 07 order digest, 727,320 steps) and GPU1 without compute process; else record and exit | check_cases.py c01, c11 | Receipt fields as written by seed_control.py lines 46-48, 76-77 in the layout of the real 06 receipt (read118_01); EXPECTED_RUN = launch_118_r2.sh line 26 order digest, seed_control.py line 41 counts | c01 STARTED after RECEIPT_OK and GPU1_FREE; c11 receipt while GPU1 busy: GPU1_BUSY, not started while busy, STARTED after the flag clears | c06 supervisor ends without receipt: exit 4; c07 adam_max_step 727319: exit 3 RECEIPT_FAIL |
| P5 | 5 Isolation: own roots, private TMPDIR/caches, duplicate guard for 20261008 that ignores 20261007, nothing written under formal_06_07 or serial_20261006_20261007, no signal | check_cases.py common checks + c01 env, c08, c09 | Protected trees equal before/after except the driver-written 07 receipt; NDPNet 07 stand-in processes (train_seed.py ... 20261007, run_serial.sh ... 20261006 20261007) alive after the case; TMPDIR/XDG/TORCH/MPL under formal_08 | c01 all hold with the 07 stand-ins running | c09 a train_seed.py ... 20261008 process running: exit 2 REFUSED_GUARD; c08 formal_08 exists: deploy refuses, no launcher dir |
| P6 | 6 Detached, survives SSH loss, records pid / start ticks / boot id / every state change with time; no time limit (bounded by the supervisor) | check_cases.py c10, c10b, common | WAITER_START carries pid, start_ticks, boot; every waiter.log line has time and event | c10 deploying process group HUP+KILL while waiting: waiter alive, STARTED | c10b same deploy without `setsid` (one token removed): waiter dies with the group, no STARTED |
| P7 | 7 Resources recorded at deploy and at start, not guarded | check_cases.py resources_problems on c01 | One RESOURCES record per stage with free bytes of /, /home, /mnt/renegade, MemTotal/MemAvailable/SwapFree, cpu_count, two GPU lines | c01 no problem | c01 record with the start RESOURCES line removed: flagged |
| P8 | 8 Input identity before GPU work, duration and disk read reported, no long hashing on /mnt/renegade | check_cases.py c01, c03; real-host probe tools/make_identity_probe.py -> scripts/identity_probe118.sh (read-only) | Store rule: size = full_build_receipt.json, sha in formal_06_07/identity.log = receipt, ctime < identity.log line 1 (hashing start of 06/07, launch_118_r2.sh line 16); bytes hashed = the six bound files only | c01 IDENTITY_AT_DEPLOY_OK and IDENTITY_OK with stores 100, bytes_hashed = fixture sizes + runner, seconds | c03 one store touched while waiting: exit 5 IDENTITY_OR_GUARD_FAIL naming the store |
| P9 | 9 First-run evidence kept (first update, per-epoch memory, completion) | check_cases.py evidence_problems on c01 | Files written by the bound entry relative to OUT: 20261008.log (ADAMW_UPDATED, train_seed.py heredoc line 49), 20261008/gpu_memory.jsonl (train_womd.py line 174), training_config.json (line 232), supervisor.log SEED_COMPLETE (verify, heredoc line 35) | c01 placement complete | c01 20261008.log with ADAMW_UPDATED removed: flagged |
| X1 | Extra: deploy installs exactly the delivered bytes (prevents a corrupted waiter or runner starting a four-day run) | check_cases.py c01, c18 | sha256sum -c of the three installed files before the waiter is started | c01 three `: OK` lines | c18 deploy with the waiter digest line altered: FAILED, nothing launched |
| X2 | Extra: receipt read while being written (prevents a false exit 3 that idles GPU1 for the night) | check_cases.py c13 | Waiter re-reads the receipt 12 times 5 s apart when it is not valid JSON | c13 file empty for 7 s, then content: RECEIPT_OK, STARTED | (c07 is the must-fail of the receipt check itself) |
| X3 | Extra: the likely real order, receipt and supervisor end before the deploy (prevents an unrehearsed path on the night) | check_cases.py c12 | No wait, no supervisor-ended refusal; protected trees identical | c12 STARTED | (c06 is the must-fail: no receipt and supervisor gone gives exit 4) |
| H | Dispatch optional hook: one bounded pre-step before the start, run only if the release names it | check_cases.py c14, c15, c16 | Pre-step digest from the config; runs after GPU1_FREE and before the identity check; bounded by timeout_seconds | c14 PRE_STEP_END rc 0 then STARTED; c16 PRE_STEP_TIMEOUT at 3 s then STARTED | c15 digest mismatch: exit 6, nothing started |

## Run order

1. Record this file's digest.
2. `python -B rehearsal/make_fixture.py records/read118_01.txt rehearsal/fixture`
3. `python -B tools/make_config.py records/read118_01.txt launcher/run_seed08.sh launcher/ndp08_config.json` (release config, poll 60, cross-checked) and `python -B tools/make_config.py records/read118_01.txt launcher/run_seed08.sh rehearsal/rehearsal_config.json --poll 1 --rehearsal-digests rehearsal/fixture/digests.json`
4. `python -B tools/run_static_cases.py launcher/run_seed08.sh launcher/ndp08_config.json launcher/ndp08_waiter.py records/read118_01.txt rehearsal/static_cases_01 > records/static_cases_01.txt`
5. WSL (Ubuntu-22.04, root): `bash rehearsal/run_cases.sh rehearsal/cases_01` (all 19 cases), output kept in records/run_cases_01.txt.
6. `python -B rehearsal/check_cases.py rehearsal/cases_01 > records/check_cases_01.txt`
7. `python -B tools/make_deploy_ndp08.py launcher/ndp08_waiter.py launcher/run_seed08.sh launcher/ndp08_config.json launcher/deploy_ndp08.sh` (release deploy, not run).
8. `python -B tools/make_identity_probe.py launcher/ndp08_waiter.py launcher/ndp08_config.json scripts/identity_probe118.sh`, then `python -B tools/remote118.py scripts/identity_probe118.sh identity_probe118_01.txt` (read-only on 118).

PASS of this plan: step 4 RESULT PASS (4/4 as expected) and step 6 RESULT PASS (19/19 cases present, every check holds),
and the probe of step 8 reports no problem. A failure in a check script of mine is handled under check discipline v4 E;
a failure of a launcher file stops the delivery until a new launcher file (new name) passes a new run.

## What the stand-ins make identical that differs on 118

- Training is a bash stand-in for the venv python; it prints its argv and environment and writes the files the real
  entry writes at the same relative paths. The real content of ADAMW_UPDATED / gpu_memory.jsonl / SEED_COMPLETE comes
  from the bound code, unchanged from 06/07, whose 07 records on 118 show them (read118_01).
- nvidia-smi is a stand-in with the 118 UUIDs and index order; GPU1 busy is a flag file.
- The DenseTNT supervisor is a `sleep`; its launch.json has the real field layout; the receipt has the real 06 layout.
- Stores, order file and entry files are small stand-ins with their own digests (config built with
  --rehearsal-digests); the release config carries the 118 digests, cross-checked against the bound sources (row P1).
- Poll 1 s instead of 60 s. Root in WSL instead of thsxw on 118; one filesystem in WSL, while on 118 `/` and `/home`
  are one device and `/mnt/renegade` another (read118_01 df).
- SSH loss is simulated as HUP then KILL to the deploying process group; on 118 the 06/07 runner (nohup, no setsid)
  launched over SSH on 12-02 is alive with PPID 1 (read118_01 ps), so session end does not kill detached processes there.
