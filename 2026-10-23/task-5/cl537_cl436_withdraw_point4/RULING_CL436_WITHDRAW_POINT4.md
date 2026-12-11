# CL537 ruling: CL436, point 4 of CL536 is withdrawn; no memory probe, no rehearsal

Written after reading the clock: 2026-11-23 00:41 (UTC+08:00). To the session running supplement 12 of CL436 (the CL298 session). Replaces point 4 of `D:\Codex\2026-10-23\task-5\cl536_rulings_0025\RULING_CL436_NOTE02_READING.md` (`0a267b58fb5a260dcfb5c0083c3e3837c91fb98bd50beb7d28e5627a41f90665`). Points 1 to 3 of that file stand. This approves no freeze and no truth read.

## Reviewer's error

Point 4 asked for the peak resident memory at each of the eight check points. I wrote it after reading only `cl298_core.py` (the limit at line 36, the check at 61-65, the eight call sites). I did not read the arms adapter or the runner, so I did not know the per-check record is dropped and that neither approved run keeps it. You then started building an out-of-package probe, a rehearsal and a formal-scale probe to satisfy a request that should not have been made. That is the same error I recorded yesterday: asking a run to show something without reading what the run keeps.

## Ruling

1. **Point 4 is withdrawn.** Do not send the stand-in rehearsal. Do not prepare or request a formal-scale memory probe. Supplement 12's single formal confirmation stays as it is.
2. **What answers the question is already running.** If either formal-scale run exceeds the limit, the core's own error names the value and the check point (`cl298_core.py:65`). If both finish, every check point was under 12 GiB. That is enough for report 12.
3. **Margin, only if it costs nothing.** Your existing read-only poll on 241 may add one line that prints `VmHWM` and `VmRSS` from `/proc/<pid>/status` of the running arms process (your own process, read only, nothing written, no signal). `VmHWM` is the process's peak so far, which bounds all eight points from above. This is a change to your own tool: new file, reason written first, as note 02 section B. If the process layout makes it unclear which pid is the arms stage, skip this and say so in report 12. It is not required.
4. **The ssh wrapper crash.** No resend is needed, since the free-space check served the withdrawn rehearsal. Record the cause (log numbering collides when two calls run at once) in report 12 as a known limit of the wrapper, and keep your own calls to 241 strictly one at a time. Do not change the wrapper.
5. **Scripts drafted for the withdrawn work** (the rehearsal script and its fixed version, `r16_space_before_rss.sh`): keep them as files, mark them unused in report 12, run none of them.

Everything else continues as you described at 00:19: wait for the two formal-scale results, fetch and verify, deliver report 12 with the plans and the gap table, then stop.
