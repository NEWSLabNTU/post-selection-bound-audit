"""CL471 rehearsal of the launch path on stand-in data (the lzf roots present now, fewer than 20).
Real pieces: make_frozen.py, formal_daemon.make_run (application + make_config.py), entry_launcher.build, the deployed entry to the
reservation.  Substituted: the directory (this new rehearsal directory), the frozen tag (r_now in place of f20), and the stop point.
Not covered: the daemon's loop and Popen, DataLoader workers, training, checkpoint publishing, the end of a 150-epoch run."""
import json, os, shutil, subprocess, sys, types
R = sys.argv[1]
W = '/home/thsxw/wf_train'
PY = '/home/thsxw/cl464/venv310/bin/python'
sys.path.insert(0, W + '/tools')
sys.path.insert(0, W + '/entry')
import formal_daemon as fd
import entry_launcher
if os.path.exists('/tmp3/thsxw_wf/repack/lzf/SHA256SUMS_LZF.txt'):
    sys.exit('refuse: the 20-batch list exists, the formal launch may be running')
if subprocess.run(['nvidia-smi', '--query-compute-apps=pid', '--format=csv,noheader'], capture_output=True, text=True).stdout.strip():
    sys.exit('refuse: a compute process is on a card')
for d in ('configs', 'tools', 'control', 'logs'):
    os.mkdir(os.path.join(R, d))
for rel in ('tools/make_config.py', 'configs/approved_env_exceptions_142.json', 'GATES_PASSED.json'):
    shutil.copyfile(os.path.join(W, rel), os.path.join(R, rel))
prods = fd.products()
print('products', len(prods), prods, flush=True)
p = subprocess.run([PY, '-B', W + '/tools/make_frozen.py', W + '/entry', R + '/frozen', 'r_now'] + prods, capture_output=True, text=True)
print('make_frozen rc', p.returncode, p.stderr[-800:], flush=True)
if p.returncode:
    sys.exit(1)
out = json.loads(p.stdout.strip().splitlines()[-1])
real_run = subprocess.run
fd.W = R
fd.OUT = R + '/train'
fd.subprocess = types.SimpleNamespace(run=lambda argv, **kw: real_run([a for a in argv if a != 'frozen_tag=f20'], **kw))
results = []
for seed, card in list(fd.FIRST) + [(fd.THIRD, 'gpu1')]:
    rid, cfg = fd.make_run({}, seed, card, 1)
    doc = json.load(open(cfg, encoding='utf-8'))
    f = doc['fields']
    f['train_roots'] = {'value': json.load(open(out['train_roots'], encoding='utf-8'))}
    f['frozen_h_manifest'] = {'value': {'path': out['manifest'], 'sha256': out['manifest_sha256']}}
    f['frozen_root_record'] = {'value': {'path': out['roots_record'], 'sha256': out['roots_sha256']}}
    cfg2 = cfg[:-5] + '.r_now.json'
    with open(cfg2, 'x', encoding='utf-8') as h:
        json.dump(doc, h, ensure_ascii=False, indent=1, sort_keys=True)
    argv = ['--config', cfg2, '--config-sha256', fd.sha(cfg2), '--mode', 'train']
    child, env, _ = entry_launcher.build(argv, os.environ, W + '/entry')
    child[2] = os.path.join(R, 'stop_at_reservation_v1.py')
    r = real_run(child, env=env, cwd=W + '/entry', capture_output=True, text=True, timeout=3000)
    open(os.path.join(R, 'logs', rid + '.out'), 'x').write(r.stdout)
    open(os.path.join(R, 'logs', rid + '.err'), 'x').write(r.stderr)
    ok = r.returncode == 0 and 'REACHED_RESERVATION' in r.stdout
    results.append(ok)
    print('SEED', seed, 'card', card, 'rc', r.returncode, 'ok', ok,
          [l for l in r.stdout.splitlines() if l.startswith(('REACHED', 'ENTRY_RETURNED', '{'))][-3:], r.stderr[-600:] if not ok else '', flush=True)
print('output root created', os.path.exists(fd.OUT), '(expected False)')
print('REHEARSAL_RESULT', 'PASS' if len(results) == 3 and all(results) and not os.path.exists(fd.OUT) else 'FAIL', flush=True)
