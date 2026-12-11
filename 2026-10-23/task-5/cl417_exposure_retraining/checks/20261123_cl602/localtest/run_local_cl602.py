"""CL602 local test driver (WSL only; nothing on 241).  Runs the cases of cases_cl602.json in WORK, prints observed beside expected.

WORK holds (made by wsl_run_cl602.sh, checked by SHA there): deploy/ (stand-in train_entry.py and entry_budget.py; the real decoded
entry_env.py and entry_determinism.py), pkg/ (stand-in torch and pytorch_lightning), usercustomize.py (the real hook), stop_after_epoch1.py
and entry_stop.py (the real decoded module, used here only to judge the stop request).  Each hook case runs
  /usr/bin/python3 <flags> deploy/<script> OUT
with HOME set to an empty folder (so no user site of this account enters), PYTHONPATH=pkg, PYTHONHASHSEED=0, and, per case, PYTHONUSERBASE
pointing at a folder whose lib/python3.10/site-packages/usercustomize.py is the real hook or a perturbing variant, and CL602_CAPTURE_DIR.
The two variants are made here from the real hook by one anchored insertion each (the anchor must occur exactly once).

usage: python3 -I -B run_local_cl602.py WORK"""
import hashlib, importlib.util, json, os, shutil, subprocess, sys, time

work = os.path.abspath(sys.argv[1])
sha = lambda b: hashlib.sha256(b).hexdigest()
with open(os.path.join(work, 'cases_cl602.json'), encoding='utf-8') as f:
    spec = json.load(f)
with open(os.path.join(work, 'usercustomize.py'), 'rb') as f:
    real_hook = f.read()
REAL_SHA = sha(real_hook)
VARIANTS = {'perturb_a': ("    state = model.state_dict()\n", "    sys.modules['numpy'].random.random()  # PERTURBATION A: one numpy draw\n    state = model.state_dict()\n"),
            'perturb_b': ("        return real_fit(self, *args, **kwargs)\n",
                          "        model.weight = sys.modules['torch'].Tensor(model.weight.numpy() + 1e-3)  # PERTURBATION B: a parameter moved\n        return real_fit(self, *args, **kwargs)\n")}


def hook_base(kind):
    base = os.path.join(work, 'hookbase_' + kind)
    site = os.path.join(base, 'lib', 'python3.10', 'site-packages')
    if not os.path.isdir(site):
        os.makedirs(site)
        text = real_hook.decode('utf-8')
        if kind != 'real':
            anchor, insert = VARIANTS[kind]
            if text.count(anchor) != 1:
                sys.exit('STOP: anchor for %s occurs %d times' % (kind, text.count(anchor)))
            text = text.replace(anchor, insert)
        with open(os.path.join(site, 'usercustomize.py'), 'x', encoding='utf-8') as f:
            f.write(text)
    return base


def env_for(userbase, capture):
    home = os.path.join(work, 'emptyhome')
    os.makedirs(home, exist_ok=True)
    env = {'PATH': '/usr/sbin:/usr/bin:/sbin:/bin', 'HOME': home, 'PYTHONPATH': os.path.join(work, 'pkg'), 'PYTHONHASHSEED': '0', 'LC_ALL': 'C'}
    if userbase:
        env['PYTHONUSERBASE'] = hook_base(userbase)
    if capture:
        env['CL602_CAPTURE_DIR'] = capture
    return env


def read(path):
    try:
        with open(path, 'rb') as f:
            return f.read()
    except FileNotFoundError:
        return None


results, failures = {}, 0


def verdict(name, checks):
    global failures
    bad = [c for c in checks if not c[1]]
    failures += bool(bad)
    print('%s %s' % ('FAIL' if bad else 'PASS', name))
    for label, ok, observed, expected in checks:
        print('    %s %s | observed: %s | expected: %s' % ('ok ' if ok else 'BAD', label, observed, expected))


for case in spec['hook_cases']:
    name = case['name']
    out = os.path.join(work, 'out_' + name)
    os.makedirs(out)
    capture = None
    if case['capture_dir']:
        capture = os.path.join(work, 'capture_' + name)
        os.makedirs(capture)
        if case['capture_dir'] == 'with_existing_state_file':
            with open(os.path.join(capture, 'initial_model_state.pt'), 'x') as f:
                f.write('placed before the run\n')
    deploy = os.path.join(work, 'deploy')
    script = os.path.join(deploy, case['script'])
    if case['script'] != 'train_entry.py' and not os.path.exists(script):
        shutil.copyfile(os.path.join(deploy, 'train_entry.py'), script)
    r = subprocess.run(['/usr/bin/python3'] + case['flags'] + [script, out], env=env_for(case['userbase'], capture), cwd=deploy,
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=120)
    got = {'rc': r.returncode, 'stderr_tail': r.stderr.strip()[-300:],
           'steps': read(os.path.join(out, 'steps.jsonl')), 'checkpoint': read(os.path.join(out, 'checkpoint.json')),
           'truth': json.loads(read(os.path.join(out, 'truth_init.json')) or b'null'),
           'startup': json.loads(read(os.path.join(out, 'startup.json')) or b'null'),
           'capture_files': sorted(os.listdir(capture)) if capture else [],
           'capture': json.loads(read(os.path.join(capture, 'init_capture.json')) or b'null') if capture else None}
    if case['capture_dir'] == 'with_existing_state_file':
        got['capture_files'] = [n for n in got['capture_files'] if n != 'initial_model_state.pt']
    results[name] = got
    e = case['expect']
    base = results.get('baseline')
    checks = []
    if 'rc' in e:
        checks.append(('rc', got['rc'] == e['rc'], got['rc'], e['rc']))
    if e.get('rc_nonzero'):
        checks.append(('rc non-zero', got['rc'] != 0, got['rc'], 'not 0'))
    if e.get('steps_absent'):
        checks.append(('no training step written', got['steps'] is None, 'absent' if got['steps'] is None else 'present', 'absent'))
    if 'capture_files' in e:
        checks.append(('capture files', got['capture_files'] == e['capture_files'], got['capture_files'], e['capture_files']))
    st = got['startup'] or {}
    if 'usercustomize_loaded' in e:
        checks.append(('usercustomize imported by site', st.get('usercustomize_loaded') == e['usercustomize_loaded'], st.get('usercustomize_loaded'), e['usercustomize_loaded']))
    if 'heavy_modules_at_first_line' in e:
        checks.append(('heavy modules at the entry\'s first line', st.get('heavy_modules_at_first_line') == e['heavy_modules_at_first_line'],
                       st.get('heavy_modules_at_first_line'), e['heavy_modules_at_first_line']))
    if 'same_as_baseline' in e:
        same = base is not None and got['steps'] is not None and got['steps'] == base['steps'] and got['checkpoint'] == base['checkpoint']
        checks.append(('steps and checkpoint bytes equal to baseline', same == e['same_as_baseline'],
                       'steps %s checkpoint %s' % (sha(got['steps'] or b'')[:12], sha(got['checkpoint'] or b'')[:12]),
                       ('equal to' if e['same_as_baseline'] else 'different from') + ' baseline %s %s' % (sha(base['steps'] or b'')[:12], sha(base['checkpoint'] or b'')[:12]) if base else 'baseline'))
    cap, truth = got['capture'] or {}, got['truth'] or {}
    if 'capture_equals_truth' in e:
        eq = cap.get('param_bytes_sha256') == truth.get('param_bytes_sha256') and cap.get('initial_model_state_sha256') == truth.get('initial_model_state_sha256') and bool(cap)
        checks.append(('capture = the model as built (param digest and state file digest)', eq == e['capture_equals_truth'],
                       '%s / %s' % (cap.get('param_bytes_sha256'), cap.get('initial_model_state_sha256')),
                       '%s / %s' % (truth.get('param_bytes_sha256'), truth.get('initial_model_state_sha256'))))
    if 'rng_unchanged' in e:
        checks.append(('random states unchanged across the capture', cap.get('rng_unchanged') == e['rng_unchanged'], cap.get('rng_unchanged'), e['rng_unchanged']))
    if e.get('hook_sha_is_real'):
        checks.append(('hook SHA recorded = the real hook', cap.get('hook_sha256') == REAL_SHA, cap.get('hook_sha256'), REAL_SHA))
    if 'capture_equals_case' in e:
        other = (results.get(e['capture_equals_case']) or {}).get('capture') or {}
        checks.append(('capture equal to case %s' % e['capture_equals_case'], cap.get('param_bytes_sha256') == other.get('param_bytes_sha256') and bool(cap),
                       cap.get('param_bytes_sha256'), other.get('param_bytes_sha256')))
    if got['rc'] != 0 and not e.get('rc_nonzero'):
        checks.append(('stderr', False, got['stderr_tail'], 'rc 0'))
    verdict('hook ' + name, checks)

probe = os.path.join(work, 'site_probe.py')
with open(probe, 'w', encoding='utf-8') as f:
    f.write("import sys\nprint('loaded' if 'usercustomize' in sys.modules else 'not_loaded')\n")
for case in spec['site_cases']:
    r = subprocess.run(['/usr/bin/python3'] + case['flags'] + [probe], env=env_for('real', None), stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)
    loaded = r.stdout.strip() == 'loaded'
    verdict('site ' + case['name'], [('usercustomize imported', loaded == case['expect_loaded'], r.stdout.strip(), 'loaded' if case['expect_loaded'] else 'not_loaded')])

es_spec = importlib.util.spec_from_file_location('entry_stop', os.path.join(work, 'entry_stop.py'))
entry_stop = importlib.util.module_from_spec(es_spec)
es_spec.loader.exec_module(entry_stop)
for case in spec['stop_cases']:
    name = case['name']
    root = os.path.join(work, 'stop_' + name)
    control_dir = os.path.join(root, 'code', 'control')
    os.makedirs(control_dir)
    out_root = os.path.join(root, 'runtime', 'cl417-mx-s20261007-rp1')
    os.makedirs(out_root)
    lineage = os.path.join(out_root, 'RUN_LINEAGE.jsonl')
    control = os.path.join(control_dir, 'cl417-mx-s20261007-rp1.stop_request.json')
    run_id = hashlib.sha256(name.encode()).hexdigest()[:32]
    row = {'kind': 'run_start', 'schema': 'cl94-run-lineage-v2', 'run_id': run_id, 'root_id': 'cl417-mx-s20261007-rp1', 'branch_id': 'b' + run_id[:16]}
    if case['lineage'] == 'now':
        with open(lineage, 'x', encoding='utf-8') as f:
            f.write(json.dumps(row) + '\n')
    if case['control_exists']:
        with open(control, 'x', encoding='utf-8') as f:
            f.write('present before\n')
    before = read(control)
    proc = subprocess.Popen(['/usr/bin/python3', '-I', '-S', os.path.join(work, 'stop_after_epoch1.py'), lineage, control, 'cl417-mx-s20261007-rp1',
                             'cl602-stop-after-epoch-1', str(case['limit_s']), os.path.join(root, 'stop.log')], stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if case['lineage'] == 'after_5s':
        time.sleep(5)
        with open(lineage, 'x', encoding='utf-8') as f:
            f.write(json.dumps(row) + '\n')
    rc = proc.wait(timeout=120)
    e = case['expect']
    checks = [('rc', rc == e['rc'], rc, e['rc'])]
    if 'state' in e:
        state, facts = entry_stop.read_request(control)
        doc = facts.pop('document', None)
        problems = [facts['why']] if state == 'invalid' else (entry_stop.judge(doc, {'run_identity': 'cl417-mx-s20261007-rp1', 'run_id': run_id, 'branch_id': 'b' + run_id[:16]}) if state == 'read' else ['absent'])
        checks.append(('entry_stop.read_request state', state == e['state'], state, e['state']))
        checks.append(('entry_stop.judge problems (empty = effective)', problems == e['problems'], problems, e['problems']))
        leftovers = sorted(n for n in os.listdir(control_dir) if n != os.path.basename(control))
        checks.append(('nothing else left in the control folder', leftovers == [], leftovers, []))
    if e.get('control_unchanged'):
        checks.append(('control file unchanged', read(control) == before, 'same' if read(control) == before else 'changed', 'same'))
    if e.get('control_absent'):
        checks.append(('no request written', read(control) is None, 'absent' if read(control) is None else 'present', 'absent'))
    log = (read(os.path.join(root, 'stop.log')) or b'').decode('utf-8', 'replace').strip().split('\n')
    checks.append(('writer log', True, log[-1][:200] if log else '', 'a last line'))
    verdict('stop ' + name, checks)

print('LOCALTEST hook=%d site=%d stop=%d failed=%d real_hook_sha256=%s' % (len(spec['hook_cases']), len(spec['site_cases']), len(spec['stop_cases']), failures, REAL_SHA))
sys.exit(0 if failures == 0 else 1)
