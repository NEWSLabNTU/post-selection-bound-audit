"""One more pair in edit_two_kept_r2.py, look41.py and what goes with them. Usage: ed_pick.py <edit_two_kept_r2.py> <make_tests50.py> <mutants.py>"""
import sys
from pathlib import Path


def put(p, pairs):
    p = Path(p)
    t = p.read_bytes().decode('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (p.name, t.count(a), a[:90])
        t = t.replace(a, b)
    p.write_bytes(t.encode('utf-8'))


a = '        ("""            own = []\n            if latest(self.folders, arm) is None:\n'
put(sys.argv[1], [(a, '''        ("    if q is not None and q[0]['document']['status'] == 'complete' and q[0]['document']['donor_sequence']['draws'] != d.sum():\\n",
         "    if q is None or q[0]['document']['status'] != 'complete':\\n        held.append(who + 'its number of draws is compared with nothing, F_projection is not there')\\n"
         "    elif q[0]['document']['donor_sequence']['draws'] != d.sum():\\n"),
''' + a)])
a = '''     "    s = K.Seed([there['F'].parent,'''
put(sys.argv[2], [(a, '''     "    code, f, held = judge(folder('F_projection'))\\n    check('%d without F_projection: refused for that, and of F_pick only that its draws are compared with nothing' % seed, (code, f, held),\\n"
     "          (1, ['F_projection: absent'], ['F_pick: its number of draws is compared with nothing, F_projection is not there']))\\n"
''' + a)])
put(sys.argv[3], [('''"    if q is not None and q[0]['document']['status'] == 'complete' and", "    if False and"''', '''"    elif q[0]['document']['donor_sequence']['draws'] != d.sum():", "    elif False:"''')])
