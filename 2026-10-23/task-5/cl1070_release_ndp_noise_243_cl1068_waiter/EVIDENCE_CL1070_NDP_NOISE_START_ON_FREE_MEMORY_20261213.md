# EVIDENCE CL1070: what later checks need from the NDPNet noise start under the CL1068 candidate (243 GPU0)

| Needed by | Evidence | Written by | Exists only at | Compared by | Status |
|---|---|---|---|---|---|
| This release: which supervisor armed, under which release | `runtime/STARTED` with `release_sha256`; console line `NDP_NOISE_ARMED` | candidate lines 230-231 (or r36 lines 229-230 if the backup waiter arms first) | from arming on; the file stays | executor's report; my gate | kept by the run |
| This release: bytes on 243 are the released bytes | digests of the candidate, the release JSON and the config read on 243 after the copy | executor's read-back at S1 | permanent | executor at S1; me at the gate | captured at launch by the executor's SSH record |
| This release: the candidate differs from r36 only in the handoff loop | `DIFF_CHECK_02.txt` (my script `tools\diff_candidate.py`), and the executor's `DIFF_CL1017_36_TO_CL1068.patch` | run on the PC | permanent | me, before the release | kept (this folder) |
| Owner's condition "enough free memory": what the card looked like at each admission | console lines `NDP_NOISE_ADMIT` with `free_mib`, `peak_basis_mib`, `margin_mib`, `pending_reserve_mib` | candidate lines 331-332 | console only | executor's report; my gate | kept, provided the console is saved to a file (step 2 of the release) |
| Whether sharing the card slows the 08 ledger | console lines `NDP08_ONE_HOUR` (rate, cap, paused) | candidate line 283 | console only | executor's report after the first full hour | kept by the run |
| First measured noise peak | `NDP_NOISE_SEGMENT_PASS` with `peak_mib` | candidate lines 181-182 | console; also each segment's done file | executor's report | kept by the run |
| GPU0 process table at the start (who else is on the card) | executor's read-only table at step 0 and at the five-minute read | `nvidia-smi` and `ps`, executor's script | only at that moment | me at the gate | captured at launch by the executor's SSH record |
| How the backup waiter ended | its console file | r36 traceback | console file | nobody depends on it | to be read by the executor when it has ended |
| Cause of a failed segment, if one fails | the segment's own log `runtime/<segment>.log`, console line `NDP_NOISE_STOP` | candidate lines 162, 255 | permanent | executor's report | kept by the run |

No row is "not obtainable".
