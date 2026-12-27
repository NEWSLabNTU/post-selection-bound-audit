# Acceptance plan: follow133_08.py (read-only follow-up of the DenseTNT 08 ledger, 133 tmux), 2026-12-13

Written before the first deploy; digest in ACCEPTANCE_PLAN_FOLLOW_DIGEST.txt. Check script: rehearse_follow_01.py (MANIFEST.txt), run on 133, CPU.
Origin of expected values: SUPPLEMENT_CL1017_02 section 3 (about one reading per 60 min until exit record and readback; on failure no rerun,
report log tail, exit code, committed windows); read08_root.sh line 35 (5858 windows, 3299254 rows); exit codes in the program header.

| Row | Property | Must pass | Must fail (one field changed) |
|---|---|---|---|
| F0/F1 | exit 0, all windows and rows, readback PASS -> DONE | F0: the two real scripts re-pointed at the finished 07 ledger (read-only); F1: stand-ins with periodic readings | F2, F6, F7 |
| F2 | ledger exit code 1 -> no DONE, no readback, log tail + windows recorded | F1 | exit_code 1 -> EXIT 8 |
| F3 | chain ended without a launch -> stop waiting | F1 | chain log has an EXIT line, no launch.json -> EXIT 5 |
| F4 | supervisor gone without exit_code.txt is not taken for a normal end | F1 | no exit_code.txt -> EXIT 4 |
| F5 | only the bound read scripts run | F1 | digest of the read script changed -> EXIT 2, nothing read |
| F6 | readback failure is reported | F1 | readback result FAIL -> EXIT 9 |
| F7 | exit 0 with windows missing is not DONE | F1 | final windows 9 of 10 -> EXIT 10 |
| X1 | the 07 ledger folder is unchanged (not listed; loss prevented: touching a finished ledger) | names, sizes, mtimes before = after | - |
| X2 | no real 08 path is created (not listed; loss prevented: blocking the real launch) | lock, runtime, ledger, RATE_1H, readings absent | - |

Not exercised: the 60-minute interval (rehearsal 4 s), a reboot of 133, the launch cap.
