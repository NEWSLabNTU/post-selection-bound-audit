"""Stand-in only (CL436 supplement 10): the production entry with call counters around the S1 analysis, and the
injections of the tamper tests. Never used by a real read.

  python -B -m standin.entry_counted --count-out FILE [--inject NAME] -- <womdr.entry arguments>

Scopes: 'prepare' and 'run' of the seed hook, 'joint' of the cross-seed analysis, 'host' for everything else. Counted in
every scope (the host scope is the positive control):
  provider     select_provider; construction of either provider; consume_attempt
  truth_entry  scan and annotations of either provider; opens of the stand-in truth file
  cache_build  Cache construction and load; prepare_mapping; shared matrix construction
  selection    cl240_core.donor_pools and cl240_core.stream
Every file open inside an analysis scope is classified by location; 'other' must stay empty.
Injections (seed hook or joint only): raise_mid, donor_mutate, prepare_error, write_error, joint_error.
"""
import argparse
import functools
import json
import os
import sys

SCOPE = ['host']
COUNT = {}
OPENED = {}
ROOTS = {}


def bump(label):
    d = COUNT.setdefault(SCOPE[-1], {})
    d[label] = d.get(label, 0) + 1


def counted(obj, name, label):
    fn = getattr(obj, name)

    @functools.wraps(fn)
    def wrapper(*a, **kw):
        bump(label)
        return fn(*a, **kw)
    setattr(obj, name, wrapper)


def scoped(obj, name, scope):
    fn = getattr(obj, name)

    @functools.wraps(fn)
    def wrapper(*a, **kw):
        SCOPE.append(scope)
        try:
            bump('analysis_calls')
            return fn(*a, **kw)
        finally:
            SCOPE.pop()
    setattr(obj, name, wrapper)


def under(path, root):
    return bool(root) and (path == root or path.startswith(root.rstrip(os.sep) + os.sep))


def audit(event, args):
    if event != 'open' or not isinstance(args[0], (str, bytes)):
        return
    path = os.path.realpath(os.fsdecode(args[0]))
    if path == ROOTS.get('truth'):
        bump('truth_entry:standin_file_open')
    if SCOPE[-1] == 'host':
        return
    d = OPENED.setdefault(SCOPE[-1], {'formal_ledger': 0, 'package': 0, 'run_root': 0, 'python_env': 0, 'other': []})
    for kind in ('formal_ledger', 'run_root', 'package', 'python_env'):
        if under(path, ROOTS.get(kind)):
            d[kind] += 1
            return
    d['other'].append(path)


def install(inject):
    import cl240_core as C
    from womdr import census, inputs, provider, seed_main
    from womdr import draws
    from womdr import projection_sign as PS
    from womdr import projection_sign_joint as PJ
    for mod in (provider, seed_main):
        counted(mod, 'select_provider', 'provider:select_provider')
    counted(provider, 'consume_attempt', 'provider:consume_attempt')
    for cls in (provider.SyntheticProvider, provider.RealProvider):
        counted(cls, '__init__', 'provider:construct')
        counted(cls, 'scan', 'truth_entry:scan')
        counted(cls, 'annotations', 'truth_entry:annotations')
    counted(inputs.Cache, '__init__', 'cache_build:Cache')
    counted(inputs.Cache, 'load', 'cache_build:Cache.load')
    counted(census, 'prepare_mapping', 'cache_build:prepare_mapping')
    counted(draws, 'build_matrix', 'cache_build:build_matrix')
    counted(C, 'donor_pools', 'selection:donor_pools')
    counted(C, 'stream', 'selection:stream')

    if inject == 'raise_mid':
        import cl485_core as K
        real_add, calls = K.Seed.add, [0]

        def add(self, *a, **kw):
            calls[0] += 1
            if calls[0] == 3:
                raise RuntimeError('injected')
            return real_add(self, *a, **kw)
        K.Seed.add = add
    elif inject == 'donor_mutate':
        real_run = PS.ProjectionSignHook.run

        def run(self, ctx):
            rec = ctx['item12_donors']
            i = next(k for k, d in enumerate(rec['indices']) if len(d))
            changed = [d.copy() for d in rec['indices']]
            changed[i][0] = (changed[i][0] + 1) % len(changed)
            return real_run(self, dict(ctx, item12_donors=dict(rec, indices=changed)))
        PS.ProjectionSignHook.run = run
    elif inject == 'prepare_error':
        def load_core():
            raise RuntimeError('injected')
        PS.load_core = load_core
    elif inject == 'write_error':
        from womdr import writers
        real_json = writers.Writer.json

        def write(self, rel, obj, classes):
            if rel.endswith('/PROJECTION_SIGN.json') and rel.startswith('seed/'):
                raise RuntimeError('injected')
            return real_json(self, rel, obj, classes)
        writers.Writer.json = write
    elif inject == 'joint_error':
        def build(*a, **kw):
            raise RuntimeError('injected')
        PJ.build = build
    scoped(PS.ProjectionSignHook, 'prepare', 'prepare')
    scoped(PS.ProjectionSignHook, 'run', 'run')
    scoped(PJ, 'run', 'joint')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--count-out', required=True)
    ap.add_argument('--inject', choices=('raise_mid', 'donor_mutate', 'prepare_error', 'write_error', 'joint_error'))
    ap.add_argument('rest', nargs=argparse.REMAINDER)
    a = ap.parse_args()
    rest = a.rest[1:] if a.rest[:1] == ['--'] else a.rest
    with open(rest[rest.index('--config') + 1], encoding='utf-8') as f:
        cfg = json.load(f)
    ROOTS.update(package=os.path.realpath(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                 run_root=os.path.realpath(rest[rest.index('--root') + 1]), python_env=os.path.realpath(sys.prefix),
                 truth=os.path.realpath(cfg['standin_truth'][0]))
    if 'seed' in rest:
        ROOTS['formal_ledger'] = os.path.realpath(cfg['ledgers'][rest[rest.index('seed') + 1]]['dir'])
    sys.addaudithook(audit)
    install(a.inject)
    from womdr import entry
    rc = entry.main(rest)
    rec = {'argv': rest, 'inject': a.inject, 'rc': rc, 'counts': COUNT, 'opened': OPENED}
    with open(a.count_out, 'x', encoding='utf-8') as f:
        json.dump(rec, f, indent=1, sort_keys=True)
    return rc


if __name__ == '__main__':
    sys.exit(main())
