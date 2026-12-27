from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/ACCEPTANCE_PLAN_r9.md')
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
sub("Two reviewers who had not written version 8 read it in the night; what they found is in the rows marked \"review\".",
    "Two reviewers who had not written version 8 read it in the night; what they found is in the rows marked \"review\" (their scripts:\n`records/evidence_r8/`). They found no wrong number and one acceptance fault, row 10e.")
sub("| 5, 6, 6a, 8, 10, 10e | As in plan r8,", '''| 6a (review) | A second pass is the ledger that was read: a digest per window over the three losses of every input, in memory, decides. Before, only S0 was compared | `run_seed39.py`, `run_refuse39.py` 1: each stream fault finished with the right F and C; `run_finish39.py`: eight kinds of seed, 64 random sequences | one window short; out of order; another seed; C for F and F for C; one deletion of one window half a metre away; C whose S0 is that of F; other draws: refused, nothing changed | the first pass |
| 10e (review) | What is due is there, whatever the repeated joint step gives: exit status, main table and supplement once a seed passed, the four members beside them, and C status and C against F for every passing seed whose C journal is sealed. Before, a fault that came back in the repeated step was missing from both and the folder was called complete | `check_extra39.py`: three, two, one, no passing seed; without C, or with a broken C stream: exit 3, complete for F, the seed named | `run_refuse39.py` 2b: main table, supplement, statistics, C status and C against F fail in both; C of one seed not restored; the parent forgets to name C to the writer | registered `mtr_parent29.py`, `mtr_sink39.py` |
| 5, 6, 8, 10 | As in plan r8,''')
sub("`check_code39.py`, `run_missing39.py`, `run_finish39.py` (two kinds, 16 sequences) |", "`check_code39.py`, `run_missing39.py` |")
p.write_text(t, 'utf-8', newline='\n')
print(t[-2600:])
