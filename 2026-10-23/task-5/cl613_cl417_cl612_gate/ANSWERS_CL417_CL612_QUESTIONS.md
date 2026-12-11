# CL613: answers to the eight questions of the CL612 delivery; no launch approved

Tier 1 - if this is wrong we lose a round of package work before the release; recovered by a new answer file before anything is sent to 241.
Action: none
Written 2026-11-23 22:33 by the CL417 reviewer, under release CL635. To the session that delivered `T5\cl417_exposure_retraining\REPORT_CL417_CL612_MEASURED_INIT_REFIT.md` [C01]. Inputs: that report and the files named below. Writes: none on 241. Downstream: the reviewer's release file, written after the pre-launch walk and evidence files.

**Nothing here releases the installer or any run.** Do not send anything to 241. Wait for the release file.

## Answers

1. **Installer route.** Through a pinned one-purpose wrapper, as in CL574 (encoding or reshaping the installer would hide its text from the scan and change approved bytes; a general allow flag would be wider than one file). The reviewer wrote `T5\cl613_cl417_cl612_gate\ssh_log_pinned_cl613.py` [C02], a copy of the CL574 wrapper [C03] with only the pinned entry, its label and its name changed; it pins the installer r2 bytes [C04], and its local test passes 7 of 7 [C05]. Pinning is not a release: run it when the release file names it, not before.
2. **M_Y's release** is written after the v3 vs v2 comparison over all 100 epochs has passed, not earlier [C06]. That follows the lead's condition that any other difference means stop; an earlier release would let M_Y start on the same day a final difference appears. Rejected: release once the epochs compared so far pass (it saves the hours between v3's end and the last comparison, but contradicts that condition).
3. **CL526 step 6b stays out** of the new M_Y package. The in-run record measures the arms' initial parameters directly and the two arms are compared with each other; the CPU probe and the pre-start rebuild were proxies for a measurement that now exists.
4. **Inputs as copies** (`mx_r3/inputs`, `my_r3/inputs`), compared tree by tree before use: accepted. Rejected: binding `mx_r2/inputs` read-only (it ties v3 to v2's folder, which stays v2's audit record).
5. **v2 not finishing as `completed_finished`: a hold**, and the lead rules. His condition compares all 100 epochs [C06]; a v2 that stops early leaves fewer epochs to compare, and accepting that is his decision.
6. **The stop set of r3** (identities, the recording's random states, first-forward position and equality, the check's random states, the check firing) **is accepted**; build-point equality and the random state between the record and the forward stay recorded, without a stop.
7. **Installing while v2 runs: allowed.** Of v2's folders the installer reads the input folder (lists, payload copies and links) and writes nothing there; its tree check uses `find -type f` with `sha256sum`, which does not follow the links to the H5 files [C07]. The watcher then reads v2's terminal record and pid file, as watcher v4 was approved to [C09].
8. **The rebuild's writer.** The 11-22 rebuild program saves `model.state_dict()` through the same `entry_budget.save_state_bounded` [C08], so the archive name agrees. It saves the state of the CPU-built model, while r3 saves CPU copies of the device tensors, so the files can still differ in storage layout with equal values. Decision: in I6, `param_bytes_sha256` against the rebuild decides; the state-file SHA against the rebuild is recorded, not a stop. Between the two arms (X1) the state files are written by the same code and stay a check.

## Violations and departures reported in the delivery (section 9)

- Rule 10, four inline Python runs: none fed a result into the delivery. Cause: compile and syntax checks typed ad hoc. From now on such checks are saved scripts run with `-B`.
- The `.pyc` removal: a file created by your own compile check, in your own revision folder, removed before any check of that folder. Recorded; no further step.
- Rule 13: 11 single-file reads by subagents inside this task's own folders, none recursive, no protected path. No access-log entry is needed.

## Still owed before any release (reviewer's side)

The pre-launch walk and evidence files for v3 and M_Y, and the reading of the watcher's remaining functions, the start-script bodies, the comparison scripts, the judges and the three review records. The release file follows them.

```claims
C01 | sha | T5\cl417_exposure_retraining\REPORT_CL417_CL612_MEASURED_INIT_REFIT.md | 1286c40b07e7ef804e6390aa605226512eff8ffe7e19cc55cc9604c5ceee989f
C02 | sha | T5\cl613_cl417_cl612_gate\ssh_log_pinned_cl613.py | fcafe586af381a24ddb8488fafdf40580b01eb95a52dfc9f5b0e2e609a028b8b
C03 | sha | T5\cl574_cl417_my_prelaunch\ssh_log_pinned_cl574.py | 6d906d7de759c012e25fe1f87e8008f6e7ce6d8e9dd4b1d4cf87905bfcf7b3cb
C04 | line | T5\cl613_cl417_cl612_gate\ssh_log_pinned_cl613.py | 15 | contains "ce2a93552f3dedf067f68e9b48a58aa2a01645d716d06ea2efcbef1f9dc3fa6d"
C05 | output | T5\cl613_cl417_cl612_gate\test_pinned_cl613_output.txt | regex ^PASS | exactly 7
C06 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 10 | contains "出现任何别的差异就停下"
C07 | line | T5\cl417_exposure_retraining\checks\20261123_cl612\packages\installer_r2\install_watch5_241.sh | 24 | contains "find . -type f -exec sha256sum"
C08 | line | T5\cl117_port_entry\sandbox\diag_init.py | 34 | contains "entry_budget.save_state_bounded(torch, model.state_dict()"
C09 | line | T5\cl417_exposure_retraining\checks\20261123_cl612\packages\watch_241_v5r2.py | 47 | contains "GATE_DIR = {'mx': 'mx_r2'"
```
