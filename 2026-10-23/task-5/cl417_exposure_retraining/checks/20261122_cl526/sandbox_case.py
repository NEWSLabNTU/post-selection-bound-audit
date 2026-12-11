"""One rehearsal case, inside its own user, mount and PID namespace: empty tmpfs at /home and /mnt, only this case's processes in /proc.

The production bytes run unedited at their 241 paths.  Replaced:
  nvidia-smi, df, sleep          PATH shims
  sha256sum                      a shim that passes through, except for stand-in data files that name the digest they stand for
                                 (H5 lists and manifest, whose real bytes are only on 241); `sha256sum -c` always passes through
  the env's python               a stub: runs the real cpu_probe.py over a stand-in torch, answers for diag_init.py, stands in for the job
  in the watcher (in-process)    os.kill is recorded and never sent; time is fast; the smoke run's process table is a stand-in
No signal is sent and nothing is deleted.  Prints one OBS line.

usage: python3 -I -B sandbox_case.py FIXTURE_DIR SPEC_JSON"""
import contextlib, hashlib, importlib.util, io, json, os, re, shutil, subprocess, sys, time, types

FX, SPEC = sys.argv[1], json.loads(sys.argv[2])
H = '/home/thsxw/cl417_exposure'
EVO = '/mnt/evo/thsxw/cl417_exposure/h5_trainorder'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
SHIM = '/home/thsxw/.shim'
LOG = '/home/thsxw/.seen.jsonl'
WORLD = '/home/thsxw/.world.json'
BUS = '00000000_04_00.0'
MY = 'cl417-my-s20261007-v1'
B2, B3 = 'cl417-my-smokeb2-s20261007-v1', 'cl417-my-smokeb3-s20261007-v1'
BASE_ENV = {'PATH': SHIM + ':/usr/sbin:/usr/bin:/sbin:/bin', 'HOME': '/home/thsxw', 'USER': 'thsxw', 'LOGNAME': 'thsxw', 'LC_ALL': 'C'}
sha = lambda b: hashlib.sha256(b).hexdigest()
today = json.load(open(FX + '/TODAY.json'))


def put(path, data, mode=0o644):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data if isinstance(data, bytes) else data.encode())
    os.chmod(path, mode)


def rewrite(path, data):
    os.chmod(path, 0o644)
    with open(path, 'wb') as f:  # only inside this case's tmpfs
        f.write(data)


def fx(rel):
    with open(FX + '/' + rel, 'rb') as f:
        return f.read()


def block(text, name):
    return [x for x in re.search(r"<<'%s'\n(.*?)^%s$" % (name, name), text, re.S | re.M).group(1).splitlines() if x.strip()]


SMI = r'''#!/usr/bin/python3 -IB
import json, sys
w = json.load(open('/home/thsxw/.world.json'))
if w.get('smi_fail'):
    sys.exit(9)
apps = [[1, p, t, n] for p, t, n in w.get('apps', [])]
cards = [[0, '00000000:02:00.0', 17855, 32607], [1, w.get('bus', '00000000:04:00.0'), w.get('used', 9154), 32607]]
a = sys.argv[1:]
query = next((x.split('=', 1)[1].split(',') for x in a if x.startswith('--query-gpu=')), None)
if query is not None:
    unit = '' if any('nounits' in x for x in a) else ' MiB'
    for i, bus, used, total in cards:
        if '--id=1' in a and i != 1:
            continue
        v = {'index': str(i), 'pci.bus_id': bus, 'memory.used': '%d%s' % (used, unit), 'memory.total': '%d%s' % (total, unit)}
        print(', '.join(v.get(q, '0') for q in query))
elif any(x.startswith('--query-compute-apps') for x in a):
    for i, p, t, n in apps:
        print(p)
else:
    print('+' + '-' * 89 + '+')
    print('| Processes:' + ' ' * 78 + '|')
    print('|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |')
    print('|' + '=' * 89 + '|')
    for i, p, t, n in apps:
        print('|    %d   N/A  N/A %15d      %s   %-36s   100MiB |' % (i, p, t, n))
    print('+' + '-' * 89 + '+')
'''
DF = r'''#!/usr/bin/python3 -IB
import json
print('Avail')
print(json.load(open('/home/thsxw/.world.json')).get('avail', 4533008039936))
'''
SLEEP = '''#!/usr/bin/python3 -IB
import sys, time
time.sleep(min(float(sys.argv[1]), 1.0) if float(sys.argv[1]) >= 15 else 0.3)
'''
SHASUM = r'''#!/usr/bin/python3 -IB
import hashlib, os, sys
a = sys.argv[1:]
if '-c' in a:
    os.execv('/usr/bin/sha256sum', ['sha256sum'] + a)


def digest(b):
    return b[12:76].decode() if b.startswith(b'STANDIN-SHA ') else hashlib.sha256(b).hexdigest()


rc = 0
if not a:
    print(digest(sys.stdin.buffer.read()) + '  -')
for n in a:
    try:
        print(digest(open(n, 'rb').read()) + '  ' + n)
    except OSError as e:
        print('sha256sum: %s: %s' % (n, e), file=sys.stderr)
        rc = 1
sys.exit(rc)
'''
STUB = r'''#!/usr/bin/python3 -IB
import json, os, runpy, signal, sys, types
w = json.load(open('/home/thsxw/.world.json'))
argv = sys.argv[1:]
env = dict(x.split('=', 1) for x in open('/proc/self/environ').read().split('\0') if '=' in x)
name = next((os.path.basename(x) for x in argv if x.endswith('.py')), '')
row = {'prog': name, 'argv': argv, 'env': env, 'cwd': os.getcwd(), 'nice': os.nice(0)}
row['sighup_ignored'] = bool(int(next(x.split()[1] for x in open('/proc/self/status') if x.startswith('SigIgn:')), 16) & 1)
with open('/home/thsxw/.seen.jsonl', 'a') as f:
    f.write(json.dumps(row) + '\n')
if name == 'cpu_probe.py':
    if w.get('probe_rc'):
        sys.exit(w['probe_rc'])
    cpu = types.SimpleNamespace(get_cpu_capability=lambda: w.get('probe_cap', 'AVX2'))
    sys.modules['torch'] = types.SimpleNamespace(backends=types.SimpleNamespace(cpu=cpu), __version__=w.get('probe_torch', '2.11.0+cu128'))
    runpy.run_path(next(x for x in argv if x.endswith('.py')), run_name='__main__')
elif name == 'diag_init.py':
    if w.get('diag_rc'):
        sys.exit(w['diag_rc'])
    k = argv.index(next(x for x in argv if x.endswith('.py')))
    out, variant = argv[k + 4], argv[k + 5]
    d = json.load(open('/home/thsxw/.today.json'))
    for key, val in w.get('diag', {}).items():
        if key == 'torch_state_sha256':
            d['seeded'][key] = val
        else:
            d[key] = val
    os.makedirs(os.path.join(out, variant))
    with open(os.path.join(out, variant, 'initial_model_state.pt'), 'x') as f:
        f.write('STANDIN-SHA %s\n' % w.get('pt_sha', w['pt_default']))
    with open(os.path.join(out, variant, 'param_sha.json'), 'x') as f:
        f.write('{}')
    for i in range(w.get('diag_lines', 1)):
        print('DIAG ' + json.dumps(d, sort_keys=True))
elif name == 'job_formal_local.py':
    ddir = os.path.dirname(next(x for x in argv if x.endswith('.py')))
    payload = json.load(open(ddir + '/job/job_payload.json'))
    rid = payload['runs'][0]['id']
    print(json.dumps({'section': 'job_start', 'pid': os.getpid()}))
    state = w.get('job_end', {}).get(rid)
    if state:
        with open(ddir + '/job/terminal.json', 'x') as f:
            f.write(json.dumps({'state': state, 'reason': 'stand-in', 'result': None}))
    else:
        run = os.path.join(payload['write_domain'], rid, 'runs', 'r')
        os.makedirs(run)
        with open(run + '/step_log_rank0.jsonl', 'x') as f:
            f.write('{}\n' * 60)
        with open(run + '/timing_rank0.jsonl', 'x') as f:
            f.write('{"before_batch_s": 0.1, "batch_s": 0.4}\n' * 60)
        print(json.dumps({'section': 'gpu_sample', 'state': 'read', 'used_mib': w.get('peak', 10258)}))
    sys.stdout.flush()
else:
    sys.exit(97)
'''


def build_world():
    world = dict(SPEC.get('world', {}), pt_default=today['diag']['initial_model_state_sha256'])
    put(WORLD, json.dumps(world))
    put('/home/thsxw/.today.json', json.dumps(today['diag']))
    for name, body in (('nvidia-smi', SMI), ('df', DF), ('sleep', SLEEP), ('sha256sum', SHASUM)):
        put('%s/%s' % (SHIM, name), body, 0o755)
    put(PY, STUB, 0o755)
    for rid in (MY, B2, B3):
        put('%s/ctl/watch3/scripts/%s/%s/start_241.sh' % (H, BUS, rid), fx('watch3_scripts/%s/start_241.sh' % rid), 0o444)
    for base, _, names in os.walk(FX + '/rebuild'):  # this case's fixture folder
        for n in names:
            rel = os.path.relpath(os.path.join(base, n), FX)
            put('%s/rebuild_cl526_01/%s' % (H, rel[len('rebuild/'):]), fx(rel))
    text = fx('watch3_scripts/%s/start_241.sh' % MY).decode()
    for ln in block(text, 'STAT_EOF'):
        size, mtime, name = ln.split()
        p = '%s/%s' % (EVO, name)
        put(p, b'')
        os.truncate(p, int(size))  # sparse
        os.utime(p, (int(mtime), int(mtime)))
    for ln in block(text, 'FL_EOF'):
        h, name = ln.split()
        put('%s/%s' % (EVO, name), 'STANDIN-SHA %s\n' % h)
    for ln in block(text, 'AL_EOF'):
        h, name = ln.split()
        put('%s/my_r2/inputs/data/h5_trainorder/%s/file_list.pkl' % (H, name.split('/')[-2]), 'STANDIN-SHA %s\n' % h)
    for ln in block(text, 'LINK_EOF'):
        link, target = ln.split()
        os.makedirs(os.path.dirname(link), exist_ok=True)
        os.symlink(target, link)
    put(H + '/my_r2/inputs/frozen/frozen_h_manifest.jsonl', 'STANDIN-SHA %s\n' % re.search(r'if \[ "\$fm" != "([0-9a-f]{64})"', text).group(1))
    os.makedirs(H + '/mx_r2/code/job')


def preinstall(version=4):
    W = '%s/ctl/watch%d' % (H, version)
    if version == 4:
        for n in ('watch_241_v4.py', 'cpu_probe.py', 'SCRIPT_SHA256.json'):
            put('%s/%s' % (W, n), fx('package/' + n), 0o444)
        put('%s/scripts/%s/%s/start_241.sh' % (W, BUS, MY), fx('package/start_241_my_cl526.sh'), 0o444)
        for rid in (B2, B3):
            put('%s/scripts/%s/%s/start_241.sh' % (W, BUS, rid), fx('watch3_scripts/%s/start_241.sh' % rid), 0o444)
    else:
        put(W + '/watch_241_v3.py', fx('v3/watch_241_v3.py'), 0o444)
        pins = {'%s/%s/start_241.sh' % (BUS, r): sha(fx('watch3_scripts/%s/start_241.sh' % r)) for r in (MY, B2, B3)}
        put(W + '/SCRIPT_SHA256.json', json.dumps(pins))
    return W


def seen():
    if not os.path.exists(LOG):
        return []
    with open(LOG) as f:
        return [json.loads(x) for x in f]


def tree(root):
    out = {}
    if os.path.isdir(root):
        for base, _, names in os.walk(root):  # inside this case's tmpfs
            for n in sorted(names):
                p = os.path.join(base, n)
                if os.path.isfile(p):
                    with open(p, 'rb') as f:
                        out[os.path.relpath(p, root)] = sha(f.read())
    return out


def facts(o):
    for key, p in (('code', 'my_r2/code'), ('prestart', 'my_r2/prestart'), ('watch4', 'ctl/watch4')):
        o[key] = os.path.exists('%s/%s' % (H, p))
    p = H + '/my_r2/code/job/start_gpu.txt'
    o['record'] = open(p).read().splitlines() if os.path.exists(p) else []
    s = seen()
    o['jobs'] = [os.path.relpath(next(x for x in r['argv'] if x.endswith('.py')), H) for r in s if r['prog'] == 'job_formal_local.py']
    o['seen'] = s
    return o


# ---------------------------------------------------------------- M_X, as the real job records it
def real_job():
    put(H + '/mx_r2/code/job_stage/payload.json', fx('job/mx_v2.job_payload.json'))
    put(H + '/mx_r2/code/job_stage/job.json', fx('job/mx_v2.job.json'))
    p, j = H + '/mx_r2/code/job_stage/payload.json', H + '/mx_r2/code/job_stage/job.json'
    keep = sys.argv
    sys.argv = [FX + '/job/job_formal_local.py', p, sha(fx('job/mx_v2.job_payload.json')), j, sha(fx('job/mx_v2.job.json'))]
    spec = importlib.util.spec_from_file_location('real_job', FX + '/job/job_formal_local.py')
    J = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(J)
    sys.argv = keep
    return J


def write_record(r):
    path = H + '/mx_r2/code/job/terminal.json'
    kind = r['kind']
    if kind in ('main', 'finish'):
        J = real_job()
        with contextlib.redirect_stdout(io.StringIO()):
            if kind == 'finish':
                J.finish({'result': r.get('result'), 'started': [], 'gate_counts': {}}, {'state': r['state'], 'reason': 'rehearsal', 'run': 'x'})
                return
            terminal = r['terminal']

            def do_run(step, ctx):
                if terminal == 'raise':
                    raise RuntimeError('rehearsal')
                ctx['result'] = {'terminal_state': terminal, 'completed_epochs': 100, 'last_complete_checkpoint': None}
                return True

            J.do_run = do_run
            try:
                J.main()
            except TypeError:
                pass  # the real job writes no record then
    elif kind == 'raw':
        put(path, r['data'], r.get('mode', 0o444))
    elif kind == 'bytes':
        put(path, bytes(r['data']), 0o444)
    elif kind == 'dir':
        os.mkdir(path)
    elif kind == 'fifo':
        os.mkfifo(path)
    elif kind == 'dangling':
        os.symlink(path + '.absent', path)
    elif kind == 'link_to_success':
        put(path + '.elsewhere', '{"state":"completed_finished","result":{"terminal_state":"finished"}}')
        os.symlink(path + '.elsewhere', path)
    else:
        raise ValueError(kind)


class MX:
    """M_X's job as a stand-in process that ends by itself when its stdin closes.  Never signalled."""

    def __init__(self, kind):
        self.kind = kind
        ddir = H + '/mx_r2/code'
        script = ddir + '/job_formal_local.py'
        if kind in ('reused', 'reused_substring'):
            script = H + '/other/job_formal_local.py'
            if kind == 'reused_substring':
                script = H + '/mx_r2/code/job_formal_local.py.copy/job_formal_local.py'
        if not os.path.exists(script):
            put(script, 'import sys\nsys.stdin.read()\n')
        self.p = subprocess.Popen(['/usr/bin/python3', '-B', '-I', '-S', script], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL)
        for _ in range(200):
            if script.encode() in open('/proc/%d/cmdline' % self.p.pid, 'rb').read():
                break
            time.sleep(0.01)
        if kind == 'gone':
            self.end()
        elif kind == 'zombie':
            self.p.stdin.close()
            os.waitid(os.P_PID, self.p.pid, os.WEXITED | os.WNOWAIT)
        if kind == 'no_pid_file':
            return
        put(ddir + '/job/job.pid', 'garbage\n' if kind == 'bad_pid_file' else '%d\n' % self.p.pid)

    def end(self):
        if not self.p.stdin.closed:
            self.p.stdin.close()
        self.p.wait()


class Stuck(Exception):
    pass


def watcher_case():
    version = SPEC.get('version', 4)
    W = preinstall(version)
    mx = MX(SPEC.get('mx', 'alive'))
    if SPEC.get('record'):
        write_record(SPEC['record'])
    for what in SPEC.get('before', []):
        if what == 'state_is_dir':
            os.mkdir(W + '/state.json')
        elif what == 'alert_exists':
            put(W + '/ALERT_mx_not_successful', 'old\n')
        elif what == 'tamper_arm_script':
            p = '%s/scripts/%s/%s/start_241.sh' % (W, BUS, MY)
            rewrite(p, open(p, 'rb').read() + b'# changed\n')
        elif what == 'tamper_smoke_script':
            p = '%s/scripts/%s/%s/start_241.sh' % (W, BUS, B2)
            rewrite(p, open(p, 'rb').read() + b'# changed\n')
    os.environ.clear()
    os.environ.update(BASE_ENV)
    name = 'watch_241_v%d.py' % version
    src = open('%s/%s' % (W, name)).read()
    M = types.ModuleType('watcher_under_test')
    M.__file__ = '%s/%s' % (W, name)
    sys.argv = [M.__file__, W]
    exec(compile(src, M.__file__, 'exec'), M.__dict__)
    if SPEC.get('other_uid'):
        M.UID = 4242
    sleeps, starts, signals, calls, errors = [], [], [], [], []
    clock = [time.time()]
    table = {}
    actions = SPEC.get('actions', {})

    def fast_sleep(s):
        if not calls and not starts:
            sleeps.append(s)
        clock[0] += s
        fast_sleep.n += 1
        if fast_sleep.n > SPEC.get('max_sleeps', 80):
            raise Stuck()
        todo = actions.get(str(fast_sleep.n), [])
        for a in todo:
            if a == 'end_mx':
                mx.end()
            elif isinstance(a, dict) and 'world' in a:
                cur = json.load(open(WORLD))
                cur.update(a['world'])
                rewrite(WORLD, json.dumps(cur).encode())
            else:
                write_record(a)
        if s in (30, 120):
            time.sleep(0.2)

    fast_sleep.n = 0
    M.time = types.SimpleNamespace(sleep=fast_sleep, time=lambda: clock[0], strftime=time.strftime)
    real_start = M.run_start

    def run_start(bus, run_id):
        calls.append(run_id)
        M.script(bus, run_id)
        starts.append(run_id)
        result = real_start(bus, run_id)
        if run_id != MY and result[0]:
            d = '%s/smoke/my_r2_%s/code' % (H, 'b2' if run_id == B2 else 'b3')
            table[d] = [(90001, 'python -B %s/train_entry.py --mode train' % d), (90002, 'python -B %s/job_formal_local.py' % d)]
        return result

    M.run_start = run_start
    M.own_pids_naming = lambda d: list(table.get(d, []))
    real_kill = os.kill

    def no_signal(pid, sig):
        signals.append([pid, int(sig)])
        for d in table:
            table[d] = [x for x in table[d] if x[0] != pid]

    os.kill = no_signal
    end = 'returned'
    try:
        M.main()
    except Stuck:
        end = 'still_waiting'
    except Exception as e:
        end = 'raised'
        errors.append(repr(e)[:200])
    finally:
        os.kill = real_kill
        if not mx.p.stdin.closed:
            mx.p.stdin.close()
    my = M.STATE['my']
    saved = None
    if os.path.isfile(W + '/state.json'):
        saved = json.load(open(W + '/state.json'))['my'].get('phase')
    return facts({'end': end, 'errors': errors, 'phase': my.get('phase'), 'why': my.get('why'), 'saved_phase': saved, 'calls': calls, 'starts': starts,
                  'signals': signals, 'alerts': sorted(n for n in os.listdir(W) if n.startswith('ALERT')), 'gate_sleeps': sleeps.count(300)})


def script_case():
    W = preinstall(4)
    for what in SPEC.get('before', []):
        rb = H + '/rebuild_cl526_01/'
        changed = {'diag_changed': rb + 'bin/diag_init.py', 'src_changed': rb + 'src/train_entry.py', 'input_changed': rb + 'inputs/my.json',
                   'probe_changed': W + '/cpu_probe.py'}
        if what in changed:
            rewrite(changed[what], b'changed\n')
        elif what == 'prestart_exists':
            os.mkdir(H + '/my_r2/prestart')
        elif what == 'code_exists':
            os.makedirs(H + '/my_r2/code')
        elif what == 'link_changed':
            p = sorted(os.listdir(H + '/my_r2/inputs/data/h5_trainorder'))[0]
            link = '%s/my_r2/inputs/data/h5_trainorder/%s/0.h5' % (H, p)
            os.rename(link, link + '.was')
            os.symlink('/nowhere', link)
        elif what == 'mtime_changed':
            p = '%s/%s/0.h5' % (EVO, sorted(os.listdir(EVO))[0])
            os.utime(p, (1, 1))
        elif what == 'list_changed':
            p = '%s/my_r2/inputs/data/h5_trainorder' % H
            rewrite('%s/%s/file_list.pkl' % (p, sorted(os.listdir(p))[0]), b'other')
        elif what == 'manifest_changed':
            rewrite(H + '/my_r2/inputs/frozen/frozen_h_manifest.jsonl', b'other')
    if SPEC.get('script', 'new') == 'new':
        path = '%s/scripts/%s/%s/start_241.sh' % (W, BUS, MY)
    else:
        path = '%s/ctl/watch3/scripts/%s/%s/start_241.sh' % (H, BUS, MY)
    env = dict(BASE_ENV, **SPEC.get('env', {}))
    r = subprocess.run(['bash', '--noprofile', '--norc', path], env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=240)
    out = r.stdout.decode('utf-8', 'replace')
    time.sleep(0.2)
    deployed = tree(H + '/my_r2/code')
    return facts({'rc': r.returncode, 'stops': [x for x in out.splitlines() if x.startswith('STOP')],
                  'job_pid': any(x.startswith('job_pid=') for x in out.splitlines()),
                  'deployed': {k: v for k, v in deployed.items() if not k.startswith(('job/job.out', 'job/job.err', 'job/job.pid', 'job/start_gpu.txt'))},
                  'stderr': r.stderr.decode('utf-8', 'replace')[-400:]})


def installer_case():
    put(H + '/mx_r2/code/job/job.pid', '1\n')
    if SPEC.get('record'):
        write_record(SPEC['record'])
    holder = None
    for what in SPEC.get('before', []):
        if what == 'watch4_exists':
            os.makedirs(H + '/ctl/watch4')
        elif what == 'watcher_running':
            p = H + '/ctl/watch3/watch_241_v3.py'
            put(p, 'import sys\nsys.stdin.read()\n')
            holder = subprocess.Popen(['/usr/bin/python3', '-B', '-I', p], stdin=subprocess.PIPE)
            time.sleep(0.3)
        elif what == 'v3_changed':
            rewrite('%s/ctl/watch3/scripts/%s/%s/start_241.sh' % (H, BUS, B2), b'changed\n')
        elif what.startswith('exists:'):
            os.makedirs('%s/%s' % (H, what[7:]))
    cmd = ['bash', '--noprofile', '--norc', '-s']
    if SPEC.get('nice'):
        cmd = ['nice', '-n', str(SPEC['nice'])] + cmd
    r = subprocess.run(cmd, env=BASE_ENV, input=fx('package/install_watch4_241.sh'), stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    out = r.stdout.decode('utf-8', 'replace').splitlines()
    W = H + '/ctl/watch4'
    if holder:
        holder.stdin.close()
        holder.wait()
    o = {'rc': r.returncode, 'stops': [x for x in out if x.startswith('STOP')], 'stderr': r.stderr.decode('utf-8', 'replace')[-400:],
         'installed': 'installed 6 files as bound' in out, 'priority': next((x.split('=')[1] for x in out if x.startswith('watch_priority=')), None),
         'dry': any(x.startswith('dry v4: 3 scripts verified') for x in out), 'files': tree(W),
         'alerts': sorted(n for n in os.listdir(W) if n.startswith('ALERT')) if os.path.isdir(W) else [], 'phase': None, 'watcher_started': False}
    if os.path.isfile(W + '/state.json'):
        o['phase'] = json.load(open(W + '/state.json'))['my'].get('phase')
    o['watcher_started'] = os.path.exists(W + '/watch.pid')
    if os.path.isdir('%s/scripts' % W):
        o['modes'] = sorted({oct(os.stat('%s/%s' % (W, n)).st_mode & 0o222) for n in ('watch_241_v4.py', 'cpu_probe.py', 'SCRIPT_SHA256.json') if os.path.exists('%s/%s' % (W, n))})
    return facts(o)


if os.getuid() != 1000 or os.path.exists('/mnt/d') or any(os.scandir('/home/thsxw')):
    sys.exit('STOP: not in the isolated namespace')
build_world()
obs = {'watcher': watcher_case, 'script': script_case, 'installer': installer_case}[SPEC['type']]()
print('OBS ' + json.dumps(obs, sort_keys=True))
