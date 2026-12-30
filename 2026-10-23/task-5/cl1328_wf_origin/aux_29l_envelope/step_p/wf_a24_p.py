"""A24, Wayformer WOMD. Only the existing pure Top-1 route. No path or sink.

The original holder must validate the batch and version, permissions, full
ordered menus, old error and F commitments, the key <-> shard map, support,
and old axis and draw material independently. Matching stamps do not prove
any of those facts. The holder alone owns the single-use transaction.
"""
from dataclasses import dataclass
from hashlib import sha256
from io import BytesIO
import re
from struct import unpack_from
from zipfile import ZipFile, ZIP_STORED

import numpy as np
import a24_m as m

need, same = m.need, m.same


@dataclass(frozen=True)
class Route:
    # Copied in order from the independently verified F projection.
    stamp: tuple                 # batch, model, version, seed, key, fold, menu_ref
    actions: tuple               # (original offset, kind, slot, candidate), S0 + R only
    window_id: str               # opaque original shard locator, stays with the holder
    shard_sha256: str            # pre-existing INDEX binding


def error_field(stamp, window, J):
    """Holder helper. J is the already bound single z[9][i][2] view, never z."""
    rows = m.physical('Wayformer', window)
    need(window.eligible and type(J) is np.ndarray and J.shape == (window.action_count,)
         and J.dtype.kind == 'f' and not J.flags.writeable, 'J-layout')
    v = J[np.asarray(rows, dtype=np.intp)]
    v.flags.writeable = False
    return m.Field(stamp, rows, 'error_mm', v)


def _member(raw, entry, shape, dtype):
    # Read only the NPY header. The immutable data area is a view on the same
    # checked bytes. Offsets include the writer's optional ZIP64 extra field.
    start = entry.header_offset
    need(start >= 0 and raw[start:start+4] == b'PK\x03\x04' and
         entry.compress_type == ZIP_STORED and entry.compress_size == entry.file_size
         and entry.flag_bits == 0, 'zip-layout')
    mark = start + 30
    k, extra = unpack_from('<HH', raw, start + 26)
    need(raw[mark:mark+k] == entry.filename.encode('ascii'), 'zip-name')
    p = mark + k + extra
    need(raw[p:p+8] == b'\x93NUMPY\x01\x00', 'npy-version')
    end = p + 10 + unpack_from('<H', raw, p + 8)[0]
    header = BytesIO(raw[p+8:end])
    dims, fortran, dt = np.lib.format.read_array_header_1_0(header)
    need(dims == shape and dt == np.dtype(dtype) and
         end + dt.itemsize * int(np.prod(shape)) == p + entry.file_size <= len(raw),
         'npy-layout')
    return np.ndarray(shape, dtype=dt, buffer=raw, offset=end, order='F' if fortran else 'C')


def _top(raw, pin, count, rows):
    need(type(raw) is bytes and sha256(raw).hexdigest() == pin, 'F-shard')
    with ZipFile(BytesIO(raw)) as z:
        need(z.namelist() == ['trajectory.npy', 'probability.npy', 'top1.npy'], 'F-members')
        top = _member(raw, z.getinfo('top1.npy'), (count,), '<i2')
        t = _member(raw, z.getinfo('trajectory.npy'), (count,6,60,5), '<f4')
        idx = np.asarray(rows, dtype=np.intp)
        j = top[idx]
        need(((0 <= j) & (j < 6)).all(), 'mode-index')
        # First maximum is a precondition verified by the original writer.
        return t[idx,j,:30,:2].astype(np.float64)


def _rows(h, scope, seed, holder):
    used = set()
    for w in scope.windows:
        if not w.eligible:
            yield m.Row(w)
            continue
        stamp = (h.batch, h.model, h.version, seed, w.key, w.fold, w.menu_ref)
        pos = m.physical('Wayformer', w)
        ref = holder.route(seed, w.key)
        need(type(ref) is Route and same(ref.stamp, stamp), 'F-source')
        need(all(type(v) is str and re.fullmatch('[0-9a-f]{64}', v)
                 for v in (ref.window_id, ref.shard_sha256)) and ref.window_id not in used,
             'F-reference')
        used.add(ref.window_id)
        # Never sort the projection or reconstruct the observed side from n,L.
        ordered = ((0,'S0',-1,-1),) + tuple(
            (1+w.occupied+(i-1)*w.outside+j, 'R', i, j)
            for i in range(1,w.occupied+1) for j in range(w.outside))
        need(same(ref.actions, ordered), 'physical-order')
        e = holder.take_error(seed, w.key)
        m._field(e, stamp, pos, 'error_mm')
        top = _top(holder.take_shard(seed, ref.window_id), ref.shard_sha256,
                   w.action_count, pos)
        yield m.Row(w, e, m.Field(stamp, pos, 'top1_m', top))


def _join(expected, source, scope, holder):
    # m.wayformer validates both headers, draw IDs, folds, support, physical
    # counts and denominator before advancing this generator even once.
    def packets():
        need(holder.bind_once(expected, source, scope) is True, 'unverified')
        prefix = sha256(memoryview(source.draws[:2000]).cast('B')).hexdigest()
        for seed, gate in zip(source.seeds, source.passed):
            need(same(holder.seed_binding(seed), (int(seed), gate, source.draw_ref, prefix)),
                 'original-seed-gate-draw')
        for seed, gate in zip(source.seeds, source.passed):
            yield seed, gate, _rows(source, scope, seed, holder)
    need(type(scope) is m.Scope and scope.route == 'top1' and
         same(source.passed, (True,)*3), 'WF-top1-only')
    return m.wayformer(expected, source, scope, packets())


def wayformer(expected, source, scope, holder):
    """Production dimensions. Only the original aggregate returns to the holder."""
    ws = scope.windows
    need((len(ws), sum(w.occupied for w in ws), sum(w.outside for w in ws),
          sum(w.action_count for w in ws)) == (5858,148468,96660,3150786), 'WF-counts')
    return _join(expected, source, scope, holder)
