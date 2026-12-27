"""The stand-in leaves some windows without annotation where the release's rule gives them none. Usage: edit15.py <folder with code/>"""
import os, sys
from pathlib import Path
p = Path(sys.argv[1]) / 'code/prelabel41.py'
t = p.read_text('utf-8')
for a, b in ((
    "def stand_in(m, raw):\n    \"\"\"(y, selected) of one window, from the forecasts and the names of the objects alone.\"\"\"\n",
    "def stand_in(m, raw, absent):\n    \"\"\"(y, selected) of one window, from the forecasts and the names of the objects alone; absent: some windows have no annotation.\"\"\"\n"),
    ("    return a + .7 * (b - a), frozenset(", "    return a + .7 * (b - a), None if absent and sha(m.sid.encode())[0] in '01' else frozenset("),
    ("made.append(stand_in(m, raw))", "made.append(stand_in(m, raw, doc['science']['annotation_absent'] == 'no_label_rows'))")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
q = p.with_suffix('.new')
q.write_text(t, 'utf-8', newline='\n')
os.replace(q, p)
print('ok')
