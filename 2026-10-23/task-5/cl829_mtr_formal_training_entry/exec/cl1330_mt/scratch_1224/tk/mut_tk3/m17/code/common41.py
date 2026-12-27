"""What the steps of the first read share: the checked release, the folders of the run, the input reader, the registered draws and
the two label-free channels. Every opening of F and C, first or later, goes through Source.formal() and Source.certificate()."""
import importlib.util
import os
import signal
import socket
import sys
import time
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

import ledger41
import release41
from primary_local.paired_feed import Pair
from store41 import POSIX, Refused, need, put, sha, sync, wire

HERE = Path(__file__).resolve().parent
if POSIX:                                                # where it is ignored, every child seems to end with 0
    signal.signal(signal.SIGCHLD, signal.SIG_DFL)
SEEDS = (20261006, 20261007, 20261008)
clock = lambda: time.strftime('%Y-%m-%dT%H:%M:%S%z')


def say(**what):
    """States, seeds and categories only. A line that cannot be written ends nothing."""
    try:
        print(wire(dict(at=clock(), **what)).decode(), end='', flush=True)
    except OSError:
        pass


def fault(e):
    """Class and places. The text of a foreign exception may hold a value and is left out."""
    where, t = [], e.__traceback__
    while t:
        where.append([Path(t.tb_frame.f_code.co_filename).name, t.tb_lineno, t.tb_frame.f_code.co_name])
        t = t.tb_next
    return dict(kind=type(e).__name__, category=str(e) if isinstance(e, Refused) else 'none', where=where[-12:])


def whole(path, data):
    """put(), but the name appears only when every byte is on the disk: a process that dies leaves no part under it."""
    k = 1
    while os.path.lexists(new := path.with_name('%s.new_%d' % (path.name, k))):
        k += 1
    if os.path.lexists(path):
        raise FileExistsError(path.name)
    pin = put(new, data)
    os.rename(new, path)
    sync(path.parent)
    return pin


def peak_mb():
    if POSIX:
        import resource
        return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
    import ctypes

    class C(ctypes.Structure):
        _fields_ = [('cb', ctypes.c_ulong), ('faults', ctypes.c_ulong)] + [(k, ctypes.c_size_t) for k in ('peak', 'now', 'a', 'b', 'c', 'd', 'e', 'f')]
    c = C()
    c.cb = ctypes.sizeof(c)
    ctypes.windll.kernel32.GetCurrentProcess.restype = ctypes.c_void_p
    ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(ctypes.windll.kernel32.GetCurrentProcess()), ctypes.byref(c), c.cb)
    return round(c.peak / 2 ** 20)


def release(path, expected):
    return release41.check(Path(path), expected, now_ns=time.time_ns(), code_root=HERE,
                           host=socket.gethostname(), uid=os.getuid() if POSIX else 0, interpreter=Path(sys.executable))


class Run:
    """Folders and names of one run. Nothing outside root and the run's folder below spare_root is ever written."""

    def __init__(self, rel):
        self.rel, self.doc = rel, rel.doc
        self.root = Path(rel.doc['root'])
        self.admin, self.orders, self.joint = (self.root / x for x in ('admin', 'orders', 'joint'))
        self.spare = None if rel.doc['spare_root'] == 'none' else Path(rel.doc['spare_root']) / rel.doc['run']

    def records(self, seed, spare=False):
        return (self.spare if spare else self.root) / ('records_%d' % seed)

    def path(self, kind, seed, k=None):
        return self.admin / ('%s_%s%s.json%s' % (kind, seed, '' if k is None else '_%02d' % k, 'l' if kind == 'ACCESS' else ''))


def reader(rel, step):
    """The input files: from disk, or in a rehearsal from what its own module offers."""
    r = rel.doc.get('rehearsal')
    files = ledger41.Files()
    if r and r['module'] != 'none':
        need(rel.mode == 'made-up', 'rehearsal_module')
        p = Path(r['module']['path'])
        need(sha(p.read_bytes()) == r['module']['sha256'], 'rehearsal_module')
        spec = importlib.util.spec_from_file_location('rehearsal_module', p)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        files = m.files(rel.doc, step) or files
    d = rel.doc
    return ledger41.Source(files, d['inputs'], d['ledgers'], d['counts'], d['science']['cv_rule'])


def registered(n):
    """The shared scene draws, row-contiguous, one stream."""
    rng = np.random.Generator(np.random.PCG64(20261115))
    out = np.empty((20000, n), np.int16)
    for k in range(0, 20000, 100):
        out[k:k + 100] = rng.integers(0, n, size=(100, n))
    return out


def binding(src, doc, seed):
    a = doc['ledgers'][str(seed)]
    return NS(seed=seed, counts=tuple(doc['counts']), index=src.index, F=a['F']['receipt'], C=a['C']['receipt'],
              O=a['O']['closed'], O_CERT=a['O_CERT']['closed'])


def paired(src, doc, seed):
    a = doc['ledgers'][str(seed)]
    return Pair(binding(src, doc, seed), dict(main=dict(formal=a['F']['receipt'], certificate=a['C']['receipt']), order=dict(
        seed=seed, precision='highest', release=False, checkpoint=a['checkpoint_sha256'], O=a['O'], O_CERT=a['O_CERT'])))


def formal(src, seed, pair, y=None, selected=None, annotated=None):
    """F beside O: (m, raw, y, cv, order xy). annotated: per window, whether the source has an annotation; the reader compares it with selected."""
    def rows():
        for i, (m, raw, side, oside, oarr) in enumerate(src.formal(seed)):
            m.selected_ids, m.has_annotation = (selected[i], annotated[i]) if selected else (None, False)
            yield (m, raw, y[i] if y else None, src.cv[i]), side, oside, oarr
    return pair.formal(rows())


def certificate(src, seed, pair):
    """C beside O_CERT: (m, raw), its order rows through pair.orders()."""
    return pair.certificate(((m, raw), side, oside, oarr) for m, raw, side, oside, oarr in src.certificate(seed))


def again(src, seed, arm):
    """One more opening of F or C: (m, raw), no label, no order ledger."""
    return ((m, raw) for m, raw, *_ in (src.formal if arm == 'F' else src.certificate)(seed, order=False))


def second_view(src, seed, y):
    """F opened once more for the separately written second path."""
    for i, (m, raw) in enumerate(again(src, seed, 'F')):
        ctx, speed = ledger41.context(m)
        yield m, raw, ctx, speed, y[i]


def lock(path, word):
    """Held as long as the returned file is open; no child inherits it."""
    f = open(path, 'a+b')
    try:
        if POSIX:
            import fcntl
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        else:
            import msvcrt
            f.seek(0)
            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
    except OSError:
        f.close()
        raise Refused(word) from None
    f.truncate(0)
    f.write(b'%d\n' % os.getpid())                        # so that a person finds the process
    f.flush()
    return f


def stage(src, doc, seed, table, draws, truth, sink, tolerance):
    """The whole stage of a seed: as it is read, and as prelabel41 rehearses it. truth() -> (y, selected, annotated), asked at the first window of F."""
    import staged_r11 as staged
    pair, held = paired(src, doc, seed), []

    def stream():
        held[:] = truth()
        yield from formal(src, seed, pair, *held)

    def second():
        yield from second_view(src, seed, held[0])
    view = NS(seed=seed, model='MTR', cuts=src.cuts, table=table, tolerance=tolerance, stream=stream(), independent=second())
    cert = NS(seed=seed, ordered=src.ids, stream=certificate(src, seed, pair))
    return staged.seed_stage(seed, src.ids, src.origin, view, draws, cert, pair.orders(), sink, binding(src, doc, seed))


def line(path):
    """Administrative record of a private sink: one fsynced line per event."""
    def add(event):
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND | getattr(os, 'O_BINARY', 0) | getattr(os, 'O_NOFOLLOW', 0), 0o600)
        try:
            os.write(fd, wire(dict(event, at=clock())))
            os.fsync(fd)
        finally:
            os.close(fd)
    return add


def tolerance(doc):
    return tuple(float(x) for x in doc['science']['tolerance'])


def free_gb(path):
    import shutil
    return shutil.disk_usage(path).free / 1e9


def available_gb():
    if not POSIX:
        return float('inf')
    for x in Path('/proc/meminfo').read_text().splitlines():
        if x.startswith('MemAvailable:'):
            return int(x.split()[1]) * 1024 / 1e9
    raise Refused('memory_unknown')
