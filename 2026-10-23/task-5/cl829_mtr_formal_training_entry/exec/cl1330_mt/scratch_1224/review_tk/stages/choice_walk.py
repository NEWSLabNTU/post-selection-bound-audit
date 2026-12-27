"""Review only. The live choice (Seed.no_C) against last_state() on the same made-up folders, for random mixtures of records that are the same, differ or are missing.
Usage: choice_walk.py <new empty folder> <how many>"""
import collections
import random
import sys
from pathlib import Path
from types import SimpleNamespace as NS

Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept')
sys.path.insert(0, str(Q / 'code'))
import common41 as c
import seed41 as m
from store41 import sha, wire
OUT, N, S = Path(sys.argv[1]).resolve(), int(sys.argv[2]), 20261006
OUT.mkdir()
rng, INDEX, REL = random.Random(5), 'ab' * 32, 'cd' * 32
FREE = ('F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint', 'F_decision', 'F_gain', 'F_pick')
REGISTERED = {'F', 'F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint'}
m.staged.unfinished = lambda out: []
c.say = lambda **k: None


def fill(folder, how, journal, C, log):
    folder.mkdir(parents=True)
    lines, pins = [], {}

    def seal(arm, **what):
        b = wire(dict(what, arm=arm))
        (folder / arm).write_bytes(b)
        pins[arm] = sha(b)
        lines.append(wire(dict(event='sealed', arm=arm, sha256=pins[arm], bytes=len(b))))
    seal('F', v=journal)
    seal('F_product', source=pins['F'], gate={'pass': True}, v=how.get('F_product', 0))
    for arm in FREE:
        if how.get(arm) != 'gone':
            seal(arm + how.get(arm + '#', ''), source=pins['F'], document=dict(status='complete', donor_sequence=dict(item12_sha256='e')), v=how.get(arm, 0))
    if C != 'failed':
        seal('C', v=1)
        if C == 'whole':
            seal('C_product', source=pins['C'])
            seal('C_profile', source=pins['C'], document=dict(status='complete'))
    else:
        lines.append(wire(dict(event='failed', arm='C', kind='OSError')))
    with open(log, 'ab') as f:
        f.write(b''.join(lines))
    return pins


tally, wrong = collections.Counter(), []
for n in range(N):
    root = OUT / ('%04d' % n)
    for x in ('admin', 'orders', 'joint'):
        (root / x).mkdir(parents=True)
    rel = NS(sha=REL, doc=dict(root=str(root), spare_root='none', run='x', poll_seconds=0))
    r, log = c.Run(rel), root / 'admin' / ('STORE_%d.jsonl' % S)
    (root / 'admin' / ('PRELABEL_%d.json' % S)).write_bytes(wire(dict(index=INDEX)))
    one, two = {}, {}
    for arm in FREE:
        k = rng.choices(('same', 'differs', 'gone_2', 'gone_1', 'other name'), (12, 2, 1, 1, 1))[0]
        two.update({arm: 7} if k == 'differs' else {arm: 'gone'} if k == 'gone_2' else {arm + '#': '_2'} if k == 'other name' else {})
        one.update({arm: 'gone'} if k == 'gone_1' and arm in m.staged.LOOSE else {})
    if rng.random() < .08:
        two['F_product'] = 7
    journal, C = 1 if rng.random() < .07 else 0, rng.choice(('whole', 'whole', 'whole', 'failed', 'no product'))
    a, b = r.records(S) / 'stage_01', r.records(S) / 'stage_02'
    pins = fill(a, one, 0, 'failed', log)
    first_state = dict(release=REL, seed=S, folders=[str(a)], unannotated=0, unresolved=0, open=['C'], differs=[],
                       handed=dict(seed=S, index=INDEX, receipts=pins, failure='OSError', record_error=None, unrecorded={}, item12='e'))
    (root / 'admin' / ('STATE_%d_01.json' % S)).write_bytes(wire(first_state))
    live = m.Seed.__new__(m.Seed)
    live.r, live.seed, live.folders, asked = r, S, [a], []

    def stage():
        fill(b, two, journal, C, log)
        live.folders = [b]
        why = dict(kind='OSError', word='none', where=[]) if C == 'failed' else None
        return NS(failure='OSError' if C == 'failed' else None, failure_at=why)

    def wait(state, allowed, **more):
        asked.append((state, allowed, more))
        return dict(action='stage' if len(asked) == 1 else 'accept')
    live.stage, live.wait = stage, wait
    new, order = live.no_C(NS(failure_at=dict(kind='OSError', word='none', where=[])))
    chosen = [Path(f).name for f in live.folders]
    # what must be: the registered records of the first stage are all there and say the same, and C did not break off
    A, B = m.said(m.sealed([a])), m.said(m.sealed([b]))
    same = all(A[k] == B.get(k) for k in A if k in REGISTERED)
    right = ['stage_02'] if same and C != 'failed' else ['stage_01']
    if chosen != right or (new is None) != (right == ['stage_01']):
        wrong.append((n, 'live', chosen, right))
    apart = {k for k in A if k in B and A[k] != B[k]}
    if set(live.differs) != apart:
        wrong.append((n, 'differs', live.differs, apart))
    if len(asked) > 1 and (asked[1][0] == 'F_differs') != bool(apart & REGISTERED):
        wrong.append((n, 'asked', asked[1][0], apart))
    if len(asked) > 1 and asked[1][0] == 'C_failed' and asked[1][2]['differs'] and 'counts' not in asked[1][2]:
        tally['HOLD C_failed names a difference, without counts'] += 1
    x, k = m.last_state(r, S)
    late = [Path(f).name for f in x['folders']]
    tally['live %s, closed %s, C %s, registered %s' % (chosen[0], late[0], C, 'same' if same else 'not the same')] += 1
    if late != chosen and C != 'no product':
        wrong.append((n, 'last_state', late, chosen))
    if set(x['differs']) != apart:
        wrong.append((n, 'differs of last_state', x['differs'], apart))
for k, v in sorted(tally.items()):
    print(v, k)
print('wrong', len(wrong), wrong[:10])
