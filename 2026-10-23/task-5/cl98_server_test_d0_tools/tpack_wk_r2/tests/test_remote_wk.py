"""CL v0.98 WK part B fixture tests, on Linux inside the private tmpfs: the real start script, the real job script and the real status script, with a stand-in entry (which starts stand-in workers), stand-in CPU steps, a stand-in nvidia-smi and busctl, a stand-in /proc for other accounts, a stand-in meminfo and a stand-in ledger socket.
The process tree, PSS and RSS are read from the real /proc of this namespace.  It says nothing about the entry on real Lightning, a GPU, real DataLoader workers or the 0007 root.  test_wk_cpu.py runs the real CPU consumer; test_run_wk.py the real config rule against rev9.  No network, no server path.
Run: ../tpack_t7r1/tests/wsl_private_tmpfs.sh python3 -B -I tests/test_remote_wk.py <out-json> [group ...]"""
import hashlib
import json
import os
import pickle
import random
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(os.environ.get('CL98_WK_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
TOOLS = REAL.parent
T5 = TOOLS.parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(TOOLS))
sys.path.insert(2, str(TOOLS / 'tpack_t7r1' / 'tests'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_wk as R  # noqa: E402
import run_wk_status as S  # noqa: E402
from test_remote_t7 import FAKE_SMI as T7_SMI, FAKE_BUSCTL, compute_row  # noqa: E402

C.T5 = T5
CHECKS = []
START_SCRIPT = (HERE / 'remote_wk_start.py').read_bytes()
JOB_SCRIPT = (HERE / 'job_wk.py').read_bytes()
STATUS_SCRIPT = (T5 / S.REMOTE_REL).read_bytes()
TEMPLATE = json.loads((T5 / R.TEMPLATE_REL).read_bytes().decode('utf-8'))
T1_CONFIG = json.loads((T5 / R.T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
ENTRIES = json.loads((T5 / R.ENTRIES_REL).read_bytes().decode('utf-8'))
OWN, OTHER = os.getuid(), os.getuid() + 1
H_COUNT, T7N = 1200, 300  # a root of 1,200 keys; the 805 list stands as 0-299: 3 steps of 128, 128, 44
WINDOW_SHAPE = {'samples': 1024, 'steps': 8, 'warmup': 2}  # 8 steps of 128, the first 2 warm up
WINDOW = random.Random(7).sample(range(H_COUNT), 1024)
MANIFEST = 'e' * 64
FAKE_SMI = T7_SMI.replace("print(line.format(pid=now['pid']))", "print(line.format(pid=now['pid'], child0=(now.get('children') or [0])[0]))")
assert FAKE_SMI != T7_SMI
LAUNCHER = r'''
import hashlib, json, os, struct, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent.parent
def arg(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None
doc = json.loads(Path(arg('--config')).read_text())
f = {k: v['value'] for k, v in doc['fields'].items()}
run = f['run_identity']
workers = f['load_num_workers']
scenario = json.loads((PROJECT / 'scenario.json').read_text())
action = dict(scenario.get('entry') or {}, **((scenario.get('runs') or {}).get(run) or {}))
with open(PROJECT / 'calls.jsonl', 'a') as fh:
    fh.write(json.dumps({'run': run, 'workers': workers, 'argv': sys.argv[1:], 'stdin': os.readlink('/proc/self/fd/0'), 'own_session': os.getsid(0) == os.getpid(), 'config': f}) + '\n')
ballast = bytearray(int(action.get('ballast_mb', 0) * (1 << 20)))
for i in range(0, len(ballast), 4096):
    ballast[i] = 1
children = [subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(%r)' % action.get('child_s', 0.5)]) for _ in range(workers)]
(PROJECT / 'current_run').write_text(json.dumps({'run': run, 'pid': os.getpid(), 'children': [c.pid for c in children]}))
indices = json.loads(Path(f['segment']['sample_indices_file']['path']).read_text())
batch = f['train_batch_size']
per_epoch = -(-len(indices) // batch)
first = 2 if arg('--resume-checkpoint') else 1
last = f['segment']['max_epochs']
step_s = (action.get('step_s') or {}).get(str(workers), action.get('default_step_s', 0.004))
t0 = time.perf_counter()
time.sleep(action.get('sleep', 0.25))
for c in children:
    c.wait()
(PROJECT / 'current_run').unlink()
if action.get('rc'):
    print(json.dumps({'status': 'failed', 'exit_code': action['rc']}))
    sys.exit(action['rc'])
out = Path(f['output_dir'])
out.mkdir()
rid = 'r' + run
rd = out / 'runs' / rid
rd.mkdir(parents=True)
(out / 'reservation.json').write_text('{}')
entries = f['approved_environment_exceptions']
(rd / 'run_record.json').write_text(json.dumps({'run': run, 'import_report': {'environment': {'matched': entries if not action.get('fewer_matched') else entries[1:], 'unmatched': [], 'unused_approved_entries': []}}}))
(rd / 'sample_manifest.jsonl').write_text('manifest\n' if not action.get('manifest_bytes') else action['manifest_bytes'])
steps, times, expo = [], [], []
clock = time.perf_counter()
n = 0
for e in range(first, last + 1):
    order = list(indices)
    if action.get('swap'):
        order[0], order[1] = order[1], order[0]
    for b in range(per_epoch):
        chunk = order[b * batch:(b + 1) * batch]
        value = float('nan') if action.get('nan') else 1000.0 + b
        steps.append({'epoch': e, 'batch_idx': b, 'global_step': n + 1, 'indices_count': len(chunk), 'loss_hex': struct.pack('<f', value).hex(), 'lr_hex': ['0x1p-10'], 'scheduler_states': [{'last_epoch': e - 1}]})
        expo.append({'epoch': e, 'batch_idx': b, 'global_step': n, 'rank': 0, 'indices': chunk})
        times.append({'epoch': e, 'batch_idx': b, 'samples': len(chunk), 'before_batch_s': step_s / 2, 'batch_s': step_s / 2, 'end_s': clock + (n + 1) * step_s})
        n += 1
if action.get('timing') == 'short':
    times.pop()
elif action.get('timing') == 'nan':
    times[3]['batch_s'] = float('nan')
while time.perf_counter() < clock + n * step_s + 0.002:
    time.sleep(0.001)
(rd / 'step_log_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in steps))
(rd / 'exposure_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in expo))
(rd / 'timing_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in times))
sampler = {'kind': 'sampler_record', 'sampler_class': 'torch.utils.data.sampler.SequentialSampler', 'batch_size': batch, 'loader_drop_last': False, 'num_workers': workers if not action.get('wrong_workers') else workers + 1, 'persistent_workers': False}
manifest_sha = scenario['manifest'] if not action.get('other_manifest') else 'f' * 64
events = [{'kind': 'seeded', 'seed': f['seed']}, {'kind': 'dataset_built', 'samples': f['train_roots'][0]['h_count'], 'manifest_sha256': manifest_sha}, sampler]
if not action.get('no_peak'):
    events.append({'kind': 'gpu_memory_peak', 'device': 0, 'max_memory_allocated': 100, 'max_memory_reserved': 200})
events.append({'kind': 'run_end', 'completed_epochs': last, 'saved_epochs': list(range(first, last + 1))})
(rd / 'run_events.jsonl').write_text(''.join(json.dumps(e) + '\n' for e in events))
ckdir = out / 'checkpoints'
ckdir.mkdir()
lineage = [{'kind': 'run_start', 'run_id': rid, 'root_id': run, 'resume_origin': arg('--resume-sha256')}]
for e in range(first, last + 1):
    ck = ckdir / ('epoch=%03d.ckpt' % e)
    ck.write_bytes(b'ckpt%d' % e)
    lineage.append({'kind': 'checkpoint_complete', 'epoch': e, 'global_step': e * per_epoch, 'checkpoint_path': str(ck), 'checkpoint_sha256': hashlib.sha256(b'ckpt%d' % e).hexdigest(), 'run_id': rid, 'root_id': run})
(out / 'RUN_LINEAGE.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in lineage))
(rd / 'budget_log.jsonl').write_text(json.dumps({'event': 'post_complete', 'passed': True, 'used_allocated_bytes': 2000}) + '\n')
print(json.dumps({'status': 'finished', 'run_id': rid, 'root_id': run, 'run_dir': str(rd), 'lineage': str(out / 'RUN_LINEAGE.jsonl'), 'settlement': {'artifact_id': 'a', 'committed_bytes': 2200}}))
'''
CPU = r'''
import json, sys
from pathlib import Path
PROJECT = Path(__file__).resolve().parent.parent.parent
scenario = json.loads((PROJECT / 'scenario.json').read_text())
action = scenario.get('cpu') or {}
mode = sys.argv[1]
with open(PROJECT / 'cpu_calls.jsonl', 'a') as fh:
    fh.write(json.dumps({'argv': sys.argv[1:], 'env_cuda': __import__('os').environ.get('CUDA_VISIBLE_DEVICES')}) + '\n')
if mode == 'digest':
    config = json.loads(Path(sys.argv[sys.argv.index('--config') + 1]).read_text())
    f = {k: v['value'] for k, v in config['fields'].items()}
    w = f['load_num_workers']
    indices = json.loads(Path(f['segment']['sample_indices_file']['path']).read_text())
    batches = []
    for b in range(-(-len(indices) // 128)):
        chunk = indices[b * 128:(b + 1) * 128]
        leaves = [['$', 'dict', None, [2], 'k'], ['$.input_dict.obj_trajs', 'tensor', 'torch.float32', [len(chunk), 15], 'x%d' % b]]
        if action.get('differ') == w and b == 1:
            leaves[1][4] = 'other'
        batches.append({'batch_idx': b, 'indices': chunk, 'leaves': leaves, 'digest': 'd%d' % b})
    problems = ['bad'] if action.get('problem') == w else []
    print(json.dumps({'mode': 'digest', 'problems': problems, 'facts': {'workers': w if action.get('wrong_workers') != w else w + 1, 'manifest_sha256': scenario['manifest'], 'batches': batches, 'worker_init_fn': 'partial'}}))
    sys.exit(1 if problems else 0)
diffs = [{'path': 'exposure', 'what': 'consumed samples differ'}] if action.get('order_differs') else []
print(json.dumps({'mode': 'order', 'problems': ['x'] if diffs else [], 'facts': {'differences': diffs}}))
sys.exit(1 if diffs else 0)
'''
COMPARE = r'''
import json, sys
from pathlib import Path
PROJECT = Path(__file__).resolve().parent.parent.parent
scenario = json.loads((PROJECT / 'scenario.json').read_text())
spec = json.loads(sys.argv[sys.argv.index('--spec') + 1])
with open(PROJECT / 'compares.jsonl', 'a') as fh:
    fh.write(json.dumps(spec) + '\n')
diffs = [{'path': 'x', 'what': 'differs'}] if (scenario.get('compare') or {}).get(spec['mode']) else []
print(json.dumps({'differences': diffs, 'conclusion': 'c'}))
sys.exit(1 if diffs and not (scenario.get('compare') or {}).get('rc0') else 0)
'''


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1500]})
    if not ok and os.environ.get('CL98_WK_FAIL_FAST'):  # the mutation check needs one failure, not all of them
        Path(sys.argv[1]).write_text(json.dumps({'groups': [], 'total': len(CHECKS), 'failed': 1, 'failures': [CHECKS[-1]], 'checks': []}), encoding='utf-8')
        os._exit(1)


class Thing:
    pass


class Fx:
    def __init__(self, base, keys=H_COUNT):
        self.base = Path(base)
        P = str(self.base / 'proj')
        venv = self.base / 'proj/env/venv'
        (venv / 'bin').mkdir(parents=True)
        (venv / 'pyvenv.cfg').write_text('home = /usr/bin\ninclude-system-site-packages = false\n')
        (venv / 'bin' / 'python').symlink_to('/usr/bin/python3')
        for d in ('code', 'runtime', 'data/h5/root7', 'ur/unitraj/configs/method'):
            (self.base / 'proj' / d).mkdir(parents=True)
        self.paths = {'project_root': P, 'interpreter': str(venv / 'bin/python'), 'unitraj_root': P + '/ur', 'deploy_dir': P + '/code/wk', 'write_domain': P + '/runtime/wk', 'socket': P + '/runtime/s.sock', 'cache_path': P + '/data'}
        table = {'train-s02-batch-0007_sample-0-%d-0' % i: {'kalman_difficulty': Thing(), 'h5_path': 'x'} for i in range(keys)}
        data = pickle.dumps(table)
        (self.base / 'proj/data/h5/root7/file_list.pkl').write_bytes(data)
        self.root = dict(R.ROOT, h5_dir=P + '/data/h5/root7', h_count=H_COUNT, file_list_sha256=hashlib.sha256(data).hexdigest(), basis={'path': P + '/data/h5/root7/gate_report.json', 'sha256': 'b' * 64})
        self.src = self.base / 'src'
        self.src.mkdir()
        (self.src / 'entry_launcher.py').write_text(LAUNCHER)
        (self.src / 'train_entry.py').write_text('# stand-in\n')
        (self.src / 'tpack_compare.py').write_text(COMPARE)
        self.account, self.host = __import__('pwd').getpwuid(os.getuid()).pw_name, socket.gethostname()
        bindir = self.base / 'bin'
        bindir.mkdir()
        for name, text in (('nvidia-smi', FAKE_SMI), ('busctl', FAKE_BUSCTL)):
            (bindir / name).write_text(text)
            (bindir / name).chmod(0o755)
        for tool in ('date', 'ps'):
            (bindir / tool).symlink_to(shutil.which(tool))
        self.proc = self.base / 'fakeproc'
        self.proc.mkdir()
        self.meminfo = self.base / 'meminfo'
        self.set_meminfo(64 << 20, 60 << 20)
        etc = self.base / 'etc'
        (etc / 'dropin').mkdir(parents=True)
        (etc / 'logind.conf').write_text('[Login]\n#KillUserProcesses=no\n')
        (etc / 'linger').mkdir()
        self.logind = {'main': str(etc / 'logind.conf'), 'dropin_dirs': [str(etc / 'dropin')], 'linger_dir': str(etc / 'linger')}
        self.scenario({})
        self.status = {'stages': {R.STAGE: {'cap_bytes': R.STAGE_CAP, 'fixed_overhead_bytes': 0, 'committed_bytes': 1218224128, 'reserved_bytes': 0}}, 'current_free_bytes': 10 ** 13, 'inflight_unwritten_bytes': 0,
                       'reservations': [{'task_id': R.ROOT['acceptance_task_id'], 'state': 'COMMITTED'}, {'task_id': 'old', 'token': 'old', 'state': 'HELD', 'reserved_bytes': 1 << 30}]}
        self.server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.server.bind(self.paths['socket'])
        self.server.listen(8)
        self.requests = []
        self.server_thread = threading.Thread(target=self.serve, daemon=True)
        self.server_thread.start()

    def serve(self):
        while True:
            try:
                conn, _ = self.server.accept()
            except OSError:
                return
            line = conn.makefile('rb').readline()
            self.requests.append(line)
            conn.sendall((json.dumps({'ok': True, 'result': self.status}) + '\n').encode())
            conn.close()

    def set_meminfo(self, total_kib, available_kib):
        self.meminfo.write_text('MemTotal:       %d kB\nMemFree:        1 kB\nMemAvailable:   %d kB\n' % (total_kib, available_kib))

    def scenario(self, value):
        (self.base / 'proj/scenario.json').write_text(json.dumps(dict({'manifest': MANIFEST}, **value)))

    def owner(self, pid, *uids):
        (self.proc / str(pid)).mkdir()
        (self.proc / str(pid) / 'status').write_text('Name:\tp\nPid:\t%d\n' % pid + ('Uid:\t%d\t%d\t%d\t%d\n' % uids if uids else ''))

    def payload(self, wait=None, **over):
        wait = dict({'run_phase': 120, 'cpu': 30, 'compare': 30, 'poll': 0.01, 'interval': 0.03, 'limit': 180, 'sample': 0.03}, **(wait or {}))
        window = (json.dumps(WINDOW, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')
        kw = dict(account=self.account, hostname=self.host, root=self.root, wait=wait, gpu_target=dict(R.GPU_TARGET, proc_root=str(self.proc)), logind=self.logind, settle_s=0.02, t7_samples=T7N, window_shape=WINDOW_SHAPE, floor=1000, manifest_sha=MANIFEST, meminfo_path=str(self.meminfo))
        kw.update(over)
        return R.make_payload(self.paths, TEMPLATE, T1_CONFIG, ENTRIES, self.src, C.sha(START_SCRIPT), JOB_SCRIPT, CPU.encode(), window, **kw)

    def start(self, payload=None):
        env = dict(os.environ, PATH='%s:%s' % (self.base / 'bin', os.environ['PATH']))
        cp = subprocess.run([self.paths['interpreter'], '-B', '-I', '-S', '-'], input=C.stdin_bytes(payload or self.payload(), START_SCRIPT), capture_output=True, env=env, cwd=str(self.base), timeout=120)
        rows, bad = C.jsonl_rows(cp.stdout)
        return cp, rows, bad

    @property
    def job(self):
        return Path(self.paths['deploy_dir']) / 'job'

    def terminal(self, wait_s=240):
        end = time.monotonic() + wait_s
        while time.monotonic() < end:
            if (self.job / 'terminal.json').exists():
                return json.loads((self.job / 'terminal.json').read_text())
            time.sleep(0.02)
        return None

    def rows(self):
        p = self.job / 'rows.jsonl'
        return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []

    def lines(self, name):
        p = self.base / 'proj' / name
        return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []

    def status_read(self):
        payload = S.make_payload(self.paths, C.sha(STATUS_SCRIPT), ledger_pid=os.getpid(), account=self.account, hostname=self.host)
        cp = subprocess.run([sys.executable, '-B', '-I', '-S', '-'], input=C.stdin_bytes(payload, STATUS_SCRIPT), capture_output=True, cwd=str(self.base), timeout=120)
        rows, bad = C.jsonl_rows(cp.stdout)
        adir = self.base / ('attempt_%d' % time.monotonic_ns())
        adir.mkdir()
        done = next((r for r in rows if r.get('section') == 'done'), None)
        return S.judge(rows, payload, {'exit_code': cp.returncode, 'remote_completion_unknown': done is None}, adir, adir)

    def close(self):
        try:
            self.server.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        self.server_thread.join(5)
        self.server.close()
        for base, dirs, names in os.walk(self.base):
            for n in dirs + names:
                try:
                    os.chmod(os.path.join(base, n), 0o755, follow_symlinks=False)
                except (OSError, NotImplementedError):
                    pass
        shutil.rmtree(self.base, ignore_errors=True)


def fx():
    return Fx(tempfile.mkdtemp(dir='/tmp'))


def done_row(rows):
    return next((r for r in rows if r.get('section') == 'done'), {})


def results(f, sid=None):
    return [r for r in f.rows() if r.get('section') == 'step_result' and (sid is None or r.get('id') == sid)]


def selection(f):
    return next((r for r in f.rows() if r.get('section') == 'selection'), None)


FAST = {'0': 0.020, '2': 0.012, '4': 0.011, '8': 0.0105}  # per step: 2 is about 0.875 of 8, under 90 %; 4 is about 0.955
CLEAR = {'0': 0.020, '2': 0.0110, '4': 0.0105, '8': 0.0102}  # 2 at about 0.927 of 8: over 90 %


def scenario_run(name, scenario, want_state, reason_part=None, selected='any', meminfo=None, payload_over=None):
    f = fx()
    f.scenario(scenario)
    if meminfo:
        f.set_meminfo(*meminfo)
    cp, rows, bad = f.start(f.payload(**(payload_over or {})))
    check('%s: started' % name, done_row(rows).get('started') is True, (done_row(rows), cp.stderr[-800:]))
    terminal = f.terminal()
    check('%s: state %s' % (name, want_state), terminal and terminal['state'] == want_state, (terminal, [r.get('why') for r in results(f) if not r.get('ok')][:3]))
    if reason_part:
        check('%s: reason names it' % name, terminal and reason_part in str(terminal.get('reason')), terminal)
    if selected != 'any':
        check('%s: selected %r' % (name, selected), terminal and terminal.get('selected_workers') == selected, (terminal or {}).get('selected_workers'))
    return f, terminal


def g_full():
    f, terminal = scenario_run('full', {'entry': {'step_s': CLEAR}}, 'completed', 'approves no training', selected=2, payload_over={'meminfo_path': '/proc/meminfo'})  # the real procfs file, which reports size 0: what stopped WK on 11-04
    calls = f.lines('calls.jsonl')
    check('full: 13 runs in the bound order', [c['run'] for c in calls] == [r[0] for r in R.RUNS], [c['run'] for c in calls])
    check('full: B1 workers 0 2 4 8 8 4 2 0', [c['workers'] for c in calls[:8]] == [0, 2, 4, 8, 8, 4, 2, 0], [c['workers'] for c in calls[:8]])
    check('full: the chosen tier runs B2b-sel, rep, part and rest', [c['workers'] for c in calls[8:]] == [0, 2, 2, 2, 2], [c['workers'] for c in calls[8:]])
    check('full: stdin /dev/null, own session', all(c['stdin'] == '/dev/null' and c['own_session'] for c in calls), calls[0])
    configs = [c['config'] for c in calls]
    fixed = ('precision', 'float32_matmul_precision', 'learning_rate', 'lr_scale_with_batch', 'accumulate_grad_batches', 'seed', 'logger', 'profiler', 'train_shuffle', 'drop_last', 'exp_name', 'train_batch_size', 'gpu_allocator_limit_mib', 'devices', 'required_process_env', 'budget_reservation_bytes')
    check('full: only workers, list, epochs, identity, parents differ', all(tuple(c[k] for k in fixed) == ('32-true', 'medium', 0.00075, False, 1, 20261006, 'none', 'none', False, False, 'cl98-wk', 128, None, [0], R.GPU_ENV, R.RESERVATION) for c in configs), [tuple(c[k] for k in fixed) for c in configs][:2])
    ddir = Path(f.paths['deploy_dir'])
    window_sha = C.sha((ddir / 'frozen' / 'wk_window_indices.json').read_bytes())
    t7_sha = C.sha((ddir / 'frozen' / 'segment_indices.json').read_bytes())
    check('full: B1 reads the window, the rest the 805 list', all(c['segment']['sample_indices_file']['sha256'] == window_sha for c in configs[:8]) and all(c['segment']['sample_indices_file']['sha256'] == t7_sha for c in configs[8:]), [c['segment'] for c in configs])
    check('full: the window file keeps the drawn order', json.loads((ddir / 'frozen' / 'wk_window_indices.json').read_text()) == WINDOW, 'differs')
    check('full: epochs 1 for B1, 2 2 2 1 2 after', [c['segment']['max_epochs'] for c in configs] == [1] * 8 + [2, 2, 2, 1, 2], [c['segment']['max_epochs'] for c in configs])
    rest = calls[-1]
    check('full: rest resumes from part epoch 1', '--resume-checkpoint' in rest['argv'] and rest['argv'][rest['argv'].index('--resume-root-id') + 1] == 'wk-part' and rest['config']['parent_roots'][0]['root_id'] == 'wk-part', rest['argv'])
    meminfo = [r for r in f.rows() if r.get('section') == 'meminfo']
    real = {l.split()[0][:-1]: int(l.split()[1]) for l in open('/proc/meminfo', 'rb').read().decode().splitlines() if l.split()[0] in ('MemTotal:', 'MemAvailable:')}
    check('full: the real /proc/meminfo (size %d by lstat) is read, once, right before the first segment' % os.lstat('/proc/meminfo').st_size, len(meminfo) == 1 and meminfo[0]['before'] == 'wk-b1-w0-f' and meminfo[0]['mem_total_kib'] == real['MemTotal'] and 0 < meminfo[0]['mem_available_kib'] <= real['MemTotal'], (meminfo, real))
    order = [r['section'] for r in f.rows() if r['section'] in ('meminfo', 'step_start')]
    check('full: meminfo comes before the first start', order[:2] == ['meminfo', 'step_start'], order[:3])
    b1 = [r for r in results(f) if r.get('role') == 'b1']
    check('full: eight B1 results, all qualified', len(b1) == 8 and all(r['ok'] and r['tier_why'] == [] for r in b1), [r['why'] for r in b1])
    check('full: the first segment carries its note', b1[0]['first_measurement_note'] == R.FIRST_NOTE and all(r['first_measurement_note'] is None for r in b1[1:]), b1[0]['first_measurement_note'])
    check('full: timed 6 steps of 128 each', all(r['timing']['timing'] == 'usable' and r['timing']['timed_samples'] == 768 for r in b1), [r['timing'] for r in b1][:1])
    hosts = [r['memory']['host'] for r in b1]
    check('full: host memory known, PSS the basis', all(h['memory'] == 'known' and h['peak_basis'] == 'pss' and h['peak_kib'] > 0 and h['peak_rss_sum_kib'] >= h['peak_pss_sum_kib'] for h in hosts), hosts[:1])
    check('full: the tree holds the workers', [h['max_processes'] >= w + 1 for h, w in zip(hosts, [0, 2, 4, 8, 8, 4, 2, 0])] == [True] * 8, [h['max_processes'] for h in hosts])
    sel = selection(f)
    check('full: selection names every tier and the rule', sel and set(sel['tiers']) == {'0', '2', '4', '8'} and sel['ratio'] == [90, 100] and all(sel['tiers'][w]['qualified'] for w in sel['tiers']), sel)
    rates = {w: sel['tiers'][w]['samples_per_s'] for w in sel['tiers']}
    check('full: throughput is samples over seconds of both segments', all(sel['tiers'][w]['timed_samples'] == 1536 for w in sel['tiers']) and rates['8'] > rates['2'] > rates['0'], rates)
    digests = results(f)[8:12]
    check('full: four B2a passes, CPU only, tier 0 first', [r['id'] for r in digests] == ['wk-b2a-w0', 'wk-b2a-w2', 'wk-b2a-w4', 'wk-b2a-w8'] and all(r['ok'] for r in digests), [r.get('id') for r in digests])
    cpu = f.lines('cpu_calls.jsonl')
    check('full: no card for the CPU steps', cpu and all(c['env_cuda'] == '' for c in cpu), cpu)
    check('full: B2b order compared', any(c['argv'][0] == 'order' for c in cpu) and results(f, 'cmp-b2b')[0]['ok'], [c['argv'][:1] for c in cpu])
    compares = f.lines('compares.jsonl')
    check('full: rep and rest compared against the chosen B2b run', [c['mode'] for c in compares] == ['runs', 'resume'] and all('wk-b2b-sel' in c['run_a'] for c in compares) and compares[0]['epochs'] == [1, 2] and compares[1]['from_epoch'] == 2, compares)
    check('full: baseline in the terminal', terminal['baseline'] == 'wk-b2b-sel', terminal)
    check('full: the ledger only got status requests', f.requests and all(x.strip() == b'{"op": "status"}' for x in f.requests), f.requests[:2])
    verdict, code = f.status_read()
    saved = {Path(p).name for p in verdict['files']}
    check('status: terminal seen, records back', verdict['summary']['terminal_state'] == 'completed' and code == 0 and {'rows.jsonl', 'terminal.json', 'wk-b1-w0-f.stdout', 'wk-b2a-w8.stdout', 'cmp-rest.stdout', 'timing_rank0.jsonl', 'exposure_rank0.jsonl'} <= saved, (verdict['summary'], sorted(saved)[:20]))
    before = {p: p.stat().st_mtime_ns for p in Path(f.paths['deploy_dir']).rglob('*') if p.is_file()}
    cp, rows, bad = f.start()
    check('second start refused, nothing changed', done_row(rows).get('started') is False and 'already exists' in str(done_row(rows).get('reason')) and before == {p: p.stat().st_mtime_ns for p in Path(f.paths['deploy_dir']).rglob('*') if p.is_file()}, done_row(rows))
    f.close()


def g_select():
    f, terminal = scenario_run('90 % line: 2 is under it, 4 over', {'entry': {'step_s': FAST}}, 'completed', selected=4)
    f.close()
    f, terminal = scenario_run('0 is chosen when it is near the best', {'entry': {'step_s': {'0': 0.0100, '2': 0.0100, '4': 0.0099, '8': 0.0098}}}, 'completed', selected=0)
    calls = [c['run'] for c in f.lines('calls.jsonl')]
    check('selected 0: twelve runs, no B2b-sel', len(calls) == 12 and 'wk-b2b-sel' not in calls, calls)
    skipped = [r for r in results(f) if r.get('skipped')]
    check('selected 0: B2b-sel and its compare skipped with the note', [r['id'] for r in skipped] == ['wk-b2b-sel', 'cmp-b2b'] and all(r['note'] == R.SKIP_NOTE for r in skipped), skipped)
    compares = f.lines('compares.jsonl')
    check('selected 0: the baseline is wk-b2b-w0', terminal['baseline'] == 'wk-b2b-w0' and all('wk-b2b-w0' in c['run_a'] for c in compares) and not [c for c in f.lines('cpu_calls.jsonl') if c['argv'][0] == 'order'], compares)
    f.close()
    for name, runs, out in (('a failed segment takes its tier out', {'wk-b1-w8-f': {'rc': 3}}, '8'), ('a disturbed segment takes its tier out', {'wk-b1-w8-r': {'disturb': True}}, '8'), ('short timing takes the tier out', {'wk-b1-w8-r': {'timing': 'short'}}, '8'),
                            ('a nan time takes the tier out', {'wk-b1-w8-f': {'timing': 'nan'}}, '8'), ('another loader takes the tier out', {'wk-b1-w8-f': {'wrong_workers': True}}, '8'), ('an exposure out of order takes the tier out', {'wk-b1-w8-f': {'swap': True}}, '8'),
                            ('a nan loss takes the tier out', {'wk-b1-w8-r': {'nan': True}}, '8'), ('another dataset takes the tier out', {'wk-b1-w8-r': {'other_manifest': True}}, '8'), ('no memory peaks takes the tier out', {'wk-b1-w8-r': {'no_peak': True}}, '8')):
        scenario = {'entry': {'step_s': FAST}, 'runs': {k: {kk: vv for kk, vv in v.items() if kk != 'disturb'} for k, v in runs.items()}}  # FAST: with 8 counted 4 would be chosen, with 8 out 2 is
        if any(v.get('disturb') for v in runs.values()):
            scenario['sampling'] = {k: {'apps': ['GPU-aaa, {pid}, 100, /x/entry', 'GPU-aaa, 777, 100, /x/other']} for k, v in runs.items() if v.get('disturb')}
        f = fx()
        f.owner(777, OTHER, OTHER, OTHER, OTHER)
        f.scenario(scenario)
        f.start()
        terminal = f.terminal()
        sel = selection(f)
        check('%s: the job goes on and completes' % name, terminal and terminal['state'] == 'completed', (terminal, [r.get('why') for r in results(f) if not r.get('ok')][:2]))
        check('%s: tier %s is out, the rest stay' % (name, out), sel and sel['tiers'][out]['qualified'] is False and all(sel['tiers'][w]['qualified'] for w in sel['tiers'] if w != out), sel and {w: sel['tiers'][w]['problems'] for w in sel['tiers']})
        check('%s: 2 is chosen at 90 %% of the best left (4)' % name, terminal and terminal.get('selected_workers') == 2, terminal and terminal.get('selected_workers'))
        f.close()
    f = fx()
    f.scenario({'entry': {'step_s': CLEAR}, 'sampling': {'wk-b1-w2-f': {'apps': ['GPU-aaa, {pid}, 100, /x/entry', 'GPU-aaa, {child0}, 50, /x/worker']}}})
    f.start()
    terminal = f.terminal()
    seg = results(f, 'wk-b1-w2-f')
    check('a worker of the run on the card is not another process', terminal and terminal['state'] == 'completed' and seg and seg[0]['disturbed'] is False and seg[0]['memory']['own_children_on_card'], (terminal, seg and seg[0]['memory']))
    f.close()
    f, terminal = scenario_run('every tier out: no candidate', {'entry': {'step_s': CLEAR, 'rc': 4}}, 'no_candidate', 'no tier is left')
    check('no candidate: nothing after the selection', [c['run'] for c in f.lines('calls.jsonl')] == [r[0] for r in R.RUNS[:8]], [c['run'] for c in f.lines('calls.jsonl')])
    f.close()


def g_memory():
    f, terminal = scenario_run('tier 8 over M', {'entry': {'step_s': CLEAR}, 'runs': {'wk-b1-w8-f': {'ballast_mb': 160, 'sleep': 0.5}}}, 'completed', selected=2, meminfo=(4 << 20, 2 * 120 << 10))
    sel = selection(f)
    check('over M: tier 8 is out by memory alone', sel and sel['tiers']['8']['qualified'] is False and any('over M' in p for p in sel['tiers']['8']['problems']) and all(sel['tiers'][w]['qualified'] for w in ('0', '2', '4')), sel and {w: (sel['tiers'][w]['host_peak_kib'], sel['tiers'][w]['problems']) for w in sel['tiers']})
    check('over M: M is half the smaller reading', sel['meminfo']['m_twice_kib'] == 2 * 120 << 10 and sel['meminfo']['m_kib'] == str(120 << 10), sel['meminfo'])
    f.close()
    f, terminal = scenario_run('MemTotal is the smaller one', {'entry': {'step_s': CLEAR}, 'runs': {'wk-b1-w8-f': {'ballast_mb': 160, 'sleep': 0.5}}}, 'completed', selected=2, meminfo=(2 * 120 << 10, 8 << 20))
    sel = selection(f)
    check('MemTotal smaller: tier 8 out', sel and sel['tiers']['8']['qualified'] is False and sel['meminfo']['m_twice_kib'] == 2 * 120 << 10, sel and sel['meminfo'])
    f.close()


def g_stop():
    for name, scenario, state, part in (('B2a: an input difference ends the job', {'entry': {'step_s': CLEAR}, 'cpu': {'differ': 4}}, 'stopped_input_mismatch', 'input differs from tier 0'),
                                        ('B2a: a consumer problem ends the job', {'entry': {'step_s': CLEAR}, 'cpu': {'problem': 2}}, 'stopped_step', 'wk-b2a-w2'),
                                        ('B2a: another worker count ends the job', {'entry': {'step_s': CLEAR}, 'cpu': {'wrong_workers': 8}}, 'stopped_step', 'consumer ran with'),
                                        ('B2b: an order difference ends the job', {'entry': {'step_s': CLEAR}, 'cpu': {'order_differs': True}}, 'stopped_step', 'cmp-b2b'),
                                        ('B3: a rep difference ends the job', {'entry': {'step_s': CLEAR}, 'compare': {'runs': True}}, 'stopped_step', 'cmp-rep'),
                                        ('B3: a resume difference ends the job', {'entry': {'step_s': CLEAR}, 'compare': {'resume': True}}, 'stopped_step', 'cmp-rest'),
                                        ('B3: differences with exit 0 still end the job', {'entry': {'step_s': CLEAR}, 'compare': {'runs': True, 'rc0': True}}, 'stopped_step', '1 differences'),
                                        ('B2b: a failed run ends the job', {'entry': {'step_s': CLEAR}, 'runs': {'wk-b2b-w0': {'rc': 5}}}, 'stopped_step', 'returned 5'),
                                        ('B3: a nan loss ends the job', {'entry': {'step_s': CLEAR}, 'runs': {'wk-part': {'nan': True}}}, 'stopped_step', 'loss is'),
                                        ('B3: another dataset ends the job', {'entry': {'step_s': CLEAR}, 'runs': {'wk-rep': {'other_manifest': True}}}, 'stopped_step', 'not the one T7 built'),
                                        ('environment table at the first run ends the job', {'entry': {'step_s': CLEAR}, 'runs': {'wk-b1-w0-f': {'fewer_matched': True}}}, 'stopped_step', 'environment table')):
        f, terminal = scenario_run(name, scenario, state, part)
        f.close()
    f = fx()
    f.owner(777, OTHER, OTHER, OTHER, OTHER)
    f.scenario({'entry': {'step_s': CLEAR}, 'sampling': {'wk-rep': {'apps': ['GPU-aaa, {pid}, 100, /x/entry', 'GPU-aaa, 777, 100, /x/other']}}})
    f.start()
    terminal = f.terminal()
    check('after B1 a disturbed run ends the job', terminal and terminal['state'] == 'stopped_disturbed' and terminal['run'] == 'wk-rep', terminal)
    f.close()
    f = fx()
    f.scenario({'entry': {'sleep': 20}})
    f.start(f.payload(wait={'run_phase': 0.6}))
    terminal = f.terminal()
    first = results(f, 'wk-b1-w0-f')
    check('run phase passes inside a run: stopped, the process left as it is', terminal and terminal['state'] == 'stopped_step' and first and 'may still be running' in str(first[0]['why']) and first[0]['wait_limit_passed'], (terminal, first))
    pid = first[0]['pid'] if first else None
    alive = pid and Path('/proc/%d' % pid).exists()
    check('run phase: the run is not ended by it', alive, pid)
    check('run phase: one run only', len(f.lines('calls.jsonl')) == 1, f.lines('calls.jsonl'))
    if alive:
        os.kill(pid, 9)  # this fixture's own sleeper
    f.close()
    f = fx()
    f.scenario({'entry': {'step_s': CLEAR, 'sleep': 0.4}})
    f.start(f.payload(wait={'run_phase': 1.0}))
    terminal = f.terminal()
    check('run phase passes between runs: nothing new starts', terminal and (terminal['state'] == 'run_phase_limit_after_partial' or (terminal['state'] == 'stopped_step' and 'may still be running' in terminal['reason'])) and 0 < len(f.lines('calls.jsonl')) < 13, (terminal, len(f.lines('calls.jsonl'))))
    f.close()


def g_card():
    f = fx()
    f.owner(555, OTHER, OTHER, OTHER, OTHER)
    busy = {'used': 9000, 'apps': ['GPU-aaa, 555, 6046, /x/python'], 'rows': [compute_row(555)]}
    f.scenario({'entry': {'step_s': CLEAR}, 'gpu_seq': [{}, busy, busy, {}]})
    cp, rows, bad = f.start()
    terminal = f.terminal()
    check('card: waits while another account holds it, then goes on', terminal and terminal['state'] == 'completed' and terminal['gate_counts'].get('occupied_wait', 0) >= 2, terminal and terminal['gate_counts'])
    f.close()
    f = fx()
    f.owner(555, OTHER, OTHER, OTHER, OTHER)
    f.scenario({'entry': {'step_s': CLEAR}, 'gpu_seq': [{}] + [busy] * 400})
    f.start(f.payload(wait={'interval': 0.05}))
    time.sleep(0.3)
    f.status['reservations'].append({'task_id': R.STAGE + ':someone', 'state': 'ACTIVE'})
    f.scenario({'entry': {'step_s': CLEAR}})
    terminal = f.terminal()
    check('ledger: read again right before the run; an ACTIVE row of the stage stops it', terminal and terminal['state'] == 'stopped_ledger' and 'ACTIVE' in terminal['reason'] and not f.lines('calls.jsonl'), terminal)
    f.close()
    f = fx()
    f.owner(556, OWN, OWN, OWN, OWN)
    mine = {'used': 9000, 'apps': ['GPU-aaa, 556, 6046, /x/python'], 'rows': [compute_row(556)]}
    f.scenario({'entry': {'step_s': CLEAR}, 'gpu_seq': [{}, mine]})
    f.start()
    terminal = f.terminal()
    check('card: an own process ends the job before any run', terminal and terminal['state'] == 'stopped_card' and terminal['reason'] == 'own_process' and not f.lines('calls.jsonl'), terminal)
    f.close()
    f = fx()
    f.scenario({'entry': {'step_s': CLEAR}, 'gpu_seq': [{}, {'used': 5000}]})
    f.start(f.payload(wait={'limit': 0.3}))
    terminal = f.terminal()
    check('card: unattributed memory until the limit: never started', terminal and terminal['state'] == 'never_started' and not f.lines('calls.jsonl'), terminal)
    f.close()


def refused(name, change, part):
    f = fx()
    change(f)
    cp, rows, bad = f.start()
    done = done_row(rows)
    check('refuse %s: no job' % name, done.get('started') is False and part in str(done.get('reason')) and not (f.job / 'job.json').exists(), done)
    f.close()


def g_refuse():
    refused('floor', lambda f: f.status.update(current_free_bytes=2000), 'floor')
    refused('over the cap', lambda f: f.status['stages'][R.STAGE].update(committed_bytes=R.STAGE_CAP - (1 << 30)), 'over the cap')
    refused('ACTIVE', lambda f: f.status['reservations'].append({'task_id': 'x', 'state': 'ACTIVE'}), 'ACTIVE')
    refused('input batch not accepted', lambda f: f.status['reservations'].__setitem__(0, {'task_id': R.ROOT['acceptance_task_id'], 'state': 'HELD'}), 'is not COMMITTED')
    refused('an identity already used', lambda f: f.status['reservations'].append({'task_id': R.STAGE + ':wk-rep', 'state': 'COMMITTED'}), 'already has a reservation')

    def other_list(f):
        f.root['h_count'] = H_COUNT + 1
    refused('key count', other_list, 'registered %d' % (H_COUNT + 1))
    refused('linger and KillUserProcesses yes', lambda f: f.scenario({'busctl': 'b true'}), 'KillUserProcesses is yes')


def g_local():
    scan = C.token_scan(START_SCRIPT.decode('utf-8'), R.ALLOWED, R.COUNTS, sql_statements=0, socket_send=True)
    check('the start scan is clean', not scan['problems'], scan['problems'])
    check('the start holds no identity', not C.identity_scan(START_SCRIPT.decode('utf-8')), C.identity_scan(START_SCRIPT.decode('utf-8')))
    job = C.token_scan(JOB_SCRIPT.decode('utf-8'), R.JOB_ALLOWED, R.JOB_COUNTS, sql_statements=0, socket_send=True)
    check('the job scan is clean', not job['problems'], job['problems'])
    with tempfile.TemporaryDirectory() as tmp:
        code = C.run_gate(R.GATE, ['x', 'another line'], ev_root=str(Path(tmp) / 'evidence'))
        check('runner: a wrong line is exit 2', code == 2, code)


GROUPS = {'full': g_full, 'select': g_select, 'memory': g_memory, 'stop': g_stop, 'card': g_card, 'refuse': g_refuse, 'local': g_local}


def main():
    out = Path(sys.argv[1])
    names = sys.argv[2:] or list(GROUPS)
    t0 = time.time()
    for name in names:
        try:
            GROUPS[name]()
        except Exception:
            import traceback
            check('group %s raised' % name, False, traceback.format_exc()[-1400:])
    failed = [c for c in CHECKS if not c['ok']]
    out.write_text(json.dumps({'groups': names, 'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'seconds': time.time() - t0, 'checks': [c['check'] for c in CHECKS]}, ensure_ascii=False, indent=1), encoding='utf-8')
    sys.stdout.write(json.dumps({'total': len(CHECKS), 'failed': len(failed), 'seconds': round(time.time() - t0, 1)}) + '\n')
    for f in failed[:30]:
        sys.stdout.write('FAIL %s %s\n' % (f['check'], str(f['detail'])[:900].encode('ascii', 'replace').decode()))
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
