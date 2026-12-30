"""WF 29L single-cell adapter for an already authorised, immutable byte stream.

No opener, whole-object deserializer, identity projection, gate issuer or sink.
The holder must authenticate the writer, original commitment per seed, ordered
axis, column rights and this one dispatch before allowing the first take.
"""
from hashlib import sha256
import json
import math
import re
import struct
import numpy as np
import request_wf29l as request

N = 5858
ACTIONS = 3150786
NATIVE = 'b7.row[3]'  # physical b7[i][3], *not* a fourth row lookup
BASE = frozenset('b7.key b7.L arms[2] arms[12]'.split())
FULL = BASE | {'arms[1]', 'baseline', 'nR'}
_STRING = re.compile(rb'"(?:[^"\\\x00-\x1f]|\\(?:["\\/bfnrt]|u[\da-fA-F]{4}))*"')
_ATOM = re.compile(rb'(?:null|false|true|-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?)')
_ARRAY = re.compile(rb'\["a","([<>|][fiub](?:1|2|4|8|16))",\[((?:\d+(?:,\d+)*)?)\]\]')


class Refusal(ValueError):
    """Fixed, administrative causes only."""


def require(test, code):
    if not test:
        raise Refusal(code)


class Cursor:
    """Walk only JSON framing and array descriptors. No decoded JSON tree."""

    def __init__(self, raw):
        require(type(raw) is bytes and len(raw) > 8, 'buffer')
        self.raw = raw
        self.pos = 8
        self.block = self.end = 8 + struct.unpack_from('>Q', raw)[0]
        require(8 < self.end <= len(raw), 'header')

    def at(self, prefix):
        return self.raw.startswith(prefix, self.pos, self.end)

    def expect(self, token):
        require(self.at(token), 'framing')
        self.pos += len(token)

    def token(self):
        # Offset only. Opaque atoms and quoted members are never converted.
        pos = self.pos
        expr = _STRING if self.at(b'"') else _ATOM
        hit = expr.match(self.raw, pos, self.end)
        require(hit is not None, 'token')
        self.pos = hit.end()
        return pos

    def scalar(self):
        start = self.token()
        return json.loads(self.raw[start:self.pos])

    def array(self):
        hit = _ARRAY.match(self.raw, self.pos, self.end)
        require(hit is not None, 'array')
        dtype = np.dtype(hit[1].decode('ascii'))
        shape = tuple(map(int, hit[2].split(b','))) if hit[2] else ()
        require(dtype.str.encode('ascii') == hit[1] and dtype.kind in 'fiub', 'dtype')
        self.pos = hit.end()
        start = self.block
        self.block += math.prod(shape) * dtype.itemsize
        require(self.block <= len(self.raw), 'truncated')
        return start, dtype, shape

    def sequence(self, kind=None, size=None):
        if kind is None:
            kind = b't' if self.at(b'["t",') else b'l'
        self.expect(b'["' + kind + b'",[')
        n = 0
        if not self.at(b']'):
            while True:
                if size is not None:
                    require(n < size, 'arity')
                yield n
                n += 1
                if self.at(b']'):
                    break
                self.expect(b',')
        self.expect(b']]')
        require(size is None or n == size, 'arity')

    def skip(self, depth=0):
        # Skip values structurally, accounting for blocks nested inside them.
        require(depth < 96, 'depth')
        if self.at(b'["a",'):
            self.array()
        elif self.at(b'["map",'):
            for _ in self.sequence(b'map'):
                self.expect(b'[')
                self.skip(depth+1)
                self.expect(b',')
                self.skip(depth+1)
                self.expect(b']')
        elif self.at(b'['):
            for _ in self.sequence():
                self.skip(depth+1)
        else:
            self.token()

    def selected(self, keys):
        seen = set()
        for _ in self.sequence(b'map'):
            self.expect(b'[')
            key = next((k for k in keys if self.at(b'"'+k+b'"')), None)
            self.skip()
            self.expect(b',')
            if key is None:
                self.skip()
            else:
                require(key not in seen, 'duplicate-meta')
                seen.add(key)
                yield key
            self.expect(b']')
        require(seen == set(keys), 'metadata')

    def layout(self, n, width):
        offset, dtype, shape = self.array()
        require(shape == (n, width) and dtype.kind == 'f', 'matrix')
        return offset, dtype, width

    def column(self, layout, i, n):
        offset, dtype, width = layout
        # No view spanning any other column escapes this call.
        v = np.ndarray((n,), dtype, buffer=self.raw, offset=offset+i*dtype.itemsize,
                       strides=(width*dtype.itemsize,)).astype(np.float64, copy=True)
        require(np.isfinite(v).all(), 'nonfinite')
        return v

    def meta(self, n, full):
        dual = None
        for k in self.selected((b'gate', b'duals')):
            if k == b'gate':
                for _ in self.selected((b'pass',)):
                    require(self.scalar() is True, 'gate')
            else:
                for i in self.sequence(size=3):
                    if i == 0 and full:
                        dual = self.layout(n, 8)
                    else:
                        self.skip()
        return dual

    def occupancy(self, fixed):
        count = 0
        for i in self.sequence(size=32 if fixed else None):
            if fixed and self.at(b'null'):
                self.expect(b'null')
            else:
                require(count == i and self.at(b'"') and not self.at(b'""'), 'padding')
                self.token()  # presence only, never decode a member identity
                count += 1
        require(not fixed or count >= 1, 'ego')
        return count

    def menu(self):
        for k in self.sequence(b't', 6):
            if k == 0:
                deleted = self.occupancy(True) - 1
            elif k == 1:
                outside = self.occupancy(False)
            else:
                _, dt, shape = self.array()  # never access a vector's payload
                require(len(shape) == 1, 'vector')
                if k == 2:
                    total = shape[0]
                require(shape == (total,), 'lengths')
                if k == 5:
                    require(dt.str == '|u1', 'mode-format')
        actual = total - 1 - deleted
        require((deleted == 31 or outside == 0) and actual >= 0 and
                (actual > 0) == (outside > 0), 'eligibility')
        return total, outside, actual

    def b7row(self, native):
        h = None
        for j in self.sequence(b't', 6):
            if j == 0:
                key = self.scalar()
                require(type(key) is str and key, 'key')
            elif j == 1:
                length = self.scalar()
                require(type(length) is int and length >= 0, 'L')
            elif j == 3 and native:
                h = self.scalar()
                if h is None and length == 0:
                    h = 0.0  # empty support only, old zero extension
                require(type(h) in (float, int) and math.isfinite(h) and h >= 0 and
                        (length > 0 or h == 0), 'native-H')
            else:
                self.skip()
        return (key, length, None, h) if native else (key, length)


def _project(raw, seed, keys, full, native, action_total):
    c = Cursor(raw)
    n = len(keys)
    require(n == N and (not native or full), 'scope-size')
    metadata, menus, rows, unique = None, [], [], set()
    counts = {} if full else None
    for j in c.sequence(b't', 12):
        if j == 0:
            s = c.scalar()
            require(type(s) is int and str(s) == seed, 'seed')
        elif j == 3:
            metadata = c.meta(n, full)
        elif j == 9 and full:
            menus = [c.menu() for _ in c.sequence(b'l', n)]
        elif j == 10:
            arms_at = c.layout(n, 18)
        elif j == 11:
            for i in c.sequence(b't', n):
                row = c.b7row(native)
                key, length = row[:2]
                require(key not in unique, 'duplicate-key')
                unique.add(key)
                rows.append(row)
                if full:
                    _, outside, actual = menus[i]
                    require(outside == length, 'outside')
                    require(actual == 31 * length, 'R-cross-check')
                    counts[key] = actual
        else:
            c.skip()
    require(c.pos == c.end and c.block == len(raw), 'boundary')
    require(unique == set(keys), 'key-set')
    if full:
        require(sum(m[0] for m in menus) == action_total, 'action-total')
    baseline = c.column(metadata, 0, n) if full else None
    arms = np.full((n, 18), np.nan, dtype=np.float64)
    for col in ((1, 2, 12) if full else (2, 12)):
        arms[:, col] = c.column(arms_at, col, n)
    arms.setflags(write=False)
    if full:
        baseline.setflags(write=False)
    return (tuple(rows), arms, baseline), counts


def dispatch(expected, source, allowed, held, take, confirm, keep, *,
             members, pins, existing=None):
    """Exactly one request_wf29l dispatch, no direct file or result access.

    pins: immutable, ordered tuple of (seed str, sha256 hex) independently
    bound by the holder's confirm callback to the original trusted commits.
    confirm: unchanged five-argument contract. Its closure must bind pins,
    loaded code, writer, scopes, approved existing column and take itself.
    take(fields): one iterable of (seed str, immutable original bytes).
    It must only lend buffers already in custody, never reopen or augment.
    existing: independently verified adapter29l.Existing, else None.
    """
    import entry29l as E
    require(callable(take) and callable(confirm), 'callbacks')
    require(type(held) is frozenset and held <= request.FIELDS, 'inventory')
    require(type(pins) is tuple and len(pins) == len(E.SEEDS), 'commitments')
    for seed, pair in zip(E.SEEDS, pins):
        require(type(pair) is tuple and len(pair) == 2 and type(pair[0]) is str and
                pair[0] == seed and type(pair[1]) is str and
                re.fullmatch('[0-9a-f]{64}', pair[1]) is not None, 'commitment')
    # Original pack() omits rows, arms and b7 for a failed gate. The shared
    # consumer demands all three packets. Never fabricate the absent one.
    require(type(expected) is E.Header and expected.passed == (True,)*3, 'incomplete-pack')
    if existing is not None:
        require(existing.field == NATIVE, 'native-name')

    def project(fields):
        require(fields in (BASE, FULL), 'fields')
        full = fields == FULL
        native = full and existing is not None
        packets = []
        prior = None
        stream = iter(take(fields))
        for seed, digest in pins:
            entry = next(stream, None)
            require(type(entry) is tuple and len(entry) == 2 and
                    type(entry[0]) is str and entry[0] == seed, 'buffer-order')
            raw = entry[1]
            require(type(raw) is bytes and sha256(raw).hexdigest() == digest, 'buffer-commit')
            try:
                payload, counts = _project(raw, seed, expected.keys, full, native, ACTIONS)
            except Refusal:
                raise
            except (ValueError, TypeError, ArithmeticError, IndexError, struct.error):
                raise Refusal('invalid-format') from None
            finally:
                del raw, entry
            keyed = {x[0]:x[1] for x in payload[0]}
            require(prior is None or prior == keyed, 'cross-seed-L')
            prior = keyed
            packets.append((seed, expected.passed[len(packets)], payload, counts))
        sentinel = object()
        require(next(stream, sentinel) is sentinel, 'extra-buffer')
        return tuple(packets)

    request.dispatch(expected, source, allowed, held, project, confirm, keep,
                     members=members, existing=existing)
