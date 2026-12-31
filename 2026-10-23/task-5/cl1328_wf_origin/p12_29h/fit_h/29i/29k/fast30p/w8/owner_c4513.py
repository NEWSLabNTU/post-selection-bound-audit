"""Child adapter only. Use in the authorized, isolated original keeper process.
Parent: supervise_p12_open.supervise('Wayformer', absolute_approved_owner_entry).
Child: raise SystemExit(worker(take_verified, retain_in_memory)).
No alternate launcher, supervisor, file-based grant, data export or fallback.
"""
from hashlib import sha256
from pathlib import Path
import importlib
import os
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
BASE = (ROOT / 'cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py', 'e6ee6339766ff343753d81dd43d186f76d7968063eb9ac97f4c03720db92ebeb')
SUP = (ROOT / 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py', 'c334c2fe150ef13088dc06a1c29d9b1d97794d9b303acc2f1ac86cc2cd4676ec')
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


class Owner:
    def __init__(self, bound, take_verified, retain_in_memory):
        self.z, self.c, self.keeper, _ = bound
        self.pending = take_verified, retain_in_memory

    def __call__(self, run):
        z, c = self.z, self.c
        pair, self.pending = self.pending, None
        z.require(pair is not None and callable(run) and all(map(callable, pair)), 'WF_FRESH')
        take, retain = pair
        z._context()
        pid, exe = c.process()
        sys.addaudithook(z._audit)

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

        # The sole read, fit and meter are owned by C4513's run, reached only here.
        result = run(c.Origin(self.keeper(consume)))
        z.require(take is None and type(result) is dict and tuple(result) == z.COUNT
                  and all(type(v) is tuple and len(v) == 2 and hasattr(v[1], 'fixed')
                          and hasattr(v[1], 'profiled') for v in result.values()),
                  'WF_INCOMPLETE')
        z.require(retain(result) is True, 'WF_CUSTODY')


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
