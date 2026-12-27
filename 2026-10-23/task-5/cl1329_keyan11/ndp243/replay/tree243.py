"""Research 11: listing of every file under some folders, and what differs between two listings. Reads names and stat only."""
import os


def tree(roots):  # path: size, modification time, change time, inode
    t = {}
    for root in roots:
        for d, _, fs in os.walk(root):
            for n in fs:
                p = os.path.join(d, n); s = os.lstat(p); t[p] = [s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_ino]
    return t


def changed(a, b): return sorted(p for p in set(a) | set(b) if a.get(p) != b.get(p))
