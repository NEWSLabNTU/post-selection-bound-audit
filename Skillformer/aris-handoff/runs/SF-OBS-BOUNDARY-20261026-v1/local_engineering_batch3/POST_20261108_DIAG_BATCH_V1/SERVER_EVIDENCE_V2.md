# Server evidence for review request 2 (tests only; nothing registered in the live policy; never B)

All tests ran on the laboratory server (RTX 5090, our own environment, torch 2.7.1+cu128, nice 10, code only),
never on the local machine (user's instruction). Raw outputs are in the files listed; each is in the method section.

## Test suites

| Suite | Result | Output |
|---|---|---|
| trainer (trainer v6 rev 4, native v4, recorder v1; CUDA test included) | 19/19, none skipped, 1,704 s | SERVER_TESTS/t0058/2_run_stdout.txt |
| scheduler (stage v17, fake run-one children) | 9/9 | SERVER_TESTS/t0143/2_run_stdout.txt |
| classify (supervisor v14) | 3/3 | t0143, t0340 |
| gpuwait (run v15 rev 2: wait, lock, reservation on the real GPU) | 5/5 | SERVER_TESTS/t0134/2_run_stdout.txt, t0143 |
| accept (accept v14: B3, B4) | 5/5 | SERVER_TESTS/t0145/2_run_stdout.txt, t0340 (after the final constants) |

Scheduler cases: parallel limit; re-admission after a refusal before training; admissions used up; a run that
started training is never re-run; an overdue child and its SIGTERM-ignoring grandchild ended by process group;
children in the caller's session; deadline before admission; running children ended at the batch deadline; leaders
ignoring SIGTERM; an existing batch directory refused; a leader that exits while its SIGTERM-ignoring worker keeps
running (worker ended before the slot is released); three overdue SIGTERM-ignoring leaders (one shared grace,
8.7 s with a 2 s grace); a child writing 3 MiB (log kept under 1 MiB with a truncation note).

## Real-data sanity round 3 (SERVER_SANITY/s1109t0049; full report 3_read2_stdout.txt)

Harness: the real stage v17 scheduler, run-one, diagnostic gate, run v15 (revision 1 then), trainer v6, recorder v1
on real D0/V0; only the horizon (200 updates), the number of runs (2) and the per-run limit (3,600 s) differ.
- lraw1001 (L, raw): COMPLETE through parent acceptance and supervisor classification; both gates pass (step-0 V0
  12.68, median of the last five validations 2.02, no rescale); peak 5,605 MiB allocated / 6,570 MiB reserved; the
  step-0 row's D0 record-ID count 60,830 and SHA match the loader order.
- qout1001 (Q, output_only): its first admission was refused at post-load after a 22.6 min cold load because other
  users took memory meanwhile (the case run v15 revision 2 now handles); its second admission ran into the sanity
  limit while training (UNKNOWN, as designed for a run killed at its limit).
- Timing on the shared GPU (CL107 plus up to two of ours): cold load of D0+V0 (24 GB) 18.7-22.6 min; warm load 26 s;
  one V0 evaluation about 2.2-3.7 min. A full run (19,200 updates, 21 evaluations) is estimated at 2.5-4 h, so the
  per-run limit is the user's ceiling, 6 h.
- Evidence volume: lraw1001's steps.jsonl gzips 2.6x and diagnostics.jsonl 4.3x; a scheduled diagnostic row is about
  79 KB. A stable full run returns about 7-8 MB gzipped (about 180 MB base64 for 18 runs), and an unstable run may
  log anomaly rows up to the recorder cap. Hence: the steps/diagnostics readback caps now equal the recorder cap
  (320 MiB) and the batch readback cap is 512 MiB; acceptance checks at import that the caps cover the recorder cap.

## Server walk of the whole chain (test-evidence/walk_w0153)

`server_walk_v1.py`: the real executor v13, the real gate v23 (child process, through walk_gate_v1, which only
applies walk_patch_v1), the real runner v23 with a real SSH Popen, on a copy of the live policy. walk_patch_v1 changes
only the three entry names (a4_diagt_*_w0153) and the per-run limit (60 s), so every run ends while loading data.
Each action had its own fresh read-only probe with an inspection and its own VPN check by the user's method; the
real clock entry was used; CL107 and other users were on the GPU throughout.

1. upload: PASS (final check PASS).
2. launch: LAUNCHED (final check PASS). The remote launch started the real watchdog and supervisor, which started
   `python -I -B a4_remote_stage_v17.py batch ...` (the production command of B1); RUNNING was acknowledged from
   batch_state.json. The scheduler admitted 2 at a time while about 21.8 GB were free, waited while other users held
   memory, and all 18 runs ended at their 60 s limit (CHILD_FAILED); scheduler exit 0; supervisor terminal.
3. readback: READBACK_PASS (final check PASS). Per-run evidence (gzip) matched the supervisor's records; all 18 runs
   classified UNKNOWN (killed at the limit before training); selection: none. The gate's reconcile committed
   (COMMITTED_RELEASED): the launch entry's occupancy RELEASED with terminal_by_readback outcome COMPLETE.

The walk ran before the final constants (per-run 6 h, readback caps); those changed values only, and the accept and
classify suites were re-run on the server afterwards (t0340).
