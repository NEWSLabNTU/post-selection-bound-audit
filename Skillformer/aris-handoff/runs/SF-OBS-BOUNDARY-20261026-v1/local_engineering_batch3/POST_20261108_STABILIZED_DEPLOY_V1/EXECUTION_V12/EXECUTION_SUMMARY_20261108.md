# Raw readback execution (executor v12), 2026-11-08 about 18:41–18:43 local, Claude Opus 5.5

## Basis

- **Review:** Codex binding review 12, VERDICT PASS (`CODEX_BINDING_REVIEW_ATTEMPT12/RESPONSE_TEXT.md`, `d124b404…`).
  - It found one non-blocking item, N1: the request documents cite the old template SHA. It is recorded and left
    unchanged.
  - Claude's check is in `CODEX_BINDING_REVIEW_ATTEMPT12/CLAUDE_VERIFICATION.md`.
- **Probe:** `SERVER_PROBES/readback_20261108T1841`, one read-only SSH, finished 10:41:35Z.
  - stdout SHA: `a17e8bc4…`.
  - INSPECTION: CLEAR, with these processes:
    - CL107: 6 rows matching the allow-list, 10,228 MiB on the GPU;
    - CL98 serve;
    - no a4 process of ours.
  - The GPU also holds two compute apps that are not in this account's ps (other lab users).
- **VPN:** `VPN_CHECKS/readback_vpn_20261108T1843`.
  - Steps: begin at 10:42:07Z, then one escalated bare `rasdial` (PowerShell tool, dangerouslyDisableSandbox), then
    finish.
  - The output showed NEWSLAB442. Span 16.7 s; no reconnect.
- **Clock:** `scaleout_clock_remeasure_rb1108a`.

## Execution

The command was:

`execute_delegated_action_v12.py raw_readback CODEX_BINDING_REVIEW_ATTEMPT12/RESPONSE_TEXT.md readback_20261108T1841 readback_vpn_20261108T1843 scaleout_clock_remeasure_rb1108a`

- **Exit code and run record:** exit 0; the record is `EXECUTION_V12/a4_raw_readback_20261108_v1/R20261108T104245820_6418/`.
- **Steps:** every step returned exit 0, in this order:
  1. review
  2. fresh
  3. inputs
  4. policy precheck
  5. clock
  6. quiet_window
  7. approval precheck
  8. fresh
  9. INIT_CLAIM
  10. init
  11. open
  12. runner
  13. close
  14. record-result
  15. reconcile
  16. final_check PASS
- **Single-use checks:** one runner invocation and one close; the gate was not left open.
- **Approval fields:**
  - quiet-window field: 5,732 minutes, derived from the user's "至少4天";
  - running and GPU job: true, with the CL107 decision bound;
  - server_expires_at: 11:05:43Z.
- **Result:** readback status READBACK_PASS. The runner SUMMARY is `A4_ACTIONS/a4_raw_readback_20261108_v1/ATTEMPT1/SUMMARY.json`.
- **Reconcile:** reconcile_state COMMITTED_RELEASED. The raw task's occupancy changed from LAUNCHED to RELEASED.
- **Live policy:** `8b336a51…` → `a45b175c…`. The hold `read2-final-20261105-hold` was not released (`hold_released`
  false).

## What the readback found: the raw task FAILED (negative result, preserved)

`terminal_by_readback.outcome` = **FAILED**. The status is `FAILED_RUN_PROGRESS`, in phase training, and the error is
`nonfinite S6 gradient element at update 5934`.

| Item | Value |
|---|---|
| Last completed update | 5,933 of 19,200 |
| Training time | 1,003 s |
| Job time | 1,009 s |
| Validations (V0 ADE) | 960: 2.111, 1,920: 1.111, 2,880: 0.731, 3,840: 0.599, **4,800: 0.455 (best)**, 5,760: 3.488 |
| Best prefix checkpoint (server) | `prefix_best_checkpoint_u4800.pt`, `be04c890…`, 30.6 MB |
| Ordinary clipping | 4,830 of 5,933 updates |
| FP64 rescale events | 43, at updates 5,891–5,933; total norm rose from 2.1e19 to 1.4e36 |
| Loss (20-update median) | about 0.13–0.17 up to update ~5,700; 1.17 at 5,721–5,740; about 2.3–3.3 at 5,800–5,933 |
| Learning rate | warmup reaches about 3.0e-4 (the peak) by update ~5,700 |
| Identity | raw_waypoint, q full, seed 1001, lr 3e-4, interval 960, preregistration `0fa06289…` |

The stabilized handling behaved as designed. FP32 overflow was rescaled in FP64, and the first nonfinite gradient
element stopped the run (FAIL_STOP). The run left a validated prefix curve and a failure record.

The rule for this case is already reviewed: the prefix of a failed calibration may be used only for permitted
calibration decisions. It is excluded from formal learning-rate selection and from B scoring, and its cost counts.

**Raw evidence files.** All are under `A4_ACTIONS/a4_raw_readback_20261108_v1/ATTEMPT1/RETURNED/`:

- `training/prefix/prefix_curve.json` `2daac1ec…`;
- `training/prefix/failure_record.json` `42e93db5…`;
- `training/gradient_norm_rescaled.jsonl` `f2cd04ab…`.

## Not done

- **output_only:** not started. The chain requires raw readback COMPLETE first.
- **New experiment, plan change or contract change:** none.
- **Retry or cleanup:** none.

What follows is the user's decision.
