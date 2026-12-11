# Task D: dev conversion production owner

Status: `DEV_COMPLETE_RECONCILIATION_PASS_HELD_CLOSE_BLOCKED` (2026-10-23 17:44 server-local snapshot).

This directory is the minimal local reproduction and evidence package for the
Task D production run. Task B's locked 2,915-row dev list was field-bound to
Task C without reordering or reselection. Task C's unchanged scheduler and one
ledger server own all scenario and H5 writes. Task E's request was submitted by
Task D through that same scheduler/ledger.

The smoke list has 16 immutable entries. The selection rule is implemented by
`scripts/select_smoke.py`: from the locked list in its published order, choose
the zero-based integer positions `floor((2*i+1)*N/(2*16))`, `i=0..15`. If a
selected item fails, it remains failed and is never replaced.

The release gate is deliberately narrow:

- the real UniTraj `AutoBotDataset` preprocess/process/postprocess path reads
  every produced scenario;
- the ego track is valid for frames 0 through 50 inclusive (10 Hz, anchor at
  frame 20, hence [-2,+3] seconds);
- Task C's accounting audit proves that actual use, reservation, commit and
  release reconcile for the passing v2 run.

The fixed 16-anchor v2 smoke passed 16/16 for all three gates and was released
as `SCENE_CONVERSION_USABLE`. Task A's independent ego entry also read the same
16 outputs successfully (supporting evidence only, not a release gate).

The full dev conversion ran in the background at one process (PID 4092049) and
completed normally. Final reconciliation passed 2,915/2,915 with zero failed,
missing, unexpected, or duplicate identities. The summary and mapping keys,
scenario filenames, list hash, and production manifest all match the locked
list exactly. The ledger committed 11,130,961,920 bytes; the post-exit tree is
11,130,953,728 allocated bytes, a normal 8,192-byte cleanup difference.

The worker was demonstrably detached from the client connection: while running
it had PPID 1, no controlling TTY, stdin `/dev/null`, and server-file stdout and
stderr. The original SSH had already returned and the worker continued through
normal completion, so disconnecting the client VPN did not affect it.

Task E's 32 shared scenarios and both native UniTraj H5 pilots are complete and
retained. AutoBot and Wayformer each produced exactly 334 targets with zero
per-anchor count mismatch. See `reports/two_model_cost_summary.json`.

The first smoke attempt failed before converting a sample because its map root
pointed one directory above the actual map. It was not reused or deleted. Its
1 GiB reservation remains `HELD`. Task C v1.1 now has a tested close operation,
but its safety procedure requires the old v1.0 scheduler to exit naturally.
The old scheduler PID 4087028 remains in `serve_forever`, so no hot deployment,
signal, socket deletion, or release call was attempted. This blocks only the
old failed-smoke accounting cleanup, not the completed dev conversion.

No training was started, no GPU was used, no H5 was deleted, and no
confirmation/sealed20 trajectory or return was read.

