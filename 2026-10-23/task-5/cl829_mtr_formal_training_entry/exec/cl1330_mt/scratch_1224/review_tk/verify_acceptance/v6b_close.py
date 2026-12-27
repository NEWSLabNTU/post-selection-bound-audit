"""Finding 1, beside: what the resume logic of seed41 makes of an F_gain that cannot be read. The function last_state() on a copy of the folders of plain_06, without HANDED. Usage: v6_close.py <new folder>"""
import json, shutil, sys
from pathlib import Path
from types import SimpleNamespace as NS
BASE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
RUN = BASE / 'scratch_1224/w/run41/v2/plain_06/root'
sys.path.insert(0, str(BASE / 'first_read_two_kept/code'))
import seed41
OUT = Path(sys.argv[1]).resolve(); OUT.mkdir()
s = 20261006
root = OUT / 'root'; root.mkdir()
shutil.copytree(RUN / 'admin', root / 'admin'); shutil.copytree(RUN / ('records_%d' % s), root / ('records_%d' % s))
for p in (root / 'admin').glob('STATE_*'):                # the folders the states name lie in the copy
    x = json.loads(p.read_bytes()); x['folders'] = [str(root / Path(f).parent.name / Path(f).name) for f in x['folders']]; p.write_bytes(seed41.wire(x))
state = json.loads((root / 'admin' / ('STATE_%d_02.json' % s)).read_bytes())
r = NS(admin=root / 'admin', spare=None, rel=NS(sha=state['release']), records=lambda seed, spare=False: root / ('records_%d' % seed), path=lambda kind, *a: root / 'admin' / ('_'.join([kind] + [str(k) for k in a]) + '.json'))
right = seed41.first_line
for name in (None, 'F_gain', 'F_pick', 'F_decision', 'F_profile'):
    seed41.first_line = lambda p: (None, None, None) if p.name == name else right(p)      # what it returns when a file cannot be read
    x, k = seed41.last_state(r, s)
    folder = root / ('records_%d' % s) / 'stage_01'
    print('%-10s' % (name or 'nothing'), 'open', x['open'], 'changed', x.get('changed', []), '| a person is asked at the closing:', any(x.get(a) for a in ('open', 'changed', 'unlogged', 'passed_over', 'differs')),
          '| unlike the same stage read well:', seed41.unlike({q.name: right(q) for q in folder.iterdir()}, seed41.sealed([folder])))
