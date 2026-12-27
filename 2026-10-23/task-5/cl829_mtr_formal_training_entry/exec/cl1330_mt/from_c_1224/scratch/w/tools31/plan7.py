from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'ACCEPTANCE_PLAN_r6.md').read_text('utf-8')
def sub(old, new, n=1):
    global t
    assert t.count(old) == n, (t.count(old), old[:80])
    t = t.replace(old, new)
a, b = t.index('Replaces r4 (kept)'), t.index('| # | Property |')
t = t[:a] + '''Replaces r6 (kept), whose run of 22:34 passed every check. Two reviewers who had not written the programs then found no wrong number, but
two places where the programs or their acceptance did not do what the plan said (their scripts: `records/evidence_r6/`):
1. after two failed writes of F_statistics that record could not be written again by the parent, although the text said it could; an
   analysis that failed in the stream could not be finished either;
2. the acceptance programs accepted a list with one value per window when it did not carry the name FDE, and did not compare the joint
   members with the seeds' sealed records, so a wrong pooled band passed.
Both are corrected in new files. Unchanged since r6: `mtr_sink34.py`, `projection33.py`, `profile33.py`, `projection_sign/`, `made35.py` and every
number. New: `staged_r7.py`, `endpoint36.py` (text; pooled values no longer depend on a seed that failed its gate), `check_extra36.py`,
`check_records36.py`, `NAMES36.txt` (made by `make_names36.py`). PC only, made-up data, no labels, no server.
Every input of the joint step is written by `staged_r7.py` itself, one process per seed. Driver: `drive36.py`. Outputs: `records/r7/`.
A line that starts with `!!` in `SUMMARY.txt` did not end as expected.

''' + t[b:]
t = t.replace('# Acceptance plan r6', '# Acceptance plan r7').replace('35.py`', '36.py`').replace('`made36.py`', '`made35.py`').replace('34.py`, `check_extra', '36.py`, `check_extra').replace('check_extra34', 'check_extra36').replace('check_records34', 'check_records36')
sub("| fourteen faults: in the stream, in the computation, in the call itself, in the donor digest; failed writes in the seed process and in the writer; changed records; a fault in the joint step | the run without the fault |",
    '''| seventeen faults: in the stream, in the computation, in the call itself, in the donor digest; four analyses that return no document; failed writes in the seed process and in the writer; changed records; a fault in the joint step | the run without the fault |
| 6a (new) | What a fault or two failed writes left open can be finished in the same process, without opening the truth again: afterwards every member has the bytes of the good run | `run_refuse36.py` 1 and 2: each of the seventeen faults; four records, and all seven, refused twice | a second pass that stops early or is out of order: refused, nothing changed | the good run |''')
sub('| No record holds an FDE of a window or of an input | `check_records36.py` on every seed | `run_records36.py`: a column, a row field or an array put back in each of the nine records; fault `FDE_column` | - |',
    '''| No record and no member holds an FDE of a window or of an input as a number written down. (It can still be worked out: from the registered ADE per action, and for single windows from the replicate means. That is for the coordinator, see the delivery.) | `check_records36.py`, `check_extra36.py` on every seed and member | `run_records36.py`: a column, a row field, an array, or a list or one number per window under the name FDE, a neutral name or a known name, in each of the nine records; `run_refuse36.py` 3: the same in the four joint members; fault `FDE_column` | - |
| 10e (new) | A joint member shows what the sealed records of the three seeds give, intervals and bands included | `check_extra36.py` on three and on two passing seeds | bands moved, of another field, of one seed, of two of three; joint interval moved; records of another seed or none | the registered programs on the sealed records |
| 10f (new) | A record belongs to its seed, to these F and C bytes and this index, and is complete | `check_records36.py` | each record taken from another seed; blank tables, cells, replicates; not-a-number arrays | the F and C files |''')
sub('`run_refuse36.py` 3 and 4b: about fifty single changes', '`run_refuse36.py` 3 and 4b: about ninety single changes')
(F / 'ACCEPTANCE_PLAN_r7.md').write_text(t, 'utf-8', newline='\n')
print(t)
