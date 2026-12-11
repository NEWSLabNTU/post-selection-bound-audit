"""CL471 supplement 05: derive remote/formal_daemon_v3.py from formal_daemon.py v2 (0125aedd...) by exact replacements, each matching once.
Creates the new file exclusively; v2 is not touched."""
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
src = H / 'remote/formal_daemon.py'
data = src.read_bytes()
assert hashlib.sha256(data).hexdigest() == '0125aedd6dba7758f8794d6d88117928b2b30776fae6080df0925a47ea9d6c0f'
s = data.decode('utf-8').replace('\r\n', '\n')
checker = hashlib.sha256((H / 'remote/launch_preconditions_v1.py').read_bytes()).hexdigest()


def rep(tag, old, new):
    global s
    n = s.count(old)
    assert n == 1, (tag, n)
    s = s.replace(old, new)
    print('applied', tag)


rep('H header', '/tmp3/thsxw_wf/train with both end times and results, the other runs continue, and the local watcher reports it.\n"""\n',
    '''/tmp3/thsxw_wf/train with both end times and results, the other runs continue, and the local watcher reports it.
CL471 supplement 05 (v3): every launch (first pair, restart, third seed) goes through launch(), which generates the config, records its SHA and
runs tools/launch_preconditions_v1.py (SHA pinned below) before starting any process; the first pair is checked whole before either starts.
A refusal or any error on that path, or in prepare, latches state['blocked']: nothing is launched again and ALERT_PRECONDITION_*.txt says why
(runs already training continue).  prepare creates the write domain /tmp3/thsxw_wf/train (the entry reads its free space before reserving)
and records the SHA of everything it froze; it never overwrites a frozen f20 file or a generated config.
"""
''')
rep('K constants', "ALERT_WINDOW_S = 6 * 3600  # supplement 01\n",
    "ALERT_WINDOW_S = 6 * 3600  # supplement 01\n"
    "RM = '/tmp3/thsxw_wf/repack/markers'  # supplement 05\n"
    "XM = '/tmp3/thsxw_wf/xfer/markers'\n"
    "CHECKER_SHA256 = '%s'\n" % checker)
rep('P1 products', "glob.glob('/tmp3/thsxw_wf/repack/markers/*.ok'))", "glob.glob(RM + '/*.ok'))")
rep('P2 prepare: write domain, freeze record, no overwrite', '''def prepare(s):
    prods = products()
    assert len(prods) == 20, prods
''', '''def prepare(s):
    os.makedirs(OUT, exist_ok=True)  # supplement 05: the entry's budget reads the free space of this directory before it reserves
    prods = products()
    assert len(prods) == 20, prods
    fz = W + '/frozen'
    files = {'manifest': fz + '/frozen_h_manifest_f20.jsonl', 'roots_record': fz + '/frozen_roots_f20.json', 'train_roots': fz + '/train_roots_f20.json'}
    record = fz + '/FREEZE_RECORD_f20.json'
    for path in list(files.values()) + [record]:
        if os.path.lexists(path):
            raise RuntimeError('frozen file already exists, not overwriting: %s' % path)
    sums = LZF + '/SHA256SUMS_LZF.txt'
    sums_sha = sha(sums)
''')
rep('P3 prepare: record', '''    s['frozen'] = json.loads(r.stdout.strip().splitlines()[-1])
    s['prepared'] = True
''', '''    s['frozen'] = json.loads(r.stdout.strip().splitlines()[-1])
    rec = {'manifest': {'path': files['manifest'], 'sha256': s['frozen']['manifest_sha256']},
           'roots_record': {'path': files['roots_record'], 'sha256': s['frozen']['roots_sha256']},
           'train_roots': {'path': files['train_roots'], 'sha256': sha(files['train_roots'])},
           'sums': {'path': sums, 'sha256': sums_sha}}
    with open(record, 'x', encoding='utf-8') as f:
        json.dump({'schema': 'cl471-freeze-record-v1', 'frozen_at': now(), 'files': rec}, f, indent=1, sort_keys=True)
    s['freeze'] = {'path': record, 'sha256': sha(record)}
    s['prepared'] = True
''')
rep('M1 make_run: no overwrite', '''    with open(app, 'w', encoding='utf-8') as f:
        json.dump(doc, f, ensure_ascii=False, indent=1, sort_keys=True)
    cfg = W + '/configs/%s.json' % rid
''', '''    cfg = W + '/configs/%s.json' % rid
    if os.path.lexists(cfg):
        raise RuntimeError('config already exists, not overwriting: %s' % cfg)
    with open(app, 'x', encoding='utf-8') as f:
        json.dump(doc, f, ensure_ascii=False, indent=1, sort_keys=True)
''')
rep('M2 make_run returns the application', "    assert r.returncode == 0\n    return rid, cfg\n", "    assert r.returncode == 0\n    return rid, cfg, app\n")
rep('L1 launch becomes the only choke point', '''def launch(s, seed, card, version):
    rid, cfg = make_run(s, seed, card, version)
    csha = sha(cfg)
''', '''def block(s, where, reason):
    """supplement 05: latch, then say why; the state is saved before the alert is written so a failing write cannot unlatch it."""
    s['blocked'] = {'where': where, 'reason': reason, 'at': now()}
    log('ALERT PRECONDITION', where, reason[-1500:])
    try:
        os.makedirs(OUT, exist_ok=True)
        with open(OUT + '/ALERT_PRECONDITION_%s.txt' % where, 'a', encoding='utf-8') as f:
            f.write('%s launch refused (%s); nothing will be launched until this is ruled on.\\n%s\\n' % (s['blocked']['at'], where, reason))
    finally:
        save_state(s)


def checked_run(s, seed, card, version, where):
    rid, cfg, app = make_run(s, seed, card, version)
    rec = {'rid': rid, 'seed': seed, 'card': card, 'version': version, 'where': where, 'config': cfg, 'config_sha256': sha(cfg),
           'application': app, 'application_sha256': sha(app)}
    s.setdefault('launch_records', {})[rid] = rec
    save_state(s)
    checker = W + '/tools/launch_preconditions_v1.py'
    if sha(checker) != CHECKER_SHA256:
        raise RuntimeError('precondition script %s is not the pinned %s' % (checker, CHECKER_SHA256))
    r = subprocess.run([PY, '-B', checker, '--work', W, '--lzf', LZF, '--out', OUT, '--markers', RM, '--xfer-markers', XM,
                        '--freeze', s['freeze']['path'], '--freeze-sha256', s['freeze']['sha256'],
                        '--config', cfg, '--config-sha256', rec['config_sha256'],
                        '--application', app, '--application-sha256', rec['application_sha256'],
                        '--seed', str(seed), '--card', card, '--version', str(version)], capture_output=True, text=True, timeout=1800)
    with open(W + '/logs/%s.preconditions.txt' % rid, 'x', encoding='utf-8') as f:
        f.write(r.stdout + r.stderr)
    if r.returncode != 0 or r.stdout.strip().splitlines()[-1:] != ['PRECONDITIONS_OK %s' % rec['config_sha256']]:
        raise RuntimeError('%s refused, rc %s\\n%s%s' % (rid, r.returncode, r.stdout, r.stderr[-1000:]))
    log('preconditions ok', where, rid)
    return rec


def launch(s, plan, where):
    """supplement 05: the only way to start a run.  Every member of the plan is checked before any member starts."""
    if s.get('blocked'):
        return False
    try:
        ready = [checked_run(s, seed, card, version, where) for seed, card, version in plan]
        for rec in ready:
            spawn(s, rec)
        return True
    except Exception as exc:
        block(s, where, '%s: %s' % (type(exc).__name__, exc))
        return False


def spawn(s, rec):
    rid, cfg, csha = rec['rid'], rec['config'], rec['config_sha256']
    seed, card, version = rec['seed'], rec['card'], rec['version']
''')
rep('G1 prepare failure latches', '''            if not s['prepared']:
                a = os.path''', '''            if not s['prepared'] and not s.get('blocked'):
                a = os.path''')
rep('G2 prepare failure alerts', '''                if a and b:
                    prepare(s)
''', '''                if a and b:
                    try:
                        prepare(s)
                    except Exception as exc:
                        block(s, 'prepare', '%s: %s' % (type(exc).__name__, exc))
''')
rep('C1 first pair', '''            if s['prepared'] and not s['runs']:
''', '''            if s['prepared'] and not s['runs'] and not s.get('blocked'):
''')
rep('C2 first pair call', '''                    for seed, card in FIRST:
                        launch(s, seed, card, 1)
''', '''                    launch(s, [(seed, card, 1) for seed, card in FIRST], 'first')
''')
rep('C3 restart', '''                    launch(s, info['seed'], info['card'], info['version'] + 1)
                    busy.add(info['card'])
''', '''                    if launch(s, [(info['seed'], info['card'], info['version'] + 1)], 'restart'):
                        busy.add(info['card'])
''')
rep('C4 third seed', "                        launch(s, THIRD, info['card'], 1)\n",
    "                        launch(s, [(THIRD, info['card'], 1)], 'third')\n")
assert s.count('subprocess.Popen(') == 1
with open(H / 'remote/formal_daemon_v3.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('checker', checker)
print('daemon_v3', hashlib.sha256(s.encode('utf-8')).hexdigest())
