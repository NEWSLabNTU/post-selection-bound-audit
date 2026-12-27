"""A made-up set of the real size and in the real file format whose shards and history files never exist on disk. Test only.
Guarantees: the same root, n and seeds give the same bytes in every process of one machine (one numpy, one CPU type); menus, histories,
truth and annotations are the same for the three seeds; with n = 5858 the totals of the study are met exactly (3,150,786 actions, 148,468
order rows, 3,247 windows with candidates, 1,084 with more than 32, one with 7,441 actions); a smaller n is the first n of these windows.
get() has the signature of ledger41.Files.get and refuses a digest that differs. y starts from the constant velocity of the stored
history and leaves it by about 2.4 m on average; the paths miss y by a heavy-tailed error with a common forward bias.
Not guaranteed: that any number means anything, or the same bytes under another numpy or CPU. Members start at multiples of 64 bytes
(padding in the zip extra field), which np.savez does not do; np.load reads them the same way.
Steps: prepare('shared', part, of) for every part, seal('shared', of), then the same with each seed; of = 1 seals by itself. They write
index/ (digests; CRC-32 of the large members, which get() then need not compute) and the small files: about 100 MB with n = 5858.
Usage: generated41.py prepare <root> <n> shared|<seed> [<part> <of>]   or   seal <root> <n> shared|<seed> <of>
code/ must be on PYTHONPATH (store41, fit29)."""
import hashlib
import io
import json
import math
import os
import struct
import sys
import time
import zlib
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

from fit29 import cl247_core
from store41 import digest, need, sha, wire

SEEDS = (20261006, 20261007, 20261008)
WINDOWS, ACTIONS, ORDERS, WITH, MORE = 5858, 3150786, 148468, 3247, 1084
EXTRA = 9                                                # scenes of the stage list outside the roster
FIRST = ((31, 29), (31, 0), (0, 0), (1, 0), (31, 33), (31, 1), (31, 2), (31, 16), (31, 40), (31, 17))
LARGEST = 2929                                           # place of the window with 239 candidates
ARMS = {'F': 'formal', 'C': 'certificate', 'O': 'formal', 'O_CERT': 'certificate'}
T = .1 * np.arange(1, 31)
S = (T / 3)[:, None]
TAU = .1 * (np.arange(21) - 20)
FRAME = dict(origin='target at the anchor', axis='target heading', unit='m', rate_hz=10, past=21, future=30, kind='made-up')
BIG = ('traj', 'kept_traj', 'w_map_polylines')           # members whose CRC-32 is kept in the index
CUTS = [.05, .33, 1.4, 3.2, 5., 10.6, 16.2, 21.8, 27.4]
H = lambda *x: sha(wire(['made-up', *x]))
compact = lambda x: json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)
quoted = lambda x: '["' + '","'.join(x) + '"]' if len(x) else '[]'
shard_name = lambda sid: 'w/' + hashlib.sha256(sid.encode()).hexdigest()[:24] + '.npz'


def moved_to(total, x, lo, hi):
    """x changed by single steps inside [lo, hi] until its sum is total."""
    while d := total - int(x.sum()):
        free = np.flatnonzero(x < hi if d > 0 else x > lo)[:abs(d)]
        need(len(free), 'made_up_shapes')
        x[free] += 1 if d > 0 else -1
    return x


def shapes():
    """Neighbours and outside candidates of the 5,858 windows (counts of report CL667)."""
    r = np.random.default_rng([5, 0, 1])
    L = np.r_[33 + np.minimum(199, r.exponential(29, MORE).astype(int)), 1 + r.binomial(31, r.beta(1.1, 1.5, WITH - MORE))]
    L[0] = 239
    lo, hi = np.r_[239, np.full(MORE - 1, 33), np.full(WITH - MORE, 1)], np.r_[239, np.full(MORE - 1, 232), np.full(WITH - MORE, 32)]
    L = moved_to((ACTIONS - WINDOWS - ORDERS) // 31, L, lo, hi)
    m = np.minimum(31, (32 * r.random(WINDOWS - WITH) ** .7).astype(int))
    m = moved_to(ORDERS - 31 * WITH, m, 0, 31)
    both = np.column_stack([np.r_[np.full(WITH, 31), m], np.r_[L, 0 * m]])[r.permutation(WINDOWS)]
    for k, want in [*enumerate(FIRST), (LARGEST, (31, 239))]:
        j = k + int(np.flatnonzero((both[k:] == want).all(1))[0]) if k != LARGEST else int(np.flatnonzero((both == want).all(1))[0])
        both[[k, j]] = both[[j, k]]
    return both.T


@lru_cache(4096)
def npy(dtype, shape):
    b = io.BytesIO()
    np.lib.format.write_array_header_1_0(b, dict(descr=np.lib.format.dtype_to_descr(np.dtype(dtype)), fortran_order=False, shape=shape))
    return b.getvalue()


class Npz:
    """A stored zip of .npy members laid out first and then filled in place through .view[name]; nothing is copied."""

    def __init__(self, members):
        self.at, pos = [], 0
        for name, dtype, shape in members:
            head, name_ = npy(dtype, shape), (name + '.npy').encode()
            pad = -(pos + 30 + len(name_)) % 64
            pad += 64 * (0 < pad < 4)
            data = pos + 30 + len(name_) + pad
            size = len(head) + np.dtype(dtype).itemsize * math.prod(shape)
            self.at.append((name, name_, pos, pad, data, size, head, dtype, shape))
            pos = data + size
        self.end = pos
        self.io = io.BytesIO(bytes(pos + sum(46 + len(a[1]) for a in self.at) + 22))
        self.buf = self.io.getbuffer()
        self.view = {name: np.frombuffer(self.buf, dtype, math.prod(shape), data + len(head)).reshape(shape)
                     for name, _, _, _, data, _, head, dtype, shape in self.at}

    def close(self, known=()):
        """The bytes, and the CRC-32 of the large members. known: these from an earlier run; the digest of the whole tells if they are wrong."""
        self.view, b, pos, kept, left = None, self.buf, self.end, [], list(known)
        for name, name_, start, pad, data, size, head, *_ in self.at:
            b[data:data + len(head)] = head
            crc = left.pop(0) if name in BIG and left else zlib.crc32(b[data:data + size])
            if name in BIG:
                kept.append(crc)
            same = struct.pack('<5H3L2H', 20, 0, 0, 0, 33, crc, size, size, len(name_), pad)
            b[start:data] = b'PK\3\4' + same + name_ + (struct.pack('<2H', 0xD935, pad - 4) + bytes(pad - 4) if pad else b'')
            entry = b'PK\1\2' + struct.pack('<H', 20) + same[:-2] + struct.pack('<4H2L', 0, 0, 0, 0, 0, start) + name_
            b[pos:pos + len(entry)] = entry
            pos += len(entry)
        n = len(self.at)
        b[pos:] = b'PK\5\6' + struct.pack('<4H2LH', 0, 0, n, n, pos - self.end, self.end, 0)
        del b
        self.buf = None
        return self.io.getvalue(), kept


def constant_velocity(xy, seen):
    """The gate's rule, else the one of item 12b, else none."""
    for j in range(20, 0, -1):
        if seen[j] and seen[j - 1]:
            return xy[20] + (xy[j] - xy[j - 1]) / .1 * T[:, None]
    return cl247_core.cv_pred(xy, seen)


def put(path, data):
    for p in [*reversed(path.parent.parents), path.parent]:
        if not p.exists():
            p.mkdir(mode=0o700, exist_ok=True)
    new = path.with_name('%s.%d.tmp' % (path.name, os.getpid()))
    fd = os.open(new, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, 'O_BINARY', 0), 0o600)
    with os.fdopen(fd, 'wb') as f:
        f.write(data)
    os.replace(new, path)
    return sha(data)


class Generated:
    def __init__(self, root, seeds=SEEDS, n=WINDOWS):
        need(0 < n <= WINDOWS and set(seeds) <= set(SEEDS), 'made_up_size')
        self.root, self.seeds, self.n = Path(root), tuple(seeds), n
        m, L = shapes()
        self.m, self.L = (x[:n].tolist() + [f] * EXTRA for x, f in ((m, 4), (L, 0)))      # the extra scenes stand behind the roster
        self.actions = [1 + a + a * b for a, b in zip(self.m, self.L)]
        self.counts = [n, sum(self.actions[:n]), sum(self.m[:n])]
        out = np.sort(np.random.default_rng([5, 0, 2]).choice(n + EXTRA, EXTRA, replace=False))
        self.origin = [*np.setdiff1d(np.arange(n + EXTRA), out).tolist(), *out.tolist()]
        self.ids = [hashlib.sha256(b'made-up scene %d' % j).hexdigest()[:16] for j in self.origin]
        self.place = {shard_name(s)[2:]: i for i, s in enumerate(self.ids[:n])}
        self.map = np.random.default_rng([5, 0, 3]).normal(scale=20, size=(768, 20, 29)).astype(np.float32)
        self.files = self.bytes = 0
        self.last, self.sealed = {}, {}

    def one(self, name, make, *key):
        """The last value of this name: F and O, C and O_CERT of a window follow each other."""
        if self.last.get(name, (None,))[0] != key:
            self.last[name] = (key, make(*key))
        return self.last[name][1]

    # ---------------------------------------------------------------------------------------- one scene, the same for all seeds
    def scene(self, i):
        return self.one('scene', self._scene, i)

    def _scene(self, i):
        w, m, L = np.random.default_rng([5, i, 3]), self.m[i], self.L[i]
        k = m + L
        names = [str(x) for x in w.choice(4000, 1 + k, replace=False).tolist()]
        pick = m + w.permutation(L)                      # candidates are not in the order of distance
        start = np.where(w.random(k) < .55, 0, w.integers(0, 20, k))
        seen = (np.arange(21) >= start[:, None]) & (w.random((k, 21)) > .03)
        seen[:, 20] = w.random(k) < .97
        seen[~seen.any(1), 20] = True
        dist, turn = np.sort(2 + w.exponential(25, k)), w.uniform(-np.pi, np.pi, k)
        kind = np.searchsorted([.92, .985], w.random(k))
        ego, u = np.ones(21, bool), w.random()
        if u < .05 or i in (4, 6):
            ego[:20] = w.random(20) < .4
        if u < .002 or i == 3:
            ego[:20] = False                             # no constant velocity at all
        if i in (4, 6):
            ego[17:20] = (False, True, False) if i == 4 else (True, True, False)       # 4: frames 18 and 20, the two rules disagree
        if i == 4:
            ego[:18] = False
        v = float(w.choice([0., w.uniform(0, .5), w.uniform(.5, 5), w.uniform(5, 33)], p=[.1, .15, .25, .5]))
        a = float(w.normal())
        track = np.column_stack([v * TAU + .5 * a * TAU ** 2, .01 * w.normal(size=21)]).astype(np.float32)
        cv = constant_velocity(track.astype(np.float64), ego)
        away = np.column_stack([2 * w.normal() * S[:, 0] + .5 * a * T ** 2, w.choice([-1, 1]) * (5 + w.normal()) * S[:, 0] ** 2])
        y = ((np.column_stack([v * T, 0 * T]) if cv is None else cv) + away).astype(np.float32).astype(np.float64)
        frames = seen.sum(1).tolist()
        objects = [dict(track_id=names[1 + j], rank=1 + j, history_valid_frames=frames[j], current_valid=bool(seen[j, 20]),
                        current_distance=round(float(dist[j]), 3) if seen[j, 20] else None, object_type=('VEHICLE', 'PEDESTRIAN', 'CYCLIST')[kind[j]])
                   for j in range(k)]
        chosen = sorted({o['track_id'] for o in objects if w.random() < .35}) if w.random() < .95 else None
        z = NS(i=i, sid=self.ids[i], m=m, L=L, slots=names[:m + 1] + [None] * (31 - m), outs=[names[1 + j] for j in pick], pick=pick,
               seen=np.r_[ego[None], seen], track=track, v=v, a=a, dist=dist, turn=turn, kind=kind, y=y, chosen=chosen, w=w,
               world=w.normal(scale=1e3, size=10).astype(np.float32), centre=w.normal(scale=1e3, size=3).astype(np.float32),
               number=int(w.integers(0, 128)), digests=w.bytes(32 * (self.actions[i] + m)).hex())
        z.stage = dict(superset_index=self.origin[i], scenario_id=z.sid, sdc_id=names[0], N=k, context=objects[:14], outside=objects[14:])
        z.meta = dict(window_id=z.sid, target_id=names[0], slot_ids=z.slots, cand_ids=z.outs, center_objects_type=1, dataset_name='womd',
                      frame=FRAME, noise_window_index=i)
        z.fixed = sha(z.world.tobytes() + z.centre.tobytes() + struct.pack('<q', z.number))
        return z

    def history(self, i, known=()):
        """The input file of a window, 14 members as recorded."""
        z = self.scene(i)
        r = np.random.default_rng([5, i, 4])
        k, m, L = z.m + z.L, z.m, z.L
        f = np.zeros((1 + k, 21, 39), np.float32)
        speed = r.normal(scale=4, size=(k, 2))
        f[0, :, :2] = z.track
        f[1:, :, :2] = (z.dist[:, None] * np.column_stack([np.cos(z.turn), np.sin(z.turn)]))[:, None] + speed[:, None] * TAU[:, None]
        f[:, :, 3:6] = (4.5, 2, 1.6)
        f[np.arange(1 + k), :, 6 + np.r_[0, z.kind]] = 1
        f[0, :, 9:11] = 1
        f[:, :, 11:32] = np.eye(21)
        f[:, :, 32] = TAU
        way = np.r_[0, np.arctan2(speed[:, 1], speed[:, 0])]
        f[:, :, 33], f[:, :, 34] = np.sin(way)[:, None], np.cos(way)[:, None]
        f[1:, :, 35:37] = speed[:, None]
        f[0, :, 35], f[0, :, 37] = z.v, z.a
        f *= z.seen[:, :, None]
        last = f[np.arange(1 + k), 20 - z.seen[:, ::-1].argmax(1), :3]
        out = Npz([('s0_obj_trajs', '<f4', (32, 21, 39)), ('s0_obj_trajs_mask', '|b1', (32, 21)), ('s0_obj_trajs_pos', '<f4', (32, 21, 3)),
                   ('s0_obj_trajs_last_pos', '<f4', (32, 3)), ('cand_obj_trajs', '<f4', (L, 21, 39)), ('cand_obj_trajs_mask', '|b1', (L, 21)),
                   ('cand_obj_trajs_pos', '<f4', (L, 21, 3)), ('cand_obj_trajs_last_pos', '<f4', (L, 3)), ('w_map_polylines', '<f4', (768, 20, 29)),
                   ('w_map_polylines_mask', '|b1', (768, 20)), ('w_map_polylines_center', '<f4', (768, 3)), ('w_track_index_to_predict', '<i8', ()),
                   ('w_center_objects_world', '<f4', (10,)), ('w_map_center', '<f4', (3,))])
        x = out.view
        for name, rows, part in (('s0_', slice(m + 1), slice(m + 1)), ('cand_', slice(None), 1 + z.pick)):
            x[name + 'obj_trajs'][rows] = f[part]
            x[name + 'obj_trajs_mask'][rows] = z.seen[part]
            x[name + 'obj_trajs_pos'][rows] = f[part, :, :3]
            x[name + 'obj_trajs_last_pos'][rows] = last[part]
        np.multiply(self.map, np.float32(r.uniform(.5, 2)), out=x['w_map_polylines'])
        x['w_map_polylines_mask'][:] = np.arange(768)[:, None] < r.integers(200, 768)
        x['w_map_polylines_center'][:] = self.map[:, 0, :3]
        self.world(z, x)
        del x
        return out.close(known)

    @staticmethod
    def world(z, x):
        x['w_center_objects_world'][:], x['w_map_center'][:], x['w_track_index_to_predict'][()] = z.world, z.centre, z.number

    # ---------------------------------------------------------------------------------------- one window of one seed
    def paths(self, seed, i):
        return self.one('paths', self._paths, seed, i)

    def _paths(self, seed, i):
        """Every path = one of 64 paths of S0 + one displacement of the input, in float32; so 64 paths need no wider temporary."""
        z, r, na = self.scene(i), np.random.default_rng([seed, i, 2]), self.actions[i]
        tail = math.exp(.8 * r.normal())
        base = z.y + (tail * r.normal(size=(64, 1, 2)) + [.3 + .015 * z.v, 0]) * S + .01 * r.normal(size=(64, 30, 2))
        slot = np.r_[0, 1:z.m + 1, np.repeat(np.arange(1, z.m + 1), z.L)]
        cand = np.r_[np.full(1 + z.m, -1), np.tile(np.arange(z.L), z.m)]
        size = .3 * r.normal(size=33)[slot] + .3 * r.normal(size=z.L + 1)[cand] * (cand >= 0)
        still = r.random() < .3                          # nothing moves: exact ties
        move = (size[:, None, None] * r.normal(size=(na, 1, 2)) * [1, .4] * S + .1 * r.normal(size=(na, 1, 2)) * (S - S ** 2)) * (not still)
        move[0] = 0
        lead = int(r.integers(64))
        leads = np.where(r.random(na) < .1, r.integers(64, size=na), lead)
        leads[0] = lead
        p, keep = self.offers(r, na, lead, leads)
        return NS(base=base.astype(np.float32), move=move.astype(np.float32), lead=lead, p=p, keep=keep, slot=slot, cand=cand)

    @staticmethod
    def offers(r, na, lead, leads):
        """64 probabilities and the retained six of every input. The winner is nearly always one of the six, always so for S0."""
        p = r.random((na, 64), np.float32) * np.float32(.019) + np.float32(.001)
        rows = np.arange(na)
        p[rows, leads] = .3 + r.random(na)
        tie = 1 + np.flatnonzero(r.random(max(na - 1, 0)) < .001)
        p[tie, (leads[tie] + 1) % 64] = p[tie, leads[tie]]
        p /= p.sum(1)[:, None]
        others = (lead + 1 + r.choice(63, 5, replace=False)) % 64
        keep = np.tile(np.r_[lead, others], (na, 1))
        new = np.where((leads != lead) & (r.random(na) < .95), leads, np.where(r.random(na) < .2, r.integers(64, size=na), lead))
        new[:1] = lead
        j = np.flatnonzero(~(keep == new[:, None]).any(1))
        keep[j, 3] = new[j]
        return p, r.permuted(keep, axis=1).astype(np.int64)

    def posts(self, i, order):
        return self.one('posts', self._posts, i, order)

    def _posts(self, i, order):
        """JSON of the 32 places after each action, and of their digests."""
        z = self.scene(i)
        q = [compact(s) for s in z.slots]
        if order:
            t = ['[' + ','.join(q[:o] + q[o + 1:z.m + 1] + q[o:o + 1] + q[z.m + 1:]) + ']' for o in range(1, z.m + 1)]
        else:
            heads, tails = ['[' + ','.join(q[:o] + q[o + 1:]) + ',' for o in range(1, z.m + 1)], ['"' + c + '"]' for c in z.outs]
            t = ['[' + ','.join(q) + ']'] + [h + 'null]' for h in heads] + [h + c for h in heads for c in tails]
        return '[' + ','.join(t) + ']', quoted([hashlib.sha256(x.encode()).hexdigest() for x in t])

    def shard(self, seed, arm, i, known=()):
        """One prediction file, the members and side_json keys as recorded; order shards with order_object_ids."""
        z, a, order, role, na = self.scene(i), self.paths(seed, i), arm[0] == 'O', ARMS[arm], self.actions[i]
        base, move, p, keep, slot, cand = a.base, a.move, a.p, a.keep, a.slot, a.cand
        if order:
            na, r = z.m, np.random.default_rng([seed, i, 5])
            slot, cand = np.arange(1, na + 1), np.full(na, -1)
            move = (.1 * r.normal(size=(na, 1, 2)) * S).astype(np.float32)
            move[-1:] = 0                                # the last object is moved to where it is
            p, keep = self.offers(r, na, a.lead, np.full(na, a.lead))
        if role == 'certificate':                        # another batch size: differences of about 2 mm
            r = np.random.default_rng([seed, i, 6 + order])
            base = base + np.float32(.002) * r.standard_normal((64, 30, 2), np.float32)
            move = move + np.float32(.002) * r.standard_normal((na, 30, 2), np.float32)
            p = p * (1 + np.float32(.001) * r.random((na, 64), np.float32))
            p /= p.sum(1)[:, None]
        text, hashes = self.posts(i, order)
        d, whole = z.digests, self.actions[i]
        tensors = [d[k:k + 64] for k in range(0, 64 * na, 64)]
        if order:
            tensors = [d[k:k + 64] for k in range(64 * whole, 64 * (whole + na - 1), 64)] + [d[:64]] if na else []
        groups = [1] * na if role == 'certificate' else [na] * (na > 0) if order else [min(128, na - k) for k in range(0, na, 128)]
        side = {k: compact(v) for k, v in dict(z.meta, seed=seed, packing=role, n_actions=na, batches=groups, input_sha256=self.input(i),
                                               checkpoint_sha256=H(seed, 'checkpoint'), fixed_window_fields_sha256=z.fixed).items()}
        side.update(post_ids=text, post_ids_sha256=hashes, tensor_sha256=quoted(tensors))
        if order:
            side['order_object_ids'] = compact(z.slots[1:na + 1])
        side = ('{' + ','.join('"%s":%s' % (k, side[k]) for k in sorted(side)) + '}').encode()
        out = Npz([('side_json', '|u1', (len(side),)), ('traj', '<f4', (na, 64, 30, 2)), ('probs', '<f4', (na, 64)), ('kept_ids', '<i8', (na, 6)),
                   ('kept_traj', '<f4', (na, 6, 30, 2)), ('top1', '<i2', (na,)), ('a_type', '|i1', (na,)), ('o_slot', '<i2', (na,)),
                   ('i_index', '<i4', (na,)), ('w_center_objects_world', '<f4', (10,)), ('w_map_center', '<f4', (3,)), ('w_track_index_to_predict', '<i8', ())])
        x = out.view
        x['side_json'][:] = np.frombuffer(side, np.uint8)
        q = x['traj'].reshape(na * 64, 60)
        np.add(base.reshape(1, 64, 60), move.reshape(na, 1, 60), out=q.reshape(na, 64, 60))
        np.take(q, (64 * np.arange(na)[:, None] + keep).ravel(), axis=0, out=x['kept_traj'].reshape(na * 6, 60), mode='clip')
        x['probs'][:], x['kept_ids'][:], x['top1'][:] = p, keep, p.argmax(1)
        x['a_type'][:] = 3 if order else (slot > 0).astype(int) + (cand >= 0)
        x['o_slot'][:], x['i_index'][:] = np.where(slot > 0, slot, -1), cand
        self.world(z, x)
        del x, q
        return out.close(known)

    # ---------------------------------------------------------------------------------------- the interface of ledger41.Files
    def index(self, what):
        if what not in self.sealed:
            try:
                x = json.loads((self.root / 'index' / ('%s.json' % what)).read_bytes())
            except FileNotFoundError:
                x = None
            need(x and x['n'] == self.n, 'made_up_set_not_prepared')
            self.sealed[what] = x
        return self.sealed[what]

    def input(self, i):
        return self.index('shared')['rows'][i][0]

    def get(self, path, pin):
        need(digest(pin), 'file_pin')
        try:
            rel = Path(path).relative_to(self.root).parts
        except ValueError:
            need(False, 'outside_made_up_root')
        i = self.place.get(rel[-1]) if len(rel) > 1 and rel[-2] == 'w' else None
        if i is not None and rel[:-2] == ('inputs',):
            data = self.history(i, self.index('shared')['rows'][i][1:])[0]
        elif i is not None and rel[0] == 'ledgers' and len(rel) == 5 and rel[2] in ARMS and rel[1] in map(str, self.seeds):
            data = self.shard(int(rel[1]), rel[2], i, self.index(rel[1])['rows'][rel[2]][i][1:])[0]
        else:
            need('w' not in rel, 'no_such_file')
            data = self.root.joinpath(*rel).read_bytes()
        need(sha(data) == pin, 'file_digest')
        self.files += 1
        self.bytes += len(data)
        return data

    # ---------------------------------------------------------------------------------------- the step before
    def prepare(self, what, part=0, of=1):
        """Digests of one part of the files of 'shared' or of a seed. Parts hold about the same number of actions."""
        need(0 <= part < of and (what == 'shared' or int(what) in self.seeds), 'made_up_part')
        size = np.argsort([-x for x in self.actions[:self.n]], kind='stable')
        mine = np.sort(size[part::of]).tolist()
        make = (lambda i, arm: self.history(i)) if what == 'shared' else (lambda i, arm: self.shard(int(what), arm, i))
        rows = {arm: [] for arm in (('w',) if what == 'shared' else ARMS)}
        for i in mine:
            for arm in rows:
                data, crc = make(i, arm)
                rows[arm].append([i, sha(data), *crc])
        put(self.root / 'index' / ('%s.%d-%d.json' % (what, part, of)), wire(dict(n=self.n, rows=rows)))
        if of == 1:
            self.seal(what, 1)
        return len(mine)

    def seal(self, what, of):
        """Join the parts, write the small files, then the index that get() and entries() need."""
        parts = [json.loads((self.root / 'index' / ('%s.%d-%d.json' % (what, k, of))).read_bytes()) for k in range(of)]
        need(all(p['n'] == self.n for p in parts), 'made_up_size')
        rows = {arm: sorted(r for p in parts for r in p['rows'][arm]) for arm in parts[0]['rows']}
        need(all([r[0] for r in x] == list(range(self.n)) for x in rows.values()), 'made_up_part')
        rows = {arm: [r[1:] for r in x] for arm, x in rows.items()}
        if what == 'shared':
            files = self.shared_files(rows['w'])
            rows = rows['w']
        else:
            files = self.seed_files(int(what), rows)
        pins = {name: put(self.root / name, data) for name, data in files}
        put(self.root / 'index' / ('%s.json' % what), wire(dict(n=self.n, rows=rows, files=pins)))
        self.sealed.pop(str(what), None)

    def shared_files(self, rows):
        n, scenes = self.n, []
        windows, chosen, ys, marks, stage = [], [], [], {}, [None] * (n + EXTRA)
        for i in range(n + EXTRA):
            z = self._scene(i)
            stage[self.origin[i]] = wire(z.stage)
            if i >= n:
                continue
            na = self.actions[i]
            windows.append(dict(file=shard_name(z.sid), meta=z.meta, sha256=rows[i][0]))
            chosen.append(dict(window_id=z.sid, superset_index=self.origin[i], npz_sha256=rows[i][0], n_actions=na, n_valid=1 + z.m, L_mtr=z.L,
                               formal_batches=[min(128, na - k) for k in range(0, na, 128)], n1_tries=1, noise_window_index=i))
            ys.append(z.y)
            if z.chosen is not None:
                marks[z.sid] = dict(selected=z.chosen, unresolved=int(i % 97 == 5))
        yield 'inputs/INPUT.json', wire(dict(version='mtr-history-membership-1', producer='made-up', windows=windows))
        yield 'inputs/SELECTION.json', wire(dict(
            formal_action_target=self.counts[1], prefix_actions=self.counts[1], prefix_n1_tries=n, prefix_tail_batches=0, prefix_windows=n,
            prefix_windows_with_candidates=sum(x > 0 for x in self.L[:n]), rule='all windows', skipped_in_prefix=0, windows=chosen))
        yield 'inputs/stage.jsonl', b''.join(stage)
        out = Npz([('ids', '<U16', (n,)), ('y', '<f8', (n, 30, 2)), ('valid', '|b1', (n, 30))])
        out.view['ids'][:], out.view['y'][:], out.view['valid'][:] = self.ids[:n], ys, True
        truth, marks = out.close()[0], wire(marks)
        for s in SEEDS:                                  # one pair per seed, as labels41.MadeUp takes them, with the same bytes
            yield 'labels/%d.npz' % s, truth
            yield 'labels/%d_annotations.json' % s, marks

    def seed_files(self, seed, rows):
        n, shared = self.n, self.index('shared')['files']
        names = [k + '_sha256' for k in ('anchors', 'entry', 'mtr_source', 'nms_source', 'run_config')]
        model = dict(seed=seed, epoch=40, checkpoint='made-up/%d.pth' % seed, checkpoint_sha256=H(seed, 'checkpoint'), matmul_precision='highest',
                     run_identity='made-up-mtr-womd-s%d' % seed, **{k: H(seed, k) for k in names})
        done = {}
        for arm, role in ARMS.items():
            order, at = arm[0] == 'O', 'ledgers/%d/%s/' % (seed, arm)
            code = {k: H(k, order) for k in ('downstream.py', 'editor.py', 'entry.py', 'mtr_adapter.py')}
            each = self.m[:n] if order else self.actions[:n]
            head = dict(version='mtr-query-ledger-1', packing=role, batch_size=1 if role == 'certificate' else 128, model=model, frame=FRAME,
                        cache_header_sha256=shared['inputs/INPUT.json'], window_order=self.ids[:n], code=code, input_producer='made-up',
                        scientific_ledger=False)
            run = dict(model=model, launch_code=code, training_entry=H(seed, 'entry'), training_record=H(seed, 'record'), started_utc='made-up',
                       input_sha256=shared['inputs/INPUT.json'], selection_sha256=shared['inputs/SELECTION.json'], s4b=dict(verdict='pass'))
            if order:
                head.update(ledger='order comparison', action_types={'3': 'occupied context object moved to last occupied slot'})
                run.update(host='made-up', host_check=H(seed, arm), resumed_with_windows=0, certificate_of=done.get('O'))
            else:
                run.update(bound_formal_pins=done.get('F'))
            read = dict(labels_read=False, model=model, packing=role, windows=[dict(
                window_id=s, actions=k, batches=[1] * k if role == 'certificate' else [min(128, k - j) for j in range(0, k, 128)])
                for s, k in zip(self.ids, each)])
            files = {'HEADER.json': wire(head), 'RUN_IDENTITY.json': wire(run), 'READBACK.json': wire(read), 'LEDGER.jsonl': b''.join(
                wire(dict(window_id=s, file=shard_name(s), sha256=r[0], n_actions=k)) for s, r, k in zip(self.ids, rows[arm], each))}
            if (seed, arm) == (20261007, 'C'):
                del files['READBACK.json']               # as in the study
            done[arm] = {k: sha(v) for k, v in files.items()}
            yield from ((at + k, v) for k, v in files.items())
        values = np.zeros((10, 30, 2))
        values[:, :, 0] = (.25 + .04 * np.arange(10)[:, None] + .001 * (seed % 10)) * S[:, 0]
        yield 'tables/%d.json' % seed, wire(dict(cuts=CUTS, values=values.tolist()))

    def entries(self):
        """What a made-up release names; the same keys as makeup41.build()."""
        at = lambda what, name: dict(path=str(self.root / name), sha256=self.index(what)['files'][name])
        inputs = dict({k: at('shared', 'inputs/' + v) for k, v in dict(input='INPUT.json', selection='SELECTION.json', stage='stage.jsonl').items()},
                      npz_root=str(self.root / 'inputs'))
        ledgers = {}
        for s in map(str, self.seeds):
            ledgers[s] = dict(checkpoint_sha256=H(int(s), 'checkpoint'))
            for arm in ARMS:
                pre = 'ledgers/%s/%s/' % (s, arm)
                pins = {k[len(pre):]: v for k, v in self.index(s)['files'].items() if k.startswith(pre)}
                ledgers[s][arm] = {'root': str(self.root / pre), 'pins': pins, 'closed' if arm[0] == 'O' else 'receipt': H(s, arm, pins)}
        return dict(inputs=inputs, ledgers=ledgers, counts=list(self.counts),
                    tables={str(s): dict(kind='made-up', fit=at(str(s), 'tables/%d.json' % s)) for s in self.seeds},
                    labels=dict(kind='made-up', seeds={str(s): dict(truth=at('shared', 'labels/%d.npz' % s),
                                                                    annotations=at('shared', 'labels/%d_annotations.json' % s)) for s in self.seeds}))


if __name__ == '__main__':
    step, root, n, what, *k = sys.argv[1:]
    t0, g = time.time(), Generated(root, n=int(n))
    done = g.prepare(what, *map(int, k)) if step == 'prepare' else g.seal(what, *map(int, k))
    print('%s %s %s %s %.0f s' % (step, what, k, done, time.time() - t0), flush=True)
