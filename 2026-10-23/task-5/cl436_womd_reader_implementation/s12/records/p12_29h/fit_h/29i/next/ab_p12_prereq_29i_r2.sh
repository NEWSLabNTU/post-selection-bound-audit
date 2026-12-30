#!/bin/sh
nvidia-smi --help >/dev/null 2>&1 || exit $?
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
ulimit -c 0 || exit $?
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'P12_AB_PREREQ_PY'
import hashlib
import json
import os
import stat
import sys
from datetime import datetime, timedelta, timezone
from pathlib import PurePosixPath

PACKAGE = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35'
WOMD = '/mnt/evo/thsxw/womd_eval/formal_v1'
SOFTWARE = {
    'reader': ('womdr/seed_main.py', 'c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a'),
    'arms': ('womdr/arms.py', 'acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7'),
    'loaders': ('womdr/inputs.py', '9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99'),
    'features': ('cl298/features.py', '3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3'),
    'writer_definition': ('cl298/adapters.py', '3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481'),
}
METADATA = {
    'cache_index': WOMD + '/cache/WINDOWS.jsonl',
    'original_folds': WOMD + '/cl279_port/FOLDS_WOMD.csv',
    'history_features': WOMD + '/cl279_port/FEATURES_WOMD_HISTORY.csv',
    's0_06': WOMD + '/cl279_port/FEATURES_WOMD_S0_s20261006.csv',
    's0_07': WOMD + '/cl279_port/FEATURES_WOMD_S0_s20261007.csv',
    's0_08': '/home/thsxw/cl436_womd_reader/f0/FEATURES_WOMD_S0_s20261008.csv',
}
for tag, phase in (('06', 'phase_b_r3'), ('07', 'phase_b_r3'), ('08', 'phase_b_s3')):
    base = WOMD + '/' + phase + '/ledger_202610' + tag
    METADATA['header_' + tag] = base + '/HEADER.json'
    METADATA['index_' + tag] = base + '/INDEX.json'


def file_state(path, lstat=os.lstat):
    current = PurePosixPath('/')
    pieces = PurePosixPath(path).parts[1:]
    try:
        for i, piece in enumerate(pieces):
            current = current / piece
            info = lstat(str(current))
            if stat.S_ISLNK(info.st_mode):
                return 'SYMLINK'
            expected = stat.S_ISREG if i == len(pieces) - 1 else stat.S_ISDIR
            if not expected(info.st_mode):
                return 'WRONG_TYPE'
    except FileNotFoundError:
        return 'MISSING'
    except OSError:
        return 'STAT_ERROR'
    return 'REGULAR'


def code_digest(path):
    pieces = PurePosixPath(path).parts[1:]
    directory_flags = os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_PATH
    current = os.open('/', directory_flags)
    try:
        for piece in pieces[:-1]:
            next_fd = os.open(piece, directory_flags, dir_fd=current)
            os.close(current)
            current = next_fd
        file_flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK
        descriptor = os.open(pieces[-1], file_flags, dir_fd=current)
        with os.fdopen(descriptor, 'rb') as src:
            before = os.fstat(src.fileno())
            if not stat.S_ISREG(before.st_mode):
                raise OSError('non-regular software')
            digest = hashlib.sha256()
            for raw in iter(lambda: src.read(65536), b''):
                digest.update(raw)
            after = os.fstat(src.fileno())
            identity = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)
            if identity(before) != identity(after):
                raise OSError('software changed')
            return digest.hexdigest()
    finally:
        os.close(current)


def packet(inspect=file_state, digest=code_digest):
    metadata = {role: inspect(path) for role, path in METADATA.items()}
    software = {}
    for role, (relative, expected) in SOFTWARE.items():
        path = PACKAGE + '/' + relative
        state = inspect(path)
        if state == 'REGULAR':
            try:
                state = 'MATCH' if digest(path) == expected else 'MISMATCH'
            except OSError:
                state = 'CODE_READ_ERROR'
        software[role] = state
    ok = all(s == 'REGULAR' for s in metadata.values()) and all(s == 'MATCH' for s in software.values())
    return {
        'key': 'AB_P12_PREREQ_29I',
        'time': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
        'metadata': metadata, 'software': software,
        'data_opened': False, 'input_digests_checked': False, 'read_authorized': False,
        'code': 0 if ok else 1,
    }


if __name__ == '__main__':
    result = packet()
    print(json.dumps(result, sort_keys=True, separators=(',', ':')), flush=True)
    sys.exit(result['code'])
P12_AB_PREREQ_PY
