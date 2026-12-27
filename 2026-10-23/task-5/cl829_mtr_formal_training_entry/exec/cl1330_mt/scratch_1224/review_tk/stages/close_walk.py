"""Review only. On copies of a made-up run (beside_C): which stage does last_state() choose, and what does close() ask, when the process died at several moments.
Usage: close_walk.py <new empty folder> <run root> [old]"""
import importlib.util
import json
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace as NS

Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept')
sys.path.insert(0, str(Q / 'code'))
import common41 as c
import seed41 as new
from store41 import sha, wire
spec = importlib.util.spec_from_file_location('seed41_before', Q / 'records/as_run_tk1/code/seed41.py')
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
OUT, RUN = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
OUT.mkdir()
J = lambda p: json.loads(Path(p).read_bytes())


def copy(name, seed, states, change=None):
    root = OUT / name
    (root / 'admin').mkdir(parents=True)
    (root / 'orders').mkdir()
    (root / 'joint').mkdir()
    shutil.copytree(RUN / ('records_%d' % seed), root / ('records_%d' % seed))
    for f in ['PRELABEL_%d.json' % seed, 'ACCESS_%d.jsonl' % seed, 'STORE_%d.jsonl' % seed]:
        shutil.copy(RUN / 'admin' / f, root / 'admin' / f)
    for k in states:
        x = J(RUN / 'admin' / ('STATE_%d_%02d.json' % (seed, k)))
        x['folders'] = [str(root / ('records_%d' % seed) / Path(f).name) for f in x['folders']]
        (root / 'admin' / ('STATE_%d_%02d.json' % (seed, k))).write_bytes(wire(x))
    if change:
        change(root / ('records_%d' % seed), root / 'admin' / ('STORE_%d.jsonl' % seed))
    rel = NS(sha=J(RUN / 'admin' / ('STATE_%d_01.json' % seed))['release'], doc=dict(root=str(root), spare_root='none', run='x'))
    return rel, root


def alter(arm):
    """Another last byte in the record of stage_02, sealed and logged as such."""
    def change(records, log):
        p = records / 'stage_02' / arm
        b = p.read_bytes()
        was, b = sha(b), b[:-1] + bytes([b[-1] ^ 1])
        p.write_bytes(b)
        t = log.read_bytes()
        assert t.count(was.encode()) >= 1
        log.write_bytes(t + wire(dict(event='sealed', arm=arm, sha256=sha(b), bytes=len(b), at='x')))
    return change


def gone(arm):
    def change(records, log):
        (records / 'stage_02' / arm).unlink()
    return change


CASES = [('all_states_06', 20261006, (1, 2, 3), None), ('first_state_only_06', 20261006, (1,), None), ('no_state_06', 20261006, (), None),
         ('all_states_07', 20261007, (1, 2), None), ('no_state_07', 20261007, (), None),
         ('first_state_statistics_differs_06', 20261006, (1,), alter('F_statistics')), ('first_state_acted_differs_06', 20261006, (1,), alter('F_acted')),
         ('first_state_decision_differs_06', 20261006, (1,), alter('F_decision')), ('first_state_pick_gone_06', 20261006, (1,), gone('F_pick')),
         ('first_state_C_product_gone_06', 20261006, (1,), gone('C_product')), ('no_state_C_product_gone_06', 20261006, (), gone('C_product')),
         ('first_state_statistics_gone_06', 20261006, (1,), gone('F_statistics'))]
for name, seed, states, change in CASES:
    for word, m in (('new', new), ('old', old)):
        rel, root = copy(name + '_' + word, seed, states, change)
        r = c.Run(rel)
        try:
            x, k = m.last_state(r, seed)
        except Exception as e:
            print(name, word, 'last_state', type(e).__name__, e)
            continue
        print('%-36s %s  chosen %s  state %s  open %s  changed %s  unlogged %s  differs %s  C %s' % (name, word, [Path(f).name for f in x['folders']], 'last on disk' if k else 'made anew', x['open'], x.get('changed'), x.get('unlogged'), x['differs'],
              'C_product' in x['handed']['receipts']))
        m.acceptance = lambda *a: 0                      # as in the run: check_records42.py gave 0
        try:
            m.close(rel, seed)
            h = J(r.path('HANDED', seed))
            print('      close(): handed over, judged', h['judged'], 'differs', h['differs'])
        except Exception as e:
            print('      close(): refused:', type(e).__name__, e)
