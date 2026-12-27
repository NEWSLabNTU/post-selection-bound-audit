"""The whole read on the REAL ledgers with a MADE-UP truth: the formal entry (parent41.py ... all), three label-free passes, 06, 07, 08, their records on
disk, the acceptance of each, the joint step and its acceptance, in a new folder. No program is changed and no label is opened: the release is a
rehearsal one that names the real inputs, ledgers and correction tables, and two made-up label files that this script writes.
The truth: truths47.one(<name>) from the stored forecast of S0 in F of 06, one and the same for the three seeds, as the labels are. One window in thirty-two
has no annotation. The places of the real labels, as the label-free release names them, are closed in this process (labels41.close); the programs
behind the entry are given the made-up files and no other place.
At a stop the person of this script answers accept where it is allowed, stage once, else end; every stop is printed. No value is printed.
Usage: chain48.py <label-free RELEASE.json or parts.json> <new folder> <truth name>"""
import io
import json
import os
import sys
import time
from hashlib import sha256
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'code')]
import issue41
import labels41
import ledger41
import run41
import truths47

H = lambda b: sha256(b).hexdigest()


def write(p, b):
    p.write_bytes(b)
    return dict(path=str(p), sha256=H(b))


def made_up(doc, name, folder):
    src = ledger41.Source(ledger41.Files(), doc['inputs'], doc['ledgers'], doc['counts'], 'latest_consecutive_pair')
    src.roster()
    src.histories()
    src.open(20261006)
    y, marks = [], {}
    for i, (m, raw, *_) in enumerate(src.formal(20261006, order=False)):
        y.append(truths47.one(name, m.sid, np.array(raw['traj'][0, int(raw['top1'][0])], np.float64), (), (), src.cv[i]))
        h = H(m.sid.encode())
        if int(h[:2], 16) >= 8:
            marks[m.sid] = dict(selected=[k for k in (*m.slots[1:], *m.outs) if k is not None and H(k.encode())[0] in '02468ace'], unresolved=0)
    b = io.BytesIO()
    np.savez(b, ids=np.array(src.ids), y=np.array(y), valid=np.ones((len(y), 30), bool))
    pair = dict(truth=write(folder / 'MADE_UP_TRUTH.npz', b.getvalue()), annotations=write(folder / 'MADE_UP_ANNOTATIONS.json', issue41.wire(marks)))
    return dict(kind='made-up', seeds={str(s): pair for s in run41.SEEDS}), len(y), len(marks)


def answer(root, p):
    """The person."""
    seen, given, holds = set(), set(), []
    while p.poll() is None:
        for h in sorted((root / 'admin').glob('HOLD_*.json')) if (root / 'admin').exists() else ():
            if h.name in seen:
                continue
            try:
                x = json.loads(h.read_bytes())
            except ValueError:
                continue
            seen.add(h.name)
            _, seed, k = h.stem.split('_')
            action = 'accept' if 'accept' in x['allowed'] else 'stage' if 'stage' in x['allowed'] and seed not in given else 'end'
            given |= {seed} if action == 'stage' else set()
            fault = x['fault'] if isinstance(x.get('fault'), dict) else dict(kind=x.get('fault'))
            holds.append([seed, x['state'], fault.get('kind'), (fault.get('where') or [])[-3:], action])
            print(time.strftime('%F %T'), 'STOP', json.dumps(holds[-1]), flush=True)
            target = root / 'orders' / h.name.replace('HOLD', 'ORDER')
            target.with_suffix('.part').write_bytes(issue41.wire(dict(seed=int(seed), hold=H(h.read_bytes()), action=action, by='rehearsal')))
            os.replace(target.with_suffix('.part'), target)
        time.sleep(2)
    return holds


if __name__ == '__main__':
    doc, here, name = json.loads(Path(sys.argv[1]).read_bytes()), Path(sys.argv[2]).resolve(), sys.argv[3]
    here.mkdir(mode=0o700)
    labels41.close(doc['labels'].get('closed', []))
    t0 = time.time()
    labels, n, marked = made_up(doc, name, here)
    print(time.strftime('%F %T'), 'made-up truth', name, 'for', n, 'windows, annotations for', marked, '| %.0f s' % (time.time() - t0), flush=True)
    fits = {s: doc['tables'][s]['fit']['path'] for s in map(str, run41.SEEDS)}
    parts = dict(inputs=doc['inputs'], ledgers=doc['ledgers'], counts=doc['counts'], labels=labels,
                 tables={s: dict(kind='made-up', fit=dict(path=p, sha256=H(Path(p).read_bytes()))) for s, p in fits.items()})
    release, pin = issue41.issue(here / 'issue', HERE.parent / 'code', parts, root=str(here / 'root'), run='real_ledgers_made_up_truth',
                                 science=dict(tolerance=[1e-7, 1e-10], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'),
                                 rehearsal=dict(root=str(Path(here).anchor), files='disk', module='none', args={}))
    env = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'HOME', 'OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'CUDA_VISIBLE_DEVICES') if k in os.environ}
    import subprocess
    with open(here / 'parent.txt', 'wb') as out:
        p = subprocess.Popen([sys.executable, '-B', '-s', str(HERE.parent / 'code/parent41.py'), str(release), pin, 'all'], stdout=out, stderr=subprocess.STDOUT, env=env)
        holds = answer(here / 'root', p)
    a = here / 'root/admin'
    J = lambda q: json.loads(q.read_bytes())
    for q in sorted(a.glob('PRELABEL_*.json')):
        print('PRELABEL', q.stem[-8:], 'there')
    for q in sorted(a.glob('CHECK_*.json')):
        x = J(q)
        print('CHECK', q.stem, 'rc', x['rc'], '| refused', [r for r in x['out'].splitlines() if r.startswith('REFUSED')], '|', x['out'].splitlines()[-1:])
    handed = sorted(a.glob('HANDED_*.json'))
    joints = [J(q) for q in sorted(a.glob('JOINT_step_*.json'))]
    for x in joints:
        print('JOINT status', x['status'], 'acceptance', x['acceptance'], '| refused', [r for r in x['out'].splitlines() if r.startswith('REFUSED')], '|', x['out'].splitlines()[-1:], '|', x['note'])
    print(time.strftime('%F %T'), 'exit of the parent', p.returncode, '| handed', len(handed), '| stops', len(holds), '| joint', [(x['status'], x['acceptance']) for x in joints], '| %.0f s' % (time.time() - t0))
    sys.exit(0 if p.returncode == 0 and not holds and len(handed) == 3 and joints and joints[-1]['acceptance'] in (0, 2) else 1)
