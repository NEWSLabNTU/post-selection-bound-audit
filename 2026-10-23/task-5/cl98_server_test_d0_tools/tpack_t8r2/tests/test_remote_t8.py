"""CL v0.98 T8 fixture tests, on Linux inside the private tmpfs: the real start script, the real job script and the real status script, with a stand-in entry, a stand-in read-back, a stand-in nvidia-smi and busctl, a stand-in /proc for other accounts and a stand-in ledger socket.
It says nothing about the entry on real Lightning, a GPU or the real list, and it cannot show what the server does to a process after a real SSH ends.  test_t8_entry.py is what runs the real entry.  No network, no server path.  Run: ../tpack_t7r1/tests/wsl_private_tmpfs.sh python3 -B -I tests/test_remote_t8.py <out-json> [group ...]"""
import hashlib
import json
import os
import pickle
import shutil
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(os.environ.get('CL98_T8_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
TOOLS = REAL.parent
T5 = TOOLS.parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(TOOLS))
sys.path.insert(2, str(TOOLS / 'tpack_t7r1' / 'tests'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_t8 as R  # noqa: E402
import run_t8_status as S  # noqa: E402
from test_remote_t7 import FAKE_SMI, FAKE_BUSCTL, busy, compute_row  # noqa: E402

C.T5 = T5
CHECKS = []
START_SCRIPT = (HERE / 'remote_t8_start.py').read_bytes()
JOB_SCRIPT = (HERE / 'job_t8.py').read_bytes()
STATUS_SCRIPT = (T5 / S.REMOTE_REL).read_bytes()
TEMPLATE = json.loads((REAL / 'RUN_CONFIG_TEMPLATE_T8.json').read_bytes().decode('utf-8'))
T1_CONFIG = json.loads((T5 / R.T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
ENTRIES = json.loads((T5 / R.ENTRIES_REL).read_bytes().decode('utf-8'))
OWN, OTHER = os.getuid(), os.getuid() + 1
COUNTS3 = (100, 120, 80)  # 300 samples: batch 128 gives 3 steps and a tail of 44
N, BATCH, STEPS, TAIL = sum(COUNTS3), 128, 3, 44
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
time.sleep(action.get('sleep', 0.12))
(PROJECT / 'current_run').unlink()
if action.get('rc'):
    if action.get('oom'):
        sys.stderr.write('RuntimeError: CUDA out of memory. Tried to allocate 2.00 GiB\n')
    print(json.dumps({'status': 'failed', 'exit_code': action['rc']}))
    sys.exit(action['rc'])
if action.get('no_report'):
    sys.exit(0)
out.mkdir()
rid = 'r' + run
rd = out / 'runs' / rid
rd.mkdir(parents=True)
(out / 'reservation.json').write_text('{}')
entries = f['approved_environment_exceptions']
(rd / 'run_record.json').write_text(json.dumps({'run': run, 'source_sha256': {'a': 'b'}, 'import_report': {'environment': {'matched': entries if not action.get('fewer_matched') else entries[1:], 'unmatched': [], 'unused_approved_entries': [], 'raw_issues': entries}}}))
frozen = Path(f['frozen_h_manifest']['path']).read_bytes().splitlines()
order = {r['root_id']: [] for r in f['train_roots']}
for line in frozen:
    order[json.loads(line)['root_id']].append(line)
lines = []
for root in order:
    lines.extend(reversed(order[root]))  # dataset order is a shuffle within each root; any order within a root does for a stand-in
if action.get('manifest') == 'mix_roots':
    lines[0], lines[-1] = lines[-1], lines[0]
elif action.get('manifest') == 'other_identity':
    lines[3] = lines[3].replace(b'record_key":"', b'record_key":"other-')
elif action.get('manifest') == 'repeat':
    lines[3] = lines[4]
elif action.get('manifest') == 'short':
    lines = lines[:-1]
manifest = b''.join(x + b'\n' for x in lines)
(rd / 'sample_manifest.jsonl').write_bytes(manifest)
indices = json.loads(Path(f['segment']['sample_indices_file']['path']).read_text())
n = len(indices)
per_epoch = math.ceil(n / batch)
steps, times, expo = [], [], []
clock = time.perf_counter()
cursor = 0
order_idx = list(indices)
if action.get('exposure') == 'swap':
    order_idx[1], order_idx[2] = order_idx[2], order_idx[1]
elif action.get('exposure') == 'repeat':
    order_idx[5] = order_idx[4]
for b in range(per_epoch):
    count = batch if b < per_epoch - 1 else n % batch or batch
    chunk = order_idx[cursor:cursor + count]
    cursor += count
    if action.get('exposure') == 'drop' and b == per_epoch - 1:
        chunk = chunk[:-1]
    value = float('nan') if action.get('nan') and b == 1 else 1000.0 + b
    raw = struct.pack('<d' if action.get('double') else '<f', value)
    steps.append({'epoch': 1, 'batch_idx': b, 'global_step': b + 1, 'indices_count': count if not (action.get('wrong_tail') and b == per_epoch - 1) else 1, 'loss_hex': b'\0\0'.hex() if action.get('wide') else raw.hex()})
    expo.append({'epoch': 1, 'batch_idx': b, 'global_step': b + 1 if action.get('exposure') == 'step_field' else b, 'rank': 0, 'indices': chunk})
    times.append({'epoch': 1, 'batch_idx': b, 'samples': count, 'before_batch_s': 0.002, 'batch_s': 0.003, 'end_s': time.perf_counter()})
    time.sleep(0.006)
if action.get('short_epoch'):
    steps.pop()
if action.get('second_epoch'):
    steps.append(dict(steps[-1], epoch=2, batch_idx=0))
(rd / 'step_log_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in steps))
(rd / 'exposure_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in expo))
if action.get('timing') != 'no_file':
    if action.get('timing') == 'short':
        times.pop()
    elif action.get('timing') == 'nan':
        times[0]['batch_s'] = float('nan')
    elif action.get('timing') == 'other_clock':
        for r in times:
            r['end_s'] = 1.0 + r['batch_idx']
    (rd / 'timing_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in times))
msha = hashlib.sha256(manifest).hexdigest()
states = ['s%d' % i for i in range(len(f['train_roots']) + 1)]
calls = [{'file': 'base_dataset.py', 'line': 528, 'function': 'get_data_list', 'length': r['h_count'], 'state_before': states[i], 'state_after': states[i + 1]} for i, r in enumerate(f['train_roots'])]
if action.get('trace') == 'short':
    calls.pop()
sampler = {'kind': 'sampler_record', 'sampler_class': 'torch.utils.data.sampler.SequentialSampler', 'batch_size': batch, 'loader_drop_last': False, 'num_workers': 0}
if action.get('sampler') == 'random':
    sampler['sampler_class'] = 'torch.utils.data.sampler.RandomSampler'
elif action.get('sampler') == 'drop':
    sampler['loader_drop_last'] = True
events = [{'kind': 'seeded', 'seed': f['seed'], 'numpy_state_sha256': 'other' if action.get('seed_gap') else states[0]},
          {'kind': 'shuffle_trace', 'numpy_state_before_build': states[0], 'calls': calls, 'problems': ['consumed'] if action.get('trace') == 'problem' else []},
          {'kind': 'dataset_built', 'samples': n if action.get('samples_event') is None else action['samples_event'], 'manifest_sha256': 'x' * 64 if action.get('event_sha') else msha},
          {'kind': 'trainer_resolved', 'problems': ['differs'] if action.get('trainer') else []}, sampler]
if action.get('limit'):
    events.append({'kind': 'gpu_allocator_limit', 'limit_mib': 4096, 'device': 0})
if not action.get('no_peak'):
    events.append({'kind': 'gpu_memory_peak', 'device': 0, 'max_memory_allocated': 100, 'max_memory_reserved': 200})
events.append({'kind': 'run_end', 'completed_epochs': 2 if action.get('two_epochs') else 1, 'saved_epochs': [1]})
(rd / 'run_events.jsonl').write_text(''.join(json.dumps(e) + '\n' for e in events))
(rd / 'coverage.json').write_text(json.dumps({'tail_batch': {'sizes': [1] if action.get('coverage_tail') else [n % batch]}}))
ckdir = out / 'checkpoints'
ckdir.mkdir()
ck = ckdir / 'epoch=001-b.ckpt'
ck.write_bytes(b'ckpt')
sha = hashlib.sha256(b'ckpt').hexdigest()
if action.get('ck_sha'):
    ck.write_bytes(b'other')
lineage = [{'kind': 'run_start', 'run_id': rid, 'root_id': run, 'manifest_sha256': 'y' * 64 if action.get('lineage_manifest') else msha, 'binding_config_sha256': 'c' * 64, 'resume_origin': None},
           {'kind': 'checkpoint_complete', 'epoch': 1, 'global_step': 1 if action.get('wrong_step') else per_epoch, 'checkpoint_path': str(ck), 'checkpoint_sha256': sha, 'run_id': rid, 'root_id': run, 'prev_same_branch': None}]
if action.get('two_checkpoints'):
    lineage.append(dict(lineage[1], epoch=2))
(out / 'RUN_LINEAGE.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in lineage))
budget = [{'event': 'before_save', 'used_allocated_bytes': 1000}, {'event': 'after_save', 'epoch': 1, 'passed': not action.get('budget_failed'), 'used_allocated_bytes': 2000 if not action.get('over_reservation') else 10 ** 12}, {'event': 'post_complete', 'epoch': 1, 'passed': True, 'used_allocated_bytes': 2100}]
if action.get('no_post_complete'):
    budget.pop()
(rd / 'budget_log.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in budget))
settlement = {'artifact_id': 'a1', 'committed_bytes': 2200, 'path': str(out), 'token': 't'}
if action.get('settlement') == 'none':
    settlement = None
elif action.get('settlement') == 'over':
    settlement['committed_bytes'] = 10 ** 12
print(json.dumps({'status': 'finished', 'run_id': rid, 'root_id': run, 'run_dir': str(rd), 'lineage': str(out / 'RUN_LINEAGE.jsonl'), 'completed_epochs': 1, 'settlement': settlement}))
'''
READBACK = r'''
import json, sys
from pathlib import Path
PROJECT = Path(__file__).resolve().parent.parent.parent
action = json.loads((PROJECT / 'scenario.json').read_text()).get('readback') or {}
spec = json.loads(sys.argv[sys.argv.index('--spec') + 1])
with open(PROJECT / 'readbacks.jsonl', 'a') as fh:
    fh.write(json.dumps(spec) + '\n')
if action.get('silent'):
    sys.exit(0)
problems = action.get('problems', [])
print(json.dumps({'state': {'problems': problems}, 'order': {'problems': []}, 'problems': problems}))
sys.exit(action.get('rc', 1 if problems else 0))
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
        self.paths = {'project_root': P, 'interpreter': str(venv / 'bin/python'), 'unitraj_root': P + '/ur', 'deploy_dir': P + '/code/t8', 'write_domain': P + '/runtime/t8', 'socket': P + '/runtime/s.sock', 'cache_path': P + '/data'}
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
        self.status = {'stages': {R.STAGE: {'cap_bytes': R.STAGE_CAP, 'fixed_overhead_bytes': 0, 'committed_bytes': 1000, 'reserved_bytes': 0}}, 'current_free_bytes': 10 ** 13, 'inflight_unwritten_bytes': 0,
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

    def payload(self, wait=None, **over):
        wait = dict({'run': 30, 'readback': 30, 'poll': 0.01, 'interval': 0.03, 'limit': 30, 'sample': 0.03}, **(wait or {}))
        kw = dict(account=self.account, hostname=self.host, wait=wait, gpu_target=dict(R.GPU_TARGET, proc_root=str(self.proc)), logind=self.logind, settle_s=0.02, samples=sum(self.counts), batch=BATCH, floor=1000)
        kw.update(over)
        return R.make_payload(self.paths, TEMPLATE, T1_CONFIG, ENTRIES, self.src, C.sha(START_SCRIPT), JOB_SCRIPT, READBACK.encode(), self.roots, **kw)

    def start(self, payload=None):
        env = dict(os.environ, PATH='%s:%s' % (self.base / 'bin', os.environ['PATH']))
        cp = subprocess.run([self.paths['interpreter'], '-B', '-I', '-S', '-'], input=C.stdin_bytes(payload or self.payload(), START_SCRIPT), capture_output=True, env=env, cwd=str(self.base), timeout=120)
        rows, bad = C.jsonl_rows(cp.stdout)
        return cp, rows, bad

    @property
    def job(self):
        return Path(self.paths['deploy_dir']) / 'job'

    def terminal(self, wait_s=60):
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

    def readbacks(self):
        p = self.base / 'proj/readbacks.jsonl'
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
            self.server.shutdown(socket.SHUT_RDWR)  # wakes the accept: a thread left behind could otherwise take a later fixture's socket when the descriptor number comes round again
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


def step_of(f, sid):
    return [r for r in f.rows() if r.get('section') == 'step_result' and r.get('id') == sid]


def group_run(name, scenario, want_state, reason_part=None, readback_calls=None, wait=None):
    f = fx()
    f.scenario(scenario)
    cp, rows, bad = f.start(f.payload(wait=wait))
    check('%s: started' % name, done_row(rows).get('started') is True, done_row(rows))
    terminal = f.terminal()
    check('%s: state %s' % (name, want_state), terminal and terminal['state'] == want_state, terminal)
    if reason_part:
        check('%s: reason names it' % name, terminal and reason_part in str(terminal.get('reason')), terminal)
    if readback_calls is not None:
        check('%s: read-back ran %d times' % (name, readback_calls), len(f.readbacks()) == readback_calls, f.readbacks())
    check('%s: one run, never again' % name, len(f.calls()) <= 1, f.calls())
    f.close()
    return terminal


def g_full():
    f = fx()
    f.scenario({})
    cp, rows, bad = f.start()
    check('full: start exit 0', cp.returncode == 0 and not bad, cp.stderr)
    check('full: started', done_row(rows).get('started') is True, done_row(rows))
    frozen = C.one(rows, 'frozen')
    check('full: the frozen row counts N', frozen.get('samples') == N and frozen.get('problems') == [], frozen)
    check('full: one row per root', [r['root_id'] for r in rows if r.get('section') == 'frozen_root'] == [r['root_id'] for r in f.roots], rows)
    terminal = f.terminal()
    check('full: completed', terminal and terminal['state'] == 'completed', terminal)
    check('full: approves no training', terminal and 'approves no training' in terminal['reason'], terminal)
    calls = f.calls()
    check('full: one run', len(calls) == 1, calls)
    call = calls[0]
    check('full: the segment path, no flag', call['argv'][:2] == ['--mode', 'segment'] and '--stop-after' not in call['argv'] and '--resume-sha256' not in call['argv'], call['argv'])
    check('full: stdin /dev/null, own session', call['stdin'] == '/dev/null' and call['own_session'], call)
    config = call['config']
    check('full: one epoch, checkpoint epoch 1', config['segment']['max_epochs'] == 1 and config['segment']['compare_checkpoint_epochs'] == [1], config['segment'])
    check('full: batch 128', config['train_batch_size'] == 128, config['train_batch_size'])
    check('full: every root bound', [r['root_id'] for r in config['train_roots']] == [r['root_id'] for r in f.roots] and [r['h_count'] for r in config['train_roots']] == list(COUNTS3), config['train_roots'])
    check('full: no truncation', all(r['max_data_num'] is None and r['starting_frame'] == 0 for r in config['train_roots']), config['train_roots'])
    check('full: F-only pending', all(config[k] == '__PENDING_DECISION__' for k in ('first_seed_lineage_sha256', 'preregistered_recovery_reasons', 'formal_stage_cap_bytes')), {k: config[k] for k in ('first_seed_lineage_sha256', 'preregistered_recovery_reasons', 'formal_stage_cap_bytes')})
    check('full: null allocator limit', config['gpu_allocator_limit_mib'] is None, config['gpu_allocator_limit_mib'])
    check('full: fixed values', (config['precision'], config['float32_matmul_precision'], config['load_num_workers'], config['learning_rate'], config['lr_scale_with_batch'], config['accumulate_grad_batches'], config['seed'], config['logger'], config['profiler'], config['train_shuffle'], config['drop_last']) == ('32-true', 'medium', 0, 0.00075, False, 1, 20261006, 'none', 'none', False, False), config)
    check('full: reservation and reserves', (config['budget_reservation_bytes'], config['budget_log_reserve_bytes'], config['budget_save_hard_limit_bytes']) == (2 << 30, 320 << 20, 128 << 20), config['budget_reservation_bytes'])
    ddir = Path(f.paths['deploy_dir'])
    indices = json.loads((ddir / 'frozen' / 'segment_indices.json').read_text())
    check('full: the list is 0 to N-1 once', indices == list(range(N)), indices[:5])
    check('full: the list bytes are the bound ones', C.sha((ddir / 'frozen' / 'segment_indices.json').read_bytes()) == C.sha(R.indices_bytes(N)), 'differs')
    check('full: the config binds that list', config['segment']['sample_indices_file']['sha256'] == C.sha(R.indices_bytes(N)), config['segment'])
    manifest = (ddir / 'frozen' / 'frozen_h_manifest.jsonl').read_text().splitlines()
    want = sorted(json.dumps({'root_id': r['root_id'], 'artifact_sha256': r['artifact_sha256'], 'h5_name': '0.h5', 'record_key': k}, ensure_ascii=False, sort_keys=True, separators=(',', ':')) for r, t in zip(f.roots, f.tables) for k in t)
    check('full: the frozen manifest holds each key of each root', sorted(manifest) == want and len(manifest) == N, len(manifest))
    record = json.loads((ddir / 'frozen' / 'frozen_roots.json').read_text())
    check('full: the frozen record is the bound one', [(r['root_id'], r['artifact_sha256'], r['file_list_sha256'], r['acceptance']['state'], r['acceptance']['basis']) for r in record['roots']] == [(r['root_id'], r['artifact_sha256'], r['file_list_sha256'], r['acceptance_state'], r['basis']) for r in f.roots], record)
    application = json.loads((ddir / 'frozen' / 'test_application.json').read_text())
    check('full: the application lists one run', [r['run_identity'] for r in application['runs']] == ['t8-full'], application)
    results = step_of(f, 't8-full')
    check('full: one result, ok', len(results) == 1 and results[0]['ok'] is True and results[0]['why'] == [], results)
    accept = results[0]['acceptance']
    check('full: every acceptance part recorded and clean', set(accept) >= {'environment', 'steps', 'exposure', 'identity', 'events', 'budget', 'lineage'} and all(v['problems'] == [] for v in accept.values()), accept)
    check('full: the exposure counted', accept['exposure']['facts'] == {'samples_exposed': N, 'distinct': N, 'rows': STEPS}, accept['exposure'])
    check('full: samples per root', accept['identity']['facts']['samples_per_root'] == {r['root_id']: r['h_count'] for r in f.roots}, accept['identity'])
    measured = results[0]['measured']
    check('full: three segments', measured['timing'] == 'usable' and all(measured[k] >= 0 for k in ('start_segment_s', 'epoch_segment_s', 'finish_segment_s')), measured)
    check('full: per-step figures', all(measured[k] is not None for k in ('samples_per_s', 'batch_s_median', 'batch_s_p95', 'batch_s_max', 'before_batch_share')) and measured['samples'] == N, measured)
    check('full: bytes of the logs and the checkpoint', measured['checkpoint_bytes'] and measured['files']['exposure_rank0.jsonl'] > 0 and measured['files']['step_log_rank0.jsonl'] > 0 and 'stdout_bytes' in measured and 'stderr_bytes' in measured, measured)
    check('full: memory recorded', results[0]['memory']['valid_samples'] >= 0 and 'vm_hwm_kib_last_seen' in results[0]['memory'], results[0]['memory'])
    check('full: read-back once, CPU, after the run', len(f.readbacks()) == 1 and step_of(f, 't8-readback')[0]['ok'] is True, f.readbacks())
    spec = f.readbacks()[0]
    check('full: read-back spec', spec['checkpoint']['epoch'] == 1 and spec['seed'] == 20261006 and spec['rng_sources'] == list(R.RNG_SOURCES) and [r['root_id'] for r in spec['roots']] == [r['root_id'] for r in f.roots], spec)
    check('full: ledger read after the run', [r for r in f.rows() if r.get('section') == 'ledger_after'], 'none')
    check('full: the ledger only got status requests', f.requests and all(x.strip() == b'{"op": "status"}' for x in f.requests), f.requests)
    verdict, code = f.status_read()
    check('status: terminal seen', verdict['job_state'] == 'TERMINAL' and verdict['summary']['terminal_state'] == 'completed' and code == 0, verdict['summary'])
    saved = {Path(p).name for p in verdict['files']}
    check('status: the epoch records come back', {'exposure_rank0.jsonl', 'step_log_rank0.jsonl', 'timing_rank0.jsonl', 'run_events.jsonl', 'budget_log.jsonl', 'RUN_LINEAGE.jsonl', 'rows.jsonl', 'terminal.json', 't8-full.stdout', 't8-readback.stdout'} <= saved, saved)
    check('status: the manifest and the checkpoint stay', not any(n.endswith('.ckpt') or n == 'sample_manifest.jsonl' for n in saved), saved)
    # a second start
    before = {p: p.stat().st_mtime_ns for p in Path(f.paths['deploy_dir']).rglob('*') if p.is_file()}
    cp, rows, bad = f.start()
    check('second start refused', done_row(rows).get('started') is False and 'already exists' in str(done_row(rows).get('reason')), done_row(rows))
    check('second start changed nothing', before == {p: p.stat().st_mtime_ns for p in Path(f.paths['deploy_dir']).rglob('*') if p.is_file()}, 'changed')
    check('second start: still one run', len(f.calls()) == 1, f.calls())
    f.close()
    # the wide loss of a real double is read too
    group_run('double loss', {'entry': {'double': True}}, 'completed')


def g_stop():
    for name, entry, part in (('rc', {'rc': 7}, 'returned 7'), ('no report', {'no_report': True}, 'no report'), ('loss nan', {'nan': True}, 'loss is'), ('loss width', {'wide': True}, 'loss not read'), ('short epoch', {'short_epoch': True}, 'not 3 steps'), ('a second epoch', {'second_epoch': True}, 'not 3 steps'), ('wrong tail in the step log', {'wrong_tail': True}, 'batch sizes'),
                              ('exposure out of order', {'exposure': 'swap'}, 'first at position 1'), ('exposure repeats', {'exposure': 'repeat'}, 'first at position 5'), ('exposure one short', {'exposure': 'drop'}, 'holds 299'), ('exposure row fields', {'exposure': 'step_field'}, 'exposure rows'),
                              ('manifest other identity', {'manifest': 'other_identity'}, 'different identities'), ('manifest repeat', {'manifest': 'repeat'}, 'different identities'), ('manifest short', {'manifest': 'short'}, '299 lines'), ('manifest roots mixed', {'manifest': 'mix_roots'}, 'not together in root order'),
                              ('environment table', {'fewer_matched': True}, 'environment table'), ('random sampler', {'sampler': 'random'}, 'not the bound one'), ('loader drops', {'sampler': 'drop'}, 'not the bound one'), ('shuffle trace short', {'trace': 'short'}, 'shuffle trace'), ('shuffle trace problem', {'trace': 'problem'}, 'shuffle trace'), ('numpy used before the first shuffle', {'seed_gap': True}, 'consumed between'),
                              ('dataset size', {'samples_event': 299}, 'the dataset has'), ('manifest SHA in the events', {'event_sha': True}, 'differs from the file'), ('two epochs ran', {'two_epochs': True}, 'the run ended'), ('trainer differs', {'trainer': True}, 'differs from the application'), ('allocator limit present', {'limit': True}, 'allocator limit'), ('peak missing', {'no_peak': True}, 'memory peaks'), ('coverage tail', {'coverage_tail': True}, 'tail batch was'),
                              ('checkpoint SHA', {'ck_sha': True}, 'differs from its completion'), ('lineage manifest', {'lineage_manifest': True}, 'run start differs'), ('lineage step', {'wrong_step': True}, 'no one completion'), ('two completions', {'two_checkpoints': True}, 'no one completion'), ('budget row failed', {'budget_failed': True}, 'did not pass'), ('no post-complete row', {'no_post_complete': True}, 'post-completion'), ('over the reservation', {'over_reservation': True}, 'over the reservation'), ('no settlement', {'settlement': 'none'}, 'settlement'), ('settlement over', {'settlement': 'over'}, 'settlement')):
        group_run(name, {'entry': entry}, 'stopped_step', part, readback_calls=0)
    group_run('oom', {'entry': {'rc': 1, 'oom': True}}, 'stopped_oom', 'returned 1', readback_calls=0)
    group_run('read-back finds a problem', {'readback': {'problems': ['bad']}}, 'stopped_step', 't8-readback', readback_calls=1)
    group_run('read-back finds a problem and exits 0', {'readback': {'problems': ['bad'], 'rc': 0}}, 'stopped_step', 't8-readback', readback_calls=1)
    group_run('read-back says nothing', {'readback': {'silent': True}}, 'stopped_step', 't8-readback', readback_calls=1)
    group_run('read-back exit', {'readback': {'rc': 3}}, 'stopped_step', 't8-readback', readback_calls=1)
    # timing informs and passes nothing: the group still completes, without figures
    for broken in ('no_file', 'short', 'nan', 'other_clock'):
        f = fx()
        f.scenario({'entry': {'timing': broken}})
        f.start()
        terminal = f.terminal()
        measured = step_of(f, 't8-full')[0]['measured'] if step_of(f, 't8-full') else {}
        check('timing %s: no figures, group completes' % broken, terminal and terminal['state'] == 'completed' and measured.get('timing') == 'not usable' and 'epoch_segment_s' not in measured, (terminal, measured))
        f.close()
    # the wait for a run passes: the job ends, the process stays
    f = fx()
    f.scenario({'entry': {'sleep': 30}})
    f.start(f.payload(wait={'run': 0.4}))
    terminal = f.terminal()
    check('run wait passed: stopped', terminal and terminal['state'] == 'stopped_step' and 'wait limit passed' in terminal['reason'], terminal)
    result = step_of(f, 't8-full')
    pid = result[0]['pid'] if result else None
    alive = pid and Path('/proc/%d' % pid).exists()
    check('run wait passed: the run is not ended by it', alive, pid)
    check('run wait passed: says the process may still run', result and 'may still be running' in str(result[0]['why']), result)
    check('run wait passed: nothing read back', not f.readbacks(), f.readbacks())
    if alive:
        os.kill(pid, 9)  # this fixture's own sleeper
    f.close()


def g_card():
    def seq(*gpus):
        return {'gpu_seq': list(gpus)}
    # the job is on its own, in the wait: its own session, nothing of the SSH attached
    f = fx()
    f.owner(555, OTHER, OTHER, OTHER, OTHER)
    f.scenario(seq(busy()))
    cp, rows, bad = f.start(f.payload(wait={'limit': 1.5}))
    started = json.loads((f.job / 'job_started.json').read_text())
    check('detached: start returned while the job waits', done_row(rows).get('started') is True, done_row(rows))
    with open('/proc/%d/stat' % started['pid']) as fh:
        fields = fh.read().rsplit(')', 1)[1].split()
    check('detached: its own session', int(fields[3]) == started['pid'], fields[:5])
    check('detached: stdin is /dev/null', os.readlink('/proc/%d/fd/0' % started['pid']) == '/dev/null', 'other')
    check('detached: stdout is the rows file', os.readlink('/proc/%d/fd/1' % started['pid']).endswith('/job/rows.jsonl'), 'other')
    verdict, code = f.status_read()
    check('status: RUNNING while it waits', verdict['job_state'] == 'RUNNING', verdict['summary'])
    f.terminal()
    f.close()
    # path A only: busy with room to spare still waits
    f = fx()
    f.owner(555, OTHER, OTHER, OTHER, OTHER)
    f.scenario(seq(busy(used=2000), busy(used=2000), busy(used=2000), {}, {}))
    f.start()
    terminal = f.terminal()
    check('wait: then idle, then runs', terminal and terminal['state'] == 'completed' and terminal['gate_counts'].get('occupied_wait', 0) >= 1 and terminal['gate_counts'].get('idle') == 1, terminal)
    f.close()
    f = fx()
    f.scenario(seq({}, {'used': 1025}, {'used': 1024}))  # the first is the start's own look
    f.start()
    terminal = f.terminal()
    check('wait: 1,025 MiB with nobody listed waits, 1,024 starts', terminal and terminal['state'] == 'completed' and terminal['gate_counts'].get('unattributed_wait', 0) >= 1, terminal)
    f.close()
    f = fx()
    f.owner(555, OTHER, OTHER, OTHER, OTHER)
    f.scenario(seq(busy()))
    f.start(f.payload(wait={'limit': 0.2}))
    terminal = f.terminal()
    check('wait: the limit with nobody started', terminal and terminal['state'] == 'never_started' and not f.calls(), terminal)
    f.close()
    for name, gpu, state in (('own process', busy(pid=556), 'own_process'), ('compute mode', {'mode': 'Exclusive_Process'}, 'compute_mode'), ('no owner', busy(pid=999), 'owner_unknown')):
        f = fx()
        if state == 'own_process':
            f.owner(556, OWN, OWN, OWN, OWN)
        f.scenario(seq({}, {}, gpu) if state == 'never' else seq(gpu))
        cp, rows, bad = f.start()
        row = done_row(rows)
        check('card %s: stops at the start' % name, row.get('started') is False and state in str(row.get('reason')), row)
        f.close()
    # a state that ends the job, after the start looked at an idle card
    f = fx()
    f.owner(556, OWN, OWN, OWN, OWN)
    f.scenario(seq({}, busy(pid=556)))
    f.start()
    terminal = f.terminal()
    check('job: own process ends it', terminal and terminal['state'] == 'stopped_card' and terminal['reason'] == 'own_process' and not f.calls(), terminal)
    f.close()
    # someone seen while it runs: its records are read, and the group stops as disturbed with no read-back
    f = fx()
    f.owner(777, OTHER, OTHER, OTHER, OTHER)
    f.scenario({'entry': {'sleep': 0.3}, 'sampling': {'t8-full': {'apps': ['GPU-aaa, {pid}, 5000, /x/entry', 'GPU-aaa, 777, 900, /y/other']}}})
    f.start()
    terminal = f.terminal()
    result = step_of(f, 't8-full')
    check('disturbed in a sample: stopped', terminal and terminal['state'] == 'stopped_disturbed', terminal)
    check('disturbed in a sample: records still judged', result and result[0]['disturbed'] is True and result[0]['ok'] is True and result[0]['acceptance'], result)
    check('disturbed in a sample: no read-back', not f.readbacks(), f.readbacks())
    check('disturbed in a sample: never restarted', len(f.calls()) == 1, f.calls())
    f.close()
    # someone there after the run
    f = fx()
    f.owner(555, OTHER, OTHER, OTHER, OTHER)
    f.scenario(seq({}, {}, busy()))
    f.start()
    terminal = f.terminal()
    check('disturbed after: stopped', terminal and terminal['state'] == 'stopped_disturbed', terminal)
    f.close()
    # samples that fail make the memory unknown, and that alone stops nothing: no selection hangs on it
    f = fx()
    f.scenario({'entry': {'sleep': 0.3}, 'sampling': {'t8-full': {'rc': 3}}})
    f.start()
    terminal = f.terminal()
    result = step_of(f, 't8-full')
    check('samples fail: memory unknown, group completes', terminal and terminal['state'] == 'completed' and result[0]['memory']['memory'] == 'unknown' and result[0]['memory']['observed_peak_mib'] is None, (terminal, result and result[0]['memory']))
    f.close()
    # a ledger that turns between the start and the reservation: no config, no run, no root
    f = fx()
    f.owner(555, OTHER, OTHER, OTHER, OTHER)
    f.scenario(seq({}, busy(), {}))

    def turn():
        while not (f.job / 'rows.jsonl').exists():
            time.sleep(0.001)
        f.status['stages'][R.STAGE]['committed_bytes'] = R.STAGE_CAP
    threading.Thread(target=turn, daemon=True).start()
    f.start(f.payload(wait={'interval': 0.2}))
    terminal = f.terminal()
    check('ledger turns: stopped before the reservation', terminal and terminal['state'] == 'stopped_ledger' and not f.calls(), terminal)
    check('ledger turns: no config, no root', not (Path(f.paths['deploy_dir']) / 'configs' / 't8-full.json').exists() and not os.path.lexists(f.paths['write_domain'] + '/t8-full'), 'written')
    f.close()
    # the same, already so at the start
    f = fx()
    f.status['stages'][R.STAGE]['committed_bytes'] = R.STAGE_CAP
    cp, rows, bad = f.start()
    check('ledger over the cap: not started', done_row(rows).get('started') is False and 'over the cap' in str(done_row(rows).get('reason')), done_row(rows))
    f.close()


def refused(name, change, part, reached='precheck'):
    f = fx()
    payload = change(f)
    cp, rows, bad = f.start(payload)
    row = done_row(rows)
    check('%s: not started' % name, row.get('started') is False and row.get('reached') == reached, row)
    check('%s: reason' % name, part in str(row.get('reason')), row)
    check('%s: nothing deployed' % name, not os.path.lexists(f.paths['deploy_dir']) and not os.path.lexists(f.paths['write_domain']), 'deployed')
    f.close()


def write_table(f, i, table):
    data = pickle.dumps(table)
    Path(f.roots[i]['h5_dir'] + '/file_list.pkl').write_bytes(data)
    return data


def rebind(f, i, data):
    f.roots[i]['file_list_sha256'] = hashlib.sha256(data).hexdigest()


def g_refuse():
    refused('account', lambda f: f.payload(account='someone'), 'account or host', reached='identity')

    def changed(fn):
        def run(f):
            fn(f)
            return f.payload()
        return run

    def fewer(f):
        t = dict(f.tables[1])
        t.popitem()
        rebind(f, 1, write_table(f, 1, t))
    refused('a key missing', changed(fewer), 'has 119 keys')

    def more(f):
        t = dict(f.tables[1])
        t['train-s02-batch-0002_sample-9-9-9'] = {'h5_path': f.roots[1]['h5_dir'] + '/0.h5'}
        rebind(f, 1, write_table(f, 1, t))
    refused('a key more', changed(more), 'has 121 keys')

    def shared(f):
        t = dict(f.tables[1])
        t.popitem()
        key = next(iter(f.tables[0]))
        t[key] = {'h5_path': f.roots[1]['h5_dir'] + '/0.h5'}
        f.roots[1]['key_pattern'] = r'^train-s02-batch-000[12]_sample-[0-9]+-[0-9]+-[0-9]+$'
        rebind(f, 1, write_table(f, 1, t))
    refused('a key in two roots', changed(shared), 'also in an earlier root')

    def form(f):
        f.roots[2]['key_pattern'] = r'^other$'
    refused('another key form', changed(form), 'keys have another form')

    def opens(f):
        t = {k: dict(v, h5_path='/somewhere/else/0.h5') for k, v in f.tables[0].items()}
        rebind(f, 0, write_table(f, 0, t))
    refused('rows open another file', changed(opens), 'the rows open')

    def sha_differs(f):
        f.roots[0]['file_list_sha256'] = '0' * 64
    refused('file_list SHA', changed(sha_differs), 'differs from the bound one')

    def gone(f):
        os.unlink(f.roots[0]['h5_dir'] + '/file_list.pkl')
    refused('file_list missing', changed(gone), 'FileNotFoundError')

    def big(f):
        with open(f.roots[0]['h5_dir'] + '/file_list.pkl', 'ab') as fh:
            fh.truncate(R.CAPS['file_list'] + 1)
    refused('file_list over its cap', changed(big), 'not read whole')

    def total(f):
        return f.payload(samples=N + 1)
    refused('the roots short of N', total, 'N is 301')

    def token(f):
        f.status['reservations'][0]['token'] = 'other'
    refused('token', changed(token), 'ledger rows')

    def state(f):
        f.status['reservations'][1]['state'] = 'CLOSED_RESIDUAL'
    refused('ledger state', changed(state), 'ledger rows')

    def path(f):
        f.status['reservations'][2]['output_root'] = '/old/root'
    refused('ledger path', changed(path), 'ledger rows')

    def active(f):
        f.status['reservations'].append({'task_id': 'x', 'token': 'x', 'state': 'ACTIVE'})
    refused('active', changed(active), 'ACTIVE')

    def identity(f):
        f.status['reservations'].append({'task_id': 'autobot_training:t8-full', 'token': 'y', 'state': 'COMMITTED'})
    refused('the run identity used', changed(identity), 'already has a reservation')

    def floor(f):
        f.status['current_free_bytes'] = 1000 + R.RESERVATION + R.DEPLOY_CEILING - 1
    refused('free under the floor', changed(floor), 'floor')

    def logind(f):
        Path(f.logind['main']).write_text('[Login]\nKillUserProcesses=yes\n')
    refused('logind yes', changed(logind), 'KillUserProcesses is yes')

    # the index list made on the server is held to the local SHA
    f = fx()
    payload = f.payload()
    payload['segment_indices']['sha256'] = '0' * 64
    cp, rows, bad = f.start(payload)
    check('index list SHA: no job', not (f.job / 'job.json').exists(), 'job written')
    check('index list SHA: the start does not end cleanly', cp.returncode != 0 or done_row(rows).get('started') is not True, done_row(rows))
    f.close()
    # the deploy directory exists
    f = fx()
    Path(f.paths['deploy_dir']).mkdir()
    cp, rows, bad = f.start()
    check('deploy directory exists: refused', done_row(rows).get('started') is False and 'already exists' in str(done_row(rows).get('reason')), done_row(rows))
    f.close()
    f = fx()
    Path(f.paths['write_domain']).mkdir()
    cp, rows, bad = f.start()
    check('write domain exists: refused', done_row(rows).get('started') is False and 'already exists' in str(done_row(rows).get('reason')), done_row(rows))
    f.close()


def g_local():
    """The final table's rules, the pending table, the values.  None of this touches the server."""
    good = []
    for i in range(20):
        b = '%04d' % (i + 1)
        good.append({'batch': b, 'root_id': 'train-s02-batch-%s-autobot-full%s' % (b, '-r2' if b == '0003' else ''), 'h5_dir': '/x/%s' % b, 'train_data_path': 'data/%s/h5' % b, 'h_count': 705832 // 20 + (705832 % 20 if i == 0 else 0), 'token': 't' + b, 'ledger_state': 'COMMITTED', 'acceptance_state': 'COMMITTED', 'basis': {'path': '/x/r', 'sha256': 'b' * 64}, 'artifact_sha256': 'a' * 64, 'file_list_sha256': 'c' * 64, 'key_pattern': 'k'})
    doc = {'schema': 'cl98-t8-roots-v1', 'roots': good, 'freeze_record': {'path': R.FREEZE_REL, 'sha256': R.FREEZE_SHA}}
    check('roots: a good table', R.roots_problems(doc) == [], R.roots_problems(doc))

    def bad(name, fn, part):
        d = json.loads(json.dumps(doc))
        fn(d)
        problems = R.roots_problems(d)
        check('roots: %s' % name, any(part in p for p in problems), problems)
    bad('no freeze', lambda d: d.update(freeze_record=None), 'freeze')
    bad('another freeze record', lambda d: d.update(freeze_record={'path': R.FREEZE_REL, 'sha256': 'd' * 64}), 'another freeze record')
    bad('the freeze at another path', lambda d: d.update(freeze_record={'path': 'x', 'sha256': R.FREEZE_SHA}), 'another freeze record')
    bad('a root less', lambda d: d['roots'].pop(), 'batches 0001 to 0020')
    bad('N differs', lambda d: d['roots'][0].update(h_count=1), 'hold')
    bad('content SHA pending', lambda d: d['roots'][5].update(artifact_sha256=None), 'not bound')
    bad('file list SHA pending', lambda d: d['roots'][5].update(file_list_sha256=None), 'not bound')
    bad('short SHA', lambda d: d['roots'][5].update(artifact_sha256='abc'), 'full SHA')
    bad('basis missing', lambda d: d['roots'][5].update(basis={'path': '', 'sha256': 'b' * 64}), 'basis')
    bad('old root of 0003', lambda d: d['roots'][2].update(root_id='train-s02-batch-0003-autobot-full'), 'r2')
    bad('token repeats', lambda d: d['roots'][2].update(token=d['roots'][1]['token']), 'repeats')
    bad('residual with no acceptance', lambda d: d['roots'][0].update(ledger_state='CLOSED_RESIDUAL'), 'ledger CLOSED_RESIDUAL')
    bad('schema', lambda d: d.update(schema='x'), 'schema')
    problems, step2, stdin, sha, payload = C.prepare(R.GATE, T5)
    if not (REAL / R.ROOTS_FINAL).exists():
        check('prepare: no stdin before the final table', stdin is None and sha is None and any('T8_ROOTS_FINAL' in p for p in problems), problems)
    check('values: N, steps, tail', (R.N_SAMPLES // R.BATCH + 1, R.N_SAMPLES % R.BATCH) == (5515, 40), R.N_SAMPLES)
    check('values: candidates', (R.WAIT_INTERVAL_S, R.WAIT_LIMIT_S, R.SSH_TIMEOUT_S, S.SSH_TIMEOUT_S) == (1800, 86400, 900, 900), 'differs')
    check('values: one run of one epoch', R.RUNS == (('t8-full', 'T8', 2 << 30, 1),), R.RUNS)
    check('values: no second run step', [s['kind'] for s in R.STEPS] == ['run', 'readback'], R.STEPS)
    check('values: lines', R.APPROVAL_LINE == '批准 CL v0.98：T8 等卡脱离执行' and S.APPROVAL_LINE == '批准 CL v0.98：T8 状态读取', R.APPROVAL_LINE)
    check('values: new directories', R.PATHS['deploy_dir'].endswith('/code/task_CL98_t8') and R.PATHS['write_domain'].endswith('/runtime/task_CL98_t8'), R.PATHS)
    check('values: sub-reserves fit the reservation with a two-copy peak', sum(v for k, v in R.SUB_RESERVES.items() if k != 'budget_save_hard_limit_bytes') + 2 * R.SUB_RESERVES['budget_save_hard_limit_bytes'] <= R.RESERVATION, R.SUB_RESERVES)
    check('status: the remote file is the T7 one', C.sha(STATUS_SCRIPT) == dict(S.BINDINGS)[S.REMOTE_REL], C.sha(STATUS_SCRIPT))
    problems, _x = R.binding_checks(T5, doc)
    check('binding checks clean on a good table', problems == [], problems)
    check('the job scan holds no identity', not C.identity_scan(JOB_SCRIPT.decode('utf-8')), C.identity_scan(JOB_SCRIPT.decode('utf-8')))
    scan = C.token_scan(START_SCRIPT.decode('utf-8'), R.ALLOWED, R.COUNTS, sql_statements=0, socket_send=True)
    check('the start scan is clean', not scan['problems'], scan['problems'])
    check('the start holds no identity', not C.identity_scan(START_SCRIPT.decode('utf-8')), C.identity_scan(START_SCRIPT.decode('utf-8')))
    C.compile_check(START_SCRIPT.decode('utf-8'))
    # runner order, with stand-ins: a stdin bound by hand in place of the final table
    with tempfile.TemporaryDirectory() as tmp:
        ev = Path(tmp) / 'evidence'
        code = C.run_gate(R.GATE, ['x', R.APPROVAL_LINE], ev_root=str(ev), scanner=lambda: {}, which=lambda _: C.SSH_EXE, root=T5, expected_sha='0' * 64)
        if not (REAL / R.ROOTS_FINAL).exists():
            check('runner: exit 3 before the final table, no attempt', code == 3 and not list(ev.rglob('attempt_*')), code)
        code = C.run_gate(R.GATE, ['x', 'another line'], ev_root=str(ev))
        check('runner: a wrong line is exit 2', code == 2, code)


GROUPS = {'full': g_full, 'stop': g_stop, 'card': g_card, 'refuse': g_refuse, 'local': g_local}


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
