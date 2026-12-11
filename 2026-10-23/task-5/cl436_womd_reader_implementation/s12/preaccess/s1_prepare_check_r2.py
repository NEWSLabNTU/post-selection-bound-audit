"""CL436 supplement 12, T3: pre-access self-check of the S1 (projection-sign) analysis. No truth, no provider, no writes.
Supersedes s11/preaccess/s1_prepare_check.py (a4713258...), which stays unchanged: adds the joint child (supplement 12
section 4, review A2). The launch and seed children decide what they decided before.

  cd <package root> && python -B s1_prepare_check_r2.py --config CFG --config-sha SHA256 --package-root <package root>

Run it with exactly the environment of the formal launch (interpreter, PYTHONPATH, variables). It prints one JSON line.
Return code 0 only if every condition below holds; 1 otherwise. Three child processes, because an import, once it has
succeeded, stays in the process:

  launch  the launch environment alone.
          S1 prepare for every seed returns the core and no failure category; the cross-seed module can load the core
          and cut its wording from the bound registration.
  seed    as a seed process does it: seed_main.bound_modules(cfg) first, which puts cfg['frozen_dir'] in front of
          sys.path, then S1 prepare for every seed returns the core and no failure category.
  joint   as the joint process does it: the launch environment, womdr.joint_main imported first. Two separate items, each
          of which must succeed: projection_sign_joint.load_core() and projection_sign_joint.wording().

In all children:
  - the configured stages contain the S1 stage, and the module is the packaged one (for launch and seed: the hook, not
    the substitute of a failed import);
  - both provider constructors, select_provider and consume_attempt are replaced by refusals; calls are counted and
    must be zero;
  - every file open through Python is audited. A protected location (cfg standin_truth, cfg protected_roots) may never
    be opened: the open is refused. Any other file must be code or configuration: the package, the interpreter,
    PYTHONPATH, frozen_dir, scorer_dir, the bound code files, the configuration. The number of other files opened must
    be zero; those are counted afterwards, not refused.
Only counts and bounded category labels are printed, never a path of an opened file.
"""
import argparse
import hashlib
import json
import os
import site
import subprocess
import sys

SEEDS = (20261006, 20261007, 20261008)
STAGE = 'projection_sign'
PHASES = ('launch', 'seed', 'joint')


def inside(path, root):
    return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def child(phase, config, package):
    sys.path[0] = os.getcwd()                             # as `python -m womdr.entry` started in the package root
    with open(config, encoding='utf-8') as f:
        cfg = json.load(f)
    real = os.path.realpath
    protected = [real(p) for p in cfg.get('protected_roots') or []]
    if cfg.get('standin_truth'):
        protected.append(real(cfg['standin_truth'][0]))
    allowed = [package, real(config), real(__file__), real(sys.prefix), real(sys.base_prefix),
               real(site.getusersitepackages())]
    allowed += [real(p) for p in os.environ.get('PYTHONPATH', '').split(os.pathsep) if p]
    allowed += [real(cfg[k]) for k in ('frozen_dir', 'scorer_dir') if cfg.get(k)]
    allowed += [real(v[0]) for v in (cfg.get('bound_code') or {}).values()]
    seen = {'opened': 0, 'protected': 0, 'other': 0, 'provider_calls': 0}

    def audit(event, args):
        if event != 'open' or not isinstance(args[0], (str, bytes)):
            return
        path = real(os.fsdecode(args[0]))
        seen['opened'] += 1
        if any(inside(path, r) for r in protected):
            seen['protected'] += 1
            raise PermissionError('protected location')
        if not any(inside(path, r) for r in allowed):
            seen['other'] += 1

    def refuse(*a, **kw):
        seen['provider_calls'] += 1
        raise PermissionError('no provider in this check')

    sys.addaudithook(audit)
    out = {'category': None, 'stage_configured': STAGE in (cfg.get('stages') or []), 'packaged_hook': False}
    if phase == 'joint':
        out.update(joint_core=None, joint_wording=None)
    else:
        out.update(seeds={}, joint_category=None)
    try:
        from womdr import provider
        provider.select_provider = provider.consume_attempt = refuse
        provider.SyntheticProvider.__init__ = provider.RealProvider.__init__ = refuse
        if phase == 'joint':
            from womdr import joint_main                  # noqa: F401  the joint step of womdr.entry imports it first
            from womdr import projection_sign_joint as joint
            out['packaged_hook'] = real(joint.__file__) == os.path.join(package, 'womdr', 'projection_sign_joint.py')
            for key, call in (('joint_core', joint.load_core), ('joint_wording', joint.wording)):
                try:
                    call()
                    out[key] = {'ok': True, 'category': None}
                except Exception as e:
                    out[key] = {'ok': False, 'category': joint.category_of(e)}
        else:
            seed_main = None
            if phase == 'seed':
                from womdr import seed_main
                seed_main.select_provider = refuse
            from womdr import hooks
            hook = hooks.default_hooks({'stages': [STAGE]})[0]
            module = sys.modules.get(type(hook).__module__)
            out['packaged_hook'] = type(hook).__name__ == 'ProjectionSignHook' and \
                real(module.__file__) == os.path.join(package, 'womdr', 'projection_sign.py')
            if seed_main is not None:
                seed_main.bound_modules(cfg)
            for s in SEEDS:
                got = hook.prepare(s, cfg, None, None)
                out['seeds'][str(s)] = {'core': got.get('core') is not None,
                                        'category': got.get('category', 'substitute_hook')}
            if phase == 'launch':
                from womdr import projection_sign_joint as joint
                try:
                    joint.load_core()
                    joint.wording()
                except Exception as e:
                    out['joint_category'] = joint.category_of(e)
    except Exception as e:
        out['category'] = 'check_' + type(e).__name__[:40]
    out.update(seen)
    if phase == 'joint':
        good = all((out[k] or {}).get('ok') is True for k in ('joint_core', 'joint_wording'))
    else:
        good = out['joint_category'] is None and len(out['seeds']) == len(SEEDS) and \
            all(v['core'] and v['category'] is None for v in out['seeds'].values())
    out['pass'] = good and out['category'] is None and out['stage_configured'] and out['packaged_hook'] and \
        not (out['protected'] or out['other'] or out['provider_calls'])
    print(json.dumps(out, sort_keys=True))
    return 0 if out['pass'] else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--config-sha', required=True)
    ap.add_argument('--package-root', required=True)
    ap.add_argument('--phase', choices=PHASES, help='internal: one child')
    a = ap.parse_args()
    package = os.path.realpath(a.package_root)
    if a.phase:
        return child(a.phase, a.config, package)
    out = {'pass': False, 'category': None, 'phases': {}}
    with open(a.config, 'rb') as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    if digest != a.config_sha:
        out['category'] = 'config_digest'
    elif os.path.realpath(os.getcwd()) != package or not sys.dont_write_bytecode:
        out['category'] = 'launch_form'                    # must start in the package root, with -B
    else:
        for phase in PHASES:
            argv = [sys.executable, '-B', os.path.abspath(__file__), '--config', a.config, '--config-sha', a.config_sha,
                    '--package-root', package, '--phase', phase]
            try:
                p = subprocess.run(argv, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=600)
                one = json.loads(p.stdout.strip().splitlines()[-1])
                one['rc'] = p.returncode
                one['pass'] = bool(one['pass'] and p.returncode == 0)
            except Exception as e:
                one = {'pass': False, 'category': 'child_' + type(e).__name__[:40]}
            out['phases'][phase] = one
        out['pass'] = all(v['pass'] for v in out['phases'].values())
    out['config_sha256'] = digest
    print(json.dumps(out, sort_keys=True))
    return 0 if out['pass'] else 1


if __name__ == '__main__':
    sys.exit(main())
