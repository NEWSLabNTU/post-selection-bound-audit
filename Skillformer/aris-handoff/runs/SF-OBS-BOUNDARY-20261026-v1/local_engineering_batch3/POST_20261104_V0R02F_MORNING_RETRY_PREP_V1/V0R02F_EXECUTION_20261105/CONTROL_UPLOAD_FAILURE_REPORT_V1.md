# v0r02f control-upload failure report

## Result

- Action: `control-upload`, attempt `1`.
- Status: `FAILED`; no retry was performed.
- Runner returned locally with exit code `1` after the single approved launch.
- The SSH child outcome has return code `255`, `stream_complete=false`, and `BrokenPipeError: [Errno 32] Broken pipe`.
- Complete stderr content: `Connection closed by 10.4.42.243 port 22`.
- Stdout is empty.

## Timing

- Local start: `2026-11-05T08:25:49.193920+08:00`.
- Local finish: `2026-11-05T08:25:50.178426+08:00`.
- Elapsed: `1.0 s`.
- No server-side start or finish time was returned, so server-side timing is unknown.

## Engineering interpretation

The transport closed immediately and the evidence stream is incomplete. The available evidence does not establish that the remote payload reached its preflight or first-write stage. It therefore cannot support a claim that no server-side partial state exists. The attempt is preserved as failed/unknown-partial, with no cleanup or retry.

`batch-extract` was not opened or launched. No arrays or loader were accessed by this local workflow. The occupancy hold `v0r02f-hold` remains active pending the user's decision.

## Policy state

The control-upload gate was closed before evidence inspection. The close audit reports no true authorization switches and policy SHA-256 `d4f976a9bceada3777b4a14e7c1bf16999a2db993b60485e5d8008cabfc7e3ec`.
