# Acceptance plan, dispatch CL1038: main ledgers of the three seeds first

Written before the first run. Script digests are recorded with this file's digest and the clock in records/PRE_RUN_SHA_CL1038_NN.txt.
Where the checks live: the property functions in code/cl1038_rehearsal/check_props.py; the rehearsal driver code/cl1038_rehearsal/rehearse_cl1038.py (241, CPU, stand-ins); M-6 on the real material in code/cl1038_rehearsal/check_m6.py (PC).
Expected values come from the code of the released programs or from the dispatch; no expected value is taken from a run.

| Property | Check | Expected, and where it comes from | Case that passes | Case that fails, one change |
|---|---|---|---|---|
| M-1 main segments first | m1() on the start times of every program run | no zero gate and no positive set starts between the pause request and the start of seed 07's second main segment (dispatch) | a_M1, b_M1, c_M1, d_M1, l_M1: the steps used in the three states of seed 06's chain, between two segments, after a long hold | n06: the chain of today without the steps. n01: one start time moved in a good log |
| M-2 paused between segments, each rest once, same release | m2() on the waiter's events and the digest of the file in place | segments 0 to 11 started once each in order, ended rc 0 and sealed (make_p7g_release.py: twelve segments); digest equal to the launch event's (waiter.py) | a_M2, b_M2, c_M2, d_M2, l_M2 | n02: one start event doubled. n03, n07: another release in place |
| M-3 one program of ours on the card | m3() on start and end of every program run | no overlap (dispatch) | a_M3, b_M3, c_M3, d_M3, l_M3 | n04: one start time moved before the end of the run before. Shown besides, not judged: j, both waiters released at once |
| M-4 stop after a named segment | m4() on the waiter's events | last started = last ended = 5, last event says "no release file with sidecar" (text in waiter.py); 5 is the last 0.1 m set (ORDER in make_p7g_release.py) | e_M4_stands_after_5 | n05: one start event of segment 6 added. i_hold_after_1_asked_during_3: a hold that comes too late moves nothing and says so |
| M-5 the waiter outlasts the hold | m5() on the waiter's process, EXIT.json and events | process there, no EXIT.json, no end event, hold of at least 3,900 s (dispatch names an hour; the waiter's heartbeat is 3,600 s) | l_M5 (production intervals), k_M5 (20 s) | n08: the same waiter with the one config field max_polls set to 8 |
| M-6 seed 07 runs like seed 06 | m6() on both release files, both allocator settings and both hand-over configs | same code manifests (89d17248… and 1af7b766…), same parameters but for the seed's own, same allocator, same rule for the threshold (seed 06's released files) | M6_seed_07_like_seed_06 | n09 to n13: code manifest, batch, threshold, allocator, checkpoint digest, one at a time |

Properties not listed in the dispatch:

| Property | Loss it prevents | Passes | Fails |
|---|---|---|---|
| X-1 if a main segment of seed 07 fails, nothing is run again, nothing else starts and the chain stays held until the coordinator decides | a chain that takes the card while the failure is looked at, or a main segment passed over | g | the scenario itself: the stand-in of seed 07's segment 1 ends rc 1 |
| X-2 the release file is renamed only while the waiter is not reading it | the waiter of seed 06 ends with FileNotFoundError and the rest of the chain is lost | d_moved_between_segments, and every other scenario (the rename falls into a running segment) | shown by x: the waiter's own function raises under constant renaming |
| X-3 the generated scripts for seed 07 run with the released programs | a package that only fits the stand-ins | r_* (mode real) | none; a wrong parameter name makes the released programs stop |
