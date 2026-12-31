"""Holder-side Linux adapter for the existing 29O dev argument. No path or unlock input.

Use once inside the pre-authorized, fresh single-member child. The original holder
remains responsible for admission, lease delivery and authenticated group mapping.
The sole data consumer is access2/holder_o.Limited. No fit or exit entry here.
"""
import fcntl
from itertools import islice
import json
import os
from threading import Lock
import h5py
from holder_o import FIELDS
from origin_ready import ARM, ENGINE, ORDER, PLAN, SEEDS, canon, digest, is_sha, need
from reader_ready import identity

# Local defense against reuse, not a substitute for the original durable release.
_OCCUPIED = Lock()


def _distinct(items):
    out = {}
    for key, value in items:
        need(key not in out, 'ambiguous group JSON')
        out[key] = value
    return out


def _invalid_number(_):
    raise ValueError('non-JSON group number')


def _path(ref):
    # Only use a resolved *native name* emitted by the authorized resolver. Never
    # build it from a window, parse IDs, try alternate roots or follow indirections.
    need(type(ref) in (str, bytes), 'native group reference required')
    name = ref.encode('utf-8') if type(ref) is str else ref
    need(b'\0' not in name, 'group name')
    components = tuple(name.removeprefix(b'/').split(b'/'))
    need(all(s not in (b'', b'.', b'..') for s in components), 'group component')
    return components


def _take(parent, name, kind):
    # Check the direct link *before* dereferencing one path component.
    links = parent.id.links
    need(links.exists(name) and links.get_info(name).type == h5py.h5l.TYPE_HARD,
         'local hard link required')
    obj = parent[name]
    need(isinstance(obj, kind), 'native member kind')
    return obj


def _release(raw):
    result = raw.close()
    need((result is None or result is True) and raw.closed is True, 'lease close')


class _Lease:
    """The stream used both for the existing digest pass and for HDF5 fileobj.

    It owns the original read-only file description without duplicating it. If the
    native close fails with a live ID, never close the backing stream underneath it.
    """
    def __init__(self, raw):
        fd = raw.fileno()
        need(type(fd) is int and fd >= 0 and not os.get_inheritable(fd)
             and (fcntl.fcntl(fd, fcntl.F_GETFL) & os.O_ACCMODE) == os.O_RDONLY
             and raw.readable() and raw.seekable() and not raw.writable()
             and raw.tell() == 0, 'read-only lease')
        self._raw, self._fd = raw, fd
        self.pid = os.getpid()
        self.generation = identity(raw)
        self.rewound = self.native = self.spent = False

    def fileno(self):
        need(self.pid == os.getpid() and self._raw.fileno() == self._fd, 'lease owner')
        return self._fd

    def _same(self):
        need(not self.spent and identity(self) == self.generation, 'lease generation')

    def tell(self):
        return self._raw.tell()

    def read(self, n):
        need(not self.spent and self.pid == os.getpid() and
             (self.native or not self.rewound) and type(n) is int and n >= 0, 'lease read')
        return self._raw.read(n)

    def seek(self, offset, whence=0):
        need(not self.spent and self.pid == os.getpid(), 'lease seek')
        if not self.native:
            self._same()
            need(not self.rewound and (offset, whence) == (0, 0)
                 and self.tell() == self.generation[2], 'hash rewind')
            self.rewound = True
        return self._raw.seek(offset, whence)

    def readinto(self, buf):
        need(self.native and not self.spent and self.pid == os.getpid(), 'native read')
        return self._raw.readinto(buf)

    def flush(self):
        # Fileobj VFD flush operation on a read-only descriptor.
        need(self.pid == os.getpid() and not self.spent, 'lease flush')

    @property
    def closed(self):
        return self._raw.closed

    def close(self):
        need(self.pid == os.getpid() and not self.spent and not self.native,
             'native release required')
        self.spent = True
        _release(self._raw)
        return True


class _Session:
    def __init__(self, stream, pairs):
        self.stream, self._pairs = stream, pairs
        self._seen = set()
        self._next = 0
        self._busy = self.spent = self.closed = False
        stream._same()
        stream.native = True
        try:
            # No path, reopening, fallback VFD or external file selection.
            self._file = h5py.File(stream, mode='r', driver='fileobj')
        except BaseException:
            stream.native = False
            raise
        try:
            need(self._file.mode == 'r', 'native mode')
            stream._same()
        except BaseException:
            self.close()
            raise

    def resolve(self, ref, key):
        need(not self.spent and not self._busy and self._next < len(self._pairs),
             'native selection spent')
        self._busy = True
        self.stream._same()
        k, r = self._pairs[self._next]
        need(type(key) is str and key == k and type(ref) is type(r) and ref == r,
             'native selection order')
        node = self._file
        for part in _path(r):
            node = _take(node, part, h5py.Group)
        data = tuple(_take(node, spec[0].encode('ascii'), h5py.Dataset) for spec in FIELDS)
        for obj in (node,) + data:
            addr = h5py.h5o.get_info(obj.id).addr
            need(addr not in self._seen, 'native object alias')
            self._seen.add(addr)
        # Limited checks storage layout, shape and type before read_direct.
        self.stream._same()
        self._next += 1
        self._busy = False
        return data

    def close(self):
        need(not self.spent and self.stream.pid == os.getpid(), 'native close spent')
        self.spent = True
        try:
            status = self._file.close()
        finally:
            # Mark the lease safe to close only after a positive native invalidation.
            if not self._file.id.valid:
                self.stream.native = False
        need(not self.stream.native and (status is None or status is True), 'native close')
        self.stream._same()
        self.closed = True
        return True


class Development:
    """Pass this concrete instance as dev to junction_o.worker. Construction does no I/O."""
    def __init__(self, original, *, seed, expected_sha256, binding_bytes, proof):
        need(type(seed) is int and seed in SEEDS and type(binding_bytes) is bytes
             and digest(binding_bytes) == expected_sha256, 'member identity')
        b = json.loads(binding_bytes)
        need(type(b) is dict and canon(b) == binding_bytes and b['arm'] == ARM
             and b['profile'] == 'BOUND_DEV' and type(b['seed']) is int and b['seed'] == seed
             and type(b['windows']) is int and b['windows'] == 2915, 'member scope')
        c = b['common']
        need((c['scope'], c['registration'], c['program']) == (ORDER, PLAN, ENGINE)
             and is_sha(c['dev_store']) and is_sha(c['group_map'])
             and is_sha(proof['generation']) and is_sha(proof['keys']), 'member commitments')
        self._receipt = canon(dict(seed=seed, binding_sha256=expected_sha256,
                                   generation=proof['generation']))
        self._keys, self._pin = proof['keys'], c['group_map']
        self._original = original
        self._pid, self._next = os.getpid(), 'admit'
        self._lock = Lock()

    def _claim(self, stage):
        with self._lock:
            allowed = self._pid == os.getpid() and self._next == stage
            self._next = None
            need(allowed, 'holder order')

    def admit(self, scope, registration_sha256, fields):
        self._claim('admit')
        need(type(scope) is dict and canon(scope) == self._receipt and
             registration_sha256 == PLAN and fields is FIELDS, 'admission identity')
        need(_OCCUPIED.acquire(blocking=False), 'member process spent')
        result = self._original.admit(scope.copy(), registration_sha256, fields)
        need(type(result) is dict and canon(result) == canon(dict(split='dev', purpose='scoring',
             unlocked=True, registration_sha256=PLAN)), 'holder admission')
        self._next = 'acquire'
        return result

    def acquire(self):
        self._claim('acquire')
        raw = self._original.acquire()
        try:
            self._stream = _Lease(raw)
        except BaseException:
            _release(raw)
            raise
        self._next = 'groups'
        return self._stream

    def groups(self):
        self._claim('groups')
        self._stream._same()
        need(self._stream.rewound and self._stream.tell() == 0, 'verified stream required')
        raw = self._original.groups()
        need(type(raw) is bytes and digest(raw) == self._pin, 'group bytes')
        json.loads(raw.decode('utf-8'), object_pairs_hook=_distinct, parse_constant=_invalid_number)
        self._raw = raw
        self._next = 'resolve'
        return raw

    def resolve_groups(self, raw, keys):
        self._claim('resolve')
        need(raw is self._raw and type(keys) is tuple and len(keys) == 2915 and
             all(is_sha(k) for k in keys) and tuple(sorted(set(keys))) == keys and
             digest(canon(keys)) == self._keys, 'ordered group source')
        self._stream._same()
        pairs = tuple(islice(self._original.resolve_groups(raw, keys), len(keys)+1))
        need(len(pairs) == len(keys) and all(type(pair) is tuple and len(pair) == 2 and
             type(pair[0]) is str and pair[0] == k for pair, k in zip(pairs, keys)),
             'group correspondence')
        need(len({_path(ref) for _, ref in pairs}) == len(keys), 'repeated group')
        self._pairs = pairs
        self._next = 'open'
        return pairs

    def open_limited(self, stream, raw, table, fields):
        self._claim('open')
        need(stream is self._stream and raw is self._raw and fields is FIELDS
             and type(table) is tuple and len(table) == len(self._pairs)
             and all(x is y for x, y in zip(table, self._pairs))
             and stream.rewound and stream.tell() == 0, 'native open binding')
        return _Session(stream, self._pairs)
