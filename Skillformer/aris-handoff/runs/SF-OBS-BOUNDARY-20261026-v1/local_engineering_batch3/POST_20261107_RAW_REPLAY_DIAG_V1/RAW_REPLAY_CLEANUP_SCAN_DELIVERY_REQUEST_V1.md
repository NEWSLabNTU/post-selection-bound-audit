# Claude review request — Raw replay cleanup scan and occupancy preview v1

Contract `SF-OBS-BOUNDARY-20261026-v1`. Local implementation and evidence review. Please record reviewer identity, model family and whether the session is fresh. Review the exact hashes in `RAW_REPLAY_CLEANUP_SCAN_MANIFEST_V1.json`.

## Supervisor change

- `a4_detached_supervisor_scan_v1.py` preserves v3 identity/owner checks, marker matching, exclusions, unreadable accounting and fail-closed unknowns. An unknown latches the extension past the old six-round or child cleanup cutoff. The scan loop stops on verified clearance or the existing absolute TERM cutoff with one second reserved for writing the state/terminal receipt. No TERM, KILL or hard deadline is extended.
- Only `pid`, `comm`, `ppid`, and `starttime` are recorded for an unknown. Values are null if unavailable, including the PID for a scan-wide failure. Each scan retains at most 128 identities and reports omitted count without changing the unknown counter. Scan history rolls at a 36 KiB serialization target, keeping the latest complete census and numbering rounds to show earlier omissions. A single latest row may exceed that target if the inherited census is itself large. Existing readback envelope caps remain.
- `a4_detached_supervisor_v6.py` uses the new helper only for the supervisor sweep. Its watchdog still uses the original v3 process API, and `a4_detached_remote_v7.py` changes the launched supervisor file. Signals still use the v3 pidfd recheck, marker and protected `unitraj_av2_v1` cmdline guard. Watchdog/readback scan semantics and allowlists are unchanged. Existing v13 plans stay pinned to their historical bytes. Any later deployment needs a separately reviewed bundle and chain binding.

## Historical reconcile

Please verify the three conjunctive evidence checks in `RAW_REPLAY_CLEANUP_RECONCILE_DESIGN_V1.md` against ATTEMPT2's authenticated wire. The preview authenticates the original records, preserves `UNRESOLVED` and projects two fields on the target only. It refuses the live policy path. Claude PASS and separate user approval are required for any subsequent real policy edit, even though that edit would be local. The hold remains active.

## Verification

- Windows Python 3.9.13 with `-I -B` passed 9 tests in `test_a4_cleanup_scan_v1.py`. Cases include extension beyond six rounds, timeout with the one-second reserve, unchanged short handling for unreadable alone, stat-only unknown detail, bounded rolling trace, rejection of a protected cmdline, a failure for each missing reconcile criterion, and exact target-only mutation by the real preview CLI. Process tests use controlled proc fixtures and a synthetic clock on Windows. This delivery did not run a Linux process-lifecycle test.
- The copied-policy integration used the actual saved ATTEMPT2 wire and returned files. See `test-evidence/CLEANUP_SCAN_V1_1794032090178/PREVIEW_AUDIT.json` and `POLICY_FIELD_DIFF.json`. Live policy SHA-256 remained `1479ef79508b62b83d2cb410dd580cb3eadaf070369d2f0e0bde657663de6f88`.
- The existing v13 chain regression initially stopped at init because the current policy snapshot already includes the test's three fixed replay entries. It passed on a separate reconstructed policy fixture with those three entries removed and the original harness unchanged. Its injected SSH boundary was exercised six times. Results are in `test-evidence/R2_18e5aef5d612aca4/SUMMARY.json` and the regression log under `CLEANUP_SCAN_V1_1794032090178`.
- The independent source audit is in `RAW_REPLAY_SOURCE_CONSISTENCY_AUDIT_V1.md`. Scientific options are proposals in `aris-handoff/AMENDMENT_REQUEST.md`. The audit does not use this diagnostic result for U or output_only.
