"""CL v0.98 T7 fixture tests, on Linux inside the private tmpfs: the real start script, the real job script and the real status script, with a stand-in entry, a stand-in nvidia-smi and busctl, a stand-in /proc for other accounts and a stand-in ledger socket.
It says nothing about the entry on real Lightning or a GPU, and it cannot show what the server does to a process after a real SSH ends.  No network, no server path.  Run: tests/wsl_private_tmpfs.sh python3 -B -I tests/test_remote_t7.py <out-json> [group ...]"""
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

HERE = Path(os.environ.get('CL98_T7_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(T5 / 'cl98_server_test_d0_tools'))
sys.path.insert(2, str(REAL / 'rev9' / 'src'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_t7 as R  # noqa: E402
import run_t7_status as S  # noqa: E402
import run_t7_stop_old as X  # noqa: E402
import entry_checkpoint as CK  # noqa: E402

C.T5 = T5
CHECKS = []
TEMPLATE = json.loads((REAL / 'rev9' / 'RUN_CONFIG_TEMPLATE_v2.json').read_bytes().decode('utf-8'))
T1_CONFIG = json.loads((T5 / R.T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
ENTRIES = json.loads((REAL / 'APPROVED_ENVIRONMENT_EXCEPTIONS.json').read_bytes().decode('utf-8'))
OWN, OTHER = os.getuid(), os.getuid() + 1
RUN_ORDER = [s['id'] for s in R.STEPS if s['kind'] == 'run']
ORDER = [s['id'] for s in R.STEPS if 'id' in s]
LAUNCHER = r'''
import json, math, os, sys, hashlib, struct, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent.parent
def arg(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None
doc = json.loads(Path(arg('--config')).read_text())
f = {k: v['value'] for k, v in doc['fields'].items()}
run = f['run_identity']
batch = f['train_batch_size']
scenario = json.loads((PROJECT / 'scenario.json').read_text())
with open(PROJECT / 'calls.jsonl', 'a') as fh:
    fh.write(json.dumps({'run': run, 'batch': batch, 'argv': sys.argv[1:], 'stdin': os.readlink('/proc/self/fd/0'), 'own_session': os.getsid(0) == os.getpid()}) + '\n')
out = Path(f['output_dir'])
action = scenario.get(run) or {}
(PROJECT / 'current_run').write_text(json.dumps({'run': run, 'pid': os.getpid()}))
time.sleep(action.get('sleep', 0.12))
(PROJECT / 'current_run').unlink()
if action.get('rc'):
    if action.get('oom'):
        sys.stderr.write('RuntimeError: CUDA out of memory. Tried to allocate 2.00 GiB\n')
    if action.get('oom_out'):
        print(action['oom_out'])
    print(json.dumps({'status': 'failed', 'exit_code': action['rc']}))
    sys.exit(action['rc'])
if arg('--resume-sha256'):
    parent = f['parent_roots'][0]
    rows = [json.loads(l) for l in (Path(parent['path']) / 'RUN_LINEAGE.jsonl').read_text().splitlines()]
    if not [r for r in rows if r.get('checkpoint_sha256') == arg('--resume-sha256') and r.get('run_id') == arg('--resume-run-id') and r.get('checkpoint_path') == arg('--resume-checkpoint')]:
        print(json.dumps({'refused': 'not registered', 'exit_code': 4}))
        sys.exit(4)
out.mkdir()
rid = 'r' + run
rd = out / 'runs' / rid
rd.mkdir(parents=True)
(out / 'reservation.json').write_text('{}')
entries = f['approved_environment_exceptions']
(rd / 'run_record.json').write_text(json.dumps({'run': run, 'import_report': {'environment': {'matched': entries if not action.get('fewer_matched') else entries[1:], 'unmatched': [], 'unused_approved_entries': [], 'raw_issues': entries}}}))
(rd / 'sample_manifest.jsonl').write_text('{"record_key": "k"}\n')
samples = len(json.loads(Path(f['segment']['sample_indices_file']['path']).read_text()))
per_epoch = math.ceil(samples / batch)
first = 2 if arg('--resume-sha256') else 1
steps, times = [], []
clock = 100.0
for e in range(first, f['segment']['max_epochs'] + 1):
    for b in range(per_epoch - (1 if action.get('short_epoch') else 0)):
        count = batch if b < per_epoch - 1 else samples % batch or batch
        if action.get('wrong_tail') and b == per_epoch - 1:
            count = 1
        value = float('nan') if action.get('nan') and b == 2 else 1000.0 + e * 10 + b
        steps.append({'epoch': e, 'batch_idx': b, 'indices_count': count, 'loss_hex': b'\0\0'.hex() if action.get('wide') else struct.pack('<d' if action.get('double') else '<f', value).hex()})
        slow = 4 if e == 1 else 1  # the warm-up epoch reads differently, so the window shows
        clock += 0.75 * slow
        times.append({'epoch': e, 'batch_idx': b, 'samples': count if e > 1 else 1, 'before_batch_s': 0.25 * slow, 'batch_s': 0.5 * slow, 'end_s': clock})
if action.get('swapped'):
    steps[0], steps[1] = steps[1], steps[0]
if action.get('touch_parent'):
    (Path(f['parent_roots'][0]['path']) / 'touched').write_text('x')
(rd / 'step_log_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in steps))
second = [r for r in times if r['epoch'] == 2]
broken = action.get('timing')
if broken == 'short':
    times.remove(second[-1])
elif broken == 'dup':
    times.append(dict(second[-1]))
elif broken == 'swap':
    i = times.index(second[0])
    times[i], times[i + 1] = times[i + 1], times[i]
elif broken == 'same_index':
    second[1]['batch_idx'] = second[0]['batch_idx']
elif broken == 'index_swapped':
    second[0]['batch_idx'], second[1]['batch_idx'] = second[1]['batch_idx'], second[0]['batch_idx']
elif broken == 'samples':
    second[0]['samples'], second[-1]['samples'] = second[-1]['samples'], second[0]['samples']
elif broken == 'nan':
    second[1]['batch_s'] = float('nan')
elif broken == 'inf':
    second[1]['before_batch_s'] = float('inf')
elif broken == 'negative':
    second[1]['batch_s'] = -0.5
elif broken == 'text':
    second[1]['end_s'] = 'soon'
elif broken == 'true':
    second[1]['batch_s'] = True
elif broken == 'no_field':
    del second[1]['before_batch_s']
elif broken == 'order':
    second[1]['end_s'] = second[0]['end_s'] - 1
elif broken == 'zero':
    for r in second:
        r.update(before_batch_s=0.0, batch_s=0.0, end_s=5.0)
elif broken == 'first_epoch_dup':
    times.insert(0, dict(times[0]))
if broken != 'no_file':
    tail = {'garbled': 'not json\n', 'not_a_row': '[1]\n'}.get(broken, '')
    (rd / 'timing_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in times) + tail)
events = []
if action.get('limit'):
    events.append({'kind': 'gpu_allocator_limit', 'limit_mib': 4096, 'device': 0})
if not action.get('no_peak'):
    events.append({'kind': 'gpu_memory_peak', 'device': 0, 'max_memory_allocated': 100, 'max_memory_reserved': 200})
(rd / 'run_events.jsonl').write_text(''.join(json.dumps(e) + '\n' for e in events))
lines = []
for e in range(first, f['segment']['max_epochs'] + 1):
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
    current = PROJECT / 'current_run'
    if current.exists():
        now = json.loads(current.read_text())
        sampled = (scenario.get('sampling') or {}).get(now['run'], {})
        if sampled.get('rc'):
            sys.stderr.write('sample query failed\n')
            sys.exit(sampled['rc'])
        mem = sampled.get('mem', 10000)
        if sampled.get('mem_seq'):
            taken = PROJECT / 'samples_taken'
            i = int(taken.read_text()) if taken.exists() else 0
            taken.write_text(str(i + 1))
            mem = sampled['mem_seq'][min(i, len(sampled['mem_seq']) - 1)]
        for line in sampled.get('apps', ['GPU-aaa, {pid}, %s, /x/entry' % mem]):
            print(line.format(pid=now['pid']))
        sys.exit(0)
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
    if not ok and os.environ.get('CL98_T7_FAIL_FAST'):  # the mutation check needs one failure, not all of them
        Path(sys.argv[1]).write_text(json.dumps({'groups': [], 'total': len(CHECKS), 'failed': 1, 'failures': [CHECKS[-1]], 'checks': []}), encoding='utf-8')
        os._exit(1)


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
        self.paths = {'project_root': P, 'interpreter': str(venv / 'bin/python'), 'unitraj_root': P + '/ur', 'deploy_dir': P + '/code/t7', 'write_domain': P + '/runtime/t7', 'socket': P + '/runtime/s.sock', 'cache_path': P + '/data'}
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
        self.status = {'stages': {R.STAGE: {'cap_bytes': R.STAGE_CAP, 'fixed_overhead_bytes': 0, 'committed_bytes': 833351680, 'reserved_bytes': 0}}, 'reservations': [{'task_id': R.ROOT['acceptance_task_id'], 'state': 'COMMITTED'}, {'task_id': 'old', 'state': 'HELD'}]}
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
        return dict({'run': 30, 'compare': 30, 'poll': 0.01, 'interval': 0.03, 'limit': 30, 'sample': 0.03}, **over)

    def payload(self, wait=None, **over):
        job = (HERE / 'job_t7.py').read_bytes()
        kw = dict(account=self.account, hostname=self.host, root=self.root, wait=wait or self.wait_params(), gpu_target=dict(R.GPU_TARGET, proc_root=str(self.proc)), logind=self.logind, settle_s=0.02)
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


# ---------------------------------------------------------------- T7: whole group and the selection rule


CANDS = ['t7-c64', 't7-c128']
TOTAL_MIB = 32607
LINE_MIB = 26085  # 80 % of 32,607 is 26,085.6


def rows_of(fx):
    jr = fx.job_rows()
    return jr, [r for r in jr if r.get('section') == 'step_result'], [r for r in jr if r.get('section') == 'gpu_gate'], next((r for r in jr if r.get('section') == 'selection'), None)


@case
def t_full_128(fx):
    fx.scenario({'sampling': {'t7-c64': {'mem': 9000}, 't7-c128': {'mem': 15000}}})
    rows, v, code, err = go(fx)
    check('full: the start SSH ends with exit 0 and a running job', code == 0 and v['started'] is True, (code, v['summary'], err[-400:]))
    term = fx.terminal()
    jr, steps, gates, sel = rows_of(fx)
    check('full: completed, five runs, 128 chosen by the tool', term and term['state'] == 'completed' and term['selected_batch'] == 128 and term['started_runs'] == ['t7-c64', 't7-c128', 't7-rep', 't7-part', 't7-rest'], term)
    check('full: the steps in order', [s['id'] for s in steps] == ['t7-c64', 't7-c128', 't7-rep', 'cmp-rep', 't7-part', 't7-rest', 'cmp-rest'] and all(s['ok'] for s in steps), [(s['id'], s['ok'], s.get('why')) for s in steps])
    calls = fx.calls()
    check('full: batch 64, then 128, then the choice three times', [(c['run'], c['batch']) for c in calls] == [('t7-c64', 64), ('t7-c128', 128), ('t7-rep', 128), ('t7-part', 128), ('t7-rest', 128)], calls)
    check('full: every run stdin /dev/null, its own session', all(c['stdin'] == '/dev/null' and c['own_session'] for c in calls), calls[0])
    check('full: only path A, a whole snapshot each time', [g['run'] for g in gates] == ['t7-c64', 't7-c128', 't7-rep', 't7-part', 't7-rest'] and all(g['state'] == 'idle' and g['path'] == 'A' and set(g['raw']) == {'cards', 'apps', 'table'} for g in gates), [(g['run'], g['state']) for g in gates])
    after = [r for r in jr if r.get('section') == 'gpu_gate_after']
    check('full: one look after each run', [g['run'] for g in after] == ['t7-c64', 't7-c128', 't7-rep', 't7-part', 't7-rest'], len(after))
    cfg = {p.stem: {k: x['value'] for k, x in json.loads(p.read_bytes())['fields'].items()} for p in (Path(fx.paths['deploy_dir']) / 'configs').glob('t7-*.json')}
    check('full: the fixed values in all five configs', len(cfg) == 5 and all(c['float32_matmul_precision'] == 'medium' and c['precision'] == '32-true' and c['learning_rate'] == 0.00075 and c['lr_scale_with_batch'] is False and c['accumulate_grad_batches'] == 1 and c['devices'] == [0] and c['strategy'] == 'auto' and c['train_shuffle'] is False and c['drop_last'] is False and c['load_num_workers'] == 0 and c['seed'] == 20261006 and c['logger'] == 'none' and c['profiler'] == 'none' and c['gpu_allocator_limit_mib'] is None and c['exp_name'] == R.EXP_NAME for c in cfg.values()), {k: c['float32_matmul_precision'] for k, c in cfg.items()})
    bind = {k: CK.binding_config_sha256(c) for k, c in cfg.items()}
    check('full: the choice and its repeat, part and rest share one binding; the other candidate has its own', len({bind['t7-c128'], bind['t7-rep'], bind['t7-part'], bind['t7-rest']}) == 1 and bind['t7-c64'] != bind['t7-c128'], bind)
    check('full: the parts differ in epochs, the rest names its parent', cfg['t7-part']['segment']['max_epochs'] == 1 and cfg['t7-rest']['segment']['max_epochs'] == 2 and cfg['t7-rest']['parent_roots'][0]['root_id'] == 't7-part', None)
    compares = fx.compares()
    check('full: the repeat against the chosen candidate; the rest from epoch 2 against it, with the part as parent', [c['mode'] for c in compares] == ['runs', 'resume'] and Path(compares[0]['run_a']).parent.parent.name == 't7-c128' and Path(compares[0]['run_b']).parent.parent.name == 't7-rep' and compares[0]['epochs'] == [1, 2] and Path(compares[1]['run_a']).parent.parent.name == 't7-c128' and compares[1]['from_epoch'] == 2 and compares[1]['final_epoch'] == 2 and [r['root_id'] for r in compares[1]['bound_roots']] == ['t7-part', 't7-rest'], compares)
    c128 = next(s for s in steps if s['id'] == 't7-c128')
    m = c128['memory']
    check('full: the observed peak, its sample count, interval and scope are recorded', m['memory'] == 'known' and m['observed_peak_mib'] == 15000 and m['valid_samples'] >= 1 and m['failed_samples'] == 0 and m['interval_s'] == 0.03 and 'observed peak, not an absolute one' in m['scope'] and 'CUDA context' in m['scope'], m)
    check('full: the second reading from the allocator is kept', c128['allocator_peaks']['peak'][0]['max_memory_reserved'] == 200 and not c128['allocator_peaks']['limit'], c128['allocator_peaks'])
    t = c128['measured']
    check('full: measured over epoch 2: wall, samples per second, median and max, share before the batch, checkpoint sizes', t['window'] == 'epoch 2' and t['samples'] == 805 and abs(t['wall_s'] - 7 * 0.75) < 1e-6 and abs(t['batch_s_median'] - 0.5) < 1e-9 and abs(t['batch_s_max'] - 0.5) < 1e-9 and abs(t['before_batch_share'] - 1 / 3) < 1e-9 and t['checkpoint_bytes'], t)
    check('full: the selection row says what decided, and no loss', sel and sel['selected_batch'] == 128 and sel['candidates']['64']['qualified'] and sel['candidates']['128']['qualified'] and 'loss' not in json.dumps(sel), sel)
    check('full: status reads only: once at the start, once before each run', fx.requests == [b'{"op": "status"}\n'] * 6, len(fx.requests))
    check('full: the first candidate opens with the environment table, as T2 did', next(x for x in R.STEPS if x.get('id') == 't7-c64')['check_environment'] is True, None)
    started = json.loads((fx.job_dir() / 'job_started.json').read_bytes())
    check('full: the start record holds PID, ticks, argv, cgroup', isinstance(started['pid'], int) and isinstance(started.get('start_ticks'), int) and started.get('lstart') and 'error' not in started, started)


@case
def t_detached(fx):
    """The SSH ends while the job still waits; the job goes on alone.  This is local process behaviour: what the server does after a real disconnect it cannot show."""
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'gpu_seq': [busy(30000)] * 40 + [{}]})
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(interval=0.25)))
    check('detached: the start SSH returned with the job waiting and no terminal yet', code == 0 and not (fx.job_dir() / 'terminal.json').exists() and fx.queries() < 40, (code, fx.queries(), err[-300:]))
    started = next(r for r in rows if r.get('section') == 'job_started')
    pid = started['pid']
    alive = os.path.exists('/proc/%d' % pid)
    fd0 = os.readlink('/proc/%d/fd/0' % pid) if alive else None
    fd1 = os.readlink('/proc/%d/fd/1' % pid) if alive else None
    check('detached: its own session, stdin /dev/null, output in the job directory', alive and os.getsid(pid) == pid and fd0 == '/dev/null' and fd1.endswith('/job/rows.jsonl'), (alive, fd0, fd1))
    term = fx.terminal()
    check('detached: it goes on alone and finishes', term and term['state'] == 'completed', term)


def select_case(label, mem64, mem128, selected, end, runs_after=True):
    @case
    def body(fx):
        fx.scenario({'sampling': {'t7-c64': {'mem': mem64}, 't7-c128': {'mem': mem128}, 't7-rep': {'mem': 1}, 't7-part': {'mem': 1}, 't7-rest': {'mem': 1}}})
        rows, v, code, err = go(fx)
        term = fx.terminal()
        jr, steps, gates, sel = rows_of(fx)
        calls = [(c['run'], c['batch']) for c in fx.calls()]
        check('select %s: ends %s with %r' % (label, end, selected), term and term['state'] == end and term['selected_batch'] == selected and sel['selected_batch'] == selected, (term, sel))
        want = [('t7-c64', 64), ('t7-c128', 128)] + ([('t7-rep', selected), ('t7-part', selected), ('t7-rest', selected)] if selected else [])
        check('select %s: the runs are those of the rule, at the choice' % label, calls == want, calls)
        if selected:
            compares = fx.compares()
            check('select %s: the repeat is compared with the chosen candidate' % label, Path(compares[0]['run_a']).parent.parent.name == 't7-c%d' % selected, compares[:1])
    return body


def t_select():
    select_case('128 qualifies', 9000, 15000, 128, 'completed')()
    select_case('128 over the line, 64 qualifies', 9000, LINE_MIB + 1, 64, 'completed')()
    select_case('128 exactly on the line qualifies', 9000, LINE_MIB, 128, 'completed')()
    select_case('64 over the line, 128 under: the order decides', LINE_MIB + 1, 15000, 128, 'completed')()
    select_case('both over the line: report, no candidate added', LINE_MIB + 1, LINE_MIB + 1, None, 'no_candidate')()

    def exact(label, peak, selected):
        @case
        def body(fx):
            fx.scenario({'gpu_seq': [{'cards': ['0, GPU-aaa, 00000000:01:00.0, NVIDIA GeForce RTX 5090, 200, 32500, Default']}], 'sampling': {'t7-c64': {'mem': 9000}, 't7-c128': {'mem': peak}}})
            rows, v, code, err = go(fx)
            term = fx.terminal()
            check('select, a card of 32,500 MiB with its line at exactly 26,000: %s' % label, term and term['state'] == 'completed' and term['selected_batch'] == selected, term)
        return body
    exact('exactly on the line qualifies', 26000, 128)()
    exact('one over it does not', 26001, 64)()


# ---------------------------------------------------------------- T7: what stops the group


def stop_case(label, scenario, end, run, ran, setup=None, reason=None):
    @case
    def body(fx):
        fx.scenario(scenario)
        if setup:
            setup(fx)
        rows, v, code, err = go(fx)
        term = fx.terminal()
        calls = [c['run'] for c in fx.calls()]
        check('stop %s: ends %s at %s' % (label, end, run), code == 0 and term and term['state'] == end and term.get('run') == run, (code, term, err[-200:]))
        check('stop %s: exactly these runs, no later one, none twice' % label, calls == ran, calls)
        if reason:
            check('stop %s: for this reason' % label, term and reason in term['reason'], term)
        check('stop %s: nothing chosen, nothing filled in later' % label, term and term['selected_batch'] is None or run in ('t7-rep', 't7-part', 't7-rest', 'cmp-rep', 'cmp-rest'), term)
        tree = [p.name for p in Path(fx.paths['write_domain']).iterdir()]
        check('stop %s: what finished stays where it is' % label, all(r in tree for r in ran if not (scenario.get(r) or {}).get('rc')), tree)
        check('stop %s: one job row at the end, in the terminal file' % label, (fx.job_dir() / 'terminal.json').stat().st_mode & 0o777 == 0o444, None)
    return body


OTHER_IN_SAMPLE = {'apps': ['GPU-aaa, {pid}, 9000, /x/entry', 'GPU-aaa, 555, 6000, /x/other']}


def t_stops():
    other = lambda f: f.owner(555, OTHER, OTHER, OTHER, OTHER)
    own = lambda f: f.owner(555, OWN, OWN, OWN, OWN)
    stop_case('c64 seen with another account', {'sampling': {'t7-c64': OTHER_IN_SAMPLE}}, 'stopped_disturbed', 't7-c64', ['t7-c64'], other)()
    stop_case('c128 seen with another account: 64 is kept and not chosen', {'sampling': {'t7-c128': OTHER_IN_SAMPLE}}, 'stopped_disturbed', 't7-c128', CANDS, other)()
    stop_case('another process of this account in a sample', {'sampling': {'t7-c64': OTHER_IN_SAMPLE}}, 'stopped_disturbed', 't7-c64', ['t7-c64'], own)()
    stop_case('a process whose owner cannot be read in a sample', {'sampling': {'t7-c64': OTHER_IN_SAMPLE}}, 'stopped_disturbed', 't7-c64', ['t7-c64'])()
    stop_case('another account found right after the run', {'gpu_seq': [{}, {}, busy()]}, 'stopped_disturbed', 't7-c64', ['t7-c64'], other)()
    stop_case('the repeat seen with another account', {'sampling': {'t7-rep': OTHER_IN_SAMPLE}}, 'stopped_disturbed', 't7-rep', CANDS + ['t7-rep'], other)()
    stop_case('the part seen with another account', {'sampling': {'t7-part': OTHER_IN_SAMPLE}}, 'stopped_disturbed', 't7-part', CANDS + ['t7-rep', 't7-part'], other)()
    stop_case('the rest seen with another account', {'sampling': {'t7-rest': OTHER_IN_SAMPLE}}, 'stopped_disturbed', 't7-rest', CANDS + ['t7-rep', 't7-part', 't7-rest'], other)()
    stop_case('c64 OOM', {'t7-c64': {'rc': 1, 'oom': True}}, 'stopped_oom', 't7-c64', ['t7-c64'])()
    stop_case('OOM said on stdout', {'t7-c64': {'rc': 1, 'oom_out': 'CUDA out of memory'}}, 'stopped_oom', 't7-c64', ['t7-c64'])()
    stop_case('OOM by the class name', {'t7-c128': {'rc': 1, 'oom_out': 'torch.OutOfMemoryError: x'}}, 'stopped_oom', 't7-c128', CANDS)()
    stop_case('c128 OOM: 64 qualified and is not chosen', {'t7-c128': {'rc': 1, 'oom': True}}, 'stopped_oom', 't7-c128', CANDS)()
    stop_case('OOM in the repeat', {'t7-rep': {'rc': 1, 'oom': True}}, 'stopped_oom', 't7-rep', CANDS + ['t7-rep'])()
    stop_case('OOM in the part', {'t7-part': {'rc': 1, 'oom': True}}, 'stopped_oom', 't7-part', CANDS + ['t7-rep', 't7-part'])()
    stop_case('c64 fails otherwise', {'t7-c64': {'rc': 1}}, 'stopped_step', 't7-c64', ['t7-c64'])()
    stop_case('rc 9 stops, nothing filled in', {'t7-c128': {'rc': 9}}, 'stopped_step', 't7-c128', CANDS)()
    stop_case('a loss that is not finite', {'t7-c64': {'nan': True}}, 'stopped_step', 't7-c64', ['t7-c64'])()
    stop_case('a loss of eight bytes that is not finite', {'t7-c64': {'nan': True, 'double': True}}, 'stopped_step', 't7-c64', ['t7-c64'])()
    stop_case('a loss of another width', {'t7-c64': {'wide': True}}, 'stopped_step', 't7-c64', ['t7-c64'])()
    stop_case('a step missing in an epoch', {'t7-c128': {'short_epoch': True}}, 'stopped_step', 't7-c128', CANDS)()
    stop_case('another tail batch', {'t7-c64': {'wrong_tail': True}}, 'stopped_step', 't7-c64', ['t7-c64'])()
    stop_case('another tail batch in the repeat, whose timing stops nothing', {'t7-rep': {'wrong_tail': True}}, 'stopped_step', 't7-rep', CANDS + ['t7-rep'], reason='batch sizes differ')()
    stop_case('steps out of order', {'t7-c64': {'swapped': True}}, 'stopped_step', 't7-c64', ['t7-c64'])()
    stop_case('the rest changes its parent', {'t7-rest': {'touch_parent': True}}, 'stopped_step', 't7-rest', CANDS + ['t7-rep', 't7-part', 't7-rest'])()
    stop_case('no allocator peaks', {'t7-c64': {'no_peak': True}}, 'stopped_step', 't7-c64', ['t7-c64'])()
    stop_case('an allocator limit where there should be none', {'t7-c64': {'limit': True}}, 'stopped_step', 't7-c64', ['t7-c64'])()
    stop_case('the five entries not all matched', {'t7-c64': {'fewer_matched': True}}, 'stopped_step', 't7-c64', ['t7-c64'])()
    stop_case('the compare differs', {'compare_differs': True}, 'stopped_step', 'cmp-rep', CANDS + ['t7-rep'])()
    stop_case('the compare lists a difference and returns 0', {'compare_differs': True, 'compare_rc_zero': True}, 'stopped_step', 'cmp-rep', CANDS + ['t7-rep'])()

    def fail_after(n):
        def setup(fx):
            fx.status_fail_after = n
        return setup
    stop_case('the daemon gone before the first run', {}, 'stopped_ledger', 't7-c64', [], fail_after(1))()
    stop_case('the daemon gone before the second', {}, 'stopped_ledger', 't7-c128', ['t7-c64'], fail_after(2))()
    stop_case('the daemon gone before the repeat', {}, 'stopped_ledger', 't7-rep', CANDS, fail_after(3))()
    # missing measurements: unknown is never under the line
    stop_case('no valid sample: not listed', {'sampling': {'t7-c64': {'apps': []}}}, 'stopped_memory_unknown', 't7-c64', ['t7-c64'])()
    stop_case('every sample query fails', {'sampling': {'t7-c64': {'rc': 1}}}, 'stopped_memory_unknown', 't7-c64', ['t7-c64'])()
    stop_case('used memory not a number', {'sampling': {'t7-c128': {'apps': ['GPU-aaa, {pid}, [N/A], /x/entry']}}}, 'stopped_memory_unknown', 't7-c128', CANDS)()
    stop_case('a sample row of another form', {'sampling': {'t7-c64': {'apps': ['garbage']}}}, 'stopped_memory_unknown', 't7-c64', ['t7-c64'])()
    stop_case('a sample row of another form beside a good one', {'sampling': {'t7-c64': {'apps': ['GPU-aaa, {pid}, 9000, /x/entry', 'garbage']}}}, 'stopped_memory_unknown', 't7-c64', ['t7-c64'])()


@case
def t_keeps_64(fx):
    """128 disturbed with 64 qualified: 64's readings stay, and nothing is done with them."""
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'sampling': {'t7-c64': {'mem': 9000}, 't7-c128': OTHER_IN_SAMPLE}})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    check('stop: 64 keeps its reading, 128 is marked disturbed, nothing is chosen', term and term['state'] == 'stopped_disturbed' and term['selected_batch'] is None and term['candidates']['64']['qualified'] is True and term['candidates']['64']['observed_peak_mib'] == 9000 and term['candidates']['128']['qualified'] is False and term['candidates']['128']['disturbed'] is True, term)
    check('stop: unknown is not called failed: the reason says so', 'unknown, not unqualified' in term['reason'], term['reason'])


@case
def t_partial_failure_is_unknown(fx):
    """One failed sample among good ones: the reading is unknown, even if the good ones are low."""
    fx.scenario({'sampling': {'t7-c64': {'mem': 9000}}, 't7-c64': {'sleep': 0.3}})
    path = fx.base / 'bin/nvidia-smi'
    text = path.read_text().replace("        sampled = (scenario.get('sampling') or {}).get(now['run'], {})\n", "        sampled = (scenario.get('sampling') or {}).get(now['run'], {})\n        flip = PROJECT / 'flip'\n        if not flip.exists():\n            flip.write_text('x')\n            sys.exit(1)\n")
    assert text != path.read_text()
    path.write_text(text)
    rows, v, code, err = go(fx)
    term = fx.terminal()
    steps = rows_of(fx)[1]
    m = steps[0]['memory']
    check('missing: one failed sample among valid ones makes it unknown and stops the group', term and term['state'] == 'stopped_memory_unknown' and m['memory'] == 'unknown' and m['observed_peak_mib'] is None and m['failed_samples'] == 1 and m['valid_samples'] >= 1 and m['peak_of_valid_samples_mib'] == 9000, (term, m))


@case
def t_verify_memory_unknown_goes_on(fx):
    """The memory reading of the repeat chooses nothing: a failed sample there is recorded, and the compare decides."""
    fx.scenario({'sampling': {'t7-rep': {'rc': 1}}})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    rep = next(s for s in rows_of(fx)[1] if s['id'] == 't7-rep')
    check('missing: unknown memory in the repeat is recorded as unknown, and the group goes on', term and term['state'] == 'completed' and rep['memory']['memory'] == 'unknown' and rep['memory']['observed_peak_mib'] is None, (term, rep['memory']))


@case
def t_peak_is_the_highest_sample(fx):
    fx.scenario({'sampling': {'t7-c64': {'mem_seq': [1000, LINE_MIB + 1, 1000]}}, 't7-c64': {'sleep': 0.5}})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    check('select: the highest sample decides, not the last', term and term['candidates']['64']['observed_peak_mib'] == LINE_MIB + 1 and term['candidates']['64']['qualified'] is False and term['selected_batch'] == 128, term)


@case
def t_another_card_in_a_sample(fx):
    fx.scenario({'sampling': {'t7-c64': {'apps': ['GPU-aaa, {pid}, 9000, /x/entry', 'GPU-bbb, 555, 6000, /x/other']}}})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    check('stop: a process on another card in a sample disturbs nothing', term and term['state'] == 'completed' and term['candidates']['64']['disturbed'] is False, term)


@case
def t_a_run_past_its_limit(fx):
    """Nothing is sent to it: it stops the group, and it goes on to its own end."""
    fx.scenario({'t7-c64': {'sleep': 1.0}})
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(run=0.2)))
    term = fx.terminal()
    check('limit: a run past its limit ends the group', term and term['state'] == 'stopped_step' and 'wait limit passed' in term['reason'] and [c['run'] for c in fx.calls()] == ['t7-c64'], term)
    time.sleep(1.2)
    check('limit: and it was left to finish', (Path(fx.paths['write_domain']) / 't7-c64' / 'RUN_LINEAGE.jsonl').exists(), None)


def card_case(label, gpu, reason, setup=None):
    @case
    def body(fx):
        fx.scenario({'gpu_seq': [{}, gpu]})
        if setup:
            setup(fx)
        rows, v, code, err = go(fx)
        term = fx.terminal()
        check('card %s: the job ends %s, no run' % (label, reason), term and term['state'] == 'stopped_card' and term['reason'] == reason and not fx.calls(), term)
    return body


def t_card_stops():
    card_case('query failed', {'cards_rc': 1}, 'query_unknown')()
    card_case('process query failed', {'apps_rc': 1}, 'query_unknown')()
    card_case('another bus', {'cards': ['0, GPU-aaa, 00000000:02:00.0, NVIDIA GeForce RTX 5090, 200, 32607, Default']}, 'card_mismatch')()
    card_case('another model', {'cards': ['0, GPU-aaa, 00000000:01:00.0, NVIDIA GeForce RTX 4090, 200, 32607, Default']}, 'card_mismatch')()
    card_case('another compute mode', {'mode': 'Exclusive_Process'}, 'compute_mode')()
    card_case('MPS by type', {'rows': [compute_row(777, 'M+C')]}, 'mps')()
    card_case('MPS by name', {'apps': ['GPU-aaa, 777, 10, nvidia-cuda-mps-server'], 'rows': [compute_row(777, 'C', 'nvidia-cuda-mps-server')]}, 'mps', lambda f: f.owner(777, OTHER, OTHER, OTHER, OTHER))()
    card_case('a process of this account', busy(), 'own_process', lambda f: f.owner(555, OWN, OWN, OWN, OWN))()
    card_case('a process whose owner is not read', busy(), 'owner_unknown')()


@case
def t_eight_byte_loss_is_read(fx):
    fx.scenario({'t7-c64': {'double': True}})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    check('stop: a finite loss of eight bytes passes', term and term['state'] == 'completed', term)


@case
def t_after_run_query_unknown(fx):
    fx.scenario({'gpu_seq': [{}, {}, {'cards_rc': 1}]})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    check('stop: a failed look after the run ends the group', term and term['state'] == 'stopped_card' and term['reason'] == 'query_unknown' and [c['run'] for c in fx.calls()] == ['t7-c64'], term)


# ---------------------------------------------------------------- T7: the timing of epoch 2
BAD_TIMING = ('no_file', 'garbled', 'not_a_row', 'short', 'dup', 'swap', 'same_index', 'index_swapped', 'samples', 'nan', 'inf', 'negative', 'text', 'true', 'no_field', 'order', 'zero')


def t_timing_stops():
    for broken in BAD_TIMING:
        stop_case('timing %s in c64' % broken, {'t7-c64': {'timing': broken}}, 'stopped_step', 't7-c64', ['t7-c64'], reason='timing of epoch 2')()
    stop_case('timing short in c128', {'t7-c128': {'timing': 'short'}}, 'stopped_step', 't7-c128', CANDS, reason='timing of epoch 2')()
    stop_case('timing no_file in c128', {'t7-c128': {'timing': 'no_file'}}, 'stopped_step', 't7-c128', CANDS, reason='timing of epoch 2')()


@case
def t_timing_no_fallback(fx):
    "128 has no whole timing and 64 qualifies: the group stops, and 64 is not chosen."
    fx.scenario({'sampling': {'t7-c64': {'mem': 9000}}, 't7-c128': {'timing': 'dup'}})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    check('timing: 128 without a whole record stops the group: not qualified, nothing chosen, no later run', term and term['state'] == 'stopped_step' and 'timing of epoch 2' in term['reason'] and term['selected_batch'] is None and term['candidates']['64']['qualified'] is True and term['candidates']['128']['qualified'] is False and [c['run'] for c in fx.calls()] == CANDS, term)


@case
def t_timing_candidates_whole(fx):
    fx.scenario({'sampling': {'t7-c64': {'mem': 9000}, 't7-c128': {'mem': 15000}}})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    steps = {s['id']: s for s in rows_of(fx)[1]}
    check('timing: whole records: both candidates qualify, with figures and no problem listed', term and term['state'] == 'completed' and all(steps[r]['qualified'] and steps[r]['measured']['samples'] == 805 and steps[r]['measured']['samples_per_s'] > 0 and 'timing_problems' not in steps[r]['measured'] for r in CANDS), [steps[r].get('measured') for r in CANDS])


@case
def t_timing_outside_the_window(fx):
    "Only epoch 2 is the window: a repeated row of the warm-up epoch is no gate."
    fx.scenario({'t7-c64': {'timing': 'first_epoch_dup'}})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    check('timing: a row of epoch 1 does not touch the window', term and term['state'] == 'completed', term)


def timing_informs(run, broken):
    @case
    def body(fx):
        fx.scenario({run: {'timing': broken}})
        rows, v, code, err = go(fx)
        term = fx.terminal()
        row = next(s for s in rows_of(fx)[1] if s['id'] == run)
        check('timing %s in %s only informs: the group goes on, and no figure comes from a broken record' % (broken, run), term and term['state'] == 'completed' and row['ok'] is True and row['measured']['timing'] == 'not usable' and row['measured']['timing_problems'] and 'wall_s' not in row['measured'], (term, row.get('measured')))
    return body


def t_timing_informs():
    for run in ('t7-rep', 't7-rest'):
        for broken in ('no_file', 'not_a_row', 'short', 'text'):
            timing_informs(run, broken)()


@case
def t_timing_part_not_applicable(fx):
    fx.scenario({'t7-part': {'timing': 'no_file'}})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    steps = {s['id']: s for s in rows_of(fx)[1]}
    m = steps['t7-part']['measured']
    check('timing: the part is marked not applicable, with no window made up, and its missing file stops nothing', term and term['state'] == 'completed' and m['second_epoch_measure'] == 'not_applicable' and m['note'] == '\u7b2c 2 epoch \u6d4b\u91cf\u4e0d\u9002\u7528' and m['window'] == 'not applicable' and 'wall_s' not in m and 'timing_problems' not in m and m['checkpoint_bytes'], (term, m))
    check('timing: whole records in the repeat and the rest still give their figures', steps['t7-rep']['measured']['samples'] == 805 and steps['t7-rest']['measured']['samples'] == 805, None)


# ---------------------------------------------------------------- T7: waiting


@case
def t_b_only_waits(fx):
    """Plenty of memory and another account on the card: T7 waits; path B does not exist here."""
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'gpu_seq': [busy(9000), busy(9000), busy(9000), {}]})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    jr, steps, gates, sel = rows_of(fx)
    check('wait: another account with room is occupied_wait, never a start', term and term['state'] == 'completed' and [g['state'] for g in gates][:3] == ['occupied_wait', 'occupied_wait', 'idle'] and gates[0]['path'] is None, [g['state'] for g in gates])
    check('wait: every run started on A', all(s['path'] == 'A' for s in steps if s['kind'] == 'run'), None)


@case
def t_idle_at_the_line(fx):
    fx.scenario({'gpu_seq': [{'used': 1024}]})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    check('wait: exactly 1,024 MiB with nobody on the card is idle', term and term['state'] == 'completed' and term['gate_counts'] == {'idle': 5}, term)


@case
def t_just_over_the_line(fx):
    fx.scenario({'gpu_seq': [{'used': 1025}]})
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(limit=0.2, interval=0.05)))
    term = fx.terminal()
    check('wait: 1,025 MiB with nobody listed waits', term and term['state'] == 'never_started' and set(term['gate_counts']) == {'unattributed_wait'}, term)


@case
def t_never_started(fx):
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'gpu_seq': [busy(9000)]})
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(limit=0.3, interval=0.05)))
    term = fx.terminal()
    check('wait: to the limit: never_started, nothing reserved, no config, no root', code == 0 and term and term['state'] == 'never_started' and term['started_runs'] == [] and not fx.calls() and not list(Path(fx.paths['write_domain']).iterdir()) and not list((Path(fx.paths['deploy_dir']) / 'configs').iterdir()), (code, term))
    check('wait: the ledger was read only at the start', fx.requests == [b'{"op": "status"}\n'], fx.requests)


@case
def t_unattributed(fx):
    fx.scenario({'gpu_seq': [{'used': 5000}]})
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(limit=0.2, interval=0.05)))
    term = fx.terminal()
    check('wait: unattributed memory waits and is counted apart', term and term['state'] == 'never_started' and set(term['gate_counts']) == {'unattributed_wait'}, term)


@case
def t_wait_between_runs(fx):
    """The wait counts toward the job limit and nothing is reserved during it."""
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'gpu_seq': [{}, {}, {}, busy(9000), busy(9000), {}]})
    rows, v, code, err = go(fx)
    term = fx.terminal()
    gates = rows_of(fx)[2]
    check('wait: back to waiting before the second candidate, then on with it', term and term['state'] == 'completed' and [(g['run'], g['state']) for g in gates][:4] == [('t7-c64', 'idle'), ('t7-c128', 'occupied_wait'), ('t7-c128', 'occupied_wait'), ('t7-c128', 'idle')], [(g['run'], g['state']) for g in gates][:5])


@case
def t_limit_partial(fx):
    fx.owner(555, OTHER, OTHER, OTHER, OTHER)
    fx.scenario({'gpu_seq': [{}, {}, {}, busy(9000)]})
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(limit=1.0, interval=0.05)))
    term = fx.terminal()
    check('limit: passed while waiting after a run: its terminal state, the run kept, nothing chosen', term and term['state'] == 'wait_limit_after_partial' and term['started_runs'] == ['t7-c64'] and term['selected_batch'] is None and (Path(fx.paths['write_domain']) / 't7-c64').exists() and not (Path(fx.paths['write_domain']) / 't7-c128').exists(), term)


@case
def t_limit_between_steps(fx):
    """Past the limit with an idle card nothing new starts; the run already going was not cut."""
    fx.scenario({'t7-c64': {'sleep': 0.4}})
    rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(limit=0.2)))
    term = fx.terminal()
    check('limit: passed during a run: that run finishes, the next does not start', term and term['state'] == 'job_limit_after_partial' and term['started_runs'] == ['t7-c64'] and term['finished_runs'] == ['t7-c64'] and term['run'] == 't7-c128' and [c['run'] for c in fx.calls()] == ['t7-c64'], term)


# ---------------------------------------------------------------- T7: budget, read at the start and before each run


def budget_case(label, setup, ok, text=None):
    @case
    def body(fx):
        setup(fx)
        rows, v, code, err = go(fx)
        row = next(r for r in rows if r.get('section') == 'precheck' and r.get('item') == 'ledger')
        if ok:
            check('budget %s: starts' % label, code == 0 and row['needed_bytes'] <= row['cap_bytes'], (code, row['needed_bytes'], v['summary']))
            fx.terminal()
        else:
            check('budget %s: does not start, says why' % label, code == 6 and text in str(v['summary']['reason']) and not Path(fx.paths['deploy_dir']).exists() and not fx.calls(), v['summary'])
    return body


def t_budget():
    def committed(n):
        def setup(f):
            f.status['stages'][R.STAGE]['committed_bytes'] = n
        return setup

    def reserved(n):
        def setup(f):
            f.status['stages'][R.STAGE]['reserved_bytes'] = n
        return setup

    def held(stage, n):
        def setup(f):
            f.status['reservations'].append({'task_id': 'h', 'state': 'HELD', 'stage': stage, 'reserved_bytes': n})
        return setup
    five = 5 * R.GIB
    budget_case('what the ledger reads now, exactly at the cap', committed(R.STAGE_CAP - five), True)()
    budget_case('one byte over the cap', committed(R.STAGE_CAP - five + 1), False, 'over the cap')()
    budget_case('reserved counts', reserved(R.STAGE_CAP - five + 1), False, 'over the cap')()
    budget_case('a HELD of this stage counts', held(R.STAGE, R.STAGE_CAP - 833351680 - five + 1), False, 'over the cap')()
    budget_case('a HELD of another stage counts too, 973eb53b... being one', held('autobot_h5', R.STAGE_CAP - 833351680 - five + 1), False, 'over the cap')()
    budget_case('and a HELD that still fits is no refusal', held('autobot_h5', R.STAGE_CAP - 833351680 - five), True)()

    @case
    def recorded(fx):
        fx.status['reservations'].append({'task_id': 'task-d', 'token': '973eb53b', 'state': 'HELD', 'stage': 'autobot_h5', 'reserved_bytes': R.GIB})
        rows, v, code, err = go(fx)
        row = next(r for r in rows if r.get('section') == 'precheck' and r.get('item') == 'ledger')
        check('budget: the numbers are the ledger reading, and the HELD is listed', row['stage']['committed_bytes'] == 833351680 and row['reservations'] == five and row['needed_bytes'] == 833351680 + five + R.GIB and row['held_bytes'] == R.GIB and '973eb53b' in [h.get('token') for h in row['held']], row)
        fx.terminal()
    recorded()

    @case
    def at_run(fx):
        """The same sum again before a run: here the stage fills between the start and the first run."""
        fx.owner(555, OTHER, OTHER, OTHER, OTHER)
        fx.scenario({'gpu_seq': [{}, busy(9000), {}]})

        def fill():
            while len(fx.requests) < 1:
                time.sleep(0.005)
            fx.status['stages'][R.STAGE]['committed_bytes'] = R.STAGE_CAP
        thread = threading.Thread(target=fill, daemon=True)
        thread.start()
        rows, v, code, err = go(fx, fx.payload(wait=fx.wait_params(interval=0.2)))
        term = fx.terminal()
        check('budget: over the cap at a run: stopped by the ledger reading, not reserved', term and term['state'] == 'stopped_ledger' and 'over the cap' in term['reason'] and not fx.calls(), term)
    at_run()


@case
def t_ledger_identity_at_run(fx):
    fx.status['reservations'].append({'task_id': R.STAGE + ':t7-c128', 'state': 'COMMITTED'})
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
    cp = subprocess.run([payload['interpreter'], '-B', '-I', '-S', str(Path(fx.paths['deploy_dir']) / 'job_t7.py'), str(jp), '0' * 64, str(jf), job_sha], capture_output=True, env=env, timeout=30)
    check('job: another payload SHA: it does nothing', cp.returncode != 0 and b'differs from the SHA' in cp.stderr, cp.stderr[-200:])
    cp = subprocess.run([payload['interpreter'], '-B', '-I', '-S', str(Path(fx.paths['deploy_dir']) / 'job_t7.py'), str(jp), good, str(jf), '0' * 64], capture_output=True, env=env, timeout=30)
    check('job: another job file SHA: it does nothing', cp.returncode != 0 and b'differs from the SHA' in cp.stderr, cp.stderr[-200:])


# ---------------------------------------------------------------- T7r2: a job of the earlier version


def proc_ticks(pid):
    return int(Path('/proc/%d/stat' % pid).read_bytes().decode('ascii', 'replace').rsplit(')', 1)[1].split()[19])


def a_sleeper(setup='pass', last='time.sleep(300)'):
    """A real process with the default SIGTERM, as a plain start gives it: the private namespace of these tests ignores it, and that would be inherited.  Returns once it is ready."""
    code = 'import signal, time; signal.signal(15, signal.SIG_DFL); %s; print("ready", flush=True); %s' % (setup, last)
    proc = subprocess.Popen(['/usr/bin/python3', '-c', code], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, start_new_session=True)  # stderr: a sleeper left by a fail-fast exit must not hold the mutation check's pipe open
    proc.stdout.readline()
    return proc


def quit_process(proc):
    if proc.poll() is None:
        proc.kill()
    proc.wait()
    proc.stdout.close()


@case
def t_earlier_job_running(fx):
    proc = a_sleeper()
    try:
        ticks = proc_ticks(proc.pid)
        rows, v, code, err = go(fx, fx.payload(earlier_jobs=[{'pid': proc.pid, 'start_ticks': ticks, 'lstart': 'x'}]))
        check('earlier job: still running: no start, no deploy', code == 6 and 'is still running' in v['summary']['reason'] and not Path(fx.paths['deploy_dir']).exists() and not Path(fx.paths['write_domain']).exists() and not fx.calls(), (code, v['summary'], err[-300:]))
        check('earlier job: it was only read', proc.poll() is None, None)
    finally:
        quit_process(proc)


@case
def t_earlier_job_reused_pid(fx):
    proc = a_sleeper()
    try:
        rows, v, code, err = go(fx, fx.payload(earlier_jobs=[{'pid': proc.pid, 'start_ticks': proc_ticks(proc.pid) + 1, 'lstart': 'x'}]))
        row = next(r for r in rows if r.get('section') == 'precheck' and r.get('item') == 'earlier_jobs')
        check('earlier job: the PID held by another process does not stop the start', code == 0 and v['started'] is True and row['problems'] == [], (code, v['summary'], err[-300:]))
        check('earlier job: the other process is left alone', proc.poll() is None, None)
    finally:
        quit_process(proc)
    fx.terminal()


@case
def t_earlier_job_ended(fx):
    proc = a_sleeper(last='pass')
    ticks = None
    while ticks is None or Path('/proc/%d/stat' % proc.pid).read_bytes().rsplit(b')', 1)[1].split()[0] != b'Z':
        ticks = proc_ticks(proc.pid)
        time.sleep(0.02)
    try:
        rows, v, code, err = go(fx, fx.payload(earlier_jobs=[{'pid': proc.pid, 'start_ticks': ticks, 'lstart': 'x'}]))
        row = next(r for r in rows if r.get('section') == 'precheck' and r.get('item') == 'earlier_jobs')
        check('earlier job: ended and not yet reaped: the start goes on', code == 0 and v['started'] is True and row['jobs'][0]['state'] == 'Z', (code, v['summary'], row))
    finally:
        quit_process(proc)
    fx.terminal()


@case
def t_earlier_job_absent(fx):
    rows, v, code, err = go(fx)
    row = next(r for r in rows if r.get('section') == 'precheck' and r.get('item') == 'earlier_jobs')
    check('earlier job: the bound job is named, and absent it stops nothing', code == 0 and v['started'] is True and row['jobs'] == [{'pid': 186679, 'recorded_start_ticks': 700812159, 'state': 'absent'}] and row['problems'] == [], (code, row))
    fx.terminal()


# ---------------------------------------------------------------- T7r2: stopping the waiting job of the earlier version


GATE_ROW = {'section': 'gpu_gate', 'run': 't7-c64', 'state': 'occupied_wait'}


def stop_setup(fx, proc, age_s=60, extra_rows=(), pid=None, interval=1800, state='occupied_wait'):
    ddir = Path(fx.paths['deploy_dir'])
    for sub in ('job', 'configs', 'logs'):
        (ddir / sub).mkdir(parents=True)
    Path(fx.paths['write_domain']).mkdir()
    rows = [{'section': 'job_start', 't_ns': time.time_ns() - int(3600e9), 'pid': pid or proc.pid, 'interval_s': interval}, dict(GATE_ROW, state=state, t_ns=time.time_ns() - int(age_s * 1e9))] + list(extra_rows)
    (ddir / 'job/rows.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows))
    (ddir / 'job/stderr.txt').write_text('')


def stop_payload(fx, proc, ticks=None, lstart=None, **over):
    listed = subprocess.run(['ps', '-o', 'lstart=', '-p', str(proc.pid)], capture_output=True, env=dict(fx.env(), LC_ALL='C')).stdout.decode()
    job = {'pid': proc.pid, 'start_ticks': proc_ticks(proc.pid) if ticks is None else ticks, 'lstart': lstart or ' '.join(listed.split()), 'deploy_dir': fx.paths['deploy_dir'], 'write_domain': fx.paths['write_domain'], 'interval_s': 1800}
    kw = dict(account=fx.account, hostname=fx.host, python=fx.paths['interpreter'], socket_path=fx.paths['socket'], wait_gone_s=3, poll_s=0.02)
    kw.update(over)
    return X.make_payload(job, 'f' * 64, **kw)


def go_stop(fx, payload):
    data = C.stdin_bytes(payload, X.GATE.remote_script.read_bytes())
    cp = subprocess.run(['/bin/sh', '-c', payload['python'] + ' -B -I -S -'], input=data, capture_output=True, timeout=60, env=fx.env())
    rows, bad = C.jsonl_rows(cp.stdout)
    done = next((r for r in rows if r.get('section') == 'done'), None)
    result = {'exit_code': cp.returncode, 'done': done, 'remote_completion_unknown': cp.returncode != 0 or not rows or rows[-1].get('section') != 'done'}
    adir = Path(tempfile.mkdtemp(dir='/tmp'))
    verdict, code = X.judge(rows, payload, result, adir, adir)
    return rows, verdict, code, cp.stderr.decode('utf-8', 'replace')


@case
def t_stop_old(fx):
    proc = a_sleeper()
    try:
        stop_setup(fx, proc)
        before = tree_hash(fx.paths['deploy_dir'])
        before.update(tree_hash(fx.paths['write_domain']))
        rows, v, code, err = go_stop(fx, stop_payload(fx, proc))
        rc = proc.wait(timeout=10)
        after = tree_hash(fx.paths['deploy_dir'])
        after.update(tree_hash(fx.paths['write_domain']))
        check('stop old: a job asleep with no run: one SIGTERM, seen gone, exit 0', code == 0 and v['signal_sent'] is True and v['gone'] is True and rc == -15, (code, v['summary'], rc, err[-300:]))
        check('stop old: exactly one signal row, and no terminal file', len([r for r in rows if r.get('section') == 'signal']) == 1 and v['after']['terminal_present'] is False, v['after'])
        check('stop old: nothing on the server changed', before == after, [k for k in set(before) | set(after) if before.get(k) != after.get(k)][:4])
        check('stop old: the ledger was asked its status, nothing else', fx.requests == [b'{"op": "status"}\n'], fx.requests)
    finally:
        quit_process(proc)


def stop_refused(label, want, setup=None, payload_over=None, process='pass', **rows_over):
    @case
    def body(fx):
        proc = a_sleeper(process)
        try:
            stop_setup(fx, proc, **rows_over)
            if setup:
                setup(fx, proc)
            rows, v, code, err = go_stop(fx, stop_payload(fx, proc, **(payload_over(proc) if payload_over else {})))
            check('stop old refused, %s: exit 6, no signal, the process lives' % label, code == 6 and v['signal_sent'] is False and proc.poll() is None and not [r for r in rows if r.get('section') == 'signal'], (code, v['summary'], err[-300:]))
            check('stop old refused, %s: the reason says so' % label, want in str(v['summary']['reason']), v['summary'])
        finally:
            quit_process(proc)
    return body


def t_stop_old_refusals():
    def touch(rel):
        def setup(fx, proc):
            (Path(fx.paths['deploy_dir']) / rel).write_text('{}')
        return setup

    def run_root(fx, proc):
        (Path(fx.paths['write_domain']) / 't7-c64').mkdir()

    def linked(fx, proc):
        p = Path(fx.paths['deploy_dir']) / 'job/rows.jsonl'
        q = p.with_name('elsewhere')
        p.rename(q)
        p.symlink_to(q)

    def no_look(fx, proc):
        p = Path(fx.paths['deploy_dir']) / 'job/rows.jsonl'
        p.write_text(p.read_text().splitlines()[0] + '\n')

    def status_of(**over):
        def setup(fx, proc):
            fx.status = dict(fx.status, **over)
        return setup

    def down(fx, proc):
        fx.status_fail_after = 0
    stop_refused('a terminal file', 'job/terminal.json', touch('job/terminal.json'))()
    stop_refused('a config of the first run', 'configs/t7-c64.json', touch('configs/t7-c64.json'))()
    stop_refused('a config of the last run', 'configs/t7-rest.json', touch('configs/t7-rest.json'))()
    stop_refused('a log of the first run', 'logs/t7-c64.stdout', touch('logs/t7-c64.stdout'))()
    stop_refused('a stderr log of a compare', 'logs/cmp-rest.stderr', touch('logs/cmp-rest.stderr'))()
    stop_refused('a run root', 't7-c64', run_root)()
    stop_refused('a run already begun', 'gone beyond waiting', extra_rows=[{'section': 'step_start', 'id': 't7-c64', 't_ns': 1}])()
    stop_refused('a ledger read of a run', 'gone beyond waiting', extra_rows=[{'section': 'ledger_read', 'run': 't7-c64', 't_ns': 1}])()
    stop_refused('a look that found the card idle', 'not waiting', state='idle')()
    stop_refused('a look that would end the job', 'not waiting', state='own_process')()
    stop_refused('no look yet', 'no look at the card', no_look)()
    stop_refused('too close to the next look', 'too close', age_s=1800 - 119)()
    stop_refused('past the next look', 'too close', age_s=1900)()
    stop_refused('a look from the future', 'too close', age_s=-60)()
    stop_refused('rows of another job', 'the first row', pid=1)()
    stop_refused('rows at another interval', 'the first row', interval=300)()
    stop_refused('a link among the rows', 'unauthorized symlink', linked)()
    stop_refused('a child process', 'child processes', process='import subprocess; subprocess.Popen(["/usr/bin/python3", "-c", "import time; time.sleep(300)"], stdout=subprocess.DEVNULL)')()
    stop_refused('SIGTERM ignored', "SIGTERM would not end it: ['SigIgn']", process='signal.signal(15, signal.SIG_IGN)')()
    stop_refused('SIGTERM blocked', "SIGTERM would not end it: ['SigBlk']", process='signal.pthread_sigmask(signal.SIG_BLOCK, [15])')()
    stop_refused('SIGTERM caught', "SIGTERM would not end it: ['SigCgt']", process='signal.signal(15, lambda *a: None)')()
    stop_refused('another start time', 'start time', payload_over=lambda proc: {'lstart': 'Thu Jan  1 00:00:00 1970'})()
    stop_refused('another account', 'account or host', payload_over=lambda proc: {'account': 'nobody-else'})()
    stop_refused('another host', 'account or host', payload_over=lambda proc: {'hostname': 'another-host'})()
    stop_refused('another PID start: a reused PID', 'not running', payload_over=lambda proc: {'ticks': proc_ticks(proc.pid) + 1})()
    stop_refused('the daemon does not answer', 'status refused', down)()
    stop_refused('a reservation under a run', 'has a reservation', status_of(reservations=[{'task_id': R.STAGE + ':t7-rest', 'state': 'HELD'}]))()
    stop_refused('an ACTIVE reservation', 'ACTIVE', status_of(reservations=[{'task_id': 'other', 'state': 'ACTIVE'}]))()


@case
def t_stop_old_at_the_guard(fx):
    proc = a_sleeper()
    try:
        stop_setup(fx, proc, age_s=1800 - 125)
        rows, v, code, err = go_stop(fx, stop_payload(fx, proc))
        check('stop old: just outside the guard it goes', code == 0 and v['gone'] is True, (code, v['summary']))
    finally:
        quit_process(proc)


@case
def t_stop_old_gone_already(fx):
    proc = a_sleeper()
    payload = stop_payload(fx, proc)
    quit_process(proc)
    stop_setup(fx, proc)
    rows, v, code, err = go_stop(fx, payload)
    check('stop old: the job already gone: exit 6, nothing sent, said so', code == 6 and v['signal_sent'] is False and 'not running' in v['summary']['reason'], (code, v['summary']))


@case
def t_stop_old_ended_not_reaped(fx):
    proc = a_sleeper(last='pass')
    while Path('/proc/%d/stat' % proc.pid).read_bytes().rsplit(b')', 1)[1].split()[0] != b'Z':
        time.sleep(0.02)
    try:
        stop_setup(fx, proc)
        payload = stop_payload(fx, proc, lstart='not asked')
        rows, v, code, err = go_stop(fx, payload)
        check('stop old: ended, not yet reaped: exit 6, nothing sent', code == 6 and v['signal_sent'] is False and 'not running' in v['summary']['reason'], (code, v['summary']))
    finally:
        quit_process(proc)


@case
def t_stop_old_no_second_signal(fx):
    proc = a_sleeper()
    try:
        stop_setup(fx, proc)
        payload = stop_payload(fx, proc, wait_gone_s=0.5)
        proc.send_signal(19)  # stopped: SIGTERM stays pending, the one way a default SIGTERM does not end it at once
        rows, v, code, err = go_stop(fx, payload)
        check('stop old: a process that stays: exit 7, one signal, nothing more, it lives', code == 7 and v['signal_sent'] is True and v['gone'] is False and proc.poll() is None and len([r for r in rows if r.get('section') == 'signal']) == 1, (code, v['summary'], proc.poll()))
    finally:
        quit_process(proc)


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


GROUPS = {'timing': [t_timing_stops, t_timing_no_fallback, t_timing_candidates_whole, t_timing_outside_the_window, t_timing_informs, t_timing_part_not_applicable], 'full': [t_full_128, t_detached], 'select': [t_select, t_peak_is_the_highest_sample], 'stop': [t_stops, t_card_stops, t_keeps_64, t_partial_failure_is_unknown, t_verify_memory_unknown_goes_on, t_another_card_in_a_sample, t_eight_byte_loss_is_read, t_after_run_query_unknown], 'wait': [t_b_only_waits, t_idle_at_the_line, t_just_over_the_line, t_a_run_past_its_limit, t_never_started, t_unattributed, t_wait_between_runs, t_limit_partial, t_limit_between_steps], 'budget': [t_budget],
          'earlier': [t_earlier_job_running, t_earlier_job_reused_pid, t_earlier_job_ended, t_earlier_job_absent], 'stopold': [t_stop_old, t_stop_old_refusals, t_stop_old_at_the_guard, t_stop_old_gone_already, t_stop_old_ended_not_reaped, t_stop_old_no_second_signal], 'start': [t_start, t_logind_passes, t_drop_in_override_is_refused_when_the_earlier_yes_stays, t_ledger_identity_at_run, t_second_start, t_low_memory_does_not_stop_the_start, t_job_refuses_changed_files], 'status': [t_status_terminal, t_status_running, t_status_reused_pid, t_status_defunct, t_status_gone, t_status_nothing, t_status_caps, t_status_group_cap_cuts_a_file, t_status_link]}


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
