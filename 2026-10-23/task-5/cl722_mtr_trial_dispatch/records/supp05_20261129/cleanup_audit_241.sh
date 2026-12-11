set -euo pipefail
nvidia-smi -L
date -Ins
/usr/bin/python3 -I -S -B - audit <<'CL722_SUPP05_PY'
"""Audit and remove the two exact CL722 synthetic test files on 241."""

import json
import os
import socket
import stat
import subprocess
import sys
from contextlib import contextmanager
from datetime import datetime
from pathlib import PurePosixPath

try:
    import pwd
except ImportError:
    pwd = None


HOME = PurePosixPath('/home/thsxw/cl722_supp04_20261129')
TOSHIBA = PurePosixPath('/mnt/toshiba/allen0814/cl722_supp04_20261129')
NAME = 'direct_io_random16g.bin'
SIZE = 16 * 2**30
UID = 1000090
TARGETS = ((TOSHIBA, '/mnt/toshiba', '2026-11-29T22:21:23.537053682+08:00', True, 172),
           (HOME, '/home', '2026-11-29T22:21:00.727279982+08:00', False, 169))
PRESERVE = ('sample1024/0.h5', 'sample1024/file_list.pkl', 'src/unitraj/models/mtr/ops/knn/knn_cuda.cpython-310-x86_64-linux-gnu.so',
            'src/unitraj/models/mtr/ops/attention/attention_cuda.cpython-310-x86_64-linux-gnu.so',
            'trial_data.py', 'trial_train_r5.py', 'supp04_train_241.py', 'supp04_gpu_guard_241.py')


def emit(key, value):
    print(key, json.dumps(value, sort_keys=True), flush=True)


def time_ns(text):
    base, rest = text.split('.')
    frac, zone = rest[:9], rest[9:]
    return int(datetime.fromisoformat(base + zone).timestamp()) * 10**9 + int(frac)


def facts(info):
    return {'owner_uid': info.st_uid, 'device': info.st_dev, 'inode': info.st_ino,
            'mode': info.st_mode, 'mode_octal': oct(stat.S_IMODE(info.st_mode)), 'links': info.st_nlink,
            'size': info.st_size, 'mtime_ns': info.st_mtime_ns, 'ctime_ns': info.st_ctime_ns,
            'blocks_512': info.st_blocks}


def identity(info):
    return info.st_dev, info.st_ino


def check_file(value, expected_mtime):
    return (stat.S_ISREG(value['mode']) and value['owner_uid'] == UID and value['links'] == 1
            and value['size'] == SIZE and value['mtime_ns'] == time_ns(expected_mtime))


@contextmanager
def directory(path):
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    fd = os.open('/', flags)
    try:
        for component in path.parts[1:]:
            child = os.open(component, flags, dir_fd=fd)
            os.close(fd)
            fd = child
        yield fd
    finally:
        os.close(fd)


def metadata(path, name, fd):
    info = os.stat(name, dir_fd=fd, follow_symlinks=False)
    emit('SUPP05_PATH', {'path': str(path), 'owner': pwd.getpwuid(info.st_uid).pw_name, **facts(info)})
    return info


def names(fd):
    return sorted(os.listdir(fd))


def space(mount, point):
    disk = os.statvfs(mount)
    emit('SUPP05_FREE', {'mount': mount, 'point': point, 'available_bytes': disk.f_bavail * disk.f_frsize})


def inspect(dir_path, mount, expected_mtime, remove_dir, receipt, mode):
    with directory(dir_path.parent) as parent_fd, directory(dir_path) as folder_fd:
        parent_entry = metadata(dir_path, dir_path.name, parent_fd)
        folder = os.fstat(folder_fd)
        listed = names(folder_fd)
        selected = metadata(dir_path / NAME, NAME, folder_fd)
        where = subprocess.run(['findmnt', '-nro', 'TARGET', '-T', str(dir_path)], capture_output=True, text=True, check=True)
        emit('SUPP05_EXPECTED', {'folder': str(dir_path), 'mount': mount, 'mode_mask': '0o700', 'size': SIZE,
                                'owner_uid': UID, 'mtime_ns': time_ns(expected_mtime), 'prior_receipt': receipt,
                                'only_child_for_removed_folder': [NAME] if remove_dir else None,
                                'observed_entries': listed, 'observed_mount': where.stdout.strip()})
        if (identity(parent_entry) != identity(folder) or folder.st_uid != UID or stat.S_IMODE(folder.st_mode) != 0o700
                or not stat.S_ISDIR(parent_entry.st_mode) or folder.st_dev != selected.st_dev
                or where.stdout.strip() != mount or where.stderr or not check_file(facts(selected), expected_mtime)
                or (remove_dir and listed != [NAME])):
            raise ValueError(f'Target provenance guard refused {dir_path}')
        if mode != 'apply':
            return
        if (facts(os.stat(NAME, dir_fd=folder_fd, follow_symlinks=False)) != facts(selected)
                or identity(os.stat(dir_path.name, dir_fd=parent_fd, follow_symlinks=False)) != identity(folder)
                or (remove_dir and names(folder_fd) != [NAME])):
            raise ValueError(f'Target changed immediately before unlink {dir_path}')
        os.unlink(NAME, dir_fd=folder_fd)
        if NAME in names(folder_fd):
            raise ValueError(f'Target filename is still present immediately after unlink {dir_path}')
        emit('SUPP05_UNLINKED', {'path': str(dir_path / NAME), 'inode': selected.st_ino})
        if remove_dir:
            before_rmdir = metadata(dir_path, dir_path.name, parent_fd)
            if (identity(before_rmdir) != identity(folder) or before_rmdir.st_uid != UID
                    or stat.S_IMODE(before_rmdir.st_mode) != 0o700 or names(folder_fd)):
                raise ValueError(f'Directory changed immediately before removal {dir_path}')
            os.rmdir(dir_path.name, dir_fd=parent_fd)
            try:
                os.stat(dir_path.name, dir_fd=parent_fd, follow_symlinks=False)
            except FileNotFoundError:
                emit('SUPP05_FOLDER_AFTER', {'path': str(dir_path), 'state': 'absent'})
            else:
                raise ValueError(f'Target directory is still present {dir_path}')
        else:
            emit('SUPP05_FOLDER_AFTER', {'path': str(dir_path), 'state': 'directory', 'entries': names(folder_fd)})


def preserved():
    output = {}
    with directory(HOME) as home_fd:
        for name in PRESERVE:
            info = os.stat(name, dir_fd=home_fd, follow_symlinks=False)
            if not stat.S_ISREG(info.st_mode) or info.st_uid != UID:
                raise ValueError(f'Unexpected staging artifact state for {name}')
            output[name] = (identity(info), info.st_size, info.st_mtime_ns)
    return output


def self_test():
    for _path, _mount, expected, _delete_dir, receipt in TARGETS:
        valid = {'mode': stat.S_IFREG | 0o600, 'owner_uid': UID, 'links': 1, 'size': SIZE, 'mtime_ns': time_ns(expected)}
        assert check_file(valid, expected)
        wrong = {'mode': stat.S_IFLNK | 0o600, 'owner_uid': UID + 1, 'links': 2, 'size': SIZE - 1,
                 'mtime_ns': time_ns(expected) - 1}
        for field, bad in wrong.items():
            assert not check_file({**valid, field: bad}, expected)
        emit('SUPP05_SELF_TEST', {'prior_receipt': receipt, 'passing': 1, 'single_field_rejections': sorted(wrong)})


def main():
    mode, = sys.argv[1:]
    if mode == 'self-test':
        self_test()
        return
    if mode not in ('audit', 'apply') or os.getuid() != UID or pwd.getpwuid(UID).pw_name != 'thsxw':
        raise ValueError('Wrong operation mode or remote account')
    address = subprocess.run(['ip', '-j', '-4', 'address', 'show'], capture_output=True, text=True, check=True)
    if not any(a['local'] == '10.4.42.241' for row in json.loads(address.stdout) for a in row.get('addr_info', [])):
        raise ValueError('Local address does not match bound host 241')
    emit('SUPP05_HOST', {'address': '10.4.42.241', 'hostname': socket.gethostname(), 'uid': UID, 'mode': mode})
    protected = preserved()
    for dir_path, mount, *_ in TARGETS:
        space(mount, 'before')
    for target in TARGETS:
        inspect(*target, 'audit')
    if mode == 'apply':
        for target in TARGETS:
            inspect(*target, 'apply')
        if preserved() != protected:
            raise ValueError('Preserved task artifacts changed during cleanup')
        emit('SUPP05_PRESERVED', protected)
        for dir_path, mount, *_ in TARGETS:
            space(mount, 'after')
    emit('SUPP05_CLEANUP_COMPLETE', {'mode': mode})


if __name__ == '__main__':
    main()
CL722_SUPP05_PY
date -Ins
