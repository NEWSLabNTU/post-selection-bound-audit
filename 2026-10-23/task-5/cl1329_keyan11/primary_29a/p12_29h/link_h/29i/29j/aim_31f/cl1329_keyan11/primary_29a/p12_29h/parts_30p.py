"""P12 CPU scheduling. Only the upstream pre-read caller starts processes.

For preloaded workers the owner supplies a duplex Connection per worker, runs
worker(child) at the other end, uses attached(parents) and owns all waits.
The optional prestart helper is for a clean, import-safe spawn entry point.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from multiprocessing import get_context
from multiprocessing.connection import wait
import os

import numpy as np
from blocks_29g import Frozen, check, plane
import pool_parts
import bound30p as kernel


@dataclass(frozen=True)
class _Slice:
    """Only the numerical fields used by Frozen.draw and reduce.consume."""
    key: tuple
    positions: tuple
    b2: plane.Block
    b3: plane.Block
    v_upper: tuple
    draw = Frozen.draw


def _pack(f):
    # The only vectors encoded here are plane.frames(float64) originals.
    # Keep the original column identities/keep decisions, including signed zeros.
    # Scales, V bounds, solutions and certificates never pass through float.
    def raw(col):
        data = np.fromiter(col, dtype=np.float64, count=len(col))
        check(all(x == y for x, y in zip(col, data.tolist())), 'column-encoding')
        return data.tobytes()

    def spec(b):
        return b.free, b.names, b.keep, b.scales

    # blocks._one establishes exact prefix nesting before this projection.
    check(f.b2.y == f.b3.y, 'response')
    return (f.key, f.positions, f.v_upper, spec(f.b2), spec(f.b3),
            raw(f.b3.y), tuple(raw(c) for c in f.b3.columns))


def _unpack(packet):
    key, positions, upper, two, three, response, columns = packet
    n = len(positions)

    def original(data):
        return plane.frames(np.frombuffer(data, dtype=np.float64).reshape(n, 30, 2), n)

    y = original(response)
    cols = tuple(original(x) for x in columns)
    ones = (1,) * (n * 30)

    def problem(spec):
        free, names, keep, scales = spec
        original_cols = cols[:len(names)]
        x = tuple(tuple(v * scale for v in original_cols[k])
                  for k, scale in zip(keep, scales))
        return plane.Block(y, original_cols, free, names, ones, keep, scales, x)

    return _Slice(key, positions, problem(two), problem(three), upper)


def worker(ch):
    """Preload before read. No reader, cell, bank, draw schedule or file handles as input."""
    try:
        check(all(os.environ.get(k) == '1' for k in kernel.THREADS), 'threads')
        ch.send(os.getpid())
        block = active = width = None
        while True:
            msg = ch.recv()
            if msg is None:
                return
            if msg == ():
                block = active = width = None
                kernel.clear_cache()
                plane.inverse.cache_clear()
                plane.root.cache_clear()
                ch.send(())
                continue
            key, point, packet = msg
            del msg
            i, local = key
            if packet is not None:
                block = None
                kernel.clear_cache()
                plane.inverse.cache_clear()
                plane.root.cache_clear()
                width, payload = packet
                block = _unpack(payload)
                del payload
                del packet
                active = i
            check(active == i, 'block-order')
            # _part reconstructs both problems for consume, which independently
            # verifies points, scales and certificates before this call returns.
            part, paths = kernel._part(block, width, local, point)
            reply = (key, part, paths)
            check(kernel._small(reply), 'outbound-type')
            ch.send(reply)
            del reply, key, part, paths, point, local
    except BaseException:
        try:
            ch.send(None)
        except (EOFError, OSError):
            pass
        raise SystemExit(2) from None
    finally:
        ch.close()


_current = ContextVar('p12_cpu_team', default=None)


@contextmanager
def attached(channels):
    """Enter before reading. Caller owns the already loaded processes and wait status."""
    channels = tuple(channels)
    check(_current.get() is None and channels and len(set(channels)) == len(channels),
          'worker-group')
    peers = {ch: ch.recv() for ch in channels}
    check(all(type(pid) is int and pid > 0 for pid in peers.values())
          and len(set(peers.values())) == len(peers), 'worker-ready')
    token = _current.set(peers)
    try:
        yield
        for ch in channels:
            ch.send(None)
    finally:
        _current.reset(token)
        for ch in channels:
            ch.close()


@contextmanager
def prestart(workers):
    """Optional explicit pre-read setup; one runs inline. No lazy launch or respawn."""
    check(type(workers) is int and workers > 0 and _current.get() is None, 'workers')
    if workers == 1:
        yield
        return
    check(all(os.environ.get(k) == '1' for k in kernel.THREADS), 'threads')
    ctx = get_context('spawn')
    jobs = {}
    try:
        for _ in range(workers):
            parent, child = ctx.Pipe()
            proc = ctx.Process(target=worker, args=(child,))
            try:
                proc.start()
            except BaseException:
                parent.close()
                raise
            finally:
                child.close()
            jobs[parent] = proc
        with attached(jobs):
            yield
        for proc in jobs.values():
            proc.join()
            check(proc.exitcode == 0, 'worker-exit')
    finally:
        for ch, proc in jobs.items():
            ch.close()
            if proc.is_alive():
                proc.terminate()
            proc.join()
            proc.close()


def _phase(layout, keys, points, peers, resident, counts, *, original=None):
    """One outstanding distinct local vector per worker; only one block resident."""
    answers = {}
    if not peers:
        for key in keys:
            i, local = key
            point = None if points is None else points[i][0].point_weights
            part, paths = kernel._part(layout.blocks[i], len(layout.scenes), local, point,
                                       original=original)
            pool_parts._receive(layout, key, (key, part, paths), answers)
            counts[os.getpid()] += 1
    else:
        source = iter(keys)
        pending = {}
        packed = last = None
        while True:
            for ch in peers:
                if ch in pending:
                    continue
                key = next(source, None)
                if key is None:
                    break
                i = key[0]
                packet = None
                if resident.get(ch) != i:
                    if last != i:
                        packed = (len(layout.scenes), _pack(layout.blocks[i]))
                        last = i
                    packet = packed
                    resident[ch] = i
                point = None if points is None else points[i][0].point_weights
                pending[ch] = key
                ch.send((key, point, packet))
            if not pending:
                break
            for ch in wait(tuple(pending)):
                pool_parts._receive(layout, pending.pop(ch), ch.recv(), answers)
                counts[peers[ch]] += 1
    pool_parts._complete(answers, keys)
    return answers


def _scatter(layout, i, freqs, points, peers, resident, counts):
    """Group within this block only. Drop all local count keys before the next block."""
    f = layout.blocks[i]
    ones = (1,) * len(f.positions)
    groups = {}
    ordered = [None] * len(freqs)
    for j, c in enumerate(freqs):
        local = tuple(c[k] for k in f.positions)
        if local == ones:
            ordered[j] = points[i]
        else:
            groups.setdefault((i, local), []).append(j)
    replies = _phase(layout, groups.keys(), points, peers, resident, counts)
    for key, indices in groups.items():
        value = replies[key]
        for j in indices:
            ordered[j] = value
    check(all(x is not None for x in ordered), 'draw-order')
    return ordered


def resolve(layout, freqs, meter, *, original=None):
    """Each call owns its point weights and draw slots, even with a reused team."""
    peers = _current.get()
    counts = dict.fromkeys(peers.values() if peers else (os.getpid(),), 0)
    resident = {}
    keys = {(i, (1,) * len(f.positions)): None for i, f in enumerate(layout.blocks)}
    if original is None:
        replies = _phase(layout, keys.keys(), None, peers, resident, counts)
    else:
        # Only the owner holds V. Consume its point witnesses here once, without
        # sending V or directions or changing the original draw payload.
        counts.setdefault(os.getpid(), 0)
        try:
            replies = _phase(layout, keys.keys(), None, None, resident, counts,
                             original=original)
        finally:
            kernel.clear_cache()
    points = tuple(replies[k] for k in keys)
    ordered = tuple(_scatter(layout, i, freqs, points, peers, resident, counts)
                    for i in range(len(points)))
    if peers:
        for ch in peers:
            ch.send(())
        for ch in peers:
            check(ch.recv() == (), 'release-block')
    if meter is not None:
        meter.update(workers=counts, unique=sum(counts.values()), point_keys=len(points),
                     requests=len(points) * (1 + len(freqs)))
    return points, ordered
