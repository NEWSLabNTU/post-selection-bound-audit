# CL574 query rehearsal: why the query r2 and harness r3 (written before they exist or run)

First output of r2's run: `records\rehearsal_02_wsl_output.txt`, `records\rehearsal_02_judge_output.txt` (18 of 18 FAIL), the saved
`records\rehearsal_02\<case>.stdout.txt`, `.stderr.txt`, `.obs.txt`. These saved outputs are the diagnostic; nothing was re-run.

Two causes, both read from those files:

1. **A defect in the query itself (it would recur on 241).** Every case's stderr:
   `File "<stdin>", line 33 ... TypeError: out() got multiple values for argument 'kind'`. The environment reader defines
   `def out(kind, **kw)` and calls `out('C_VAR', ..., kind='plain', ...)`. It printed the job's `C_ENV` line and stopped, rc 1; no
   `C_VAR` line, and no `C_ENV` line for entry, worker or shell. The judge then refused to parse (`label job: 0 C_VAR lines for count 14`,
   exit 40). This is what the rehearsal is for: sent as built, part C would have been lost.
   Fix (builder r2, query r2): the parameter is renamed `tag`. Nothing else in the reader changes.
   While rebuilding, one more change to a record line: `show_argv` printed the argv joined by tabs; an argv element with a newline (the
   stand-in's `-c` code, `pass.stdout.txt` lines 28-30) broke the line. r2 writes a newline inside an argv element as the two characters
   `\n`. The judge reads no argv line except to count `A2_PGREP_HIT|` lines, so no judged item changes.

2. **A false alarm of my harness.** `judge_cases_cl574.py` reported `/dev/shm:rw` and `/run:rw`. The world listed every line of
   `/proc/self/mounts` for those paths, sorted: `/dev/shm:ro`, `/dev/shm:rw`, `/run:ro`, `/run:rw`. The `rw` entries are WSL's own mounts,
   hidden under the case's tmpfs (mounted later on the same path); the case's tmpfs are `ro`. Sorting lost which one is on top.
   Fix (world r3, case judge r2): the world also records the mount lines in `/proc/self/mounts` order; the case judge takes, for each of
   the same eight paths, the last line for that path (the visible mount) and requires `ro`. The same eight paths are checked; nothing is dropped.

Added to the case judge r2 (a check more, none fewer): the line after `A4_JOB_ARGV|` must begin `A4_ENTRY|`, so that r2's newline
escape is shown to work on the stand-in argv that broke the line in rehearsal_02.

Unchanged: the judge `judge_query_cl574.py` (8c8f650c...), every case and every expected failing item (`cases_cl574.json`, 2c5fb708...),
all other requirements of the case judge. rehearsal_01, rehearsal_02 and their files stay. One run: `rehearsal_03`. Any mismatch on it:
I stop and report.
