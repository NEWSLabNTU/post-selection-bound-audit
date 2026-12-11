"""CL436 supplement 12, T3 on dev33: rehearsal of s1_prepare_check_r2.py. Expectations written before any run.

  normal              all three children pass
  frozen_not_on_path  launch and joint report the import failure; seed passes, because seed_main.bound_modules adds it
  addendum_altered    a copy of the package whose bound registration has one more byte: S1 prepare still passes, the
                      wording item of the joint child (and of launch) fails. This is what the added item is for.
No provider is created and no truth file is opened.
"""
import json
import os
import shutil
import subprocess
import sys

import tlib as L

env = os.environ
D, T, TS = env['S11_D'], env['S11_T'], env['S11_TS']
SEEDS = ('20261006', '20261007', '20261008')
OK = {s: {'core': True, 'category': None} for s in SEEDS}
GONE = {s: {'core': False, 'category': 'unexpected_ModuleNotFoundError'} for s in SEEDS}
GOOD = {'ok': True, 'category': None}
NO_IMPORT = {'ok': False, 'category': 'unexpected_ModuleNotFoundError'}
BAD_DIGEST = {'ok': False, 'category': 'input_digest'}
QUIET = dict(category=None, stage_configured=True, packaged_hook=True, protected=0, other=0, provider_calls=0)


def hook_child(passed, seeds, joint_category=None):
    return dict(QUIET, **{'pass': passed, 'rc': 0 if passed else 1, 'seeds': seeds, 'joint_category': joint_category})


def joint_child(passed, core, wording):
    return dict(QUIET, **{'pass': passed, 'rc': 0 if passed else 1, 'joint_core': core, 'joint_wording': wording})


CASES = {
    'normal': dict(rc=0, phases={'launch': hook_child(True, OK), 'seed': hook_child(True, OK),
                                 'joint': joint_child(True, GOOD, GOOD)}),
    'frozen_not_on_path': dict(rc=1, phases={
        'launch': hook_child(False, GONE, 'unexpected_ModuleNotFoundError'), 'seed': hook_child(True, OK),
        'joint': joint_child(False, NO_IMPORT, GOOD)}),
    'addendum_altered': dict(rc=1, phases={
        'launch': hook_child(False, OK, 'input_digest'), 'seed': hook_child(True, OK),
        'joint': joint_child(False, GOOD, BAD_DIGEST)}),
}
ADDENDUM = 'governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'

chk = L.Check('T3, rehearsal of the pre-access self-check, revision 2')
script = os.path.join(TS, 's1_prepare_check_r2.py')
config = os.path.join(T, 'cohorts', 'smoke', 'config.json')
out_dir = os.path.join(T, 't3')
os.makedirs(out_dir)
before = L.sha_file(script)
for name, case in CASES.items():
    e, package, cfg = dict(env), D, config
    path = e['PYTHONPATH'].split(os.pathsep)
    if name == 'frozen_not_on_path':
        frozen = os.path.join(D, 'frozen')
        chk.same(path.count(frozen), 1, name + ' | frozen was on PYTHONPATH once')
        path = [p for p in path if p != frozen]
    elif name == 'addendum_altered':
        package = os.path.join(out_dir, 'package_altered')
        last = ADDENDUM.split('/')[-1]
        shutil.copytree(D, package, ignore=lambda d, names: [x for x in names if x in (last, 'code.tar')])
        with open(os.path.join(D, ADDENDUM), 'rb') as f:
            data = f.read()
        with open(os.path.join(package, ADDENDUM), 'xb') as f:
            f.write(data + b'\n')
        cfg = os.path.join(out_dir, 'config_altered.json')
        with open(config, encoding='utf-8') as f:
            text = f.read().replace(D + '/', package + '/')
        with open(cfg, 'x', encoding='utf-8') as f:
            f.write(text)
        path = [package + p[len(D):] if p == D or p.startswith(D + '/') else p for p in path]
    e['PYTHONPATH'] = os.pathsep.join(path)
    p = subprocess.run([sys.executable, '-B', script, '--config', cfg, '--config-sha', L.sha_file(cfg), '--package-root',
                        package], cwd=package, env=e, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    for suffix, text in (('.json', p.stdout), ('.stderr.txt', p.stderr)):
        with open(os.path.join(out_dir, name + suffix), 'x', encoding='utf-8') as f:
            f.write(text)
    chk.same(p.returncode, case['rc'], name + ' | return code')
    try:
        doc = json.loads(p.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        chk.ok(False, name + ' | output is one JSON line')
        continue
    chk.same(doc.get('pass'), case['rc'] == 0, name + ' | verdict')
    chk.same(doc.get('category'), None, name + ' | the check itself ran')
    chk.same(sorted(doc.get('phases') or {}), sorted(case['phases']), name + ' | children')
    for phase, want in case['phases'].items():
        got = dict((doc.get('phases') or {}).get(phase) or {})
        opened = got.pop('opened', 0)
        chk.same(got, want, '%s | %s' % (name, phase))
        chk.ok(opened > 0, '%s | %s | the open audit saw files: %d' % (name, phase, opened))
chk.same(L.sha_file(script), before, 'script unchanged')
chk.finish()
