import sys
from pathlib import Path
p = Path(sys.argv[1]) / 'run41.py'
t = p.read_bytes().decode('utf-8')
for a, b in [
  ("[w for w in t.splitlines() if 'F_gain' in w or 'F_pick' in w]) for x, t in zip(handed, said)],", "[w for w in t.splitlines() if re.match(r'(HELD|REFUSED) (NOT TO BE USED, )?F_(gain|pick)', w)]) for x, t in zip(handed, said)],"),
  ("        check('the joint acceptance names the supplement alone', (x['acceptance'], {w.split(':')[0] for w in named[:-1]}, named[-1], 'MTR_F_MAIN_PRIVATE.tsv' in files), (1, {'ABSENT MTR_F_SUPPLEMENT_PRIVATE.tsv'}, 'REFUSED', True))\n",
   "        check('the joint acceptance names the supplement alone', (x['acceptance'], {w.split(':')[0] for w in named[1:-1]}, named[0], named[-1], 'MTR_F_MAIN_PRIVATE.tsv' in files),\n"
   "              (1, {'ABSENT MTR_F_SUPPLEMENT_PRIVATE.tsv'}, 'ABSENT exit record: supplement', 'REFUSED', True))\n"),
  ("    if name in ('lasting', 'judged', 'let_once', 'let_again'):\n        check('what the last acceptance names', ['endpoint 20261006' in j[0]['out'], j[0]['out'].count('endpoint 2026100')], [True, 1])\n",
   "    if name in ('lasting', 'judged', 'let_once', 'let_again', 'beside'):\n        check('what the last acceptance names', ['endpoint 20261006' in j[0]['out'], j[0]['out'].count('endpoint 2026100')], [name != 'beside', int(name != 'beside')])\n")]:
    assert t.count(a) == 1, (a, t.count(a))
    t = t.replace(a, b)
p.write_bytes(t.encode('utf-8'))
print('done')
