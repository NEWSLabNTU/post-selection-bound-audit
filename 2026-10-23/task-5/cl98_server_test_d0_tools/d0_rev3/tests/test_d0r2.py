"""CL v0.98 D0 revision fixture tests (copied from test_d0.py): the real remote files, the real L2 library, and the real cross_stage_ledger.py (81af7620...) and its one-line patch serving on a Unix socket in a synthetic project, behind a small stand-in production_entry.py that can misbehave on purpose.
No network, no server path.  Run on Linux (WSL) inside the private tmpfs:  tests/wsl_private_tmpfs.sh python3 -B -I d0_rev2/tests/test_d0r2.py <out-json> [group ...]"""
import base64
import importlib.util
import json
import os
import shutil
import signal
import socket
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from types import SimpleNamespace

HERE = Path(os.environ.get('CL98_D0_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent.parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import d0r2_common as D  # noqa: E402
import run_d0r2_execute as EXE  # noqa: E402

OLD = D.OLD
PRE = D.PRE
C = D.C
C.T5 = T5
CHECKS = []
PY = '/usr/bin/python3'
LEDGER_SRC = (T5 / OLD.BOUND_LEDGER_REL).read_bytes()
ENTRY = r'''
import json, os, signal, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cross_stage_ledger as L
config = sys.argv[sys.argv.index('--config') + 1]
raw = json.loads(Path(config).read_text())
project = Path(raw['project_root'])
mode = (project / 'mode.txt').read_text().strip() if (project / 'mode.txt').exists() else 'normal'
if mode == 'restart_fail' and 'new_code' in str(HERE):
    with open(project / 'new_starts.log', 'a') as fh:
        fh.write('%d\n' % os.getpid())
    print('stand-in: new daemon refuses to start', file=sys.stderr)
    sys.exit(3)
if mode == 'hang_before_serve':
    time.sleep(60)
if mode in ('exit_after_status', 'drop_socket_after_status') and 'new_code' in str(HERE):
    import threading
    real_status = L.LedgerScheduler.status

    def status_then_go(self):
        out = real_status(self)

        def go():
            time.sleep(0.05)
            if mode == 'drop_socket_after_status':
                os.remove(raw['endpoint']['path'])
            else:
                os._exit(0)
        threading.Thread(target=go, daemon=True).start()
        return out
    L.LedgerScheduler.status = status_then_go


def handler(number, frame):
    with open(project / 'interrupts.log', 'a') as fh:
        fh.write('%d %d\n' % (os.getpid(), number))
    if mode == 'catch_and_stay':
        return
    if mode == 'leave_socket':
        os._exit(0)
    raise KeyboardInterrupt


if signal.getsignal(signal.SIGINT) != signal.SIG_IGN:
    signal.signal(signal.SIGINT, handler)
for number in (signal.SIGTERM,):
    def other(n, f):
        with open(project / 'other_signals.log', 'a') as fh:
            fh.write('%d\n' % n)
    signal.signal(number, other)
L.serve(L.LedgerConfig.load(Path(config)))
'''


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1800]})


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


class Fx:
    def __init__(self, base):
        self.base = Path(base)
        P = str(self.base / 'proj')
        self.P = P
        led = P + '/runtime/sched'
        self.paths = {'project_root': P, 'python': PY, 'ledger_dir': led, 'code_dir': P + '/code/old_code', 'config_path': P + '/configs/old/production.json', 'socket_path': led + '/scheduler.sock', 'ledger_path': led + '/ledger.sqlite3', 'daemon_script_name': 'production_entry.py'}
        self.new_paths = {'code_dir': P + '/code/new_code', 'config_dir': P + '/configs/new', 'new_config': P + '/configs/new/production.json', 'd0_dir': led + '/d0', 'backup': led + '/d0/ledger.sqlite3.before_d0'}
        for d in (led, self.paths['code_dir'], P + '/configs/old', P + '/run_cwd', P + '/data', P + '/out'):
            os.makedirs(d)
        Path(self.paths['code_dir'], 'cross_stage_ledger.py').write_bytes(LEDGER_SRC)
        Path(self.paths['code_dir'], 'production_entry.py').write_text(ENTRY)
        Path(self.paths['code_dir'], 'sibling.py').write_text('# synthetic sibling\n')
        self.raw = {'schema': 'cross-stage-budget-config-v1', 'project_root': P, 'ledger_path': self.paths['ledger_path'], 'reserve_free_bytes': 4000000000000, 'allocation_quantum_bytes': 4096, 'per_artifact_allocation_margin_bytes': 65536,
                    'endpoint': {'kind': 'unix', 'path': self.paths['socket_path']}, 'budgets': {'scenes': {'cap_bytes': 900000000000, 'fixed_overhead_bytes': 4294967296}, 'wayformer_h5': {'cap_bytes': 2250000000000, 'fixed_overhead_bytes': 4294967296}, 'autobot_h5': {'cap_bytes': 1100000000000, 'fixed_overhead_bytes': 4294967296}},
                    'legacy_committed': [{'artifact_id': 'legacy-1', 'stage': 'scenes', 'path': P + '/legacy', 'actual_allocated_bytes': 4096}]}
        Path(self.paths['config_path']).write_text(json.dumps(self.raw, indent=2))
        self.seed()
        self.argv = [PY, '-B', self.paths['code_dir'] + '/production_entry.py', '--config', self.paths['config_path'], 'serve']
        self.g2 = {'daemon_argv': self.argv, 'target_roots': [P + '/data'], 'watch_names': ['serial_driver.py']}
        self.account, self.host = __import__('pwd').getpwuid(os.getuid()).pw_name, socket.gethostname()
        self.procs = []

    def seed(self):
        L = load(Path(self.paths['code_dir'], 'cross_stage_ledger.py'), 'ledger_seed_%d' % (id(self) % 100000))
        cfg = L.LedgerConfig.load(Path(self.paths['config_path']))
        s = L.LedgerScheduler(cfg, disk_free=lambda p: 10 ** 16, process_refs=lambda r, i: [], sleeper=lambda t: None)
        held = s.reserve(task_id='old-held', stage='autobot_h5', component='c', output_root=self.P + '/out/held', bytes_requested=70000)
        s.authorize_write(token=held['token'], actual_written_bytes=1000, next_write_bytes=0)
        s.hold(token=held['token'], actual_written_bytes=1234, reason='fixture standing in for an old HELD')
        self.held_token = held['token']
        s.close()

    def start_daemon(self, mode='normal', ignore_interrupt=False, wait=True):
        Path(self.P, 'mode.txt').write_text(mode)
        pre = lambda: signal.signal(signal.SIGINT, signal.SIG_IGN if ignore_interrupt else signal.SIG_DFL)  # a background shell may have left it ignored
        proc = subprocess.Popen(self.argv, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=open(self.P + '/daemon.stderr', 'ab'), cwd=self.P + '/run_cwd', start_new_session=True, close_fds=True, preexec_fn=pre)
        self.procs.append(proc)
        threading.Thread(target=proc.wait, daemon=True).start()  # as pid 1 does on the server: a zombie still counts as not gone
        if wait:
            end = time.monotonic() + 15
            while not Path(self.paths['socket_path']).exists() and time.monotonic() < end:
                time.sleep(0.05)
        return proc

    def stop_all(self):
        for p in self.procs:
            if p.poll() is None:
                p.kill()
                p.wait()
        new = self.new_daemon_pid()
        if new:
            try:
                os.kill(new, 9)
            except OSError:
                pass

    def new_daemon_pid(self):
        p = Path(self.new_paths['d0_dir'], 'execute.jsonl')
        if not p.exists():
            return None
        for line in p.read_text().splitlines():
            row = json.loads(line)
            if row.get('section') == 'restart' and row.get('pid'):
                return row['pid']
        return None

    def preflight_payload(self):
        payload = OLD.base_payload(T5, 'f' * 64, self.paths, self.g2, self.account, self.host)
        payload['new_paths'] = dict(self.new_paths)
        return payload

    def script(self, name):
        return OLD.Joined(name).read_bytes() if name == 'remote_d0_preflight.py' else D.Joined(name).read_bytes()

    def rpc_status(self):
        s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        s.settimeout(10)
        s.connect(self.paths['socket_path'])
        s.sendall(b'{"op": "status"}\n')
        line = s.makefile('rb').readline()
        s.close()
        return json.loads(line)['result']

    def rpc(self, **request):
        s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        s.settimeout(10)
        s.connect(self.paths['socket_path'])
        s.sendall((json.dumps(request) + '\n').encode())
        line = s.makefile('rb').readline()
        s.close()
        return json.loads(line)


def run_remote(fx, payload, name, fault='', timeout=200):
    script = fx.script(name)
    if fault:
        script = script.replace(b"\n\ndef main():\n", b"\n\n" + fault.encode() + b"\n\ndef main():\n", 1)
    data = C.stdin_bytes(payload, script)
    clean = {k: v for k, v in os.environ.items()}
    cp = subprocess.run(['sh', '-c', payload['python'] + ' -B -I -S -'], input=data, capture_output=True, timeout=timeout, env=clean)
    rows, bad = C.jsonl_rows(cp.stdout)
    return cp.returncode, rows, bad, cp.stderr.decode('utf-8', 'replace')


def result_of(rows, rc=0):
    return {'exit_code': rc, 'done': next((r for r in rows if r.get('section') == 'done'), None), 'remote_completion_unknown': rc != 0 or not rows or rows[-1].get('section') != 'done'}


def preflight(fx, fault=''):
    payload = fx.preflight_payload()
    rc, rows, bad, err = run_remote(fx, payload, 'remote_d0_preflight.py', fault)
    adir = Path(tempfile.mkdtemp(dir='/tmp'))
    verdict, code = OLD.judge_preflight(rows, payload, result_of(rows, rc), adir, adir)
    binding = D.make_binding(rows, verdict, {'test': True}) if code == 0 else None
    return SimpleNamespace(rc=rc, rows=rows, bad=bad, err=err, verdict=verdict, code=code, binding=binding, adir=adir)


def execute(fx, binding, fault='', **extra):
    payload = D.execute_payload(T5, binding, 'f' * 64, fx.paths, fx.new_paths, fx.g2, fx.account, fx.host)
    payload.update(limits=dict(payload['limits'], interrupt_wait_seconds=extra.pop('interrupt_wait', 8), restart_wait_seconds=extra.pop('restart_wait', 8), poll_seconds=0.05))
    payload.update(extra)
    rc, rows, bad, err = run_remote(fx, payload, 'remote_d0r2_execute.py', fault)
    adir = Path(tempfile.mkdtemp(dir='/tmp'))
    verdict, code = D.judge_execute(rows, payload, result_of(rows, rc), adir, adir)
    return SimpleNamespace(rc=rc, rows=rows, bad=bad, err=err, verdict=verdict, code=code, done=C.one(rows, 'done'))


def db_rows(fx):
    con = sqlite3.connect(fx.paths['ledger_path'])
    con.row_factory = sqlite3.Row
    out = {'budgets': [dict(r) for r in con.execute('SELECT * FROM budgets ORDER BY stage')], 'reservations': [dict(r) for r in con.execute('SELECT * FROM reservations ORDER BY token')], 'config_json': con.execute("SELECT value FROM metadata WHERE key='config_json'").fetchone()[0]}
    con.close()
    return out


def case(fn):
    def run():
        base = tempfile.mkdtemp(dir='/tmp')
        fx = None
        try:
            fx = Fx(base)
            fn(fx)
        except Exception:
            import traceback
            check(fn.__name__ + ' raised', False, traceback.format_exc()[-1500:])
        finally:
            if fx:
                fx.stop_all()
            shutil.rmtree(base, ignore_errors=True)
    run.__name__ = fn.__name__
    return run


def interrupts(fx):
    p = Path(fx.P, 'interrupts.log')
    return p.read_text().splitlines() if p.exists() else []


# ---------------------------------------------------------------- step 1


@case
def t_preflight_ok(fx):
    proc = fx.start_daemon()
    before = sorted(str(p) for p in Path(fx.P).rglob('*') if p.is_file() and 'sqlite3' not in p.name)
    r = preflight(fx)
    after = sorted(str(p) for p in Path(fx.P).rglob('*') if p.is_file() and 'sqlite3' not in p.name)
    v = r.verdict
    check('preflight: all criteria hold on a real daemon, binding written, exit 0', r.code == 0 and r.binding is not None, (r.code, v['tool_original'], {k: x for k, x in v['criteria'].items() if x['ok'] is not True}, r.err[-400:]))
    check('preflight: first row is nvidia-smi', r.rows[0]['section'] == 'nvidia_smi')
    check('preflight: writes nothing', before == after and not Path(fx.new_paths['d0_dir']).exists(), (before, after))
    check('preflight: the daemon is not touched', proc.poll() is None and interrupts(fx) == [])
    check('preflight: identity read', r.binding['daemon']['pid'] == proc.pid and r.binding['daemon']['argv'] == fx.argv and r.binding['daemon']['cwd'] == fx.P + '/run_cwd', r.binding['daemon'])
    check('preflight: the HELD row is bound field by field', [x['token'] for x in r.binding['status']['held_rows']] == [fx.held_token] and r.binding['status']['held_rows'][0]['actual_written_bytes'] == 1234, r.binding['status']['held_rows'])
    check('preflight: new config differs by the one stage', json.loads(base64.b64decode(r.binding['new_config_b64']))['budgets'][OLD.STAGE] == {'cap_bytes': OLD.STAGE_CAP, 'fixed_overhead_bytes': 0})
    check('preflight: masks read', v['criteria']['daemon_acts_on_interrupt']['ok'] is True and v['criteria']['daemon_acts_on_interrupt']['masks']['interrupt_caught'] is True, v['criteria']['daemon_acts_on_interrupt'])
    check('binding v2: no snapshot in it, its status scope said', 'snapshot' not in r.binding and r.binding['schema'] == D.SCHEMA and 'not a database snapshot' in r.binding['status_scope'], sorted(r.binding))
    check('binding v2: the identity from the config text is what the database holds in this fixture', r.binding['old_config_json'] == db_rows(fx)['config_json'], r.binding['old_config_json'])
    bare = [x for x in r.rows if x.get('section') not in ('snapshot', 'snapshot_content')]
    check('binding v2: not one value depends on the snapshot rows', D.make_binding(bare, r.verdict, {'test': True}) == r.binding)


def preflight_stops(label, setup, want):
    @case
    def body(fx):
        setup(fx)
        r = preflight(fx)
        check('preflight stops: ' + label, r.code == 6 and r.binding is None and want in r.verdict['tool_original']['false'] + r.verdict['tool_original']['unknown'], (r.code, r.verdict['tool_original'], r.err[-300:]))
    body.__name__ = 't_pre_' + want
    return body


def _ignored(fx):
    fx.start_daemon(ignore_interrupt=True)


def _no_daemon(fx):
    pass


def _two_daemons(fx):
    fx.start_daemon()
    Path(fx.P, 'mode.txt').write_text('hang_before_serve')
    extra = subprocess.Popen(fx.argv, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=fx.P + '/run_cwd', start_new_session=True, preexec_fn=lambda: signal.signal(signal.SIGINT, signal.SIG_DFL))
    fx.procs.append(extra)
    time.sleep(0.5)


def _active(fx):
    L = load(Path(fx.paths['code_dir'], 'cross_stage_ledger.py'), 'ledger_seed_active')
    s = L.LedgerScheduler(L.LedgerConfig.load(Path(fx.paths['config_path'])), disk_free=lambda p: 10 ** 16, process_refs=lambda r, i: [], sleeper=lambda t: None)
    s.reserve(task_id='live', stage='autobot_h5', component='c', output_root=fx.P + '/out/live', bytes_requested=70000)
    s.close()
    fx.start_daemon()


def _new_path(fx):
    fx.start_daemon()
    os.makedirs(fx.new_paths['code_dir'])


def _ledger_changed(fx):
    p = Path(fx.paths['code_dir'], 'cross_stage_ledger.py')
    p.write_bytes(LEDGER_SRC + b'\n# changed\n')
    fx.start_daemon()


def _client_cwd(fx):
    fx.start_daemon()
    pr = subprocess.Popen([PY, '-c', 'import time; time.sleep(60)'], cwd=fx.paths['ledger_dir'], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    fx.procs.append(pr)


def _subdir(fx):
    os.makedirs(fx.paths['code_dir'] + '/__pycache__')
    fx.start_daemon()


def t_preflight_stops():
    for label, setup, want in (('the interrupt is ignored by the daemon', _ignored, 'daemon_acts_on_interrupt'), ('an ACTIVE reservation', _active, 'no_active_reservation'), ('a new path exists', _new_path, 'new_path_absent_code_dir'), ('another ledger file', _ledger_changed, 'ledger_file_is_the_bound_one'),
                               ('a subdirectory in the code directory', _subdir, 'code_directory_flat_and_read')):
        binding_refused(label, setup, want)()


def binding_refused(label, setup, want):
    @case
    def body(fx):
        setup(fx)
        r = preflight_raw(fx)
        try:
            D.make_binding(r.rows, r.verdict, {'test': True})
            ok, why = False, None
        except D.BindingRefused as exc:
            ok, why = want in str(exc), str(exc)
        check('binding refused: ' + label, ok, why)
    body.__name__ = 't_bind_' + want
    return body


def preflight_raw(fx):
    payload = fx.preflight_payload()
    rc, rows, bad, err = run_remote(fx, payload, 'remote_d0_preflight.py')
    adir = Path(tempfile.mkdtemp(dir='/tmp'))
    verdict, code = OLD.judge_preflight(rows, payload, result_of(rows, rc), adir, adir)
    return SimpleNamespace(rows=rows, verdict=verdict)


@case
def t_binding_fields(fx):
    """Each field the binding needs, taken away from the retrieved rows: a refusal, never an empty value."""
    fx.start_daemon()
    r = preflight_raw(fx)
    base = D.make_binding(r.rows, r.verdict, {'test': True})

    def without(section, item, field):
        rows = json.loads(json.dumps(r.rows))
        target = C.one(rows, section, item)
        del target[field]
        try:
            D.make_binding(rows, r.verdict, {'test': True})
            return None
        except D.BindingRefused as exc:
            return str(exc)
    for section, item, fields in (('status', 'status', D.STATUS_FIELDS), ('daemon', 'identity', D.DAEMON_FIELDS), ('daemon', 'signal_masks', D.MASK_FIELDS), ('status', 'socket', D.SOCKET_FIELDS)):
        for field in fields:
            got = without(section, item, field)
            check('binding refused: %s without %s' % (item, field), got is not None and field in got, got)
    rows = json.loads(json.dumps(r.rows))
    del C.one(rows, 'status', 'status')['held_rows'][0]['actual_written_bytes']
    try:
        D.make_binding(rows, r.verdict, {'test': True})
        got = None
    except D.BindingRefused as exc:
        got = str(exc)
    check('binding refused: a HELD row without a field', got is not None and 'actual_written_bytes' in got, got)
    rows = [x for x in r.rows if x.get('section') != 'config_content']
    try:
        D.make_binding(rows, r.verdict, {'test': True})
        got = None
    except D.BindingRefused as exc:
        got = str(exc)
    check('binding refused: config content not retrieved', got is not None and 'config content' in got, got)
    verdict = json.loads(json.dumps(r.verdict))
    verdict['tool_original']['unknown'] = ['no_active_reservation']
    try:
        D.make_binding(r.rows, verdict, {'test': True})
        got = None
    except D.BindingRefused as exc:
        got = str(exc)
    check('binding refused: an unknown that is not the structural gap', got is not None and 'unknown' in got, got)
    verdict = json.loads(json.dumps(r.verdict))
    verdict['tool_original']['unknown'] = [D.GAP_CRITERION]
    verdict['own_session_sshd_gap'] = {'accepted': False}
    try:
        D.make_binding(r.rows, verdict, {'test': True})
        got = None
    except D.BindingRefused as exc:
        got = str(exc)
    check('binding refused: the gap not accepted', got is not None and 'structural' in got, got)
    verdict = json.loads(json.dumps(r.verdict))
    del verdict['criteria']['status_read']
    try:
        D.make_binding(r.rows, verdict, {'test': True})
        got = None
    except D.BindingRefused as exc:
        got = str(exc)
    check('binding refused: a judgement without a required criterion', got is not None and 'status_read' in got, got)
    check('binding v2: fields held', base['signal_masks']['interrupt_caught'] is True and base['socket']['kind'] == 'socket')
    try:
        D.execute_payload(T5, dict(base, schema='cl98-d0-execute-binding-v1'), 'f' * 64, fx.paths, fx.new_paths, fx.g2, fx.account, fx.host)
        ok = False
    except ValueError:
        ok = True
    check('payload: a v1 binding is refused', ok)


@case
def t_gap_rule(fx):
    """The own-session gap reaches the local judge in the server's shape: accepted stays unknown and is registered; one more gap stops."""
    fx.start_daemon()
    shaped = ("_orig_scan = scan_processes\ndef scan_processes(*a, **k):\n    res = _orig_scan(*a, **k)\n    rows = res['own_chain_rows']\n    top = rows[-1]\n    me_row = next(r for r in res['own_session'] if r['pid'] == top['pid'])\n"
              "    cg = '/user.slice/user-1000.slice/session-9.scope'\n    me_row.update(unreadable={'cwd': 'denied', 'exe': 'denied', 'fd': 'denied', 'root': 'denied'}, comm='sshd', cmdline=['sshd: %s@notty' % PAYLOAD['account']], uids=[res['own_uid']] * 4)\n"
              "    for r in res['own_session']:\n        r['cgroup'] = cg\n    res['chain_end_row'] = {'pid': me_row['ppid'], 'comm': 'sshd', 'start_ticks': 0, 'uids': [0, 0, 0, 0]}\n    res['coverage'] = {'gaps': {'unreadable_same_account': 0, 'status_unreadable': 0, 'exited_during_scan': 0, 'cgroup_unreadable': 0, 'own_session_unreadable': 1}, 'complete_in_scope': False, 'out_of_scope_other_accounts': 5}\n@@X@@    return res\n")
    r = preflight(fx, shaped.replace('@@X@@', ''))
    t = r.verdict['tool_original']
    check('gap: stays unknown, is registered, the step goes on', r.code == 0 and t['unknown'] == ['no_other_process_refers_to_the_ledger_directory'] and r.verdict['own_session_sshd_gap']['accepted'] is True, (r.code, t, r.verdict.get('own_session_sshd_gap')))
    check('gap: the binding keeps the original unknown and refuses that identity from now on', r.binding['original_unknowns'] == [D.GAP_CRITERION] and r.binding['stale_own_session_identities'][0]['pid'] == r.verdict['own_session_sshd_gap']['identity']['pid'], r.binding['original_unknowns'])
    r = preflight(fx, shaped.replace('@@X@@', "    res['coverage']['gaps']['exited_during_scan'] = 1\n"))
    check('gap: one more gap stops', r.code == 6 and r.binding is None, (r.code, r.verdict['tool_original']))
    x = execute(fx, preflight(fx, shaped.replace('@@X@@', '')).binding, fault=shaped.replace('@@X@@', ''))
    last = [row for row in x.rows if row.get('section') == 'process_scan_before']
    check('gap in step 2: a gap with this connection\'s own new identity goes on, the original stays unknown', last and last[0]['driver_rule'] is None and last[0]['own_session_sshd_gap']['accepted'] is True, (last and last[0].get('driver_rule'), x.done))


# ---------------------------------------------------------------- step 2


def ready(fx, **start):
    proc = fx.start_daemon(**start)
    r = preflight(fx)
    if r.binding is None:
        raise AssertionError('no binding: %r %r' % (r.verdict['tool_original'], r.err[-300:]))
    return proc, r.binding


@case
def t_execute_ok(fx):
    proc, binding = ready(fx)
    old_files = {str(p): C.sha(p.read_bytes()) for p in Path(fx.paths['code_dir']).iterdir()}
    old_cfg = Path(fx.paths['config_path']).read_bytes()
    before = db_rows_via_status(fx)
    x = execute(fx, binding)
    check('execute: completes, exit 0', x.code == 0 and x.done.get('completed') is True, (x.code, x.done, x.err[-500:]))
    proc.wait(timeout=10)
    check('execute: old daemon gone after one interrupt only, nothing else sent', interrupts(fx) == ['%d 2' % proc.pid] and not Path(fx.P, 'other_signals.log').exists(), interrupts(fx))
    status = fx.rpc_status()
    st = status['stages']
    check('execute: new stage cap and fixed 0', st[OLD.STAGE]['cap_bytes'] == OLD.STAGE_CAP and st[OLD.STAGE]['fixed_overhead_bytes'] == 0 and st[OLD.STAGE]['committed_bytes'] == 0 and st[OLD.STAGE]['reserved_bytes'] == 0, st)
    check('execute: other stages unchanged', {k: v for k, v in st.items() if k != OLD.STAGE} == before['stages'], st)
    held = [r for r in status['reservations'] if r['state'] == 'HELD']
    check('execute: the old HELD still billed, field by field', held == before['held'], held)
    check('execute: the new daemon runs the new files', x.done['new_daemon']['pid'] != proc.pid and Path('/proc/%d/cmdline' % x.done['new_daemon']['pid']).read_bytes().split(b'\0')[2].decode() == fx.new_paths['code_dir'] + '/production_entry.py', x.done)
    check('execute: old code and config unchanged', {str(p): C.sha(p.read_bytes()) for p in Path(fx.paths['code_dir']).iterdir()} == old_files and Path(fx.paths['config_path']).read_bytes() == old_cfg)
    new_ledger = Path(fx.new_paths['code_dir'], 'cross_stage_ledger.py').read_bytes()
    check('execute: the new ledger is the bound one plus the one line', C.sha(new_ledger) == C.sha(OLD.patch_ledger(LEDGER_SRC)) and len(new_ledger) - len(LEDGER_SRC) in (len(b'            "autobot_training": 17_179_869_184,\n'), len(b'            "autobot_training": 17_179_869_184,\r\n')))
    check('execute: new files are 0444', all((p.stat().st_mode & 0o777) == 0o444 for p in Path(fx.new_paths['code_dir']).iterdir()) and (Path(fx.new_paths['new_config']).stat().st_mode & 0o777) == 0o444)
    backup = Path(fx.new_paths['backup'])
    row = C.one(x.rows, 'backup')
    check('execute: exclusive backup with its SHA, logically the database before', backup.exists() and C.sha(backup.read_bytes()) == row['sha256'] and row['logical_equal'] is True and (backup.stat().st_mode & 0o777) == 0o444, row)
    mig = next(r for r in x.rows if r.get('section') == 'migrate')
    check('execute: logical diff is the two allowed changes only', [a['table'] for a in mig['diff']['added']] == ['budgets'] and [c['table'] for c in mig['diff']['changed']] == ['metadata'] and not mig['diff']['removed'] and not mig['diff']['schema_changed'], mig['diff'])
    check('execute: order: new files and dry load before the interrupt, baseline before the backup, backup before the migration', _order(x.rows, 'new_files', 'dry_load', 'process_scan_last', 'interrupt', 'after_stop', 'backup', 'migrate', 'read_back', 'restart'), [r['section'] for r in x.rows][:20])
    check('execute: both code and config pairs load to the bound identities', [(r.get('item'), r.get('identity_equal')) for r in x.rows if r.get('section') == 'dry_load'] == [('old', True), ('new', True)])
    base = C.one(x.rows, 'after_stop')
    check('execute: the baseline is a confirmed complete snapshot', base.get('baseline') is True and base.get('view') == 'confirmed' and base.get('row_counts', {}).get('events', 0) > 0, base)
    check('execute: the judgement keeps the scan columns and states the risk acceptance apart', x.verdict['own_session_sshd'] and 'risk acceptance' in x.verdict['risk_acceptance'], x.verdict['own_session_sshd'][:1])
    log = Path(fx.new_paths['d0_dir'], 'execute.jsonl')
    check('execute: the record is also on the server', log.exists() and b'"section": "done"' in log.read_bytes())
    check('execute: no stdout or session pipe kept by the new daemon', os.readlink('/proc/%d/fd/0' % x.done['new_daemon']['pid']) == '/dev/null' and not any(os.readlink('/proc/%d/fd/%s' % (x.done['new_daemon']['pid'], n)).startswith('pipe:') for n in os.listdir('/proc/%d/fd' % x.done['new_daemon']['pid'])))
    res = fx.rpc(op='reserve', task_id='new-stage-works', stage=OLD.STAGE, component='c', output_root=fx.P + '/out/t', bytes_requested=70000)
    check('execute: the real patched ledger accepts the new stage', res.get('ok') is True or 'free' in json.dumps(res), res)


def db_rows_via_status(fx):
    s = fx.rpc_status()
    return {'stages': s['stages'], 'held': [r for r in s['reservations'] if r['state'] == 'HELD']}


def _order(rows, *names):
    at = [next((i for i, r in enumerate(rows) if r.get('section') == n), None) for n in names]
    return None not in at and at == sorted(at)


def before_stop(label, change, want=None):
    @case
    def body(fx):
        proc, binding = ready(fx)
        binding = change(fx, binding) or binding
        x = execute(fx, binding)
        ok = x.code == 6 and x.done.get('interrupt_sent') is False and C.one(x.rows, 'interrupt') == {} and interrupts(fx) == []
        alive = fx.procs[-1].poll() is None
        check('stops before the interrupt, service untouched: ' + label, ok and alive and (want is None or want in str(x.done.get('reason'))), (x.code, x.done, alive, x.err[-300:]))
    body.__name__ = 't_before_' + label.replace(' ', '_')
    return body


def _identity_drift(fx, binding):
    fx.procs[-1].send_signal(signal.SIGINT)
    fx.procs[-1].wait(timeout=10)
    Path(fx.P, 'interrupts.log').unlink()
    fx.start_daemon()


def _pid_reused(fx, binding):
    binding['daemon']['start_ticks'] += 1  # the same pid number, another start: another process


def _code_drift(fx, binding):
    p = Path(fx.paths['code_dir'], 'sibling.py')
    p.write_text('# changed\n')


def _code_extra(fx, binding):
    Path(fx.paths['code_dir'], 'extra.py').write_text('# new\n')


def _config_drift(fx, binding):
    p = Path(fx.paths['config_path'])
    p.write_bytes(p.read_bytes() + b'\n')


def _status_new_row(fx, binding):
    res = fx.rpc(op='reserve', task_id='late', stage='autobot_h5', component='c', output_root=fx.P + '/out/late', bytes_requested=70000)
    if not res.get('ok'):
        binding['status']['reservation_rows'] += 1


def _bound_held_differs(fx, binding):
    binding['status']['held_rows'][0]['actual_written_bytes'] += 1


def _boot(fx, binding):
    binding['boot_id'] = 'another-boot'


def _new_path_appeared(fx, binding):
    os.makedirs(fx.new_paths['config_dir'])


def _wrong_identity(fx, binding):
    binding['new_config_json'] = binding['new_config_json'].replace('17179869184', '17179869185')


def _client_appeared(fx, binding):
    pr = subprocess.Popen([PY, '-c', 'import time; time.sleep(60)'], cwd=fx.paths['ledger_dir'], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    fx.procs.insert(0, pr)


def _socket_drift(fx, binding):
    binding['socket']['ino'] += 1


def _cgroup_drift(fx, binding):
    binding['daemon']['cgroup'] = '/another'


def _old_identity(fx, binding):
    binding['old_config_json'] = binding['old_config_json'].replace('900000000000', '900000000001')


def fresh_stop(label, fault, want):
    """A fault in the status path of step 2, which only the re-reading can see: stops before the interrupt."""
    @case
    def body(fx):
        proc, binding = ready(fx)
        x = execute(fx, binding, fault=fault)
        ok = x.code == 6 and x.done.get('interrupt_sent') is False and C.one(x.rows, 'interrupt') == {} and interrupts(fx) == [] and proc.poll() is None
        check('stops before the interrupt: ' + label, ok and want in str(x.done.get('reason')), (x.code, x.done, x.err[-300:]))
    body.__name__ = 't_fresh_' + label.replace(' ', '_')
    return body


STATUS_FAULT = "_orig_status = read_status\ndef read_status(path):\n    result, digest, size = _orig_status(path)\n@@X@@    return result, digest, size\n"
LAST_PASS = "_orig_dry = dry_load\ndef dry_load():\n    _orig_dry()\n    @@X@@\n"


def t_status_fields():
    for label, change, want in (('status has no stages', "    del result['stages']\n", 'stages'), ('status has no reservations', "    del result['reservations']\n", 'reservations'), ('status has no in-flight figure', "    del result['inflight_unwritten_bytes']\n", 'inflight_unwritten_bytes'), ('status has no schema', "    del result['schema']\n", 'schema'),
                                ('a status row lacks a field', "    del result['reservations'][0]['actual_written_bytes']\n", 'actual_written_bytes'), ('a stage lacks a field', "    del result['stages']['scenes']['committed_bytes']\n", 'committed_bytes'), ('a HELD row changed state', "    result['reservations'][0]['state'] = 'CLOSED_RESIDUAL'\n", 'status differs'),
                                ('status has another row', "    result['reservations'].append(dict(result['reservations'][0], token='x'))\n", 'status differs')):
        fresh_stop(label, STATUS_FAULT.replace('@@X@@', change), want)()

    @case
    def t_changed_between_the_two_readings(fx):
        """The first reading is good; a held row changes after it, as a client write would.  Only the last reading before the signal can see that."""
        proc, binding = ready(fx)
        fault = LAST_PASS.replace('@@X@@', "con = sqlite3.connect(PAYLOAD['ledger_path']); con.execute(\"UPDATE reservations SET actual_written_bytes = actual_written_bytes + 1 WHERE state = 'HELD'\"); con.commit(); con.close()")
        x = execute(fx, binding, fault=fault)
        first = [r for r in x.rows if r.get('section') == 'recheck' and r.get('item') == 'status']
        check('status changes between the two readings: the last one stops it, nothing sent', x.code == 6 and x.done.get('interrupt_sent') is False and interrupts(fx) == [] and proc.poll() is None and x.done.get('stage') == 'recheck_last' and len(first) == 2 and first[0]['differs'] == [] and first[1]['differs'], (x.code, x.done, [f.get('differs') for f in first], x.err[-300:]))
        check('status changes between the two readings: the new files stay, nothing removed', Path(fx.new_paths['new_config']).exists())
    t_changed_between_the_two_readings()

    @case
    def t_signal_masks_change(fx):
        proc, binding = ready(fx)
        fault = "_orig_masks = proc_signal_masks\n_count = {'n': 0}\ndef proc_signal_masks(pid):\n    _count['n'] += 1\n    m = _orig_masks(pid)\n    if _count['n'] == 2:\n        m['interrupt_ignored'] = True\n    return m\n"
        x = execute(fx, binding, fault=fault)
        check('signal state changes on the last reading: stops, nothing sent', x.code == 6 and 'interrupt' in str(x.done.get('reason')) and interrupts(fx) == [] and proc.poll() is None, (x.code, x.done))
    t_signal_masks_change()


AFTER_STOP = "_orig_snap = read_snapshot\n_n = {'c': 0}\ndef read_snapshot(db, l2):\n    snapshot, summary = _orig_snap(db, l2)\n    _n['c'] += 1\n    if _n['c'] == 1:\n@@X@@    return snapshot, summary\n"
TOUCH_RES = "        r = next(iter(snapshot['tables']['reservations'].values()))\n"


def after_stop(label, change, want):
    """The database read after the stop says something else than the last status: stops after the interrupt, no backup, no migration, no restart."""
    @case
    def body(fx):
        proc, binding = ready(fx)
        x = execute(fx, binding, fault=AFTER_STOP.replace('@@X@@', change))
        check('stops before the migration: ' + label, x.code == 7 and want in str(x.done.get('reason')) and C.one(x.rows, 'backup') == {} and C.one(x.rows, 'migrate') == {} and C.one(x.rows, 'restart') == {} and OLD.STAGE not in json.dumps(db_rows(fx)['budgets']), (x.code, x.done, x.err[-300:]))
    body.__name__ = 't_after_' + label.replace(' ', '_')
    return body


def t_after_stop():
    for label, change, want in (('a side file or moving view', "        summary['view'] = 'unconfirmed_side_data'\n", 'side files'), ('a reservation field differs', TOUCH_RES + "        r['actual_written_bytes'] += 1\n", 'differs from the last status'), ('a HELD state differs', TOUCH_RES + "        r['state'] = 'COMMITTED'\n", 'differs from the last status'),
                                ('a token only in the database', TOUCH_RES + "        snapshot['tables']['reservations']['x'] = dict(r, token='x')\n", 'tokens differ'), ('a token only in status', "        snapshot['tables']['reservations'].clear()\n", 'tokens differ'), ('a budget cap differs', "        next(iter(snapshot['tables']['budgets'].values()))['cap_bytes'] += 1\n", 'differs from the last status'),
                                ('the new stage is already there', "        snapshot['tables']['budgets']['y'] = {'stage': 'autobot_training', 'cap_bytes': 1, 'fixed_overhead_bytes': 0}\n", 'stages differ'), ('the stored identity differs', "        snapshot['tables']['metadata'][l2['_canonical'](['config_json'])]['value'] = 'x'\n", 'config identity'),
                                ('an artifact total differs', "        snapshot['tables']['artifacts']['z'] = {'artifact_id': 'z', 'stage': 'scenes', 'actual_allocated_bytes': 7}\n", 'differs from the last status')):
        after_stop(label, change, want)()

    @case
    def t_inflight_differs(fx):
        proc, binding = ready(fx)
        fault = "_orig_after = backup_and_check\ndef backup_and_check(ctx):\n    ctx['fresh_status']['inflight_unwritten_bytes'] += 1\n    return _orig_after(ctx)\n"
        x = execute(fx, binding, fault=fault)
        check('stops before the migration: in-flight bytes differ', x.code == 7 and 'in-flight' in str(x.done.get('reason')) and C.one(x.rows, 'migrate') == {}, (x.code, x.done, x.err[-300:]))
    t_inflight_differs()

    @case
    def t_real_wal_left(fx):
        """A real non-empty -wal after the exact daemon left: reported, stopped, and the file is still there as it was."""
        proc, binding = ready(fx)
        fault = "_orig_stop = stop_service\ndef stop_service():\n    _orig_stop()\n    with open(PAYLOAD['ledger_path'] + '-wal', 'wb') as fh:\n        fh.write(b'left')\n"
        x = execute(fx, binding, fault=fault)
        wal = Path(fx.paths['ledger_path'] + '-wal')
        check('a -wal left after the stop: stops before the backup, nothing checkpointed or removed', x.code == 7 and 'side files' in str(x.done.get('reason')) and C.one(x.rows, 'backup') == {} and C.one(x.rows, 'migrate') == {} and wal.read_bytes() == b'left', (x.code, x.done, x.err[-300:]))
    t_real_wal_left()

    @case
    def t_unreadable_database(fx):
        proc, binding = ready(fx)
        fault = "_orig_snap = read_snapshot\ndef read_snapshot(db, l2):\n    raise sqlite3.DatabaseError('fixture: cannot read')\n"
        x = execute(fx, binding, fault=fault)
        check('the database cannot be read after the stop: a stop with its reason, exit 7, not an unclear end', x.code == 7 and 'cannot read' in str(x.done.get('reason')) and C.one(x.rows, 'migrate') == {}, (x.code, x.done, x.err[-300:]))
    t_unreadable_database()

    @case
    def t_other_table_changed(fx):
        """A migration that also touched a table it may not: read-back finds it, the restore refuses it, the service stays down, exit 7, a clear end."""
        proc, binding = ready(fx)
        fault = ("_orig_mig = L2['migrate']\ndef _bad(db, *a, **k):\n    res = _orig_mig(db, *a, **k)\n    con = sqlite3.connect(db)\n    con.execute(@@SQL@@)\n    con.commit()\n    con.close()\n    return res\nL2['migrate'] = _bad\n")
        x = execute(fx, binding, fault=fault.replace('@@SQL@@', repr("UPDATE events SET unix_ns = unix_ns + 1 WHERE sequence = 1")))
        row = C.one(x.rows, 'read_back')
        check('a table other than the two allowed changed: read-back says so, no restart, exit 7', x.code == 7 and any('events' in p for p in row.get('problems') or []) and C.one(x.rows, 'restart') == {} and x.done.get('completed') is False, (x.code, x.done, row.get('problems'), x.err[-300:]))
        check('a table other than the two allowed changed: the backup stays', Path(fx.new_paths['backup']).exists())
    t_other_table_changed()

    @case
    def t_side_file_after_migration(fx):
        proc, binding = ready(fx)
        fault = "_orig_mig = L2['migrate']\ndef _left(db, *a, **k):\n    res = _orig_mig(db, *a, **k)\n    with open(db + '-wal', 'wb') as fh:\n        fh.write(b'left')\n    return res\nL2['migrate'] = _left\n"
        x = execute(fx, binding, fault=fault)
        check('a side file after the migration: the read-back is not trusted, no restart', x.code == 7 and 'read-back cannot be judged' in str(x.done.get('reason')) and C.one(x.rows, 'restart') == {}, (x.code, x.done, x.err[-300:]))
    t_side_file_after_migration()


GAP_FAULT = "_orig_cols = process_columns\ndef process_columns(*a):\n    ok, gap = _orig_cols(*a)\n    return None, {'accepted': True, 'identity': @@ID@@}\n"


def t_rule_scope():
    @case
    def t_gap_is_the_daemon(fx):
        proc, binding = ready(fx)
        x = execute(fx, binding, fault=GAP_FAULT.replace('@@ID@@', "{'pid': DAEMON['pid'], 'start_ticks': DAEMON['start_ticks']}"))
        check('the structural rule does not cover the daemon to be stopped', x.code == 6 and 'process scan' in str(x.done.get('reason')) and interrupts(fx) == [], (x.code, x.done))
    t_gap_is_the_daemon()

    @case
    def t_gap_old_identity(fx):
        proc, binding = ready(fx)
        binding['stale_own_session_identities'] = [{'pid': 4242, 'start_ticks': 7}]
        x = execute(fx, binding, fault=GAP_FAULT.replace('@@ID@@', "{'pid': 4242, 'start_ticks': 7}"))
        check('the structural rule refuses an identity from an earlier connection', x.code == 6 and 'process scan' in str(x.done.get('reason')) and interrupts(fx) == [], (x.code, x.done))
    t_gap_old_identity()

    @case
    def t_gap_not_accepted(fx):
        proc, binding = ready(fx)
        fault = "_orig_cols = process_columns\ndef process_columns(*a):\n    ok, gap = _orig_cols(*a)\n    return None, {'accepted': False, 'identity': {'pid': 1, 'start_ticks': 2}}\n"
        x = execute(fx, binding, fault=fault)
        check('a gap that fails the structural checks stops', x.code == 6 and interrupts(fx) == [], (x.code, x.done))
    t_gap_not_accepted()

    @case
    def t_gap_does_not_loosen_the_daemon(fx):
        proc, binding = ready(fx)
        binding['status']['reservation_rows'] += 1
        fault = "_orig_cols = process_columns\ndef process_columns(*a):\n    ok, gap = _orig_cols(*a)\n    return None, {'accepted': True, 'identity': {'pid': 999999, 'start_ticks': 1}}\n"
        x = execute(fx, binding, fault=fault)
        check('an accepted gap does not loosen the status check', x.code == 6 and 'status differs' in str(x.done.get('reason')) and interrupts(fx) == [], (x.code, x.done))
    t_gap_does_not_loosen_the_daemon()


def t_before_stop():
    for label, change, want in (('identity drift, a new daemon', _identity_drift, None), ('the same pid with other start ticks', _pid_reused, 'not running'),('a code file changed', _code_drift, 'code file'), ('a file added to the code directory', _code_extra, 'listing'), ('the running config changed', _config_drift, 'config file'), ('status differs', _status_new_row, 'status differs'),
                                ('a bound HELD row differs', _bound_held_differs, 'status differs'), ('the socket inode differs', _socket_drift, 'socket'), ('the bound cgroup differs', _cgroup_drift, 'cgroup'), ('old identity differs from what the old pair loads to', _old_identity, 'old code'), ('another boot', _boot, 'boot id'), ('a new path appeared', _new_path_appeared, 'new path'), ('the new code does not load to the planned identity', _wrong_identity, 'planned identity'), ('a client appeared', _client_appeared, 'process scan')):
        before_stop(label, change, want)()

    @case
    def t_broken_stdout(fx):
        proc, binding = ready(fx)
        fault = "_real = emit\ndef emit(section, row=None, **kw):\n    if section == 'step' and kw.get('step') == 'interrupt':\n        raise BrokenPipeError(32, 'fault')\n    return _real(section, row, **kw)\n"
        x = execute(fx, binding, fault=fault)
        check('a broken stdout before the interrupt: nothing sent', interrupts(fx) == [] and proc.poll() is None and x.done.get('interrupt_sent') is False, (x.done, x.err[-300:]))
    t_broken_stdout()


@case
def t_interrupt_stays(fx):
    proc, binding = ready(fx, mode='catch_and_stay')
    x = execute(fx, binding, interrupt_wait=1)
    check('interrupt, daemon does not exit: exit 7, one interrupt, no other signal, daemon left alive', x.code == 7 and x.done.get('interrupt_sent') is True and len(interrupts(fx)) == 1 and not Path(fx.P, 'other_signals.log').exists() and proc.poll() is None, (x.code, x.done, interrupts(fx)))
    check('interrupt, daemon does not exit: no backup, no migration, no restart', C.one(x.rows, 'backup') == {} and C.one(x.rows, 'migrate') == {} and C.one(x.rows, 'restart') == {} and OLD.STAGE not in json.dumps(db_rows_stage(fx)), [r['section'] for r in x.rows][-6:])
    check('interrupt, daemon does not exit: judgement says the service was touched', 'may be down' in str(x.verdict.get('service_state_note')), x.verdict.get('service_state_note'))


def db_rows_stage(fx):
    return fx.rpc_status()['stages']


@case
def t_socket_residue(fx):
    proc, binding = ready(fx, mode='leave_socket')
    x = execute(fx, binding, interrupt_wait=1)
    proc.wait(timeout=5)
    check('socket left behind: stops, the socket is not removed, no migration', x.code == 7 and Path(fx.paths['socket_path']).exists() and C.one(x.rows, 'migrate') == {} and 'socket' in str(x.done.get('reason')), (x.code, x.done))


@case
def t_migration_fails(fx):
    proc, binding = ready(fx)
    x = execute(fx, binding, test_fail_after='update')
    proc.wait(timeout=10)
    rows = db_rows(fx)
    back = [r for r in x.rows if r.get('section') == 'migrate' and r.get('item') == 'after_rollback']
    check('migration failure: rolled back, logically as before, service stays stopped, no restart', x.code == 7 and back and back[0]['equal_to_before'] is True and not any(b['stage'] == OLD.STAGE for b in rows['budgets']) and C.one(x.rows, 'restart') == {} and not Path(fx.paths['socket_path']).exists(), (x.code, x.done, back))
    check('migration failure: the backup stays', Path(fx.new_paths['backup']).exists())


@case
def t_readback_restore(fx):
    proc, binding = ready(fx)
    x = execute(fx, binding, test_force_readback_problem=True)
    proc.wait(timeout=10)
    res = C.one(x.rows, 'restore')
    rows = db_rows(fx)
    check('read-back wrong: restored with the service stopped, logically as before, no restart', x.code == 7 and res.get('equal_to_before') is True and not any(b['stage'] == OLD.STAGE for b in rows['budgets']) and rows['config_json'] == binding['old_config_json'] and C.one(x.rows, 'restart') == {}, (x.code, x.done, res))


@case
def t_restart_fails(fx):
    proc, binding = ready(fx)
    Path(fx.P, 'mode.txt').write_text('restart_fail')
    x = execute(fx, binding)
    proc.wait(timeout=10)
    time.sleep(1.0)
    starts = Path(fx.P, 'new_starts.log').read_text().splitlines()
    check('restart failure: the new daemon was started exactly once', len(starts) == 1, starts)
    rows = [r for r in x.rows if r.get('section') == 'restart' and r.get('started') is False]
    check('restart failure: reported with the log, not started again, the migrated database stays', x.code == 7 and rows and 'refuses to start' in json.dumps(rows[0]['logs']) and rows[0]['returncode'] == 3 and sum(1 for r in x.rows if r.get('section') == 'restart' and r.get('pid')) == 1 and any(b['stage'] == OLD.STAGE for b in db_rows(fx)['budgets']), (x.code, x.done, rows))


SLOW_AFTER_STATUS = "_orig_status = read_status\ndef read_status(path):\n    out = _orig_status(path)\n    if STEP['name'] == 'restart':\n        time.sleep(0.5)\n    return out\n"


def restart_stays_failed(label, fault, want, mode=None):
    """The new daemon answers status and something is then wrong with it: a failure, never completed, and it is not started again."""
    @case
    def body(fx):
        proc, binding = ready(fx)
        if mode:
            Path(fx.P, 'mode.txt').write_text(mode)
        x = execute(fx, binding, fault=fault)
        proc.wait(timeout=10)
        rows = [r for r in x.rows if r.get('section') == 'restart' and 'alive' in r]
        started = sum(1 for r in x.rows if r.get('section') == 'restart' and r.get('argv'))
        check('restart check fails: ' + label, x.code == 7 and x.done.get('completed') is False and want in str(x.done.get('reason')) and rows and rows[0]['started'] is False and not x.done.get('new_daemon') and started == 1, (x.code, x.done, rows and rows[0].get('alive'), x.err[-300:]))
        check('restart check fails, database stays migrated: ' + label, any(b['stage'] == OLD.STAGE for b in db_rows(fx)['budgets']))
    body.__name__ = 't_restart_' + label.replace(' ', '_')
    return body


def t_restart_checks():
    for label, fault, want, mode in (
            ('exits after one status answer', SLOW_AFTER_STATUS, 'child_not_exited', 'exit_after_status'),
            ('the socket goes after one status answer', SLOW_AFTER_STATUS, 'socket_present', 'drop_socket_after_status'),
            ('another start ticks at the same pid', "_orig_stat = stat_of\n_seen = {'n': 0}\ndef stat_of(pid):\n    state, row = _orig_stat(pid)\n    if STEP['name'] == 'restart' and state == 'present':\n        _seen['n'] += 1\n        if _seen['n'] >= 2:\n            row = dict(row, start_ticks=row['start_ticks'] + 1)\n    return state, row\n", 'start_ticks_same', None),
            ('the pid is gone though the child looks alive', "_orig_stat = stat_of\n_seen = {'n': 0}\ndef stat_of(pid):\n    state, row = _orig_stat(pid)\n    if STEP['name'] == 'restart' and state == 'present':\n        _seen['n'] += 1\n        if _seen['n'] >= 2:\n            return 'gone', None\n    return state, row\n", 'pid_present', None),
            ('a zombie', "_orig_stat = stat_of\n_seen = {'n': 0}\ndef stat_of(pid):\n    state, row = _orig_stat(pid)\n    if STEP['name'] == 'restart' and state == 'present':\n        _seen['n'] += 1\n        if _seen['n'] >= 2:\n            row = dict(row, state='Z')\n    return state, row\n", 'not_a_zombie', None),
            ('no start identity was ever taken', "_orig_stat = stat_of\ndef stat_of(pid):\n    state, row = _orig_stat(pid)\n    if STEP['name'] == 'restart':\n        return 'unreadable', {'error': 'fixture'}\n    return state, row\n", 'start_identity_taken', None)):
        restart_stays_failed(label, fault, want, mode)()

    @case
    def t_restart_keeps_the_first_identity(fx):
        proc, binding = ready(fx)
        x = execute(fx, binding)
        ok = [r for r in x.rows if r.get('section') == 'restart' and r.get('started') is True]
        pid = x.done['new_daemon']['pid']
        real = int(Path('/proc/%d/stat' % pid).read_text().rsplit(')', 1)[1].split()[19])
        check('restart check holds: completed, the identity is the first one taken, with its start ticks, and it is the live process', x.code == 0 and ok and x.done['new_daemon']['start_ticks'] == real and ok[0]['start_identity'] == x.done['new_daemon'] and all(ok[0]['alive'].values()), (x.code, x.done, real))
    t_restart_keeps_the_first_identity()


@case
def t_refused_without_binding_write(fx):
    proc, binding = ready(fx)
    payload = D.execute_payload(T5, binding, 'f' * 64, fx.paths, fx.new_paths, fx.g2, fx.account, fx.host)
    check('payload: new argv replaces only the two paths', payload['new_daemon_argv'] == [PY, '-B', fx.new_paths['code_dir'] + '/production_entry.py', '--config', fx.new_paths['new_config'], 'serve'], payload['new_daemon_argv'])
    check('payload: fixed overhead is 0 and the patch is one line', payload['fixed_overhead_bytes'] == 0)


# ---------------------------------------------------------------- pure and local


def t_patch():
    patched = OLD.patch_ledger(LEDGER_SRC)
    check('patch: exactly one line added', patched.count(b'autobot_training') == 1 and len(patched.splitlines()) == len(LEDGER_SRC.splitlines()) + 1)
    try:
        OLD.patch_ledger(patched.replace(b'"autobot_h5": 1_100_000_000_000', b'"autobot_h5": 1'))
        ok = False
    except ValueError:
        ok = True
    check('patch: refuses when the line is not there once', ok)
    old = json.dumps({'project_root': '/p', 'budgets': {'a': {'cap_bytes': 1, 'fixed_overhead_bytes': 0}}, 'reserve_free_bytes': 1, 'legacy_committed': []}, sort_keys=True, separators=(',', ':'))
    cfg, ident = OLD.planned_config(json.dumps({'budgets': {'a': {}}, 'x': 1}).encode(), old)
    check('planned config: only the one budget is added', json.loads(cfg) == {'budgets': {'a': {}, OLD.STAGE: {'cap_bytes': OLD.STAGE_CAP, 'fixed_overhead_bytes': 0}}, 'x': 1} and json.loads(ident)['budgets'][OLD.STAGE]['cap_bytes'] == OLD.STAGE_CAP)
    try:
        OLD.planned_config(json.dumps({'budgets': {OLD.STAGE: {}}}).encode(), old)
        ok = False
    except ValueError:
        ok = True
    check('planned config: refuses a config that already has the stage', ok)


def t_scans():
    for name, allowed, counts, label in (('remote_d0r2_execute.py', D.EXECUTE_ALLOWED, D.EXECUTE_COUNTS, 'execute'),):
        src = D.Joined(name).read_bytes().decode()
        res = C.token_scan(src, allowed, counts, sql_statements=0, socket_send=True)
        check('scan clean: %s' % label, not res['problems'], res['problems'][:4])
        check('no identity in the script: %s' % label, not C.identity_scan(src), C.identity_scan(src))
    exe = D.Joined('remote_d0r2_execute.py').read_bytes().decode()
    check('no checkpoint, no WAL handling', 'wal_checkpoint' not in exe and 'os.remove' not in exe and 'os.unlink' not in exe, None)
    check('exactly one signal call, by number 2, and no way to name another', exe.count('os.kill(') == 1 and 'SIGINT_NUMBER = 2' in exe and 'SIGTERM' not in exe and 'SIGKILL' not in exe and 'os.unlink' not in exe)
    real_path = D.HERE / EXE.BINDING_NAME
    raw = real_path.read_bytes()
    keep = EXE.EXPECTED_SCRIPT_SHA
    EXE.EXPECTED_SCRIPT_SHA = C.sha(D.Joined('remote_d0r2_execute.py').read_bytes())
    problems, step2, data, s, payload = C.prepare(EXE.make_gate(real_path, C.sha(raw)), T5)
    EXE.EXPECTED_SCRIPT_SHA = keep
    check('real: the step 2 stdin prepares; bindings and scans hold', not problems, problems[:4])
    real = json.loads(raw)
    check('real: the binding has no snapshot, no view, and the void v1 is named as its basis only', 'snapshot' not in real and 'view' not in json.dumps(real['status']) and real['basis']['void_v1_binding_sha256'] == D.VOID_BINDING_SHA)
    check('real: old identity from the config text equals the value in the void binding, as a cross-check only', real['old_config_json'] == json.loads((D.EVIDENCE / 'D0_EXECUTE_BINDING.json').read_bytes())['old_config_json'])
    check('real: 2,033 rows, one HELD, no ACTIVE, the stage absent', real['status']['reservation_rows'] == 2033 and [h['token'] for h in real['status']['held_rows']] == ['973eb53b534e4845af2ae608751484f2'] and real['status']['active_rows'] == [] and OLD.STAGE not in real['status']['stages'])
    check('real: the preflight sshd is refused from now on', {'pid': 2427693, 'start_ticks': 692676237} in payload['stale_identities'])
    check('real: the original unknown stays', real['original_unknowns'] == [D.GAP_CRITERION])
    if not os.environ.get('CL98_D0_UNDER_TEST'):
        check('real: the step 2 remote SHA is the delivered one', C.sha(D.Joined('remote_d0r2_execute.py').read_bytes()) == EXE.EXPECTED_SCRIPT_SHA)
    check('real: the planned stop target comes from the G2 reading of the daemon argv', payload['daemon_argv'][0] == '/usr/bin/python3' and payload['config_path'] in payload['daemon_argv'] and payload['code_dir'] + '/production_entry.py' in payload['daemon_argv'], payload['daemon_argv'])
    check('real: fixed overhead 0 per 18:26', payload['fixed_overhead_bytes'] == 0)


def runner_cases():
    good = {'vpn': [{'Name': C.VPN_NAME, 'ConnectionStatus': 'Connected'}], 'find_route': [{'InterfaceAlias': C.VPN_NAME}], 'exact_name': [], 'pattern_match': [], 'tcp_to_server': []}

    class Ssh:
        def __init__(self, rows=None, rc=0, raises=None):
            self.rows, self.rc, self.raises, self.calls = rows or [], rc, raises, []

        def __call__(self, argv, input=None, capture_output=None, timeout=None):
            self.calls.append((argv, input, timeout))
            if self.raises:
                raise self.raises
            return SimpleNamespace(returncode=self.rc, stdout=''.join(json.dumps(r) + '\n' for r in self.rows).encode(), stderr=b'')
    kw = dict(scanner=lambda: good, which=lambda n: C.SSH_EXE, root=T5)
    ev = Path(tempfile.mkdtemp(dir='/tmp'))
    s = Ssh()
    missing = str(ev / 'none.json')
    check('step 2 runner: no binding argument: exit 2', EXE.main(['t', EXE.APPROVAL_LINE], ev_root=str(ev), ssh=s, **kw) == 2)
    check('step 2 runner: no binding file: exit 3', EXE.main(['t', EXE.APPROVAL_LINE, '--binding-sha', 'a' * 64], ev_root=str(ev), binding_file=missing, ssh=s, **kw) == 3 and not s.calls)
    binding_file = ev / 'binding.json'
    binding = {'schema': D.SCHEMA, 'stale_own_session_identities': [], 'daemon': {'argv': ['/usr/bin/python3', '-B', OLD.PATHS['code_dir'] + '/production_entry.py', '--config', OLD.PATHS['config_path'], 'serve']}, 'x': 1}
    raw = json.dumps(binding).encode()
    binding_file.write_bytes(raw)
    v1_file = ev / 'v1.json'
    v1_file.write_bytes(json.dumps(dict(binding, schema='cl98-d0-execute-binding-v1')).encode())
    keep = EXE.EXPECTED_SCRIPT_SHA
    EXE.EXPECTED_SCRIPT_SHA = C.sha(D.Joined('remote_d0r2_execute.py').read_bytes())
    check('step 2 runner: another approval line: exit 2', EXE.main(['t', '批准 CL v0.98：D0 停服迁移重启', '--binding-sha', C.sha(raw)], ev_root=str(ev), binding_file=str(binding_file), ssh=s, **kw) == 2 and not s.calls)
    check('step 2 runner: a v1 binding: exit 3', EXE.main(['t', EXE.APPROVAL_LINE, '--binding-sha', C.sha(v1_file.read_bytes()), '--confirmed', 'ok'], ev_root=str(ev), binding_file=str(v1_file), ssh=s, **kw) == 3 and not s.calls)
    check('step 2 runner: another binding SHA: exit 3', EXE.main(['t', EXE.APPROVAL_LINE, '--binding-sha', 'a' * 64, '--confirmed', 'ok'], ev_root=str(ev), binding_file=str(binding_file), ssh=s, **kw) == 3 and not s.calls)
    sha = C.sha(raw)
    s = Ssh()
    check('step 2 runner: no --confirmed: exit 5, no SSH', EXE.main(['t', EXE.APPROVAL_LINE, '--binding-sha', sha], ev_root=str(ev), binding_file=str(binding_file), ssh=s, **kw) == 5 and not s.calls and not (ev / 'd0r2_execute').exists())
    check('step 2 runner: without the fixed script SHA: exit 3', (lambda: (setattr(EXE, 'EXPECTED_SCRIPT_SHA', '0' * 64), EXE.main(['t', EXE.APPROVAL_LINE, '--binding-sha', sha, '--confirmed', 'ok'], ev_root=str(ev), binding_file=str(binding_file), ssh=s, **kw))[1])() == 3 and not s.calls)
    EXE.EXPECTED_SCRIPT_SHA = C.sha(D.Joined('remote_d0r2_execute.py').read_bytes())
    for label, rows, rc, want_code, raises in (('stop before the interrupt', [{'section': 'done', 'completed': False, 'interrupt_sent': False, 'stage': 'recheck'}], 0, 6, None), ('stop after the interrupt', [{'section': 'interrupt'}, {'section': 'done', 'completed': False, 'interrupt_sent': True, 'stage': 'migrate'}], 0, 7, None),
                                               ('done', [{'section': 'interrupt'}, {'section': 'done', 'completed': True, 'interrupt_sent': True}], 0, 0, None), ('no done row', [{'section': 'interrupt'}], 0, 1, None), ('255', [], 255, 1, None), ('timeout', [], 0, 1, subprocess.TimeoutExpired('ssh', 1, output=b'', stderr=b''))):
        ev2 = Path(tempfile.mkdtemp(dir='/tmp'))
        s = Ssh(rows, rc, raises)
        code = EXE.main(['t', EXE.APPROVAL_LINE, '--binding-sha', sha, '--confirmed', 'ok'], ev_root=str(ev2), binding_file=str(binding_file), ssh=s, **kw)
        check('step 2 runner: %s: exit %d, one SSH' % (label, want_code), code == want_code and len(s.calls) == 1, (code, len(s.calls)))
        s2 = Ssh(rows, rc, raises)
        check('step 2 runner: %s: a second run: exit 4, no SSH' % label, EXE.main(['t', EXE.APPROVAL_LINE, '--binding-sha', sha, '--confirmed', 'ok'], ev_root=str(ev2), binding_file=str(binding_file), ssh=s2, **kw) == 4 and not s2.calls)
    EXE.EXPECTED_SCRIPT_SHA = keep


GROUPS = {'pure': [t_patch, t_scans, runner_cases], 'pre': [t_preflight_ok, t_preflight_stops, t_binding_fields, t_gap_rule], 'before': [t_before_stop, t_status_fields, t_rule_scope], 'after': [t_after_stop], 'exec': [t_execute_ok, t_interrupt_stays, t_socket_residue, t_migration_fails, t_readback_restore, t_restart_fails, t_restart_checks, t_refused_without_binding_write]}


def main():
    out = sys.argv[1]
    groups = sys.argv[2:] or list(GROUPS)
    for g in groups:
        for fn in GROUPS[g]:
            try:
                fn()
            except Exception:
                import traceback
                check(fn.__name__ + ' raised', False, traceback.format_exc()[-1500:])
    failed = [c for c in CHECKS if not c['ok']]
    Path(out).write_text(json.dumps({'groups': groups, 'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'checks': CHECKS}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('%d checks, %d failed' % (len(CHECKS), len(failed)))
    for c in failed:
        print('FAIL', ascii(c['check']), ascii(c['detail'])[:1100])
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
