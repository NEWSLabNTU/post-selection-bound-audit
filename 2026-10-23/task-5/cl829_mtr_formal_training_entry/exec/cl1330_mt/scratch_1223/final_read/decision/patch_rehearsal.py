"""The rehearsal of the entry in my own copy: the made-up windows are taken from their own folder, the new record is due, one scenario more."""
from pathlib import Path

Q = Path(__file__).resolve().parent / 'rehearsal'
FIELDS = "'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'"
EDITS = {
    'makeup41.py': [("str(Q.parent / 'first_read_fields')", FIELDS)],
    'run41.py': [("str(Q.parent / 'first_read_fields')", FIELDS),
                 ("'F_endpoint', 'C', 'C_product', 'C_profile']\n", "'F_endpoint', 'F_decision', 'C', 'C_product', 'C_profile']\n"),
                 ("due = ALL if g == 'p' and x['acceptance'] != 3 else ALL[:7]\n",
                  "due = ALL if g == 'p' and x['acceptance'] != 3 else ALL[:8]\n"
                  "        due = [k for k in due if k != 'F_decision' or 'write:F_decision:2' not in faults.get('seed_' + s, [])]\n"),
                 ("    'archive': (", "    # the new record of 06 cannot be written at all, that of 07 at the second try; nobody is asked\n"
                  "    'decision': ('ppp', {'seed_20261006': ['write:F_decision:2'], 'seed_20261007': ['write:F_decision:1']}, {}, 0, [0, 0, 0], [0, 0, 0], [1, 1, 1], (0, 2)),\n"
                  "    # 06 dies with all records sealed but the new one: the same line closes it from what is there\n"
                  "    'decision_die': ('ppp', {'seed_20261006': ['write:F_decision:2', 'die']}, {}, 9, [0, 0, 0], [0, 0, 0], [1, 1, 1], (0, 2)),\n    'archive': ("),
                 ("TWICE = ('review', 'expires')", "TWICE = ('review', 'expires', 'decision_die')"),
                 ("(rc, name == 'review', False))", "(rc, name in ('review', 'decision_die'), False))"),
                 ("x.startswith('from the sealed'), name == 'review')", "x.startswith('from the sealed'), name in ('review', 'decision_die'))")],
}
for name, edits in EDITS.items():
    p = Q / name
    t = p.read_text('utf-8')
    for old, new in edits:
        assert t.count(old) == 1, (name, t.count(old), old)
        t = t.replace(old, new)
    p.write_text(t, 'utf-8', newline='\n')
