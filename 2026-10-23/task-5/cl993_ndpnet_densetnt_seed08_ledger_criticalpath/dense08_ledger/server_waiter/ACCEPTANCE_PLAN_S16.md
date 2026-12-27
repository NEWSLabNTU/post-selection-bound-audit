# Acceptance plan, CL1017-16 server-side wait and launch chain (S16.A4-mustfail)

Written 2026-12-12 00:09 (PC clock) before any run on 118 or 133 for this supplement. Its SHA-256 is recorded in
ACCEPTANCE_PLAN_S16_DIGEST.txt before the first deploy.

Programs under test (digests in gen/MANIFEST_S16_01.txt, 021aac7e80943f4c3e1270f5f7131679baa78fc4c32aacf7b10de2c1e3f845c8):
server_waiter/handoff118_08.py (118, tmux) and server_waiter/chain133_08.py (133, tmux), configs in server_waiter/gen/.
Rehearsal stand-ins: 64 KiB random weight and receipts on 118 (gen/setup118_reh_01.sh), the stand-in launch and progress
read on 133 (standin_launch08.sh, standin_read08.sh; no GPU use, nothing detached). The NAS route is the real one
(rehearsal folders beside the real one). Card state is read with nvidia-smi only.

Check script for rows A1-A4 and X1: tools/check_reh_s16.py (b9af8bccc14fcf70981f566c46988d96b0ee7af8d0ab168c734fc23be912c4f4),
on the records of server_waiter/collect118_reh_01.sh (e9a1fe9c9bf378d199531989e4fc4fc52c1a2b7ef3f5c28ec230f5e70640b350) and
collect133_reh_01.sh (92e0ff5814c8dd224a3c683678eaf6026f38c185101d5c8437d26008439e2f66). Expected values come from the
supplement text (section 4) and the programs' documented exit codes, not from observed output.

| Row | Property (origin) | Case that must pass | Single-field case that must fail | Expected |
|---|---|---|---|---|
| A1 | Receipt complete: launched once (S16 section 4, must pass) | H1 on 118 (valid stand-in receipt) then C1 on 133 | (A2-A4 are its single-field failures) | 118 H1 `EXIT 0 HANDOFF_DONE` and NAS H1 present; 133 C1 `LAUNCHED`, `FIRST_PROGRESS`, `RATE_1H_WRITTEN`, `EXIT 0 DONE`; LAUNCH_COUNT 1; lock present; RATE_1H.json has exactly the five fields |
| A2 | Weight digest in the receipt changed by one character: no launch (S16 section 4) | A1 | 118 H2: receipt checkpoint_sha256 first hex char changed. 133 C2: same change made in a copy of the H1 handoff, handoff.json matching the changed receipt bytes | H2 `RECEIPT_CHECK_FAIL` x3, `EXIT 3 RECEIPT_BAD`, NAS H2 absent. C2 `EXIT 3 HANDOFF_BAD` naming checkpoint_sha256, no lock, no LAUNCH_COUNT |
| A3 | Lock exists: no second launch (S16 section 4) | A1 | C3 = C1 handoff and lock folder, after C1 | `EXIT 7 LOCK_EXISTS`, no `LAUNCHED`; C1 LAUNCH_COUNT still 1 |
| A4 | Free memory below the threshold: no launch (S16 section 4; threshold 4,927 MiB) | A1 (real nvidia-smi free, about 12-13 GB) | C4: free_mib_override 4926 (threshold - 1), cap 20 s | `WAIT_FREE 4926 < 4927`, `EXIT 6 CAP`, no lock, no LAUNCH_COUNT |
| X1 | Not listed - the rehearsal must not touch the real paths (loss prevented: a rehearsal lock or file blocking or faking the real launch) | after C1-C4 | - | on 133: launch08.lock, runtime/full_densetnt_20261008, ledger_densetnt_20261008, RATE_1H.json, checkpoints/densetnt/20261008 all absent |
| X2 | Not listed - decision functions on the PC (loss prevented: a wrong receipt or digest comparison) | tools/test_s16.py (a49ebb19b5e6be54b7cce24af73205dd49059f30e095483598684668cda16f30) | one-field receipt changes (exit_code, epoch, adam_max_step, checkpoint_sha256), weight changed after handoff.json, entry order digest differs, existing differing file | outputs/TEST_S16_20261212.txt `RESULT PASS` (already run: 97b96b82880edf91ef1a256754188d752f5114e27120f31b7b5148fdfddeea3b) |
| X3 | Not listed - independence from the starting SSH session (S16 section 3 item 5) | C1 and H1 started with gen/start_tmux_s16.sh; the log keeps growing after that SSH call has ended | - | C1/H1 log lines timed after the start record's PC_END |

Not exercised by this rehearsal, stated: the real launch08_05.sh launch (its checks ran in dry mode on 133; the real
start happens only once, in the real run); the 3,600 s rate wait (rehearsal 5 s); the 300 s interval (rehearsal 3 s);
the TRAINING_GONE and SCRIPT_DIGEST exits (code read, not run).
