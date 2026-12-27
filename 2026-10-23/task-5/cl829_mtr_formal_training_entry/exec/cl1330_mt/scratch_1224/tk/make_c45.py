import sys
from pathlib import Path
R = Path(sys.argv[1]); t = (R / 'make_candidate44.py').read_bytes().decode('utf-8')
for a, b in [
  ("for the programs that keep the choice of S_donor (owner, 2026-12-24 22:42). Out of the accepted\n", "for the programs that keep the choice of S_donor (owner, 2026-12-24 22:42), the gains\nof every replacement and the winners of item 12a, and that keep a fault of the supplement from the main table (mainline and owner, 2026-12-25). Out of the accepted\n"),
  ("the new list differs from the old one in exactly the files named in CHANGED;", "the new list differs from the old one in exactly the files named in CHANGED and has the one of ADDED more;"),
  ("Supersedes make_candidate43.py (kept).", "Supersedes make_candidate44.py (kept)."),
  ("make_candidate44.py <old candidate>", "make_candidate45.py <old candidate>"),
  ("CHANGED = ['SHAPES42.txt', 'check_records42.py', 'staged_r11.py']\n", "CHANGED, ADDED = ['SHAPES42.txt', 'check_records42.py', 'seed41.py', 'staged_r11.py', 'store41.py'], ['kept43.py']\n"),
  ("need(differ == CHANGED and set(code) == set(old['code']), 'another_program_changed')\n", "need(differ == sorted(CHANGED + ADDED) and sorted(set(code) - set(old['code'])) == ADDED and set(old['code']) <= set(code), 'another_program_changed')\n"),
  ("need(set(a) == set(b) and changed == sorted(['code/' + k for k in CHANGED] + ", "need(set(b) - set(a) == {'code/' + k for k in ADDED} and set(a) <= set(b) and changed == sorted(['code/' + k for k in CHANGED + ADDED] + "),
  ("    print('field', k, '|', a[k], '->', b[k])\n", "    print('field', k, '|', a.get(k, 'not there'), '->', b[k])\n")]:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(R / 'make_candidate45.py').write_bytes(t.encode('utf-8'))
