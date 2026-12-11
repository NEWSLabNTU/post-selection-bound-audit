"""CL v0.96 fix1 fixture tests of remote_g2_preflight_fix1.py and of the runner's judge() / four_gates(), on a SYNTHETIC tree.  Run on Linux
(WSL), stdlib only, inside the private tmpfs:  tests/wsl_private_tmpfs.sh python3 -B -I tests/test_remote_g2_fix1.py <out-json> [<wal-json>]
The payload is the runner's own schema pointed at the fixture; the script is compiled from runner.stdin_bytes(), exactly what SSH
would send.  Faults are injected by a hooked open / ProcFS stand-ins; a sys.addaudithook log records every open and exec."""
import builtins
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import shutil
import socket
import sqlite3
import stat
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
T5 = HERE.parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
if os.environ.get('CL96_RUNNER_UNDER_TEST'):  # mutation_check.py: a weakened copy; the real file is not changed
    _spec = importlib.util.spec_from_file_location('run_g2_preflight', os.environ['CL96_RUNNER_UNDER_TEST'])
    RUN = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(RUN)
else:
    import run_g2_preflight_fix1 as RUN  # noqa: E402
RUN.REMOTE_SCRIPT = Path(os.environ.get('CL96_REMOTE_UNDER_TEST') or HERE / 'remote_g2_preflight_fix1.py')

CROSS = T5.parent / 'task-4' / 'task_C_v1_2' / 'code' / 'cross_stage_ledger.py'
CHECKS = []
AUDIT = {'on': False, 'events': []}
SENT = b'SENTINEL_MUST_NOT_APPEAR_'
ORDER = ['nvidia_smi', 'binding', 'identity_time', 'background_start', 'base_config', 'history_files', 'tree_before', 'process_scan', 'ledger_status',
         'isolation_ledgers', 'free_bytes', 'acceptance_dirs', 'code_files', 'bound_inputs', 'reference_read', 'h5_long_read', 'tree_after', 'background_end', 'done']
WAL_RESULTS = {}
TOKEN = 'ab' * 16
FLOOR = 4000000000000
SB = RUN.load_shared_budget(T5 / RUN.SHARED_BUDGET_REL)
RUN.ACCOUNT, RUN.HOSTNAME = __import__('pwd').getpwuid(os.getuid()).pw_name, socket.gethostname()  # the fixture machine stands in for the server


class BigDisk:
    """A tmpfs has no 4 TB: statvfs is replaced in process (a synthetic reading); the end-to-end case below keeps the real one."""
    f_bavail, f_frsize, f_bfree = 3 * 10 ** 9, 4096, 3 * 10 ** 9


def audit_hook(event, args):
    if AUDIT['on'] and event in ('open', 'subprocess.Popen', 'sqlite3.connect', 'socket.connect'):
        AUDIT['events'].append((event, str(args[0] if event != 'socket.connect' else args[1]), str(args[1]) if event == 'open' else None, args[2] if event == 'open' else None))


sys.addaudithook(audit_hook)


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else detail})


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load_cross():
    spec = importlib.util.spec_from_file_location('cross_stage_ledger_bound', str(CROSS))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


C = load_cross()


class Fx:
    """One synthetic project tree plus a payload for it.  All data here is synthetic."""

    def __init__(self, base, h5_bytes=3 * 1024 * 1024 + 17):
        self.base = Path(base)
        self.P = str(self.base / 'proj')
        self.ctrl = self.P + '/runtime/ctl'
        self.code = self.P + '/code/v41'
        self.cdir = self.P + '/code/c'
        self.uni = self.P + '/iso_src'
        self.iso = self.P + '/isolation'
        self.batch = 'train-s02-batch-0001'
        self.out = self.P + '/data/h5/' + self.batch + '-autobot-full'
        self.sock = self.P + '/runtime/s.sock'
        for d in (self.ctrl + '/acceptance', self.code + '/ruling', self.cdir, self.uni + '/unitraj/datasets', self.iso + '/a/b', self.out, self.P + '/inputs', self.P + '/runtime/b6/autobot_sample'):
            os.makedirs(d)
        self.h5_data = (SENT + b'x' * 977) * (h5_bytes // (len(SENT) + 977) + 1)
        self.h5_data = self.h5_data[:h5_bytes]
        Path(self.out, '0.h5').write_bytes(self.h5_data)
        self.h5_sha = sha(self.h5_data)
        plan = json.dumps({'batches': [{'target_artifact': {'format': 'native_h5', 'path': self.out + '/0.h5', 'sha256': self.h5_sha}}], 'mode': 'x'}).encode()
        Path(self.out, 'checker_plan.json').write_bytes(plan)
        for n, b in (('file_list.pkl', SENT + b'p'), ('provenance.jsonl', SENT + b'q'), ('full_sample.json', b'{}'), ('identities.json', b'{}'), ('native.log', b'n'), ('receipt_like.txt', b'r')):
            Path(self.out, n).write_bytes(b)
        self.code_files = []
        for n in ('serial_driver.py', 'shared_budget.py', 'd_parent.py', 'x1.py', 'x2.py'):
            self._code(self.code, n, 'code_dir')
        for n in ('ruling/a.md', 'ruling/b.json'):
            self._code(self.code, n, 'code_dir')
        self._code(self.uni, 'unitraj/datasets/common_utils.py', 'unitraj_root')
        self._code(self.cdir, 'cross_stage_ledger.py', 'c_dir')
        self.bound_inputs = [{'path': self.out + '/identities.json', 'rel': 'identities.json', 'sha256': sha(b'{}'), 'group': 'identities'}]
        for n in ('scene_manifest', 'start_tokens', 'a_targets', 'dataset_mapping', 'a_ego_exclusions'):
            data = ('synthetic %s' % n).encode()
            Path(self.P, 'inputs', n).write_bytes(data)
            self.bound_inputs.append({'path': self.P + '/inputs/' + n, 'rel': n, 'sha256': sha(data), 'group': 'batch_input'})
        old = self.ctrl + '/acceptance/ACCEPTANCE_' + 'ef' * 16 + '.json'
        Path(old).write_bytes(b'{"old": 1}')
        self.bound_inputs.append({'path': old, 'rel': 'acceptance_record_0008', 'sha256': sha(b'{"old": 1}'), 'group': 'acceptance_existing'})
        self.reference = {}
        for key, name, data in (('h5', '0.h5', SENT + b'ref-h5' * 4000), ('file_list', 'file_list.pkl', SENT + b'ref-pkl')):
            path = self.P + '/runtime/b6/autobot_sample/' + name
            Path(path).write_bytes(data)
            self.reference[key] = {'path': path, 'sha256': sha(data), 'bytes': len(data), 'bytes_source': 'synthetic'}
        self.freeze_tree()
        self.cfg_doc = {'endpoint': {'kind': 'unix', 'path': self.sock}, 'external_inflight_bytes': 1000, 'project_root': self.P, 'control_dir': self.ctrl, 'code_dir': self.code,
                        'python': '/synthetic/python', 'acceptance': [{'batch_id': 'train-s02-batch-0008'}]}
        self.write_cfg()
        self.ledger_db(self.iso + '/a/b/snap.sqlite3', [('ACTIVE', 500, 100), ('HELD', 200, 50), ('CLOSED_RESIDUAL', 999, 999)])
        self.ledger_db(self.iso + '/a/other.sqlite', [])
        self.plain_db(self.iso + '/a/test.sqlite3')
        con = sqlite3.connect(self.iso + '/a/walmode.sqlite3')  # WAL mode: an open without immutable=1 would create -wal / -shm here
        con.execute('PRAGMA journal_mode=WAL')
        con.execute('CREATE TABLE other (x INT)')
        con.commit()
        con.close()
        self.status = {'schema': 's', 'stages': {'autobot_h5': {'cap_bytes': 10 ** 12, 'committed_bytes': 5 * 10 ** 9, 'fixed_overhead_bytes': 4096, 'reserved_bytes': 300},
                                                 'other': {'cap_bytes': 10 ** 9, 'committed_bytes': 0, 'fixed_overhead_bytes': 0, 'reserved_bytes': 0}},
                       'current_free_bytes': 1, 'inflight_unwritten_bytes': 100, 'reserve_free_bytes': FLOOR,
                       'reservations': [{'token': TOKEN, 'task_id': 'task-1', 'stage': 'autobot_h5', 'component': 'c', 'output_root': self.out, 'reserved_bytes': 777, 'actual_written_bytes': 700, 'state': 'CLOSED_RESIDUAL'},
                                        {'token': 'cd' * 16, 'task_id': 't2', 'stage': 'autobot_h5', 'component': 'c', 'output_root': self.P + '/o2', 'reserved_bytes': 300, 'actual_written_bytes': 200, 'state': 'ACTIVE'}]}
        self.write_receipt()

    def _code(self, base, rel, group):
        data = ('# synthetic %s\n' % rel).encode()
        p = Path(base, rel)
        p.write_bytes(data)
        if group == 'code_dir':
            p.chmod(0o444)
        self.code_files.append({'path': base + '/' + rel, 'rel': rel, 'sha256': sha(data), 'group': group})

    def freeze_tree(self):
        self.tree = C._tree_state(Path(self.out))

    def write_cfg(self):
        self.cfg_raw = json.dumps(self.cfg_doc).encode()
        Path(self.ctrl, 'serial_config.json').write_bytes(self.cfg_raw)

    def write_receipt(self):
        self.rdir = self.ctrl + '/' + self.batch + '/run-1'
        os.makedirs(self.rdir, exist_ok=True)
        doc = {'steps': [{'step': 'other'}, {'step': 'close_held', 'result': {'token': TOKEN, 'state': 'CLOSED_RESIDUAL', 'files_modified_or_deleted': False, 'committed_residual_bytes': 700,
                                                                               'worker_exit_proof': {'mode': 'PID_START_IDENTITY_EXITED'}, 'residual': dict(self.tree)}}]}
        self.receipt_raw = json.dumps(doc).encode()
        Path(self.rdir, 'BATCH_RECEIPT.json').write_bytes(self.receipt_raw)

    def ledger_db(self, path, rows):
        con = sqlite3.connect(path)
        con.execute('CREATE TABLE reservations (reserved_bytes INT, actual_written_bytes INT, state TEXT)')
        for state, res, act in rows:
            con.execute('INSERT INTO reservations VALUES (?,?,?)', (res, act, state))
        con.commit()
        con.close()

    def plain_db(self, path):
        con = sqlite3.connect(path)
        con.execute('CREATE TABLE other (x INT)')
        con.commit()
        con.close()

    def payload(self, **over):
        a1 = {'batch_id': self.batch, 'close_receipt': {'path': self.rdir + '/BATCH_RECEIPT.json', 'sha256': sha(self.receipt_raw)},
              'expected_tree_state_sha256': self.tree['tree_state_sha256'], 'output_root': self.out, 'token': TOKEN}
        p = {'tool_version': 't', 'candidate': {'label': '候选值，未部署', 'sha256': '0' * 64, 'base_sha256': sha(self.cfg_raw), 'structural_difference': ['$.acceptance[1]'], 'acceptance_1': a1},
             'batch': {'batch_id': self.batch, 'token': TOKEN, 'output_root': self.out, 'close_receipt': a1['close_receipt'], 'expected_tree_state_sha256': a1['expected_tree_state_sha256'], 'task_id': 'task-1'},
             'base_config': {'path': self.ctrl + '/serial_config.json', 'sha256': sha(self.cfg_raw), 'acceptance_batch_ids': ['train-s02-batch-0008']},
             'checker_plan': {'name': 'checker_plan.json', 'sha256': sha(Path(self.out, 'checker_plan.json').read_bytes()), 'target_sha256': self.h5_sha},
             'h5': {'name': '0.h5', 'bytes': len(self.h5_data)}, 'provenance': {'name': 'provenance.jsonl', 'bytes': os.path.getsize(self.out + '/provenance.jsonl')},
             'bound_inputs': self.bound_inputs, 'reference': self.reference,
             'project_root': self.P, 'control_dir': self.ctrl, 'code_dir': self.code, 'endpoint': {'kind': 'unix', 'path': self.sock}, 'code_files': self.code_files,
             'isolation_root': self.iso, 'target_roots': [self.P + '/data/h5', self.ctrl, self.code, self.iso], 'ledger_daemon_argv': ['/never/python', 'serve'], 'watch_names': ['serial_driver.py', 'supervisor.py']}
        p.update(over)
        return p


def compile_stdin(payload):
    stdin = RUN.stdin_bytes(payload, RUN.REMOTE_SCRIPT.read_bytes())
    ns = {'__name__': 'remote_under_test', '__file__': 'stdin'}
    exec(compile(stdin, 'stdin', 'exec'), ns)
    return ns


def ledger_server(path, response, raw=None):
    srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    srv.bind(path)
    srv.listen(1)
    got = {}

    def serve():
        conn, _ = srv.accept()
        got['request'] = conn.makefile('rb').readline()
        conn.sendall(raw if raw is not None else json.dumps(response).encode() + b'\n')
        conn.close()
        srv.close()
    threading.Thread(target=serve, daemon=True).start()
    return got


def fake_bin(base, smi_rc=0):
    bindir = Path(base, 'bin')
    bindir.mkdir(exist_ok=True)
    for name in ('nvidia-smi', 'date', 'oomctl', 'systemctl'):
        p = bindir / name
        p.write_text('#!/bin/sh\necho fake-%s\nexit %d\n' % (name, smi_rc))
        p.chmod(0o755)
    return str(bindir)


def snapshot(root):
    rows = []
    for base, dirs, files in os.walk(root):
        for n in sorted(dirs) + sorted(files):
            full = os.path.join(base, n)
            s = os.lstat(full)
            if not stat.S_ISSOCK(s.st_mode):
                rows.append((os.path.relpath(full, root), stat.S_IFMT(s.st_mode), s.st_size, s.st_mtime_ns, s.st_mode))
    return sorted(rows)


class Scenario:
    """Run main() in process with the fixture's payload; collect rows, audit, verdict."""

    def __init__(self, fx, payload=None, server=True, status=None, raw=None, ns_hook=None, free_hook=None):
        self.fx = fx
        self.payload = payload or fx.payload()
        self.ns = compile_stdin(self.payload)
        if ns_hook:
            ns_hook(self.ns)
        old_path = os.environ['PATH']
        os.environ['PATH'] = fake_bin(fx.base) + ':' + old_path
        got = ledger_server(fx.sock, status if status is not None else {'ok': True, 'result': fx.status}, raw) if server else None
        before = snapshot(fx.P)
        buf = io.StringIO()
        AUDIT['events'] = []
        AUDIT['on'] = True
        real_statvfs = os.statvfs
        os.statvfs = free_hook if free_hook is not None else (lambda path: BigDisk)
        try:
            with contextlib.redirect_stdout(buf):
                self.ns['main']()
        finally:
            os.statvfs = real_statvfs
            AUDIT['on'] = False
            os.environ['PATH'] = old_path
        self.audit = list(AUDIT['events'])
        self.request = (got or {}).get('request')
        if server and os.path.lexists(fx.sock) and not got:
            pass
        self.out = buf.getvalue()
        self.rows = [json.loads(l) for l in self.out.splitlines()]
        self.tree_unchanged = before == snapshot(fx.P)
        self.verdict = RUN.judge(self.rows, self.payload, SB)
        self.crit = {c['criterion']: c['ok'] for c in self.verdict['criteria']}
        if os.path.lexists(fx.sock):
            os.unlink(fx.sock)

    def row(self, section, item=None):
        found = [r for r in self.rows if r['section'] == section and (item is None or r.get('item') == item)]
        return found[-1] if found else {}

    def common(self, label):
        sections = []
        for r in self.rows:
            if r['section'] not in sections and r['section'] != 'h5_long_read_progress':
                sections.append(r['section'])
        check('%s: sections in order, last row done' % label, sections == ORDER and self.rows[-1]['section'] == 'done', sections)
        check('%s: fixture tree unchanged, no file created' % label, self.tree_unchanged)
        check('%s: no synthetic H5 / pkl / provenance content in the output' % label, SENT.decode() not in self.out)
        writes = [e for e in self.audit if e[0] == 'open' and isinstance(e[3], int) and e[3] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND)]
        writes = [e for e in writes if not e[1].startswith('/dev/')]
        check('%s: audit shows no open for writing' % label, not writes, writes)
        never = [e for e in self.audit if e[0] == 'open' and e[1] in (self.fx.out + '/file_list.pkl', self.fx.out + '/provenance.jsonl')]
        check('%s: file_list.pkl and provenance.jsonl never opened' % label, not never, never)
        procs = sorted({e[1] for e in self.audit if e[0] == 'subprocess.Popen'})
        check('%s: only whitelisted commands' % label, all(os.path.basename(p) in ('nvidia-smi', 'date', 'oomctl', 'systemctl') for p in procs), procs)
        check('%s: no -wal / -shm created by the isolation read' % label, not [p for p, _, _, _, _ in snapshot(self.fx.iso) if p.endswith(('-wal', '-shm'))])
        for r in self.rows:
            if r['section'] == 'h5_long_read' and r.get('sha256') is not None and r.get('item') == '0.h5':
                check('%s: a published 0.h5 SHA read exactly the bound bytes' % label, r['bytes_read'] == self.payload['h5']['bytes'] and r['complete'] is True, r)


def new_fx(**kw):
    return Fx(tempfile.mkdtemp(dir=os.environ.get('TMPDIR', '/tmp')), **kw)


def done(fx):
    subprocess.run(['chmod', '-R', 'u+rwx', str(fx.base)], check=False)
    shutil.rmtree(fx.base, ignore_errors=True)


# ---------------------------------------------------------------- 0.h5 fault injection

class HookFile:
    """Stands in for the opened 0.h5: injects its event and counts the bytes really returned by read."""

    def __init__(self, real, path, action):
        self.real, self.path, self.action, self.reads, self.total = real, path, action, 0, 0

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.real.close()
        return False

    def fileno(self):
        return self.real.fileno()

    def read(self, n):
        self.reads += 1
        if self.reads == 2:
            if self.action == 'grow':
                with builtins.open(self.path, 'ab') as fh:
                    fh.write(b'G' * 4096)
            elif self.action == 'truncate':
                os.truncate(self.path, 1024)
            elif self.action == 'fail':
                raise OSError(5, 'injected I/O error', self.path)
            elif self.action == 'touch':
                os.utime(self.path, ns=(1, 1))
            elif self.action == 'replace':
                os.rename(self.path, self.path + '.old')
                with builtins.open(self.path, 'wb') as fh:
                    fh.write(b'R' * (os.stat(self.path + '.old').st_size))
            elif self.action == 'replace_same_stat':  # a new inode with the same size and mtime: only the inode tells
                st = os.stat(self.path)
                os.rename(self.path, self.path + '.old')
                with builtins.open(self.path, 'wb') as fh:
                    fh.write(b'R' * st.st_size)
                os.utime(self.path, ns=(st.st_atime_ns, st.st_mtime_ns))
            elif self.action == 'link':
                os.rename(self.path, self.path + '.old')
                os.symlink(self.path + '.old', self.path)
        data = self.real.read(n)
        self.total += len(data)
        return data


def hooked(action, target, store):
    def fn(path, *a, **k):
        fh = builtins.open(path, *a, **k)
        if str(path) == target:
            store['file'] = HookFile(fh, str(path), action)
            return store['file']
        return fh
    return fn


def scenario_h5_faults():
    for action, want_reason in (('grow', 'changed_during_read'), ('truncate', 'changed_during_read'), ('fail', 'read_failed'), ('touch', 'changed_during_read'),
                                ('replace', 'changed_during_read'), ('replace_same_stat', 'changed_during_read'), ('link', 'changed_during_read')):
        fx = new_fx()
        store = {}
        target = fx.out + '/0.h5'

        def hook(ns, action=action, target=target, store=store):
            ns['open'] = hooked(action, target, store)
        # after the fault the second tree legitimately differs; the fixture snapshot check does not apply to these cases
        s = Scenario(fx, ns_hook=hook)
        row = s.row('h5_long_read', '0.h5')
        check('H5 %s: no SHA published' % action, row.get('sha256') is None and row.get('complete') is False, row)
        check('H5 %s: reason %s' % (action, want_reason), row.get('incomplete_reason') == want_reason, row)
        real = store['file'].total if store else None
        check('H5 %s: bytes_read is the bytes really read, never over the limit' % action, row.get('bytes_read') == real and real <= s.payload['h5']['bytes'], (row.get('bytes_read'), real))
        check('H5 %s: judged STOP, not a pass' % action, s.verdict['overall'] == 'STOP' and s.crit['h5_full_sha_complete'] is False and s.crit['h5_full_sha_equals_target'] is None, s.verdict['false'])
        check('H5 %s: no comparison row without a SHA' % action, not s.row('h5_long_read', 'comparison'))
        done(fx)


def scenario_h5_size():
    fx = new_fx()
    with open(fx.out + '/0.h5', 'ab') as fh:
        fh.write(b'y')
    # the tree is re-frozen so only the size against the bound length differs, and the target too
    fx.freeze_tree()
    fx.write_receipt()
    p = fx.payload()
    p['h5'] = {'name': '0.h5', 'bytes': len(fx.h5_data)}
    s = Scenario(fx, payload=p)
    row = s.row('h5_long_read', '0.h5')
    check('H5 size differs before the read: not opened, no SHA, no extension', row.get('incomplete_reason') == 'size_differs_from_bound_before_read' and row.get('bytes_read') == 0 and row.get('sha256') is None, row)
    check('H5 size differs: the file was never opened', not [e for e in s.audit if e[0] == 'open' and e[1] == fx.out + '/0.h5'])
    check('H5 size differs: judged STOP', s.crit['h5_full_sha_complete'] is False and s.verdict['overall'] == 'STOP')
    check('H5 limit is the payload value, its own group: bound_bytes reported', row.get('limit_bytes') == len(fx.h5_data))
    done(fx)


def scenario_h5_stop_before_read():
    fx = new_fx()
    p = fx.payload()
    p['batch']['expected_tree_state_sha256'] = 'f' * 64
    p['candidate']['acceptance_1']['expected_tree_state_sha256'] = 'f' * 64
    s = Scenario(fx, payload=p)
    row = s.row('h5_long_read', '0.h5')
    check('tree differs from the bound value: 0.h5 not read, no SHA', row.get('incomplete_reason') == 'stop_condition_before_read' and not [e for e in s.audit if e[0] == 'open' and e[1] == fx.out + '/0.h5'], row)
    check('tree differs: judged False both times', s.crit['tree_before_complete_and_equal'] is False and s.crit['tree_after_complete_and_equal'] is False)
    done(fx)
    fx = new_fx()
    p = fx.payload()
    p['checker_plan'] = dict(p['checker_plan'], target_sha256='e' * 64)
    s = Scenario(fx, payload=p)
    check('checker target differs from the bound one: 0.h5 not read, judged False', s.row('h5_long_read', '0.h5').get('incomplete_reason') == 'stop_condition_before_read' and s.crit['checker_plan_target_equals_bound'] is False)
    done(fx)
    fx = new_fx()
    p = fx.payload()
    p['checker_plan'] = dict(p['checker_plan'], sha256='e' * 64)
    s = Scenario(fx, payload=p)
    check('checker_plan SHA differs: judged False, 0.h5 not read', s.crit['checker_plan_sha'] is False and s.row('h5_long_read', '0.h5').get('sha256') is None)
    done(fx)


def scenario_h5_content_differs():
    fx = new_fx()
    # same length, same tree as frozen below, other bytes
    data = bytearray(fx.h5_data)
    data[5000] ^= 1
    Path(fx.out, '0.h5').write_bytes(bytes(data))
    fx.freeze_tree()
    fx.write_receipt()
    s = Scenario(fx)
    check('0.h5 content differs from the target: SHA published, comparison False, judged STOP', s.row('h5_long_read', 'comparison').get('equal') is False and s.crit['h5_full_sha_equals_target'] is False and s.verdict['overall'] == 'STOP')
    s.common('H5-diff')
    done(fx)


# ---------------------------------------------------------------- tree against the bound original

def scenario_tree_original():
    fx = new_fx()
    # nested dirs, sparse file, non-ASCII names, fixed mtimes, an empty dir: every field of a row matters
    os.makedirs(fx.out + '/z_sub/b/c')
    os.makedirs(fx.out + '/a_sub')
    os.makedirs(fx.out + '/空目录')
    Path(fx.out, 'z_sub/b/c/deep.bin').write_bytes(b'd' * 5000)
    Path(fx.out, 'a_sub/文件.txt').write_bytes(b't')
    with open(fx.out + '/z_sub/sparse.bin', 'wb') as fh:
        fh.truncate(10 * 1024 * 1024)
    for i in range(40):
        Path(fx.out, 'f%02d' % (97 * i % 40)).write_bytes(b'x' * i)
    os.utime(fx.out + '/a_sub', ns=(123456789, 987654321))
    os.utime(fx.out + '/z_sub/b/c/deep.bin', ns=(11, 22))
    orig = C._tree_state(Path(fx.out))
    fx.freeze_tree()
    fx.write_receipt()
    ns = compile_stdin(fx.payload())
    mine = ns['tree_state'](fx.out)
    check('tree (synthetic): five keys identical to the bound cross_stage_ledger._tree_state', mine['tree'] == orig, (mine['tree'], orig))
    rows = [tuple(r) for r in mine['rows']]
    check('tree (synthetic): the directory itself is the first row', rows[0][0] == '.' and rows[0][1] == 'd')
    check('tree (synthetic): subdirectories and files have their rows', any(r[0] == 'a_sub' and r[1] == 'd' for r in rows) or mine['rows_cap_hit'])
    full = ns['tree_state'](fx.out, limit=5000)
    check('tree (synthetic): repeatable', full['tree'] == mine['tree'])
    # the order really is the walk's: a sorted list would hash differently here, so the check above can bite
    import pathlib
    walked = ['.' if p == pathlib.Path(fx.out) else p.relative_to(fx.out).as_posix() for p in [pathlib.Path(fx.out), *pathlib.Path(fx.out).rglob('*')]]
    check('tree (synthetic): the fixture walk order is not sorted, so order is tested', walked != sorted(walked))
    # each field changes the SHA in both implementations in the same way
    os.utime(fx.out + '/a_sub', ns=(123456789, 987654322))
    a, b = C._tree_state(Path(fx.out)), ns['tree_state'](fx.out)
    check('tree (synthetic): directory mtime change moves both, equally', a['tree_state_sha256'] != orig['tree_state_sha256'] and b['tree'] == a)
    with open(fx.out + '/z_sub/sparse.bin', 'r+b') as fh:
        fh.write(b'a' * 1000000)
    os.utime(fx.out + '/z_sub/sparse.bin', ns=(5, 5))
    a2, b2 = C._tree_state(Path(fx.out)), ns['tree_state'](fx.out)
    check('tree (synthetic): allocated bytes move both, equally', a2['actual_allocated_bytes'] != a['actual_allocated_bytes'] and b2['tree'] == a2)
    done(fx)


def scenario_tree_limits():
    fx = new_fx()
    for i in range(30):
        Path(fx.out, 'many%02d' % i).write_bytes(b'x')
    fx.freeze_tree()
    fx.write_receipt()
    ns = compile_stdin(fx.payload())
    res = ns['tree_state'](fx.out, limit=10)
    check('tree entry limit: no SHA from the truncated set, cap_hit', res['tree_state_sha256'] is None and res['tree'] is None and res['cap_hit'] is True and res['complete'] is False, res)
    check('tree entry limit exactly at the count still computes the same value', ns['tree_state'](fx.out, limit=fx.tree['entry_count'])['tree'] == fx.tree)
    # at the limit through the whole run: the judgement is unknown, not a pass
    s = Scenario(fx, ns_hook=lambda ns: ns.__setitem__('TREE_ENTRY_LIMIT', 3) or ns['tree_state'].__setattr__('__defaults__', (3,)))
    check('tree entry limit in a run: tree criterion unknown, 0.h5 not read', s.crit['tree_before_complete_and_equal'] is None and s.row('h5_long_read', '0.h5').get('incomplete_reason') == 'stop_condition_before_read', s.crit)
    done(fx)
    fx = new_fx()
    os.makedirs(fx.out + '/locked')
    Path(fx.out, 'locked/inner').write_bytes(b'i')
    fx.freeze_tree()
    fx.write_receipt()
    os.chmod(fx.out + '/locked', 0)
    ns = compile_stdin(fx.payload())
    res = ns['tree_state'](fx.out)
    check('tree with an unlistable directory: no SHA, read_failed', res['tree_state_sha256'] is None and res['state'] == 'read_failed' and res['unlisted_dirs'], res)
    done(fx)


def scenario_links():
    # a symlink at the root, inside the product, at a named file, at the config, in a middle component
    fx = new_fx()
    real = fx.out + '_real'
    os.rename(fx.out, real)
    os.symlink(real, fx.out)
    s = Scenario(fx)
    t = s.row('tree_before', 'tree_state')
    check('link at the product root: tree refused, no SHA', t.get('refused') is True and t.get('state') == 'not_checked' and 'tree_state_sha256' not in t, t)
    check('link at the product root: 0.h5 not read and judged not a pass', s.row('h5_long_read', '0.h5').get('sha256') is None and s.crit['tree_before_complete_and_equal'] is None and s.verdict['overall'] != 'ALL_CRITERIA_TRUE')
    check('link at the product root: checker_plan refused too', s.row('history_files', 'checker_plan.json').get('refused') is True)
    done(fx)

    fx = new_fx()
    os.rename(fx.out + '/0.h5', fx.base / 'h5.real')
    os.symlink(fx.base / 'h5.real', fx.out + '/0.h5')
    s = Scenario(fx)
    check('link at 0.h5: tree refuses, 0.h5 not opened', s.row('tree_before', 'tree_state').get('refused') is True and not [e for e in s.audit if e[0] == 'open' and 'h5.real' in e[1]] and s.row('h5_long_read', '0.h5').get('sha256') is None)
    ns = compile_stdin(fx.payload())
    try:
        ns['h5_full_sha'](fx.out + '/0.h5', len(fx.h5_data))
        check('link at 0.h5: h5_full_sha itself refuses', False)
    except ns['Refused']:
        check('link at 0.h5: h5_full_sha itself refuses', True)
    done(fx)

    fx = new_fx()
    os.rename(fx.ctrl + '/serial_config.json', fx.base / 'cfg.real')
    os.symlink(fx.base / 'cfg.real', fx.ctrl + '/serial_config.json')
    s = Scenario(fx, server=False)
    r = s.row('base_config', 'server_config')
    check('link at the config (right bytes behind it): refused, ledger skipped, gates unknown', r.get('refused') is True and s.row('ledger_status').get('skipped') is True and s.crit['four_gates_passed'] is None and s.crit['server_config_sha_equals_base'] is None, s.crit)
    done(fx)

    fx = new_fx()
    os.rename(fx.P + '/runtime', fx.base / 'runtime.real')
    os.symlink(fx.base / 'runtime.real', fx.P + '/runtime')
    s = Scenario(fx, server=False)
    check('link in a middle component of the control dir: config, receipt, acceptance dirs not checked', s.row('base_config', 'server_config').get('refused') is True and s.row('history_files', 'BATCH_RECEIPT.json').get('refused') is True and all(s.row('acceptance_dirs', x).get('state') == 'not_checked' for x in ('control_root', 'acceptance_root', 'token_dir', 'acceptance_record')))
    done(fx)

    fx = new_fx()
    os.unlink(fx.code + '/x1.py')
    os.symlink(fx.base, fx.code + '/x1.py')
    s = Scenario(fx)
    row = [r for r in s.rows if r['section'] == 'code_files' and r.get('rel') == 'x1.py'][0]
    check('link at a code file: refused, code criterion not a pass', row.get('refused') is True and s.crit['code_sha_equal'] is None)
    done(fx)

    fx = new_fx()
    ns = compile_stdin(fx.payload())
    for label, path in (('another batch', fx.P + '/data/h5/train-s02-batch-0002-autobot-full/checker_plan.json'), ('file_list.pkl', fx.out + '/file_list.pkl'),
                        ('provenance.jsonl', fx.out + '/provenance.jsonl'), ('0.h5 through the general guard', fx.out + '/0.h5'), ('dotted path', fx.out + '/../x'), ('etc', '/etc/passwd')):
        try:
            ns['guard'](path)
            check('guard refuses %s' % label, False, path)
        except ns['Refused']:
            check('guard refuses %s' % label, True)
    done(fx)
    # the never-read names are refused even if a payload listed them; a listed name that is not a regular file is refused
    fx = new_fx()
    extra = [{'path': fx.out + '/' + n, 'rel': n, 'sha256': '0' * 64, 'group': 'code_dir'} for n in ('file_list.pkl', 'provenance.jsonl', '0.h5')]
    ns = compile_stdin(fx.payload(code_files=fx.code_files + extra))
    extra.append({'path': fx.reference['h5']['path'], 'rel': 'the reference 0.h5', 'sha256': '0' * 64, 'group': 'code_dir'})
    extra.append({'path': fx.reference['file_list']['path'], 'rel': 'the reference file_list.pkl', 'sha256': '0' * 64, 'group': 'code_dir'})
    ns = compile_stdin(fx.payload(code_files=fx.code_files + extra))
    for label, path, limit in (('an unlisted file', fx.out + '/native.log', 1), ('a listed file with another limit', fx.reference['h5']['path'], fx.reference['h5']['bytes'] + 1)):
        try:
            ns['h5_full_sha'](path, limit)
            check('the long-read function refuses %s' % label, False)
        except ns['Refused']:
            check('the long-read function refuses %s' % label, True)
    for e in extra:
        try:
            ns['guard'](e['path'])
            check('guard refuses %s even when a payload lists it' % e['rel'], False)
        except ns['Refused']:
            check('guard refuses %s even when a payload lists it' % e['rel'], True)
    ns = compile_stdin(fx.payload())
    os.unlink(fx.out + '/checker_plan.json')
    os.makedirs(fx.out + '/checker_plan.json')
    try:
        ns['guard'](fx.out + '/checker_plan.json')
        check('guard refuses a listed name that is a directory', False)
    except ns['Refused']:
        check('guard refuses a listed name that is a directory', True)
    done(fx)


# ---------------------------------------------------------------- process scan

class FakeFS:
    """Stands in for /proc."""

    def __init__(self, procs):
        self.procs = procs
        self.reads = []

    def pids(self):
        return sorted(self.procs)

    def _p(self, pid, what):
        self.reads.append((pid, what))
        p = self.procs.get(pid)
        if p is None:
            raise FileNotFoundError(2, 'gone')
        v = p.get(what)
        if isinstance(v, Exception):
            raise v
        return v

    def stat(self, pid):
        try:
            return self._p(pid, 'stat')
        except FileNotFoundError:
            return None

    def uids(self, pid):
        try:
            return self._p(pid, 'uids')
        except FileNotFoundError:
            return None

    def cmdline(self, pid):
        return self._p(pid, 'cmdline')

    def link(self, pid, name):
        return self._p(pid, name)

    def fds(self, pid):
        return self._p(pid, 'fd')

    def cgroup(self, pid):
        return self._p(pid, 'cgroup')

    def exe_stat(self, pid):
        return self._p(pid, 'exe_stat')


def proc(comm, uid=1000, ppid=1, start=10, state='S', cmd=b'x\0', exe='/bin/x', cwd='/home', root='/', fd=None, cg='0::/user.slice/s\n'):
    return {'stat': {'comm': comm, 'state': state, 'ppid': ppid, 'pgid': 1, 'sid': 1, 'start_ticks': start}, 'uids': [uid, uid, uid, uid], 'cmdline': cmd,
            'exe': exe, 'cwd': cwd, 'root': root, 'fd': {} if fd is None else fd, 'cgroup': cg}


def run_scan(ns, procs, out='/p/data/h5/b-autobot-full'):
    return ns['scan_processes'](FakeFS(procs), 100, 1000, '/p', ['/p/data/h5'], ['/usr/bin/python3', 'serve'], ['serial_driver.py'], out)


def scenario_scan():
    fx = new_fx()
    ns = compile_stdin(fx.payload())
    me = proc('python', ppid=99, start=50)
    parent = proc('sshd', uid=0, ppid=1, start=5)
    base = {100: me, 99: parent}
    res = run_scan(ns, base)
    check('scan: clean, own script identified, chain ends at the root-owned sshd', res['ok'] and res['coverage']['complete_in_scope'] and 'CONFIRMED' in res['own_session_confirmation'], res)
    fs = FakeFS({**base, 200: proc('other', uid=2000, cmd=b'/p/data/h5/b-autobot-full\0')})
    res = ns['scan_processes'](fs, 100, 1000, '/p', ['/p/data/h5'], [], [], '/p/data/h5/b-autobot-full')
    check('scan: another account is counted out of scope, only stat + status read', res['other_accounts_out_of_scope_count'] == 2 and {w for p, w in fs.reads if p == 200} == {'stat', 'uids'} and res['ok'], fs.reads)
    check('scan: out of scope is recorded in coverage, not silently dropped', res['coverage']['out_of_scope_other_accounts'] == 2)
    res = run_scan(ns, {**base, 201: proc('w', cwd='/p/data/h5/b-autobot-full/sub')})
    check('scan: cwd under the product is a driver-rule hit', [r['reasons'] for r in res['driver_rule_references']] == [['cwd']], res['driver_rule_references'])
    res = run_scan(ns, {**base, 202: proc('w', fd={'3': '/p/data/h5/b-autobot-full/0.h5 (deleted)', '4': 'socket:[1]'})})
    check('scan: open fd under the product ( (deleted) removed) is a driver-rule hit', [r['reasons'] for r in res['driver_rule_references']] == [['fd:3']], res['driver_rule_references'])
    res = run_scan(ns, {**base, 212: proc('w', fd={'7': '/p/data/h5/b-autobot-full (deleted)'})})
    check('scan: an fd on the removed product root itself: (deleted) is removed first, as the source (L165-166)', [r['reasons'] for r in res['driver_rule_references']] == [['fd:7']], res['driver_rule_references'])
    res = run_scan(ns, {**base, 203: proc('w', cmd=b'tail\0/p/data/h5/b-autobot-full/native.log\0')})
    check('scan: command line naming the product is a driver-rule hit', [r['reasons'] for r in res['driver_rule_references']] == [['cmdline']])
    res = run_scan(ns, {**base, 204: proc('w', cwd='/p/data/h5/b-autobot-full2', fd={'3': '/p/data/h5/other/0.h5'}, cmd=b'x\0')})
    check('scan: a sibling path is not a driver-rule hit', not res['driver_rule_references'], res['driver_rule_references'])
    res = run_scan(ns, {**base, 205: proc('w', cmd=b'x\0/p/data/h5/b-autobot-full2\0')})
    check('scan: driver rule is a plain substring of the command line, as the source (L152)', [r['reasons'] for r in res['driver_rule_references']] == [['cmdline']])
    res = run_scan(ns, {**base, 206: proc('w', cwd=PermissionError(13, 'denied'), fd=PermissionError(13, 'denied'))})
    check('scan: same-account unreadable recorded apart, scan not ok, coverage incomplete', len(res['unreadable_same_account']) == 1 and not res['ok'] and res['coverage']['gaps']['unreadable_same_account'] == 1 and not res['coverage']['complete_in_scope'])
    gone = dict(base)
    gone[207] = proc('w')
    fs = FakeFS(gone)

    class Vanish(FakeFS):
        def stat(self, pid):
            if pid == 207:
                return None
            return super().stat(pid)
    res = ns['scan_processes'](Vanish(gone), 100, 1000, '/p', [], [], [], '/x')
    check('scan: a vanished pid is recorded apart and leaves coverage incomplete', [r['pid'] for r in res['exited_during_scan']] == [207] and not res['coverage']['complete_in_scope'] and res['ok'])
    res = run_scan(ns, {**base, 208: proc('z', state='Z', cmd=b'')})
    check('scan: a zombie of this account is recorded, not read as a live process', len(res['zombies_same_account']) == 1 and res['coverage']['complete_in_scope'])
    res = run_scan(ns, {**base, 209: proc('python', cmd=b'python\0/x/serial_driver.py\0')})
    check('scan: a driver process stops the scan', not res['ok'] and 'project_processes' in res['stop_reasons'])
    res = run_scan(ns, {**base, 210: proc('w', cg='0::/user.slice/user-1000.slice/user@1000.service/app.slice/h5-train-1-ab.scope\n')})
    check('scan: an h5-*.scope process stops the scan', not res['ok'] and 'h5_scope_processes' in res['stop_reasons'])
    daemon = proc('python3', cmd=b'/usr/bin/python3\0serve\0', fd={'5': '/p/runtime/ledger.sqlite3'})
    res = run_scan(ns, {**base, 211: daemon})
    check('scan: the ledger daemon by exact argv is not a project process', res['ok'] and len(res['ledger_daemons']) == 1, res['stop_reasons'])
    # (sd-pam): the reviewed exception, recorded, not silent
    service = '/user.slice/user-1000.slice/user@1000.service'
    manager = proc('systemd', ppid=1, start=20, exe='/usr/lib/systemd/systemd', cmd=b'/lib/systemd/systemd\0--user\0', cg='0::%s/init.scope\n' % service)
    manager['exe_stat'] = {'st_uid': 0}
    companion = proc('(sd-pam)', ppid=300, start=21, cmd=b'(sd-pam)\0', exe=PermissionError(13, 'denied'), cwd=PermissionError(13, 'denied'), root=PermissionError(13, 'denied'),
                     fd=PermissionError(13, 'denied'), cg='0::%s/init.scope\n' % service)
    res = run_scan(ns, {**base, 300: manager, 301: companion})
    check('scan: (sd-pam) passing all checks is exempt, listed with its unreadable items', res['ok'] and res['user_manager_companion'][0]['exempt'] is True and res['user_manager_companion'][0]['unreadable'], res['stop_reasons'])
    def scan_fs(fs):
        return ns['scan_processes'](fs, 100, 1000, '/p', ['/p/data/h5'], ['/usr/bin/python3', 'serve'], ['serial_driver.py'], '/p/data/h5/b-autobot-full')
    fs = FakeFS({**base, 300: manager, 301: companion})
    scan_fs(fs)
    order = [w for p, w in fs.reads if p == 300]
    check('sd-pam: the followed stat comes after uids and the exe link, once', order.count('exe_stat') == 1 and order.index('uids') < order.index('exe') < order.index('exe_stat'), order)
    m2 = dict(manager, exe='/tmp/systemd', exe_stat={'st_uid': 0})
    fs = FakeFS({**base, 300: m2, 301: companion})
    res = scan_fs(fs)
    check('scan: (sd-pam) under another binary is not exempt and stops', not res['ok'] and 'unreadable_same_account' in res['stop_reasons'] and not res['user_manager_companion'][0]['exempt'])
    check('sd-pam: exe link off the list: no followed stat', 'exe_stat' not in [w for p, w in fs.reads if p == 300], fs.reads)
    m3 = dict(manager, uids=[2000, 2000, 2000, 2000], exe_stat={'st_uid': 0})
    fs = FakeFS({**base, 300: m3, 301: companion})
    res = scan_fs(fs)
    check('sd-pam: parent of another account: only its stat and status read, no stat of exe, no items, no cgroup, not exempt', set(w for p, w in fs.reads if p == 300) == {'stat', 'uids'} and not res['ok'] and not res['user_manager_companion'][0]['exempt'], [w for p, w in fs.reads if p == 300])
    m4 = dict(manager, exe_stat=PermissionError(13, 'denied'))
    res = scan_fs(FakeFS({**base, 300: m4, 301: companion}))
    check('sd-pam: the followed stat unreadable: not exempt', not res['ok'] and not res['user_manager_companion'][0]['exempt'] and 'parent_exe_target_root_owned' in res['user_manager_companion'][0]['failed'])
    m5 = dict(manager, exe_stat={'st_uid': 1000})
    res = scan_fs(FakeFS({**base, 300: m5, 301: companion}))
    check('sd-pam: running file not root-owned: not exempt', not res['ok'] and 'parent_exe_target_root_owned' in res['user_manager_companion'][0]['failed'])

    class Moving(FakeFS):
        """The parent's start ticks change right after the first look reads its exe link: the re-read before the followed stat sees it."""
        exe_reads = 0

        def link(self, pid, name):
            if pid == 300 and name == 'exe':
                Moving.exe_reads += 1
            return super().link(pid, name)

        def stat(self, pid):
            got = super().stat(pid)
            return dict(got, start_ticks=got['start_ticks'] + 1) if pid == 300 and Moving.exe_reads >= 2 else got
    fs = Moving({**base, 300: dict(manager), 301: companion})
    res = scan_fs(fs)
    check('sd-pam: parent identity changed before the stat: no followed stat, not exempt', 'exe_stat' not in [w for p, w in fs.reads if p == 300] and not res['user_manager_companion'][0]['exempt'], res['user_manager_companion'])
    # the readlink limit
    for label, name in (('a file link', '../../etc/x'), ('another /proc item', 'environ'), ('a path', '/etc/passwd')):
        try:
            ns['proc_link']('/proc', os.getpid(), name)
            check('proc_link refuses %s' % label, False)
        except ns['Refused']:
            check('proc_link refuses %s' % label, True)
    done(fx)


def scenario_scan_real_proc():
    """Real /proc, real children, against the bound original _processes_referencing."""
    fx = new_fx()
    ns = compile_stdin(fx.payload())
    out = fx.out
    kids = []
    py = sys.executable
    kids.append(subprocess.Popen([py, '-I', '-c', 'import time;time.sleep(60)'], cwd=out, stdin=subprocess.DEVNULL))
    fh = open(out + '/native.log', 'rb')
    kids.append(subprocess.Popen([py, '-I', '-c', 'import time;time.sleep(60)'], cwd='/', stdin=fh, close_fds=True))
    kids.append(subprocess.Popen([py, '-I', '-c', 'import sys,time;time.sleep(60)', out + '/x'], cwd='/', stdin=subprocess.DEVNULL))
    kids.append(subprocess.Popen([py, '-I', '-c', 'import time;time.sleep(60)'], cwd='/', stdin=subprocess.DEVNULL))
    time.sleep(0.5)
    try:
        orig = {r['pid']: [x.split(':')[0] for x in r['reasons']] for r in C._processes_referencing(Path(out), {os.getpid()})}
        res = ns['scan_processes'](ns['ProcFS'](), os.getpid(), os.geteuid(), fx.P, [fx.P + '/data/h5'], [], [], out)
        mine = {r['pid']: [x.split(':')[0] for x in r['reasons']] for r in res['driver_rule_references']}
        check('real /proc (synthetic children): same pids and reasons as the bound _processes_referencing', orig == mine and len(orig) == 3, (orig, mine))
        check('real /proc: the non-referencing child is not reported', kids[3].pid not in mine)
        check('real /proc: own script identified', any(r['pid'] == os.getpid() for r in res['own_session']), res['own_session_confirmation'])
        check('real /proc: the reader holds no product fd of its own at the scan', os.getpid() not in mine)
    finally:
        for k in kids:
            k.kill()
            k.wait()
        fh.close()
    orig = C._processes_referencing(Path(out), {os.getpid()})
    res = ns['scan_processes'](ns['ProcFS'](), os.getpid(), os.geteuid(), fx.P, [fx.P + '/data/h5'], [], [], out)
    check('real /proc: no hit after the children ended, in both', not orig and not res['driver_rule_references'], (orig, res['driver_rule_references']))
    done(fx)


# ---------------------------------------------------------------- ledger, isolation, gates

def scenario_ok():
    fx = new_fx()
    s = Scenario(fx)
    s.common('OK')
    conn = [e[1] for e in s.audit if e[0] == 'sqlite3.connect']
    check('OK: every isolation ledger opened with mode=ro&immutable=1', conn and all('?mode=ro&immutable=1' in c for c in conn), conn)
    gap = [dict(r, coverage=dict(r['coverage'], complete_in_scope=False, gaps={'exited_during_scan': 1})) if r.get('item') == 'scan' else r for r in s.rows]
    v = RUN.judge(gap, s.payload, SB)
    check('a coverage gap with no hit: the reference criterion is unknown, not True', [c['ok'] for c in v['criteria'] if c['criterion'] == 'process_reference_driver_rule'] == [None] and v['overall'] == 'UNKNOWN_PRESENT')
    other = [dict(r, user='someone') if r.get('item') == 'identity' else r for r in s.rows]
    check('another account: judged False', RUN.judge(other, s.payload, SB)['overall'] == 'STOP')
    check('OK: all criteria True except the unexecuted load_config', s.verdict['overall'] == 'ALL_CRITERIA_TRUE', (s.verdict['false'], s.verdict['unknown']))
    check('OK: nvidia-smi is the first command', next(e for e in s.audit if e[0] == 'subprocess.Popen')[1].endswith('nvidia-smi'))
    check('OK: load_config recorded as not executed', s.crit['load_config_candidate'] == 'not_executed' and s.row('base_config', 'load_config').get('executed') is False)
    check('OK: candidate fields labelled as not deployed', '候选值，未部署' == s.row('binding')['candidate']['label'])
    check('OK: the ledger got exactly the status request', s.request == b'{"op": "status"}\n', s.request)
    check('OK: tree read twice, equal', s.row('tree_before', 'tree_state')['tree'] == s.row('tree_after', 'tree_state')['tree'] == fx.tree)
    row = s.row('ledger_status', 'status')
    check('OK: all stage summaries, in-flight and ACTIVE / HELD rows come back; other rows only counted', set(row['stages']) == {'autobot_h5', 'other'} and row['inflight_unwritten_bytes'] == 100 and [r['token'] for r in row['active_held_rows']] == ['cd' * 16] and row['reservation_rows_total'] == 2)
    iso = s.row('isolation_ledgers', 'summary')
    check('OK: isolation total is the full ACTIVE / HELD reservation (500 + 200), not the unwritten (400 + 150)', iso['fresh_active_held_reserved_total'] == 700 and iso['unwritten_of_opened_files_not_used'] == 550, iso)
    g = s.verdict['four_gates']
    check('OK: external = max(configured 1000, fresh 700) = 1000', g['inputs']['external_used'] == 1000)
    free = s.row('free_bytes', 'statvfs')['free_bytes']
    check('OK: disk gates use free - in-flight (100) - external, nothing counted twice', g['evaluate_full']['projected_realtime_free'] == free - 100 - 1000 and g['evaluate_full']['projected_completion_free'] == free - 100 - 1000)
    want = SB.evaluate({'unwritten': 1100, 'artifacts': [{'stage': k, 'actual_allocated_bytes': v['committed_bytes']} for k, v in fx.status['stages'].items()],
                        'reservations': [fx.status['reservations'][1]]},
                       {'reserve_free_bytes': FLOOR, 'budgets': {k: {'cap_bytes': v['cap_bytes'], 'fixed_overhead_bytes': v['fixed_overhead_bytes']} for k, v in fx.status['stages'].items()}},
                       free, {'autobot_h5': 0}, {'autobot_h5': 0})
    check('OK: result equals a direct call of the bound shared_budget.evaluate', g['evaluate_full'] == want and g['stages']['autobot_h5']['reserved'] == 300 and g['stages']['autobot_h5']['committed'] == 5 * 10 ** 9)
    check('OK: the CLOSED_RESIDUAL row is not in the reservations given to evaluate', g['stages']['autobot_h5']['reserved'] == 300)
    check('OK: next = future = 0 with its scope', g['next'] == {'autobot_h5': 0} and g['future'] == {'autobot_h5': 0} and 'this evaluation only' in g['next_future_scope'])
    # end to end through a real interpreter with -B -I -S -, stdin as SSH would send it
    env = dict(os.environ, PATH=fake_bin(fx.base) + ':' + os.environ['PATH'])
    ledger_server(fx.sock, {'ok': True, 'result': fx.status})
    stdin = RUN.stdin_bytes(fx.payload(), RUN.REMOTE_SCRIPT.read_bytes())
    cp = subprocess.run([sys.executable, '-B', '-I', '-S', '-'], input=stdin, capture_output=True, env=env, cwd='/')
    rows, bad = RUN.jsonl_rows(cp.stdout)
    verdict = RUN.judge(rows, fx.payload(), SB)
    check('end to end, python -B -I -S - with the stdin bytes: exit 0, no stderr; with the real small tmpfs only the disk gates are False', cp.returncode == 0 and not cp.stderr and not bad and verdict['false'] == ['gate_realtime', 'gate_completion', 'four_gates_passed'] and not verdict['unknown'], (cp.returncode, cp.stderr[-500:], verdict['false'], verdict['unknown']))
    check('end to end: free bytes are the real statvfs of the project root', one_row(rows, 'free_bytes')['free_bytes'] == os.statvfs(fx.P).f_bavail * os.statvfs(fx.P).f_frsize)
    os.unlink(fx.sock)
    done(fx)


def scenario_rpc():
    # no socket at all
    fx = new_fx()
    s = Scenario(fx, server=False)
    check('RPC: socket absent: section error, row not judged, gates unknown', s.crit['ledger_row'] is None and s.crit['four_gates_passed'] is None and s.crit['gate_stage_next'] is None and s.verdict['overall'] == 'UNKNOWN_PRESENT', s.crit)
    check('RPC: socket absent: still the disk gates cannot pass without the in-flight', s.crit['gate_realtime'] is None)
    s.common('RPC-absent')
    done(fx)
    # the server says no
    fx = new_fx()
    s = Scenario(fx, status={'ok': False, 'error': 'x'})
    check('RPC: ok false: the row says not complete', s.row('ledger_status', 'status')['complete'] is False)
    check('RPC: ok false: token row read_failed, not absent; gates unknown', s.row('ledger_status', 'status')['token_row_state'] == 'read_failed' and s.crit['ledger_row'] is None and s.crit['four_gates_passed'] is None)
    done(fx)
    # truncated answer
    fx = new_fx()
    s = Scenario(fx, raw=b'{"ok": true')
    check('RPC: unparsable answer: error row, gates unknown', 'error' in s.row('ledger_status') and s.crit['four_gates_passed'] is None)
    done(fx)
    fx = new_fx()
    s = Scenario(fx, status={'ok': True, 'result': dict(fx.status, reservations=None)})
    check('RPC: ok true without a reservations list: not complete, gates unknown', s.row('ledger_status', 'status')['complete'] is False and s.crit['four_gates_passed'] is None)
    done(fx)
    # token row absent
    fx = new_fx()
    fx.status['reservations'] = [fx.status['reservations'][1]]
    s = Scenario(fx)
    check('RPC: token row confirmed absent: judged False', s.crit['ledger_row'] is False)
    done(fx)
    # wrong state / amount / root
    for label, change in (('state', {'state': 'HELD'}), ('amount', {'actual_written_bytes': 1}), ('root', {'output_root': '/other'}), ('task', {'task_id': 'other'})):
        fx = new_fx()
        fx.status['reservations'][0].update(change)
        if label == 'state':  # a HELD row also counts in the summaries
            fx.status['stages']['autobot_h5']['reserved_bytes'] += 777
            fx.status['inflight_unwritten_bytes'] += 77
        s = Scenario(fx)
        check('RPC: ledger row with another %s: judged False' % label, s.crit['ledger_row'] is False, s.crit['ledger_row'])
        done(fx)
    # config endpoint differs
    fx = new_fx()
    fx.cfg_doc['endpoint'] = {'kind': 'unix', 'path': '/other.sock'}
    fx.write_cfg()
    s = Scenario(fx, server=False)
    check('RPC: config endpoint not the bound one: no connection, gates unknown', s.row('ledger_status').get('skipped') is True and not [e for e in s.audit if e[0] == 'socket.connect'] and s.crit['four_gates_passed'] is None)
    done(fx)
    # the config is another file
    fx = new_fx()
    p = fx.payload()
    fx.cfg_doc['external_inflight_bytes'] = 7
    fx.write_cfg()
    s = Scenario(fx, payload=p, server=False)
    check('server config not the bound SHA: judged False, configured external not taken from it', s.crit['server_config_sha_equals_base'] is False and s.verdict['four_gates']['inputs']['external_configured'] is None and s.crit['four_gates_passed'] is None)
    done(fx)
    # the config has a second acceptance entry already
    fx = new_fx()
    fx.cfg_doc['acceptance'].append({'batch_id': fx.batch})
    fx.write_cfg()
    s = Scenario(fx, payload=dict(fx.payload()))
    check('server config acceptance not only 0008: judged False', s.crit['server_config_acceptance_only_0008'] is False)
    done(fx)


def precedent_enumeration(iso):
    """remote_c2r_v4_1.py L759-764, verbatim except the names."""
    found = []
    for root, dirs, files in os.walk(iso):
        depth = root[len(iso):].count('/')
        dirs[:] = sorted(d for d in dirs if d not in ('scenarios',) and depth < 6)
        found += [os.path.join(root, n) for n in sorted(files) if n.endswith(('.sqlite3', '.sqlite'))]
    found.sort()
    return found


def scenario_isolation():
    fx = new_fx()
    deep = fx.iso + '/d1/d2/d3/d4/d5/d6/d7/d8'
    os.makedirs(deep)
    for rel in ('d1/one.sqlite3', 'd1/d2/d3/d4/d5/d6/at6.sqlite3', 'd1/d2/d3/d4/d5/d6/d7/at7.sqlite', 'd1/d2/d3/d4/d5/d6/d7/d8/at8.sqlite3', 'd1/not.db'):
        fx.plain_db(fx.iso + '/' + rel)
    os.makedirs(fx.iso + '/scenarios/x')
    os.makedirs(fx.iso + '/d1/scenarios')
    fx.plain_db(fx.iso + '/scenarios/x/skip.sqlite3')
    fx.plain_db(fx.iso + '/d1/scenarios/skip2.sqlite3')
    ns = compile_stdin(fx.payload())
    w = ns['iso_walk'](fx.iso)
    pre = precedent_enumeration(fx.iso)
    check('isolation enumeration equals the bound precedent (scenarios, depth, suffixes)', w['found'] == pre and w['complete'], (w['found'], pre))
    check('isolation enumeration: the depth bound bites', any('at6' in p for p in pre) and not any('at7' in p for p in pre))
    s = Scenario(fx)
    check('isolation: every file opened, summary complete', s.row('isolation_ledgers', 'summary')['complete'] is True and s.row('isolation_ledgers', 'summary')['opened'] == len(pre))
    check('isolation: bytes and mtime of the ledger files unchanged, no side files', s.tree_unchanged)
    done(fx)
    # fresh above the configured value
    fx = new_fx()
    fx.ledger_db(fx.iso + '/a/big.sqlite3', [('ACTIVE', 5000, 4990)])
    s = Scenario(fx)
    g = s.verdict['four_gates']['inputs']
    check('isolation: fresh above configured: external = fresh (5700), the full reservation', g['external_used'] == 5700 and g['external_isolation_active_held_reserved'] == 5700)
    done(fx)
    # each incompleteness leaves the disk gates unknown, never computed from a partial sum
    for label, prepare in (('a symlink under a ledger name', lambda fx: os.symlink(fx.iso + '/a/other.sqlite', fx.iso + '/a/link.sqlite3')),
                           ('a corrupt file', lambda fx: Path(fx.iso, 'a/bad.sqlite3').write_bytes(b'not a database' * 200)),
                           ('an unlistable directory', lambda fx: (os.makedirs(fx.iso + '/locked'), os.chmod(fx.iso + '/locked', 0))),
                           ('a FIFO under a ledger name', lambda fx: os.mkfifo(fx.iso + '/a/pipe.sqlite')),
                           ('a side file that is a symlink', lambda fx: os.symlink('/etc/passwd', fx.iso + '/a/other.sqlite-wal')),
                           ('the root itself a symlink', lambda fx: (os.rename(fx.iso, fx.P + '/iso.real'), os.symlink(fx.P + '/iso.real', fx.iso)))):
        fx = new_fx()
        prepare(fx)
        s = Scenario(fx)
        iso = s.row('isolation_ledgers', 'summary')
        check('isolation with %s: not complete, no total' % label, iso.get('complete') is False and iso.get('fresh_active_held_reserved_total') is None, iso)
        check('isolation with %s: disk gates and four gates unknown, stage gates still computed' % label, s.crit['gate_realtime'] is None and s.crit['gate_completion'] is None and s.crit['four_gates_passed'] is None and s.crit['gate_stage_next'] is True, s.crit)
        done(fx)
    # a process holding a ledger, or an unclean scan: not opened
    fx = new_fx()
    fh = open(fx.iso + '/a/b/snap.sqlite3', 'rb')
    holder = subprocess.Popen([sys.executable, '-I', '-c', 'import time;time.sleep(60)'], stdin=fh, cwd='/')
    time.sleep(0.3)
    try:
        s = Scenario(fx)
    finally:
        holder.kill()
        holder.wait()
        fh.close()
    rows = [r for r in s.rows if r['section'] == 'isolation_ledgers' and r.get('item') == 'ledger']
    check('isolation: a process holds a ledger: scan not clean, nothing opened, gates unknown', s.row('isolation_ledgers', 'summary')['complete'] is False and all(r['open'].startswith('NOT_OPENED') for r in rows) and not [e for e in s.audit if e[0] == 'sqlite3.connect'] and s.crit['four_gates_passed'] is None, rows)
    done(fx)


# ---------------------------------------------------------------- WAL: fix1 note item 2, local narrow validation with the tool's own function

WRITER = r"""
import os, sqlite3, sys
db, mode = sys.argv[1], sys.argv[2]
c = sqlite3.connect(db, isolation_level=None)
c.execute('PRAGMA journal_mode=WAL')
c.execute('PRAGMA wal_autocheckpoint=0')
c.execute('CREATE TABLE reservations (reserved_bytes INT, actual_written_bytes INT, state TEXT)')
c.execute("INSERT INTO reservations VALUES (100, 0, 'ACTIVE')")
c.execute('PRAGMA wal_checkpoint(TRUNCATE)').fetchall()
if mode != 'empty_wal':
    c.execute("INSERT INTO reservations VALUES (5000, 1, 'ACTIVE')")
if mode == 'checkpointed':
    c.execute('PRAGMA wal_checkpoint(PASSIVE)').fetchall()
os._exit(0)  # no close: -wal and -shm stay as a process that ended left them
"""


def make_wal_db(db, mode='wal_only'):
    os.makedirs(os.path.dirname(db), exist_ok=True)
    subprocess.run([sys.executable, '-I', '-c', WRITER, db, mode], check=True)


def side_files(db):
    out = {}
    for s in ('', '-wal', '-shm', '-journal'):
        p = db + s
        if os.path.lexists(p):
            st = os.lstat(p)
            out[s or 'main'] = (sha(Path(p).read_bytes()) if st.st_mode & 0o400 else 'unreadable', st.st_size, st.st_mtime_ns, st.st_ino, st.st_mode)
    return out


def control_sum(db, sides):
    """An ordinary read of a COPY, in another directory, so the source files stay untouched: what the data really is."""
    tmp = tempfile.mkdtemp(dir=os.environ.get('TMPDIR', '/tmp'))
    for s in sides:
        if os.path.exists(db + s):
            shutil.copyfile(db + s, tmp + '/c.sqlite3' + s)
    con = sqlite3.connect(tmp + '/c.sqlite3')
    total = con.execute("SELECT COALESCE(SUM(reserved_bytes),0) FROM reservations WHERE state IN ('ACTIVE','HELD')").fetchone()[0]
    con.close()
    shutil.rmtree(tmp)
    return total


def scenario_wal():
    fx = new_fx()
    ns = compile_stdin(fx.payload())
    WAL_RESULTS.update(python=sys.version, sqlite_version=sqlite3.sqlite_version, sqlite_source_id=sqlite3.connect(':memory:').execute('SELECT sqlite_source_id()').fetchone()[0],
                       uri='file:<db>?mode=ro&immutable=1', function='isolation_ledger of remote_g2_preflight_fix1.py, compiled from the stdin bytes', data='synthetic', cases={})

    def run_case(name, prepare):
        db = fx.iso + '/w_%s/led.sqlite3' % name
        prepare(db)
        before, listing = side_files(db), sorted(os.listdir(os.path.dirname(db)))
        row = ns['isolation_ledger'](db)
        same = before == side_files(db) and listing == sorted(os.listdir(os.path.dirname(db)))
        check('WAL %s: no source file changed or created by the read (bytes, size, mtime, inode, mode)' % name, same, (before, side_files(db)))
        WAL_RESULTS['cases'][name] = {'reserved_read': row.get('active_held_reserved_sum'), 'tables': row.get('tables'), 'error': row.get('error'), 'read_view': row.get('read_view'),
                                      'side_files_nonempty': row.get('side_files_nonempty'), 'shm_without_wal': row.get('shm_without_wal'), 'stat_stable': row['stat_before'] == row['stat_after'],
                                      'side_sizes': {k: v[1] for k, v in before.items()}, 'source_unchanged': same}
        return db, row

    db, row = run_case('wal_only', lambda d: make_wal_db(d))
    full, main_only = control_sum(db, ('', '-wal', '-shm')), control_sum(db, ('',))
    check('WAL fixture: the 5,000 B reservation exists only in the committed, uncheckpointed WAL', full == 5100 and main_only == 100, (full, main_only))
    seen = row.get('active_held_reserved_sum')
    WAL_RESULTS['cases']['wal_only'].update(control_ordinary_read_of_copy=full, control_main_file_only_copy=main_only, wal_only_row_seen_by_tool=None if seen is None else seen == full)
    check('WAL recorded: whether the tool read saw the WAL-only row is an observation of this SQLite', seen in (100, 5100), seen)
    check('WAL non-empty: read view unconfirmed, whichever value came back', row['read_view'] == 'unconfirmed_side_data' and row['side_files_nonempty'] == ['-wal'], row)

    db, row = run_case('wal_without_shm', lambda d: (make_wal_db(d), os.unlink(d + '-shm')))
    check('WAL present, SHM absent: read view unconfirmed', row['read_view'] == 'unconfirmed_side_data', row)

    db, row = run_case('shm_without_wal', lambda d: (make_wal_db(d), os.unlink(d + '-wal')))
    check('SHM present, WAL absent: no side data for the view to lack, and the odd pair is recorded', row['read_view'] == 'no_side_data' and row['shm_without_wal'] is True, row)

    db, row = run_case('checkpointed_nonempty_wal', lambda d: make_wal_db(d, 'checkpointed'))
    WAL_RESULTS['cases']['checkpointed_nonempty_wal'].update(control_main_file_only_copy=control_sum(db, ('',)))
    check('WAL non-empty but already checkpointed: the main file holds the row, so non-empty is not the same as uncheckpointed', control_sum(db, ('',)) == 5100 and os.path.getsize(db + '-wal') > 0)
    check('WAL non-empty but checkpointed: the stat rows cannot tell, so still unconfirmed, not failed', row['read_view'] == 'unconfirmed_side_data' and 'error' not in row, row)

    db, row = run_case('empty_wal', lambda d: make_wal_db(d, 'empty_wal'))
    check('WAL empty: no side data, total read', row['read_view'] == 'no_side_data' and row.get('active_held_reserved_sum') == 100, row)

    def journal_case(d):
        os.makedirs(os.path.dirname(d))
        fx.ledger_db(d, [('ACTIVE', 7, 0)])
        Path(d + '-journal').write_bytes(b'j' * 512)
    db, row = run_case('nonempty_journal', journal_case)
    check('a non-empty rollback journal: read view unconfirmed', row['read_view'] == 'unconfirmed_side_data' and row['side_files_nonempty'] == ['-journal'], row)

    db, row = run_case('wal_unreadable', lambda d: (make_wal_db(d), os.chmod(d + '-wal', 0)))
    check('WAL unreadable by mode: read view unconfirmed, never confirmed', row['read_view'] == 'unconfirmed_side_data', row)

    db = fx.iso + '/w_main_unreadable/led.sqlite3'
    make_wal_db(db)
    os.chmod(db, 0)
    row = ns['isolation_ledger'](db)
    WAL_RESULTS['cases']['main_unreadable'] = {'error': row.get('error'), 'read_view': row.get('read_view')}
    check('main file unreadable: error row, no reading', 'error' in row and 'active_held_reserved_sum' not in row, row)

    db = fx.iso + '/w_dir_unsearchable/led.sqlite3'
    make_wal_db(db)
    os.chmod(os.path.dirname(db), 0)
    row = ns['isolation_ledger'](db)
    check('directory not searchable: side stats are errors, not absent', isinstance(row['stat_before']['-wal'], dict) and 'error' in row, row)
    WAL_RESULTS['cases']['dir_unsearchable'] = {'error': row.get('error'), 'stat_before_wal': row['stat_before']['-wal']}
    os.chmod(os.path.dirname(db), 0o755)
    done(fx)

    # through a whole run: the affected gates are not passed, whatever the configured value is, and the file is not called bad
    fx = new_fx()
    fx.cfg_doc['external_inflight_bytes'] = 10 ** 11
    fx.write_cfg()
    make_wal_db(fx.iso + '/a/pending.sqlite3')
    s = Scenario(fx)
    iso = s.row('isolation_ledgers', 'summary')
    check('WAL in a run: read complete, view not confirmed, no total', iso['read_complete'] is True and iso['complete'] is False and iso['fresh_active_held_reserved_total'] is None and iso['view_unconfirmed_count'] == 1, iso)
    check('WAL in a run: disk gates unknown although the configured value is large; the max is no proof', s.crit['gate_realtime'] is None and s.crit['gate_completion'] is None and s.crit['four_gates_passed'] is None and s.verdict['four_gates']['inputs']['external_used'] is None, s.crit)
    check('WAL in a run: unknown, not a stop; stage gates still computed; read criterion True', s.crit['isolation_read_view_confirmed'] is None and s.crit['isolation_ledgers_all_read'] is True and s.crit['gate_stage_next'] is True and s.verdict['overall'] == 'UNKNOWN_PRESENT', s.verdict['false'])
    check('WAL in a run: the SQLite version is reported', iso['sqlite_version'] == sqlite3.sqlite_version)
    done(fx)
    fx = new_fx()
    make_wal_db(fx.iso + '/a/flat.sqlite3', 'empty_wal')
    s = Scenario(fx)
    check('empty WAL in a run: not treated as a problem; total includes it; all criteria True', s.row('isolation_ledgers', 'summary')['fresh_active_held_reserved_total'] == 800 and s.verdict['overall'] == 'ALL_CRITERIA_TRUE', (s.verdict['false'], s.verdict['unknown']))
    done(fx)

    # a side file or the main file changing during the read
    for suffix, label in (('', 'main file'), ('-wal', 'WAL'), ('-shm', 'SHM')):
        fx = new_fx()
        target = fx.iso + '/a/mv.sqlite3'
        make_wal_db(target, 'empty_wal')

        def hook(ns, target=target, suffix=suffix):
            real = ns['side_stats']
            seen = {'n': 0}

            def wrapped(db):
                got = real(db)
                if db == target:
                    seen['n'] += 1
                    if seen['n'] == 1:
                        with builtins.open(db + suffix, 'ab') as fh:
                            fh.write(b'c' * 4096)
                return got
            ns['side_stats'] = wrapped
        s = Scenario(fx, ns_hook=hook)
        iso = s.row('isolation_ledgers', 'summary')
        check('%s changed during the read: no total, gates unknown' % label, iso['read_complete'] is False and target in iso['problem_files'] and iso['fresh_active_held_reserved_total'] is None and s.crit['four_gates_passed'] is None, iso)
        done(fx)


def scenario_plan_rows():
    """fix1 note item 1: identities.json, provenance size, batch inputs, the 0008 record, the batch-6 reference, background rows."""
    fx = new_fx()
    s = Scenario(fx)
    check('plan rows: all True in the clean case', all(s.crit[k] is True for k in ('identities_sha_equal', 'batch_inputs_sha_equal', 'existing_acceptance_record_sha_equal', 'reference_h5_sha_equal', 'reference_file_list_sha_equal', 'provenance_size_equals_registered')), s.crit)
    opened = [e[1] for e in s.audit if e[0] == 'open' and e[3] is not None]
    check('reference files are opened by the long-read function, once each', opened.count(fx.reference['h5']['path']) == 1 and opened.count(fx.reference['file_list']['path']) == 1, opened)
    rr = s.row('reference_read', 'h5')
    check('reference H5 is its own group: limit = its bound size, bytes read = that size', rr['limit_bytes'] == fx.reference['h5']['bytes'] == rr['bytes_read'] and rr['sha256'] == fx.reference['h5']['sha256'], rr)
    check('background rows exist at both ends and no criterion reads them', s.row('background_start', 'meminfo') and s.row('background_end', 'oomctl') and not [c for c in s.verdict['criteria'] if 'background' in c['criterion'] or 'oom' in c['criterion'] or 'meminfo' in c['criterion']])
    check('background: lifecycle of three levels asked, through the whitelist', all(s.row('background_start', 'lifecycle_' + x) for x in ('user_slice', 'user_service', 'app_slice')))
    s.common('plan-rows')
    done(fx)
    for label, prepare, crit, want in (
            ('identities.json with other bytes', lambda fx: fx.bound_inputs[0].update(sha256='0' * 64), 'identities_sha_equal', False),
            ('a batch input with other bytes', lambda fx: Path(fx.P, 'inputs/a_targets').write_bytes(b'other'), 'batch_inputs_sha_equal', False),
            ('a batch input absent', lambda fx: os.unlink(fx.P + '/inputs/dataset_mapping'), 'batch_inputs_sha_equal', False),
            ('a batch input a symlink', lambda fx: (os.unlink(fx.P + '/inputs/scene_manifest'), os.symlink('/etc/passwd', fx.P + '/inputs/scene_manifest')), 'batch_inputs_sha_equal', None),
            ('the 0008 record with other bytes', lambda fx: Path(fx.bound_inputs[-1]['path']).write_bytes(b'x'), 'existing_acceptance_record_sha_equal', False),
            ('the 0008 record absent', lambda fx: os.unlink(fx.bound_inputs[-1]['path']), 'existing_acceptance_record_sha_equal', False),
            ('reference H5 with other bytes of the same size', lambda fx: Path(fx.reference['h5']['path']).write_bytes(b'z' * fx.reference['h5']['bytes']), 'reference_h5_sha_equal', False),
            ('reference H5 of another size', lambda fx: Path(fx.reference['h5']['path']).write_bytes(b'z'), 'reference_h5_sha_equal', False),
            ('reference file_list absent', lambda fx: os.unlink(fx.reference['file_list']['path']), 'reference_file_list_sha_equal', None),
            ('reference file_list a symlink', lambda fx: (os.unlink(fx.reference['file_list']['path']), os.symlink('/etc/passwd', fx.reference['file_list']['path'])), 'reference_file_list_sha_equal', None)):
        fx = new_fx()
        prepare(fx)
        s = Scenario(fx)
        check('plan rows: %s -> %s' % (label, want), s.crit[crit] is want and s.verdict['overall'] != 'ALL_CRITERIA_TRUE', s.crit[crit])
        done(fx)
    fx = new_fx()
    p = fx.payload()
    p['provenance'] = dict(p['provenance'], bytes=1)
    s = Scenario(fx, payload=p)
    check('plan rows: provenance size differs from the registered one -> False, file not opened', s.crit['provenance_size_equals_registered'] is False and not [e for e in s.audit if e[0] == 'open' and e[1] == fx.out + '/provenance.jsonl'])
    done(fx)
    # a reference growing during its read
    fx = new_fx()
    store = {}

    def hook(ns, target=fx.reference['file_list']['path'], store=store):
        ns['open'] = hooked('grow', target, store)
        ns['H5_BLOCK'] = 4  # the small file needs a second read for the event to fire
    s = Scenario(fx, ns_hook=hook)
    rr = s.row('reference_read', 'file_list')
    check('reference growing during its read: no SHA, judged False', rr.get('sha256') is None and rr.get('incomplete_reason') == 'changed_during_read' and s.crit['reference_file_list_sha_equal'] is False, rr)
    done(fx)


def gates_status(**over):
    st = {'complete': True, 'ok': True, 'stages': {'autobot_h5': {'cap_bytes': 1000, 'committed_bytes': 100, 'fixed_overhead_bytes': 10, 'reserved_bytes': 50}}, 'inflight_unwritten_bytes': 20,
          'reserve_free_bytes': FLOOR, 'active_held_rows': [{'stage': 'autobot_h5', 'state': 'ACTIVE', 'reserved_bytes': 50, 'actual_written_bytes': 30}]}
    st.update(over)
    return st


def scenario_gates():
    f = RUN.four_gates
    free = FLOOR + 1000
    r = f(gates_status(), free, 100, 50, SB)
    check('gates: pass with room', r['passed'] is True and all(v is True for v in r['gates'].values()), r['gates'])
    r = f(gates_status(), FLOOR + 119, 100, 50, SB)
    check('gates: one byte short on disk (free - 20 - 100 < floor): False, both disk gates', r['passed'] is False and r['gates']['realtime'] is False and r['gates']['completion'] is False and r['gates']['stage_next'] is True)
    r = f(gates_status(), FLOOR + 120, 100, 50, SB)
    check('gates: exactly at the floor: True', r['passed'] is True)
    r = f(gates_status(), FLOOR + 125, 100, 106, SB)
    check('gates: fresh above configured decides (external 106)', r['passed'] is False and r['inputs']['external_used'] == 106)
    st = gates_status(stages={'autobot_h5': {'cap_bytes': 159, 'committed_bytes': 100, 'fixed_overhead_bytes': 10, 'reserved_bytes': 50}})
    r = f(st, free, 100, 50, SB)
    check('gates: stage over cap by one (100 + 50 + 10 > 159): False, both stage gates, disk gates still True', r['passed'] is False and r['gates']['stage_next'] is False and r['gates']['stage_completion'] is False and r['gates']['realtime'] is True)
    st = gates_status(stages={'autobot_h5': {'cap_bytes': 1000, 'committed_bytes': 0, 'fixed_overhead_bytes': 0, 'reserved_bytes': 50}, 'x': {'cap_bytes': 1, 'committed_bytes': 5, 'fixed_overhead_bytes': 0, 'reserved_bytes': 0}})
    r = f(st, free, 100, 50, SB)
    check('gates: another stage over its cap also fails: every stage is looked at', r['passed'] is False and r['gates']['stage_next'] is False and r['gates']['stage_completion'] is False)
    for label, kw in (('free missing', {'free': None}), ('free not an int', {'free': 1.5}), ('configured missing', {'configured': None}), ('fresh missing', {'fresh': None}), ('fresh True', {'fresh': True})):
        args = dict(status=gates_status(), free=free, configured=100, fresh=50)
        args.update(kw)
        r = f(args['status'], args['free'], args['configured'], args['fresh'], SB)
        check('gates: %s: disk gates unknown, never passed, stage gates computed' % label, r['passed'] is None and r['gates']['realtime'] is None and r['gates']['stage_next'] is True, r['gates'])
    r = f(None, free, 100, 50, SB)
    check('gates: no status: all unknown', r['passed'] is None and all(v is None for v in r['gates'].values()))
    r = f(gates_status(complete=False), free, 100, 50, SB)
    check('gates: status incomplete: stage gates unknown', r['gates']['stage_next'] is None and r['passed'] is None)
    r = f(gates_status(stages={'other': {'cap_bytes': 1, 'committed_bytes': 0, 'fixed_overhead_bytes': 0, 'reserved_bytes': 0}}), free, 100, 50, SB)
    check('gates: autobot_h5 stage missing: stage gates unknown', r['gates']['stage_next'] is None and r['passed'] is None)
    r = f(gates_status(stages={'autobot_h5': {'cap_bytes': 1000, 'committed_bytes': 100, 'fixed_overhead_bytes': 10}}), free, 100, 50, SB)
    check('gates: a stage field missing: stage gates unknown', r['gates']['stage_next'] is None)
    r = f(gates_status(reserve_free_bytes=FLOOR - 1), free, 100, 50, SB)
    check('gates: reserve differs from FLOOR: nothing passes', r['passed'] is None and r['gates']['realtime'] is None and r['missing_inputs'])
    r = f(gates_status(inflight_unwritten_bytes=21), free, 100, 50, SB)
    check('gates: in-flight differs from the rows: stage gates unknown, recorded', r['gates']['stage_next'] is None and r['status_consistency']['in_flight']['equal'] is False and r['passed'] is None)
    r = f(gates_status(active_held_rows=[]), free, 100, 50, SB)
    check('gates: reserved differs from the rows: unknown', r['gates']['stage_next'] is None and r['status_consistency']['autobot_h5']['equal'] is False)
    r = f(gates_status(), 10, 100, 50, SB)
    check('gates: negative projection is a False, not an error', r['passed'] is False and r['evaluate_full']['projected_realtime_free'] < 0)
    # disk False with stage unknown: a definite failure stays False
    r = f(gates_status(complete=False), FLOOR, 100, 50, SB)
    check('gates: a definite False stays False when another input is missing', r['passed'] is False and r['gates']['realtime'] is False)


def scenario_acceptance():
    fx = new_fx()
    s = Scenario(fx)
    check('acceptance: four separate rows', all(s.row('acceptance_dirs', x) for x in ('control_root', 'acceptance_root', 'token_dir', 'acceptance_record')))
    check('acceptance: root present and token absent is a pass of each, separately', s.crit['acceptance_root_present'] is True and s.crit['acceptance_token_dir_absent'] is True and s.crit['acceptance_record_absent'] is True)
    check('acceptance: nothing created', not os.path.lexists(fx.ctrl + '/acceptance/' + TOKEN) and s.tree_unchanged)
    done(fx)
    fx = new_fx()
    os.makedirs(fx.ctrl + '/acceptance/' + TOKEN)
    s = Scenario(fx)
    check('acceptance: token dir exists: False for it, record still absent', s.crit['acceptance_token_dir_absent'] is False and s.crit['acceptance_record_absent'] is True and s.verdict['overall'] == 'STOP')
    done(fx)
    fx = new_fx()
    Path(fx.ctrl, 'acceptance/ACCEPTANCE_%s.json' % TOKEN).write_bytes(b'{}')
    s = Scenario(fx)
    check('acceptance: the record exists: False for it, token dir still absent', s.crit['acceptance_record_absent'] is False and s.crit['acceptance_token_dir_absent'] is True)
    done(fx)
    fx = new_fx()
    os.unlink(fx.bound_inputs[-1]['path'])
    os.rmdir(fx.ctrl + '/acceptance')
    s = Scenario(fx)
    check('acceptance: root absent: root False, token and record confirmed absent', s.crit['acceptance_root_present'] is False and s.crit['acceptance_token_dir_absent'] is True and s.row('acceptance_dirs', 'token_dir')['state'] == 'confirmed_absent')
    done(fx)
    fx = new_fx()
    os.chmod(fx.ctrl + '/acceptance', 0)
    s = Scenario(fx)
    check('acceptance: root not searchable: token and record read_failed, not absent, judged unknown', s.row('acceptance_dirs', 'token_dir')['state'] == 'read_failed' and s.crit['acceptance_token_dir_absent'] is None and s.crit['acceptance_record_absent'] is None, s.row('acceptance_dirs', 'token_dir'))
    os.chmod(fx.ctrl + '/acceptance', 0o755)
    done(fx)
    fx = new_fx()
    os.symlink('/etc', fx.ctrl + '/acceptance/' + TOKEN)
    s = Scenario(fx)
    check('acceptance: token dir is a symlink: not_checked, unknown, never absent', s.row('acceptance_dirs', 'token_dir')['state'] == 'not_checked' and s.crit['acceptance_token_dir_absent'] is None)
    done(fx)


def scenario_other():
    fx = new_fx()
    os.chmod(fx.code + '/x2.py', 0o644)
    Path(fx.code, 'x2.py').write_bytes(b'# other\n')
    os.makedirs(fx.code + '/__pycache__')
    s = Scenario(fx)
    check('code: a changed file, its mode and an extra directory are each False', s.crit['code_sha_equal'] is False and s.crit['code_mode_0444'] is False and s.crit['code_dir_exact_names'] is False)
    done(fx)
    fx = new_fx()
    p = fx.payload()
    Path(fx.rdir, 'BATCH_RECEIPT.json').write_bytes(fx.receipt_raw + b' ')
    s = Scenario(fx, payload=p)
    check('receipt with other bytes: SHA False, close_held not used', s.crit['receipt_sha'] is False and s.crit['receipt_close_held_of_this_token'] is None)
    done(fx)
    fx = new_fx()
    Path(fx.out, 'supervisor_receipt_x.json').write_bytes(b'{}')
    fx.freeze_tree()
    fx.write_receipt()
    s = Scenario(fx)
    check('product holds a forbidden name, 9 files: listing False', s.crit['product_listing'] is False)
    done(fx)
    # a payload that does not describe one batch: every bound section refused
    fx = new_fx()
    p = fx.payload()
    p['batch'] = dict(p['batch'], output_root=fx.P + '/data/h5/train-s02-batch-0002-autobot-full')
    s = Scenario(fx, payload=p, server=False)
    bound = [r for r in s.rows if r['section'] in ('base_config', 'history_files', 'tree_before', 'h5_long_read', 'code_files', 'isolation_ledgers') and r.get('refused') is True]
    check('payload differing from the candidate fields: every batch section refused, no product file touched', len(bound) == 6 and not [e for e in s.audit if e[0] == 'open' and fx.P in e[1]] and s.crit['payload_identity'] is False, bound)
    done(fx)
    fx = new_fx()
    p = fx.payload()
    p['batch'] = dict(p['batch'], token='cd' * 16)
    s = Scenario(fx, payload=p, server=False)
    check('a batch token differing from the candidate acceptance[1], format valid: payload identity False, batch sections refused', s.crit['payload_identity'] is False and s.row('tree_before').get('refused') is True and s.row('h5_long_read').get('refused') is True)
    done(fx)
    # bounded outputs
    fx = new_fx()
    ns = compile_stdin(fx.payload())
    res = {'x': [{'pid': i} for i in range(ns['REC_ROWS'] + 5)], 'stop_reasons': []}
    res = ns['bound_rec_lists'](res)
    check('scan rows are capped, the count stays whole, cap_hit set', len(res['x']) == ns['REC_ROWS'] and res['list_counts']['x'] == ns['REC_ROWS'] + 5 and res['cap_hit'] is True and res['complete'] is False)
    done(fx)
    # empty rows: nothing is True
    v = RUN.judge([], fx.payload() if False else new_payload_for_empty(), SB)
    check('no rows at all: nothing True, not a pass', v['overall'] != 'ALL_CRITERIA_TRUE' and not [c for c in v['criteria'] if c['ok'] is True], [c for c in v['criteria'] if c['ok'] is True])
    # the real stdin parses, and its payload is the one the runner built
    check('runner schema: the fixture payload has the keys of build_payload', set(new_payload_for_empty()) == set(real_payload()), sorted(set(new_payload_for_empty()) ^ set(real_payload())))


def one_row(rows, section):
    return next(r for r in rows if r['section'] == section)


def new_payload_for_empty():
    fx = new_fx()
    p = fx.payload()
    done(fx)
    return p


def real_payload():
    base = (T5 / RUN.CANDIDATE_REL).read_bytes()
    cand = json.loads(base.decode('utf-8'))
    scan = json.loads((T5 / RUN.SCAN_PAYLOAD_REL).read_bytes().decode('utf-8'))
    return RUN.build_payload(cand, scan, extras=RUN.gather_extras(cand, T5))


def main(argv):
    check('the bound cross_stage_ledger.py is the one under test', sha(CROSS.read_bytes()) == RUN.CROSS_STAGE_SHA)
    check('the bound shared_budget.py is the one under test', sha((T5 / RUN.SHARED_BUDGET_REL).read_bytes()) == dict(RUN.BINDINGS)[RUN.SHARED_BUDGET_REL])
    check('python of the fixtures has the same minor version as the server (3.10)', sys.version_info[:2] == (3, 10), sys.version)
    for fn in (scenario_ok, scenario_h5_faults, scenario_h5_size, scenario_h5_stop_before_read, scenario_h5_content_differs, scenario_tree_original, scenario_tree_limits, scenario_links,
               scenario_scan, scenario_scan_real_proc, scenario_rpc, scenario_isolation, scenario_wal, scenario_plan_rows, scenario_gates, scenario_acceptance, scenario_other):
        try:
            fn()
        except Exception as exc:
            import traceback
            check('%s ran to its end' % fn.__name__, False, traceback.format_exc()[-1800:])
    failed = [c for c in CHECKS if not c['ok']]
    out = {'total': len(CHECKS), 'passed': len(CHECKS) - len(failed), 'failed': failed, 'checks': [c['check'] for c in CHECKS], 'python': sys.version, 'data': 'synthetic'}
    print(json.dumps({'total': out['total'], 'passed': out['passed'], 'failed': [(c['check'], str(c['detail'])[:600]) for c in failed]}, ensure_ascii=False, indent=0))
    if len(argv) > 1:
        Path(argv[1]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    if len(argv) > 2:
        Path(argv[2]).write_text(json.dumps(WAL_RESULTS, ensure_ascii=False, indent=1), encoding='utf-8')
    return 0 if not failed else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
