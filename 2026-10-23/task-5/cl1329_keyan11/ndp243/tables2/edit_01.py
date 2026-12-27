# -*- coding: utf-8 -*-
"""PC, research 11. Before the first run: a write guard and a separate total check in tables5.py. usage: python -I -B edit_01.py <tables2 folder>"""
import ast, sys
from pathlib import Path
p = Path(sys.argv[1]) / 'tables5.py'; s = p.read_text('utf-8')
E = [("import hashlib, json, sys, time\n", "import json, os, sys, time\n"),
     ("OWN = Path(__file__).resolve().parent.parent; PATH07", '''OWN = Path(__file__).resolve().parent.parent; WRITE = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND


def guard(event, a):  # any write outside the own folder is refused
    if event == 'open' and (a[2] or 0) & WRITE: p = a[0]
    elif event in ('os.mkdir', 'os.remove', 'os.rmdir', 'os.truncate', 'os.rename', 'os.link', 'os.symlink', 'os.chmod', 'shutil.rmtree'): p = a[0]
    elif event == 'sqlite3.connect' and 'mode=ro' not in os.fsdecode(a[0]): p = a[0]
    else: return
    if isinstance(p, int) or os.path.abspath(os.fsdecode(p)) == '/dev/null' or (os.path.abspath(os.fsdecode(p)) + '/').startswith(str(OWN) + '/'): return
    raise PermissionError(f'write outside the own folder: {os.fsdecode(p)}')


sys.addaudithook(guard)
PATH07'''),
     ("def against_earlier(out, known):", '''def total_agrees(db, rows):  # rows read by kind against the number the database itself counts
    n = db.execute('SELECT COUNT(*) FROM predictions').fetchone()[0]; return n, n == sum(rows.values())


def against_earlier(out, known):'''),
     ("n = ro(FORMAL[seed] / 'predictions.sqlite').execute('SELECT COUNT(*) FROM predictions').fetchone()[0]; out['rows_counted_by_the_database'] = n; assert n == out['rows_all'], f'the ledger has {n} rows, {out[\"rows_all\"]} were read'",
      "n, good = total_agrees(ro(FORMAL[seed] / 'predictions.sqlite'), out['rows']); out['rows_counted_by_the_database'] = n; assert good, f'the ledger has {n} rows, {out[\"rows_all\"]} were read'")]
for a, b in E: assert s.count(a) == 1, a[:50]; s = s.replace(a, b)
ast.parse(s); p.open('w', encoding='utf-8', newline='\n').write(s); print('EDITED')
