# Scope breach report (discipline v4 section D): opened another session's ssh_log call

Recorded 2026-12-06T17:21:35+08:00 (clock read in the preceding tool call). Work stopped at this point.

## What happened

- My call: `ssh_log.py 10.4.42.241 --script .../womd/tools/probe_04_identity_match.sh --timeout 300`, issued 17:21:01. It received number **#6130** and failed to connect (`ssh: connect to host 10.4.42.241 port 22: Connection timed out`, rc 255; meta.json request_sha256 ff92e750..., empty stdout). The probe did not run on 241.
- In the same PowerShell command I displayed `stdout.txt` and the last 15 lines of `stderr.txt` from the folder matching `cl131_post_seed2_tools\phase_b\ssh_log\6125_*`. I had assumed my call would be #6125. Parallel sessions share the numbering, so **#6125 belongs to another session's call**, not to this task.
- Scope rule: the ssh wrapper's log folder may be listed by name for numbering, and only this task's own calls may be opened. Opening #6125 was outside the named scope.

## What appeared in the output (as displayed; nothing further opened or decoded)

- #6125 stdout: a full `nvidia-smi` table timed `Sun Dec 6 17:05:40 2026` (GPU0 8456 MiB used, 99 %, process 1764256 of another user; GPU1 31243 MiB used, processes 1693936 (CL829 seed 06) and 1694492 (another user)), and `free -g` totals.
- #6125 stderr tail: one line `/home/thsxw/cl131/cl984_run/remote_25ebaf0d....py: OK`, one `ATTEMPT` JSON line naming `launched CL984_s20261007_a1`, and one `RECEIPT` line holding a base64 string. I did not decode the base64 and did not open any other file of that call or folder.
- No truth, evaluation-label, sealed or protected content was visible as plain text. The base64 receipt's content is unknown to me.

## Cause and correction

Cause: I wrote the log-folder number into the display command before the wrapper had returned its number. Correction (no rule added): read the `[ssh_log] #N` line that the wrapper prints first, then open only folder `N_*`, in a separate step. My earlier calls #6121-#6124 were checked against their own request digests: #6121 (read_current.sh e6e5bb84), #6122 (probe 01), #6123 (probe 02, also typed ahead but it was mine), #6124 (probe 03).

## State

- No server state was changed by this task. The failed call #6130 sent nothing.
- Waiting for the user's decision before continuing.
