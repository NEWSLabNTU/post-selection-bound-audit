"""29N site body for one independently approved writer-side layout. No CLI."""
import hashlib
import json
import os
import stat


def require(ok):
    if not ok:
        raise ValueError('unconfirmed')


def pin(anchor, mutex=False):
    path, device, inode = anchor
    s = os.lstat(path)
    require(type(device) is type(inode) is int and inode != 0
            and (s.st_dev, s.st_ino) == (device, inode))
    if mutex:
        require(stat.S_ISREG(s.st_mode) and s.st_nlink == 1 and s.st_size >= 1)
    else:
        require(stat.S_ISDIR(s.st_mode))


def absent(path):
    try:
        os.lstat(path)
    except FileNotFoundError:
        return
    raise ValueError('occupied')


def code_only(path, expected):
    def describe(s):
        require(stat.S_ISREG(s.st_mode) and s.st_nlink == 1)
        return s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns
    before = describe(os.lstat(path))
    fd = os.open(path, os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_BINARY', 0))
    try:
        require(describe(os.fstat(fd)) == before)
        h = hashlib.sha256()
        for part in iter(lambda: os.read(fd, 65536), b''):
            h.update(part)
        require(describe(os.fstat(fd)) == before and h.hexdigest() == expected)
    finally:
        os.close(fd)
    require(describe(os.lstat(path)) == before)


def inspect(roots, files):
    step, checked = 'anchors', 0
    try:
        require(set(roots) == {'source', 'objects', 'mutex'})
        require(len({tuple(v[1:]) for v in roots.values()}) == 3)
        for key in ('source', 'objects', 'mutex'):
            pin(roots[key], key == 'mutex')
        step = 'source_slot'
        absent(os.path.join(roots['source'][0], 'p09.source.reserved'))
        step = 'object_slot'
        absent(os.path.join(roots['objects'][0], 'attempt'))
        step = 'software'
        require(len(files) == 56)
        for path, digest in files:
            code_only(path, digest)
            checked += 1
    except Exception:
        return dict(state='HOLD', step=step, checked=checked)
    return dict(state='OBSERVED_ONLY', step='complete', checked=checked)


def main(roots, files):
    result = inspect(roots, files)
    print(json.dumps(result, sort_keys=True, separators=(',', ':')))
    return 0 if result['state'] == 'OBSERVED_ONLY' else 1
