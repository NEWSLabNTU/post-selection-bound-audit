"""Supersedes pre06_53.py (kept): the pinned list is asked for, a stop that only allows finish gets it, a second go after a stop has its own log.
The run before 06 (mainline's note 6bcb8c2f, section 2): the pinned programs, unchanged, through the formal entry in its made-up mode, on the REAL ledgers, with two made-up truths
that differ only in the planted signals (truths53.py). For each truth a release, a root and records of its own: parent41.py prelabel (it asks for all three seeds), then
parent41.py 20261006 alone. No label is opened: the places the label-free release names are closed in this process, and the entry is given the made-up files and no other place.
The truths are the same for the three seeds, as labels are; they are made from the forecasts of S0 in F of 06. One window in thirty-two has no annotation, as in chain48.py.
At a stop the person of this script answers accept or finish where it is allowed, stage once, else end; every stop is printed and means that this run did not pass.
After a stop for an outside reason (a file not readable) go may be given again: parent41.py starts only what has no receipt; the reader then still shows the stop.
Usage: pre06_54.py make <label-free RELEASE.json or generated:<root>:<n>> <kept rows of 06> <new folder> <name>,<axis>,<noise m>,<size of A mm>,<push of B m>
       pre06_54.py go <that folder> planted|blank"""
import io
import json
import os
import subprocess
import sys
import time
from hashlib import sha256
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'code')]
import chain48
import issue41
import labels41
import ledger41
import run41
import try53

H = lambda b: sha256(b).hexdigest()
ITEMS = dict(planted='AB', blank='none')
PINNED = '43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533'


def answer(root, p):
    """chain48.answer with finish: the only thing allowed when the last receipt could not be written."""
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
            action = next((a for a in ('accept', 'finish') if a in x['allowed']), 'stage' if 'stage' in x['allowed'] and seed not in given else 'end')
            given |= {seed} if action == 'stage' else set()
            fault = x['fault'] if isinstance(x.get('fault'), dict) else dict(kind=x.get('fault'))
            holds.append([seed, x['state'], fault.get('kind'), fault.get('category'), (fault.get('where') or [])[-3:], action])
            print(time.strftime('%F %T'), 'STOP', json.dumps(holds[-1]), flush=True)
            target = root / 'orders' / h.name.replace('HOLD', 'ORDER')
            target.with_suffix('.part').write_bytes(issue41.wire(dict(seed=int(seed), hold=H(h.read_bytes()), action=action, by='rehearsal')))
            os.replace(target.with_suffix('.part'), target)
        time.sleep(2)
    return holds


def make(what, kept, folder, design):
    files, more = None, dict(files='disk', module='none', args={})
    if what.startswith('generated:'):
        import generated41
        root, n = what[len('generated:'):].rsplit(':', 1)
        files = generated41.Generated(root, n=int(n))
        doc, hooks = files.entries(), HERE / 'hooks41.py'
        more = dict(files='generated', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())), args=dict(faults={}, generated=dict(root=root, n=int(n)), note=str(folder / 'opened_labels.txt')))
    else:
        doc = json.loads(Path(what).read_bytes())
        labels41.close(doc['labels'].get('closed', []))
    src = ledger41.Source(files or ledger41.Files(), doc['inputs'], doc['ledgers'], doc['counts'], 'latest_consecutive_pair')
    src.roster()
    D = try53.load(kept)
    assert D.ids == list(src.ids) and D.index == src.index
    name, axis, metres, size_a, push_b = design.split(',')
    pin = H(issue41.wire(issue41.release41.manifest(HERE.parent / 'code')))
    assert pin == PINNED, pin
    folder.mkdir(mode=0o700)
    marks = {}
    for sid, slots, outs, _ in src.fixed.rows:
        h = H(sid.encode())
        if int(h[:2], 16) >= 8:
            marks[sid] = dict(selected=[k for k in (*slots[1:], *outs) if k is not None and H(k.encode())[0] in '02468ace'], unresolved=0)
    told = dict(design=design, windows=D.n, with_replacement=int((D.L >= 1).sum()), annotations=len(marks), programs=pin)
    tables = {s: dict(kind='made-up', fit=dict(path=p, sha256=H(Path(p).read_bytes()))) for s, p in ((s, doc['tables'][s]['fit']['path']) for s in map(str, run41.SEEDS))}
    for which, items in ITEMS.items():
        here = folder / which
        here.mkdir(mode=0o700)
        y, e, A, B, place = try53.truth(D, name, axis, float(metres), float(size_a), float(push_b), items)
        if which == 'planted':
            first = e
        assert np.array_equal(first, e)                  # the same noise to the last bit
        b = io.BytesIO()
        np.savez(b, ids=np.array(D.ids), y=y, valid=np.ones((D.n, 30), bool))
        chain48.write(here / 'MADE_UP_TRUTH.npz', b.getvalue())
        at = here
        if files:                                        # the made-up reader opens nothing outside its own root
            at = Path(root) / 'labels' / ('%s_%s' % (folder.name, which))
            at.mkdir()
        pair = dict(truth=chain48.write(at / 'MADE_UP_TRUTH.npz', b.getvalue()), annotations=chain48.write(at / 'MADE_UP_ANNOTATIONS.json', issue41.wire(marks)))
        parts = dict(inputs=doc['inputs'], ledgers=doc['ledgers'], counts=doc['counts'], tables=tables, labels=dict(kind='made-up', seeds={str(s): pair for s in run41.SEEDS}))
        path, pin = issue41.issue(here / 'issue', HERE.parent / 'code', parts, root=str(here / 'root'), run='before_06_' + which,
                                  science=dict(tolerance=[1e-7, 1e-10], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'), rehearsal=dict(more, root=str(folder.anchor)))
        told[which] = dict(items=items, truth=pair['truth']['sha256'], release=str(path), sha256=pin)
    chain48.write(folder / 'MADE.json', issue41.wire(told))
    print(time.strftime('%F %T'), 'made', json.dumps(told), flush=True)


def go(folder, which):
    x, here = json.loads((folder / 'MADE.json').read_bytes())[which], folder / which
    env = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'HOME', 'OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'CUDA_VISIBLE_DEVICES', 'FIRST_READ_PACE') if k in os.environ}
    for step in ('prelabel', '20261006'):
        t = time.time()
        k = 1 + len(list(here.glob('parent_%s_*.txt' % step)))
        with open(here / ('parent_%s_%02d.txt' % (step, k)), 'xb') as out:
            p = subprocess.Popen([sys.executable, '-B', '-s', str(HERE.parent / 'code/parent41.py'), x['release'], x['sha256'], step], stdout=out, stderr=subprocess.STDOUT, env=env)
            holds = answer(here / 'root', p)
        print(time.strftime('%F %T'), which, step, 'exit', p.returncode, '| stops', len(holds), '| %.0f s' % (time.time() - t), flush=True)
        if p.returncode or holds:
            return 1
    return 0


if __name__ == '__main__':
    if sys.argv[1] == 'make':
        make(sys.argv[2], sys.argv[3], Path(sys.argv[4]).resolve(), sys.argv[5])
    else:
        sys.exit(go(Path(sys.argv[2]).resolve(), sys.argv[3]))
