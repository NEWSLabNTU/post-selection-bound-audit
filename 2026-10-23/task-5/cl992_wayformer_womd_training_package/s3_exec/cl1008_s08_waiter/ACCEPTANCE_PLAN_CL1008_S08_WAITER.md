# CL1008 side B (Wayformer WOMD 08): acceptance plan for the 142 waiter

Dispatch CL1008 47fb7702... section 3, rows W1-W7 (side B). Waiter `s08_waiter.py`; check = the stand-in rehearsal `rehearse_s08_waiter.py` (case A01-A15) and, for each single-point violation, `mutants_s08_waiter.py` (the mutant waiter must make its case FAIL). Digests of these three files and of this plan are recorded in `records\PRE_RUN_SHA_cl1008.txt` before the first run. Expected values come from the dispatch text (markers, 180 s window, 12-13 00:00 deadline) and from the four bound scripts (markers they print); none comes from an observed run.

| row | property (dispatch) | check (case) | conforming case | single-point violation (mutant -> case must FAIL) |
|---|---|---|---|---|
| W1a | repeat P1 until `P1_TERMINAL_CKPT_VERIFIED`; `WAIT_FINAL_RECEIPT` = keep waiting | A01 | P1 stand-in prints WAIT twice, then VERIFIED; waiter calls it 3 times, then goes on | (covered by W1b/W1c; a waiter that proceeds on WAIT fails A01's call order) |
| W1b | P1 nonzero exit stops the chain | A02 | P1 exits 1 -> STOP W1, no later call | M_W1_rc: nonzero treated as pass -> A02 sees a read check |
| W1c | exit 0 without either marker stops (not judged by exit code) | A03 | P1 prints neither marker -> STOP W1 | M_W1_mark -> A03 sees a read check |
| W2a | side A present: read check only after `launch_a1/t_release_unix` exists | A04 | launch_a1 at 2.5 s, GPU free at 6 s, release at 8 s -> read check >= 8 s | M_W2_release (release ignored) -> read check before release |
| W2b | ... and GPU1 without compute process | A05 | release at 4 s, GPU free at 9 s -> read check >= 9 s | M_W2_gpu (GPU ignored after release) -> read check before 9 s |
| W2c | side A absent: wait the window (180 s real; 4 s here, recorded), then go on | A06 | no launch_a1 -> read check >= window after W1 pass | M_W2_window (no window) -> read check at once |
| W2d | W2 starts only with GPU1 free | A07 | GPU busy until 5 s -> read check >= 5 + window | M_W2_busy (no GPU wait before the window) -> read check before 9 s |
| W3a | read check: exit 0 and `READCHECK_CONTENT_PASS`, else stop | A08 | exit 0 without the line -> STOP W3, no launch | M_W3_mark -> launch called |
| W3b | nonzero exit stops even with the line printed | A09 | exit 3 with the line -> STOP W3 rc 3 | M_W3_rc -> launch called |
| W4 | launch nonzero stops; nothing after it | A10 | launch exit 2 -> STOP W4, no status | M_W4_rc -> status called |
| W5 | stop writes STOP.json (step, rc, time); no retry; nothing deleted, no script changed | A02 A03 A08 A09 A10 A14 + A15 | STOP.json present with step and rc; every stopped step called once; stand-ins and manifests all present | (A15 fails on a second call of a stopped step or a missing file) |
| W6 | status script once, about status-delay (600 s real; 2 s here) after W4, then exit | A01 | status >= 2 s after launch, last event `done` | M_W6_delay -> status at once |
| W7a | after the deadline no W3: abandon record, exit (while in W1) | A11 | deadline at +3 s, P1 always WAIT -> ABANDONED.json, no read check | M_W7_deadline_W1 -> waiter overruns the 40 s case limit |
| W7b | same while in W2 | A12 | GPU busy, deadline at +4 s -> ABANDONED.json | M_W7_deadline_W2 -> overrun |
| W7c | single instance (run directory created exclusively) | A13 | second waiter on the same run directory exits nonzero; one start event | M_W7_single -> second instance runs |
| W7d | detached from the session; logs in its own directory, nothing to /dev/null except stdin | arm rehearsal D01 on 142 | stand-in waiter started with the arm command's form; the SSH call ends; a later SSH call finds it finished (`done`) | (a waiter tied to the session would be cut and show no `done`) |
| B1 | original bytes: each called script's sha256 equals the manifest before the call | A14 | read-check digest wrong in the manifest -> STOP W3 before calling it | M_digest -> read check called |

Properties not listed by the dispatch (executor's additions, each naming the loss it prevents):
- X1: the shortened intervals and the stand-in GPU file are parameters, printed in the waiter's start event and the driver's first line (prevents a rehearsal constant silently differing from the real run; dispatch section 5).
- X2: the real P1 script is run once on 142, read-only, before arming, and must print `WAIT_FINAL_RECEIPT` while 06 runs (prevents a W1 that never matches because of the interpreter or the path on 142).
