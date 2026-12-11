"""Stream SHA-256 once per authorized converted source, with S2 identity guards."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import stat
import sys


ROOT = Path('/mnt/evo/thsxw/womd_eval/formal_v1/converted')
HOST = 'newslab-server-241'
SCENES = 5867
CHUNK = 1 << 20
SHA256 = re.compile(r'[a-f0-9]{64}')
FIELDS = ('device', 'inode', 'size', 'ctime_ns', 'mtime_ns')


class Hold(Exception):
    def __init__(self, phase, path, expected, observed):
        self.evidence = {'phase': phase, 'path': str(path), 'expected': expected, 'observed': observed}


def snapshot(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_ctime_ns, info.st_mtime_ns)


def assert_file(info, expected, phase, path):
    current = snapshot(info)
    if current != expected or not stat.S_ISREG(info.st_mode):
        raise Hold(phase, path, dict(zip(FIELDS, expected)),
                   {**dict(zip(FIELDS, current)), 'regular_file': stat.S_ISREG(info.st_mode)})


def digest_source(path, expected):
    assert_file(path.lstat(), expected, 'before_path', path)
    if path.resolve(strict=True) != path:
        raise Hold('canonical_path', path, str(path), 'resolved path differs')
    flags = os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_BINARY', 0)
    fd = os.open(path, flags)
    try:
        assert_file(os.fstat(fd), expected, 'before_descriptor', path)
        digest, count = hashlib.sha256(), 0
        remaining = expected[2]
        while remaining:
            chunk = os.read(fd, min(CHUNK, remaining))
            if not chunk:
                raise Hold('short_read', path, expected[2], count)
            digest.update(chunk)
            count += len(chunk)
            remaining -= len(chunk)
        assert_file(os.fstat(fd), expected, 'after_descriptor', path)
        assert_file(path.lstat(), expected, 'after_path', path)
    finally:
        os.close(fd)
    return digest.hexdigest()


def read_set(plan, root, cohort_size):
    if not all(SHA256.fullmatch(plan.get(k, '')) for k in ('s1_sha256', 's2_sha256')):
        raise ValueError('S1/S2 binding is absent')
    if plan.get('root') != str(root) or plan.get('fields') != list(FIELDS):
        raise ValueError('S2 stat schema or source root differs')
    rows = plan.get('files')
    if not isinstance(rows, dict) or len(rows) != cohort_size:
        raise ValueError('source count differs')
    ordered, seen = [], set()
    for sid, row in sorted(rows.items()):
        path, expected = Path(row['path']), tuple(row['stat'])
        if not sid or path.parent.parent != root or path.suffix != '.pkl' or str(path) != row['path'] or path in seen:
            raise ValueError('noncanonical, duplicate, or out-of-scope source in S2 plan')
        if len(expected) != len(FIELDS) or any(type(v) is not int or v <= 0 for v in expected):
            raise ValueError('invalid S2 source stat tuple')
        seen.add(path)
        ordered.append((sid, path, expected))
    return ordered


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan_sha256')
    args = parser.parse_args()
    if os.name != 'posix' or not hasattr(os, 'O_NOFOLLOW') or socket.gethostname() != HOST:
        raise ValueError('S3 production host differs')
    raw = sys.stdin.buffer.read()
    actual = hashlib.sha256(raw).hexdigest()
    if actual != args.plan_sha256:
        raise ValueError('S2-derived plan digest differs')
    plan = json.loads(raw)
    ordered = read_set(plan, ROOT, SCENES)
    digests = {}
    for ordinal, (sid, path, expected) in enumerate(ordered, 1):
        try:
            digests[sid] = digest_source(path, expected)
            print(json.dumps({'ordinal':ordinal,'scenario_id':sid,'sha256':digests[sid]},
                             sort_keys=True,separators=(',',':')),flush=True)
        except Hold as exc:
            record = {'event':'S3_HOLD','completed_files':len(digests),'attempted_ordinal':ordinal,**exc.evidence}
            print(json.dumps(record, sort_keys=True), file=sys.stderr, flush=True)
            sys.exit(4)
        except OSError as exc:
            record = {'event':'S3_HOLD','completed_files':len(digests),'attempted_ordinal':ordinal,'path':str(path),
                      'os_error':type(exc).__name__,'errno':exc.errno}
            print(json.dumps(record, sort_keys=True), file=sys.stderr, flush=True)
            sys.exit(4)
    print(json.dumps({'s1_sha256':plan['s1_sha256'],'s2_sha256':plan['s2_sha256'],
                      'plan_sha256':actual,'completed_files':len(digests),'event':'S3_COMPLETE'}, sort_keys=True, separators=(',',':')), flush=True)


if __name__ == '__main__':
    main()
