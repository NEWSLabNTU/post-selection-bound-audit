"""ACCEPTANCE_PLAN_r8.md from r7: header, names, and the rows the second review changed."""
from pathlib import Path
import re
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'ACCEPTANCE_PLAN_r7.md').read_text('utf-8')
table = t[t.index('| # |'):]
for name in ('run_ndpnet', 'run_refuse', 'run_reference', 'run_joint', 'run_missing', 'run_endpoint', 'run_records', 'run_scale', 'check_code', 'check_extra', 'check_records'):
    table = table.replace(name + '36', name + '38')
assert '36.py' not in table
def row(number, new):
    global table
    lines = table.split('\n')
    at = [i for i, l in enumerate(lines) if l.startswith('| %s |' % number) or l.startswith('| %s (' % number)]
    assert len(at) == 1, (number, at)
    lines[at[0]] = new
    table = '\n'.join(lines)
row('6a', "| 6a (changed) | What a fault or failed writes left open can be finished in the same process, without opening the truth again. The document that was sealed decides, not the one in memory: finish() that computes the right result but cannot write it leaves the analysis open and keeps its input. Afterwards every member has the bytes of the good run | `run_refuse38.py` 1, 2 and 3d: each of the seventeen faults; four records, and all seven, refused twice; four analyses whose finish() cannot write either. `run_finish38.py`: eight kinds of seed, 64 random sequences; after each call the files, not the program, say what is open | a second pass that stops early, is out of order, is F of another seed, is C instead of F or F instead of C, or other draws: refused, nothing changed | the good run |")
row('10d', "| 10d (supplement 04) | No record and no member holds an FDE of a window or of an input as a number written down. (It can still be worked out: from the registered ADE per action, and for single windows from the replicate means. That is for the coordinator, see the delivery.) | `check_records38.py`: every entry of a record stands at a place, and is of a kind and length, that `SHAPES38.txt` knows; markers are registered ones. `check_extra38.py`: the members are what the records give | `run_records38.py`: a column, a row field, an array, a list or one number per window under the name FDE, a neutral name, a known name, in `failure`, in a text or as markers, in each of the nine records; `run_refuse38.py` 3: the same in the four joint members; fault `FDE_column` | - |")
row('10e', "| 10e (changed) | Every byte of the seven joint members, and the exit record apart from its clock, is what the sealed records of the three seeds give | `check_extra38.py` repeats the joint step in memory: three, two and one passing seed, after finish(), without C | bands moved, of another field, of one seed, of two of three; joint interval; C against F of two seeds exchanged; item 12a, threshold, seeds, window list, reasons in the text; one digit in each table; records of another seed or none | the registered programs on the sealed records |")
row('10f', "| 10f (changed) | A record belongs to its seed, to these F and C bytes and this index, and is complete; this is shown by its values, not only by the digests in its header. F and C are judged apart: with C absent F has its own verdict, and every damaged F record is named | `check_records38.py` on every seed, small cells and few neighbours included, on a seed without C and on one whose C stream broke | each record of another seed; replicates exchanged, of another seed or one value per window; W1 to W4 moved, exchanged, shifted by a window; totals exchanged; choices of C exchanged; item 12a cut; gate turned; blank tables, cells, replicates; four damaged F records beside a missing C | the F and C journals; the registered interval function |")
row('13', "| 13 (not listed) | The acceptance program refuses incomplete or swapped files and accepts correct ones. Loss prevented: an incomplete first read taken as complete, or a good one refused while the process is the only place left | the unchanged pair; `run_refuse38.py` 3c: seeds with small cells almost everywhere, few neighbours, one passing seed, no C; `many_*`: 170 windows, where the registered table writes `至少150窗口` | `run_refuse38.py` 3 and 4b, `run_records38.py`: about two hundred single changes | `KEYS33.txt`, from NDPNet's program |")
head = '''# Acceptance plan r8: supplement 02, reply 03 and supplement 04 (MTR WOMD)

Governing: `SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md` (adc438b6) section 3; `REPLY03_MTR_WOMD_FIRST_READ_20261222.md` (86210f04) sections 2 to 4;
`SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md` (20ccf52c) section 3, which withdraws the per-window FDE number of reply 03.
Replaces r7 (kept), whose run of 22:59 passed every check but one: `s06_FDE_column` ended early through a name used twice in the test
itself. Two reviewers who had not written the programs then found no wrong number, but (their scripts: `records/evidence_r7/`):
1. finish() that computed a failed analysis and then could not write it was reported as finished, and its input was dropped;
2. finish() did not check that the second pass was the same F and C, or the draws the same;
3. the acceptance programs tied a record to its seed by the digests in its header only, skipped the checks of F when C was absent, left
   room for a number per window under known names, and refused correct files with small cells or with a third write.
All are corrected in new files. Unchanged since r7: `mtr_sink34.py`, `projection33.py`, `profile33.py`, `endpoint36.py`, `projection_sign/`, `made35.py`
and every number. New: `staged_r8.py`, `check_extra38.py`, `check_records38.py`, `SHAPES38.txt` (made by `make_shapes38.py`), `made38.py`
(kinds of windows that `made35.py` never had, and 170 windows instead of 25: `many_*`). PC only, made-up data, no labels, no server.
Every input of the joint step is written by `staged_r8.py` itself, one process per seed. Driver: `drive38.py`. Outputs: `records/r8/`.
A line that starts with `!!` in `SUMMARY.txt` did not end as expected. The tests were tried in a scratch folder before this plan was fixed, to
remove faults of the tests themselves (a variable name used twice; `SHAPES38.txt` did not know a word that needs 150 windows); the programs under test and the expected values are those listed here.

'''
(F / 'ACCEPTANCE_PLAN_r8.md').write_text(head + table, 'utf-8', newline='\n')
print(len(head + table), re.findall(r'\w+3[67]\.\w+', head + table))
