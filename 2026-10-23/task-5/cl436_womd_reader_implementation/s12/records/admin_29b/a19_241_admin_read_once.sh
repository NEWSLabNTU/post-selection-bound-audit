if ! nvidia-smi >/dev/null 2>&1; then
    printf '%s\n' '{"result":"held","check":"host_baseline"}'
    exit 4
fi
set -eu
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -S -B - <<'PY'
import hashlib
import json
import os
import re
import socket
import stat
import sys
from pathlib import PurePosixPath

HOST = 'newslab-server-241'
PYTHON = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
ROOT = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root'
SEEDS = (20261006, 20261007, 20261008)
EXPECTED_RELEASE = {
    'mode': 'real',
    'run_root': ROOT,
    'seed_order': list(SEEDS),
    'recorded_by_seed': SEEDS[0],
    'release_sha256': '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588',
    'code_manifest_sha256': 'c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987',
    'push_commit': '4612ccca8c2a3879e4fd8da0124ecc6926693de8',
}
REQUIRED_MEMBERS = (
    'FINAL_IDS.json', 'INPUT_STATUS.json', 'SEED_AGGREGATES.json',
    'ARM_GAINS.csv', 'original/actions.csv', 'store_{seed}.npz', 'window_quantities.csv',
)
ADMIN_FILES = ('run/RELEASE.json', 'run/STATUS.json', *(f'seed/{s}/SHA256SUMS.txt' for s in SEEDS))
HEX = re.compile('[0-9a-f]{64}')
CAP = 1 << 20


class Hold(Exception):
    pass


def require(condition, check, seed=None):
    if not condition:
        raise Hold(check, seed)


def descend(parent, parts):
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    at = os.dup(parent)
    try:
        for part in parts:
            child = os.open(part, flags, dir_fd=at)
            os.close(at)
            at = child
        return at
    except OSError:
        os.close(at)
        raise


def read_admin(root, rel):
    require(rel in ADMIN_FILES, 'out_of_scope')
    parts = rel.split('/')
    parent = descend(root, parts[:-1])
    try:
        fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        with os.fdopen(fd, 'rb') as stream:
            info = os.fstat(stream.fileno())
            require(stat.S_ISREG(info.st_mode) and 0 < info.st_size <= CAP, 'admin_file_shape')
            raw = stream.read(CAP + 1)
            end = os.fstat(stream.fileno())
            require(len(raw) == info.st_size == end.st_size and
                    (info.st_mtime_ns, info.st_ctime_ns) == (end.st_mtime_ns, end.st_ctime_ns),
                    'admin_file_changed')
            return raw
    finally:
        os.close(parent)


def load(read, rel, seed=None):
    try:
        return read(rel)
    except FileNotFoundError:
        raise Hold('admin_missing', seed) from None
    except OSError:
        raise Hold('admin_unreadable', seed) from None


def object_json(raw, check):
    try:
        value = json.loads(raw)
    except (UnicodeError, ValueError):
        raise Hold(check, None) from None
    require(isinstance(value, dict), check)
    return value


def check_members(raw, seed, expected):
    require(hashlib.sha256(raw).hexdigest() == expected, 'manifest_digest', seed)
    try:
        lines = raw.decode('utf-8').splitlines()
    except UnicodeError:
        raise Hold('manifest_format', seed) from None
    names = set()
    for line in lines:
        digest, sep, name = line.partition('  ')
        key = PurePosixPath(name)
        require(sep and HEX.fullmatch(digest) and not key.is_absolute()
                and name == key.as_posix() and '..' not in key.parts
                and name not in names, 'manifest_format', seed)
        names.add(name)
    needed = {f'seed/{seed}/' + item.format(seed=seed) for item in REQUIRED_MEMBERS}
    require(needed <= names, 'required_members', seed)


def verify(read):
    release = object_json(load(read, ADMIN_FILES[0]), 'release_format')
    for key, value in EXPECTED_RELEASE.items():
        require(release.get(key) == value, 'release_' + key)
    status = object_json(load(read, ADMIN_FILES[1]), 'status_format')
    rows = status.get('seeds')
    require(isinstance(rows, dict) and set(rows) == {str(s) for s in SEEDS}, 'status_seed_set')
    for seed in SEEDS:
        row = rows[str(seed)]
        require(isinstance(row, dict) and row.get('state') == 'complete', 'seed_state', seed)
        expected = row.get('products_sha256')
        require(isinstance(expected, str) and HEX.fullmatch(expected), 'status_manifest_digest', seed)
        rel = f'seed/{seed}/SHA256SUMS.txt'
        check_members(load(read, rel, seed), seed, expected)
    return {'result': 'pass', 'run_release': 'matched',
            'seeds': [{'seed': seed, 'state': 'complete', 'manifest_link': 'matched',
                       'member_entries': 'present'} for seed in SEEDS],
            'independent_handoff': 'unverified'}


def main():
    try:
        require(socket.gethostname() == HOST and sys.executable == PYTHON, 'site_identity')
        slash = os.open('/', os.O_RDONLY | os.O_DIRECTORY)
        try:
            root = descend(slash, ROOT.strip('/').split('/'))
        finally:
            os.close(slash)
        try:
            output = verify(lambda rel: read_admin(root, rel))
        finally:
            os.close(root)
    except Hold as exc:
        check, seed = exc.args
        output = {'result': 'held', 'check': check}
        if seed is not None:
            output['seed'] = seed
    except (OSError, ValueError):
        output = {'result': 'held', 'check': 'administrative_io'}
    print(json.dumps(output, separators=(',', ':'), sort_keys=True))
    return 0 if output['result'] == 'pass' else 4


if __name__ == '__main__':
    sys.exit(main())
PY
