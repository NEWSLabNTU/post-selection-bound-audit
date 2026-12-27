"""NDPNet T1 original side on 241: journal, truth sources, host object, consumers (research 11, 2026-12-23).

Derived from the DenseTNT T1 original side (dense_t1_sum/join_supp/code241: registrar24.py 45f4110f Registrar.commit and
reserve, provider24.py 17f514aa plan/read_world, worker24.py 758a3cc3 session checks) for dispatch
DISPATCH_NDP_T1_PREP_20261223.md (fac015c0...) section 1.  Changed against DenseTNT, and only these: model NDPNet; no 118
leg, pair, relay or 118 rows (NDPNet ledgers are on 241); the attempt and directories come from the session file; the
entry is the NDPNet T1 entry r4 (entry32.bind); the identity used by the formal truth plan is the reader's own
main.identity (NDPNet's order and fold digests are main.identity digests, not provider24.ident digests).

Spend rule (dispatch section 1, "某颗在花费之前停下，会不会被记成用过"): a seed is recorded as used only by the journal
record reserve-<seed>, committed by Host.reserve immediately before the truth source for that seed is constructed.  A
stop before that commit leaves no reserve record for that seed.  The NDPNet entry also marks the seed used in memory
(entry32.Runtime.used) one line earlier; that mark dies with the process and is never a record.  The attempt itself
is spent by its first start: the root, journal and output folder are created once and never reused.

Two truth sources.  SyntheticTruth (rehearsal only): for each window the S5 calibration background (source5.background)
on that window's own seed-ledger S0 Top-1 path, from the real label-free ledgers; it opens no file.  FormalTruth
(formal only, never constructed in a rehearsal): provider24's locator plan and converted-scene reader, unchanged in
substance.  A rehearsal installs LabelGuard, which refuses any open of the truth roots and records every file opened
outside the root and the interpreter prefix."""
import hashlib
import json
import os
import pickle
import re
import stat
import sys
import threading
import time
from contextlib import contextmanager
from pathlib import Path

import numpy as np

SEEDS = (20261006, 20261007, 20261008)
TRUTH_ROOT = '/mnt/evo/thsxw/womd_eval/formal_v1/converted'
LOCATOR_FILE = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json'
RELEASE = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'
DENY = ('/mnt/evo/thsxw/womd_eval', '/home/thsxw/cl436_womd_reader')
DENY_WORDS = ('converted', 'truth', 'heldout', 'held_out', 'groundtruth', 'ground_truth')


def need(ok, why='NDPNet T1 HOLD'):
    if not ok:
        raise RuntimeError(why)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def wire(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()


def unique(pairs):
    x = dict(pairs)
    need(len(x) == len(pairs), 'duplicate key')
    return x


# ----------------------------------------------------------------------------------------------- journal
class Journal:
    """registrar24.Registrar.commit: one exclusive durable record per stage, committed only with its .done directory.
    Neither an interrupted write nor a failed callback can be reclaimed.  Records chain by digest."""

    def __init__(self, path, attempt, session):
        self.path, self.attempt, self.session = Path(path), attempt, session
        st = self.path.lstat()
        need(stat.S_ISDIR(st.st_mode) and st.st_uid == os.getuid() and stat.S_IMODE(st.st_mode) == 0o700, 'journal dir')
        need(not os.listdir(self.path), 'journal not empty')
        self.fd = os.open(self.path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        self.chain = session
        self.stages = []

    def commit(self, name, body):
        data = wire(dict(attempt=self.attempt, session=self.session, previous=self.chain, stage=name, body=body))
        flags = os.O_EXCL | os.O_CREAT | os.O_NOFOLLOW | os.O_RDWR | os.O_CLOEXEC
        f = os.open(name, flags, 0o600, dir_fd=self.fd)
        try:
            need(os.write(f, data) == len(data), 'journal write')
            os.fsync(f)
            st = os.fstat(f)
            need(st.st_nlink == 1 and stat.S_IMODE(st.st_mode) == 0o600, 'journal mode')
            need(os.pread(f, len(data) + 1, 0) == data, 'journal readback')
        finally:
            os.close(f)
        os.fsync(self.fd)
        os.mkdir(name + '.done', 0o700, dir_fd=self.fd)
        os.fsync(self.fd)
        self.chain = sha(data)
        self.stages.append(name)
        return self.chain

    def committed(self, name):
        return os.path.isdir(os.path.join(self.path, name + '.done'))


# ----------------------------------------------------------------------------------------------- truth sources
class SyntheticTruth:
    """Rehearsal only.  Outcome = source5.background (the S5 recipe) on the window's own S0 Top-1 path of this seed's
    real ledger.  Valid on all 30 frames, as the registered population (validity all30)."""
    kind = 'synthetic'

    def __init__(self, capture, source5):
        self.capture, self.source5 = capture, source5

    def stream(self, seed):
        ordered, dbs = self.capture['ordered'], self.capture['dbs']
        need(ordered is not None and dbs is not None, 'synthetic truth needs the bound windows')
        by = {m['id']: m for m in ordered}
        db = dbs[seed][0]
        seen = set()
        source5 = self.source5

        class Stream:
            def read(self, s, w):
                need(s == seed and w in by and w not in seen, 'synthetic read order')
                seen.add(w)
                m = by[w]
                rows = db.window(m)
                _, paths, _, winner = rows[0]
                y = np.array(source5.background(m, seed, np.asarray(paths), int(winner)), dtype=np.float64)
                return s, w, np.ones(30, dtype=bool), y
        return Stream()


def _stamp(a):
    return a.st_dev, a.st_ino, a.st_size, a.st_ctime_ns, a.st_mtime_ns


def bound_bytes(p, h):
    """provider24.bound_bytes, unchanged."""
    p = Path(p)
    need(p.resolve(strict=True) == p)
    flags = os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open(p, flags), 'rb') as f:
        a = os.fstat(f.fileno())
        need(stat.S_ISREG(a.st_mode) and a.st_size > 0)
        data = f.read()
        need(len(data) == a.st_size and _stamp(a) == _stamp(os.fstat(f.fileno())) == _stamp(p.lstat()))
    need(sha(data) == h)
    return data


class FormalTruth:
    """Formal only.  provider24.plan and read_world, with NDPNet's configuration: native menu cfg['native'] (digest
    cfg['roster']), cache cfg['cache'] (cfg['cache_sha']), the locator file (RELEASE); order and fold digests computed
    with the reader's main.identity and common.fold_of, as main.bind checks them.  The locator file and the scenes are
    opened only after reserve-<first seed> is committed.  Not exercised by any rehearsal."""
    kind = 'formal'

    def __init__(self, main, cfg):
        self.main, self.cfg = main, cfg
        self.rows = None

    def plan(self):
        cfg, ident = self.cfg, self.main.identity
        release = bound_bytes(LOCATOR_FILE, RELEASE)
        native = bound_bytes(cfg['native'], cfg['roster'])
        cache = bound_bytes(cfg['cache'], cfg['cache_sha'])
        text = release.decode('utf8')
        token, = re.finditer(r'"locators"\s*:\s*\{', text)
        loc, _ = json.JSONDecoder(object_pairs_hook=unique).raw_decode(text, token.end() - 1)
        need(type(loc) is dict and len(loc) == 5867)
        rows = {}
        for line in native.splitlines():
            r = json.loads(line, object_pairs_hook=unique)
            sid = r['window_id']
            need(sid == r['scenario_id'] and sid not in rows and r['anchor'] == 20)
            need(type(r['sdc_id']) is int and r['sdc_id'] == r['roster'][0])
            rows[sid] = (str(r['sdc_id']), tuple(r['pose']))
        seq, seen, indices, paths = [], set(), set(), set()
        lex = {w: i for i, w in enumerate(sorted(rows, key=lambda x: x.encode('utf8')))}
        for line in cache.splitlines():
            c = json.loads(line, object_pairs_hook=unique)
            sid, i = c['window_id'], c['superset_index']
            need(c['scenario_id'] == sid and sid not in seen and c['status'] == 'cached')
            need(type(i) is int and 0 <= i < 5867 and i not in indices)
            ego, pose = rows[sid]
            v = loc[sid]
            need(v['scenario_id'] == sid and str(v['sdc_id']) == ego)
            p, h = Path(v['path']), v['sha256']
            need(p.parent.parent == Path(TRUTH_ROOT) and p.suffix == '.pkl' and str(p) == v['path'])
            need(p not in paths and re.fullmatch('[0-9a-f]{64}', h) and int(h, 16))
            seen.add(sid)
            paths.add(p)
            indices.add(i)
            seq.append((i, sid, ego, pose, p, h))
        need(len(rows) == len(seq) == 5858 and seen == set(rows))
        seq.sort(key=lambda v: v[0])
        need(ident([[v[1], v[0], lex[v[1]]] for v in seq]) == cfg['order_sha'])
        need(ident([[v[1], self.main.common.fold_of(v[1])] for v in seq]) == cfg['folds'])
        self.rows = {v[1]: (v[1], v[2], v[3], v[4], v[5]) for v in seq}

    @staticmethod
    def read_world(rec):
        """provider24.read_world, unchanged in substance."""
        sid, ego, pose, p, h = rec
        scene = pickle.loads(bound_bytes(p, h))
        need(scene['id'] == sid and str(scene['metadata']['sdc_id']) == ego)
        track = scene['tracks'][ego]
        need(str(track['metadata']['object_id']) == ego)
        state = track['state']
        bits = np.asarray(state['valid'])
        if bits.ndim == 2 and bits.shape[1] == 1:
            bits = bits[:, 0]
        need(bits.ndim == 1 and len(bits) >= 51 and bits.dtype.kind in 'biuf')
        need(bits[20] == 1 and np.isin(bits[21:51], (0, 1)).all())
        valid = bits[21:51].astype(np.bool_, copy=True)
        xy = state['position']
        xy0 = np.asarray(xy[20])[:2]
        angle = np.asarray(state['heading'][20]).reshape(-1)
        need(xy0.dtype.kind == angle.dtype.kind == 'f' and angle.size == 1)
        need(np.isfinite(pose).all() and np.array_equal(xy0, np.asarray(pose[:2], dtype=xy0.dtype)))
        need(angle[0] == np.asarray(pose[2], dtype=angle.dtype))
        y = None
        if valid.all():
            y = np.array(xy[21:51, :2], dtype=np.float64, copy=True)
            need(y.shape == (30, 2) and np.isfinite(y).all())
        return valid, y

    def stream(self, seed):
        if self.rows is None:
            self.plan()
        rows, owner = self.rows, self
        seen = set()

        class Stream:
            def read(self, s, w):
                need(s == seed and w in rows and w not in seen)
                seen.add(w)
                try:
                    valid, y = owner.read_world(rows[w])
                except Exception:
                    raise RuntimeError('NDPNet T1 source HOLD') from None
                return s, w, valid, y
        return Stream()


# ----------------------------------------------------------------------------------------------- label guard
class LabelGuard:
    """Rehearsal only.  Refuses (PermissionError) any open of a truth root or of a path whose name carries a truth word,
    outside the root and the interpreter prefix; records every file opened outside root, prefix, /proc, /sys, /dev."""

    def __init__(self, root, prefix):
        self.root, self.prefix = str(root), str(prefix)
        self.refused, self.outside = [], {}
        self.active = False

    def hook(self, event, args):
        if not self.active or event != 'open' or not args or not isinstance(args[0], (str, bytes, os.PathLike)):
            return
        p = os.path.abspath(os.fsdecode(args[0]))
        if p.startswith(self.root + '/') or p.startswith(self.prefix + '/') or p.startswith(('/proc/', '/sys/', '/dev/')):
            return
        low = p.lower()
        if p.startswith(DENY) or any(w in low for w in DENY_WORDS):
            self.refused.append(p)
            raise PermissionError('rehearsal label guard: ' + p)
        self.outside[p] = self.outside.get(p, 0) + 1


# ----------------------------------------------------------------------------------------------- host
class Host:
    """The host object entry32.Runtime delegates to (the walk's NS host, made real): one immutable authorization, a
    journal record before each seed's truth source, acceptance recorded, no retry."""
    scope = 'T1'

    def __init__(self, main, cfg, pin, proof, journal, truth, log):
        self.main, self.cfg, self.pin, self.proof = main, cfg, pin, proof
        self.journal, self.truth, self.log = journal, truth, log
        self.pid, self.thread = os.getpid(), threading.get_ident()
        self.current, self.done, self.order = None, [], []

    def _check(self):
        need(os.getpid() == self.pid and threading.get_ident() == self.thread and self.main.identity(self.cfg) == self.pin)

    def released(self, p, c):
        self._check()
        return p == self.pin and c is self.cfg

    def verify(self, p, c):
        self._check()
        return p == self.pin == self.main.identity(c)

    def verified_evidence(self, p, c, stage):
        return p == self.pin and c is self.cfg and stage in ('K6_pass', 'fixed_output_and_CL1278')

    def audited_inputs(self, p):
        need(p == self.pin)
        return self.proof

    @contextmanager
    def reserve(self, p, seed, scope):
        self._check()
        i = len(self.done)
        need(p == self.pin and scope == 'T1' and i < 3 and seed == SEEDS[i] and self.current is None)
        need(not self.journal.committed('reserve-' + str(seed)))
        self.journal.commit('reserve-' + str(seed), dict(seed=seed, truth=self.truth.kind, pid=self.pid))
        self.log('reserve', seed=seed)
        src = self.truth.stream(seed)
        self.current = (seed, src)
        try:
            yield src
        finally:
            self.current = None
        need(self.journal.committed('accepted-' + str(seed)))
        self.journal.commit('closed-' + str(seed), dict(seed=seed))
        self.done.append(seed)

    def source_matches(self, p, s, y, kind):
        return p == self.pin and kind == 'signed_main' and self.current is not None and self.current[0] == s \
            and y is self.current[1]

    def accept(self, s, h):
        need(self.current is not None and self.current[0] == s and type(h) is str and len(h) == 64)
        self.journal.commit('accepted-' + str(s), dict(seed=s, private=h))
        self.log('accepted', seed=s)
        return True


class Consumers:
    """primary and supplement consumers of accept30.Receipt: one journal record each, no output elsewhere."""

    def __init__(self, journal, log):
        self.journal, self.log = journal, log
        self.taken = []

    def primary(self, scope, pin, model, passing, rows):
        need(not self.taken and (scope, model) == ('T1', 'NDPNet'))
        self.journal.commit('primary', dict(pin=pin, passing=list(passing), rows=[list(r) for r in rows]))
        self.taken.append('primary')
        self.log('primary', passing=len(passing))
        return True

    def supplement(self, text):
        need(self.taken == ['primary'] and type(text) is str)
        self.journal.commit('supplement', dict(tsv=text))
        self.taken.append('supplement')
        self.log('supplement')
        return True


class Fetch:
    """load_once for training30: each named calibration file read once from the bound directory, bytes only."""

    def __init__(self, directory, names, log):
        self.directory, self.names, self.log = Path(directory), set(names), log
        self.taken = []

    def __call__(self, name):
        need(name in self.names and name not in self.taken, 'training fetch')
        self.taken.append(name)
        p = self.directory / name
        need(p.resolve(strict=True) == p and p.is_file(), 'training file')
        raw = p.read_bytes()
        self.log('fetch', name=name, bytes=len(raw))
        return raw
