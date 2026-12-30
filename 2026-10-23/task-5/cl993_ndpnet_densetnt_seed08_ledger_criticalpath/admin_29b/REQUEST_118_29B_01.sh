nvidia-smi --help >/dev/null 2>&1 || exit 71
set -eu
exec /usr/bin/python3 -IBS - 2>/dev/null <<'DENSE29B'
"""DENSE118_W09_29B_01. Inert until the separate, single operator issue."""
import os
import stat
import sys

CHOICE = '/home/thsxw/dense_subset118_20261214/BASELINE'
ZERO = '/home/thsxw/dense_n2zero118_20261214/FINISHED_36'


class Refuse(Exception):
    pass


def require(ok):
    if not ok:
        raise Refuse()


def key(f):
    return (f.st_dev, f.st_ino, f.st_mode, f.st_uid, f.st_nlink,
            f.st_size, f.st_mtime_ns, f.st_ctime_ns)


def inode(f):
    return f.st_dev, f.st_ino, f.st_mode, f.st_uid


def run(fs):
    require(fs.geteuid() == fs.getuid() and fs.getuid() != 0)
    dirs = fs.O_RDONLY | fs.O_DIRECTORY | fs.O_NOFOLLOW | fs.O_CLOEXEC
    file_mode = fs.O_RDONLY | fs.O_NOFOLLOW | fs.O_CLOEXEC | fs.O_NONBLOCK
    nodes, edges, files = {}, [], []
    root = fs.open('/', dirs)
    nodes['/'] = root
    try:
        answers = []
        for target in (CHOICE, ZERO):
            components = target.split('/')
            require(len(components) == 5 and components[:2] == ['', 'home'])
            require(all(n not in ('', '.', '..') for n in components[1:]))
            parent, prefix = root, '/'
            for name in components[1:-1]:
                prefix += name + '/'
                if prefix not in nodes:
                    try:
                        a = fs.stat(name, dir_fd=parent, follow_symlinks=False)
                    except FileNotFoundError:
                        if name != components[-2]:
                            raise Refuse()
                        answers.append('ROOT_MISSING')
                        break
                    require(stat.S_ISDIR(a.st_mode))
                    fd = fs.open(name, dirs, dir_fd=parent)
                    nodes[prefix] = fd
                    require(inode(a) == inode(fs.fstat(fd)))
                    edges.append((parent, name, fd, inode(a)))
                parent = nodes[prefix]
            else:
                require(fs.fstat(parent).st_uid == fs.geteuid())
                leaf = components[-1]
                try:
                    a = fs.stat(leaf, dir_fd=parent, follow_symlinks=False)
                except FileNotFoundError:
                    answers.append('MISSING')
                    continue
                require(stat.S_ISREG(a.st_mode) and a.st_nlink == 1 and a.st_uid == fs.geteuid())
                files.append((parent, leaf, key(a)))
                if target == ZERO:
                    require(a.st_size > 0)
                    answers.append('PRESENT')
                    continue
                require(target == CHOICE and a.st_size in (8, 10))
                fd = fs.open(leaf, file_mode, dir_fd=parent)
                try:
                    require(key(fs.fstat(fd)) == key(a))
                    raw = fs.read(fd, 11)
                    require(len(raw) == a.st_size and key(fs.fstat(fd)) == key(a))
                finally:
                    fs.close(fd)
                labels = {b'main118\n': 'main118', b'reader133\n': 'reader133'}
                require(raw in labels)
                answers.append(labels[raw])
        for fd, name, expected in files:
            require(key(fs.stat(name, dir_fd=fd, follow_symlinks=False)) == expected)
        for parent, name, fd, expected in reversed(edges):
            require(inode(fs.stat(name, dir_fd=parent, follow_symlinks=False)) ==
                    inode(fs.fstat(fd)) == expected)
        require(len(answers) == 2)
        return 'W09 BASELINE=' + answers[0] + ' ZERO_MARK=' + answers[1]
    finally:
        for fd in reversed(list(nodes.values())):
            fs.close(fd)


def response(fs):
    try:
        line = run(fs)
        return (0 if 'MISSING' not in line else 3), line
    except BaseException:
        return 4, 'W09 UNVERIFIED'


if __name__ == '__main__':
    status, line = response(os)
    print(line, flush=True)
    sys.exit(status)
DENSE29B
