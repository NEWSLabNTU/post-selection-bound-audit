"""Walk the rehearsal import closure in an isolated, bytecode-disabled process."""
import argparse
import hashlib
import importlib
import json
import os
from pathlib import Path
import sys


def read_bound(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError('binding digest')
    return json.loads(data)


def within(path, roots):
    return any(path == r or r in path.parents for r in roots)


def walk(plan, phase, cfg=None, fixture=False):
    if not sys.dont_write_bytecode:
        raise ValueError('bytecode writes must be disabled')
    if plan['purpose'] != ('fixture' if fixture else 'CL436-A-standin'):
        raise ValueError('import walk purpose')
    allowed = tuple(map(Path, plan['allowed_roots']))
    protected = tuple(map(Path, plan['protected_roots']))
    violations = []
    calls = []

    def audit(event, args):
        if event != 'open' or isinstance(args[0], int):
            return
        filename, _, flags = args
        path = Path(os.path.abspath(os.fsdecode(filename)))
        if within(path, protected) or not within(path, allowed):
            violations.append('scope')
            raise PermissionError('import read outside approved roots')
        resolved = path.resolve()
        if (within(resolved, protected) or not within(resolved, allowed)
                or flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND)):
            violations.append('scope')
            raise PermissionError('import open denied')

    def rejected(*args, **kwargs):
        calls.append('provider')
        raise RuntimeError('provider called by import walk')

    def identify():
        added = set(sys.modules) - before
        modules = {}
        for name in sorted(added):
            module = sys.modules[name]
            path = getattr(module, '__file__', None)
            if path is None:
                modules[name] = None
                continue
            p = Path(os.path.abspath(path))
            if within(p, protected) or not within(p, allowed):
                raise PermissionError('module origin outside approved roots')
            modules[name] = [str(p.resolve()), hashlib.sha256(p.read_bytes()).hexdigest()]
        before.update(added)
        return {'modules': modules, 'sys_path': list(sys.path)}

    def mods(*names):
        for name in names:
            importlib.import_module(name)

    def forbid_provider():
        from womdr import provider

        provider.select_provider = provider.consume_attempt = rejected
        provider.RealProvider.__init__ = provider.SyntheticProvider.__init__ = rejected

    def joint_s1():
        from womdr import projection_sign_joint as joint

        joint.load_core()
        joint.wording()

    if fixture:
        steps = [('fixture_import', lambda: mods(plan['fixture_module']))]
    elif phase == 'seed':
        steps = [
            ('entry', lambda: mods('womdr.seed_main', 'womdr.hooks')),
            ('provider_guard', forbid_provider),
            ('hooks', lambda: sys.modules['womdr.hooks'].default_hooks(cfg)),
            ('bound', lambda: sys.modules['womdr.seed_main'].bound_modules(cfg)),
            ('preflight', lambda: mods('adapters', 'features')),
            ('projection', lambda: sys.modules['womdr.projection_sign'].load_core()),
            ('item12', lambda: mods('cl240_core', 'cl247_core', 'cl253_core')),
            ('arms', lambda: mods('adapters', 'analysis_core', 'cl240_core', 'cl243_core', 'cl259_core',
                                  'cl298_core', 'stand_in', 'cl162.core', 'features')),
            ('noise', lambda: mods('cl247_core', 'womdr.wrappers')),
        ]
    else:
        steps = [
            ('entry', lambda: mods('womdr.joint_main')),
            ('provider_guard', forbid_provider),
            ('thresholds_wrappers', lambda: mods('womdr.release', 'cl172_analysis')),
            ('integrity', lambda: mods('womdr.step1a', 'womdr.item11', 'womdr.readings', 'cl253_core')),
            ('projection', joint_s1),
        ]

    expected = plan['expected'][phase]
    if set(expected) != {name for name, _ in steps}:
        raise ValueError('incomplete import checkpoints')
    sys.addaudithook(audit)
    before = set(sys.modules)
    count = 0
    for stage, operation in steps:
        operation()
        observed = identify()
        if observed != expected[stage] or violations or calls:
            raise ValueError('loaded module or search-path mismatch at ' + stage)
        count += len(observed['modules'])
    return {'phase': phase, 'status': 'pass', 'module_count': count, 'provider_calls': len(calls),
            'disallowed_opens': len(violations)}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('phase', choices=('seed', 'joint'))
    p.add_argument('plan', type=Path)
    p.add_argument('sha256')
    p.add_argument('--fixture', action='store_true')
    args = p.parse_args()
    try:
        plan = read_bound(args.plan, args.sha256)
        cfg = None
        if not args.fixture:
            cfg_path = Path(plan['config']['path'])
            if not within(cfg_path, tuple(map(Path, plan['allowed_roots']))) or within(
                    cfg_path, tuple(map(Path, plan['protected_roots']))) or cfg_path.resolve() != cfg_path:
                raise ValueError('config path scope')
            cfg = read_bound(cfg_path, plan['config']['sha256'])
        print(json.dumps(walk(plan, args.phase, cfg, args.fixture), sort_keys=True))
    except Exception as exc:
        print(json.dumps({'phase': args.phase, 'status': 'refused', 'category': type(exc).__name__}))
        raise SystemExit(1)
