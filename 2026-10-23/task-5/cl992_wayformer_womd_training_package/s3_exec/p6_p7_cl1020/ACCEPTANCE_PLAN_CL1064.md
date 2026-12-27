# Acceptance plan, gate CL1064 section 4: the rest of a later chain after lack of memory (R-1 to R-7)

Written before the first run. This file's digest, the digests of all scripts and the clock are in records/PRE_RUN_SHA_CL1064_*.txt.
Program: code/cl1064/rearm_chain.py. It uses code/cl1055/rearm.py as delivered under CL1055 (card readings, hold). Property functions: code/cl1064_rehearsal/check_chain.py (r1 to r5, r7).
Driver on 241 (CPU, stand-ins for the programs on the card and for nvidia-smi): code/cl1064_rehearsal/rehearse_cl1064.py. On the PC, real material: code/cl1064_rehearsal/check_pc_chain.py.
Expected values come from the dispatch, the gate or the released files; none is taken from a run.

| Property | Check | Expected, and where it comes from | Case that passes | Case that fails, one change |
|---|---|---|---|---|
| R-1 goes on only after lack of memory, with another user's process before and after, nothing sealed | r1() | last error of that segment's console is torch's OutOfMemoryError; another user's process in the waiter's last look before the segment or in a reading while it ran, and in one after the failure; no SEAL.json (dispatch CL1055 R-1) | ca, cd, cg, ct, cz, cw, co | logs n01 another error, n02 a seal, n03 no other user. In action, nothing renamed and nothing started: cb, cc, cs |
| R-2 same waiter config, code, card rule, allocator, programs; failed files kept | r2(); check_pc_chain.py | one value each over all starts; the command is the one make_p7g_release.py and make_later_release.py write | the same scenes; PC | n04 card rule, n05 code, n06 failed folder gone, n07 allocator; n1 on the PC |
| R-3 not in a low between two jobs | r3() on the driver's own timeline | free memory at or above the release's min_free_mib for hold_seconds without a break before the first start after a failure; 300 s as delivered under CL1055, 4 s in the rehearsal | ca with lows of 2 s and 3 s; ct | n08 started in a low; in action ca_no_start_in_a_low |
| R-4 at most two further starts of one segment, each with its readings | r4() | 2, from the dispatch | cd: three failures, then it stops; cg: three different segments once each | n09 a fourth start, n10 a failure without its reading |
| R-5 one program of ours at a time; the rest runs in order, each once | r5() | order of the first release | ca, cg, ct, cz, cq, cw, co | n11 overlap |
| R-6 on the server in tmux, without the PC | parent process of the step, the waiter and the next step; mode long: the connection that started the rehearsal is closed while it runs | the tmux server as parent | ca_R6; rehearsal in mode long | none: a step started outside tmux would show another parent |
| R-7 the rest is field-identical to the first release; sealed segments never run again; cited digests are those on disk | r7() on every release and on the parameter files the programs were run with; check_pc_chain.py on seed 06's real release for a failure at each of its 12 segments | first release, with each reference replaced by the digest of SEAL.json on disk (gate CL1064 section 4) | ca, cd, cg, ct, cz, cw, co; PC | n12 a sealed segment in the rest, n13 a sealed segment ran again, n14 and n15 one parameter changed, n16 a digest that is not on disk; in action ck: a seal on disk was altered, the step stops |

Properties not listed in the gate:

| Property | Loss it prevents | Passes | Fails |
|---|---|---|---|
| X-1 the step does not touch a release file that another step holds | it would undo the pause of one seed's chain for the next seed's main segments | - | ch: the file is held, the step stops |
| X-4 sent while another step holds the chain, it waits, and covers the chain after it was let go | the normal order on 12-13: seed 07's step 1 holds seed 06's chain | cp | ch |
| X-2 without any failure the step changes nothing and ends | a step that disturbs the normal case | cq | - |
| X-3 the next seed's later step, when it stopped because it saw this chain fail, waits again behind it; one that stopped for another reason is left alone | the next seed's chain would not start that night although this chain went on | ca, cz | co: another reason; cb, cc, cs: this chain does not go on, the later step stays stopped |
