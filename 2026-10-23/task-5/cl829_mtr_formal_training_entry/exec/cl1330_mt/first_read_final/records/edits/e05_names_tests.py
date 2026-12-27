"""Edit 5: the names of the second version in seed41.py and in the tests, and the scenarios of the new record. After e03 and e04 (the reader's
edits of seed41.py, hooks41.py and run41.py; e01, my first way for the same, is given up: it took a record written under a second name for a changed one)."""
import re
import subprocess
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
NAMES = (('staged_r10', 'staged_r11'), ('check_records40', 'check_records42'), ('check_extra40', 'check_extra42'), ('SHAPES40', 'SHAPES42'))


def named(p):
    t = u = p.read_text('utf-8')
    for a, b in NAMES:
        u = u.replace(a, b)
    if u != t:
        p.write_text(u, 'utf-8', newline='\n')
        print('names in', p.name)


def change(name, *pairs):
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:70])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')


subprocess.run([sys.executable, '-B', '-X', 'utf8', str(Path(__file__).with_name('e04_edit_tests_reader.py')), str(R / 'rehearsal')], check=True)
named(R / 'code/seed41.py')
for p in [*(R / 'rehearsal').glob('*.py'), *(R / 'records').glob('*.py')]:
    named(p)
change('rehearsal/run41.py',
 ("ALL = ['F', 'F_product', 'F_statistics', 'F_acted', 'F_projection',", "ALL = ['F', 'F_product', 'F_statistics', 'F_acted', 'F_decision', 'F_projection',"),
 ("else ALL[:7]\n", "else ALL[:8]\n        due = [k for k in due if k != 'F_decision' or not NEVER & set(faults.get('seed_' + s, []))]\n"),
 ("('F_differs', 'F_differs', ALL[:7])", "('F_differs', 'F_differs', sorted(ALL[:8], key=ARMS.index))"),
 ("from store41 import wire\n", "from store41 import ARMS, wire\n"),
 ("TWICE = ('review', 'expires')", "NEVER = {'write:F_decision:99'}\nTWICE = ('review', 'expires')"),
 ("{'seed_20261006': ['write:F_product:2', 'paths_stream'],", "{'seed_20261006': ['write:F_product:2', 'paths_stream', 'write:F_decision:2'],"),
 ("'seed_20261008': ['bias_stream', 'ends_stream', 'write:F_statistics:2']}", "'seed_20261008': ['bias_stream', 'ends_stream', 'write:F_statistics:2', 'write:F_decision:99']}"),
 ("    j = [J(p) for p in sorted((root / 'admin').glob('JOINT_step_*.json'))]\n    # mtr", """    if name == 'by_itself':                             # the record nobody waits for: made up for by finish() in 06, never there in 08
        said = [J(sorted((root / 'admin').glob('CHECK_%s_*' % s))[-1])['out'] for s in SEEDS]
        check('F_decision: which seeds have it, and what the acceptance says of the one that has not', ([any(k.startswith('F_decision') for k in x['handed']['receipts']) for x in handed],
              ['F_decision: absent' in x for x in said], 'F_decision' in handed[2]['handed']['unrecorded'], handed[2]['open']), ([True, True, False], [False, False, True], True, []))
    j = [J(p) for p in sorted((root / 'admin').glob('JOINT_step_*.json'))]
    # mtr"""))
print('done')
