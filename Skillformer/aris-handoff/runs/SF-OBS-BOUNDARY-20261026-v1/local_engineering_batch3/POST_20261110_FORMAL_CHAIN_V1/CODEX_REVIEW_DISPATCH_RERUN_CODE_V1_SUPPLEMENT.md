# Supplement to the rerun code review, package R1 (round 1)

> 中文摘要：补交本地真实入口演练的结果。演练中修复了执行器的 2 个问题，所以执行器的 SHA 变了。其余文件不变。

Please review package R1 with the following changes and additions (same scope, read-only).

**Executor changed after the dispatch.**
- `RERUN_V1/execute_delegated_action_v14.py` is now `c18d6faa49b1da08eb9c0a3b39262a7247cc23ce80f5638551d9046f39d02187`.
- It was derived again from `RERUN_BUILD_PARTS/executor_v14_prepare.py` (`42b0d0fc…a7c9`) by the unchanged `derive_executor_v14.py`.
- The walk found 2 problems, both fixed:
  1. the probe summary key is `gpu_apps`, not `apps` (`coexist.classify` input);
  2. an `ex.note(..., outcome=...)` field name collided with the note's own outcome; it is now `next_step`.

**Local real-entry walk** (`RERUN_V1/walk_rerun_v1.py`, `a7d6226a…343`; records under `RERUN_V1/test-evidence/walk_w1/`).
- **Setup:** a copy of the live policy; NEXT_ATTEMPT(lraw1001, 1); bindings made by the real `prepare_rerun_v1.py`.
- **Real code:** the real executor v14, gate v24 (child processes) and runner v24 (in process) ran upload, launch and readback r1.
- **SSH boundary:** only the SSH Popen was injected. A local stand-in saved the payload from stdin and exited 255 with `ssh: connect to host 10.4.42.243 port 22: Connection timed out`. Nothing reached the server.
- **Test-only inputs, disclosed in the harness:**
  - the policy copy marks the original readback COMPLETE and the original task RELEASED;
  - after the upload walk, it marks the bundle PASS;
  - `amended_state_v1.decide` returns the manifest's pinned output, since the real classifier needs the real readback;
  - the probe is synthetic: probe `prr_1215` without our own processes, including the D0 warmer's `sleep` child, which the original readback stops first;
  - the clock measurement, review, user approval and window confirmation are synthetic.
- **VPN:** each step used a real VPN record (vpn_record_v2 around a bare `rasdial`: `TESTWALK_W1_UP`, `_LA`, `_RB`).

| Step | Result |
|---|---|
| upload | review, inputs, policy precheck, clock, window, approval precheck, init, open and runner all reached; SSH failed as injected; FAILED_NO_RETRY; close and record-result done |
| launch | as above, plus the amended_state recompute; gate init passed the reservation rules; open passed the reservation rules and the ledger view; runner passed the post-open checks; the payload contains `a4_detached_remote_v16`, `a4_detached_supervisor_v15`, `diag_rerun` and `a4_dr_bundle`; LAUNCH_UNKNOWN with occupancy retained |
| readback r1 | READBACK_FAILED. `c.check_readback_sequence(policy, r2, "init")` then passes, because the phase is re-derived from r1's raw record as `transport_connect` |
| P1 | an earlier probe still holding the warmer's `sleep 120` was refused as an unrecognised same-account process before any claim, as designed |

End with `VERDICT: PASS` or `VERDICT: BLOCK`, listing every blocking issue in one pass.
