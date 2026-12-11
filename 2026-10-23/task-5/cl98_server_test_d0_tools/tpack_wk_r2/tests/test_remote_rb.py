"""CL v0.98 WK part A fixture tests, on Linux inside the private tmpfs: the real start script, the real job script and the real status script, with a stand-in read-back, a stand-in nvidia-smi and busctl, a stand-in /proc for the T8 job and a stand-in ledger socket.
It says nothing about the real read-back on real torch and numpy: test_rb_real.py runs t8_readback.py, unchanged, on what the real rev9 entry writes.  No network, no server path.
Run: ../tpack_t7r1/tests/wsl_private_tmpfs.sh python3 -B -I tests/test_remote_rb.py <out-json> [group ...]"""
import hashlib
import json
import os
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
import run_rb as R  # noqa: E402
import run_rb_status as S  # noqa: E402
from test_remote_t7 import FAKE_SMI, FAKE_BUSCTL  # noqa: E402

C.T5 = T5
CHECKS = []
START_SCRIPT = (HERE / 'remote_rb_start.py').read_bytes()
JOB_SCRIPT = (HERE / 'job_rb.py').read_bytes()
STATUS_SCRIPT = (T5 / S.REMOTE_REL).read_bytes()
TOKEN = '0123456789abcdef0123456789abcdef'
READBACK = r'''
import json, os, sys, time
if False:  # the imports of the real read-back, for its deploy closure; the stand-in never runs them
    import entry_checkpoint, entry_determinism, lineage_check
from pathlib import Path
PROJECT = Path(__file__).resolve().parent.parent.parent
action = json.loads((PROJECT / 'scenario.json').read_text()).get('readback') or {}
spec = json.loads(sys.argv[sys.argv.index('--spec') + 1])
with open(PROJECT / 'readbacks.jsonl', 'a') as fh:
    fh.write(json.dumps({'spec': spec, 'cuda': os.environ.get('CUDA_VISIBLE_DEVICES'), 'stdin': os.readlink('/proc/self/fd/0'), 'own_session': os.getsid(0) == os.getpid(), 'cwd': os.getcwd()}) + '\n')
if action.get('on_card'):
    (PROJECT / 'current_run').write_text(json.dumps({'run': 'rb-readback', 'pid': os.getpid()}))
time.sleep(action.get('sleep', 0.2))
if action.get('on_card'):
    (PROJECT / 'current_run').unlink()
if action.get('touch'):
    with open(spec['run_dir'] + '/run_events.jsonl', 'a') as fh:
        fh.write('{}\n')
if action.get('silent'):
    sys.exit(0)
problems = action.get('problems', [])
state = {'epoch': 0, 'global_step': action.get('step', 7), 'meta': {'epoch_completed': action.get('completed', 1), 'at_epoch_boundary': True, 'global_step': action.get('step', 7), 'lightning_current_epoch': 0}, 'rng_sources': sorted(spec['rng_sources']) if not action.get('rng') else ['numpy']}
order = {'replayed': not action.get('not_replayed'), 'order_equal': not action.get('order_differs'), 'samples': action.get('samples', 30), 'roots': len(spec['roots'])}
print(json.dumps({'state': {'problems': [], 'facts': state}, 'order': {'problems': [], 'facts': order}, 'problems': problems}))
sys.exit(action.get('rc', 1 if problems else 0))
'''


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1500]})
    if not ok and os.environ.get('CL98_WK_FAIL_FAST'):
        Path(sys.argv[1]).write_text(json.dumps({'groups': [], 'total': len(CHECKS), 'failed': 1, 'failures': [CHECKS[-1]], 'checks': []}), encoding='utf-8')
        os._exit(1)


def sha(data):
    return hashlib.sha256(data).hexdigest()


class Fx:
    def __init__(self, base):
        self.base = Path(base)
        P = str(self.base / 'proj')
        venv = self.base / 'proj/env/venv'
        (venv / 'bin').mkdir(parents=True)
        (venv / 'pyvenv.cfg').write_text('home = /usr/bin\ninclude-system-site-packages = false\n')
        (venv / 'bin' / 'python').symlink_to('/usr/bin/python3')
        for d in ('code/t8/job', 'runtime/t8/t8-full/runs/rid/', 'runtime/t8/t8-full/checkpoints'):
            (self.base / 'proj' / d).mkdir(parents=True)
        self.paths = {'project_root': P, 'interpreter': str(venv / 'bin/python'), 'deploy_dir': P + '/code/rb', 'socket': P + '/runtime/s.sock'}
        t8_root = P + '/runtime/t8/t8-full'
        run_dir = t8_root + '/runs/rid'
        files = {'RUN_LINEAGE.jsonl': b'lineage\n', 'reservation.json': b'{}', 'checkpoints/epoch=001-b.ckpt': b'ckpt', 'runs/rid/run_events.jsonl': b'events\n', 'runs/rid/run_record.json': b'{}', 'runs/rid/sample_manifest.jsonl': b'm\n', 'runs/rid/step_log_rank0.jsonl': b's\n'}
        for rel, data in files.items():
            Path(t8_root + '/' + rel).write_bytes(data)
        terminal, started = b'{"state": "stopped_disturbed"}\n', b'{"pid": 4242}\n'
        (self.base / 'proj/code/t8/job/terminal.json').write_bytes(terminal)
        (self.base / 'proj/code/t8/job/job_started.json').write_bytes(started)
        roots = []
        for i in range(3):
            d = Path(P + '/data/h5/root%d' % i)
            d.mkdir(parents=True)
            (d / 'file_list.pkl').write_bytes(b'list%d' % i)
            roots.append({'root_id': 'root%d' % i, 'file_list': str(d / 'file_list.pkl'), 'file_list_sha256': sha(b'list%d' % i), 'h_count': 10})
        tree = [{'path': t8_root + '/' + rel, 'size': len(data), 'sha256': sha(data)} for rel, data in sorted(files.items())]
        by = {f['path']: f for f in tree}
        named = {'lineage': t8_root + '/RUN_LINEAGE.jsonl', 'checkpoint': t8_root + '/checkpoints/epoch=001-b.ckpt', 'run_events': run_dir + '/run_events.jsonl', 'run_record': run_dir + '/run_record.json', 'sample_manifest': run_dir + '/sample_manifest.jsonl'}
        self.inputs = {'schema': 'cl98-wk-rb-inputs-v1', 't8_deploy_dir': P + '/code/t8', 't8_root': t8_root, 'run_dir': run_dir, 'seed': 20261006, 'rng_sources': ['python', 'numpy', 'torch', 'loader_generator', 'cuda'], 'samples': 30, 'steps': 7,
                       't8_job': {'terminal': {'path': P + '/code/t8/job/terminal.json', 'sha256': sha(terminal), 'state': 'stopped_disturbed'}, 'started': {'path': P + '/code/t8/job/job_started.json', 'sha256': sha(started)}, 'pid': 4242, 'start_ticks': 99},
                       'named': {k: dict(by[v]) for k, v in named.items()}, 'tree': tree, 'tree_total_bytes': sum(f['size'] for f in tree),
                       'checkpoint_row': {'kind': 'checkpoint_complete', 'epoch': 1, 'global_step': 7, 'checkpoint_path': named['checkpoint'], 'checkpoint_sha256': sha(b'ckpt'), 'run_id': 'rid', 'root_id': 't8-full'}, 'run_start_row': {'kind': 'run_start', 'binding_config_sha256': 'c' * 64, 'manifest_sha256': 'm' * 64},
                       'roots': roots}
        self.src = TOOLS / 'tpack_t7r1' / 'rev9' / 'src'
        self.readback_dir = self.base / 'rbsrc'
        self.readback_dir.mkdir()
        (self.readback_dir / 't8_readback.py').write_text(READBACK)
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
        self.status = {'stages': {R.STAGE: {'cap_bytes': R.STAGE_CAP, 'fixed_overhead_bytes': 0, 'committed_bytes': 1218224128, 'reserved_bytes': 0}}, 'current_free_bytes': 10 ** 13, 'inflight_unwritten_bytes': 0,
                       'reservations': [{'task_id': R.T8_TASK_ID, 'state': 'COMMITTED', 'token': TOKEN, 'output_root': t8_root}, {'task_id': 'old', 'state': 'HELD', 'reserved_bytes': 1 << 30}]}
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

    def t8_running(self, ticks):
        (self.proc / '4242').mkdir()
        (self.proc / '4242' / 'stat').write_text('4242 (python) S 1 4242 4242 0 -1 0 0 0 0 0 0 0 0 0 20 0 1 0 %d 0 0\n' % ticks)

    def payload(self, wait=None, inputs=None, **over):
        wait = dict({'readback': 30, 'poll': 0.01, 'sample': 0.03}, **(wait or {}))
        kw = dict(account=self.account, hostname=self.host, wait=wait, logind=self.logind, settle_s=0.02, floor=1000, t8_proc=str(self.proc), t8_token=TOKEN)
        kw.update(over)
        return R.make_payload(self.paths, inputs or self.inputs, self.src, self.readback_dir, C.sha(START_SCRIPT), JOB_SCRIPT, READBACK.encode(), **kw)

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

    def readbacks(self):
        p = self.base / 'proj/readbacks.jsonl'
        return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []

    def status_read(self):
        payload = S.make_payload(dict(self.paths, write_domain='/unused'), C.sha(STATUS_SCRIPT), ledger_pid=os.getpid(), account=self.account, hostname=self.host)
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


def step(f):
    return [r for r in f.rows() if r.get('section') == 'step_result']


def g_full():
    f = fx()
    tree_before = {p: p.stat().st_mtime_ns for p in Path(f.inputs['t8_root']).rglob('*') if p.is_file()}
    cp, rows, bad = f.start()
    check('full: start exit 0, started', cp.returncode == 0 and not bad and done_row(rows).get('started') is True, (done_row(rows), cp.stderr[-600:]))
    pre = {r['item']: r for r in rows if r.get('section') == 'precheck'}
    check('full: ledger read, no reservation', pre['ledger']['problems'] == [] and pre['ledger']['reserves_bytes'] == 0 and pre['ledger']['t8_row'][0]['state'] == 'COMMITTED', pre.get('ledger'))
    check('full: T8 ended and its files there', pre['t8']['problems'] == [] and pre['t8']['job_running'] is False and all(x['ok'] for x in pre['t8']['files']), pre.get('t8'))
    terminal = f.terminal()
    check('full: completed', terminal and terminal['state'] == 'completed' and 'approves no training' in terminal['reason'], terminal)
    calls = f.readbacks()
    check('full: one read-back, no card, stdin /dev/null, own session, in the deploy dir', len(calls) == 1 and calls[0]['cuda'] == '' and calls[0]['stdin'] == '/dev/null' and calls[0]['own_session'] and calls[0]['cwd'] == f.paths['deploy_dir'], calls)
    spec = calls[0]['spec']
    check('full: the spec is T8\'s', spec['checkpoint'] == f.inputs['checkpoint_row'] and spec['run_start'] == f.inputs['run_start_row'] and spec['run_dir'] == f.inputs['run_dir'] and spec['seed'] == 20261006 and [r['root_id'] for r in spec['roots']] == ['root0', 'root1', 'root2'] and set(spec['roots'][0]) == {'root_id', 'file_list'}, spec)
    inputs = [r for r in f.rows() if r.get('section') == 'inputs']
    check('full: every input hashed before', inputs and inputs[0]['problems'] == [] and inputs[0]['t8_root_files'] == len(f.inputs['tree']) and inputs[0]['roots'] == 3, inputs)
    result = step(f)
    check('full: one result, ok, root unchanged', len(result) == 1 and result[0]['ok'] and result[0]['t8_root_unchanged'] is True and result[0]['sampler']['on_card_count'] == 0, result)
    check('full: host memory of the read-back recorded', result[0]['sampler']['samples'] >= 1 and result[0]['sampler']['host_peak_rss_sum_kib'], result[0]['sampler'])
    check('full: the T8 root untouched', tree_before == {p: p.stat().st_mtime_ns for p in Path(f.inputs['t8_root']).rglob('*') if p.is_file()}, 'changed')
    deployed = sorted(p.name for p in Path(f.paths['deploy_dir']).iterdir() if p.is_file())
    check('full: deployed the read-back, its rev9 closure, the job', deployed == sorted(['t8_readback.py', 'job_rb.py', 'job_payload.json'] + list(R.REV9_SHA)), deployed)
    check('full: the read-back deployed as given', (Path(f.paths['deploy_dir']) / 't8_readback.py').read_bytes() == READBACK.encode(), 'differs')
    check('full: the ledger only got status requests', f.requests and all(x.strip() == b'{"op": "status"}' for x in f.requests), f.requests)
    verdict, code = f.status_read()
    saved = {Path(p).name for p in verdict['files']}
    check('status: terminal and the read-back output come back', verdict['summary']['terminal_state'] == 'completed' and code == 0 and {'rows.jsonl', 'terminal.json', 'rb-readback.stdout', 'rb-readback.stderr', 'job_started.json'} <= saved, (verdict['summary'], saved))
    cp, rows, bad = f.start()
    check('second start refused', done_row(rows).get('started') is False and 'already exists' in str(done_row(rows).get('reason')) and len(f.readbacks()) == 1, done_row(rows))
    f.close()


def run_case(name, readback, want_state, part, wait=None, prepare=None):
    f = fx()
    f.scenario({'readback': readback})
    if prepare:
        prepare(f)
    f.start(f.payload(wait=wait))
    terminal = f.terminal()
    check('%s: %s' % (name, want_state), terminal and terminal['state'] == want_state and part in terminal['reason'], terminal)
    return f, terminal


def g_stop():
    for name, readback, part in (('a problem', {'problems': ['bad']}, 'bad'), ('a problem with exit 0', {'problems': ['bad'], 'rc': 0}, 'bad'), ('no output', {'silent': True}, 'no result'), ('exit 3', {'rc': 3}, 'returned 3'),
                                 ('another step', {'step': 6}, 'not the end of epoch 1 at step 7'), ('another epoch completed', {'completed': 2}, 'not the end of epoch 1'), ('RNG sources', {'rng': True}, 'RNG sources'), ('not replayed', {'not_replayed': True}, 'not replayed'), ('order differs', {'order_differs': True}, 'not replayed'), ('fewer samples', {'samples': 29}, 'not replayed'),
                                 ('on the card', {'on_card': True}, 'listed on a card'), ('the root changed', {'touch': True}, 'T8 root changed')):
        f, terminal = run_case(name, readback, 'stopped_step', part)
        f.close()
    f, terminal = run_case('wait limit', {'sleep': 20}, 'wait_limit_passed', 'may still be running', wait={'readback': 0.4})
    pid = step(f)[0]['pid'] if step(f) else None
    alive = pid and Path('/proc/%d' % pid).exists()
    check('wait limit: the read-back is left as it is', alive, pid)
    if alive:
        os.kill(pid, 9)  # this fixture's own sleeper
    f.close()

    def changed_input(f):
        Path(f.inputs['named']['checkpoint']['path']).write_bytes(b'ckpX')
    f, terminal = run_case('a changed checkpoint before the read-back', {}, 'stopped_input', 'differs from its listing', prepare=changed_input)
    check('changed input: no read-back', not f.readbacks(), f.readbacks())
    f.close()

    def changed_list(f):
        Path(f.inputs['roots'][1]['file_list']).write_bytes(b'other')
    f, terminal = run_case('a changed file_list', {}, 'stopped_input', 'root1', prepare=changed_list)
    f.close()

    def extra_file(f):
        Path(f.inputs['t8_root'] + '/extra').write_bytes(b'x')
    f, terminal = run_case('a file more in the T8 root', {}, 'stopped_input', 'extra', prepare=extra_file)
    f.close()


def refused(name, change, part):
    f = fx()
    change(f)
    cp, rows, bad = f.start()
    done = done_row(rows)
    check('refuse %s: no job' % name, done.get('started') is False and part in str(done.get('reason')) and not Path(f.paths['deploy_dir']).exists(), done)
    f.close()


def g_refuse():
    refused('T8 still running', lambda f: f.t8_running(99), 'still running')
    f = fx()
    f.t8_running(100)  # the PID reused by another process: not the T8 job
    cp, rows, bad = f.start()
    check('a reused PID is not the T8 job', done_row(rows).get('started') is True, done_row(rows))
    f.terminal()
    f.close()
    refused('T8 terminal changed', lambda f: Path(f.inputs['t8_job']['terminal']['path']).write_bytes(b'{}'), 'terminal record')
    refused('T8 file size', lambda f: Path(f.inputs['named']['run_record']['path']).write_bytes(b'{ }'), 'run_record.json is not there')
    refused('T8 file missing', lambda f: os.unlink(f.inputs['named']['sample_manifest']['path']), 'sample_manifest.jsonl is not there')
    refused('T8 row not settled', lambda f: f.status['reservations'][0].update(state='HELD'), 'T8 run row')
    refused('T8 row other token', lambda f: f.status['reservations'][0].update(token='x'), 'T8 run row')
    refused('floor', lambda f: f.status.update(current_free_bytes=2000), 'floor')
    refused('stage cap differs', lambda f: f.status['stages'][R.STAGE].update(cap_bytes=1), 'stage cap')
    refused('KillUserProcesses yes', lambda f: f.scenario({'busctl': 'b true'}), 'KillUserProcesses is yes')


def g_local():
    scan = C.token_scan(START_SCRIPT.decode('utf-8'), R.ALLOWED, R.COUNTS, sql_statements=0, socket_send=True)
    check('the start scan is clean', not scan['problems'], scan['problems'])
    check('the start holds no identity', not C.identity_scan(START_SCRIPT.decode('utf-8')), C.identity_scan(START_SCRIPT.decode('utf-8')))
    job = C.token_scan(JOB_SCRIPT.decode('utf-8'), R.JOB_ALLOWED, R.JOB_COUNTS, sql_statements=0, socket_send=False)
    check('the job scan is clean', not job['problems'], job['problems'])
    with tempfile.TemporaryDirectory() as tmp:
        code = C.run_gate(R.GATE, ['x', 'another line'], ev_root=str(Path(tmp) / 'evidence'))
        check('runner: a wrong line is exit 2', code == 2, code)


GROUPS = {'full': g_full, 'stop': g_stop, 'refuse': g_refuse, 'local': g_local}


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
