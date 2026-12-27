"""Edit 32, rehearsal/run41.py only, supersedes the expected value of edit 31: the state of each line is compared too, and the two cases with a third line are named. C_moved, third seed: the program is made
to forget the truth, the source is asked once more and refuses. review, second seed: the annotations break off the first time and are read the second time. First runs with the plain expectation:
records/final31/run41_C_moved_before_e31.txt, run41_review_before_e32.txt. Usage: e32_expected_marks.py <folder with rehearsal/>"""
import sys
from pathlib import Path
p = Path(sys.argv[1]) / 'rehearsal/run41.py'
t = p.read_text('utf-8')
a = t.index("    check('behind each access record: how often a label file was asked for again'")
b = t.index("    check('acceptance of the records', [x['acceptance'] for x in handed], accepted)")
assert 0 < b - a < 700
t = t[:a] + """    read, not_read = ('label files read', 0), ('label files not read to the end', 0)
    behind = [[(x['state'], x['read_again']) for x in map(json.loads, (root / 'admin' / ('ACCESS_%s.jsonl' % s)).read_bytes().splitlines()[1:])] for s in SEEDS]
    check('behind each access record: how often a label file was asked for again', behind,          # the source made to be asked once more, and refusing; the annotations read at the second try
          [[read], [not_read, read] if name == 'review' else [read], [read, not_read] if name == 'C_moved' else [read]])
""" + t[b:]
p.write_text(t, 'utf-8', newline='\n')
