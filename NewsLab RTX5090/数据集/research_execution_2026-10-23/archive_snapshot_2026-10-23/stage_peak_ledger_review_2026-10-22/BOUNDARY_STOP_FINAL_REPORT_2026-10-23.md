# Full conversion boundary-stop final report

Status: completed successfully at a clean committed recording boundary. No data were deleted or rewritten.

- Target Python: PID 1219245, start identity 616445466, owner thsxw.
- Wrapper: PID 1219241; it was not signaled.
- Watcher armed after completed ordinal 119 and event-file size 34,018 bytes, so earlier events could not trigger it.
- The existing stopped process was resumed at server-reported `2026-10-23T03:29:10Z`.
- Recording 120 (`2021.06.14.18.33.41_veh-35`) committed and emitted `recording_complete` at server-reported `2026-10-23T03:32:00Z`.
- The watcher sent SIGSTOP only to the identity-checked Python PID. In stopped state it verified: event tail is that completion; publication is in the ledger; manifest exists; reservations are empty; writer `.staging` is empty.
- SIGINT was inherited ignored. SIGTERM was default, so the watcher sent pending SIGTERM to the stopped Python and then SIGCONT to deliver it.
- Python, wrapper, and watcher all exited. Wrapper recorded `final_exit_code=143`.
- Final published count is 120/710. No ordinal 121 transaction started.
- Final writer allocated value in the completion event: 169,375,997,952 bytes.

Runtime temporary directories are not writer staging. The launcher assigns TMPDIR/TMP/TEMP to the project runtime `tmp` path. At final verification that directory contained 121 directories totaling 395,773 logical bytes. They were retained and did not block the clean writer-boundary decision.

## Clock note

A bounded comparison used local UTC immediately before and after one remote `date -u` call:

- local before: `2026-10-23T03:35:14.6398782Z`
- server reported: `2026-10-23T03:31:24.302836803Z`
- local after: `2026-10-23T03:35:15.2151255Z`

The server clock lagged the local clock by approximately 230.34–230.91 seconds at that check. All event and watcher timestamps above are server-reported; they should not be compared directly to user-message timestamps without applying this bounded offset.

## Evidence hashes

- `boundary_stop_receipt.json`: `a7cbe14013bb2b4a8360144a9167bd5acec5c2d5b6983a8034338f2b658b1255`
- `boundary_stop_watcher.jsonl`: `1cc238af06767ccf84fe79692d755e952035e0e730977da8359ce32e4ba42987`
- watcher source: `226b4d468e9412eb6b647dea683d68be7a0936381c814c7609503eff3c27a4db`
- deployed launcher: `8597fb241aa706fd4f2b10027818ee03818f1861dad492b3600e630808ff7949`
