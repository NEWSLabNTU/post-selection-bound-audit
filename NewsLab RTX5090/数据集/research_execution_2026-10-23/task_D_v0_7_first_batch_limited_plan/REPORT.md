# Task D limited first production batch

## Authorized scope

- Approved batch: `train-s02-batch-0001` only.
- 8 complete recordings, 1,416 registered anchors, 15,772 eligible model targets.
- CPU only; one conversion process, one load-data worker, one internal thread.
- No later batch, full H5 generation, or model training. Continuation is `false`.

## Scheduler transition and old HELD

- Pre-upgrade production scheduler was v1.0 PID 4087028 and had no `close-held` interface.
- It was normally stopped; the SQLite, WAL, and SHM files were cold-backed up without deleting history.
- Tested v1.2 started on the same production configuration and ledger as PID 117890. DB/WAL/SHM/socket had one writer, and all six pre-upgrade business records matched exactly.
- HELD token `7b3c59de99244229871ea6af6c805d06` was measured twice at 765,952 allocated bytes and closed through the v1.2 RPC as `CLOSED_RESIDUAL`.
- Preserved/charged: 765,952 bytes. Released: 1,072,975,872 bytes. No files were modified or deleted.
- Because the ledger now contains a close record, the old cold backup must not overwrite the live ledger.

## Launch

- Attempt 1 failed closed before binding, reservation, or output because the runtime hash self-check incorrectly included the already-executing launcher. Ledger and output paths were rechecked unchanged.
- Attempt 2 uses a fresh runtime root and a corrected pinning boundary: the launcher SHA was verified immediately before execution; the controller verifies all remaining runtime code itself.
- Controller PID 124614 started at 2026-10-24 01:38:52 +08:00 with PPID 1, SID 124613, no TTY, stdin `/dev/null`, and server-resident stdout/stderr.
- A later independent read-only SSH confirmed it continued after the launch SSH ended.
- Bound list SHA256: `9bdb210eee7f55beab58562a9a1703c501fb7b58114f5b8cdd1541cc7363d965`.
- Scene reservation token: `3d00322a14e8425dafb207b91c030547`.
- Remote runtime: `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_batch_0001_v0_7_attempt2`.
- Scene output: `/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/train-s02-batch-0001`.

## Gate

The server controller must first close the complete 1,416-anchor identity set, publish one batch index, then run AutoBot and Wayformer serially in `unitraj_cu128` on the deterministic eight-anchor/292-target sample. It exits after writing `FINAL_GATE.json` and cannot dispatch batch 0002.

The last verified snapshot before the VPN disconnected showed 646/1,416 scenario files and zero conversion stderr. One subsequent read-only SSH timed out, so the final conversion/gate outcome is not yet claimed. This affects evidence readback only: the detached server process has no SSH, VPN, or local-computer dependency. When VPN access returns, read the existing state, gate, ledger, exit, and log artifacts; do not restart or rerun the batch.
