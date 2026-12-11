# -*- coding: utf-8 -*-
"""CL v0.99 formal fixture tests, on Linux inside the private tmpfs, from tpack_t8r2/tests/test_remote_t8.py: the real start script, the real job
script and the real status script, with a stand-in entry that writes rev10-shaped records, a stand-in nvidia-smi and busctl, a stand-in /proc for
other accounts and a stand-in ledger socket.  It says nothing about the entry on real Lightning, a GPU or the real list.  test_job_formal.py runs
the real entry.  No network, no server path.  Run: tests/run_wsl.sh test_remote_formal.py <out-json> [group ...]"""
import copy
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

HERE = Path(os.environ.get('CL99_FORMAL_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
TOOLS = REAL.parent
T5 = TOOLS.parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(TOOLS))
sys.path.insert(2, str(TOOLS / 'tpack_t7r1' / 'tests'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_formal as R  # noqa: E402
import run_formal_status as S  # noqa: E402
from test_remote_t7 import FAKE_SMI, FAKE_BUSCTL, busy, compute_row  # noqa: E402

C.T5 = T5
CHECKS = []
START_SCRIPT = (HERE / 'remote_formal_start.py').read_bytes()
JOB_SCRIPT = (HERE / 'job_formal.py').read_bytes()
STATUS_SCRIPT = (T5 / S.REMOTE_REL).read_bytes()
TEMPLATE = json.loads((REAL / 'rev10' / 'RUN_CONFIG_TEMPLATE_v2.json').read_bytes().decode('utf-8'))
T1_CONFIG = json.loads((T5 / R.T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
ENTRIES = json.loads((T5 / R.ENTRIES_REL).read_bytes().decode('utf-8'))
OWN, OTHER = os.getuid(), os.getuid() + 1
COUNTS3 = (100, 120, 80)  # 300 samples: batch 128 gives 3 steps and a tail of 44
N, BATCH, STEPS, TAIL = sum(COUNTS3), 128, 3, 44
DECIDED = {'others_on_card_policy': 'continue_disclose', 'run_wait_s': 60, 'load_num_workers': 0, 'gpu_allocator_limit_mib': None, 'formal_stage_cap_bytes': 17179869184, 'memory_constraint_f8_3': None}  # SYNTHETIC
LAUNCHER = r'''
import hashlib, json, math, os, struct, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent.parent
def arg(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None
doc = json.loads(Path(arg('--config')).read_text())
f = {k: v['value'] for k, v in doc['fields'].items()}
run = f['run_identity']
batch = f['train_batch_size']
action = json.loads((PROJECT / 'scenario.json').read_text()).get('entry') or {}
with open(PROJECT / 'calls.jsonl', 'a') as fh:
    fh.write(json.dumps({'run': run, 'batch': batch, 'argv': sys.argv[1:], 'stdin': os.readlink('/proc/self/fd/0'), 'own_session': os.getsid(0) == os.getpid(), 'config': f}) + '\n')
out = Path(f['output_dir'])
(PROJECT / 'current_run').write_text(json.dumps({'run': run, 'pid': os.getpid()}))
for child in action.get('tree_pids', []):  # stand-in for this run's own children, a DataLoader worker for one: same account, session of the entry
    d = PROJECT.parent / 'fakeproc' / str(child)
    d.mkdir(parents=True, exist_ok=True)
    (d / 'status').write_text('Name:\tw\nPid:\t%d\nUid:\t%d\t%d\t%d\t%d\n' % ((child,) + (os.getuid(),) * 4))
    (d / 'stat').write_text('%d (w) S %d %d %d 0 0\n' % (child, os.getpid(), os.getpid(), os.getpid()))
time.sleep(action.get('sleep', 0.12))
(PROJECT / 'current_run').unlink()
rc = action.get('rc', 0)
if rc not in (0, 12):
    print(json.dumps({'failed': 'stand-in failure', 'exit_code': rc}))
    sys.exit(rc)
epochs = action.get('epochs', 100)
out.mkdir()
rid = 'r' + run
branch = 'b' + rid
rd = out / 'runs' / rid
rd.mkdir(parents=True)
(out / 'reservation.json').write_text('{}')
entries = f['approved_environment_exceptions']
(rd / 'run_record.json').write_text(json.dumps({'run': run, 'import_report': {'environment': {'matched': entries, 'unmatched': [], 'unused_approved_entries': [], 'raw_issues': entries}}}))
frozen = Path(f['frozen_h_manifest']['path']).read_bytes().splitlines()
order = {r['root_id']: [] for r in f['train_roots']}
for line in frozen:
    order[json.loads(line)['root_id']].append(line)
lines = []
for root in order:
    lines.extend(reversed(order[root]))
manifest = b''.join(x + b'\n' for x in lines)
(rd / 'sample_manifest.jsonl').write_bytes(manifest)
n = len(lines)
per_epoch = math.ceil(n / batch)
steps, times, expo = [], [], []
step = 0
for e in range(1, epochs + 1):
    for b in range(per_epoch):
        count = batch if b < per_epoch - 1 else n % batch or batch
        lo = b * batch
        chunk = list(range(lo, lo + count))
        if action.get('exposure') == 'swap' and (e, b) == (2, 0):
            chunk[0], chunk[1] = chunk[1], chunk[0]
        steps.append({'epoch': e, 'batch_idx': b, 'global_step': step + 1, 'indices_count': count, 'loss_hex': struct.pack('<f', 1000.0 + b).hex()})
        expo.append({'epoch': e, 'batch_idx': b, 'global_step': step, 'rank': 0, 'indices': chunk})
        start = time.perf_counter()
        time.sleep(action.get('batch_sleep', 0))
        times.append({'epoch': e, 'batch_idx': b, 'samples': count, 'before_batch_s': 0.0, 'batch_s': time.perf_counter() - start, 'end_s': time.perf_counter()})
        step += 1
(rd / 'step_log_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in steps))
(rd / 'exposure_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in expo))
(rd / 'timing_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in times))
msha = hashlib.sha256(manifest).hexdigest()
states = ['s%d' % i for i in range(len(f['train_roots']) + 1)]
calls = [{'file': 'base_dataset.py', 'line': 528, 'function': 'get_data_list', 'length': r['h_count'], 'state_before': states[i], 'state_after': states[i + 1]} for i, r in enumerate(f['train_roots'])]
events = [{'kind': 'seeded', 'seed': f['seed'], 'numpy_state_sha256': states[0]},
          {'kind': 'shuffle_trace', 'numpy_state_before_build': states[0], 'calls': calls, 'problems': []},
          {'kind': 'dataset_built', 'samples': n, 'manifest_sha256': msha},
          {'kind': 'trainer_resolved', 'problems': []},
          {'kind': 'sampler_record', 'sampler_class': 'torch.utils.data.sampler.SequentialSampler', 'batch_size': batch, 'loader_drop_last': False, 'num_workers': f['load_num_workers']},
          {'kind': 'gpu_memory_peak', 'device': 0, 'max_memory_allocated': 100, 'max_memory_reserved': 200}]
terminal = 'finished' if rc == 0 else 'controlled_stopped'
if rc == 12 and not action.get('no_accept_row'):
    events.append({'kind': 'controlled_stop_accepted', 'epoch': epochs, 'request_id': 'req-1'})
events.append({'kind': 'run_end', 'completed_epochs': epochs, 'saved_epochs': list(range(1, epochs + 1)), 'terminal_state': terminal})
(rd / 'run_events.jsonl').write_text(''.join(json.dumps(e) + '\n' for e in events))
ckdir = out / 'checkpoints'
ckdir.mkdir()
lineage = [{'kind': 'run_start', 'run_id': rid, 'root_id': run, 'branch_id': branch, 'manifest_sha256': msha, 'binding_config_sha256': 'c' * 64, 'resume_origin': None}]
prev, budget = None, [{'event': 'before_save', 'used_allocated_bytes': 1000}]
for e in range(1, epochs + 1):
    ck = ckdir / ('epoch=%03d-%s.ckpt' % (e, branch))
    data = ('ckpt%d' % e).encode()
    ck.write_bytes(data)
    sha = hashlib.sha256(data).hexdigest()
    lineage.append({'kind': 'checkpoint_complete', 'epoch': e, 'global_step': e * per_epoch, 'checkpoint_path': str(ck), 'checkpoint_sha256': sha, 'run_id': rid, 'root_id': run, 'branch_id': branch, 'prev_same_branch': prev and {'checkpoint_sha256': prev, 'epoch': e - 1, 'branch_id': branch}})
    budget += [{'event': 'after_save', 'epoch': e, 'passed': True, 'used_allocated_bytes': 2000 + e}, {'event': 'post_complete', 'epoch': e, 'passed': True, 'used_allocated_bytes': 2100 + e}]
    prev = sha
(out / 'RUN_LINEAGE.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in lineage))
(rd / 'budget_log.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in budget))
last = {'epoch': epochs, 'checkpoint_path': lineage[-1]['checkpoint_path'], 'checkpoint_sha256': prev, 'global_step': epochs * per_epoch}
end = {'schema': 'cl99-run-end-record-v1', 'terminal_state': terminal, 'target_epochs': 100, 'start_epoch': 0, 'completed_epochs': epochs, 'last_complete_checkpoint': last}
(rd / 'run_end_record.json').write_text(json.dumps(end))
settlement = {'artifact_id': 'a1', 'committed_bytes': 2200, 'path': str(out), 'token': 't'}
print(json.dumps({'status': terminal if not action.get('report_status') else action['report_status'], 'run_id': rid, 'root_id': run, 'run_dir': str(rd), 'lineage': str(out / 'RUN_LINEAGE.jsonl'), 'completed_epochs': epochs, 'target_epochs': 100, 'last_complete_checkpoint': last, 'settlement': settlement}))
sys.exit(rc)
'''


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1500]})


class Thing:
    pass


class Fx:
    def __init__(self, base, counts=COUNTS3):
        self.base = Path(base)
        self.counts = counts
        P = str(self.base / 'proj')
        venv = self.base / 'proj/env/venv'
        (venv / 'bin').mkdir(parents=True)
        (venv / 'pyvenv.cfg').write_text('home = /usr/bin\ninclude-system-site-packages = false\n')
        (venv / 'bin' / 'python').symlink_to('/usr/bin/python3')
        for d in ('code', 'runtime', 'ur/unitraj/configs/method'):
            (self.base / 'proj' / d).mkdir(parents=True)
        self.paths = {'project_root': P, 'interpreter': str(venv / 'bin/python'), 'unitraj_root': P + '/ur', 'deploy_dir': P + '/code/formal', 'write_domain': P + '/runtime/formal', 'socket': P + '/runtime/s.sock', 'cache_path': P + '/data'}
        self.roots, self.tables = [], []
        for i, count in enumerate(counts):
            batch = '%04d' % (i + 1)
            root_id = 'train-s02-batch-%s-autobot-full' % batch
            h5_dir = P + '/data/h5/' + root_id
            os.makedirs(h5_dir)
            table = {'train-s02-batch-%s_sample-0-%d-0' % (batch, k): {'kalman_difficulty': Thing(), 'h5_path': h5_dir + '/0.h5'} for k in range(count)}
            self.tables.append(table)
            data = pickle.dumps(table)
            Path(h5_dir + '/file_list.pkl').write_bytes(data)
            self.roots.append({'batch': batch, 'root_id': root_id, 'h5_dir': h5_dir, 'train_data_path': 'data/%s/h5' % root_id, 'h_count': count, 'token': hashlib.md5(batch.encode()).hexdigest(), 'ledger_state': 'COMMITTED', 'acceptance_state': 'COMMITTED', 'basis': {'path': h5_dir + '/receipt.json', 'sha256': 'b' * 64}, 'artifact_sha256': hashlib.sha256(batch.encode()).hexdigest(), 'file_list_sha256': hashlib.sha256(data).hexdigest(), 'key_pattern': r'^train-s02-batch-%s_sample-[0-9]+-[0-9]+-[0-9]+$' % batch})
        self.src = self.base / 'src'
        self.src.mkdir()
        (self.src / 'entry_launcher.py').write_text(LAUNCHER)
        (self.src / 'train_entry.py').write_text('# stand-in\n')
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
        etc = self.base / 'etc'
        (etc / 'dropin').mkdir(parents=True)
        (etc / 'logind.conf').write_text('[Login]\n#KillUserProcesses=no\n')
        (etc / 'linger').mkdir()
        self.logind = {'main': str(etc / 'logind.conf'), 'dropin_dirs': [str(etc / 'dropin')], 'linger_dir': str(etc / 'linger')}
        self.scenario({})
        self.status = {'stages': {R.STAGE: {'cap_bytes': DECIDED['formal_stage_cap_bytes'], 'fixed_overhead_bytes': 0, 'committed_bytes': 1000, 'reserved_bytes': 0}}, 'current_free_bytes': 10 ** 13, 'inflight_unwritten_bytes': 0,
                       'reservations': [{'task_id': 'cl63-%s' % r['batch'], 'token': r['token'], 'state': r['ledger_state'], 'output_root': r['h5_dir']} for r in self.roots] + [{'task_id': 'old', 'token': 'old', 'state': 'HELD', 'reserved_bytes': 1 << 30}]}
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

    def scenario(self, value):
        (self.base / 'proj/scenario.json').write_text(json.dumps(value))

    def owner(self, pid, *uids):
        (self.proc / str(pid)).mkdir()
        (self.proc / str(pid) / 'status').write_text('Name:\tp\nPid:\t%d\n' % pid + ('Uid:\t%d\t%d\t%d\t%d\n' % uids if uids else ''))
        (self.proc / str(pid) / 'stat').write_text('%d (p) S 1 %d %d 0 0\n' % (pid, pid, pid))  # a session of its own

    def payload(self, wait=None, decisions=None, **over):
        wait = dict({'poll': 0.01, 'interval': 0.03, 'limit': 30, 'sample': 0.03}, **(wait or {}))
        kw = dict(account=self.account, hostname=self.host, wait=wait, gpu_target=dict(R.GPU_TARGET, proc_root=str(self.proc)), logind=self.logind, settle_s=0.02, samples=sum(self.counts), batch=BATCH, floor=1000)
        kw.update(over)
        return R.make_payload(self.paths, TEMPLATE, T1_CONFIG, ENTRIES, self.src, C.sha(START_SCRIPT), JOB_SCRIPT, self.roots, dict(DECIDED, **(decisions or {})), **kw)

    def start(self, payload=None):
        env = dict(os.environ, PATH='%s:%s' % (self.base / 'bin', os.environ['PATH']))
        cp = subprocess.run([self.paths['interpreter'], '-B', '-I', '-S', '-'], input=C.stdin_bytes(payload or self.payload(), START_SCRIPT), capture_output=True, env=env, cwd=str(self.base), timeout=120)
        rows, bad = C.jsonl_rows(cp.stdout)
        return cp, rows, bad

    @property
    def job(self):
        return Path(self.paths['deploy_dir']) / 'job'

    def terminal(self, wait_s=90):
        end = time.monotonic() + wait_s
        while time.monotonic() < end:
            if (self.job / 'terminal.json').exists():
                return json.loads((self.job / 'terminal.json').read_text())
            time.sleep(0.01)
        return None

    def rows(self):
        p = self.job / 'rows.jsonl'
        return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []

    def calls(self):
        p = self.base / 'proj/calls.jsonl'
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


def step_of(f):
    return [r for r in f.rows() if r.get('section') == 'step_result' and r.get('id') == R.RUN_ID]


def group_run(name, scenario, want_state, reason_part=None, payload=None, calls=1):
    f = fx()
    f.scenario(scenario)
    cp, rows, bad = f.start(payload(f) if payload else None)
    check('%s: started' % name, done_row(rows).get('started') is True, done_row(rows))
    terminal = f.terminal()
    check('%s: state %s' % (name, want_state), terminal and terminal['state'] == want_state, terminal)
    if reason_part:
        check('%s: reason names it' % name, terminal and reason_part in str(terminal.get('reason')), terminal)
    check('%s: %d run(s), never again' % (name, calls), len(f.calls()) == calls, f.calls())
    f.close()
    return terminal


def g_full():
    f = fx()
    cp, rows, bad = f.start()
    check('full: start exit 0', cp.returncode == 0 and not bad, cp.stderr)
    check('full: started', done_row(rows).get('started') is True, done_row(rows))
    ddir = Path(f.paths['deploy_dir'])
    check('full: the control directory exists and is empty at the start', (ddir / 'control').is_dir() and not list((ddir / 'control').iterdir()), list((ddir / 'control').iterdir()))
    check('full: no segment index list deployed', not (ddir / 'frozen' / 'segment_indices.json').exists(), 'deployed')
    terminal = f.terminal()
    check('full: completed_finished', terminal and terminal['state'] == 'completed_finished', terminal)
    check('full: approves nothing further', terminal and 'approves no evaluation, no resume and no further run' in terminal['reason'], terminal)
    check('full: result names 100 epochs and the last checkpoint', terminal and terminal['result']['completed_epochs'] == 100 and terminal['result']['last_complete_checkpoint']['epoch'] == 100, terminal)
    calls = f.calls()
    check('full: one run', len(calls) == 1, calls)
    call = calls[0]
    check('full: the train flow, no flag', call['argv'][:2] == ['--mode', 'train'] and '--stop-after' not in call['argv'] and '--resume-sha256' not in call['argv'], call['argv'])
    check('full: stdin /dev/null, own session', call['stdin'] == '/dev/null' and call['own_session'], call)
    config = call['config']
    check('full: phase formal', config['run_phase'] == 'formal', config['run_phase'])
    check('full: F7 word for word', config['preregistered_recovery_reasons'] == R.F7 == ['有证据的基础设施中断', 'checkpoint 完整性故障', '与评分无关的入口／运行错误'], config['preregistered_recovery_reasons'])
    check('full: first seed, null lineage', (config['seed'], config['first_seed_lineage_sha256']) == (20261006, None), config['seed'])
    check('full: the formal application bound', config['formal_run_application']['path'] == str(ddir / 'frozen' / 'formal_application.json') and config['formal_run_application']['sha256'] == C.sha((ddir / 'frozen' / 'formal_application.json').read_bytes()), config['formal_run_application'])
    check('full: test application and segment stay pending', config['test_application'] == '__PENDING_DECISION__' and config['segment'] == '__PENDING_DECISION__', (config['test_application'], config['segment']))
    control = config['controlled_stop']['control_path']
    check('full: the control path is the run own, outside the write domain', control.startswith(f.paths['deploy_dir'] + '/control/') and not control.startswith(f.paths['write_domain']), config['controlled_stop'])
    check('full: written decisions in the config', (config['load_num_workers'], config['gpu_allocator_limit_mib'], config['formal_stage_cap_bytes']) == (DECIDED['load_num_workers'], DECIDED['gpu_allocator_limit_mib'], DECIDED['formal_stage_cap_bytes']), config)
    check('full: the T8 values that stay', (config['precision'], config['float32_matmul_precision'], config['learning_rate'], config['lr_scale_with_batch'], config['accumulate_grad_batches'], config['train_batch_size'], config['logger'], config['profiler'], config['train_shuffle'], config['drop_last']) == ('32-true', 'medium', 0.00075, False, 1, 128, 'none', 'none', False, False), config)
    check('full: every root bound, no truncation', [r['root_id'] for r in config['train_roots']] == [r['root_id'] for r in f.roots] and all(r['max_data_num'] is None and r['starting_frame'] == 0 for r in config['train_roots']), config['train_roots'])
    app = json.loads((ddir / 'frozen' / 'formal_application.json').read_text())
    check('full: the application row', app['schema'] == 'cl99-formal-run-application-v1' and [r['run_identity'] for r in app['runs']] == [R.RUN_ID] and app['runs'][0]['controlled_stop'] == config['controlled_stop'] and app['decisions'] == DECIDED, app)
    result = step_of(f)
    check('full: one result, ok', len(result) == 1 and result[0]['ok'] is True and result[0]['why'] == [] and result[0]['terminal_state'] == 'finished', result)
    accept = result[0]['acceptance']
    check('full: every acceptance part clean', set(accept) >= {'environment', 'steps', 'exposure', 'identity', 'events', 'budget', 'end_record', 'lineage'} and all(v['problems'] == [] for v in accept.values()), accept)
    check('full: 100 epochs exposed', accept['exposure']['facts']['rows'] == 100 * STEPS, accept['exposure']['facts'])
    check('full: measured per epoch', result[0]['measured']['epochs_timed'] == 100 and result[0]['measured']['checkpoint_count'] == 100, result[0]['measured'])
    check('full: not disturbed', result[0]['disturbed'] is False and result[0]['affected_epochs'] == {}, result[0])
    check('full: the ledger only got status requests', f.requests and all(x.strip() == b'{"op": "status"}' for x in f.requests), f.requests)
    check('full: no request was written', not list((ddir / 'control').iterdir()), list((ddir / 'control').iterdir()))
    verdict, code = f.status_read()
    check('status: terminal seen', verdict['job_state'] == 'TERMINAL' and verdict['summary']['terminal_state'] == 'completed_finished' and code == 0, verdict['summary'])
    saved = {Path(p).name for p in verdict['files']}
    check('status: the end record comes back', 'run_end_record.json' in saved and 'terminal.json' in saved, saved)
    before = {p: p.stat().st_mtime_ns for p in ddir.rglob('*') if p.is_file()}
    cp, rows, bad = f.start()
    check('second start refused', done_row(rows).get('started') is False and 'already exists' in str(done_row(rows).get('reason')), done_row(rows))
    check('second start changed nothing', before == {p: p.stat().st_mtime_ns for p in ddir.rglob('*') if p.is_file()}, 'changed')
    f.close()


def g_terminal():
    t = group_run('controlled stop', {'entry': {'rc': 12, 'epochs': 3}}, 'completed_controlled_stopped')
    check('controlled stop: three epochs named', t and t['result']['completed_epochs'] == 3 and t['result']['terminal_state'] == 'controlled_stopped', t)
    group_run('early return', {'entry': {'rc': 11}}, 'run_failed', '11 is an early return')
    group_run('other failure', {'entry': {'rc': 7}}, 'run_failed', 'returned 7')
    group_run('exit 0 with a prefix', {'entry': {'rc': 0, 'epochs': 3}}, 'stopped_step', 'completed epochs for finished')
    group_run('exit 12 at 100', {'entry': {'rc': 12, 'epochs': 100}}, 'stopped_step', 'completed epochs for controlled_stopped')
    group_run('exit 12 without the accepted row', {'entry': {'rc': 12, 'epochs': 3, 'no_accept_row': True}}, 'stopped_step', 'stop requests accepted')
    group_run('status and exit differ', {'entry': {'rc': 0, 'report_status': 'controlled_stopped'}}, 'stopped_step', 'report status')
    group_run('exposure out of order in epoch 2', {'entry': {'exposure': 'swap'}}, 'stopped_step', 'epoch 2 batch 0 differs')
    f = fx()
    f.scenario({'entry': {'sleep': 60}})
    f.start(f.payload(wait={'limit': 200}, decisions={'run_wait_s': 1}))  # the card limit is far past the entry: only run_wait_s can end the wait in time
    terminal = f.terminal(wait_s=30)
    check('run wait passed: its own state', terminal and terminal['state'] == 'run_wait_limit_passed' and 'no second start' in terminal['reason'], terminal)
    result = step_of(f)
    pid = result[0]['pid'] if result else None
    alive = pid and Path('/proc/%d' % pid).exists()
    check('run wait passed: the run is not ended by it', alive, pid)
    check('run wait passed: one call', len(f.calls()) == 1, f.calls())
    if alive:
        os.kill(pid, 9)  # this fixture's own sleeper
    f.close()


def g_others():
    for policy, state in (('continue_disclose', 'completed_finished'), ('mark_disturbed', 'stopped_disturbed')):
        f = fx()
        f.owner(777, OTHER, OTHER, OTHER, OTHER)
        f.scenario({'entry': {'sleep': 0.4}, 'sampling': {R.RUN_ID: {'apps': ['GPU-aaa, {pid}, 5000, /x/entry', 'GPU-aaa, 777, 900, /y/other']}}})
        f.start(f.payload(decisions={'others_on_card_policy': policy}))
        terminal = f.terminal()
        result = step_of(f)
        check('others %s: state %s' % (policy, state), terminal and terminal['state'] == state, terminal)
        check('others %s: recorded, records judged, run not interrupted' % policy, result and result[0]['disturbed'] is True and result[0]['ok'] is True and result[0]['others_policy'] == policy and len(f.calls()) == 1, result)
        check('others %s: placed in epochs or between' % policy, result and result[0]['affected_epochs'] and terminal['result']['affected_epochs'] == result[0]['affected_epochs'], result and result[0]['affected_epochs'])
        check('others %s: every sighting in the job rows' % policy, [r for r in f.rows() if r.get('section') == 'gpu_other' and r.get('pid') == '777'], 'none')
        f.close()


def g_before():
    def seq(*gpus):
        return {'gpu_seq': list(gpus)}
    group_run('no policy written', {}, 'stopped_precheck', 'others_on_card_policy', payload=lambda f: f.payload(decisions={'others_on_card_policy': None}), calls=0)
    group_run('no run limit', {}, 'stopped_precheck', 'run_wait_s', payload=lambda f: f.payload(decisions={'run_wait_s': None}), calls=0)
    f = fx()
    payload = f.payload()
    job = json.loads(__import__('base64').b64decode(payload['static']['job_payload.json']['b64']))
    job['decisions']['load_num_workers'] = 2
    data = R.json_bytes(job)
    payload['static']['job_payload.json'] = dict(R.file_spec(data), dir='')
    payload['job_payload_sha256'] = C.sha(data)
    f.start(payload)
    terminal = f.terminal()
    check('config and decisions differ: stopped before the card', terminal and terminal['state'] == 'stopped_precheck' and 'differ from the written decisions' in terminal['reason'] and not f.calls(), terminal)
    f.close()
    group_run('resume without a parent', {}, 'stopped_precheck', 'parent output_dir is missing', payload=lambda f: f.payload(run_mode='resume', parent={'checkpoint': {'path': '/x', 'sha256': '0' * 64, 'run_id': 'r', 'epoch': 1}, 'root_id': 'p'}), calls=0)
    # path A only: busy waits, then idle starts; the limit with nobody started
    f = fx()
    f.owner(555, OTHER, OTHER, OTHER, OTHER)
    f.scenario(seq(busy(used=2000), busy(used=2000), {}, {}))
    f.start()
    terminal = f.terminal()
    check('card: occupied waits, idle starts', terminal and terminal['state'] == 'completed_finished' and terminal['gate_counts'].get('occupied_wait', 0) >= 1 and terminal['gate_counts'].get('idle') == 1, terminal)
    f.close()
    f = fx()
    f.owner(555, OTHER, OTHER, OTHER, OTHER)
    f.scenario(seq(busy()))
    f.start(f.payload(wait={'limit': 0.2}))
    terminal = f.terminal()
    check('card: the limit with nobody started', terminal and terminal['state'] == 'never_started' and not f.calls(), terminal)
    f.close()
    f = fx()
    f.owner(556, OWN, OWN, OWN, OWN)
    f.scenario(seq({}, busy(pid=556)))
    f.start()
    terminal = f.terminal()
    check('card: own process ends the job, nothing signalled', terminal and terminal['state'] == 'stopped_card' and not f.calls(), terminal)
    f.close()
    f = fx()
    f.status['stages'][R.STAGE]['cap_bytes'] = 1 << 35  # 32 GiB; 1 << 34 is the 16 GiB itself
    cp, rows, bad = f.start()
    check('ledger: another stage cap stops the start', done_row(rows).get('started') is False and 'cap or fixed overhead differs' in str(done_row(rows).get('reason')), done_row(rows))
    f.close()


def g_local():
    problems, step2, stdin, sha, payload = C.prepare(R.GATE, T5)
    check('prepare: no stdin while a decision is pending', stdin is None and sha is None and any('has not written' in p for p in problems), problems)
    check('values: the 17:58 decisions written, workers and run wait still pending', R.DECISIONS == {'others_on_card_policy': 'continue_disclose', 'run_wait_s': R.PENDING, 'load_num_workers': R.PENDING, 'gpu_allocator_limit_mib': None, 'formal_stage_cap_bytes': 17179869184, 'memory_constraint_f8_3': '无主机内存 cgroup 硬限，内存只作观测，OOM 或非零退出按失败处理'} and R.EXPECTED_STDIN_SHA == 'PENDING', R.DECISIONS)
    check('values: 4 GiB with the 1,280 MiB log sub-reserve inside it', (R.RESERVATION, R.SUB_RESERVES['budget_log_reserve_bytes']) == (4 << 30, 1280 << 20), R.SUB_RESERVES)
    check('values: N, steps, tail', (R.N_SAMPLES // R.BATCH + 1, R.N_SAMPLES % R.BATCH) == (5515, 40), R.N_SAMPLES)
    check('values: new directories', R.PATHS['deploy_dir'].endswith('/code/task_CL99_formal') and R.PATHS['write_domain'].endswith('/runtime/task_CL99_formal'), R.PATHS)
    check('values: the control path outside the write domain', R.CONTROL_PATH.startswith(R.PATHS['deploy_dir'] + '/control/') and not R.CONTROL_PATH.startswith(R.PATHS['write_domain']), R.CONTROL_PATH)
    check('values: sub-reserves fit the reservation with a two-copy peak', sum(v for k, v in R.SUB_RESERVES.items() if k != 'budget_save_hard_limit_bytes') + 2 * R.SUB_RESERVES['budget_save_hard_limit_bytes'] <= R.RESERVATION, R.SUB_RESERVES)
    check('status: the remote file is the T7 one', C.sha(STATUS_SCRIPT) == dict(S.BINDINGS)[S.REMOTE_REL], C.sha(STATUS_SCRIPT))
    for name, script, allowed, counts in (('start', START_SCRIPT, R.ALLOWED, R.COUNTS), ('job', JOB_SCRIPT, R.JOB_ALLOWED, R.JOB_COUNTS)):
        scan = C.token_scan(script.decode('utf-8'), allowed, counts, sql_statements=0, socket_send=True)
        check('the %s scan is clean' % name, not scan['problems'], scan['problems'])
        check('the %s holds no identity' % name, not C.identity_scan(script.decode('utf-8')), C.identity_scan(script.decode('utf-8')))
    C.compile_check(START_SCRIPT.decode('utf-8'))
    for bad in ({'others_on_card_policy': 'stop'}, {'run_wait_s': 0}, {'load_num_workers': -1}, {'gpu_allocator_limit_mib': 0}, {'formal_stage_cap_bytes': '16GiB'}):
        check('decisions refused: %r' % bad, R.decision_problems(dict(DECIDED, **bad)), bad)
    check('decisions accepted when written', R.decision_problems(DECIDED) == [], R.decision_problems(DECIDED))
    with tempfile.TemporaryDirectory() as tmp:
        ev = Path(tmp) / 'evidence'
        code = C.run_gate(R.GATE, ['x', R.APPROVAL_LINE], ev_root=str(ev), scanner=lambda: {}, which=lambda _: C.SSH_EXE, root=T5, expected_sha='0' * 64)
        check('runner: exit 3 while decisions are pending, no attempt', code == 3 and not list(ev.rglob('attempt_*')), code)
        code = C.run_gate(R.GATE, ['x', 'another line'], ev_root=str(ev))
        check('runner: a wrong line is exit 2', code == 2, code)


def on_card(*pids):
    return {'used': 9000, 'apps': ['GPU-aaa, %d, 900, /x/python' % p for p in pids], 'rows': [compute_row(p, 'C', '/x/python') for p in pids]}


def g_tree():
    """Ruling 2026-11-03 17:58: after the run only this run's own leftovers are own_process; another process of the same account is someone else on the card, decided by the policy.  Before the run any process of this account still stops it."""
    LEFT, SAME, OTHER_PID = 6001, 6002, 6003
    cases = (('leftover of this run', [LEFT], 'stopped_card', 'continue_disclose'),
             ('same account, another process', [SAME], 'completed_finished', 'continue_disclose'),
             ('another account', [OTHER_PID], 'completed_finished', 'continue_disclose'),
             ('all three', [LEFT, SAME, OTHER_PID], 'stopped_card', 'continue_disclose'),
             ('same account and another account', [SAME, OTHER_PID], 'completed_finished', 'continue_disclose'),
             ('same account under mark_disturbed', [SAME], 'stopped_disturbed', 'mark_disturbed'))
    for name, pids, state, policy in cases:
        f = fx()
        f.owner(SAME, OWN, OWN, OWN, OWN)
        f.owner(OTHER_PID, OTHER, OTHER, OTHER, OTHER)
        f.scenario({'entry': {'tree_pids': [LEFT] if LEFT in pids else []}, 'gpu_seq': [{}, {}, on_card(*pids)]})
        f.start(f.payload(decisions={'others_on_card_policy': policy}))
        terminal = f.terminal()
        result = step_of(f)
        after = [r for r in f.rows() if r.get('section') == 'gpu_gate_after']
        check('tree %s: %s' % (name, state), terminal and terminal['state'] == state, terminal)
        classes = {p['pid']: p.get('class') for p in (after[0]['processes'] if after else [])}
        want = {str(LEFT): 'run_leftover', str(SAME): 'same_account_other', str(OTHER_PID): 'other_account'}
        check('tree %s: classes' % name, classes == {str(p): want[str(p)] for p in pids}, classes)
        if state == 'stopped_card':
            check('tree %s: own_process names this run' % name, 'this run' in str(terminal.get('stops')), terminal)
        else:
            check('tree %s: disclosed as shared' % name, result and result[0]['disturbed'] is True and result[0]['ok'] is True and terminal['result']['disturbed'] is True, result)
        check('tree %s: one run, nothing signalled' % name, len(f.calls()) == 1, f.calls())
        f.close()
    # during the run, the run's own worker on the card is not someone else
    f = fx()
    f.scenario({'entry': {'sleep': 0.4, 'tree_pids': [LEFT]}, 'sampling': {R.RUN_ID: {'apps': ['GPU-aaa, {pid}, 5000, /x/entry', 'GPU-aaa, %d, 300, /x/worker' % LEFT]}}})
    f.start()
    terminal = f.terminal()
    result = step_of(f)
    check('tree worker in a sample: completed, not disturbed', terminal and terminal['state'] == 'completed_finished' and result and result[0]['disturbed'] is False, (terminal, result and result[0].get('disturbed')))
    check('tree worker in a sample: recorded as the run tree', [r for r in f.rows() if r.get('section') == 'gpu_own_tree'], 'none')
    f.close()
    # before the run nothing changes: a same-account process on the card stops the start
    f = fx()
    f.owner(SAME, OWN, OWN, OWN, OWN)
    f.scenario({'gpu_seq': [on_card(SAME)]})
    cp, rows, bad = f.start()
    check('tree before the run: same account still stops', done_row(rows).get('started') is False and 'own_process' in str(done_row(rows).get('reason')), done_row(rows))
    f.close()
    # the job's own look before the run: same account ends the job, it does not wait
    f = fx()
    f.owner(SAME, OWN, OWN, OWN, OWN)
    f.scenario({'gpu_seq': [{}, on_card(SAME)]})
    f.start(f.payload(wait={'limit': 3}))
    terminal = f.terminal()
    check('tree job before the run: same account stops the job', terminal and terminal['state'] == 'stopped_card' and terminal['reason'] == 'own_process' and not f.calls(), terminal)
    f.close()


GROUPS = {'tree': g_tree, 'full': g_full, 'terminal': g_terminal, 'others': g_others, 'before': g_before, 'local': g_local}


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
        sys.stdout.write('FAIL %s %s\n' % (f['check'], str(f['detail'])[:700].encode('ascii', 'replace').decode()))
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
