# WALK CL1070: NDPNet noise on 243 GPU0 started by the CL1068 candidate supervisor (other users' processes no longer block the start)

Scope: the difference from release CL1031 and what consumes it. The difference is the handoff loop of the supervisor (candidate lines 216-226, b1a9a85d…); every byte before `while time.monotonic()<end:` and from `jobs=cfg["seeds"]` on equals r36 (061bd8ef…), shown by my own comparison `DIFF_CHECK_02.txt` in this folder (3 changed line groups, prefix and suffix equal). The config is the CL1031 config, unchanged.

Code read for this walk, in full: `WAIT_NDP_NOISE_CL1068_CANDIDATE.py` (345 lines), `REHEARSAL_CL1068_CPU.py` (87 lines), `DIFF_CL1017_36_TO_CL1068.patch`, `READ_CL1068_243.sh`, the executor's report r2 and `records\CPU_REHEARSAL_01.txt`. Server state is the executor's report (SSH record #7261); I connect to no server.

## Steps in the real order

| Step | What runs, where | Inputs | State left for the next step | Can fail here | If it fails | Exercised by |
|---|---|---|---|---|---|---|
| S0 | Executor, read-only on 243 | `runtime/STARTED`; backup waiter; deployed config digest; 07 exit receipt; GPU0 process table | none | STARTED exists; config digest differs | nothing changed; report | read-only |
| S1 | Executor copies the candidate and the new release JSON into `/home/thsxw/ndpnet_noise_CL1017_33_a01`, new names, reads digests back | b1a9a85d…, release JSON of this folder | two new files | digest differs; name exists | stop, report; nothing started | same procedure as CL1031 step 1 (executor's report) |
| S2 | Executor starts the candidate detached in a new tmux session, console to a new file | `--config` (CL1031 config already on 243), `--release`, `--release-sha` | one python process | wrong argument | process exits in S3; backup waiter unaffected | CL1031 waiter was started the same way |
| S3 | Candidate lines 199-215: release digest (200), config and supervisor digests against the release (202), bound files (203), index and slice totals (205-211), `end` (214) | release JSON, config, bound files | `end` in memory | any assertion | exits before the loop; nothing written | same bytes ran in production twice (two r36 waiters); not run by the CPU rehearsal |
| S4 | Candidate lines 216-226, first pass at once, then every 120 s: 07 exit receipt (217); GPU0 process table (218); own 08 workers by exact argv and uid (219, `identify` 55-61); 08 exit receipt (220) | 07 and 08 exit files, logs, receipts; `nvidia-smi` | `worker08` = pid or None | 07 or 08 exit file present but wrong text, marker or receipt field (AssertionError, lines 37-41); a process row `nvidia-smi` prints without a number (ValueError, line 116); two own matches (keeps waiting); limit (line 226) | exits with nothing written; no STARTED; report | CPU rehearsal rows A1, A3, A6 run this loop extracted from the candidate's own syntax tree: one match with a foreign process admits; two matches wait; no match without an 08 exit waits; no match with a valid 08 exit admits; one wrong receipt field refuses |
| S5 | Line 230 creates `STARTED` exclusively; line 231 logs `NDP_NOISE_ARMED` | start token path | `STARTED` with this release digest | `FileExistsError` if the backup waiter armed first | candidate exits, no claim; the backup waiter then runs the same post-start bytes | rehearsal A5 (`exclusive` refuses a second creation) |
| S6 | Lines 232-336, bytes equal to r36: admission (296-302), hourly 08 rate floor (273-285), disk reserve (304-321), segments (`run_block`) | config fields unchanged | segments, console lines | first worker needs free memory >= 6,380 MiB on the real card reading, so other users' memory counts; a segment that runs out of memory fails -> `NDP_NOISE_STOP`, supervisor returns 2 when the active segments end; `gpu_mem` ValueError at line 295 or 167 (caught at 169 only inside a segment) ends the supervisor | noise stops; segments are rerunnable, no labels read; a restart needs a new release because the start token exists | admission predicate at 6,380 / 6,379 MiB: rehearsal A2 on the predicate taken from the candidate. The loop itself on a real card: not exercised, as under CL1017-36 and CL1031 |
| S6a | Same lines when the handoff was "08 already terminal" (`worker08` None) | `done08` True at 261 | cap = after08; seed 08 eligible | none found by reading: `identify(worker08…)` is reached only when `done08` is false (273-274, 296) | n/a | `next_block` order with all three seeds: rehearsal A3. The loop with `worker08` None: not exercised, read only |

## Waits

| Wait | For what | How long | On expiry | Spent when it begins |
|---|---|---|---|---|
| Candidate | 07 exit receipt and (exactly one own 08 worker, or a valid 08 exit receipt) | 172,800 s from its own start (config unchanged) | `handoff expired`, exit | nothing |
| Backup waiter (CL1031, running) | 07 exit receipt and the card holding only the 08 worker | until 12-14 20:53 by the executor's start time | the same | nothing |

By the executor's read at 10:58 (243 clock) the candidate's condition already holds: 07 exit accepted, one own 08 worker, 11,135 MiB free. So the expected course is arming at the first pass and one noise worker admitted within the first minutes.

## Shared resources

- 243 GPU0 with two processes of other users (6,999 and 8,746 MiB at 10:58). Their growth is not under our control. Protection is not a threshold of mine: each admission reads the real free memory; a failed segment stops the supervisor. Consequence if they grow by more than the margin while a segment runs: that segment may fail and the noise stops until a new release.
- The 08 ledger on the same card: hourly floor 12.0044 actions/s unchanged (line 278); the 23-minute reading of 15.2 actions/s is not an hourly reading.
- `/home`, `/mnt/disk1`: admission lines 304-321 unchanged.

## Attempt state

Units are noise segments, rerunnable, no truth read. The start token is created once; whichever supervisor arms, the post-start bytes are the same. A stop after arming leaves the token: a restart is a new release (new token path or continuation rule), not an executor decision.

## Rows not exercised

S3 in rehearsal (run in production with equal bytes); S6 on a real card (unchanged from the earlier releases); S6a loop with `worker08` None. S6 and S6a lie after the token. I accept them because nothing there is unreturnable: no truth, no deletion, segments rerunnable, and the bytes of S6 are the ones already released twice.
