"""CL1188: runs delete_n1zero118.py (its own bytes, imported) on a stand-in tree on the PC. Replaced: the constants for host, paths, list, total, rate; posix_fadvise (absent on Windows); the device number; the list of open files where a case says so.
Not exercised here: the real sshfs mount, /proc, the real speed. Each case says beforehand which exit code it must give and how many files must be gone."""
import hashlib, importlib.util, os, shutil, socket, sys, tempfile, time
from pathlib import Path
P = Path(__file__).resolve().parents[1] / 'code/delete_n1zero118.py'; bad = 0
print('PROGRAM', hashlib.sha256(P.read_bytes()).hexdigest())
def build(root):
    sp = importlib.util.spec_from_file_location('d', P); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); r = Path(root).resolve().as_posix()
    m.HOST, m.SRC, m.MOUNT, m.MOUNTS, m.COPY, m.OUT = socket.gethostname(), r + '/job/runs', r + '/lab', r + '/mounts', r + '/copy', r + '/out'; m.NAS = m.MOUNT + '/cl1077'; m.RATE = 1e12
    os.posix_fadvise, os.POSIX_FADV_DONTNEED = (lambda *a: None), 4; m.dev = lambda p: 2 if str(p).startswith(m.MOUNT) else 1; m.opened = lambda: []
    new = []
    for i, (n, _, _) in enumerate(m.FILES):
        b = (f'{n} row ' * (50 + i)).encode()
        for base in (m.SRC, m.NAS + '/runs'): os.makedirs(f'{base}/{n}'); Path(f'{base}/{n}/N1_0.sqlite').write_bytes(b)
        Path(f'{m.SRC}/{n}/receipt.json').write_text('{}'); os.utime(f'{m.SRC}/{n}/N1_0.sqlite', (1797200000, 1797200000)); new.append((n, len(b), hashlib.sha256(b).hexdigest()))
    for x in ('cpu_two_20261213T121409', 'pc_a_20261213T121409', 'pc_b_20261213T121409'): os.makedirs(f'{m.SRC}/{x}'); Path(f'{m.SRC}/{x}/N1_0.sqlite').write_bytes(b'other')
    m.FILES, m.TOTAL = new, sum(x[1] for x in new); os.makedirs(m.COPY + '/records')
    Path(m.MOUNTS).write_bytes(f'/dev/sda / ext4 rw 0 0\n{m.REMOTE} {m.MOUNT} fuse.sshfs rw 0 0\n'.encode()); t = '2026-12-14T14:00:00+0800 '
    Path(m.COPY + '/copy.log').write_bytes((''.join(f'{t}READ_BACK {n} {s} {d} SAME 40 MB/s\n' for n, s, d in new) + t + 'COPY_END rc=0\n').encode())
    for q in (m.COPY + '/records/MANIFEST.tsv', m.NAS + '/MANIFEST.tsv'): Path(q).write_bytes(''.join(f'{m.src(n)}\t{m.nas(n)}\t{s}\t{d}\n' for n, s, d in new).encode())
    return m
def start(m, mode):
    try: return m.main(mode)
    except (m.Refuse, OSError) as e: m.say('REFUSED rc=2', str(e)[:200]); return 2
    finally:
        if m.log: m.log.close(); m.log = None
def case(name, rc, gone, change=None, mode='delete', again=None):
    global bad
    root = tempfile.mkdtemp(prefix='cl1188_')
    try:
        m = build(root); others = {x for x in m.tree() if 'receipt' in x or 'cpu_two' in x or '/pc_' in x}
        if change: change(m)
        print('---', name); got = start(m, mode)
        if again: again(m); got = start(m, mode)
        left = sum(os.path.lexists(m.src(n)) for n, _, _ in m.FILES); fine = got == rc and 36 - left == gone and others <= m.tree() and sum(os.path.exists(m.nas(n)) for n, _, _ in m.FILES) >= 35 and (mode == 'delete' or not os.path.exists(m.OUT)); bad += not fine
        print('CASE', 'PASS' if fine else 'FAIL', '|', name, '| exit', got, 'want', rc, '| gone', 36 - left, 'want', gone, '| other files kept', others <= m.tree(), len(others))
    finally: shutil.rmtree(root)
def flip(p): b = bytearray(Path(p).read_bytes()); b[7] ^= 1; t = os.stat(p).st_mtime; Path(p).write_bytes(b); os.utime(p, (t, t))
def sub(p, a, b): t = Path(p).read_bytes().decode(); assert a in t; Path(p).write_bytes(t.replace(a, b).encode())
def unmount_at(k):
    def f(m):
        old, c = m.mounted, [0]
        def g():
            c[0] += 1
            if c[0] == k: Path(m.MOUNTS).write_bytes(b'/dev/sda / ext4 rw 0 0\n')
            old()
        m.mounted = g
    return f
last = lambda m: m.FILES[-1][0]
case('check mode on a good tree', 0, 0, mode='check')
case('delete mode on a good tree', 0, 36)
case('wrong host', 2, 0, lambda m: setattr(m, 'HOST', 'another'))
case('lab drive not mounted, a plain folder in its place', 2, 0, lambda m: Path(m.MOUNTS).write_bytes(b'/dev/sda / ext4 rw 0 0\n'))
case('another remote behind the mount', 2, 0, lambda m: sub(m.MOUNTS, '140.112.28.100', '140.112.28.101'))
case('the copy still runs: no COPY_END', 2, 0, lambda m: sub(m.COPY + '/copy.log', '2026-12-14T14:00:00+0800 COPY_END rc=0\n', ''))
case('the copy ended with rc=3', 2, 0, lambda m: sub(m.COPY + '/copy.log', 'COPY_END rc=0', 'COPY_END rc=3'))
case('one read-back of the copy differs', 2, 0, lambda m: sub(m.COPY + '/copy.log', m.FILES[4][2] + ' SAME', m.FILES[4][2] + ' DIFFERS'))
case('a manifest with another digest', 2, 0, lambda m: sub(m.NAS + '/MANIFEST.tsv', m.FILES[3][2], '0' * 64))
case('one byte of the LAST copy changed: nothing may go', 2, 0, lambda m: flip(m.nas(last(m))))
case('one copy missing', 2, 0, lambda m: os.unlink(m.nas(last(m))))
case('one copy shorter', 2, 0, lambda m: Path(m.nas(last(m))).write_bytes(b'x'))
case('a source changed after the copy began', 2, 0, lambda m: os.utime(m.src(last(m)), (1797230000, 1797230000)))
case('a source with a second name', 2, 0, lambda m: os.link(m.src(last(m)), m.OUT + '_link'))
case('a source is missing and not in the log', 2, 0 + 1, lambda m: os.unlink(m.src(last(m))))
case('source and copy on one device', 2, 0, lambda m: setattr(m, 'dev', lambda p: 1))
case('a file is open in a program', 2, 0, lambda m: setattr(m, 'opened', lambda: [('/proc/1/fd/3', m.src(last(m)))]))
case('the mount goes away at the 11th file while deleting', 4, 10, unmount_at(1 + 36 + 11))
case('the same, mount back, started again: the rest goes', 0, 36, unmount_at(1 + 36 + 11), again=lambda m: Path(m.MOUNTS).write_bytes(f'{m.REMOTE} {m.MOUNT} fuse.sshfs rw 0 0\n'.encode()))
case('a wrong word as mode', 2, 0, mode='remove')
print('TEST_END cases failed', bad); sys.exit(bool(bad))
