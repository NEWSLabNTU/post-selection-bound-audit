"""W05 to W07. PC 28I in-memory arithmetic for synthetic inputs.

Import the original AW2, window_index and symbolic_w05 modules once and pass
them to Consumer. Partition labels, paper bindings, eligible seeds and the
original physical choices come from the caller. No default split, file access,
research reader, persistence, labels, model inference, issuer or claim of trust.
"""
from collections import namedtuple
from math import fsum
from threading import Lock

import numpy as np

Model = namedtuple("Model", "seed weight zero passed")
Frame = namedtuple("Frame", "ordinal recording_id window_id")
Context = namedtuple("Context", "group seed weight zero")
Target = namedtuple("Target", "group frame xy")
Tensor = namedtuple("Tensor", "trajectory probability top1")
Winner = namedtuple("Winner", "position physical")
Reference = namedtuple("Reference", "context frame physical s0 winner")
Chunk = namedtuple("Chunk", "context stamp keys tensor")
Parcel = namedtuple("Parcel", "context delivery chunks")
Seed = namedtuple("Seed", "context references parcels")

Loss = namedtuple("Loss", "top1 weighted minimum")
Action = namedtuple("Action", "entry mode loss gain")
Window = namedtuple("Window", "frame share_row k L actions baseline peak fixed hdel hdelall")
Part = namedtuple("Part", "route windows")
Computed = namedtuple("Computed", "context parts")
Average = namedtuple("Average", "selector seeds by_frame mean_peak mean_fixed")
Result = namedtuple("Result", "group seeds missing combined")


def need(ok, cause):
    if not ok:
        raise ValueError(cause)


def token(s):
    return type(s) is str and s.startswith("paper-") and len(s) > 6


def losses(x, xy, count, full):
    """Stored row order, first probability maximum, float64 ADE in mm."""
    need(type(x) is Tensor, "TENSOR")
    t, p, win = x
    dims = (60, 5) if full else (30, 2)
    for a, shape, dtype in ((t, (count, 6) + dims, np.float32),
                            (p, (count, 6), np.float32), (win, (count,), np.int16),
                            (xy, (30, 2), np.float64)):
        need(type(a) is np.ndarray and a.shape == shape and a.dtype == dtype, "SHAPE")
        need(np.isfinite(a).all(), "FINITE")
    prob = p.astype(np.float64)
    need(((prob >= 0) & (prob <= 1)).all() and
         np.allclose(prob.sum(1), 1, atol=1e-6, rtol=0), "WEIGHT")
    need(np.array_equal(prob.argmax(1), win), "TOP1")
    a = t[:, :, :30, :2].astype(np.float64)
    with np.errstate(invalid="raise", over="raise"):
        j = 1000 * np.linalg.norm(a - xy, axis=-1).mean(axis=-1)
        need(np.isfinite(j).all(), "LOSS")
        return tuple((int(m), Loss(float(row[m]), fsum(row * pr), float(row.min())))
                     for m, row, pr in zip(win, j, prob))


def delta(base, action):
    return Loss(*(a - b for a, b in zip(base, action)))


def mean(rows):
    return Loss(*(fsum(col) / len(rows) for col in zip(*rows)))


def peak(rows, kind):
    # Positive-part envelope for each loss separately. No argmax is substituted
    # into the independent fixed-action comparison.
    gains = [v.gain for v in rows if kind is None or v.entry.kind == kind]
    return Loss(*(max([0.0] + [g[i] for g in gains]) for i in range(3)))


def selectors(aw2, sy, parts):
    """Only a literal, disjoint cover. Arrival order is not a partition rule."""
    need(type(parts) is tuple and parts, "SPLIT")
    universe = tuple((m, i, x) for m in ("N1", "N1b", "N2")
                     for i, x in enumerate(aw2.METHODS[m]))
    assigned, names = set(), set()
    for label, pick in parts:
        need(token(label) and label not in names and type(pick) is tuple and pick, "SPLIT")
        names.add(label)
        for key in pick:
            need(any(sy.same(key, u) for u in universe), "SELECTOR")
            need(key not in assigned, "OVERLAP")
            assigned.add(key)
    need(assigned == set(universe), "UNCOVERED")
    return tuple(parts)


class Consumer:
    """A single paper plan. One attempt per group, no cached inputs or outputs.

    Each invocation receives only this group's data. Header, action and model
    alignment are checked in memory. This does not provide real inter-process
    exclusion, a source attestation or a trustworthy cross-read registry.
    """
    def __init__(self, *, aw2, index, symbolic, full, models, partition):
        self.a, self.i, self.s = aw2, index, symbolic
        self.groups = selectors(aw2, symbolic, partition)
        need(type(full) is tuple and full and all(type(v) is tuple and len(v) == 4
             for v in full), "ROSTER")
        seen, frames, previous = set(), [], None
        for k, (sid, wid, slots, outs) in enumerate(full):
            need(token(sid) and token(wid) and wid not in seen and
                 (previous is None or previous < sid.encode("utf8")), "ORDER")
            index.dimensions(slots, outs)
            previous = sid.encode("utf8")
            seen.add(wid)
            frames.append(Frame(k, sid, wid))
        need(type(models) is tuple and all(type(m) is Model and token(m.seed) and
             token(m.weight) and token(m.zero) and type(m.passed) is bool for m in models)
             and tuple(m.seed for m in models) == tuple(aw2.SEEDS)
             and len(set(m.weight for m in models)) == len(models)
             and len(set(m.zero for m in models)) == len(models), "MODEL")
        self.full, self.frames, self.models = full, tuple(frames), models
        self._used = set()
        self._lock = Lock()

    def consume(self, label, targets, packets):
        need(token(label) and label in dict(self.groups), "GROUP")
        with self._lock:
            need(label not in self._used, "SPENT")
            self._used.add(label)
        chosen = dict(self.groups)[label]
        active = tuple(Context(label, m.seed, m.weight, m.zero) for m in self.models if m.passed)
        missing = tuple(m.seed for m in self.models if not m.passed)
        need(type(packets) is tuple and all(type(p) is Seed for p in packets)
             and self.s.same(tuple(p.context for p in packets), active), "SEED_GATE")
        if not active:
            need(type(targets) is tuple and not targets, "CLOSED")
            return Result(label, (), missing, None)
        need(type(targets) is tuple and len(targets) == len(self.frames)
             and all(type(y) is Target and y.group == label and self.s.same(y.frame, fr)
                     for y, fr in zip(targets, self.frames)), "TARGET_ORDER")
        output = tuple(self._seed(ctx, chosen, targets, p) for ctx, p in zip(active, packets))
        combined = None if len(output) < 2 else tuple(
            self._pool(j, key, output) for j, key in enumerate(chosen))
        return Result(label, output, missing, combined)

    def _seed(self, ctx, chosen, targets, seed):
        s = self.s
        physical = any(key[0] == "N2" for key in chosen)
        need(type(seed.references) is tuple and len(seed.references) == len(targets), "REFERENCES")
        bases = []
        for frame, ref, y, (_, _, slots, outs) in zip(self.frames, seed.references, targets, self.full):
            need(type(ref) is Reference and s.same(ref.context, ctx)
                 and s.same(ref.frame, frame), "REFERENCE_BINDING")
            k, _ = self.i.dimensions(slots, outs)
            if physical:
                keys = tuple((r["kind"], r["slot"], r["candidate"], r["object_id"], r["candidate_id"])
                             for r in self.a._physical(slots, outs, k))
                need(s.same(ref.physical, keys), "CLEAN_MENU")
                w = ref.winner
                need(type(w) is Winner and type(w.position) is int and
                     0 <= w.position < len(keys) and s.same(keys[w.position], w.physical), "WINNER")
            else:
                need(ref.physical is None and ref.winner is None, "EXTRA_MENU")
            # Every route in this group uses the same clean reference identity.
            # Only q routes need clean S0 data. N2 has its own S0 for each amplitude.
            if any(key[0] != "N2" for key in chosen):
                bases.append(losses(ref.s0, y.xy, 1, True)[0][1])
            else:
                need(ref.s0 is None, "EXTRA_CLEAN")
                bases.append(None)
        need(type(seed.parcels) is tuple, "PARCELS")
        bound = {}
        for item in seed.parcels:
            need(type(item) is Parcel and s.same(item.context, ctx), "PARCEL_BINDING")
            d = item.delivery
            need(type(d) is s.Delivery and any(s.same(d.route, (ctx.seed,) + v)
                 for v in chosen), "OUTSIDE_GROUP")
            need(d.route not in bound, "DUPLICATE")
            bound[d.route] = item
        need(len(bound) == len(chosen), "INCOMPLETE")
        parts = tuple(self._part(ctx, bound[(ctx.seed,) + key], targets, bases, seed.references)
                      for key in chosen)
        return Computed(ctx, parts)

    def _part(self, ctx, item, targets, bases, refs):
        s = self.s
        route, raw, batches = item.delivery
        physical = route[1] == "N2"
        need(type(raw) is tuple and len(raw) == 5 and s.same(raw[:4], route), "SHARE")
        need(type(raw[4]) in (list, tuple) and all(type(r) is dict and set(r) ==
             {"window_id", "keys", "occupancy", "L", "n_angles", "batches"}
             for r in raw[4]), "FIELDS")
        index = self.i.paper_index(self.full, raw, self.a)
        visits = s.bind_batches(index, batches)
        need(type(item.chunks) is tuple and len(item.chunks) == len(batches), "CHUNKS")
        j, windows = 0, []
        for frame, (w, blocks), target, base, ref in zip(self.frames, visits, targets, bases, refs):
            need(s.same(frame, Frame(w.ordinal, w.recording_id, w.window_id)), "VISIT")
            records = []
            for block, entries in blocks:
                chunk = item.chunks[j]
                j += 1
                need(type(chunk) is Chunk and s.same(chunk.context, ctx), "CHUNK_SOURCE")
                need(s.same(chunk.stamp, block.stamp), "CHUNK_STAMP")
                need(s.same(chunk.keys, tuple(x.key for x in block.values)), "CHUNK_KEYS")
                scores = losses(chunk.tensor, target.xy, len(entries), physical)
                records.extend((entry, mode, loss) for entry, (mode, loss) in zip(entries, scores))
            if physical:
                need(s.same(tuple(r[0][1:] for r in records), ref.physical), "PHYSICAL")
                base = records[0][2]
            actions = tuple(Action(e, m, loss, delta(base, loss)) for e, m, loss in records)
            if physical:
                selected = actions[ref.winner.position]
                need(s.same(selected.entry[1:], ref.winner.physical), "WINNER")
                fixed, best = selected, peak(actions, "R")
                all_d = peak(actions, "D")
                allowed_d = all_d if w.L else Loss(0., 0., 0.)
            else:
                # Empty q menu has no observation. Zero is just the no-op
                # contribution to the full-support positive envelope.
                fixed = all_d = allowed_d = None
                best = peak(actions, None)
            windows.append(Window(frame, w.share_row, w.k, w.L, actions, base,
                                  best, fixed, allowed_d, all_d))
        need(j == len(item.chunks) and len(windows) == len(self.frames), "COVERAGE")
        return Part(route, tuple(windows))

    def _pool(self, j, key, seeds):
        # Matched full-support arithmetic, never average over raw actions or batches.
        rows = []
        for i, fr in enumerate(self.frames):
            ws = tuple(seed.parts[j].windows[i] for seed in seeds)
            need(all(w.frame == fr for w in ws), "ALIGN")
            fixed = mean(tuple(w.fixed.gain for w in ws)) if key[0] == "N2" else None
            rows.append((fr, mean(tuple(w.peak for w in ws)), fixed))
        return Average(key, tuple(p.context.seed for p in seeds), tuple(rows),
                       mean(tuple(x[1] for x in rows)),
                       mean(tuple(x[2] for x in rows)) if key[0] == "N2" else None)
