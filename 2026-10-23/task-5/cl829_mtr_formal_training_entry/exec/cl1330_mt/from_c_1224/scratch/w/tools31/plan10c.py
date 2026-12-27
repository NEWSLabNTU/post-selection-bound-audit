"""Corrections of plan r10 (own draft, digest not recorded yet) after the two reviewers of version 40."""
from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/ACCEPTANCE_PLAN_r10.md')
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
sub("version 39 (`records/evidence_r9/`); what they\nfound is in the rows marked \"review\". They found no wrong number in a table.",
    "version 39 (`records/evidence_r9/`)\nand the draft of version 40 (`records/evidence_r10/`); what they found is in the rows marked \"review\". They found no wrong number in a table.")
sub("| the flag of one window turned, for each arm; with the counts following it; the flags of S, N6, M1 moved by one window; flags of another seed |",
    "| the flag of one window turned, for each arm. With the counts following it: an act told as an abstention, for each arm; an abstention told as an act, for S, and for N6 or M1 alone. "
    "For the other arms, and for N6 and M1 together, that last case cannot be refused, since an act may change nothing: accepted, and the number of such windows is told in a HELD line. "
    "The flags of S, N6, M1 moved by one window; flags of another seed; a flag missing |")
sub("| any one act told as an abstention breaks the sum |",
    "| any one act told as an abstention breaks the sum, and so do flags moved by one window; with one flag missing the four kinds add up to one window less |")
sub("against their counts and their replicates. By its header only:", "against their counts and their replicates; switch and stay add up to the primary version; no more hits than losses or actions; "
    "the gate against its own row of the table. By its header only:")
sub("| table values moved by 1e-6 mm; counts larger by one;", "| table values moved by 1e-6 mm; the gate's limit, point or windows moved in all three records, on passing and refused seeds; the switch version replaced by a copy of another; five hits more than losses; counts larger by one;")
sub("| 13 (review) | Correct but rare files are not refused; a missing record does not make others look wrong | ",
    "| 13 (review) | Correct but rare files are not refused; a missing record does not make others look wrong | a joint folder whose projection names more than five small cells (`run_refuse40.py` 3c, twenty and more); ")
p.write_text(t, 'utf-8', newline='\n')
