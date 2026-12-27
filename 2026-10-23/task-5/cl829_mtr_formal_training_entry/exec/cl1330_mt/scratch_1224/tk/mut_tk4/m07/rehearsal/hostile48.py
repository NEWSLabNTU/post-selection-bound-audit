"""Supersedes hostile47.py (kept): a stop whose fault is the word none is printed too. Nothing else changed.
The whole read on 60 made-up windows with other truths: does anything stop once the labels are open? Test only.
The ledgers are those of varied41.py, unchanged; only the two label files of each seed are other ones: truths47.one(<name>). The entry is started
as on the site, the person of run41.py answers nothing but 'end' or the last word allowed, and what the run said is printed.
Usage: hostile48.py <folder of varied_ppp> <new folder> trace|no <truth name> [...]
One line per truth: RUN <name> | exit of the parent | holds (seed, state, where it broke off) | acceptance per seed | gate per seed | joint status and acceptance"""
import io
import json
import sys
import time
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

HERE = Path(__file__).resolve().parent
Q = HERE.parent
sys.path[:0] = [str(HERE), str(Q / 'code')]
import common41 as c
import issue41
import ledger41
import run41
import truths47
from fit29 import native

J, H = run41.J, run41.H


def labels(parts, name, folder):
    """New label files beside untouched ledgers."""
    folder.mkdir(mode=0o700)
    out = dict(kind='made-up', seeds={})
    for seed in c.SEEDS:
        doc = dict(ledgers=parts['ledgers'], counts=parts['counts'])
        src = ledger41.Source(ledger41.Files(), parts['inputs'], parts['ledgers'], parts['counts'], 'latest_consecutive_pair')
        src.roster()
        src.histories()
        src.open(seed)
        y = []
        for i, (m, raw) in enumerate(c.again(src, seed, 'F')):
            a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
            kind = np.array([p[0] for p in m.physical])
            y.append(truths47.one(name, m.sid, a.Y[0], a.Y[kind == 2], a.q[0, a.k[0]], src.cv[i]))
        b = io.BytesIO()
        np.savez(b, ids=np.array(src.ids), y=np.array(y), valid=np.ones((len(y), 30), bool))
        p = folder / ('%d.npz' % seed)
        p.write_bytes(b.getvalue())
        out['seeds'][str(seed)] = dict(truth=dict(path=str(p), sha256=sha256(b.getvalue()).hexdigest()), annotations=parts['labels']['seeds'][str(seed)]['annotations'])
    return out


def one(parts, base, name, trace):
    here = base / name
    here.mkdir(mode=0o700)
    x = dict(parts, labels=labels(parts, name, here / 'labels'))
    module, args = HERE / 'trace47.py', dict(faults={}, generated='none', note=str(here / 'opened_labels.txt'), inner=str(HERE / 'hooks41.py'))
    if trace:
        (here / 'trace').mkdir()
        args['trace'] = str(here / 'trace')
    release, pin = issue41.issue(here / 'issue', Q / 'code', x, root=str(here / 'root'), run='hostile', rehearsal=dict(
        root=str(Path(parts['inputs']['input']['path']).anchor), files='disk', module=dict(path=str(module), sha256=H(module.read_bytes())), args=args))
    t = time.time()
    code, said, err, _ = run41.play(here / 'root', run41.entry(release, pin, 'all'), {})
    a = here / 'root/admin'
    of = lambda q: q['fault'] if isinstance(q.get('fault'), dict) else dict(kind=q.get('fault'))
    holds = [(q['seed'], q['state'], of(q).get('kind'), (of(q).get('where') or [['', 0, '']])[-3:]) for q in map(J, sorted(a.glob('HOLD_*')))]
    handed = {s: J(a / ('HANDED_%s.json' % s)) for s in run41.SEEDS if (a / ('HANDED_%s.json' % s)).exists()}
    gates = []
    for s, h in handed.items():
        arm = next(k for k in h['handed']['receipts'] if k.startswith('F_product'))
        f = next(Path(d) / arm for d in h['folders'] if (Path(d) / arm).exists())
        gates.append(json.loads(f.read_bytes().split(b'\n', 1)[0])['gate']['pass'])
    j = [J(p) for p in sorted(a.glob('JOINT_step_*.json'))]
    print('RUN', name, '| exit', code, '| holds', holds, '| acceptance', [h['acceptance'] for h in handed.values()], '| gate', gates,
          '| joint', [(q['status'], q['acceptance'], q['out'].splitlines()[-1:]) for q in j], '| %.0f s' % (time.time() - t), flush=True)
    for p in sorted(a.glob('CHECK_*')):
        q = J(p)
        if q['rc'] not in (0, 3):
            print('   ', p.name, q['rc'], [x for x in q['out'].splitlines() if not x.startswith('HELD')][:6])
    for p in sorted(a.glob('*.out')):
        for q in map(json.loads, p.read_text('utf-8').splitlines()):
            if q.get('state') in ('refused', 'the stage refused; so far measured', 'stopped'):
                print('   ', p.name, json.dumps(q)[:500])
    if err:
        print('    parent stderr', err[-600:])
    return code


if __name__ == '__main__':
    parts, base = J(Path(sys.argv[1]) / 'parts.json'), Path(sys.argv[2]).resolve()
    base.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[4:]:
        one(parts, base, name, sys.argv[3] == 'trace')
