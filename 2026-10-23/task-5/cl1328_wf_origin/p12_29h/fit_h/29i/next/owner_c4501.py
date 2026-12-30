"""Child adapter only. Use in the authorized, isolated original keeper process.
Parent: supervise_p12.supervise('Wayformer', absolute_approved_owner_entry).
Child: raise SystemExit(worker(take_verified, retain_in_memory)).
No alternate launcher, supervisor, file-based grant, data export or fallback.
"""
from hashlib import sha256
from pathlib import Path
import importlib
import os
import stat
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
BASE = (ROOT / 'cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py', 'c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8')
SUP = (ROOT / 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12.py', '1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad')
_used = False


def _module(binding):
    path, digest = binding
    if path.resolve(strict=True) != path or sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError('WF_BINDING')
    sys.path.insert(0, str(path.parent))
    mod = importlib.import_module(path.stem)
    if Path(mod.__file__).resolve() != path:
        raise ValueError('WF_IMPORT')
    return mod


def bindings():
    z = _module(BASE)
    m, c, keeper = z.load()
    s = _module(SUP)
    z.require(s.meter is m and s.LABELS == z.SECTIONS and c.ROLES == tuple(z.FIELDS),
              'WF_COMMON')
    return z, c, keeper, s


class _Guard:
    """C4501 wraps its duplicated stdout FD after owner returns, not a new path.
    Keep the audit tripwire also on failure. OS-level confinement remains mandatory.
    """
    def __init__(self, z, pipe):
        self.z, self.pipe, self.finished = z, pipe, False

    def __call__(self, event, args):
        if event == 'open' and self.finished and self.pipe is not None:
            fd, mode, flags = args
            if (type(fd) is int and fd > 2 and mode in ('w', 'wb')
                    and type(flags) is int and flags & os.O_WRONLY
                    and not flags & (os.O_RDWR | os.O_APPEND)
                    and os.path.samestat(self.pipe, os.fstat(fd))):
                self.pipe = None
                return
        self.z._audit(event, args)


class Owner:
    def __init__(self, bound, take_verified, retain_in_memory):
        self.z, self.c, self.keeper, _ = bound
        self.pending = take_verified, retain_in_memory
        self.pipe = os.fstat(1)  # captured before worker redirects stdout
        self.z.require(stat.S_ISFIFO(self.pipe.st_mode), 'WF_ADMIN_PIPE')

    def __call__(self, run):
        z, c = self.z, self.c
        pair, self.pending = self.pending, None
        z.require(pair is not None and callable(run) and all(map(callable, pair)), 'WF_FRESH')
        take, retain = pair
        z._context()
        pid, exe = c.process()
        guard = _Guard(z, self.pipe)
        sys.addaudithook(guard)

        def consume():
            nonlocal take
            fn, take = take, None
            z._context()
            z.require(callable(fn) and c.process() == (pid, exe), 'WF_OWNER')
            handoff = fn()
            z.require(type(handoff) is dict and type(handoff.get('complete_no_label')) is dict,
                      'WF_UNPROVED')
            decision = handoff.copy()
            decision['complete_no_label'] = handoff['complete_no_label'].copy()
            z._context()
            z.require(c.process() == (pid, exe), 'WF_OWNER')
            return decision

        try:
            # The sole read, fit and meter are owned by C4501's run, reached only here.
            result = run(c.Origin(self.keeper(consume)))
            z.require(take is None and type(result) is dict and tuple(result) == z.COUNT
                      and all(type(v) is tuple and len(v) == 2 and hasattr(v[1], 'fixed')
                              and hasattr(v[1], 'profiled') for v in result.values()),
                      'WF_INCOMPLETE')
            z.require(retain(result) is True, 'WF_CUSTODY')
        finally:
            guard.finished = True


def worker(take_verified, retain_in_memory):
    """Use the original grant callback and a single in-process acknowledgement.
    take_verified() supplies the verified mapping from owner_next_r2.from_authority.
    Neither callback may sign, discover sources or create a persistent result here.
    """
    global _used
    if _used:
        raise RuntimeError('WF_WORKER_USED')
    _used = True
    bound = bindings()
    return bound[3].worker('Wayformer', Owner(bound, take_verified, retain_in_memory))
