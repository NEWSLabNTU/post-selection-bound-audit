"""Draft B58: direct evidence for the sentence on case fc."""
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'drafts/B58_draft.md'
t = f.read_bytes().decode()
for old, new in [
    ("The let-go step of case fc was sent four minutes late, because the older waiter of segment 1 writes no `segment_start` event; by then the start step had completed, and the step refused for that reason [C58].",
     "My driver waited for an event `segment_start`; the older waiter of segment 1 logs its launch and then runs the segment, with no such event in between [C60]. So the let-go step of case fc was sent four minutes late; by then the start step had completed, and the step refused for that reason [C61]."),
    ("N01 | nocode", "C60 | line | @P\\code\\p7\\waiter.py | 150 | contains \"event('launch'\"\nC61 | line | @REC\\READ_C58_04_241.txt | 123 | contains \"the start step ended with status completed, not stopped; nothing was moved\"\nN01 | nocode"),
]:
    assert t.count(old) == 1, old[:60]
    t = t.replace(old, new)
f.write_bytes(t.encode())
