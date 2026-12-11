"""CL612 local test driver: makes the variant folders from the frozen revision (one exact text change each, anchors checked once), runs
each case of cases_revtest_cl612.json in its own process with this PC's Python, and compares each RESULT with the case's expect block,
written before the run.  Prints observed beside expected.  Writes only under RECORD_DIR (new).

usage: python -I -B run_revtest_cl612.py RECORD_DIR"""
import json, os, shutil, subprocess, sys

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.dirname(os.path.dirname(G))  # ...\cl417_exposure_retraining
REV11 = os.path.join(os.path.dirname(T), 'cl117_port_entry', 'rev11', 'src')
REVISION = os.path.join(T, 'entry_rev11_cl612_r2', 'src')
HARNESS = os.path.join(G, 'revtest', 'harness_revtest_cl612.py')
ANCHOR_SAVE = '    state_sha = lineage_check.sha256_file(path)\n'
ANCHOR_AFTER = '    rng_after = rng_digests(rt, ctx.generator, cuda)\n'
ANCHOR_READ = ('    parameter_names = set(name for name, _ in pl_module.named_parameters())\n'
               '    entries, digest, copies = state_digests(pl_module.state_dict())\n')
VARIANTS = {  # name: (anchor, replacement)
    'perturb_parameter': (ANCHOR_SAVE, ANCHOR_SAVE + '    next(pl_module.parameters()).data.add_(1e-3)  # CL612 TEST VARIANT: perturbs a parameter\n'),
    'perturb_global_rng': (ANCHOR_AFTER, '    rt.torch.rand(1)  # CL612 TEST VARIANT: draws from the global torch generator\n' + ANCHOR_AFTER),
    'perturb_loader_rng': (ANCHOR_AFTER, '    rt.torch.randint(0, 10, (1,), generator=ctx.generator)  # CL612 TEST VARIANT: draws from the loader generator\n' + ANCHOR_AFTER),
    'record_other_object': (ANCHOR_READ, '    parameter_names = set(name for name, _ in pl_module.named_parameters())\n'
                                         '    entries, digest, copies = state_digests(__import__(\'copy\').deepcopy(pl_module).half().float().state_dict())  # CL612 TEST VARIANT: another object\n'),
}
rec = sys.argv[1]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
os.makedirs(rec)
cases = json.load(open(os.path.join(G, 'revtest', 'cases_revtest_cl612.json'), encoding='utf-8'))['cases']
base_text = open(os.path.join(REVISION, 'train_entry.py'), encoding='utf-8', newline='').read()
for name, (anchor, replacement) in VARIANTS.items():
    if base_text.count(anchor) != 1:
        sys.exit('STOP: anchor for %s occurs %d times' % (name, base_text.count(anchor)))
    folder = os.path.join(rec, 'variants', name)
    shutil.copytree(REVISION, folder)
    os.remove(os.path.join(folder, 'train_entry.py'))  # the copy just made, replaced by the variant
    with open(os.path.join(folder, 'train_entry.py'), 'x', encoding='utf-8', newline='') as f:
        f.write(base_text.replace(anchor, replacement))
    print('VARIANT %s made from the revision with one change at its anchor' % name)
results, fails = {}, 0


def check(case, item, observed, expected):
    global fails
    ok = observed == expected
    fails += not ok
    print('  %s %s | observed: %s | expected: %s' % ('ok  ' if ok else 'FAIL', item, json.dumps(observed), json.dumps(expected)))


for c in cases:
    entry = c['entry']
    src = REV11 if entry == 'rev11' else REVISION if entry == 'revision' else os.path.join(rec, 'variants', entry.split(':', 1)[1])
    out = os.path.join(rec, c['name'])
    with open(os.path.join(rec, c['name'] + '.log'), 'x', encoding='utf-8', newline='\n') as log:
        r = subprocess.run([sys.executable, '-I', '-B', HARNESS, src, '1' if c['initial'] else '0', out], stdout=log, stderr=subprocess.STDOUT,
                           stdin=subprocess.DEVNULL)
    lines = [ln for ln in open(os.path.join(rec, c['name'] + '.log'), encoding='utf-8').read().splitlines() if ln.startswith('RESULT ')]
    print('CASE %s rc=%d entry=%s' % (c['name'], r.returncode, entry))
    if r.returncode != 0 or len(lines) != 1:
        fails += 1
        print('  FAIL harness rc %d, RESULT lines %d (see %s.log)' % (r.returncode, len(lines), c['name']))
        continue
    res = json.loads(lines[0][len('RESULT '):])
    results[c['name']] = res
    exp = c['expect']
    check(c['name'], 'record', res['record'], exp['record'])
    if 'same_as_base' in exp:
        b = results.get('base', {})
        same = all(res[k] == b.get(k) for k in ('step_log_sha256', 'exposure_sha256', 'checkpoint_sha256')) and b.get('step_log_sha256') is not None
        check(c['name'], 'same_as_base (step log, exposure, 2 checkpoints)', same, exp['same_as_base'])
    for key in ('record_equals_independent', 'rng_unchanged', 'build_point_equal', 'position', 'pl_module_is_built_model', 'recorded_events',
                'initial_state_budget_rows', 'state_file_equals_independent', 'first_forward'):
        if key in exp:
            check(c['name'], key, res.get(key), exp[key])
    if 'digest_equals_case' in exp:
        other = results.get(exp['digest_equals_case'], {})
        check(c['name'], 'digest equals case %s' % exp['digest_equals_case'], res.get('record_param_bytes_sha256') == other.get('record_param_bytes_sha256') is not None, True)
    print('  info train_entry_sha256=%s step_log=%s exposure=%s checkpoints=%s run_dir_files=%s independent=%s record=%s entries=%s kinds=%s devices=%s budget_after_save_passed=%s' % (
        res['train_entry_sha256'][:16], (res['step_log_sha256'] or '')[:16], (res['exposure_sha256'] or '')[:16], [s[:16] for s in res['checkpoint_sha256']],
        res['run_dir_files'], (res['independent_param_bytes_sha256'] or '')[:16], (res.get('record_param_bytes_sha256') or '-')[:16], res.get('entry_count'),
        res.get('kinds'), res.get('devices'), res.get('initial_state_budget_rows_passed')))
print('REVTEST cases=%d failed=%d' % (len(cases), fails))
sys.exit(0 if fails == 0 else 1)
