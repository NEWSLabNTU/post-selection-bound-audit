# Receipt v6 fix and rchar-v5-v2 upload preparation report

## 1. Scope and outcome

This is local-only engineering preparation under contract `SF-OBS-BOUNDARY-20261026-v1`. No server connection, real-data read, GPU use, real-policy mutation, real-policy initialization, upload, retry, cleanup, or automatic reconnect was performed.

The immediate cause of the first `v0b05` parent failure is confirmed as a receipt-layer wiring error: worker v14 ultimately executes the pinned worker v11 logic, which calls `receipt_tool.run(...)`; receipt v5 exports `main(...)` but not `run(...)`.

## 2. Preserved batch state and hold release

- Failed parent: `2021.07.23.00.10.00_veh-47`.
- The extraction wrapper returned successfully and passed the worker's extraction/stderr gate before the worker entered receipt construction. The preserved traceback then fails at the `receipt_tool.run(...)` call.
- The parent remains `FAILED_PRESERVED`; this report does not relabel it as accepted.
- Its existing extraction output is retained without cleanup, movement, or mutation.
- The other 51 planned `v0b05` parents remain `NOT_STARTED`.
- Ledger: revision 136, SHA-256 `bfc7fb8929b2693a181f16e17ce71d067579b83a87e0adb74606278fc94f41d0`.
- Batch summary is `STOPPED_PARENT_FAILURE` with `unclosed_running_parent=null`; the worker SSH returned and there was no retry or automatic reconnect.
- At release the real policy SHA-256 was `b2ce742a3610d1818d1d91e3f26836dd94a08da987a782f60ebf38aac23b655d`, with `execution_forbidden=true`, all action authorization switches false, and no active action/approval.
- A direct Windows CIM command-line process enumeration was denied by the local sandbox. The release record therefore relies on the returned worker/driver evidence and does not claim an extra live server-side process scan.
- `v0b05-hold` was released at `2026-11-04T00:24:42.5340268+08:00`. The release record is `SCALEOUT_BATCHES_20261031/v0b05/RELEASE_RECORD.md`.

## 3. Versioned fix

New file: `aris-handoff/tools/formal_parent_receipt_v6.py`.

Receipt v6:

1. loads receipt v5 only after checking its exact SHA-256 `84c8724fb6707da19e60f6215954fd74aae4866cf76dd13e2c446cb59364b993`;
2. exports the exact three-argument `run(spec_path, spec_sha, output)` interface used by the worker;
3. delegates `run` to the already pinned v4 implementation used by receipt v5's CLI path;
4. delegates CLI `main` to receipt v5;
5. changes no receipt validation rule.

No new worker or supervisor version was required. Worker v14 and supervisor v11 do not embed the receipt SHA; each generated worker request pins the receipt path and SHA. The new `batch_sources_v5.json` changes only the remote tool directory and receipt version/SHA while retaining the reviewed worker v14 and supervisor v11 bytes.

## 4. Local tests

- Receipt-v6 API unit test: PASS, exit 0.
- Real preparer-v6 / batch-sources-v5 pin test: PASS, exit 0.
- Real gate-v10 and runner-v5 policy-copy path to the SSH `Popen` boundary: PASS, exit 0. Only `Popen` was replaced; no SSH process was created. The policy copy was relocked and the real policy was unchanged.
- The Linux end-to-end test is prepared to execute the real worker-v14 -> supervisor-v11 -> receipt-v6 chain with synthetic extraction output. Local `wsl.exe` was blocked before launch with `Wsl/E_ACCESSDENIED`; therefore this test is **not** reported as PASS. Claude must run the exact command in `CLAUDE_WSL_TEST_COMMAND_V1.md` and return exit 0 plus final status `PASS`.

Full structured results are in `LOCAL_TEST_RESULTS_V1.json`.

## 5. New upload package (prepared, not executed)

Prepared batch: `rcharv5tools02`.

- New remote target: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v2`.
- The directory must not already exist.
- The package contains 13 files: formula v4/v5; worker v14/v13/v12/v11; supervisor v11/v10/v9; receipt v6/v5/v4/v3.
- Upload script size: 175,505 bytes, below the fixed 1 MiB upload limit.
- The upload request requires per-file readback SHA, mode 400, and one hard link.
- Plan SHA-256: `4254c1d9a24ae1fd7f768f634c4af4d12c630e57bceacabf49fa5bbcc56cfeec`.
- Script SHA-256: `14ec42ba847ded3a74cfd16a307931f2fbf66d63c687a91941d180c99b64e72b`.
- Manifest SHA-256: `4e4a808b825fd94a710fd2b6bb0fad3fb6f47176ba269889694a8ed0023bc28f`.
- Request SHA-256: `87c991c30d1ce934a7dcfe72569d60480910520269cab01281481ce254dbca58`.
- Policy-init draft SHA-256: `4cc57c2fef8900cea43177e8af93d37c3f59ebe6d68f1fea07a3150e8cd13f0e`.

This is only a reviewable local request. It has not been initialized or authorized and must not be executed until Claude passes the package and the user separately approves the server write.

## 6. Remaining V0 preparation

`batch_sources_v5.json` SHA-256 is `716fcbc719fb59d980e0eb08b0f6caaaa17b45fd7aec17f1c31b35825f30b6ca`. It pins receipt v6 under `scaleout_rchar_v5_v2` and leaves the worker/supervisor SHAs unchanged.

From V0 ledger revision 136:

- 65 ordinary parents are `NOT_STARTED` and eligible for a future normal bundle;
- `2021.07.22.17.54.22_veh-17` remains `FAILED_PRESERVED` and deferred to the separately reviewed retry path;
- `2021.07.23.00.10.00_veh-47` remains `FAILED_PRESERVED` and is likewise deferred to that retry path.

The pinned selection is in `V0_REMAINING_NORMAL_SELECTION_V1.json`.

No executable remaining-V0 runtime bundle was generated. Two required inputs are still absent: (1) the new server tool directory has not been uploaded and accepted, and (2) the user supplied no new runtime start deadline, next-mainline time, cutoff, or policy expiry. Creating an executable bundle without those inputs would fabricate authorization context.

## 7. Review and stop condition

Claude must perform the requested cross-family review and actually run the WSL/Linux chain. Until that review is PASS with no blocking item:

- receipt v6 is not production-unlocked;
- `rcharv5tools02` must not be initialized or uploaded;
- no remaining-V0 bundle may be executed;
- neither failed parent may be silently moved into a normal `NOT_STARTED` plan.
