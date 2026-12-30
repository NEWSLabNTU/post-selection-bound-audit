"""Optional file implementation of service_link.writer and the reader-side lookup.

No CLI or root discovery. A trusted custodian provides an existing, exclusive
private directory per original issue. Both roles must obtain that identity and
binding independently. A pathname or a digest never authenticates a principal.
"""
from dataclasses import asdict
from hashlib import sha256
import json
import os
from pathlib import Path
import stat

KINDS = ('primary', 'prior', 'forced', 'bilateral')


class Stop(RuntimeError):
    pass


def require(ok, reason):
    if not ok:
        raise Stop(reason)


def sha(raw):
    return sha256(raw).hexdigest()


def pack(obj):
    return json.dumps(obj, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(',', ':')).encode('ascii')


def stable(path):
    """One opened file, no reopened body and no path supplied by the writer."""
    def describe(s):
        require(stat.S_ISREG(s.st_mode) and s.st_nlink == 1, 'file type')
        return s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns
    a = describe(path.lstat())
    with path.open('rb') as stream:
        require(a == describe(os.fstat(stream.fileno())), 'open identity')
        raw = stream.read()
        require(a == describe(os.fstat(stream.fileno())), 'changed handle')
    require(a == describe(path.lstat()) and len(raw) == a[2], 'changed file')
    return raw


def once(path, raw):
    try:
        stream = path.open('xb')
    except FileExistsError as exc:
        raise Stop('occupied') from exc
    with stream:
        require(stream.write(raw) == len(raw), 'short write')
        stream.flush()
        os.fsync(stream.fileno())
    if os.name == 'posix':
        fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def namespace(root):
    d = Path(root)
    require(d.is_absolute() and d.resolve(strict=True) == d and d.is_dir(), 'root')
    return d


def token(binding):
    return sha(pack(asdict(binding))).encode('ascii')


def completion(identity, kind, digest, length):
    require(kind in KINDS, 'purpose')
    return pack([identity.decode('ascii'), kind, digest, length])


class Writer:
    """One permanent attempt per externally assigned directory, even on error."""
    def __init__(self, root, principal):
        self.root = namespace(root)
        self.identity = principal
        self.bound = None
        self.pending = None
        self.index = 0

    def begin(self, auth):
        require(self.identity == auth.writer_id and auth.reader_id != self.identity,
                'writer identity')
        ident = token(auth)
        once(self.root / 'attempt', ident)
        self.bound = ident

    def create(self, auth, kind, raw):
        require(self.bound == token(auth) and self.identity == auth.writer_id, 'writer scope')
        require(self.pending is None and self.index < len(KINDS)
                and kind == KINDS[self.index], 'write order')
        require(type(raw) is bytes and raw, 'encoding')
        self.pending = kind
        meta = completion(self.bound, kind, sha(raw), len(raw))
        once(self.root / (kind+'.body'), raw)
        once(self.root / (kind+'.commit'), meta)
        return sha(meta)

    def confirmed(self, kind):
        # Called only from parent.run's confirmed.<kind> after full comparison.
        require(self.pending == kind and kind in KINDS, 'confirmation order')
        self.pending = None
        self.index += 1


def observe(root, independent, kind, principal):
    """Read process. No writer reference, body hash or submission result argument."""
    d = namespace(root)
    require(principal == independent.reader_id and principal != independent.writer_id,
            'reader identity')
    require(kind in KINDS, 'purpose')
    ident = token(independent)
    require(stable(d / 'attempt') == ident, 'wrong attempt')
    marker = d / (kind+'.commit')
    if not marker.exists():
        raise Stop('incomplete')
    committed = stable(marker)
    body = stable(d / (kind+'.body'))
    digest = sha(body)
    require(body and committed == completion(ident, kind, digest, len(body)), 'commit binding')
    return independent, kind, sha(committed), digest, body
