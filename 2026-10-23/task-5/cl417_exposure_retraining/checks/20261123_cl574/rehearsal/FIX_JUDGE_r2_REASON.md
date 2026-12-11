# CL574: why judge r2 (written before `judge_query_cl574_r2.py` exists or runs)

The judge `judge_query_cl574.py` (`8c8f650c…`) has never judged a 241 output. In rehearsal_02 it printed items J00-J12 and then stopped
with exit 40 on the reader crash; its saved outputs are the first output and the diagnostic: `records\rehearsal_02\pass.judge.txt` line 15:
`ITEM J10 FAIL … embedded copies ['3454b2a1…']` — one copy found, where the query embeds two.

Found by the independent review `wf_370f7236-34b` (summary `records\query_review_01\summary.txt`, S1 = S7 = S11), confirmed by that line:
J10's regex `<<'(CPU_PROBE_SHA_EOF|CPU_PROBE_EOF)'\n(.*?)(?<=\n)\1\n` needs a newline right after the opener's quote; query line 111 reads
`sha256sum - <<'CPU_PROBE_SHA_EOF' | cut -c1-64 | sed …`. J10 could never pass. (I missed that line when I read rehearsal_02, because the
judge's later stop was the visible fault.)

Changes, in the new file only (the r1 judge stays):
1. J10: the opener may carry the rest of its line: `<<'(…)'[^\n]*\n`. Same expectation: the SHA on 241 is cpu_probe.py's, and both
   embedded copies hash to it.
2. Stricter (review S2): J05 also requires the query's own `V3_SHA_EOF` lines to equal install:19-21, and J09 its `RB_SHA_EOF` lines to
   equal the 15 rebuild lines of start:136-151 (so a query whose embedded hash differs cannot pass on "OK"); J13 also requires the job's
   environment to be PID 3011940's and the shell's to be the `shell_pid` of `Q_BEGIN`.
3. Every parse and consistency check runs before the first ITEM line (review S8), so exit 40 never follows printed items.
4. Output with invalid bytes cannot crash the printing (`backslashreplace`); the recorded stdout SHA is the file's own (review S10).

Expectations: none removed, none loosened; 2 adds conditions. The case judge `rehearsal\judge_cases_cl574_r2.py` (never run, hashed or
cited) is changed in place to call judge r2; nothing else in it changes. The 18 cases and their expected failing items stay as frozen.
The query stays r2 (`4898b71e…`).

Review points not acted on, and why: S3/S4 (here-documents could make temp files on bash older than 5.1): 241's `/usr/bin/bash` is
5.1.16(1)-release (`checks\20261123_cl534\records\query_241_01\query.stdout.txt:5`), the version the rehearsal ran with read-only /tmp.
S6/S12 (a poll4 probe at the same moment would count the query's own `pgrep -f watch_241` as a watcher): I keep the installer's own pattern
for fidelity to install:16 and send between two poll4 probes; a coincidence would show as a poll4 event, explained in the report.
S5 (`timeout 300` has no `-k`): the command is the ruling's; line 4's comment overstates. S9, S13: recorded in the report. S14: the send's
time limit is 420 s, above the probe's 300 s.
