# Fixes after API review round 1 (API_REVIEW_ATTEMPT1, VERDICT: BLOCK)

Reviewer: gpt-6-astra (xhigh), cross-family, ARIS Phase 2.5 prompt. Author of the fixes: Claude Opus 5.5.
Every blocking item was confirmed against the code before fixing; none conflicts with a user decision.
All tests below ran on the laboratory server (the user asked that no tests run on the local machine).

## B1. Production scheduler imported its dependencies before they were importable — fixed

`schedule()` now calls `check_batch(spec)` first (it checks the closure and puts the bundle on `sys.path`), and only
then imports `formal_training_run_v15`. Under `python -I` the script directory is not on `sys.path`, so the real
supervisor-launched batch would have exited at once with ModuleNotFoundError; the sanity harness hid this because
it sets the path itself. The server walk (below) runs the exact production command through the real supervisor.

## B2. A finished leader could leave a worker running while its slot was released — fixed

- `leader_exited()` observes a child's exit with `waitid(WEXITED | WNOHANG | WNOWAIT)`, without reaping it.
- Every pass collects all children that have exited or are overdue, and ends their whole process groups with ONE
  `end_groups` call (SIGTERM to each group, observe leaders without reaping, then SIGKILL to each group, then reap).
  The shared grace is OVERDUE_GRACE when any is overdue, otherwise 0. Only then are their slots released.
- So a surviving worker of an exited leader is ended before another run can be admitted, and three overdue leaders
  cost one grace, not three (10 s + the 5 s deadline grace stays inside the supervisor's 20 s).
- Tests (server, scheduler suite now 9/9): a leader that exits while its SIGTERM-ignoring worker keeps running (the
  worker is gone afterwards; the run is CHILD_FAILED, not overdue); three overdue SIGTERM-ignoring leaders (all
  ended, 8.7 s with a 2 s grace: one shared grace); the earlier 6 cases unchanged.

## B3. Post-load refusals judged by dictionary order — fixed

`admission_decision()` picks the deciding observation by phase: post_load when present (its startup must then be
PASS), otherwise startup. `NOT_STARTED_GPU` and `NOT_STARTED_DEADLINE` both require every admission to be a refusal
by that rule. Test (accept suite): after a canonical-JSON round trip (keys sorted: post_load before startup),
startup PASS + post_load INSUFFICIENT is a refusal; a post-load without a passing startup is malformed.

## B4. Successful-run acceptance missed required diagnostic checks — fixed

- For a COMPLETE run, `diagnostics_check(..., complete=True)` requires: no recorder truncation; exactly
  `actual_updates` step rows, each with a 32-index batch; a step-0 row with update 0 whose V0 ADE, variant and
  attention equal the result's `step0_V0_ADE`, `diagnostic_variant` (and the request's) and `attention`.
- A failure there is recorded as the run's `evidence_failure` (the run gets no gate, so it cannot pass or be
  selected); it is not a new scientific threshold and does not fail the other runs' readback.
- `check_returned()` compares the returned files (sizes and SHA-256) with the supervisor's existing records, with
  the same exclusions as the remote reader (checkpoint and full provenance stay on the server; the provenance
  summary is present exactly when a provenance is pinned).
- Tests (accept suite, 5/5): valid complete run; empty steps, short steps, step-0 ADE or variant mismatch,
  truncation, a 33-index batch are all refused; a returned byte differing from the supervisor's record is refused.

## B5. The storage bound did not cover or constrain all writers — fixed

- Child stdout/stderr now go through `BoundedLogs`: pipes copied by two threads, at most 1 MiB − 256 bytes kept per
  stream and admission, the rest read and dropped, and a one-line truncation note. Test: a child writing 3 MiB to
  stdout leaves a file under 1 MiB ending with the note; the scheduler and child are unaffected.
- The batch total is now `common v23 batch_output_bytes()`, the sum of every writer's own allowance: per run the
  training output budget, the prefix allowance (`2 x output + curve + failure record`, which already covers the
  replacement peak of two best-so-far checkpoints), the recorder cap (its peak), and per admission (max 5) two child
  logs of 1 MiB, two GPU observations (16 KiB each) and the post-load wait log (64 KiB); plus 4 x 8 MiB for the
  batch state/result files with their atomic replacements. 479.5 MiB per run, 8.46 GiB per batch.
- `validate_plan` requires the launch's `output_bytes` to equal that sum; the compiled ceiling is now 10 GiB
  (the disk has 6.7 TB free). The launch approval's storage sentence names the components.

## Non-blocking items

- N1 (fixed): a trainer v6 failure record in phase `step0_evaluation` may carry a finite step-0 ADE (the trainer
  stores it before recording it). It remains forbidden in `setup` and `flops_measurement`.
- N2 (documented): the stage docstring states that the training worker itself uses one thread (it overrides the
  scheduler's OMP/MKL 4).
- N3 (documented): the batch state keeps the last 500 admission observations; each run's own admissions keep theirs
  in full.

## Also changed since request 1 (from server sanity round 3, before the review came back)

Run v15 revision 2 (see its docstring): when other users took GPU memory during the ~20-minute data load, the
post-load check refused both runs and their loads were wasted; and two of our runs finishing their loads together
could both pass against the same free memory and over-allocate the card (possibly another process, even CL107,
then fails to allocate). Now the stage passes a lock file in the batch directory; the worker holds the lock while it
waits for capacity (re-check every 60 s, at most 30 min; each insufficient observation logged; UNKNOWN still refuses
at once), writes post_load.json once, initializes CUDA, applies the cap and reserves 6,144 MiB through the caching
allocator, then releases the lock, so the next run's check sees that memory as used. Peak counters are reset after
the reservation. Test (gpuwait suite, 5/5 on the server, including the reservation on the real GPU with a 512 MiB
stand-in).

## Reviewer's checks before the next review

1. End-to-end through the real isolated launch entry, supervisor, readback and local acceptance: the server walk
   (`server_walk_v1.py`) does exactly this with test entry names and a 60 s per-run limit (every run ends while
   loading, so no training): real executor, real gate (child process), real runner with real SSH, real remote and
   supervisor, real stage under `python -I`. Results are attached when available.
2. Targeted regressions: above.
3. Real-data sanity through parent acceptance: round 3 is running (2 runs, 200 updates); its timing and outcome
   are attached when available.
4. Re-admission budget: each admission gets a fresh per-run deadline. Repeated loads are reported (a cold load is
   about 20 min; a warm one, with D0/V0 still in the page cache, 26 s), and the post-load wait now avoids most
   repeated loads.
5. Final bindings: built from the measured limits within the user's ceilings; the executor's bindings directory,
   the plans, limits and expiries are rendered together by `build_bindings_diag_v1.py`.
