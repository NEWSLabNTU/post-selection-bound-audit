"""Shared by the differential test of seed41.py. One version of the program per process: load(version) puts its folder first on sys.path.
What is replaced, and only this:
  os.fsync            does nothing (speed)
  store41.create      takes an empty slot out of a park folder and renames it to the wanted name, so that nothing has to be deleted
  seed41.fresh        the same for folders
  common41.say        kept in a list
  seed41.acceptance   a verdict from the names and the damage of the registered records alone; F_gain and F_pick are not looked at
Everything else (Run, Sink, Handle, line, told, sealed, said, unlike, weighs, gives_back, last_state, opens, restore, close, Seed.run, no_C, wait, note, finish) is the program's own."""
import json
import os
import re
import sys
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS

E = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
CODE = {'V': [E / 'first_read_s_donor/code'], 'W': [E / 'first_read_two_kept/code'],
        'A3': [E / 'first_read_two_kept/records/as_run_tk3/code', E / 'first_read_two_kept/code']}
HOME = E / 'scratch_1224/review_tk/r4_states'
SEED = 20261006
BOTH = ('F_gain', 'F_pick')
THREE = ('F_projection', 'F_profile', 'F_endpoint')
WHERE = THREE + ('C_profile',)
REG = ('F', 'F_product', 'F_statistics', 'F_acted', 'F_decision') + THREE          # what stage F seals besides the two, in V as well
ORDER = ('F', 'C', 'F_product', 'F_statistics', 'F_acted', 'F_decision', 'F_gain', 'F_pick') + THREE + ('C_product', 'C_profile')
INDEX = sha256(b'index').hexdigest()
REL = sha256(b'release').hexdigest()

wire = lambda x: (json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()
sha = lambda b: sha256(b).hexdigest()
base = lambda name: re.sub(r'_\d+$', '', name)


def load(version):
    sys.path[:0] = [str(p) for p in CODE[version]]
    import seed41
    import store41
    import common41
    import staged_r11
    want = CODE[version][0] / 'seed41.py'
    assert Path(seed41.__file__).resolve() == want.resolve(), seed41.__file__
    print('version', version, 'seed41', sha(want.read_bytes())[:12], 'store41', sha(Path(store41.__file__).read_bytes())[:12], 'staged', sha(Path(staged_r11.__file__).read_bytes())[:12],
          'the two are known names here:', store41.named('F_gain'), flush=True)
    os.fsync = lambda fd: None
    return seed41, store41, common41, staged_r11


# ---- stub records -----------------------------------------------------------------------------------------------------------------------
import struct

GATE = {'p': {'pass': True, 'n': 40, 'low': 1.0, 'high': 2.0, 'point': 1.5}, 'f': {'pass': False, 'n': 40, 'low': -1.0, 'high': 2.0, 'point': 0.5}}
MEMO = {}


def body(*v):
    return struct.pack('<%dd' % len(v), *v)


def record(arm, name, F='A', x='A', doc='ok', C='A', gate='p'):
    """Bytes of one stub record. F: which F journal it was made from; x: content A or B; doc: ok, bad, gate (of an analysis)."""
    k = (arm, name, F, x, doc, C, gate)
    if k in MEMO:
        return MEMO[k]
    move = 0. if x == 'A' else 1e-9
    if arm == 'F':
        out = wire(dict(arm='F', version=2, seed=SEED, index=INDEX, source=REL)) + body(1., 2., 0. if x == 'A' else 1.)
    elif arm == 'C':
        out = wire(dict(arm='C', version=2, seed=SEED, index=INDEX, source=REL, formal=sha(record('F', 'F', x=F, gate=gate)))) + body(3., 4., 0. if x == 'A' else 1.)
    else:
        f = sha(record('F', 'F', x=F, gate=gate))
        h = dict(index=INDEX, version=1, seed=SEED, arm=name, source=f)
        if arm[0] == 'C':
            h.update(source=sha(record('C', 'C', F=F, x=C, gate=gate)), formal=f)
        if arm in WHERE:
            d = dict(status='complete', note='0' if x == 'A' else '5') if doc == 'ok' else dict(status='failed', failure=dict(category='usability_gate' if doc == 'gate' else 'made_up'), note='0' if x == 'A' else '5')
            if arm == 'F_projection' and doc == 'ok':
                d['donor_sequence'] = dict(item12_sha256=sha(b'donors'))
            out = wire(dict(h, arrays=[], document=d))
        elif arm == 'F_product':
            h['gate'] = GATE[gate]
            if gate == 'p':
                names = ('errors', 'W1', 'W2', 'W3', 'W4')
                h.update(eps=1e-8, native27={}, executed={}, item_12a={}, arrays=[[n, [1]] for n in names] + [['main', [1, 2]], ['second', [1, 2]]])
                out = wire(h) + body(1. + move, 1., 1., 1., 1., 1., 1., 1., 1.)
            else:
                out = wire(dict(h, arrays=[['errors', [1]]])) + body(1. + move)
        elif arm == 'C_product':
            out = wire(dict(h, arrays=[['locked', [1, 5]], ['transfer', [1]]])) + body(1. + move, 1., 1., 1., 1., 1.)
        else:                                            # F_statistics, F_acted, F_decision, F_gain, F_pick
            if arm == 'F_statistics':
                h['table'] = {}
            out = wire(dict(h, gate=GATE[gate], arrays=[['v', [2]]])) + body(1. + move, 2.)
    MEMO[k] = out
    return out


def damaged(b, how):
    if how == 'head':                                    # the header line is no JSON any more
        return b'[' + b[1:]
    if b'"note":"' in b:                                 # an analysis: valid JSON, another word
        i = b.index(b'"note":"') + 8
        return b[:i] + b'9' + b[i + 1:]
    return b[:-1] + bytes([b[-1] ^ 1])


# ---- slots instead of new files ------------------------------------------------------------------------------------------------------------
class Slots:
    """Files and folders that go back to a park folder by rename when a state is over. Nothing is ever deleted; a slot is emptied when it is taken again."""

    def __init__(self, park):
        self.park, self.n, self.free, self.dirs = park, 0, [], []
        (park / 'files').mkdir(parents=True)
        (park / 'dirs').mkdir()

    def take(self, path):
        """An empty regular file under this name; FileExistsError if the name is there."""
        if os.path.lexists(path):
            raise FileExistsError(str(path))
        if self.free:
            slot = self.free.pop()
        else:
            self.n += 1
            slot = self.park / 'files' / ('f%06d' % self.n)
            open(slot, 'xb').close()
        os.rename(slot, path)
        return os.fdopen(os.open(path, os.O_WRONLY | os.O_TRUNC | getattr(os, 'O_BINARY', 0)), 'wb', 0)

    def write(self, path, data):
        with self.take(path) as f:
            f.write(data)

    def back(self, path):
        self.n += 1
        slot = self.park / 'files' / ('f%06d' % self.n)
        os.rename(path, slot)
        self.free.append(slot)

    def folder(self, path):
        if self.dirs:
            os.rename(self.dirs.pop(), path)
        else:
            os.mkdir(path)

    def folder_back(self, path):
        for p in list(os.scandir(path)):
            if p.is_dir():
                self.folder_back(p.path)
            else:
                self.back(p.path)
        self.n += 1
        slot = self.park / 'dirs' / ('d%06d' % self.n)
        os.rename(path, slot)
        self.dirs.append(slot)


class World:
    """The folders of one run. release: what common41.Run needs."""

    def __init__(self, where, mods, spare):
        self.M, self.store, self.common, self.staged = mods
        self.where, self.has_spare = where, spare
        where.mkdir(parents=True)
        self.slots = Slots(where / 'park')
        self.root = where / 'root'
        for x in ('admin', 'orders', 'joint', 'records_%d' % SEED):
            (self.root / x).mkdir(parents=True)
        self.spare = where / 'spare'
        (self.spare / 'run' / ('records_%d' % SEED)).mkdir(parents=True)
        self.rel = NS(sha=REL, free=False, mode='made-up', doc=dict(root=str(self.root), spare_root=str(self.spare) if spare else 'none', run='run', poll_seconds=0, science=dict(tolerance=[1e-7, 1e-9])))
        self.r = self.common.Run(self.rel)
        self.said = []
        self.common.say = lambda **w: self.said.append(json.loads(json.dumps(w)))
        self.store.create = self.slots.take
        self.slots.write(self.r.path('PRELABEL', SEED), wire(dict(index=INDEX, seed=SEED, release=REL)))
        self.slots.write(self.r.path('ACCESS', SEED), b'')           # my own empty file: close() asks only whether it exists

        def fresh(parent, name):
            parent = self.store.private(parent)
            p = parent / name
            if os.path.lexists(p):
                raise FileExistsError(str(p))
            self.slots.folder(p)
            return self.store.private(p)
        self.M.fresh = fresh

    def records(self, spare=False):
        return self.r.records(SEED, spare)

    def admin(self, pattern):
        return sorted(self.r.admin.glob(pattern))

    def clean(self):
        """Everything a program wrote goes back to the park."""
        for a in (self.r.admin, self.r.orders):
            for p in list(os.scandir(a)):
                if not p.name.startswith(('PRELABEL', 'ACCESS')):
                    self.slots.back(p.path)


def plainly(x, root):
    """The same text for every version: folders without their root."""
    t = json.dumps(x, sort_keys=True)
    for a in (str(root), root.as_posix()):
        t = t.replace(json.dumps(a)[1:-1], '@')
    return json.loads(t)


def verdict(files, gate):
    """What an acceptance would say, from {name: (arm, whole)} of the counted folders, the two left out. files: names in all counted folders."""
    last = {}
    for name in files:
        a = base(name)
        if a not in BOTH and (a not in last or (len(name), name) > (len(last[a]), last[a])):
            last[a] = name
    ok = lambda a: a in last and files[last[a]]
    if not all(ok(a) for a in REG if a != 'F_decision') or 'F_decision' in last and not files[last['F_decision']]:
        return 1
    return 0 if gate == 'f' or all(ok(a) for a in ('C', 'C_product', 'C_profile')) else 3


def strip(x):
    """A decision without the names of the two."""
    if isinstance(x, dict):
        return {k: strip(v) for k, v in x.items() if base(k) not in BOTH}
    if isinstance(x, list):
        return [strip(v) for v in x if not (isinstance(v, str) and base(v) in BOTH)]
    return x
