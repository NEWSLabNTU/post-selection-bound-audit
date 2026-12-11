# Raw launch request: `a4_raw_task_20261108_v1` ATTEMPT1

- Contract `SF-OBS-BOUNDARY-20261026-v1`; preregistration `0fa06289…`; chain v20 (Codex fix4 PASS, `CODEX_FIX4_REVIEW_RESPONSE_V1.md` `aea6b00c…`).
- Delegation record: `DELEGATED_DEPLOY_DECISIONS_20261108_V1.md`.
- Field diff against the reviewed drafts: `TONIGHT_BINDINGS_V1/FIELD_DIFF_V1.json` `4d3d7c2d1346c3a7d029aec897beb29f237b49ef9627d398f31df060a02fa2a9`.
- Read-only probe before the action: `SERVER_PROBES/<label>/` (ps -u thsxw and nvidia-smi).
- Final plan `TONIGHT_BINDINGS_V1/RAW_LAUNCH_FINAL_V1.json` `98d7357edc3c866bbe75ee2aac45f880814b541616218291d94df36b98345af6`: the reviewed draft with status READY and the projected calibration authorization (authorized, GPU startup queries, expires_at `2026-11-08T09:45:00+00:00` server time); the training request bytes are the reviewed draft's. Detached raw_waypoint calibration run, H=19,200, seed 1001, lr 3e-4, q full, cuda:0 with a 7,168 MiB cap on the lab-shared GPU (user's shared-GPU decision), stabilized trainer v5 under preregistration `0fa06289…`. Requires the upload PASS.
- Server-only prefix storage up to 110,100,480 bytes under training/prefix.

## Approval text (exact)

User delegation verbatim (2026-11-08, Claude Code session): "接下来就交给你来推进了，VPN已连接，你自己推进吧，不需要我批准。有需要决定的地方你帮我决定和批准。明早起床我在看，你先推进 / 另外，你需要复审的话直接调用API就行，无需我批准". Standing R1 guarantee verbatim (user, 2026-11-06): "我可以保证我们这边在训练的时候另一主线不会有任何动作，所以我们共卡可以尽可能的占用多一些资源". Under that delegation Claude Opus 5.5 approves a4_raw_task_20261108_v1 ATTEMPT1, one action under final plan SHA-256 98d7357edc3c866bbe75ee2aac45f880814b541616218291d94df36b98345af6, one SSH launch, no retry, no cleanup, no automatic reconnect, keeping read2-final-20261105-hold in effect. R1: Claude ran a read-only ps -u thsxw and nvidia-smi query immediately before this action and found no other-mainline GPU job, idle waiter, preflight or launch tool. Scopes: read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1. retain only pid, comm, ppid and starttime for unknown processes. server prefix storage under training/prefix up to 110100480 bytes (two best-so-far checkpoints, the curve and the failure record); the prefix checkpoints are never returned, the curve and failure record only as approved readback evidence.
