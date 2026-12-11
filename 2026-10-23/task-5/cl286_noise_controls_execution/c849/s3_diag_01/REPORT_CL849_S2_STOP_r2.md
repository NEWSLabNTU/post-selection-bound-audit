# CL849 revision 12: S2 implementation and first local acceptance stop
Tier 1 - An incorrect acceptance could permit a non-resumable access sequence; recovery is a new, separately authorized synthetic verification with retained evidence.
Action: none
Written: 2026-12-01 16:58

## Disposition

The S2 supplement was received with the supplied digest and an adjacent PASS receipt. It preserves the revision 11 nonzero-child-exit writeback while restricting new revision 12 evidence mutations. [C01]

The first new local unit run stopped at the C-role low-capacity case: observed `stopped`, expected `completed`. [C02][C03] The preceding output records the completed boundary, eligibility, evidence-mutation and directory-sync checks. This is a partial implementation, not an accepted revision 12 candidate. [C02][C03]

The governing dispatch requires stopping on a test/plan mismatch without changing the criteria or rerunning. F4 transmission and subsequent regression scheduling were therefore paused. The existing legacy matrix case has partial observations but no terminal result; its scheduler was stopped and its partial output retained. [C04][C15][N01]

## Measurement and prepared implementation

The saved full-scale synthetic size inventory gives a maximum continuation triple of 9,444,798 bytes (A1); five times that is 47,223,990 bytes, below the fixed 67,108,864-byte cap. B1 has the largest S1-listed role-product total, 475,235,563 bytes; the corresponding fivefold reserve is 2,376,177,815 bytes. Auxiliary marker and acknowledgement sizes are separately itemized, rather than silently included in the product-total definition. [C05]

The candidate was prepared in `amendment04_revision12_candidate`, retaining revision 11 as the baseline. Its source changes address parent-side capacity refusal and reserve, evidence-based truth-mode continuation eligibility, bounded post-read continuation persistence, error retention, and directory synchronization. This paragraph describes the intended change set; the failed acceptance prevents certification of those properties. [N02]

## First failure and uncertainty

The first assertion failure is `C_low final status`. The original stdout and traceback are preserved; the script asserted status before printing the complete returned IPC receipt. Consequently the first log does not identify the specific I/O error. [C02][C03][N03]

Read-only inspection found a synthetic draft, an empty continuation destination and the fixture files, but no C1 actual receipt. Candidate control flow can return a stopped receipt after an actual-publication OSError; this remains a diagnosis to investigate, not proof of an operating-system or fixture defect. No micro-probe or replacement-environment rerun was performed after this failure. [C13][N03]

The local plan and its pin were saved before the run. The boundary values and stopped/completed expectations remain unchanged. [C06][C07]

## Completed, incomplete and untouched work

- The full-scale measurement used two read-only SSH requests: GPU inventory first, followed by stat metadata under the approved synthetic root. Remote experiment-file contents were not opened by that measurement program. [C08][N04]
- Inherited child-exit and two-generation journal runners returned zero. These results do not substitute for the interrupted complete regression matrix or for F4. [C09][C10]
- F4a–F4e, the revision 11 negative rehearsal and the main-module authentication witness were prepared but not sent. Candidate root parity, the complete matrix, and final acceptance remain outstanding. [N01]
- No release construction, freeze, installation, production preflight or development access is claimed or authorized by this report. [N01]

## Scope and tool limitations

Retained attachments: candidate member inventory `amendment04_revision12_candidate/CANDIDATE_SHA256SUMS_REV12_STOP.txt`, full source difference `c849/CANDIDATE_REV12_STOP.diff`, failed-case path inventory `c849/C_LOW_RETAINED_PATHS.json`, implementation-agent scope record `c849/MATRIX_TOOL_SCOPE_STOP.json`, regression stop record and regression tool inputs. These are stop-package records, not release authority. [C11][C12][C13][C14][C15][C16]

Premises closed for this stop decision: CL849 r2/S1/S2, the first local output and traceback, the pinned local plan, saved stat derivation, and completed regression runner receipts. [C01][C02][C03][C04][C05][C06][C07][C09][C10] Candidate functions relevant to the failure were inspected; the unexecuted F4 preparation is not accepted evidence. [C01][C02][C03][C04][C05][C06][C07][C09][C10]

This report does not certify a complete session audit. Branch scope records, candidate inventory and retained differences accompany the stop package. Main-session path lookups for an unavailable delivery-gate skill and guessed output locations returned file-not-found; those calls read no file contents and were not candidate tests. An agent also reported an out-of-scope filename listing of the old revision 11 prelaunch directory; the exact command and returned names are retained in its scope record. This deviation is disclosed independently of the acceptance failure. [N05]

## Proposed recovery, not executed

Keep the current source, test and first outputs intact. In a new diagnostic directory, first print the complete original publication error using a pure-synthetic atomic-publication probe; then decide whether the fault lies in the fixture, host environment or candidate. Any continuation must preserve the same capacity, counting, durability and evidence-retention criteria. This is a recovery proposal, not a request to relax them. [N06]

```claims
C01 | sha | T5\cl849_cl286_revision12_capacity_resume\s2\SUPPLEMENT_CL849_S2_KEEP_EXIT_REWRITE.md | 0fb904844d935667c7615cbfff5094525818b2658e01b56f7e34ce69444674dc
C02 | sha | T5\cl286_noise_controls_execution\c849\LOCAL_UNIT.stdout | e34fd2d2af057b6be051ef9682a0173c461d79821f8546b53568061b8f7673d4
C03 | sha | T5\cl286_noise_controls_execution\c849\LOCAL_UNIT.stderr | 0c746084241dda937e0bf69891999aba44eef929f2088174496946b5e1d1e549
C04 | sha | T5\cl849_cl286_revision12_capacity_resume\DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md | e43eca24d9f488cccf8ff0f5e0d2eda1f3c6d4c53eb990100f83209490834bd9
C05 | sha | T5\cl286_noise_controls_execution\c849\STAT_DERIVATION.json | 5b966757428c3def3136883f00c2b3d63756ee6bba5b6d19bf34d8bd2d08bd56
C06 | sha | T5\cl286_noise_controls_execution\c849\LOCAL_UNIT_ACCEPTANCE.md | 1f92d26dd86c46ce5efdcae7afbfa116a652ac55f7d64ff6a293e9db51776ebc
C07 | sha | T5\cl286_noise_controls_execution\c849\LOCAL_UNIT_PLAN_PIN.txt | c5943fd5cd06e8760f2d5e2a80a5c999c5c01097381fe9c0f97a615441bc4169
C08 | output | T5\cl286_noise_controls_execution\c849\STAT_stat.rc | regex ^0$ | exactly 1
C09 | output | T5\cl286_noise_controls_execution\c849\regression\records\child_exit_24.result.json | regex "rc": 0 | exactly 1
C10 | output | T5\cl286_noise_controls_execution\c849\regression\records\journal_two_generations.result.json | regex "rc": 0 | exactly 1
C11 | sha | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\CANDIDATE_SHA256SUMS_REV12_STOP.txt | 54c16049699274e30d0fcce3dfb2b1f2abd0067cc9297dc5f096aa03a2b5ee8a
C12 | sha | T5\cl286_noise_controls_execution\c849\CANDIDATE_REV12_STOP.diff | 6e02e80a68053553fa52a05f4f8c00bbb385dc9b4b03b3d00120db0e6240a889
C13 | sha | T5\cl286_noise_controls_execution\c849\C_LOW_RETAINED_PATHS.json | a535b78eea6c9560d9f3ef46ab3e28880724a7fbce41f0b1ef9755719092f397
C14 | sha | T5\cl286_noise_controls_execution\c849\MATRIX_TOOL_SCOPE_STOP.json | f5626990e160d8ac8f6edd9889e7e6d9ef67c31dbcb86950205c8bbfe18240ca
C15 | sha | T5\cl286_noise_controls_execution\c849\regression\STOP.json | 245e8f67d27482cf83f494e5893cfafc2a45d9621265f9e40576b8acd4c48509
C16 | sha | T5\cl286_noise_controls_execution\c849\regression\tool_inputs.json | 59c9b8c131de66217dc44115ff19644448e8a84c8fab5d4a2518ed85d052cfd7
N01 | nocode | Executor activity and stop disposition recorded in this session; not a claim that pending tests passed.
N02 | nocode | Description of intended changes, explicitly withheld from acceptance.
N03 | nocode | Direct read-only inspection and incomplete-error-evidence limitation; no asserted root cause.
N04 | nocode | Measurement invocation and remote_stat.py inspected; the script uses lstat, not file-content reads.
N05 | nocode | Scope disclosure of this session and agent notices; complete historical tool coverage is not claimed.
N06 | nocode | Unexecuted recovery proposal preserving existing criteria.
```
