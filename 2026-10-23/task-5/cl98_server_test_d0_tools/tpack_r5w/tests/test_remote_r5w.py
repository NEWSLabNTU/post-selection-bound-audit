"""CL v0.98 T4-T6 wait-and-run fixture tests, on Linux inside the private tmpfs: the real start script, the real job script and the real status script, with a stand-in entry, a stand-in nvidia-smi and busctl, a stand-in /proc for other accounts and a stand-in ledger socket.
It says nothing about the entry on real Lightning or a GPU, and it cannot show what the server does to a process after a real SSH ends.  No network, no server path.  Run: tests/wsl_private_tmpfs.sh python3 -B -I tests/test_remote_r5w.py <out-json> [group ...]"""
import hashlib
import json
import os
import pickle
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(os.environ.get('CL98_R5W_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(T5 / 'cl98_server_test_d0_tools'))
sys.path.insert(2, str(REAL / 'rev8' / 'src'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_r5w as R  # noqa: E402
import run_r5w_status as S  # noqa: E402
import entry_checkpoint as CK  # noqa: E402

C.T5 = T5
CHECKS = []
TEMPLATE = json.loads((REAL / 'rev8' / 'RUN_CONFIG_TEMPLATE_v2.json').read_bytes().decode('utf-8'))
T1_CONFIG = json.loads((T5 / R.T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
ENTRIES = json.loads((REAL / 'APPROVED_ENVIRONMENT_EXCEPTIONS.json').read_bytes().decode('utf-8'))
OWN, OTHER = os.getuid(), os.getuid() + 1
RUN_ORDER = [s['id'] for s in R.STEPS if s['kind'] == 'run']
ORDER = [s['id'] for s in R.STEPS]
LAUNCHER = r'''
import json, os, sys, hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent.parent
def arg(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None
doc = json.loads(Path(arg('--config')).read_text())
f = {k: v['value'] for k, v in doc['fields'].items()}
run = f['run_identity']
scenario = json.loads((PROJECT / 'scenario.json').read_text())
with open(PROJECT / 'calls.jsonl', 'a') as fh:
    fh.write(json.dumps({'run': run, 'argv': sys.argv[1:], 'env': {k: os.environ.get(k) for k in f['required_process_env']}, 'stdin': os.readlink('/proc/self/fd/0'), 'own_session': os.getsid(0) == os.getpid(), 'limit': f['gpu_allocator_limit_mib'], 'adapter': f['multistep_lr_adapter']}) + '\n')
out = Path(f['output_dir'])
if arg('--resume-sha256'):
    parent = f['parent_roots'][0]
    rows = [json.loads(l) for l in (Path(parent['path']) / 'RUN_LINEAGE.jsonl').read_text().splitlines()]
    match = [r for r in rows if r.get('checkpoint_sha256') == arg('--resume-sha256') and r.get('run_id') == arg('--resume-run-id') and r.get('checkpoint_path') == arg('--resume-checkpoint')]
    if not match and not scenario.get('accept_bad_resume'):
        print(json.dumps({'refused': 'not registered', 'exit_code': 4}))
        sys.exit(4)
action = scenario.get(run) or {}
if action.get('rc'):
    print(json.dumps({'status': 'failed', 'exit_code': action['rc'], 'error': action.get('error', 'x')}))
    sys.exit(action['rc'])
out.mkdir()
rid = 'r' + run
rd = out / 'runs' / rid
rd.mkdir(parents=True)
(out / 'reservation.json').write_text('{}')
entries = f['approved_environment_exceptions']
env_row = {'matched': entries if not action.get('fewer_matched') else entries[1:], 'unmatched': [], 'unused_approved_entries': [], 'raw_issues': entries}
(rd / 'run_record.json').write_text(json.dumps({'run': run, 'import_report': {'environment': env_row}}))
(rd / 'sample_manifest.jsonl').write_text('{"record_key": "k"}\n')
(rd / 'step_log_rank0.jsonl').write_text('{"epoch": 1}\n')
events = []
if not action.get('no_limit'):
    events.append({'kind': 'gpu_allocator_limit', 'limit_mib': action.get('limit_mib', f['gpu_allocator_limit_mib']), 'device': 0})
if not action.get('no_peak'):
    events.append({'kind': 'gpu_memory_peak', 'device': 0, 'max_memory_allocated': 100, 'max_memory_reserved': 200})
(rd / 'run_events.jsonl').write_text(''.join(json.dumps(e) + '\n' for e in events))
lines = []
for e in range(1, f['segment']['max_epochs'] + 1):
    p = out / ('ckpt-%d.ckpt' % e)
    p.write_bytes(b'ckpt-%d' % e)
    lines.append(json.dumps({'kind': 'checkpoint_complete', 'epoch': e, 'checkpoint_path': str(p), 'checkpoint_sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'run_id': rid, 'root_id': run}))
(out / 'RUN_LINEAGE.jsonl').write_text('\n'.join(lines) + '\n')
print(json.dumps({'status': 'finished', 'run_id': rid, 'root_id': run, 'run_dir': str(rd), 'lineage': str(out / 'RUN_LINEAGE.jsonl')}))
'''
COMPARE = r'''
import json, sys
from pathlib import Path
PROJECT = Path(__file__).resolve().parent.parent.parent
scenario = json.loads((PROJECT / 'scenario.json').read_text())
spec = json.loads(sys.argv[sys.argv.index('--spec') + 1])
with open(PROJECT / 'compares.jsonl', 'a') as fh:
    fh.write(json.dumps(spec) + '\n')
d = [{'path': 'x'}] if scenario.get('compare_differs') else []
print(json.dumps({'differences': d, 'conclusion': 'c'}))
sys.exit(1 if d and not scenario.get('compare_rc_zero') else 0)
'''
# The table form is the real one, from the T2-T6 reading of 2026-11-01; the two --query forms with these fields have run on the server only without compute_mode.
TABLE_HEAD = '''+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 580.105.08             Driver Version: 580.105.08     CUDA Version: 13.0     |
+-----------------------------------------------------------------------------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
'''
TABLE_FOOT = '+-----------------------------------------------------------------------------------------+\n'
FAKE_SMI = r'''#!/usr/bin/python3
import json, os, sys
from pathlib import Path
PROJECT = Path(os.path.realpath(__file__)).parent.parent / 'proj'
scenario = json.loads((PROJECT / 'scenario.json').read_text())
count = PROJECT / 'gpu_card_queries'
query = sys.argv[1] if len(sys.argv) > 1 else ''
if query.startswith('--query-gpu'):
    count.write_text(str(int(count.read_text()) + 1 if count.exists() else 1))
n = int(count.read_text()) if count.exists() else 1
seq = scenario.get('gpu_seq') or [{}]
gpu = seq[min(n, len(seq)) - 1]
if query.startswith('--query-gpu'):
    if gpu.get('cards_rc'):
        sys.stderr.write('card query failed\n')
        sys.exit(gpu['cards_rc'])
    for line in gpu.get('cards', ['0, GPU-aaa, 00000000:01:00.0, NVIDIA GeForce RTX 5090, %d, 32607, %s' % (gpu.get('used', 200), gpu.get('mode', 'Default'))]):
        print(line)
elif query.startswith('--query-compute-apps'):
    if gpu.get('apps_rc'):
        sys.stderr.write('process query failed\n')
        sys.exit(gpu['apps_rc'])
    for line in gpu.get('apps', []):
        print(line)
else:
    if gpu.get('table_rc'):
        sys.exit(gpu['table_rc'])
    sys.stdout.write(gpu.get('table', HEAD + ''.join(row + '\n' for row in gpu.get('rows', ['|    0   N/A  N/A            2027      G   /usr/lib/xorg/Xorg                        4MiB |'])) + FOOT))
'''.replace('HEAD', repr(TABLE_HEAD)).replace('FOOT', repr(TABLE_FOOT))
FAKE_BUSCTL = r'''#!/usr/bin/python3
import json, os, sys
from pathlib import Path
PROJECT = Path(os.path.realpath(__file__)).parent.parent / 'proj'
scenario = json.loads((PROJECT / 'scenario.json').read_text())
answer = scenario.get('busctl', 'b false')
if answer is None:
    sys.stderr.write('no bus\n')
    sys.exit(1)
print(answer)
'''


def compute_row(pid, kind='C', name='/x/python', memory='6046MiB', gpu=0):
    return '|    %d   N/A  N/A      %10s  %5s   %-38s %8s |' % (gpu, pid, kind, name, memory)


def busy(used=13623, pid=555, kind='C', name='/x/python'):
    """One compute process on the target card."""
    return {'used': used, 'apps': ['GPU-aaa, %d, 6046, %s' % (pid, name)], 'rows': [compute_row(pid, kind, name)]}


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1500]})


class Thing:
    pass


class Fx:
    def __init__(self, base):
        self.base = Path(base)
        P = str(self.base / 'proj')
        venv = self.base / 'proj/env/venv'
        (venv / 'bin').mkdir(parents=True)
        (venv / 'pyvenv.cfg').write_text('home = /usr/bin\ninclude-system-site-packages = false\n')
        (venv / 'bin' / 'python').symlink_to('/usr/bin/python3')
        for d in ('code', 'runtime', 'data/h5/root7', 'ur/unitraj/configs/method'):
            (self.base / 'proj' / d).mkdir(parents=True)
        self.paths = {'project_root': P, 'interpreter': str(venv / 'bin/python'), 'unitraj_root': P + '/ur', 'deploy_dir': P + '/code/r5w', 'write_domain': P + '/runtime/r5w', 'socket': P + '/runtime/s.sock', 'cache_path': P + '/data'}
        table = {'train-s02-batch-0007_sample-0-%d-0' % i: {'kalman_difficulty': Thing(), 'h5_path': 'x'} for i in range(12)}
        data = pickle.dumps(table)
        (self.base / 'proj/data/h5/root7/file_list.pkl').write_bytes(data)
        self.root = dict(R.ROOT, h5_dir=P + '/data/h5/root7', h_count=12, file_list_sha256=hashlib.sha256(data).hexdigest(), basis={'path': P + '/data/h5/root7/gate_report.json', 'sha256': 'b' * 64})
        self.src = self.base / 'src'
        self.src.mkdir()
        (self.src / 'entry_launcher.py').write_text(LAUNCHER)
        (self.src / 'train_entry.py').write_text('# stand-in\n')
        (self.src / 'tpack_compare.py').write_text(COMPARE)
        self.account, self.host = __import__('pwd').getpwuid(os.getuid()).pw_name, socket.gethostname()
        bindir = self.base / 'bin'
        bindir.mkdir()
        (bindir / 'nvidia-smi').write_text(FAKE_SMI)
        (bindir / 'nvidia-smi').chmod(0o755)
        (bindir / 'busctl').write_text(FAKE_BUSCTL)
        (bindir / 'busctl').chmod(0o755)
        for tool in ('date', 'ps'):
            (bindir / tool).symlink_to(shutil.which(tool))
        self.proc = self.base / 'fakeproc'
        self.proc.mkdir()
        etc = self.base / 'etc'
        (etc / 'dropin').mkdir(parents=True)
        (etc / 'logind.conf').write_text('[Login]\n#KillUserProcesses=no\n#KillOnlyUsers=\n#RemoveIPC=yes\n')
        (etc / 'linger').mkdir()
        self.logind = {'main': str(etc / 'logind.conf'), 'dropin_dirs': [str(etc / 'dropin'), str(etc / 'absent-dir')], 'linger_dir': str(etc / 'linger')}
        self.scenario({})
        self.status = {'stages': {R.STAGE: {'cap_bytes': R.STAGE_CAP, 'fixed_overhead_bytes': 0, 'committed_bytes': 7843840, 'reserved_bytes': 0}}, 'reservations': [{'task_id': R.ROOT['acceptance_task_id'], 'state': 'COMMITTED'}, {'task_id': 'old', 'state': 'HELD'}]}
        self.status_fail_after = None
        self.server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.server.bind(self.paths['socket'])
        self.server.listen(8)
        self.requests = []
        threading.Thread(target=self.serve, daemon=True).start()

    def serve(self):
        while True:
            try:
                conn, _ = self.server.accept()
            except OSError:
                return
            line = conn.makefile('rb').readline()
            self.requests.append(line)
            if self.status_fail_after is not None and len(self.requests) > self.status_fail_after:
                conn.sendall((json.dumps({'ok': False, 'error': 'down'}) + '\n').encode())
            else:
                conn.sendall((json.dumps({'ok': True, 'result': self.status}) + '\n').encode())
            conn.close()

    def scenario(self, value):
        (self.base / 'proj/scenario.json').write_text(json.dumps(value))

    def owner(self, pid, *uids):
        (self.proc / str(pid)).mkdir()
        (self.proc / str(pid) / 'status').write_text('Name:\tp\nPid:\t%d\n' % pid + ('Uid:\t%d\t%d\t%d\t%d\n' % uids if uids else ''))

    def wait_params(self, **over):
        return dict({'run': 30, 'compare': 30, 'poll': 0.02, 'interval': 0.03, 'limit': 30}, **over)

    def payload(self, wait=None, **over):
        job = (HERE / 'job_r5w.py').read_bytes()
        kw = dict(account=self.account, hostname=self.host, root=self.root, wait=wait or self.wait_params(), gpu_target=dict(R.GPU_TARGET, proc_root=str(self.proc)), logind=self.logind, settle_s=0.05)
        kw.update(over)
        return R.make_payload(self.paths, TEMPLATE, T1_CONFIG, ENTRIES, self.src, 'f' * 64, job, **kw)

    def calls(self):
        p = self.base / 'proj/calls.jsonl'
        return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []

    def compares(self):
        p = self.base / 'proj/compares.jsonl'
        return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []

    def queries(self):
        p = self.base / 'proj/gpu_card_queries'
        return int(p.read_text()) if p.exists() else 0

    def job_dir(self):
        return Path(self.paths['deploy_dir']) / 'job'

    def terminal(self, wait_s=90):
        path = self.job_dir() / 'terminal.json'
        end = time.monotonic() + wait_s
        while time.monotonic() < end:
            if path.exists() and path.stat().st_mode & 0o777 == 0o444:
                return json.loads(path.read_text())
            time.sleep(0.02)
        return None

    def job_rows(self):
        p = self.job_dir() / 'rows.jsonl'
        return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []

    def env(self):
        clean = {k: v for k, v in os.environ.items() if k not in ('PYTHONHASHSEED', 'CUDA_VISIBLE_DEVICES', 'CUDA_DEVICE_ORDER', 'CUBLAS_WORKSPACE_CONFIG')}
        clean['PATH'] = str(self.base / 'bin')  # this machine's own nvidia-smi stays out of it
        return clean


def go(fx, payload=None):
    payload = payload or fx.payload()
    data = C.stdin_bytes(payload, R.GATE.remote_script.read_bytes())
    cp = subprocess.run(['/bin/sh', '-c', payload['python'] + ' -B -I -S -'], input=data, capture_output=True, timeout=120, env=fx.env())
    rows, bad = C.jsonl_rows(cp.stdout)
    done = next((r for r in rows if r.get('section') == 'done'), None)
    result = {'exit_code': cp.returncode, 'done': done, 'remote_completion_unknown': cp.returncode != 0 or not rows or rows[-1].get('section') != 'done'}
    adir = Path(tempfile.mkdtemp(dir='/tmp'))
    verdict, code = R.judge(rows, payload, result, adir, adir)
    return rows, verdict, code, cp.stderr.decode('utf-8', 'replace')


def go_status(fx, payload=None):
    payload = payload or S.make_payload(fx.paths, 'f' * 64, ledger_pid=os.getpid(), account=fx.account, hostname=fx.host)
    data = C.stdin_bytes(payload, S.GATE.remote_script.read_bytes())
    cp = subprocess.run(['/bin/sh', '-c', payload['python'] + ' -B -I -S -'], input=data, capture_output=True, timeout=120, env=fx.env())
    rows, bad = C.jsonl_rows(cp.stdout)
    done = next((r for r in rows if r.get('section') == 'done'), None)
    result = {'exit_code': cp.returncode, 'done': done, 'remote_completion_unknown': cp.returncode != 0 or not rows or rows[-1].get('section') != 'done'}
    adir = Path(tempfile.mkdtemp(dir='/tmp'))
    verdict, code = S.judge(rows, payload, result, adir, adir)
    return rows, verdict, code, adir, cp.stderr.decode('utf-8', 'replace')


def case(fn):
    def run():
        base = tempfile.mkdtemp(dir='/tmp')
        try:
            fn(Fx(base))
        except Exception:
            import traceback
            check(fn.__name__ + ' raised', False, traceback.format_exc()[-1400:])
        finally:
            shutil.rmtree(base, ignore_errors=True)
    run.__name__ = fn.__name__
    return run


def tree_hash(root):
    out = {}
    for base, dirs, names in os.walk(root):
        for name in dirs + names:
            full = os.path.join(base, name)
            st = os.lstat(full)
            out[full] = (st.st_mode, st.st_size, st.st_mtime_ns, hashlib.sha256(open(full, 'rb').read()).hexdigest() if os.path.isfile(full) else None)
    return out


# ---------------------------------------------------------------- the whole group


@case
def t_full_idle(fx):
    rows, v, code, err = go(fx)
    check('full: the start SSH ends with exit 0 and a running job', code == 0 and v['started'] is True, (code, v['summary'], err[-400:]))
    term = fx.terminal()
    check('full: completed, every run started and finished, in order', term and term['state'] == 'completed' and term['started_runs'] == RUN_ORDER and sorted(term['finished_runs']) == sorted(RUN_ORDER), term)
    jr = fx.job_rows()
    steps = [r for r in jr if r.get('section') == 'step_result']
    check('full: every step ok, in the planned order', [s['id'] for s in steps] == ORDER and all(s['ok'] for s in steps), [(s['id'], s['ok'], s.get('why')) for s in steps][:6])
    gates = [r for r in jr if r.get('section') == 'gpu_gate']
    check('full: one check for each of the eight runs, each path A with its whole snapshot', [g['run'] for g in gates] == RUN_ORDER and all(g['path'] == 'A' and g['state'] == 'idle' and set(g['raw']) == {'cards', 'apps', 'table'} for g in gates), [(g['run'], g['state']) for g in gates])
    section = [(r.get('section'), r.get('run') or r.get('id')) for r in jr if r.get('section') in ('gpu_gate', 'ledger_read', 'step_start', 'step_result')]
    check('full: card, then ledger, then the run start, every time', all(section[section.index(('gpu_gate', g)) + 1] == ('ledger_read', g) and section[section.index(('gpu_gate', g)) + 2] == ('step_start', g) for g in RUN_ORDER), section[:8])
    runs = [s for s in steps if s['kind'] == 'run']
    check('full: each run says which path it took and shows its limit and peaks', all(s['path'] == 'A' and s['memory']['limit'][0]['limit_mib'] == 4096 and s['memory']['peak'][0]['max_memory_reserved'] == 200 for s in runs), runs[0])
    calls = fx.calls()
    real = [c for c in calls if '--resume-sha256' not in c['argv'] or c['run'] != 'x-t5-rest' or c['argv'][c['argv'].index('--resume-sha256') + 1] != '0' * 64]
    check('full: the refusals come before the run they belong to, with new identities only', [c['run'] for c in calls].count('x-t5-rest') == 4 and set(c['run'] for c in calls) == set(RUN_ORDER) and not any(c['run'].startswith(('t2', 't3', 't4', 't5', 't6')) for c in real), [c['run'] for c in calls])
    check('full: every run has stdin /dev/null and its own session, the limit and the adapter', all(c['stdin'] == '/dev/null' and c['own_session'] and c['limit'] == 4096 and c['adapter'] == 'drop_verbose_keyword_v1' for c in calls), calls[0])
    cfgs = [json.loads(p.read_bytes())['fields'] for p in (Path(fx.paths['deploy_dir']) / 'configs').glob('x-*.json')]
    check('full: every run config asks the launcher for the bound GPU environment', len(cfgs) == 9 and all(c['required_process_env']['value'] == {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': '0', 'CUDA_DEVICE_ORDER': 'PCI_BUS_ID', 'CUBLAS_WORKSPACE_CONFIG': ':4096:8'} for c in cfgs), len(cfgs))
    compares = fx.compares()
    check('full: the same compares, on the new runs, in order', [c['mode'] for c in compares] == ['runs', 'resume', 'resume', 'milestone', 'resume', 'resume'] and Path(compares[0]['run_a']).parent.parent.name == 'x-t4-a' and Path(compares[0]['run_b']).parent.parent.name == 'x-t4-b' and compares[3]['milestone'] == 10 and compares[3]['saved_state_epochs'] == [9, 10] and [c.get('from_epoch') for c in compares] == [None, 3, 3, None, 10, 11], compares[:1])
    check('full: status reads only, once at the start and once before each run', fx.requests == [b'{"op": "status"}\n'] * 9, len(fx.requests))
    ddir = Path(fx.paths['deploy_dir'])
    check('full: deployed files and the job file 0444, the job file exclusive', all((p.stat().st_mode & 0o777) == 0o444 for p in ddir.glob('*.py')) and (fx.job_dir() / 'job.json').stat().st_mode & 0o777 == 0o444, None)
    cfg = json.loads((ddir / 'configs' / 'x-t4-a.json').read_bytes())['fields']
    check('full: the config holds the experiment values as decided', all(cfg[k]['value'] == w for k, w in (('train_batch_size', 1), ('accumulate_grad_batches', 1), ('precision', '32-true'), ('float32_matmul_precision', 'highest'), ('learning_rate', 0.00075), ('seed', 20261006), ('strategy', 'auto'), ('train_shuffle', False), ('gpu_allocator_limit_mib', 4096))) and cfg['devices']['value'] == [0], None)
    started = json.loads((fx.job_dir() / 'job_started.json').read_bytes())
    check('full: the start record holds PID, start ticks, argv, cgroup', isinstance(started['pid'], int) and started['argv'][4].endswith('job_r5w.py') and isinstance(started.get('start_ticks'), int) and started.get('cgroup') and started.get('lstart') and 'error' not in started, started)
    per_run = {p.stem: {k: v['value'] for k, v in json.loads(p.read_bytes())['fields'].items()} for p in (ddir / 'configs').glob('x-*.json') if '.refusals' not in p.name}
    check('full: one exp_name and one binding across the eight deployed configs', len(per_run) == 8 and {c['exp_name'] for c in per_run.values()} == {R.EXP_NAME} and len({CK.binding_config_sha256(c) for c in per_run.values()}) == 1, {k: (c['exp_name'], CK.binding_config_sha256(c)[:12]) for k, c in per_run.items()})
    check('full: the job says what it was given', next(r for r in jr if r.get('section') == 'job_start')['corun_free_mib'] == 8192, None)


@case
def t_detached(fx):
    """The SSH ends while the job still waits; the job goes on alone.  This is local process behaviour: what the server does after a real disconnect it cannot show."""
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'gpu_seq': [busy(30000)] * 40 + [{}]})
    t0 = time.monotonic()
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(interval=0.25)))
    took = time.monotonic() - t0
    check('detached: the start SSH returned with the job waiting and no terminal yet', code == 0 and not (fx.job_dir() / 'terminal.json').exists() and fx.queries() < 40, (code, took, fx.queries(), err[-300:]))
    started = next(r for r in rows if r.get('section') == 'job_started')
    pid = started['pid']
    alive = os.path.exists('/proc/%d' % pid)
    fd0 = os.readlink('/proc/%d/fd/0' % pid) if alive else None
    fd1 = os.readlink('/proc/%d/fd/1' % pid) if alive else None
    check('detached: its own session, stdin /dev/null, output in the job directory', alive and os.getsid(pid) == pid and fd0 == '/dev/null' and fd1.endswith('/job/rows.jsonl'), (alive, fd0, fd1))
    check('detached: the start ticks are the real ones', started.get('start_ticks') == int(open('/proc/%d/stat' % pid).read().rsplit(')', 1)[1].split()[19]) and started.get('lstart'), started)
    term = fx.terminal()
    check('detached: it goes on alone and finishes', term and term['state'] == 'completed', term)


# ---------------------------------------------------------------- the card rule, one branch each


def job_case(label, seq, want_state, want_end, setup=None, wait=None, start_ok=True, extra=None):
    @case
    def body(fx):
        fx.scenario(dict({'gpu_seq': seq}, **(extra or {})))
        if setup:
            setup(fx)
        rows, v, code, err = go(fx, fx.payload(wait=wait and fx.wait_params(**wait)))
        check('card %s: the start SSH %s' % (label, 'started the job' if start_ok else 'stopped it'), (code == 0) == start_ok, (code, v['summary'], err[-300:]))
        if not start_ok:
            check('card %s: nothing deployed, no job' % label, not Path(fx.paths['deploy_dir']).exists() and not Path(fx.paths['write_domain']).exists() and not fx.calls(), None)
            check('card %s: the stop names %s' % (label, want_state), want_state in str(v['summary']['reason']), v['summary'])
            return
        term = fx.terminal()
        jr = fx.job_rows()
        gates = [r for r in jr if r.get('section') == 'gpu_gate']
        check('card %s: ends as %s, state %s seen with its whole snapshot' % (label, want_end, want_state), term and term['state'] == want_end and any(g['state'] == want_state and g['raw'] for g in gates), (term, [g['state'] for g in gates][-4:]))
        if want_end == 'stopped_card':
            check('card %s: no entry run for the stopped step, no retry' % label, not (set(c['run'] for c in fx.calls()) & {term['run']} - {'x-t5-rest'}) and not (Path(fx.paths['write_domain']) / term['run']).exists() and not (Path(fx.paths['deploy_dir']) / 'configs' / (term['run'] + '.json')).exists(), term)
            check('card %s: the check is not repeated after a stop' % label, gates[-1]['state'] == want_state and len([g for g in gates if g['run'] == term['run']]) == 1 or len(seq) > 2, [g['state'] for g in gates])
    return body


def t_branches():
    p555 = lambda *uids: (lambda f: f.owner(555, *uids))
    other = p555(OTHER, OTHER, OTHER, OTHER)
    free8192 = 32607 - 8192
    # B start
    job_case('B at exactly the threshold', [{}, busy(free8192)] + [busy(free8192)] * 30, 'shared', 'completed', other)()
    job_case('another account with 8,192 MiB and more', [{}] + [busy(13623)] * 30, 'shared', 'completed', other)()
    # memory goes back to waiting
    job_case('one MiB under the threshold waits', [{}, busy(free8192 + 1), busy(free8192 + 1), {}], 'memory_wait', 'completed', other)()
    job_case('nobody listed with memory used waits as unattributed', [{}, {'used': 1025}, {'used': 2000}, {}], 'unattributed_wait', 'completed')()
    job_case('exactly the idle limit is idle', [{}] + [{'used': 1024}] * 30, 'idle', 'completed')()
    # the job ends
    for label, seq, state, setup in (
            ('this account alone', busy(), 'own_process', p555(OWN, OWN, OWN, OWN)),
            ('one uid of the process is this account', busy(), 'own_process', p555(OTHER, OWN, OTHER, OTHER)),
            ('an MPS server by name', busy(name='nvidia-cuda-mps-server'), 'mps', other),
            ('an MPS process, type M', busy(kind='M'), 'mps', other),
            ('an MPS client, type M+C', busy(kind='M+C'), 'mps', other),
            ('compute mode Exclusive_Process', dict(busy(), mode='Exclusive_Process'), 'compute_mode', other),
            ('compute mode not Default on an idle card', {'mode': 'Prohibited'}, 'compute_mode', None),
            ('MPS in the table on an idle card', {'rows': [compute_row(777, 'M', 'nvidia-cuda-mps-server')]}, 'mps', None),
            ('card query fails', {'cards_rc': 1}, 'query_unknown', None),
            ('process query fails', {'apps_rc': 1}, 'query_unknown', None),
            ('table query fails', {'table_rc': 1}, 'query_unknown', None),
            ('a card row of another form', {'cards': ['garbage']}, 'query_unknown', None),
            ('target memory not a number', {'cards': ['0, GPU-aaa, 00000000:01:00.0, NVIDIA GeForce RTX 5090, [N/A], 32607, Default']}, 'query_unknown', None),
            ('a process row of another form', {'apps': ['garbage']}, 'query_unknown', None),
            ('a table with no process section', {'table': 'nothing\n'}, 'query_unknown', None),
            ('a table row of another form', {'rows': ['| not a row |']}, 'query_unknown', None),
            ('a table that does not end', {'table': TABLE_HEAD + compute_row(5, 'G')}, 'query_unknown', None),
            ('no card listed', {'cards': []}, 'card_mismatch', None),
            ('the index on another bus', {'cards': ['0, GPU-aaa, 00000000:02:00.0, NVIDIA GeForce RTX 5090, 200, 32607, Default']}, 'card_mismatch', None),
            ('the index another model', {'cards': ['0, GPU-aaa, 00000000:01:00.0, Other, 200, 32607, Default']}, 'card_mismatch', None),
            ('another card first in bus order', {'cards': ['0, GPU-aaa, 00000000:01:00.0, NVIDIA GeForce RTX 5090, 200, 32607, Default', '1, GPU-bbb, 00000000:00:10.0, Other, 200, 32607, Default']}, 'card_mismatch', None),
            ('a process on a card not listed', {'apps': ['GPU-zzz, 555, 10, /x/y']}, 'card_mismatch', None),
            ('the owner has gone', busy(), 'owner_unknown', None),
            ('the status has no Uid line', busy(), 'owner_unknown', p555()),
            ('a pid that is not a number', {'used': 13623, 'apps': ['GPU-aaa, [N/A], 6046, /x/y'], 'rows': []}, 'owner_unknown', None)):
        job_case(label + ' at the start', [seq], state, None, setup, start_ok=False)()
        job_case(label + ' once the job runs', [{}, {}, seq], state, 'stopped_card', setup)()


@case
def t_other_card(fx):
    two = ['0, GPU-aaa, 00000000:01:00.0, NVIDIA GeForce RTX 5090, 200, 32607, Default', '1, GPU-bbb, 00000000:02:00.0, Other, 30000, 32607, Exclusive_Process']
    fx.scenario({'gpu_seq': [{'cards': two, 'apps': ['GPU-bbb, 777, 9000, /x/other'], 'rows': [compute_row(777, 'M', 'nvidia-cuda-mps-server', gpu=1)]}]})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    gates = [r for r in fx.job_rows() if r.get('section') == 'gpu_gate']
    check('card: another card busy, even in MPS, in another mode, with an owner not known: every run goes on as A', code == 0 and term and term['state'] == 'completed' and all(g['state'] == 'idle' and g['processes'] == [] and g['table_rows'] == [] for g in gates), (code, term, gates[:1]))


@case
def t_real_table_and_proc(fx):
    """The form read on the server on 2026-11-01, with this process in /proc for the owner read."""
    me = os.getpid()
    real = ['|    0   N/A  N/A            2027      G   /usr/lib/xorg/Xorg                        4MiB |', '|    0   N/A  N/A         3337544      G   /usr/bin/gnome-shell                    123MiB |', compute_row(me, 'C', '...117/envs/minddrive/bin/python', '6046MiB'), compute_row(me, 'C+G', '...Linux/CarlaUE4-Linux-Shipping', '7325MiB')]
    fx.scenario({'gpu_seq': [{}, {'used': 13623, 'apps': ['GPU-aaa, %d, 6046, /x/python' % me], 'rows': real}]})
    rows, v, code, err = go(fx, fx.payload(gpu_target=R.GPU_TARGET))
    term = fx.terminal()
    gate = next(g for g in fx.job_rows() if g.get('section') == 'gpu_gate')
    check('card: the real table form reads, and the real /proc form reads this account', term and term['state'] == 'stopped_card' and gate['state'] == 'own_process' and [r['type'] for r in gate['table_rows']] == ['G', 'G', 'C', 'C+G'] and gate['processes'][0]['uids'] == [OWN], (term, gate.get('state')))


# ---------------------------------------------------------------- waiting


@case
def t_never_started(fx):
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'gpu_seq': [busy(30000)]})
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(limit=0.3, interval=0.05)))
    term = fx.terminal()
    jr = fx.job_rows()
    check('wait: to the limit with low memory: never_started, no run, nothing reserved, no config, no root', code == 0 and term and term['state'] == 'never_started' and term['started_runs'] == [] and not fx.calls() and not list(Path(fx.paths['write_domain']).iterdir()) and not list((Path(fx.paths['deploy_dir']) / 'configs').iterdir()), (code, term))
    check('wait: the ledger was only read at the start: no request while it waited', fx.requests == [b'{"op": "status"}\n'], fx.requests)
    gates = [r for r in jr if r.get('section') == 'gpu_gate']
    check('wait: it looked again at the interval, and the last look was at the limit', 4 <= len(gates) <= 9 and gates[-1]['elapsed_s'] >= 0.3 and term['gate_counts'] == {'memory_wait': len(gates)}, (len(gates), gates[-1]['elapsed_s'], term))
    check('wait: the terminal file is exclusive and final', (fx.job_dir() / 'terminal.json').stat().st_mode & 0o777 == 0o444, None)


@case
def t_never_started_unattributed(fx):
    fx.scenario({'gpu_seq': [{'used': 5000}]})
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(limit=0.2, interval=0.05)))
    term = fx.terminal()
    check('wait: to the limit with unattributed memory: never_started, counted apart from low memory', code == 0 and term and term['state'] == 'never_started' and set(term['gate_counts']) == {'unattributed_wait'} and term['reason'] == 'unattributed_wait', term)


@case
def t_back_to_waiting(fx):
    """Between runs the card fills: back to waiting, nothing reserved meanwhile, then the same order."""
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'gpu_seq': [{}, {}, {}, busy(30000), busy(30000), {'used': 3000}, busy(13623)]})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    jr = fx.job_rows()
    gates = [(g['run'], g['state'], g['path']) for g in jr if g.get('section') == 'gpu_gate']
    check('wait: A, A, then waits on the third run, then B, in order', term and term['state'] == 'completed' and gates[:6] == [('x-t4-a', 'idle', 'A'), ('x-t4-b', 'idle', 'A'), ('x-t5-part', 'memory_wait', None), ('x-t5-part', 'memory_wait', None), ('x-t5-part', 'unattributed_wait', None), ('x-t5-part', 'shared', 'B')], gates[:7])
    runs = [s for s in jr if s.get('section') == 'step_result' and s['kind'] == 'run']
    check('wait: each run records the path it took', [s['path'] for s in runs] == ['A', 'A'] + ['B'] * 6 and [s['id'] for s in runs] == RUN_ORDER, [s['path'] for s in runs])
    check('wait: no ledger read for a run until its card check passed', fx.requests == [b'{"op": "status"}\n'] * 9, len(fx.requests))
    check('wait: the compare of the two done runs ran before the waiting, the done runs stay done', [r.get('id') for r in jr if r.get('section') == 'step_result'][:3] == ['x-t4-a', 'x-t4-b', 'cmp-t4'], None)


@case
def t_limit_after_partial(fx):
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'gpu_seq': [{}, {}, {}, busy(30000)]})
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(limit=2, interval=0.05)))
    term = fx.terminal()
    check('wait: the limit after two runs: its own terminal state, the done runs kept, the third never reserved', term and term['state'] == 'wait_limit_after_partial' and term['started_runs'] == ['x-t4-a', 'x-t4-b'] and sorted(term['finished_runs']) == ['x-t4-a', 'x-t4-b'] and (Path(fx.paths['write_domain']) / 'x-t4-a').exists() and not (Path(fx.paths['write_domain']) / 'x-t5-part').exists(), term)


@case
def t_limit_counts_from_start(fx):
    """The limit runs from the job's start, runs included: a check after it does not wait again."""
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'gpu_seq': [{}, {}, busy(30000)]})
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(limit=0.01, interval=0.05)))
    term = fx.terminal()
    gates = [g for g in fx.job_rows() if g.get('section') == 'gpu_gate']
    check('wait: the limit passed during the first run: the second look is the last', term and term['state'] == 'wait_limit_after_partial' and len(gates) == 2, (term, len(gates)))


# ---------------------------------------------------------------- run failures and the ledger


def end_case(label, scenario, want_end, want_run, prepare=None):
    @case
    def body(fx):
        fx.scenario(scenario)
        if prepare:
            prepare(fx)
        rows, v, code, err = go(fx)
        term = fx.terminal()
        calls = [c['run'] for c in fx.calls()]
        check('end %s: %s at %s' % (label, want_end, want_run), code == 0 and term and term['state'] == want_end and term.get('run') == want_run, (code, term, err[-200:]))
        later = RUN_ORDER[RUN_ORDER.index(want_run) + 1:]
        check('end %s: nothing later ran, nothing ran twice' % label, not (set(calls) & set(later)) and all(calls.count(r) == 1 for r in set(calls) if r != 'x-t5-rest'), calls)
    return body


def t_ends():
    end_case('out of memory is a failed run, no retry', {'x-t4-b': {'rc': 1, 'error': 'CUDA out of memory'}}, 'stopped_step', 'x-t4-b')()
    end_case('rc 9 stops, nothing filled in', {'x-t4-a': {'rc': 9}}, 'stopped_step', 'x-t4-a')()
    end_case('no allocator limit in the events', {'x-t4-a': {'no_limit': True}}, 'stopped_step', 'x-t4-a')()
    end_case('another allocator limit in the events', {'x-t4-a': {'limit_mib': 8192}}, 'stopped_step', 'x-t4-a')()
    end_case('no peak in the events', {'x-t4-a': {'no_peak': True}}, 'stopped_step', 'x-t4-a')()
    end_case('the five entries not all matched at the first run', {'x-t4-a': {'fewer_matched': True}}, 'stopped_step', 'x-t4-a')()

    def fail_after(n):
        def prepare(fx):
            fx.status_fail_after = n
        return prepare
    end_case('the daemon gone before the first run', {}, 'stopped_ledger', 'x-t4-a', fail_after(1))()
    end_case('the daemon gone before the third run', {}, 'stopped_ledger', 'x-t5-part', fail_after(3))()


@case
def t_compare_differs(fx):
    fx.scenario({'compare_differs': True})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    check('end: a compare difference stops the group at the compare', term and term['state'] == 'stopped_step' and term['run'] == 'cmp-t4' and [c['run'] for c in fx.calls()] == ['x-t4-a', 'x-t4-b'], term)


@case
def t_compare_differs_rc_zero(fx):
    fx.scenario({'compare_differs': True, 'compare_rc_zero': True})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    check('end: a compare that lists a difference and returns 0 still stops the group', term and term['state'] == 'stopped_step' and term['run'] == 'cmp-t4', term)


@case
def t_ledger_identity_at_run(fx):
    fx.status['reservations'].append({'task_id': R.STAGE + ':x-t4-b', 'state': 'COMMITTED'})
    rows, v, code, err = go(fx)
    check('start: an identity already in the ledger stops the start', code == 6 and 'already has a reservation' in v['summary']['reason'] and not Path(fx.paths['deploy_dir']).exists(), v['summary'])


# ---------------------------------------------------------------- the start SSH


def start_case(label, setup, want_text, over=None):
    @case
    def body(fx):
        setup(fx)
        before = fx.queries()
        rows, v, code, err = go(fx, fx.payload(**(over or {})))
        check('start %s: exit 6, no job, no deploy, no write domain' % label, code == 6 and v['started'] is False and not fx.calls() and not (fx.job_dir() / 'job.json').exists(), (code, v['summary'], err[-300:]))
        check('start %s: the reason says so' % label, want_text in str(v['summary']['reason']), v['summary'])
    return body


def t_start():
    def conf(text):
        def setup(f):
            Path(f.logind['main']).write_text(text)
        return setup

    def dropin(name, text):
        def setup(f):
            (Path(f.logind['dropin_dirs'][0]) / name).write_text(text)
        return setup

    def both(*fns):
        def setup(f):
            for fn in fns:
                fn(f)
        return setup

    def bus(value):
        def setup(f):
            f.scenario({'busctl': value})
        return setup
    start_case('KillUserProcesses=yes in logind.conf', conf('[Login]\nKillUserProcesses=yes\n'), 'KillUserProcesses is yes')()
    start_case('KillUserProcesses=yes in a drop-in', dropin('50-x.conf', '[Login]\nKillUserProcesses=yes\n'), 'KillUserProcesses is yes')()
    start_case('the running logind says true', bus('b true'), 'KillUserProcesses is yes')()
    start_case('not in any file, and no answer from logind', bus(None), 'cannot be determined')()
    start_case('an answer of another form, and not in any file', bus('s maybe'), 'cannot be determined')()
    start_case('a value that is no boolean', both(conf('[Login]\nKillUserProcesses=perhaps\n')), 'perhaps')()
    start_case('files say no, the running logind says true', both(conf('[Login]\nKillUserProcesses=no\n'), bus('b true')), 'KillUserProcesses is yes')()
    start_case('a later drop-in sets yes over an earlier no', both(dropin('10-a.conf', '[Login]\nKillUserProcesses=no\n'), dropin('20-b.conf', '[Login]\nKillUserProcesses=yes\n')), 'KillUserProcesses is yes')()

    def down(f):
        f.status_fail_after = 0
    start_case('the daemon does not answer', down, 'status refused')()

    def no_socket(f):
        f.server.close()
        os.unlink(f.paths['socket'])
    start_case('no socket', no_socket, 'FileNotFoundError')()

    def active(f):
        f.status['reservations'].append({'task_id': 'x', 'state': 'ACTIVE'})
    start_case('an ACTIVE reservation', active, 'ACTIVE reservations exist')()

    def over_cap(f):
        f.status['stages'][R.STAGE]['committed_bytes'] = R.STAGE_CAP - R.GIB
    start_case('billing plus the runs over the cap', over_cap, 'over the cap')()

    def wrong_stage(f):
        f.status['stages'][R.STAGE]['cap_bytes'] = 1
    start_case('another stage cap', wrong_stage, 'stage cap')()

    def batch(f):
        f.status['reservations'][0]['state'] = 'HELD'
    start_case('the input batch no longer accepted', batch, 'is not COMMITTED')()

    def old_list(f):
        f.root['file_list_sha256'] = '0' * 64
    start_case('the file list differs from what T3 read', old_list, 'differs from the one T3 read')()

    def ddir(f):
        os.mkdir(f.paths['deploy_dir'])
    start_case('the deploy directory exists', ddir, 'already exists')()

    def wd(f):
        os.mkdir(f.paths['write_domain'])
    start_case('the write domain exists', wd, 'already exists')()
    start_case('another account', lambda f: None, 'account or host differs', over={'account': 'nobody-else'})()


def t_logind_passes():
    def passes(label, setup, explicit, effective, linger):
        @case
        def body(fx):
            setup(fx)
            rows, v, code, err = go(fx)
            row = next(r for r in rows if r.get('section') == 'logind')
            check('logind %s: starts, and records what it read' % label, code == 0 and row['explicit'] == explicit and row['effective'] == effective and row['linger'] == linger and row['files'][0]['state'] == 'read' and row['raw']['busctl'], (code, row, v['summary']))
            if label.startswith('commented'):
                check('logind: the Kill and RemoveIPC lines of the file are kept', row['files'][0]['kill_lines'] == ['#KillUserProcesses=no', '#KillOnlyUsers=', '#RemoveIPC=yes'], row['files'][0])
            fx.terminal()
        return body

    def conf(text):
        def setup(f):
            Path(f.logind['main']).write_text(text)
        return setup

    def no_bus(f):
        f.scenario({'busctl': None})
        Path(f.logind['main']).write_text('[Login]\nKillUserProcesses=no\n')

    def linger(f):
        (Path(f.logind['linger_dir']) / f.account).write_text('')

    def override(f):
        Path(f.logind['main']).write_text('[Login]\nKillUserProcesses=yes\n')
        (Path(f.logind['dropin_dirs'][0]) / '50-x.conf').write_text('[Login]\nKillUserProcesses=no\n')
        f.scenario({'busctl': 'b false'})
    passes('commented in the file, false from the running logind, no linger', lambda f: None, None, False, 'absent')()
    passes('explicit no, no answer from logind', no_bus, False, None, 'absent')()
    passes('linger present is recorded and decides nothing', linger, None, False, 'present')()
    passes('a comment with yes is no value', conf('[Login]\n#KillUserProcesses=yes\n'), None, False, 'absent')()
    passes('outside [Login] is not this setting', conf('[Other]\nKillUserProcesses=yes\n[Login]\n'), None, False, 'absent')()


@case
def t_drop_in_override_is_refused_when_the_earlier_yes_stays(fx):
    """A yes that a later file overrides still makes the last value no; the running logind decides with it."""
    Path(fx.logind['main']).write_text('[Login]\nKillUserProcesses=yes\n')
    (Path(fx.logind['dropin_dirs'][0]) / '50-x.conf').write_text('[Login]\nKillUserProcesses=no\n')
    rows, v, code, err = go(fx)
    row = next(r for r in rows if r.get('section') == 'logind')
    check('logind: the last file wins: explicit no over an earlier yes', code == 0 and row['explicit'] is False, (code, row))
    fx.terminal()


@case
def t_second_start(fx):
    rows, v, code, err = go(fx)
    fx.terminal()
    before = len(fx.calls())
    rows2, v2, code2, err2 = go(fx)
    check('start: a second start of the same directories is refused: no second job', code2 == 6 and 'already exists' in v2['summary']['reason'] and len(fx.calls()) == before, v2['summary'])


@case
def t_low_memory_does_not_stop_the_start(fx):
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'gpu_seq': [busy(30000), {}]})
    rows, v, code, err = go(fx)
    check('start: low memory at the start is what the job waits for: it starts', code == 0, (code, v['summary']))
    fx.terminal()


@case
def t_job_refuses_changed_files(fx):
    payload = fx.payload()
    rows, v, code, err = go(fx, payload)
    fx.terminal()
    jp = Path(fx.paths['deploy_dir']) / 'job_payload.json'
    jf = fx.job_dir() / 'job.json'
    good = C.sha(jp.read_bytes())
    job_sha = C.sha(jf.read_bytes())
    env = fx.env()
    cp = subprocess.run([payload['interpreter'], '-B', '-I', '-S', str(Path(fx.paths['deploy_dir']) / 'job_r5w.py'), str(jp), '0' * 64, str(jf), job_sha], capture_output=True, env=env, timeout=30)
    check('job: another payload SHA: it does nothing', cp.returncode != 0 and b'differs from the SHA' in cp.stderr, cp.stderr[-200:])
    cp = subprocess.run([payload['interpreter'], '-B', '-I', '-S', str(Path(fx.paths['deploy_dir']) / 'job_r5w.py'), str(jp), good, str(jf), '0' * 64], capture_output=True, env=env, timeout=30)
    check('job: another job file SHA: it does nothing', cp.returncode != 0 and b'differs from the SHA' in cp.stderr, cp.stderr[-200:])


# ---------------------------------------------------------------- the status read


@case
def t_status_terminal(fx):
    rows, v, code, err = go(fx)
    term = fx.terminal()
    before = tree_hash(fx.paths['deploy_dir'])
    before.update(tree_hash(fx.paths['write_domain']))
    srows, sv, scode, adir, serr = go_status(fx)
    after = tree_hash(fx.paths['deploy_dir'])
    after.update(tree_hash(fx.paths['write_domain']))
    check('status: exit 0, the job state from its terminal file', scode == 0 and sv['job_state'] == 'TERMINAL' and sv['terminal']['state'] == 'completed', (scode, sv['summary'], serr[-300:]))
    check('status: nothing on the server changed', before == after, [k for k in set(before) | set(after) if before.get(k) != after.get(k)][:4])
    metas = {r['path']: r for r in srows if r.get('section') == 'file_meta'}
    wanted = [fx.paths['deploy_dir'] + '/job/' + n for n in ('job.json', 'job_started.json', 'rows.jsonl', 'terminal.json')]
    check('status: the job files came back whole, each compared', all(metas[p]['state'] == 'read' and metas[p]['whole'] for p in wanted) and not sv['mismatch'], [metas.get(p) for p in wanted][:2])
    check('status: named records came back, checkpoints and sample lists did not', any(p.endswith('run_events.jsonl') for p in metas) and not any(p.endswith(('.ckpt', 'sample_manifest.jsonl')) for p in metas), None)
    check('status: every path is under the named places', all(p.startswith((fx.paths['deploy_dir'] + '/', fx.paths['write_domain'] + '/')) for p in metas), None)
    ps = {r['who']: r for r in srows if r.get('section') == 'ps'}
    check('status: ps of the job PID and the ledger PID', set(ps) == {'job', 'ledger_daemon'} and ps['ledger_daemon']['running'] is True and ps['job']['running'] is False, ps)
    table = json.loads((adir / 'files' / 'FILE_NAME_MAP.json').read_bytes())
    check('status: saved under short names, with the map', all(r['saved_name'] and (adir / 'files' / r['saved_name']).exists() for r in table.values()), None)


@case
def t_status_running(fx):
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'gpu_seq': [busy(30000)]})
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(limit=6, interval=0.5)))
    srows, sv, scode, adir, serr = go_status(fx)
    ps = next(r for r in srows if r.get('section') == 'ps' and r['who'] == 'job')
    check('status: a job still waiting reads as RUNNING, same start time', scode == 0 and sv['job_state'] == 'RUNNING' and ps['same_start'] is True, (scode, sv['summary'], ps, serr[-200:]))
    metas = {r['path']: r for r in srows if r.get('section') == 'file_meta'}
    check('status: no terminal file yet is said as absent', metas[fx.paths['deploy_dir'] + '/job/terminal.json']['state'] == 'absent', None)
    fx.terminal()


@case
def t_status_reused_pid(fx):
    """A recorded PID now held by another process is not read as the job."""
    (Path(fx.paths['deploy_dir'])).mkdir()
    fx.job_dir().mkdir()
    (fx.job_dir() / 'job_started.json').write_text(json.dumps({'pid': os.getpid(), 'lstart': 'Thu Jan  1 00:00:00 1970', 'start_ticks': 1}))
    srows, sv, scode, adir, serr = go_status(fx)
    ps = next(r for r in srows if r.get('section') == 'ps' and r['who'] == 'job')
    check('status: another start time: not running, gone with no terminal', scode == 0 and ps['same_start'] is False and sv['job_state'] == 'GONE_NO_TERMINAL', (ps, sv['summary']))


@case
def t_status_defunct(fx):
    """A process that has ended and is not yet collected is not a running job."""
    proc = subprocess.Popen(['/bin/true'])
    time.sleep(0.2)
    lstart = subprocess.run(['ps', '-o', 'lstart=', '-p', str(proc.pid)], capture_output=True, text=True).stdout.strip()
    Path(fx.paths['deploy_dir']).mkdir()
    fx.job_dir().mkdir()
    (fx.job_dir() / 'job_started.json').write_text(json.dumps({'pid': proc.pid, 'lstart': lstart, 'start_ticks': 1}))
    srows, sv, scode, adir, serr = go_status(fx)
    proc.wait()
    ps = next(r for r in srows if r.get('section') == 'ps' and r['who'] == 'job')
    check('status: a defunct process is not running, gone with no terminal', scode == 0 and ps['same_start'] is True and ps['running'] is False and sv['job_state'] == 'GONE_NO_TERMINAL', (ps, sv['summary']))


@case
def t_status_gone(fx):
    (Path(fx.paths['deploy_dir'])).mkdir()
    fx.job_dir().mkdir()
    (fx.job_dir() / 'job_started.json').write_text(json.dumps({'pid': 4000000, 'lstart': 'x', 'start_ticks': 1}))
    srows, sv, scode, adir, serr = go_status(fx)
    check('status: a job that is gone with no terminal file is said so, and it is no failure of the read', scode == 0 and sv['job_state'] == 'GONE_NO_TERMINAL', (scode, sv['summary'], serr[-200:]))


@case
def t_status_nothing(fx):
    srows, sv, scode, adir, serr = go_status(fx)
    check('status: no job at all: read whole, state not known, nothing made', scode == 0 and sv['job_state'] == 'NOT_KNOWN' and not Path(fx.paths['deploy_dir']).exists(), (scode, sv['summary'], serr[-200:]))


@case
def t_status_caps(fx):
    Path(fx.paths['deploy_dir']).mkdir()
    fx.job_dir().mkdir()
    (fx.job_dir() / 'rows.jsonl').write_bytes(b'a' * 100 + b'END')
    (fx.job_dir() / 'stderr.txt').write_bytes(b'b' * 50)
    (fx.job_dir() / 'job.json').write_bytes(b'c' * 50)
    payload = S.make_payload(fx.paths, 'f' * 64, ledger_pid=os.getpid(), caps={'file': 20, 'total': 40}, account=fx.account, hostname=fx.host)
    srows, sv, scode, adir, serr = go_status(fx, payload)
    metas = {r['path']: r for r in srows if r.get('section') == 'file_meta'}
    rows_path = fx.paths['deploy_dir'] + '/job/rows.jsonl'
    table = json.loads((adir / 'files' / 'FILE_NAME_MAP.json').read_bytes())
    data = (adir / 'files' / table[rows_path]['saved_name']).read_bytes()
    check('status: a long file sends its end, under its cap, and says it is not whole', metas[rows_path]['sent'] == 20 and metas[rows_path]['whole'] is False and data.endswith(b'END') and len(data) == 20, metas[rows_path])
    check('status: the group cap stops further content; the size is still given', metas[fx.paths['deploy_dir'] + '/job/stderr.txt']['state'] == 'group_cap_reached' and metas[fx.paths['deploy_dir'] + '/job/stderr.txt']['size'] == 50 and sum(r.get('sent', 0) for r in metas.values()) == 40, {k: v.get('state') for k, v in metas.items() if 'job/' in k})


@case
def t_status_group_cap_cuts_a_file(fx):
    Path(fx.paths['deploy_dir']).mkdir()
    fx.job_dir().mkdir()
    (fx.job_dir() / 'rows.jsonl').write_bytes(b'a' * 100)
    (fx.job_dir() / 'job.json').write_bytes(b'c' * 50)
    payload = S.make_payload(fx.paths, 'f' * 64, ledger_pid=os.getpid(), caps={'file': 20, 'total': 30}, account=fx.account, hostname=fx.host)
    srows, sv, scode, adir, serr = go_status(fx, payload)
    metas = {r['path']: r for r in srows if r.get('section') == 'file_meta'}
    check('status: the room left under the group cap limits the next file', metas[fx.paths['deploy_dir'] + '/job/rows.jsonl']['sent'] == 10 and sum(r.get('sent', 0) for r in metas.values()) == 30, metas)


@case
def t_status_link(fx):
    Path(fx.paths['deploy_dir']).mkdir()
    fx.job_dir().mkdir()
    secret = fx.base / 'secret'
    secret.write_text('do not read')
    (fx.job_dir() / 'rows.jsonl').symlink_to(secret)
    srows, sv, scode, adir, serr = go_status(fx)
    metas = {r['path']: r for r in srows if r.get('section') == 'file_meta'}
    check('status: a link among the named paths is not followed', metas[fx.paths['deploy_dir'] + '/job/rows.jsonl']['state'] == 'read_failed' and b'do not read' not in b''.join((adir / 'files' / r['saved_name']).read_bytes() for r in json.loads((adir / 'files' / 'FILE_NAME_MAP.json').read_bytes()).values()), metas[fx.paths['deploy_dir'] + '/job/rows.jsonl'])


GROUPS = {'full': [t_full_idle, t_detached, t_other_card, t_real_table_and_proc], 'card': [t_branches], 'wait': [t_never_started, t_never_started_unattributed, t_back_to_waiting, t_limit_after_partial, t_limit_counts_from_start], 'ends': [t_ends, t_compare_differs, t_compare_differs_rc_zero],
          'start': [t_start, t_logind_passes, t_drop_in_override_is_refused_when_the_earlier_yes_stays, t_ledger_identity_at_run, t_second_start, t_low_memory_does_not_stop_the_start, t_job_refuses_changed_files], 'status': [t_status_terminal, t_status_running, t_status_reused_pid, t_status_defunct, t_status_gone, t_status_nothing, t_status_caps, t_status_group_cap_cuts_a_file, t_status_link]}


def main():
    out = sys.argv[1]
    groups = sys.argv[2:] or list(GROUPS)
    for g in groups:
        for fn in GROUPS[g]:
            fn()
    failed = [c for c in CHECKS if not c['ok']]
    Path(out).write_text(json.dumps({'groups': groups, 'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'checks': CHECKS}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('%d checks, %d failed' % (len(CHECKS), len(failed)))
    for c in failed:
        print('FAIL', ascii(c['check']), ascii(c['detail'])[:700])
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
