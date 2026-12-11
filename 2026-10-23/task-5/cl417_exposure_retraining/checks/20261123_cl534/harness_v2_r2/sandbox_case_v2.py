"""One rehearsal case, inside its own user, mount and PID namespace, with only this case's processes in /proc.

Private tmpfs at /home, /mnt, /tmp, /var/tmp, /dev/shm and /run; / read-only; this script and the fixtures read-only at /mnt/harness.
The package's bytes run unedited at their 241 paths.  Replaced:
  nvidia-smi, df, sleep          PATH shims
  sha256sum                      a shim that passes through, except for stand-in data files that name the digest they stand for
                                 (H5 lists and manifest, whose real bytes are only on 241); `sha256sum -c` always passes through
  the env's python               a stub: runs the real cpu_probe.py over a stand-in torch, answers for diag_init.py, stands in for the job
  M_X's job                      a stand-in process with the job's script path in its argv, except the two reused-PID kinds, which have
                                 another path (installer cases: job.pid is 1, this script)
  M_X's end record               written by the real job's finish(), or by its main() with a stand-in do_run, or injected as
                                 bytes, a directory, a FIFO or a symlink
  in the watcher (in-process)    its own view of os.kill records and sends nothing (the global os.kill is untouched); time is fast; the smoke
                                 run's process table is a stand-in; where the case says so, its own UID; run_start and script are
                                 wrapped to record (run_start also fills that table); main, do_arm, mx_record and mx_job_alive are
                                 traced where they exist
  watcher v3's pins              in the three v3 controls the pins file is built by the harness
In the installer cases nothing is replaced inside the watcher: it is the installed, unmodified watcher v4 as a process of its own.

What actually happens to files and processes (CL534 section 2, point 5):
  - every file is written inside this case's own tmpfs; cases that inject a change overwrite or rename files there, the watcher replaces its
    own state file there, and bash makes and unlinks here-document files in the private /tmp;
  - stand-ins normally end by themselves; the case 128 holder ends when its stdin closes;
  - this script signals only itself (its 390 s alarm); where one of its subprocess time limits or that alarm passes, Python kills that child,
    which this case started; at 405 s this script exits; at 420 s the driver kills only the unshare
    parent it started, so a case hung before its 405 s backstop was armed may outlive that kill and the run;
  - when this script exits its namespace ends: the kernel kills every process still in it (in case 125 the installed, unmodified watcher v4,
    which is then waiting) and discards the tmpfs;
  - nothing that existed before the run is written, renamed, deleted or signalled.

Harness v2, supersedes ../../20261122_cl526/sandbox_case.py.  Changes (CL534 section 2): Stuck and a harness fault derive from BaseException,
so the watcher's `except Exception` cannot turn them into a hold; the line of each watcher decision is recorded; a pin refusal comes from
the watcher's own run_start; the TypeError of the job's main is recorded with its line and tolerated only for a run without terminal state;
the full observation is printed.  On a crash or the 390 s deadline what was observed until then is printed, except what an
interrupted child still held in its pipes; on the 405 s and 420 s paths only raw stdout and stderr remain.  The waiting times are v1's.
Prints one OBS line.

usage: python3 -I -B /mnt/harness/sandbox_case_v2.py /mnt/harness/fixtures SPEC_JSON"""
import ast, contextlib, faulthandler, hashlib, importlib.util, io, json, os, re, signal, stat, subprocess, sys, time, traceback, types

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


def text_of(path):
    if not os.path.isfile(path):
        return None
    with open(path, 'rb') as f:
        return f.read().decode('utf-8', 'replace')


def said(out):
    """What a start script printed about its own reason."""
    got = {}
    m = re.search(r'^cl526_rebuild (.*?)\n(?=STOP|=== 7)', out, re.S | re.M)
    got['rebuild_got'] = m.group(1) if m else None
    m = re.search(r'^(cl526_cpu .*)$', out, re.M)
    got['cpu_rec'] = m.group(1).split(' interpreter=')[0] if m else None
    for key in ('bad_links', 'manifest', 'avail'):
        m = re.search(r'^%s=(.*)$' % key, out, re.M)
        got[key] = m.group(1) if m else None
    m = re.search(r'^min_free_mib=.* bus=(\S+) ', out, re.M)
    got['bus_seen'] = m.group(1) if m else None
    return got


def standin_digest(path):
    with open(path, 'rb') as f:
        b = f.read()
    return b[12:76].decode() if b.startswith(b'STANDIN-SHA ') else sha(b)


def mismatches():
    """Independently of the start script: every bound file of its checks that differs, just before it runs."""
    text = fx('package/start_241_my_cl526.sh').decode()
    bad = []
    for ln in block(text, 'PRE_EOF'):
        h, path = ln.split()
        with open(path, 'rb') as f:
            if sha(f.read()) != h:
                bad.append('pre:' + path)
    for ln in block(text, 'STAT_EOF'):
        size, mtime, name = ln.split()
        st = os.stat('%s/%s' % (EVO, name))
        if (st.st_size, int(st.st_mtime)) != (int(size), int(mtime)):
            bad.append('h5:' + name)
    for ln in block(text, 'LINK_EOF'):
        link, target = ln.split()
        if not os.path.islink(link) or os.readlink(link) != target:
            bad.append('link:' + link)
    for tag, name_of in (('FL_EOF', lambda n: '%s/%s' % (EVO, n)), ('AL_EOF', lambda n: '%s/my_r2/inputs/data/h5_trainorder/%s' % (H, n))):
        for ln in block(text, tag):
            h, name = ln.split()
            if standin_digest(name_of(name)) != h:
                bad.append('%s:%s' % ('formal' if tag == 'FL_EOF' else 'arm', name))
    if standin_digest(H + '/my_r2/inputs/frozen/frozen_h_manifest.jsonl') != re.search(r'if \[ "\$fm" != "([0-9a-f]{64})"', text).group(1):
        bad.append('manifest')
    return bad


TEXT_KEPT = re.compile(r'^(ctl/watch[34]/[^/]+|mx_r2/code/job/[^/]+|my_r2/prestart/.*|(my_r2|smoke/[^/]+)/code/job/(?!job_payload|job\.json)[^/]+)$')


def snapshot():
    """Everything below this case's task root: type, size, digest, link target; the text of control and log files, uncut."""
    out = {}
    for base, dirs, names in os.walk(H):
        for n in sorted(dirs + names):
            p = os.path.join(base, n)
            rel = os.path.relpath(p, H)
            e = {}
            try:
                st = os.lstat(p)
                e.update(type=stat.filemode(st.st_mode), size=st.st_size)
                if stat.S_ISLNK(st.st_mode):
                    e.update(target=os.readlink(p), target_exists=os.path.exists(p))
                elif stat.S_ISREG(st.st_mode):
                    with open(p, 'rb') as f:
                        data = f.read()
                    e['sha256'] = sha(data)
                    if TEXT_KEPT.match(rel) and not rel.endswith(('.py', 'SCRIPT_SHA256.json')):
                        e['text'] = data.decode('utf-8', 'replace')
            except OSError as exc:
                e['error'] = repr(exc)
            out[rel] = e
    return out


def facts(o):
    o['snapshot'] = snapshot()
    o['runtime'] = os.path.exists(H + '/my_r2/runtime')
    o['prestart_files'] = tree(H + '/my_r2/prestart')
    o['progs'] = [r['prog'] for r in seen()]
    o['job_writes'] = JOB_WRITES
    o['terminal_record'] = None
    path = H + '/mx_r2/code/job/terminal.json'
    if os.path.lexists(path) and not os.path.islink(path) and os.path.isfile(path) and os.access(path, os.R_OK):
        o['terminal_record'] = text_of(path)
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
        buf = io.StringIO()
        LIVE['job_stdout'] = buf
        wrote = {'kind': kind, 'error': None}
        JOB_WRITES.append(wrote)
        with contextlib.redirect_stdout(buf):
            if kind == 'finish':
                J.finish({'result': r.get('result'), 'started': [], 'gate_counts': {}}, {'state': r['state'], 'reason': 'rehearsal', 'run': 'x'})
                wrote['caught'] = None
                wrote['stdout'] = buf.getvalue()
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
            except TypeError as e:
                if terminal is not None:
                    raise  # v2: only a run without terminal state may end so
                lines = [t.lineno for t in traceback.extract_tb(e.__traceback__) if t.filename == FX + '/job/job_formal_local.py']
                wrote['error'] = {'type': type(e).__name__, 'message': str(e), 'lines': lines}  # the driver compares the line
        steps = [json.loads(x) for x in buf.getvalue().splitlines() if x.startswith('{')]
        wrote['caught'] = next((x.get('error') for x in steps if x.get('section') == 'step_result'), None)
        wrote['stdout'] = buf.getvalue()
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


class Stuck(BaseException):
    """The harness ends a wait that has no end.  Not an Exception: the watcher's catch-all must not see it."""


class HarnessFault(BaseException):
    """Something injected by the harness failed.  Not an Exception, so it cannot pass as the watcher's hold."""


JOB_WRITES = []
LIVE = {}  # what the case has observed so far, for the crash and deadline path


def distinct(seq):
    out = []
    for x in seq:
        if not out or out[-1] != x:
            out.append(x)
    return out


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

    # which line decided: the watcher's own return lines and what escaped into main
    funcs = {n.name: n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in ('main', 'do_arm', 'mx_record', 'mx_job_alive')}
    return_lines = {k: {x.lineno for x in ast.walk(n) if isinstance(x, ast.Return)} for k, n in funcs.items()}
    codes = {getattr(M, k).__code__: k for k in funcs}
    returns, escaped, sleep_lines, wait_cards = [], [], [], []

    def watcher_lines(tb):
        return [t.lineno for t in traceback.extract_tb(tb) if t.filename == M.__file__]

    def local_trace(frame, event, arg):
        name = codes[frame.f_code]
        if event == 'return' and frame.f_lineno in return_lines[name]:
            returns.append([name, frame.f_lineno, arg if isinstance(arg, (bool, str)) else None])
        elif event == 'exception' and name == 'main':
            kind, value, tb = arg
            escaped.append({'type': kind.__name__, 'message': str(value), 'filename': getattr(value, 'filename', None), 'lines': watcher_lines(tb)})
        return local_trace

    def call_trace(frame, event, arg):
        if frame.f_code in codes:
            frame.f_trace_lines = False
            return local_trace
        return None

    def fast_sleep(s):
        caller = sys._getframe(1)
        sleep_lines.append(caller.f_lineno)
        if caller.f_code.co_name == 'wait_card':
            wait_cards.append(json.loads(json.dumps((M.STATE.get('cards') or {}).get('00000000:04:00.0'))))
        if not calls and not starts:
            sleeps.append(s)
        clock[0] += s
        fast_sleep.n += 1
        if fast_sleep.n > SPEC.get('max_sleeps', 80):
            raise Stuck()
        try:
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
        except Exception as e:
            raise HarnessFault(repr(e)) from e

    fast_sleep.n = 0
    M.time = types.SimpleNamespace(sleep=fast_sleep, time=lambda: clock[0], strftime=time.strftime)
    real_start = M.run_start

    def run_start(bus, run_id):
        calls.append(run_id)
        result = real_start(bus, run_id)
        if run_id != MY and result[0]:
            d = '%s/smoke/my_r2_%s/code' % (H, 'b2' if run_id == B2 else 'b3')
            table[d] = [(90001, 'python -B %s/train_entry.py --mode train' % d), (90002, 'python -B %s/job_formal_local.py' % d)]
        return result

    M.run_start = run_start
    real_script = M.script

    def script(bus, run_id):
        found = real_script(bus, run_id)  # called by the watcher's own run_start
        starts.append(run_id)  # as in v1: the pin was passed, the script has not run yet
        return found

    M.script = script
    M.own_pids_naming = lambda d: list(table.get(d, []))

    def no_signal(pid, sig):
        signals.append([pid, int(sig)])
        for d in table:
            table[d] = [x for x in table[d] if x[0] != pid]

    M.os = types.SimpleNamespace(**dict(vars(os), kill=no_signal))  # the watcher only: subprocess can still end its own child
    end, raised = 'returned', None
    err = io.StringIO()
    LIVE.update(calls=calls, starts=starts, signals=signals, sleeps=sleeps, sleep_lines=sleep_lines, returns=returns, escaped=escaped,
                wait_cards=wait_cards, errors=errors, watcher_stderr=err, state=M.STATE, mx_pid=mx.p.pid)
    sys.settrace(call_trace)
    try:
        with contextlib.redirect_stderr(err):
            M.main()
    except Stuck as e:
        end = 'still_waiting'
        raised = {'type': 'Stuck', 'lines': watcher_lines(e.__traceback__)}
    except HarnessFault as e:
        end = 'harness_fault'
        errors.append(repr(e))
    except Exception as e:
        end = 'raised'
        errors.append(repr(e))
        raised = {'type': type(e).__name__, 'message': str(e), 'lines': watcher_lines(e.__traceback__)}
    finally:
        sys.settrace(None)
        if not mx.p.stdin.closed:
            mx.p.stdin.close()
    my = M.STATE['my']
    saved = saved_why = saved_state = None
    if os.path.isfile(W + '/state.json'):
        saved_state = json.load(open(W + '/state.json'))
        saved, saved_why = saved_state['my'].get('phase'), saved_state['my'].get('why')
    by_main = [[n, ln] for n, ln, _ in returns if n == 'main']
    by_arm = [[n, ln] for n, ln, _ in returns if n == 'do_arm']
    leave = (by_main or by_arm or [None])[-1]
    gate_error = None
    if leave and leave[0] == 'main' and my.get('why', '') and my['why'].startswith('the gate failed:'):
        gate_error = escaped[-1] if escaped else {'type': 'none recorded'}
    records = [ln for n, ln, _ in returns if n == 'mx_record']
    events = [json.loads(x) for x in (text_of(W + '/watch.log') or '').splitlines()]
    alert = text_of(W + '/ALERT_mx_not_successful')
    outs = {n: text_of('%s/%s' % (W, n)) for n in sorted(os.listdir(W)) if n.startswith('start_') and n.endswith('.out')}
    o = said(outs.get('start_%s.out' % MY) or '')
    o.update({'end': end, 'errors': errors, 'phase': my.get('phase'), 'why': my.get('why'), 'saved_phase': saved, 'calls': calls, 'starts': starts,
              'signals': signals, 'alerts': sorted(n for n in os.listdir(W) if n.startswith('ALERT')), 'gate_sleeps': sleeps.count(300)})
    o.update({'raised': raised, 'exit': leave, 'gate_error': gate_error, 'record_line': records[-1] if records else None,
              'alive': distinct([[ln, v] for n, ln, v in returns if n == 'mx_job_alive']),
              'mx_pid': mx.p.pid, 'watcher_stderr': err.getvalue(), 'alert_text': alert,
              'alert_why': alert.rstrip('\n').split(' ', 1)[1] if alert and ' ' in alert else None,
              'saved_why': saved_why, 'logged_why': [e.get('why') for e in events if e.get('event') == 'mx_not_successful'],
              'card_stops': [[e.get('tag'), e.get('state'), e.get('reason')] for e in events if e.get('event') == 'smoke_card_stop'],
              'start_rcs': [[e.get('run_id'), e.get('rc')] for e in events if e.get('event') == 'start_script'],
              'smoke_seen': [my.get('smoke_steps'), my.get('smoke_peak_used_mib'), my.get('smoke_stopped_clean')],
              'sleep_lines': sleep_lines, 'wait_cards': distinct(wait_cards), 'all_returns': returns, 'escaped': escaped, 'log': events,
              'state': json.loads(json.dumps(M.STATE, default=repr)), 'saved_state': saved_state, 'start_outputs': outs})
    return facts(o)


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
    differing = mismatches()
    r = subprocess.run(['bash', '--noprofile', '--norc', path], env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=240)
    out = r.stdout.decode('utf-8', 'replace')
    LIVE.update(rc=r.returncode, stdout=out, stderr=r.stderr.decode('utf-8', 'replace'))
    time.sleep(0.2)
    deployed = tree(H + '/my_r2/code')
    err = r.stderr.decode('utf-8', 'replace')
    o = said(out)
    o.update({'rc': r.returncode, 'stops': [x for x in out.splitlines() if x.startswith('STOP')],
              'job_pid': any(x.startswith('job_pid=') for x in out.splitlines()),
              'deployed': {k: v for k, v in deployed.items() if not k.startswith(('job/job.out', 'job/job.err', 'job/job.pid', 'job/start_gpu.txt'))},
              'stderr': err, 'stdout': out, 'mismatch': differing, 'mkdir_error': 'mkdir' in err,
              'probe_txt': text_of(H + '/my_r2/prestart/cpu_probe.txt')})
    return facts(o)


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
    whole = r.stdout.decode('utf-8', 'replace')
    LIVE.update(rc=r.returncode, stdout=whole, stderr=r.stderr.decode('utf-8', 'replace'))
    out = whole.splitlines()
    W = H + '/ctl/watch4'
    watched = None
    if holder:
        watched = holder.poll() is None
        holder.stdin.close()
        holder.wait()
    events = [json.loads(x) for x in (text_of(W + '/watch.log') or '').splitlines()]
    alert = text_of(W + '/ALERT_mx_not_successful')
    o = {'rc': r.returncode, 'stops': [x for x in out if x.startswith('STOP')], 'stderr': r.stderr.decode('utf-8', 'replace'), 'stdout': whole,
         'other_watcher_alive': watched, 'failed_lines': [x for x in out if x.endswith(': FAILED')],
         'log_events': [e.get('event') for e in events], 'log': events, 'logged_why': [e.get('why') for e in events if e.get('event') == 'mx_not_successful'],
         'alert_text': alert, 'alert_why': alert.rstrip('\n').split(' ', 1)[1] if alert and ' ' in alert else None,
         'watch_err': text_of(W + '/watch.err'), 'why': None, 'mx_checked': False,
         'installed': 'installed 6 files as bound' in out, 'priority': next((x.split('=')[1] for x in out if x.startswith('watch_priority=')), None),
         'dry': any(x.startswith('dry v4: 3 scripts verified') for x in out), 'files': tree(W),
         'alerts': sorted(n for n in os.listdir(W) if n.startswith('ALERT')) if os.path.isdir(W) else [], 'phase': None, 'watcher_started': False}
    if os.path.isfile(W + '/state.json'):
        o['saved_state'] = json.load(open(W + '/state.json'))
        my = o['saved_state']['my']
        o.update(phase=my.get('phase'), why=my.get('why'), mx_checked=bool(my.get('mx_checked')))
    o['watcher_started'] = os.path.exists(W + '/watch.pid')
    if os.path.isdir('%s/scripts' % W):
        o['modes'] = sorted({oct(os.stat('%s/%s' % (W, n)).st_mode & 0o222) for n in ('watch_241_v4.py', 'cpu_probe.py', 'SCRIPT_SHA256.json') if os.path.exists('%s/%s' % (W, n))})
    return facts(o)


class CaseDeadline(BaseException):
    """390 s: the case ends itself and still prints what it saw."""


def ring(*_):
    raise CaseDeadline()


def safely(fn):
    try:
        return fn()
    except Exception as exc:
        return {'unread': repr(exc)}


def isolated():
    ro = lambda p: bool(os.statvfs(p).f_flag & os.ST_RDONLY)
    return (os.getpid() == 1 and os.getuid() == 1000 and not os.path.exists('/mnt/d') and not any(os.scandir('/home/thsxw'))
            and ro('/') and ro(FX) and not os.access(os.path.dirname(os.path.abspath(__file__)), os.W_OK)
            and os.path.ismount('/tmp') and not any(os.scandir('/tmp')))


if not isolated():
    sys.exit('STOP: not in the isolated namespace')
signal.signal(signal.SIGALRM, ring)
signal.alarm(390)
faulthandler.dump_traceback_later(405, exit=True)
try:
    build_world()
    obs = {'watcher': watcher_case, 'script': script_case, 'installer': installer_case}[SPEC['type']]()
except BaseException as e:
    signal.alarm(0)
    sys.settrace(None)
    text = lambda b: b.decode('utf-8', 'replace') if isinstance(b, bytes) else b
    obs = {'case_error': '%s: %r' % (type(e).__name__, e), 'traceback': traceback.format_exc(), 'partial_stdout': text(getattr(e, 'stdout', None)),
           'partial_stderr': text(getattr(e, 'stderr', None)), 'job_writes': JOB_WRITES,
           'live': safely(lambda: {k: v.getvalue() if isinstance(v, io.StringIO) else v for k, v in LIVE.items()}), 'snapshot': safely(snapshot), 'seen': safely(seen),
           'seen_text': safely(lambda: text_of(LOG))}
signal.alarm(0)
print('OBS ' + json.dumps(obs, sort_keys=True, default=repr))
