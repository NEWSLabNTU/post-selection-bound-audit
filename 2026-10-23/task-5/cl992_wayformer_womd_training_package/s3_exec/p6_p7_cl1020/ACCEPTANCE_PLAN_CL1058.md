# Acceptance plan, release CL1058: let go after a failure (F-1), later segments from a sealed ledger (Z-1 to Z-3)

Written before the first run. This file's digest, the digests of all scripts and the clock are recorded in records/PRE_RUN_SHA_CL1058_*.txt.
Property functions: code/cl1058_rehearsal/check_fz.py (f1, z1, z2, z3) on top of code/cl1038_rehearsal/check_props.py (m1 to m4).
Driver on 241 (CPU, stand-ins): code/cl1058_rehearsal/rehearse_cl1058.py. Z-1 on the real material, on the PC: code/cl1058_rehearsal/check_z.py.
Expected values come from the release CL1058 or from the code of the released programs; none is taken from a run.

| Property | Check | Expected, and where it comes from | Case that passes | Case that fails, one change |
|---|---|---|---|---|
| F-1 after the start step ended "stopped" the release file gets its name back and seed 06's chain goes on; each rest once, with the launched release | f1() on the events of the start step, of the let-go step and of the chain's waiter | one rename, not before the start step's "stopped" end (CL1058 section 3); segments 0 to 11 once each in order, sealed (make_p7g_release.py); digest equal to the launch event's (waiter.py) | fa_F1 (segment 1 of seed 07 fails), fb_F1 (segment 2 fails), fe_second_attempt | in logs: nf1 rename moved before the end, nf2 start step completed, nf3 a rest twice, nf4 another release. In action: fc, sent while the start step runs; fd, sent after it completed: no rename |
| Z-1 order, parameters, threshold rule and allocator as seed 06's later segments | z1() on both releases; allocator read from the programs' own environment | segments 1 to 11 of make_p7g_release.py; the threshold by the rule in handover.py; expandable_segments:True (CL1020-34) | za_Z1 for seeds 07 and 08; Z1_seed_07_like_seed_06 on the PC | nz1 to nz6; n01 to n06: windows, amplitude, order, code, threshold, allocator, checkpoint, one at a time |
| Z-2 the ledger named is the one the start step sealed, and it is this seed's | z2() on the release, the start step's EXIT.json and the ledger folder | seal digest in EXIT.json "seals" (card_step.py); seed in the ledger's HEADER.json (action_ledger.py) | za_Z2 for seeds 07 and 08 | nz7 another seal, nz8 another seed. In action, nothing placed: zc1 ledger replaced, zc2 another seed, zc3 not sealed, zc4 another segment 1 |
| Z-3 each segment at most once, one program of ours on the card | z3() on start and end of every program run | no name twice, no overlap (CL1058 section 4) | za_Z3 (38 runs, three seeds), fa, fb, fe, zb | nz9 a run doubled, nz10 an overlap; za_a_second_start_is_refused |

Properties not listed in the release:

| Property | Loss it prevents | Passes | Fails |
|---|---|---|---|
| X-1 the let-go step refuses while a program of seed 07 can still take the card, although the start step has stopped | two programs of ours on the card: the start step also stops when its hand-over cannot start, while segment 1 runs | fe_second_attempt_lets_go | fe_refused_while_a_program_of_seed_07_is_at_work |
| X-2 the later step of one seed and the main segments of another never wait for each other for ever, and the main segments come first when they were asked for first | an idle card, or a ledger behind noise sets | za_seed_07_waited_for_seed_08s_main_segments, zb | the scenarios themselves |
| X-3 the released noise programs accept what the new tool writes | a package that fits only stand-ins; the real ledger header has other fields than my first stand-in had | r_* (mode real) | none; a wrong field makes the released programs stop |
