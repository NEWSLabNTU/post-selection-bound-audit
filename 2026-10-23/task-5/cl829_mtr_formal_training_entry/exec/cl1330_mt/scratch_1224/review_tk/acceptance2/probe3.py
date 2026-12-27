"""The two questions test_watch41.py asks about the new lines, put to a look41 that knows only the two 'absent' forms of F_gain and F_pick and no word 'supplement'."""
import shutil
import sys
from pathlib import Path

MT = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
sys.path.insert(0, str(MT / 'first_read_two_kept/watch'))
import look41

OUT = Path(sys.argv[1])
OUT.mkdir()
RUNS = MT / 'scratch_1224/tk/next_runs2'
JOINT = ('START_joint', 'EXIT_joint', 'JOINT')


def cut(case, name, drop=()):
    for k in ('admin', 'orders'):
        shutil.copytree(RUNS / case / 'root' / k, OUT / name / k, ignore=lambda d, names: [n for n in names if n.startswith(tuple(drop))] if drop else [])
    return OUT / name


look41.processes = lambda: set()
a, b = cut('beside_01', 'beside_it', JOINT), cut('plain_01', 'nothing_beside')
for label, forms, said in (('as it is', look41.BESIDE, look41.SAID), ('cut down', ('HELD F_gain: absent', 'HELD F_pick: absent'), tuple(x for x in look41.SAID if x != 'supplement'))):
    look41.BESIDE, look41.SAID = forms, said
    lines, codes, _ = look41.look(a)
    text = '\n'.join(lines)
    told = [w.split('   <-')[0] for w in text.splitlines() if 'TELL THE OWNER' in w]
    first = (codes, told, text.count('the next seed may start')) == ([], ['seed 20261007: F_gain: absent, it was not kept', 'seed 20261008: F_gain: absent, it was not kept', 'seed 20261008: F_pick: absent, it was not kept'], 3)
    second = 'TELL THE OWNER' not in '\n'.join(look41.look(b, True)[0])
    print(label, '| first question passes', first, '| second question passes', second)
