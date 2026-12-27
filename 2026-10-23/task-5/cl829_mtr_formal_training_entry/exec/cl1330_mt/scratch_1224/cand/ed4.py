import sys
from pathlib import Path
p = Path(sys.argv[1]) / 'test_read_mtr.py'; t = p.read_text('utf-8')
a = "try:\n    open(next("
assert t.count(a) == 1
t = t.replace(a, "next(read_mtr.windows(dict(doc, labels=dict(closed=[str(place)])), seed))      # the true ledgers, with the label place closed\n" + a)
p.write_text(t, 'utf-8', newline='\n')
print('ok')
