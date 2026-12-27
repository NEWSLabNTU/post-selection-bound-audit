# Acceptance plan, dispatch CL1055: start again as it was after lack of memory (R-1 to R-6)

Written before the first run. This file's digest, the digests of all scripts and the clock are in records/PRE_RUN_SHA_CL1055_*.txt.
Property functions: code/cl1055_rehearsal/check_rearm.py (r1 to r5). Driver on 241 (CPU, stand-ins): code/cl1055_rehearsal/rehearse_cl1055.py.
R-2 on the real material, on the PC: code/cl1055_rehearsal/check_pc.py. Expected values come from the dispatch or from the released files; none is taken from a run.

| Property | Check | Expected, and where it comes from | Case that passes | Case that fails, one change |
|---|---|---|---|---|
| R-1 only after lack of memory, with another user's process before and after, nothing sealed | r1() on the kept console, the kept folder and the step's card readings | last error of the console is torch's OutOfMemoryError; a reading "running" and one "after the failure" with a process that is not ours; no SEAL.json (dispatch R-1; card rule in waiter.py: ours = same uid) | ra_R1, rd_R1, rl_R1 | logs: n01 another error, n02 a seal, n03 no other user. In action, nothing renamed and no second start: rb another error, rc alone on the card, rn the other user had left, rs sealed and then out of memory |
| R-2 same bytes, parameters, allocator, threshold; failed files kept | r2() on every start; check_pc.py | one digest each for parameters, waiter config, code and release over all starts; commands equal to switch_241.sh, deploy_and_start_handover_241.sh, make_p7g_release.py | ra_R2, rd_R2, rt_R2, rl_R2; check_pc.py | n04 parameters, n05 code, n06 failed folder gone, n07 allocator; n1 and n2 on the PC |
| R-3 not in a low between two jobs | r3() on the driver's own timeline of the other user's memory, not on the step's readings | free memory at or above the release's min_free_mib for hold_seconds without a break before every further start; hold_seconds 300 from records/HOLD_PERIOD.txt, 4 in the rehearsal | ra_R3 with lows of 2 s and 3 s before the quiet; rt: the card falls after the release went back | n08 start on one reading; in action ra_no_start_in_a_low |
| R-4 at most two further starts; every start and failure has its reading | r4() | 2, from the dispatch | rd_R4: three failures, then it stops | n09 a fourth start, n10 a failure without its reading |
| R-5 one program of ours at a time; hand-over and later segments go on, each once | r5() on start and end of every program run | order of make_p7g_release.py: ledger, zero gates, ten positive sets | ra_R5, rt_R5, rl_R5, rq_R5 | n11 overlap, n12 no hand-over |
| R-6 on the server in tmux, without the PC | parent process of step, waiter and hand-over; mode long: the connection that started the rehearsal is closed while it runs, the result is read by a later one | the tmux server as parent | ra_R6; rehearsal in mode long | none: a step started outside tmux would show another parent |

Properties not listed in the dispatch:

| Property | Loss it prevents | Passes | Fails |
|---|---|---|---|
| X-1 the step does not touch a release file that another step holds | it would undo the pause of seed 06's chain for seed 07's main segments | - | rh: the file is held, the step stops |
| X-2 without any failure the step changes nothing and ends | a step that disturbs the normal case | rq | - |
