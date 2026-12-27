"""Edit 23, a test only: since edit 19 a record a person let through is not tried again at 'check' (review, stops 4), so the way to a record sealed in finish_03 just
before the process dies is now the answer 'finish'. What the case protects is the same: the last state names the folder of the record made last."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'state18.py'
t = p.read_text('utf-8')
for a, b in (("""an analysis of 06 fails until <flag> exists: accept, then check; it is then sealed in finish_03 and the process dies in the
               acceptance.""", """an analysis of 06 fails until <flag> exists: finish; it is then sealed in finish_03 and the process dies in the
               acceptance."""),
 ("['accept', 'FLAG+check']", "['FLAG+finish']"),
 ("    check('asked twice', [y[1:] for y in seen], [('records_open', ['finish', 'accept', 'end']), ('acceptance_refused', ['check', 'accept', 'end'])])\n",
  "    check('asked once', [y[1:] for y in seen], [('records_open', ['finish', 'accept', 'end'])])\n")):
    assert t.count(a) == 1, a[:50]
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
