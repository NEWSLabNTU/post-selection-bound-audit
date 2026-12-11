# CL286 original N run log: P6 retrieval addendum
Tier 1 - Incomplete attribution could overstate rehearsal coverage; retain the raw evidence and unresolved scope.
Action: none

## Disposition
Proposed P6 verdict: UNKNOWN. The original log was retrieved successfully, closing the missing-file transfer gap. It does not close all generation/process attribution and historical completeness premises. This is neither a demonstrated prohibited access nor approval for formal truth access. P1-P5 and the separate historical tool-audit coverage are unchanged. [C01][C02][C03]

## Step zero and transfer
The dispatched draft and adjacent receipt matched; all five referenced digests matched. A check plan, request digest, wrapper identity and invocation were recorded before the single foreground transfer. The logged request ran nvidia-smi first, then read exactly one regular file with no directory discovery or remote writes [C05][C06]. No retry or alternate file was used. [C04][C05][C06]

The source is the original cases/N/truth_run_01/run.log. Its fully resolved path was unchanged, lstat and open-fd identity agreed, and dev/inode/mode/size/mtime/ctime stayed stable across the read. Decoded length equalled source size and the local SHA equalled source SHA. The payload was saved as original_run.log, separate from metadata; console truncation is not payload truncation. [C01][C07][C08]

Raw bytes: 19905; lines: 345. Source observation time: 2026-11-25T06:47:47.419340+00:00. Wrapper record: `D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\phase_b\ssh_log\3014_10.4.42.241`; wrapper SSH rc: 0. Source digest and exact identity fields are in records/source_identity.json; raw-file digest is bound below. [C01][C07][C09]

## Generation coverage
| Segment | Existing identity and chronology | Log mapping | Remaining coverage limit |
|---|---|---|---|
| Generation 1 | PID 458015; start 2026-11-24T03:52:22+08:00; terminal ack_timeout | C1 acknowledgement traceback at line 61, byte offset 4301 | Earlier capacity/scoring output has no complete per-PID timestamped boundary; no precise time can be assigned to every byte |
| Interruption/resumption | Same run id; planned C1 timeout followed by continue_intent in saved timeline | Capacity and scoring output continues after the traceback | This ordering is consistent with the saved continuation; does not independently label every child or prove no prior truncation |
| Generation 2 | PID 1859810; start 2026-11-24T23:59:49+08:00; terminal completed | Later cross-scorer return markers and scoring progress; all saved receipts completed | Parent/role attribution derives from saved launch and receipt evidence, not PID tags in this log |

The generation rows are bound to records/assessment.json and the prior OBSERVATIONS/TIMELINE records. The traceback text says “24-hour acknowledgement deadline expired”; the installed N runtime deliberately changes the first-generation C1 deadline to two seconds and restores it afterward. Thus this is the planned acknowledgement failure, not a HDF5 guard denial. [C02][C03][C10][C11]

## Guard events and installation
Across the complete retrieved stream: 0 denial candidates, 17 capacity markers, 1 acknowledgement-timeout markers and 6 cross-return markers. Event offsets are retained in assessment.json. There is no guard event for which a prohibited operation/target/time or blocked disposition can be reported. Absence of such markers does not independently count successful opens. [C02]

Existing installation evidence places the audit hook and HDF5/H5Truth sentinels in p14_runtime.install before T.main, and the detached entry is replaced with p14_entry. Preparation baseline children install their hook at function entry; preparation and comparison stderr cover their own subprocesses. Those previously accepted logs were not retrieved again. The original P6 is assessed within this registered guard scope, without requiring a new system tracer. [C10][C11][C12]

Remaining uncertainty is precise: this log does not positively identify every guarded child's coverage interval, and present stable identity/size does not establish whether earlier bytes were ever truncated or rotated. The saved static redirection uses append for both generations, but no new rotation listing or extra remote evidence was requested. The self-reported zero in the comparison output remains a result field, not an independent open counter. No direct contradictory access evidence was found in the retrieved log. Therefore UNKNOWN is retained rather than PASS or FAIL. [C01][C02][C10][C11][C12]

## Premises, audit and limits
Premises: source identity/validation/raw bytes support the transfer conclusion; saved generations/timeline support chronology; guard/code tables support installation scope. Tools: retrieve_original_runlog.py and assess_original_runlog.py, plus the dispatch-bound ssh_log.py. Background: the prior conditional gate and P6 addendum. New files and their digests are in SHA256SUMS.txt. [C04][C06][C10][C11][C13][C14]

The request and invocation are the exact audit record for this transfer: one wrapper call, one regular-file open, no remote file creation, no process signal, no N launch/resume, and no formal protected-input read. Historical tool audit is not promoted by this transfer. Unread scope: rotation files, other remote files, protected inputs and other session fragments. No Wayformer action. Submission closes this retrieval on the available evidence and awaits coordinator review. [C05][C06][C09][C12]

```claims
C01 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/p6_original_runlog/original_run.log | c4b74c7015b16e4b0f5ee3256bada376191f7ef765f067732e90223a862212b3
C02 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/p6_original_runlog/records/assessment.json | b3ccd5e20374168670e74332914cd4236a7a5085cf79abf24ef236fa47563e2b
C03 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/OBSERVATIONS.json | 41881cb5f864e1d0a7aa599875d724ebd7ad5ae6c0ade52918f9f41155ab0f3f
C04 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/p6_original_runlog/records/step0.json | 109cdf547759e39183c4bc14ce305955fa239e4f793b30f76664f8257471c449
C05 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/p6_original_runlog/request.sh | 9a05bfacc2249c2a2c509169d62f551119d7940b47e3ae9b5496615cff6ddb77
C06 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/p6_original_runlog/records/invocation.json | e5a5b6b8d6016208ca01c13e5cb87fb6eb724062aea1fdc780971dcd8ed6ded0
C07 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/p6_original_runlog/records/source_identity.json | 30a8f5038b0418db11d61ea420473408eda1d9330a2b385b7f498c5b3b2952b8
C08 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/p6_original_runlog/records/validation.json | 6cc5ab7ba231d4add6df9cd905e3f5ba357df658b3ce71da92e71f6c1b3dcc9a
C09 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/p6_original_runlog/records/wrapper_record.json | c0d0656f0fe967b9540c952088ae5b7544ea35ee1bdb601c76d5bde7bcba9ea7
C10 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/records/p6_audit/code_locations.json | a434b2dfa03fe360b8a09bd5d0fd552c0eeb1aadbbb5cf3c4e1efd36b3777516
C11 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/TIMELINE.json | 4da7e69b9f3a2112337d0f1bf5fb25ace1d16e77d8b5d0331464be0a657f1914
C12 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/ADDENDUM_P6_TOOL_AUDIT_r1.md | a2a0ce25188efc83378147a6ff751a904c2a56609f0785574e9d3fc77b2ab2f0
C13 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/retrieve_original_runlog.py | 27cf308883efb008dc1f9697dac04eb082e838422ba4d09e13ab25ebca6d9b7a
C14 | sha | cl286_noise_controls_execution/N_FINAL_REPORT_20261125/assess_original_runlog.py | a5196ef0c8e0f4edab4a25158c1fc77ca99f46573f2bf6c9609187128fb20974
```
