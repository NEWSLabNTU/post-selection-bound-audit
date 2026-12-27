# Amendment 02 to ACCEPTANCE_PLAN_FOLLOW.md (7669737f...), written before the second rehearsal
Check script: rehearse_follow_02.py. All rows are run again. Changes after rehearsal 01:
- F0 failed for a real defect of the config: final_read_args cap 5 s is shorter than the read script's own 5 s CPU sample + pmon. Now 60 s (follow133_real_r2.json).
- F6/F7: exit codes 9 and 10 were as expected; the must-not text 'EXIT 0' also matched 'LEDGER_EXIT 0'. Now ' EXIT 0 DONE'. The property (not DONE) is unchanged.
2026-12-13T00:54:26+08:00
