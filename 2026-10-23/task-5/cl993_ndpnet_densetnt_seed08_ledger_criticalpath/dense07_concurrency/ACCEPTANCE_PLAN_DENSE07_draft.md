# Acceptance plan: DenseTNT 20261007 ledger, one-hour same-card trial on 133

Executor: Claude Code, taking over the executor role from the Codex session at the owner's request (12-07 00:4x). Written 2026-12-07 01:06 (PC clock). Dispatch `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DISPATCH_133_DENSE07_CONCURRENCY_TRIAL.md` (sha256 9ca7af84524abe2ede50159b22b8c894c98b94b87e242fe39d40668569b93232), check discipline v4 (32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd). Digests below are filled by `tools/fill_plan.py` from the files at fill time, not typed. This plan is fixed before the first run of any check; a later change is a new file.

## Step 0 (discipline C)

- The receipt `CLAIMS_DISPATCH_133_DENSE07_CONCURRENCY_TRIAL.txt` exists, ends `RESULT: PASS`, and records the dispatch digest above (line 2), equal to the file I received.
- One reviewer reason contradicts a file. Walk row 4 says a reader that meets "database is locked" retries "with no effect on 06". The entry opens its database with Python's default `sqlite3.connect` (5 s busy timeout, rollback journal; `predict_ledger_133.py` line 59) and commits once per window with no handler (line 112). A reader that holds the shared lock for more than 5 s while the 06 writer commits makes that commit fail with "database is locked", which ends 06; 06 cannot resume (line 26). The 00:17 full-table count held the database for 5.726 s at 668,074 rows (`records/syntax_and_timing_01.txt`), and a full scan grows with the table. Property 4 names that query.
- What I do: no full-table count is run on a live ledger. The reader counts committed rows as the prefix sum of `actions` over the committed windows, found by indexed point queries that hold the lock for milliseconds. This is exact because the entry writes whole windows in `windows.jsonl` order (lines 56, 66, 112). `tools/check_prefix_counts.py` reproduces all three full-table counts on file: 1,549 / 66,477 / 668,074 rows at 9 / 107 / 1,077 windows (`records/check_prefix_counts_01.txt`). This changes how S, R06 and R07 are counted, not what they mean. It is listed for the owner's ruling. Until the ruling, only read-only checks of the new reader run on 133.
- Nobody should run `progress_20261207.sh` (the 00:17 reader) on 133 again while a ledger is live.

## Order of the real run (after the 07 receipt on 118 shows exit 0)

1. Solo readings of 06 (`read133.sh solo 1200`) every 30 min from about 18:30, so that a reading at least 60 min old exists when 07 is ready. The card does not wait for the solo hour.
2. `transfer07.py check` every 10 min from 19:20 (ls of the two 118 files only), then `transfer07.py run`.
3. `preflight133.sh`; solo reading B; `gate_pre.py`. Launch only if every check passes, within 10 min of B's 06 boundary.
4. `launch07.sh`, then at once `read133.sh both 1200` (C: catches the 07 first commit and the next 06 commit).
5. `readback133.sh 20261007` and `check_readback.py`. On FAIL: `stop07.sh`, no waiter, report; 06 continues.
6. At C + 3,600 s, `read133.sh both 1200` (D); `decide.py`.
7. Concurrent: both continue; report. Serial: `stop07.sh`; solo reading (06 unchanged); `deploy_waiter07.sh`; report.
8. Result note for 科研（5）: S, R06, R07, ratios, branch, end estimates with basis (printed by `decide.py`).

## Properties

| # | Property | Check (path, sha256) | Expected and its source | Must pass | Must fail (one field changed) |
|---|---|---|---|---|---|
| 1 | Weight identity | `tools/receipt_check.py` {{SHA:tools/receipt_check.py}}, cases in `tools/test_receipt_check.py` {{SHA:tools/test_receipt_check.py}}; live in `tools/transfer07.py` {{SHA:tools/transfer07.py}} | exit 0, epoch 30, 727,320 updates, run = seed 20261007, order digest read from entry line 53, 387,903 members, batch 16, 24,244 per epoch; receipt digest and length = weight (dispatch property 1) | 06 receipt with seed and order set to the 07 values | the unchanged 06 receipt (seed 20261006); exit_code 1; epoch 29; digest one character off |
| 2 | Same entry, same environment | `tools/make_launch07.py` {{SHA:tools/make_launch07.py}} made `scripts/launch07.sh` {{SHA:scripts/launch07.sh}}; entry digests in `tools/gate_pre.py` {{SHA:tools/gate_pre.py}} | launcher = 06 launcher (60b206a8…, walk C03) with 20261006 → 20261007 only: 6 lines, 7 occurrences (`records/make_launch07_01.txt`); 133 entry files = `prep133/manifest.txt` | rehearsal step 04: launch with the 07 identity | rehearsal step 07: second launch with the 07 output present → AssertionError, no process |
| 3 | Preconditions | `tools/gate_pre.py`, margins in `tools/readings.py` {{SHA:tools/readings.py}}, cases in `tools/test_gate_pre.py` {{SHA:tools/test_gate_pre.py}} | 06 live with the identity in `full_launch.txt`; card free MiB ≥ 2 × the 06 writer's MiB; available bytes ≥ G + M (G: rows left in both × largest bytes/row of 06; M: largest change in other users' use between consecutive readings, printed by gate_pre.py); 07 paths absent | real 133 preflight and solo reading, 07 weight fields supplied | the same with available bytes one byte below G + M → only the disk check fails |
| 4 | Single speed S | `scripts/read133.sh` {{SHA:scripts/read133.sh}} (solo); `tools/decide.py` {{SHA:tools/decide.py}}; counting proven by `tools/check_prefix_counts.py` {{SHA:tools/check_prefix_counts.py}} | rows = prefix of committed windows; time = the reader's first sight of a commit; A and B at least 3,600 s apart, B within 600 s before the launch (dispatch property 4) | rehearsal 14: quiescent reading = full count; `tools/test_decide.py` {{SHA:tools/test_decide.py}} base case | rehearsal 16: last window missing one row → reader refuses; test_decide: B 601 s before the launch → input rules fail |
| 5 | First window of 07 | `scripts/readback133.sh` {{SHA:scripts/readback133.sh}} + `tools/check_readback.py` {{SHA:tools/check_readback.py}} | all actions the shared code gives for window 637f20cafde22ff8 (962), with ids, outgoing and incoming; finite 6 × 60 × 2 and 6 scores; top index = argmax; metadata model, seed, weight digest, adapter and action-code digests = manifest (dispatch property 5) | read-only on the live 06 ledger (window 1 of 06) on 133 | rehearsal 15: one top index changed → FAIL |
| 6 | Concurrent hour | `scripts/read133.sh` (both) | each reading records card memory and utilisation, compute apps (co-tenant and writers' MiB), pmon, both writers' CPU ticks over 5 s, load average, available bytes, server clock; the remote runner adds PC clocks | rehearsal 05 and 08 | shared with property 4 (rehearsal 16) |
| 7 | Decision | `tools/decide.py` | concurrent iff R06 ≥ 0.6 S and R07 ≥ 0.6 S and the disk margin holds at D (dispatch property 7) | test_decide base: 0.65 / 0.70 → concurrent | R07 = 0.595 S → serial; available bytes short at D → serial |
| 7a | Serial stop | `scripts/stop07.sh` {{SHA:scripts/stop07.sh}} | signals only the 07 writer verified by launch identity, boot id, start ticks, command lines, seed and output; supervisor records the exit; directories moved to `$W/runtime/trial_20261007/` | rehearsal 10: STOPPED AND KEPT, exit 143; rehearsal 11: 06 live, same supervisor | rehearsal 09: launch.json with the 06 supervisor's pid and start ticks → REFUSED, nothing signalled |
| 7b | Serial waiter | `scripts/deploy_waiter07.sh` {{SHA:scripts/deploy_waiter07.sh}} (made by `tools/make_deploy_waiter.py` {{SHA:tools/make_deploy_waiter.py}}, embeds launch07.sh and `scripts/waiter07.sh` {{SHA:scripts/waiter07.sh}}) | launches 07 with the same launcher once 06 has written exit 0 and its receipt; otherwise records why; no time limit (dispatch property 7) | rehearsal 12–13: 06 exit 0 with receipt → 07 launched and completes | rehearsal round waiterfail: 06 exit 1 → NOT LAUNCHED, no 07 paths |

Unlisted properties:

- U1, prevents ending 06: no reader delays a writer's commit by a second or more. On stand-ins the writers' longest commit wait stays below 1 s while the readers run (rehearsal receipts). On 133 the reader reports every lock wait over 1 s.
- U2, prevents losing vanishing evidence: every remote run keeps PC clocks, script digest, arguments and raw output (`tools/remote133.py` {{SHA:tools/remote133.py}}).
- U3, prevents a rehearsal that differs from the real flow: the rehearsal (`rehearsal/run_rehearsal.sh` {{SHA:rehearsal/run_rehearsal.sh}}) uses the real 06 launcher, the bound `run_ledger_133.sh`, the real shared action code and `windows.jsonl`, at the real path. It replaces only the entry (`rehearsal/standin/predict_ledger_133.py` {{SHA:rehearsal/standin/predict_ledger_133.py}}), nvidia-smi (`rehearsal/standin/nvidia-smi` {{SHA:rehearsal/standin/nvidia-smi}}) and the venv interpreter. Evaluated by `tools/check_rehearsal.py` {{SHA:tools/check_rehearsal.py}}.

Known stand-in differences: WSL numpy 1.21.5 against the 1.26.4 target (`check_readback.py` flags exactly that row on stand-ins; the real-environment readback on 133 covers it); stand-in rates of 300 rows/s; a canned card; the WSL kernel. Syntax of every tool and remote body: `tools/syntax_and_timing.py` {{SHA:tools/syntax_and_timing.py}}.

Not exercised before the real run (they need 07 to exist):
- the 118 read and the 133 write of `transfer07.py run`, which uses the route the 06 transfer used;
- the launch on the real card beside 06;
- concurrent card behaviour;
- SIGTERM to a writer holding a CUDA context;
- the waiter on the real end of 06.

## Deviations, for the record

- D1: counting method (Step 0).
- D2: the serial branch keeps the trial output and runtime under `$W/runtime/trial_20261007/`, inside the WRITE scope, rather than next to the ledger directory with a suffix, which would be outside it.
- D3: 07 checkpoint folder receives both 118 files (weight and receipt), as for 06.
