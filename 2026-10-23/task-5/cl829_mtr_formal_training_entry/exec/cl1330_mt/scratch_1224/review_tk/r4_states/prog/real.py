"""close() on real made-up records (seed 06 of next_runs5/beside_dies_02: C broke off in stage_01, stage_02 is whole) with the version's own acceptance, check_records42.py, in its own process.
Usage: real.py <V|W> <out folder> <new world folder>      writes plan rows and answers; V gets the states without the two only"""
import json
import os
import struct
import sys
import time
from pathlib import Path

import lib
from closing import Closing
from lib import BOTH, E, SEED, damaged, sha, wire

SRC = E / 'scratch_1224/tk/next_runs5/beside_dies_02/root'
version, out, where = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]).resolve()
mods = lib.load(version)
acceptance = mods[0].acceptance
TREE = {'%s/%s' % (d.name, p.name): p.read_bytes() for d in sorted((SRC / ('records_%d' % SEED)).iterdir()) for p in sorted(d.iterdir())}
LINES = [json.loads(x) for x in (SRC / ('admin/STORE_%d.jsonl' % SEED)).read_bytes().splitlines()]
FIRST = json.loads((SRC / ('admin/STATE_%d_01.json' % SEED)).read_bytes())      # the second STATE there was written by a mutant of the program
PRE = json.loads((SRC / ('admin/PRELABEL_%d.json' % SEED)).read_bytes())
lib.INDEX, lib.REL = PRE['index'], PRE['release']
cut = next(i for i, x in enumerate(LINES) if x['arm'] == 'C' and x['event'] == 'failed') + 1       # the lines of stage_01 end there
DOCS = [FIRST, dict(FIRST, folders=['stage_02'], open=[], differs=['F_gain'], handed=dict(FIRST['handed'], failure=None, receipts={x['arm']: x['sha256'] for x in LINES[cut:] if x['event'] == 'sealed'}))]


def other(b):
    line, _, rest = b.partition(b'\n')
    if rest:
        return line + b'\n' + rest[:-8] + struct.pack('<d', struct.unpack('<d', rest[-8:])[0] + 1e-9)
    return b


def renamed(b, name):
    line, _, rest = b.partition(b'\n')
    return wire(dict(json.loads(line), arm=name)) + rest


class State:
    def __init__(self, stages=(1, 2), docs=(0, 1)):
        self.tree = {k: b for k, b in TREE.items() if int(k[6:8]) in stages}
        self.lines = [[dict(x) for x in LINES[:cut]], [dict(x) for x in LINES[cut:]] if 2 in stages else []]
        self.docs = [json.loads(json.dumps(DOCS[k])) for k in docs]

    def arm(self, n, arm, how):
        """One record of stage n; what it was when it was sealed goes to the log and to the STATE of that stage."""
        k, lines = 'stage_%02d/%s' % (n, arm), self.lines[n - 1]
        if how in ('dmg', 'dmghead'):
            b = self.tree[k]
            self.tree[k] = b'[' + b[1:] if how == 'dmghead' else b[:-1] + bytes([b[-1] ^ 1]) if b.partition(b'\n')[2] else b.replace(b'"seed":2026', b'"seed":3026', 1)
        elif how == 'gone':
            del self.tree[k]
        elif how == 'unread':
            self.tree[k] = None
        elif how == 'unlogged':
            lines[:] = [x for x in lines if x['arm'] != arm]
        elif how in ('absent', 'other', 'two'):
            b = self.tree.pop(k)
            lines[:] = [x for x in lines if x['arm'] != arm]
            name = arm + '_2' if how == 'two' else arm
            if how == 'absent':
                lines += [dict(event='failed', arm=a, kind='OSError') for a in (arm, arm + '_2')]
            else:
                b = other(b) if how == 'other' else renamed(b, name)
                self.tree['stage_%02d/%s' % (n, name)] = b
                lines += [dict(event='failed', arm=arm, kind='OSError')] * (how == 'two') + [dict(event='sealed', arm=name, sha256=sha(b), bytes=len(b))]
            for x in self.docs:
                if x['folders'][0].endswith('stage_%02d' % n):
                    x['handed']['receipts'].pop(arm)
                    if how != 'absent':
                        x['handed']['receipts'][name] = sha(b)
        return self

    def without(self):
        self.tree = {k: b for k, b in self.tree.items() if lib.base(k.split('/')[1]) not in BOTH}
        self.lines = [[x for x in part if lib.base(x['arm']) not in BOTH] for part in self.lines]
        for x in self.docs:
            x['handed']['receipts'] = {k: d for k, d in x['handed']['receipts'].items() if lib.base(k) not in BOTH}
            x['differs'] = [a for a in x['differs'] if a not in BOTH]
        return self


class Real(Closing):
    def put(self, s):
        self.clean()
        for rel in [r for r, b in self.now.items() if s.tree.get(r, 0) != b]:
            (self.slots.back if self.now.pop(rel) is not None else self.slots.folder_back)(self.records() / rel)
        dirs = {'stage_01', 'stage_02'}
        for d in dirs - self.here:
            self.slots.folder(self.records() / d)
        self.here = dirs if any(k.startswith('stage_02') for k in s.tree) else {'stage_01'}
        for d in dirs - self.here:
            self.slots.folder_back(self.records() / d)
        for rel, b in s.tree.items():
            if rel not in self.now:
                self.slots.folder(self.records() / rel) if b is None else self.slots.write(self.records() / rel, b)
                self.now[rel] = b
        self.slots.write(self.r.admin / ('STORE_%d.jsonl' % SEED), b''.join(map(wire, s.lines[0] + s.lines[1])))
        for k, x in enumerate(s.docs, 1):
            x = dict(x, folders=[str(self.records() / Path(f).name) for f in x['folders']])
            self.slots.write(self.r.path('STATE', SEED, k), wire(x))
        self.docs = len(s.docs)
        self.M.acceptance = acceptance


BASE = dict(both=lambda: State(), first=lambda: State(docs=(0,)), none=lambda: State(docs=()), one=lambda: State((1,), (0,)), onenone=lambda: State((1,), ()),
            decision_other=lambda: State(docs=(0,)).arm(2, 'F_decision', 'other'), decision_absent=lambda: State(docs=(0,)).arm(2, 'F_decision', 'absent'), decision_gone=lambda: State().arm(2, 'F_decision', 'gone'),
            decision_damaged=lambda: State().arm(2, 'F_decision', 'dmg'), decision_unlogged=lambda: State(docs=(0,)).arm(1, 'F_decision', 'unlogged').arm(2, 'F_decision', 'unlogged'),
            statistics_other=lambda: State(docs=(0,)).arm(2, 'F_statistics', 'other'), acted_absent=lambda: State(docs=()).arm(1, 'F_acted', 'absent'), endpoint_damaged=lambda: State().arm(2, 'F_endpoint', 'dmg'),
            statistics_two=lambda: State().arm(2, 'F_statistics', 'two'))
TWO = {'as they are': [], 'F_gain dmg': [(0, 'F_gain', 'dmg')], 'F_gain dmghead': [(0, 'F_gain', 'dmghead')], 'F_gain unread': [(0, 'F_gain', 'unread')], 'both gone': [(0, 'F_gain', 'gone'), (0, 'F_pick', 'gone')],
       'F_gain other in 02': [(2, 'F_gain', 'other')], 'F_gain never in 02': [(2, 'F_gain', 'absent')], 'F_pick unlogged': [(0, 'F_pick', 'unlogged')], 'F_gain_2': [(0, 'F_gain', 'two')], 'F_pick dmg in 01, other in 02': [(1, 'F_pick', 'dmg'), (2, 'F_pick', 'other')]}
w = Real(where, mods, False)
w.slots.back(w.r.path('PRELABEL', SEED))
w.slots.write(w.r.path('PRELABEL', SEED), wire(PRE))
w.rel.sha = PRE['release']
t, n = time.time(), 0
out.mkdir(exist_ok=True)
files = {k: open(out / ('%s_%s.jsonl' % (k, version)), 'x', newline='\n') for k in ('base', 'two', 'planbase', 'plantwo')}
for name, make in BASE.items():
    row = dict(id=name, states='real', stages=[], two=[{a: 'none' for a in BOTH}] * 2)
    files['planbase'].write(json.dumps(row) + '\n')
    files['base'].write(json.dumps(dict(id=name, d=w.ask(make().without()))) + '\n')
    n += 1
    for label, steps in TWO.items() if version == 'W' else ():
        s, conds = make(), [{a: 'ok' for a in BOTH} for _ in (0, 1)]
        single = not any(k.startswith('stage_02') for k in s.tree)
        for at, arm, how in steps:
            for k in ((1, 2) if at == 0 else (at,)):
                if not (k == 2 and single):
                    s.arm(k, arm, how)
                    conds[k - 1][arm] = how
        files['plantwo'].write(json.dumps(dict(id='%s + %s' % (name, label), of=name, states='real', stages=[], two=conds)) + '\n')
        files['two'].write(json.dumps(dict(id='%s + %s' % (name, label), d=w.ask(s))) + '\n')
        n += 1
print('states', n, 'seconds %.0f' % (time.time() - t))
