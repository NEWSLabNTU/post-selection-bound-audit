"""Exercise the exact cleanup control flow on path metadata held in memory."""

import stat
from contextlib import contextmanager
from pathlib import PurePosixPath
from types import SimpleNamespace
from unittest.mock import patch

import supp05_cleanup_241 as cleanup


def fixture():
    entries = {}
    calls = []
    for folder, _mount, stamp, _directory, index in cleanup.TARGETS:
        device = index + 2000
        entries[folder] = row(device, index, 4096, 10, stat.S_IFDIR | 0o700, 2)
        entries[folder / cleanup.NAME] = row(device, index + 10, cleanup.SIZE, cleanup.time_ns(stamp), stat.S_IFREG | 0o600, 1)
    for index, name in enumerate(cleanup.PRESERVE, 400):
        p = cleanup.HOME / name
        entries[p] = row(entries[cleanup.HOME].st_dev, index, 11, 10, stat.S_IFREG | 0o600, 1)
    return entries, calls


def row(dev, inode, nbytes, mtime, mode, links):
    return SimpleNamespace(st_dev=dev, st_ino=inode, st_size=nbytes, st_mtime_ns=mtime, st_ctime_ns=mtime,
                           st_mode=mode, st_uid=cleanup.UID, st_nlink=links, st_blocks=nbytes // 512)


def exercise(entries, calls):
    @contextmanager
    def open_directory(path):
        yield path

    def read(name, dir_fd, follow_symlinks):
        assert not follow_symlinks
        try:
            return entries[dir_fd / name]
        except KeyError as err:
            raise FileNotFoundError(name) from err

    def contents(fd):
        return sorted(path.name for path in entries if path.parent == fd)

    def remove(action, name, dir_fd):
        p = dir_fd / name
        if action == 'directory':
            assert not contents(p)
        calls.append((action, str(p)))
        del entries[p]

    def run(argv, **_kwargs):
        if argv[0] == 'ip':
            return SimpleNamespace(stdout='[{"addr_info":[{"local":"10.4.42.241"}]}]', stderr='')
        assert argv[0] == 'findmnt'
        target = PurePosixPath(argv[-1])
        mount = next(values[1] for values in cleanup.TARGETS if values[0] == target)
        return SimpleNamespace(stdout=mount + '\n', stderr='')

    sandbox = SimpleNamespace(getuid=lambda: cleanup.UID, fstat=entries.__getitem__, stat=read, listdir=contents,
                              unlink=lambda name, dir_fd: remove('file', name, dir_fd),
                              rmdir=lambda name, dir_fd: remove('directory', name, dir_fd),
                              statvfs=lambda _mount: SimpleNamespace(f_bavail=9, f_frsize=4096))
    account = SimpleNamespace(getpwuid=lambda _uid: SimpleNamespace(pw_name='thsxw'))
    with (patch.object(cleanup, 'directory', open_directory), patch.object(cleanup, 'os', sandbox),
          patch.object(cleanup, 'pwd', account), patch.object(cleanup, 'subprocess', SimpleNamespace(run=run)),
          patch.object(cleanup, 'sys', SimpleNamespace(argv=['cleanup', 'apply']))):
        cleanup.main()


def main():
    entries, calls = fixture()
    exercise(entries, calls)
    assert calls == [('file', str(cleanup.TOSHIBA / cleanup.NAME)), ('directory', str(cleanup.TOSHIBA)),
                     ('file', str(cleanup.HOME / cleanup.NAME))]
    assert cleanup.HOME in entries and all(cleanup.HOME / name in entries for name in cleanup.PRESERVE)
    cleanup.emit('SUPP05_REHEARSAL_PASS', {'operations': calls, 'preserved_artifact_count': len(cleanup.PRESERVE)})
    for case in ('extra_toshiba_entry', 'changed_home_mtime'):
        entries, calls = fixture()
        if case == 'extra_toshiba_entry':
            entries[cleanup.TOSHIBA / 'unexpected.bin'] = entries[cleanup.TOSHIBA / cleanup.NAME]
        else:
            entries[cleanup.HOME / cleanup.NAME].st_mtime_ns += 1
        try:
            exercise(entries, calls)
        except ValueError as err:
            assert not calls
            cleanup.emit('SUPP05_REHEARSAL_REFUSAL', {'case': case, 'error': str(err), 'operations': calls})
        else:
            raise AssertionError(f'Rehearsal accepted {case}')


if __name__ == '__main__':
    main()
