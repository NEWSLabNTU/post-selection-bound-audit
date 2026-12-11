# Server evidence for review request 1 (tests only; nothing registered; never B)

## Test suites on the server (SERVER_TESTS/t0058, 2026-11-08T17:29:14Z)

Run with our own environment (torch 2.7.1+cu128, RTX 5090) at nice 10, code only. Output: `SERVER_TESTS/t0058/2_run_stdout.txt` (SHA-256 d6429af4b46e91b8bd82b90446ba3b0bb279bc19580289e8056dd8bfc883fc6f).

- classify (supervisor v14 classify_run for never-admitted runs): 3/3 OK.
- scheduler (stage v17 with fake run-one children: parallel limit, re-admission after a refusal before training, admissions used up, a run that started training is never re-run, overdue child plus a SIGTERM-ignoring grandchild ended by process group, children in the caller's session, deadline before admission, running children ended at the batch deadline within the supervisor's 20 s, leaders ignoring SIGTERM, an existing batch directory refused): 6/6 OK.
  The same suite against the stage before the fixes failed the grandchild case and the stale-state case, so the tests do catch them.
- trainer (trainer v6 revision 4, native v4, recorder v1; includes the CUDA test): 19/19 OK, none skipped, 1,704 s.

## Server sanity mini-batches (real D0/V0, test roots under our selftests directory)

- Round 1 (s1108t2345): the stage refused before any child started (`batch output directory differs`): nothing created the batch directory. Fixed: the scheduler creates it after the whole spec passed its gate.
- Round 2 (s1108t2359; 4 runs, 200 updates each, 900 s limit): the scheduler worked as designed (admission waits, a second run admitted when another user freed memory, the last two NOT_STARTED_DEADLINE). Both admitted runs hit 900 s while loading D0/V0. The harness report also showed supervisor v14 classify_run raising FileNotFoundError for never-admitted runs (fixed; covered by the classify suite).
- Round 3 (s1109t0049; 2 runs L raw and Q output_only, 200 updates, 3,600 s limit, detached): both admitted together; both finished loading D0/V0 in 18.7 min (startup 16:46:34, post_load 17:05:14 server time), then started training. Results pending at the time of this request.

## IO measurement (SERVER_SANITY/io_t0029, read-only)

- D0 10.4 GB (2,964 files), V0 13.4 GB (2,267 files); server RAM 63 GB (42.8 GB available, 41 GB page cache); /mnt/disk1 6.7 TB free.
- One full read with SHA-256 of D0+V0 did not finish in 40 min under the shared disk load. Disk contention, not GPU memory, is the main cost of each run; the per-run limit and the batch window will be set from round 3's measured times, within the user's ceilings.
