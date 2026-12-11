"""CL v0.97 fixture tests of the G1, G3a and G3b remote scripts and the wait wrapper, on a SYNTHETIC tree with a stub SSH (bash + the python stdin) and a stub driver.  Run on Linux (WSL), stdlib only, inside the
private tmpfs and PID namespace:  tests/wsl_private_tmpfs.sh python3 -B -I tests/test_remote_cl97.py <out-json> [group ...]
The stdin is the runner's own: payload line + library + gate.  A test may add one fault text between the library and the gate; the fault text is test code only and never in a delivered stdin.
No network and no server path is touched; every process is started and, at the end of its case, cleaned by this file, in this namespace."""
import base64
import hashlib
import importlib.util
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

HERE = Path(os.environ.get('CL97_DIR_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import runner_common_cl97 as C  # noqa: E402
import run_g1_deploy as RG1  # noqa: E402
import run_g3a_start as RG3A  # noqa: E402
import run_g3b_read as RG3B  # noqa: E402

C.T5 = T5
CROSS = T5.parent / 'task-4' / 'task_C_v1_2' / 'code' / 'cross_stage_ledger.py'
SB_SRC = T5 / 'cl76_supplement_6_7/deploy/task_CL76_supplement_v1/shared_budget.py'
CHECKS = []
TOKEN = 'ab' * 16
PY = '/usr/bin/python3'
FLOOR = 4000000000000
SENT = b'SENTINEL_MUST_NOT_APPEAR_'
BIG_FREE = "import os as _os\nclass _V:\n    f_bavail, f_frsize, f_bfree = %d, 4096, %d\n_os.statvfs = lambda p: _V\n"


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1500]})


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load_cross():
    spec = importlib.util.spec_from_file_location('cross_stage_ledger_bound', str(CROSS))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


CM = load_cross()

STUB_DRIVER = r'''
import hashlib, importlib.util, json, os, sys, time
from pathlib import Path


def load_config(path, digest):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise SystemExit('config SHA mismatch')
    cfg = json.loads(raw)
    if cfg.get('stub_fail_load'):
        raise SystemExit('stub load_config refusal')
    return cfg


def write_new(p, b):
    with open(p, 'xb') as fh:
        fh.write(b)


def main(argv):
    cfgpath, digest, bid, token, out, tree, manifest = argv[2:9]
    load_config(cfgpath, digest)
    ctrl = os.getcwd()
    stub = json.loads(Path(ctrl, '..', 'stub.json').read_bytes())
    spec = importlib.util.spec_from_file_location('c', stub['cross'])
    mod = importlib.util.module_from_spec(spec)
    sys.modules['c'] = mod
    spec.loader.exec_module(mod)
    refs = mod._processes_referencing(Path(out), {os.getpid()})
    Path(ctrl, '..', 'refs.json').write_text(json.dumps({'refs': refs, 'argv': argv}))
    print(json.dumps({'event': 'stub_started', 'pid': os.getpid()}), flush=True)
    mode = stub['mode']
    if mode == 'early_exit':
        raise SystemExit(stub.get('message', 'stub refusal'))
    if mode == 'sig9':
        os.kill(os.getpid(), 9)
    time.sleep(stub.get('sleep', 0))
    if mode == 'sleep_rc':
        return stub.get('rc', 0)
    run = Path(ctrl, 'acceptance', token, 'run-%d' % time.time_ns())
    run.mkdir(parents=True)
    es, ver = b'{"expected": 1}', b'{"status": "PASS", "version": "v2.2"}'
    for name, data in (('expected_set.json', es), ('verification.json', ver), ('plan_accept_expect.json', b'{}'), ('plan_accept_verify.json', b'{}'), ('shell_accept_expect.stderr', b''), ('shell_accept_verify.stderr', b''),
                       ('supervisor_receipt_accept_expect.json', b'{}'), ('supervisor_receipt_accept_verify.json', b'{}')):
        write_new(run / name, data)
    if stub.get('big_report'):
        write_new(run / 'ACCEPT_RESIDUAL_REPORT.json', b' ' * stub['big_report'])
        return 1
    ident = {'h5_sha256': stub['h5_sha'], 'provenance_sha256': 'pp', 'tree_state': {'tree_state_sha256': tree}}
    diff = {'S_count': 3, 'A_count': 3, 'counts': {'x': 1}}
    result = 'PASS' if mode == 'pass' else 'REFUSED'
    report = {'result': result, 'problems': [] if mode == 'pass' else ['stub problem'], 'identity_after': ident, 'layers': {'a_files': {'identity_before': ident}, 'c_rules': {'judgement': {'report': {'difference_report': diff}}}}}
    raw = json.dumps(report, sort_keys=True, indent=1).encode()
    write_new(run / 'ACCEPT_RESIDUAL_REPORT.json', raw)
    if mode != 'pass':
        return 1
    rec = {'schema': 'cl75-acceptance-v1', 'result': 'PASS', 'token': token, 'batch_id': bid, 'task_id': stub['task'], 'output_root': out, 'artifact_id': stub['close'].get('artifact_id'), 'close_held': stub['close'],
           'h5_sha256': stub['h5_sha'], 'provenance_sha256': 'pp', 'tree_state_sha256': tree, 'expected_set_sha256': hashlib.sha256(es).hexdigest(), 'verification_report_sha256': hashlib.sha256(ver).hexdigest(), 'verification_version': 'v2.2',
           'counts': {'S': 3, 'A': 3, 'x': 1, 'membership_mismatch': 0, 'numeric_out_of_rule': 0, 'numeric_released_by_ruling': 0}, 'ruling_id': None, 'rule_version': stub['rule'], 'approved_contract_sha256': stub['contract'],
           'driver_version': 'cl75-serial-v4.1', 'config_sha256': digest, 'report_sha256': hashlib.sha256(raw).hexdigest(),
           'ledger_row_at_acceptance': {'token': token, 'state': 'CLOSED_RESIDUAL', 'actual_written_bytes': stub['actual'], 'task_id': stub['task'], 'output_root': out}}
    write_new(Path(ctrl, 'acceptance', 'ACCEPTANCE_%s.json' % token), json.dumps(rec, sort_keys=True, indent=1).encode())
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
'''


class Fx:
    """One synthetic project tree, one ledger socket, one payload.  All data is synthetic."""

    def __init__(self, base):
        self.base = Path(base)
        self.P = str(self.base / 'proj')
        self.ctrl = self.P + '/runtime/ctl'
        self.code = self.P + '/code/v41'
        self.cdir = self.P + '/code/c'
        self.uni = self.P + '/iso_src'
        self.iso = self.P + '/isolation'
        self.batch = 'train-s02-batch-0001'
        self.task = 'task-1'
        self.actual = 700
        self.out = self.P + '/data/h5/' + self.batch + '-autobot-full'
        self.sock = str(self.base / 's.sock')
        for d in (self.ctrl + '/acceptance', self.code + '/ruling', self.cdir, self.uni + '/unitraj/datasets', self.iso + '/a', self.out, self.P + '/inputs'):
            os.makedirs(d)
        h5 = SENT + b'x' * 4096
        Path(self.out, '0.h5').write_bytes(h5)
        self.h5_sha, self.h5_bytes = sha(h5), len(h5)
        plan = json.dumps({'batches': [{'target_artifact': {'path': self.out + '/0.h5', 'sha256': self.h5_sha}}]}).encode()
        Path(self.out, 'checker_plan.json').write_bytes(plan)
        self.plan_sha = sha(plan)
        self.prov_data = SENT + b'q'
        for n, b in (('file_list.pkl', SENT + b'p'), ('provenance.jsonl', self.prov_data), ('full_sample.json', b'{}'), ('identities.json', b'{}'), ('native.log', b'n'), ('receipt_like.txt', b'r')):
            Path(self.out, n).write_bytes(b)
        self.code_files = []
        self._code(self.code, 'serial_driver.py', 'code_dir', STUB_DRIVER.encode())
        self._code(self.code, 'shared_budget.py', 'code_dir', SB_SRC.read_bytes())
        self._code(self.code, 'x1.py', 'code_dir')
        self._code(self.code, 'ruling/a.md', 'code_dir')
        self._code(self.uni, 'unitraj/datasets/common_utils.py', 'unitraj_root')
        self._code(self.cdir, 'cross_stage_ledger.py', 'c_dir')
        self.bound_inputs = [{'path': self.out + '/identities.json', 'rel': 'identities.json', 'sha256': sha(b'{}'), 'group': 'identities'}]
        for n in ('scene_manifest', 'start_tokens'):
            data = ('synthetic %s' % n).encode()
            Path(self.P, 'inputs', n).write_bytes(data)
            self.bound_inputs.append({'path': self.P + '/inputs/' + n, 'rel': n, 'sha256': sha(data), 'group': 'batch_input'})
        self.manifest_sha = self.bound_inputs[1]['sha256']
        old = self.ctrl + '/acceptance/ACCEPTANCE_' + 'ef' * 16 + '.json'
        Path(old).write_bytes(b'{"old": 1}')
        self.bound_inputs.append({'path': old, 'rel': 'acceptance_record_0008', 'sha256': sha(b'{"old": 1}'), 'group': 'acceptance_existing'})
        self.tree = CM._tree_state(Path(self.out))
        self.close = {'token': TOKEN, 'state': 'CLOSED_RESIDUAL', 'files_modified_or_deleted': False, 'committed_residual_bytes': self.actual, 'artifact_id': 'art', 'worker_exit_proof': {'mode': 'PID_START_IDENTITY_EXITED'}, 'residual': dict(self.tree)}
        self.rdir = self.ctrl + '/' + self.batch + '/run-1'
        os.makedirs(self.rdir)
        self.receipt_raw = json.dumps({'steps': [{'step': 'close_held', 'result': self.close}]}).encode()
        Path(self.rdir, 'BATCH_RECEIPT.json').write_bytes(self.receipt_raw)
        self.base_cfg_raw = json.dumps({'endpoint': {'kind': 'unix', 'path': self.sock}, 'external_inflight_bytes': 1000, 'acceptance': [{'batch_id': 'train-s02-batch-0008'}]}).encode()
        Path(self.ctrl, 'serial_config_c2r_v4_1.json').write_bytes(self.base_cfg_raw)
        self.a1 = {'batch_id': self.batch, 'close_receipt': {'path': self.rdir + '/BATCH_RECEIPT.json', 'sha256': sha(self.receipt_raw)}, 'expected_tree_state_sha256': self.tree['tree_state_sha256'], 'output_root': self.out, 'token': TOKEN}
        self.cfg_doc = {'endpoint': {'kind': 'unix', 'path': self.sock}, 'external_inflight_bytes': 1000, 'acceptance': [{'batch_id': 'train-s02-batch-0008'}, self.a1], 'python': PY}
        self.cfg_raw = json.dumps(self.cfg_doc, sort_keys=True).encode()
        self.status = {'schema': 's', 'stages': {'autobot_h5': {'cap_bytes': 10 ** 12, 'committed_bytes': 5 * 10 ** 9, 'fixed_overhead_bytes': 4096, 'reserved_bytes': 300}}, 'current_free_bytes': 1, 'inflight_unwritten_bytes': 100, 'reserve_free_bytes': FLOOR,
                       'reservations': [{'token': TOKEN, 'task_id': self.task, 'stage': 'autobot_h5', 'component': 'c', 'output_root': self.out, 'reserved_bytes': 777, 'actual_written_bytes': self.actual, 'state': 'CLOSED_RESIDUAL'},
                                        {'token': 'cd' * 16, 'task_id': 't2', 'stage': 'autobot_h5', 'component': 'c', 'output_root': self.P + '/o2', 'reserved_bytes': 300, 'actual_written_bytes': 200, 'state': 'ACTIVE'}]}
        con = sqlite3.connect(self.iso + '/a/snap.sqlite3')
        con.execute('CREATE TABLE reservations (reserved_bytes INT, actual_written_bytes INT, state TEXT)')
        con.execute("INSERT INTO reservations VALUES (500, 100, 'ACTIVE')")
        con.commit()
        con.close()
        self.stub = {'mode': 'pass', 'sleep': 0, 'cross': str(CROSS), 'task': self.task, 'close': self.close, 'h5_sha': self.h5_sha, 'rule': 'rule-x', 'contract': 'contract-x', 'actual': self.actual}
        self.write_stub()
        self.server = None
        self.start_ledger()
        self.pids = []

    def _code(self, base, rel, group, data=None):
        data = data if data is not None else ('# synthetic %s\n' % rel).encode()
        p = Path(base, rel)
        p.write_bytes(data)
        if group == 'code_dir':
            p.chmod(0o444)
        self.code_files.append({'path': base + '/' + rel, 'rel': rel, 'sha256': sha(data), 'group': group})

    def write_stub(self):
        Path(self.P, 'runtime', 'stub.json').write_text(json.dumps(self.stub))

    def start_ledger(self):
        srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        srv.bind(self.sock)
        srv.listen(8)
        self.server = srv

        def loop():
            while True:
                try:
                    c, _ = srv.accept()
                except OSError:
                    return
                with c:
                    if c.makefile('rb').readline():
                        c.sendall((json.dumps({'ok': True, 'result': self.status}) + '\n').encode())
        threading.Thread(target=loop, daemon=True).start()

    def stop_ledger(self):
        self.server.shutdown(socket.SHUT_RDWR)
        self.server.close()

    def deployed_path(self):
        return self.ctrl + '/' + C.DEPLOYED_NAME

    def deploy(self):
        p = Path(self.deployed_path())
        p.write_bytes(self.cfg_raw)
        p.chmod(0o444)

    def base_payload(self):
        return {'tool_version': 'test', 'candidate': {'label': 'x', 'acceptance_1': self.a1},
                'batch': {'batch_id': self.batch, 'token': TOKEN, 'output_root': self.out, 'close_receipt': self.a1['close_receipt'], 'expected_tree_state_sha256': self.tree['tree_state_sha256'], 'task_id': self.task},
                'base_config': {'path': self.ctrl + '/serial_config_c2r_v4_1.json', 'sha256': sha(self.base_cfg_raw)}, 'deployed_config': {'path': self.deployed_path(), 'sha256': sha(self.cfg_raw), 'bytes': len(self.cfg_raw)},
                'checker_plan': {'name': 'checker_plan.json', 'sha256': self.plan_sha, 'target_sha256': self.h5_sha}, 'h5': {'name': '0.h5', 'bytes': self.h5_bytes}, 'provenance': {'name': 'provenance.jsonl', 'bytes': len(self.prov_data)},
                'bound_inputs': self.bound_inputs, 'project_root': self.P, 'control_dir': self.ctrl, 'code_dir': self.code, 'endpoint': {'kind': 'unix', 'path': self.sock}, 'python': PY, 'code_files': self.code_files, 'isolation_root': self.iso,
                'target_roots': [self.P + '/data/h5', self.ctrl, self.code, self.iso], 'ledger_daemon_argv': ['never-this'], 'watch_names': ['serial_driver.py'], 'account': __import__('pwd').getpwuid(os.getuid()).pw_name, 'hostname': socket.gethostname(),
                'g2_accepted_identity': {'pid': 1510837, 'start_ticks': 690467013}, 'product_files': 8, 'ledger_actual_bytes': self.actual, 'scene_manifest_sha256': self.manifest_sha, 'remote_script_sha256': 'f' * 64}

    def payload(self, gate, observe=1.5, step=0.2):
        p = self.base_payload()
        if gate == 'g1':
            p.update(gate='g1', config_b64=base64.b64encode(self.cfg_raw).decode())
        elif gate == 'g3a':
            w = C.WRAPPER_SCRIPT.read_bytes()
            p.update(gate='g3a', driver_subcommand='accept-residual', driver_argv=[PY, '-B', '-I', self.code + '/serial_driver.py', 'accept-residual', self.deployed_path(), sha(self.cfg_raw), self.batch, TOKEN, self.out, self.tree['tree_state_sha256'], self.manifest_sha],
                     launcher={'dir_name': C.LAUNCHER_DIR_NAME, 'wrapper_b64': base64.b64encode(w).decode(), 'wrapper_sha256': sha(w), 'observe_seconds': observe, 'observe_step_seconds': step})
        else:
            p.update(gate='g3b', launcher={'dir_name': C.LAUNCHER_DIR_NAME, 'wrapper_sha256': sha(C.WRAPPER_SCRIPT.read_bytes())}, retrieval_caps=dict(C.RETRIEVAL_CAPS), approved_contract_sha256='contract-x', rule_version='rule-x')
        return p

    def ldir(self):
        return self.ctrl + '/acceptance/' + TOKEN + '/' + C.LAUNCHER_DIR_NAME

    def reap(self):
        """Test cleanup only, in this private namespace: nothing of a case outlives it."""
        for pid in self.pids:
            try:
                os.kill(pid, 9)
            except OSError:
                pass
        self.pids = []
        for name in ('started.json',):
            try:
                doc = json.loads(Path(self.ldir(), name).read_bytes())
            except (OSError, ValueError):
                continue
            for who in ('driver', 'wrapper'):
                try:
                    os.kill(doc[who]['pid'], 9)
                except (OSError, KeyError, TypeError):
                    pass


GATE_FILE = {'g1': lambda: RG1.GATE.remote_script, 'g3a': lambda: RG3A.GATE.remote_script, 'g3b': lambda: RG3B.GATE.remote_script}


def stdin_for(gate, payload, fault='', prefix=''):
    lib = C.LIB_SCRIPT.read_bytes()
    g = GATE_FILE[gate]().read_bytes()
    return prefix.encode() + C.stdin_bytes(payload, lib + fault.encode() + b'\n' + g)


def ssh_run(gate, payload, fault='', free=3 * 10 ** 9, timeout=120):
    """The stub SSH: sh -c, as sshd runs it, then the python reading stdin."""
    data = stdin_for(gate, payload, fault, prefix=BIG_FREE % (free, free))
    cp = subprocess.run(['sh', '-c', PY + ' -B -I -S -'], input=data, capture_output=True, timeout=timeout, cwd=str(Path.home()) if Path.home().is_dir() else '/')
    rows, bad = C.jsonl_rows(cp.stdout)
    return cp.returncode, rows, bad, cp.stderr.decode('utf-8', 'replace')


def done_of(rows):
    return C.one(rows, 'done')


def wait_for(cond, limit=15, step=0.05):
    end = time.monotonic() + limit
    while time.monotonic() < end:
        if cond():
            return True
        time.sleep(step)
    return False


def dir_alive(pid):
    try:
        raw = Path('/proc/%d/stat' % pid).read_text()
    except OSError:
        return False
    return raw[raw.rfind(')') + 2:].split()[0] not in ('Z', 'X')


def case(fn):
    def run():
        base = tempfile.mkdtemp(dir='/tmp')
        fx = Fx(base)
        try:
            fn(fx)
        except Exception as exc:
            import traceback
            check(fn.__name__ + ' raised', False, traceback.format_exc()[-1200:] + repr(exc))
        finally:
            fx.reap()
            fx.stop_ledger()
            for root, dirs, files in os.walk(base):
                for d in dirs:
                    try:
                        os.chmod(os.path.join(root, d), 0o755)
                    except OSError:
                        pass
            shutil.rmtree(base, ignore_errors=True)
    run.__name__ = fn.__name__
    return run


# ---------------------------------------------------------------- the own-session gap, pure (approval note item 3)

def lib_ns(fault=''):
    p = {'tool_version': 't', 'batch': {'output_root': '/x', 'token': TOKEN, 'close_receipt': {'path': '/y', 'sha256': '0' * 64}, 'expected_tree_state_sha256': '0' * 64, 'batch_id': 'b'}, 'control_dir': '/c', 'base_config': {'path': '/z'},
         'deployed_config': {'path': '/d'}, 'checker_plan': {'name': 'c'}, 'h5': {'name': '0.h5'}, 'provenance': {'name': 'p'}, 'bound_inputs': [], 'isolation_root': '/i', 'account': 'thsxw', 'g2_accepted_identity': {'pid': 1510837, 'start_ticks': 690467013}, 'code_files': []}
    ns = {'__name__': 'lib_under_test'}
    ns['PAYLOAD_B64'] = base64.b64encode(json.dumps(p).encode()).decode()
    exec(compile(C.LIB_SCRIPT.read_bytes(), 'lib', 'exec'), ns)
    return ns


def good_scan():
    cg = '/user.slice/user-1000.slice/session-7.scope'
    sshd = {'pid': 50, 'comm': 'sshd', 'state': 'S', 'ppid': 40, 'sid': 40, 'start_ticks': 1000, 'uids': [1000] * 4, 'cgroup': cg, 'cmdline': ['sshd: thsxw@notty'], 'unreadable': {'cwd': 'denied', 'exe': 'denied', 'fd': 'denied', 'root': 'denied'}}
    sh = {'pid': 51, 'comm': 'sh', 'state': 'S', 'ppid': 50, 'sid': 51, 'start_ticks': 1001, 'uids': [1000] * 4, 'cgroup': cg, 'cmdline': ['sh', '-c', 'p'], 'unreadable': {}}
    me = {'pid': 52, 'comm': 'python', 'state': 'R', 'ppid': 51, 'sid': 51, 'start_ticks': 1002, 'uids': [1000] * 4, 'cgroup': cg, 'cmdline': ['p'], 'unreadable': {}}
    return {'own_session': [sshd, sh, me], 'own_session_confirmation': 'CONFIRMED (3 processes; chain ends at pid 40 (sshd), effective uid 0)',
            'own_chain': [{'pid': 52, 'ppid': 51, 'start_ticks': 1002}, {'pid': 51, 'ppid': 50, 'start_ticks': 1001}, {'pid': 50, 'ppid': 40, 'start_ticks': 1000}],
            'chain_end': {'pid': 40, 'comm': 'sshd', 'start_ticks': 990, 'uids': [0, 0, 0, 0]},
            'coverage': {'gaps': {'unreadable_same_account': 0, 'status_unreadable': 0, 'exited_during_scan': 0, 'cgroup_unreadable': 0, 'own_session_unreadable': 1}, 'complete_in_scope': False},
            'complete': True, 'ok': True, 'driver_rule_references': [], 'references': [], 'project_processes': [], 'h5_scope_processes': [], 'stop_reasons': []}


def t_gap_pure():
    ns = lib_ns()
    f = lambda s: ns['process_columns'](s, 52, 1000, 'thsxw', {'pid': 1510837, 'start_ticks': 690467013})
    ok, gap = f(good_scan())
    check('gap: applies on the G2 shape with new identities, criterion stays None', ok is None and gap['accepted'] is True and gap['identity']['pid'] == 50, gap)
    check('gap: registers uid, ppid, session scope and chain', gap['identity']['uids'] == [1000] * 4 and gap['identity']['ppid'] == 40 and 'session-7' in gap['identity']['cgroup'] and gap['chain'] == [52, 51, 50], gap)

    def mut(label, fn, want_failed=None):
        s = json.loads(json.dumps(good_scan()))
        fn(s)
        res, g = f(s)
        check('gap refused: ' + label, res is None and g is not None and g['accepted'] is False and (want_failed is None or want_failed in g['failed']), (res, g))
    mut('another unreadable same account', lambda s: s['coverage']['gaps'].__setitem__('unreadable_same_account', 1), 'other_gaps_zero')
    mut('a vanished pid', lambda s: s['coverage']['gaps'].__setitem__('exited_during_scan', 1), 'other_gaps_zero')
    mut('a status gap', lambda s: s['coverage']['gaps'].__setitem__('status_unreadable', 1), 'other_gaps_zero')
    mut('a cgroup gap', lambda s: s['coverage']['gaps'].__setitem__('cgroup_unreadable', 1), 'other_gaps_zero')
    mut('readable reference elsewhere', lambda s: s['references'].append({'pid': 9}), 'no_readable_reference')
    mut('project process', lambda s: s['project_processes'].append({'pid': 9}), 'no_readable_reference')
    mut('h5 scope', lambda s: s['h5_scope_processes'].append({'pid': 9}), 'no_readable_reference')
    mut('list over its cap', lambda s: s.__setitem__('complete', False), 'no_readable_reference')
    mut('scan rule stop', lambda s: s.__setitem__('ok', False), 'scan_rules_ok')
    mut('chain not confirmed', lambda s: s.__setitem__('own_session_confirmation', 'UNCONFIRMED: x'), 'chain_confirmed')
    mut('chain not from this process', lambda s: s['own_chain'].__setitem__(0, {'pid': 99, 'ppid': 51, 'start_ticks': 1}), 'chain_starts_at_this_process')
    mut('chain link broken', lambda s: s['own_chain'][1].__setitem__('ppid', 77), 'chain_links_by_ppid')
    mut('sshd by name but not top of the chain', lambda s: s['own_chain'].pop(), 'gap_row_is_top_of_chain')
    mut('top of chain has other start ticks', lambda s: s['own_chain'][2].__setitem__('start_ticks', 5), 'gap_row_is_top_of_chain')
    mut('uid differs', lambda s: s['own_session'][0].__setitem__('uids', [1000, 1000, 1000, 1001]), 'uids_all_this_account')
    mut('parent not root', lambda s: s['chain_end'].__setitem__('uids', [1000, 1000, 1000, 1000]), 'parent_is_root_sshd')
    mut('parent not sshd', lambda s: s['chain_end'].__setitem__('comm', 'bash'), 'parent_is_root_sshd')
    mut('ppid not the chain end', lambda s: s['own_session'][0].__setitem__('ppid', 41), 'parent_is_root_sshd')
    mut('name of another account', lambda s: s['own_session'][0].__setitem__('cmdline', ['sshd: other@notty']), 'name_is_this_account_sshd')
    mut('not named sshd at the top', lambda s: s['own_session'][0].update(comm='bash', cmdline=['bash']), 'name_is_this_account_sshd')
    mut('cmdline also unreadable', lambda s: s['own_session'][0]['unreadable'].__setitem__('cmdline', 'denied'), 'gap_items_are_restricted_proc_items')
    mut('error other than denied', lambda s: s['own_session'][0]['unreadable'].__setitem__('fd', 'error:OSError'), 'gap_items_are_restricted_proc_items')
    mut('cgroup not a session scope', lambda s: s['own_session'][0].__setitem__('cgroup', '/user.slice/user-1000.slice/user@1000.service/app.slice'), 'cgroup_is_a_session_scope')
    mut('chain in another cgroup', lambda s: s['own_session'][2].__setitem__('cgroup', '/other'), 'chain_shares_the_cgroup')
    mut('the old G2 identity', lambda s: (s['own_session'][0].update(pid=1510837, start_ticks=690467013), s['own_chain'][2].update(pid=1510837, start_ticks=690467013), s['own_chain'][1].__setitem__('ppid', 1510837)), 'not_the_g2_identity')

    def two(s):
        s['own_session'][1]['unreadable'] = {'fd': 'denied'}
        s['coverage']['gaps']['own_session_unreadable'] = 2
    mut('two own-session gaps', two, 'exactly_one_gap')
    s = good_scan()
    s['driver_rule_references'] = [{'pid': 9, 'reasons': ['cwd']}]
    check('a readable driver-rule hit is False, no gap evaluation', f(s) == (False, None), f(s))
    s = good_scan()
    s['coverage']['complete_in_scope'] = True
    check('complete coverage is True, no gap evaluation', f(s) == (True, None), f(s))
    c = ns['Crit']()
    c('a', None)
    c('b', True)
    cols = ns['three_columns'](c, {})
    check('a None outside the allowed set does not continue', cols['allowed_to_continue'] is False and cols['tool_original']['overall'] == 'UNKNOWN_PRESENT', cols)
    cols = ns['three_columns'](c, {'a': 'why'})
    check('a covered None continues and stays in the tool column', cols['allowed_to_continue'] is True and cols['tool_original']['unknown'] == ['a'], cols)
    c('z', False)
    cols = ns['three_columns'](c, {'a': 'why', 'z': 'why'})
    check('a False never continues', cols['allowed_to_continue'] is False and 'z' in cols['tool_original']['false'], cols)


# ---------------------------------------------------------------- G1

@case
def t_g1_ok(fx):
    tree0 = CM._tree_state(Path(fx.out))
    rc, rows, bad, err = ssh_run('g1', fx.payload('g1'))
    d = done_of(rows)
    check('g1 ok: deployed, no parse problem', rc == 0 and d.get('deployed') is True and not bad and d.get('load_config_ok') is True, (rc, d, err[-500:]))
    p = Path(fx.deployed_path())
    s = p.lstat()
    check('g1 ok: 0444, regular, exact bytes', stat.S_IMODE(s.st_mode) == 0o444 and stat.S_ISREG(s.st_mode) and p.read_bytes() == fx.cfg_raw, oct(s.st_mode))
    check('g1 ok: first section nvidia_smi, identity next', rows[0]['section'] == 'nvidia_smi', rows[0])
    check('g1 ok: tree unchanged', CM._tree_state(Path(fx.out)) == tree0)
    s = C.one(rows, 'after_write_summary')
    check('g1 ok: after-write rows', s.get('target_ok') and s.get('code_listing_unchanged') and s.get('code_sha_mode_unchanged') and s.get('out_tree_unchanged'), s)
    check('g1 ok: load_config argv does not name the product', fx.out not in json.dumps(C.one(rows, 'load_config', 'deployed_path').get('argv_tail')))
    check('g1 ok: three columns present, no four-gates wording', 'tool_original' in C.one(rows, 'write_decision'))
    created = sorted(str(q) for q in Path(fx.ctrl).rglob('*') if q.stat().st_mtime > time.time() - 60 and q.name == C.DEPLOYED_NAME)
    check('g1 ok: acceptance token dir not created', not Path(fx.ctrl, 'acceptance', TOKEN).exists() and created == [fx.deployed_path()], created)


def g1_refused(fx, label, setup, failing=None, fault=''):
    setup(fx)
    before = Path(fx.deployed_path()).read_bytes() if Path(fx.deployed_path()).exists() else None
    rc, rows, bad, err = ssh_run('g1', fx.payload('g1'), fault)
    d = done_of(rows)
    after = Path(fx.deployed_path()).read_bytes() if Path(fx.deployed_path()).exists() else None
    dec = C.one(rows, 'write_decision')
    check('g1 no write when ' + label, d.get('deployed') is False and after == before and C.one(rows, 'write') == {} and dec.get('allowed_to_continue') is False, (d, dec.get('tool_original'), err[-400:]))
    if failing:
        check('g1 criterion named for ' + label, failing in (dec.get('tool_original') or {}).get('false', []) + (dec.get('tool_original') or {}).get('unknown', []), dec.get('tool_original'))


def _exists(fx):
    Path(fx.deployed_path()).write_bytes(b'someone else')


def _base(fx):
    Path(fx.ctrl, 'serial_config_c2r_v4_1.json').write_bytes(b'{"changed": 1}')


def _code_sha(fx):
    p = Path(fx.code, 'x1.py')
    p.chmod(0o644)
    p.write_bytes(b'# changed\n')
    p.chmod(0o444)


def _code_mode(fx):
    Path(fx.code, 'x1.py').chmod(0o644)


def _code_extra(fx):
    Path(fx.code, 'extra.py').write_bytes(b'')


def _token_dir(fx):
    os.mkdir(fx.ctrl + '/acceptance/' + TOKEN)


def _record(fx):
    Path(fx.ctrl, 'acceptance', 'ACCEPTANCE_%s.json' % TOKEN).write_bytes(b'{}')


def _running_driver(fx):
    d = Path(fx.base, 'elsewhere')
    d.mkdir()
    (d / 'serial_driver.py').write_text('import time\ntime.sleep(60)\n')
    pr = subprocess.Popen([PY, str(d / 'serial_driver.py')], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    fx.pids.append(pr.pid)


def _cwd_in_out(fx):
    pr = subprocess.Popen([PY, '-c', 'import time\ntime.sleep(60)\n'], cwd=fx.out, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    fx.pids.append(pr.pid)


def t_g1_refusals():
    for label, setup, failing in (('the target exists', _exists, 'target_absent'), ('the base config changed', _base, 'base_config_sha_equal'), ('a code SHA changed', _code_sha, 'code_sha_equal'),
                                  ('a code mode changed', _code_mode, 'code_mode_0444'), ('the code dir has another file', _code_extra, 'code_dir_exact_names'), ('the token dir exists', _token_dir, 'acceptance_token_dir_absent'),
                                  ('the record exists', _record, 'acceptance_record_absent'), ('a driver is running', _running_driver, 'process_scan_reviewed_rules'), ('a process has its cwd in the product', _cwd_in_out, 'process_scan_driver_rule')):
        def body(fx, label=label, setup=setup, failing=failing):
            if failing == 'process_scan_reviewed_rules':
                failing = 'process_scan_reviewed_rules'
            g1_refused(fx, label, setup, failing)
        body.__name__ = 't_g1_refusal_' + failing
        case(body)()

    @case
    def t_g1_account(fx):
        p = fx.payload('g1')
        p['account'] = 'someone'
        rc, rows, bad, err = ssh_run('g1', p)
        check('g1 no write when the account differs', done_of(rows).get('deployed') is False and not Path(fx.deployed_path()).exists(), rows[-1])
    t_g1_account()

    @case
    def t_g1_payload_bytes(fx):
        p = fx.payload('g1')
        p['config_b64'] = base64.b64encode(fx.cfg_raw + b' ').decode()
        rc, rows, bad, err = ssh_run('g1', p)
        check('g1 no write when the payload bytes differ from the SHA', done_of(rows).get('reason') == 'payload identity' and not Path(fx.deployed_path()).exists(), rows[-1])
    t_g1_payload_bytes()


FAULT_RACE = "import os as _o2\n_real_open = _o2.open\ndef _race(path, flags, mode=0o777, **kw):\n    if str(path).endswith('accept_0001.json') and not _o2.path.exists(path):\n        fd = _real_open(path, _o2.O_CREAT | _o2.O_WRONLY, 0o644)\n        _o2.write(fd, b'raced')\n        _o2.close(fd)\n    return _real_open(path, flags, mode, **kw)\n_o2.open = _race\n"
FAULT_WRITE = "import os as _o2\n_real_w = _o2.write\n_state = {'n': 0}\ndef _w(fd, data):\n    _state['n'] += 1\n    if _state['n'] == 2:\n        raise OSError(28, 'No space left on device (fault)')\n    return _real_w(fd, bytes(data)[:100])\n_o2.write = _w\n"
FAULT_NO_CHMOD = "import os as _o2\n_o2.fchmod = lambda fd, m: None\n"
FAULT_FLIP = "import os as _o2\n_real_w = _o2.write\ndef _w(fd, data):\n    b = bytearray(data)\n    b[0] ^= 1\n    return _real_w(fd, bytes(b))\n_o2.write = _w\n"
FAULT_SHORT = "import os as _o2\n_real_w = _o2.write\ndef _w(fd, data):\n    _real_w(fd, bytes(data)[:len(data) - 1])\n    return len(data)\n_o2.write = _w\n"


@case
def t_g1_race(fx):
    rc, rows, bad, err = ssh_run('g1', fx.payload('g1'), FAULT_RACE)
    w = C.one(rows, 'write')
    check('g1 exclusive create conflict: not overwritten, reported', w.get('written') is False and 'FileExistsError' in str(w.get('error')) and Path(fx.deployed_path()).read_bytes() == b'raced' and done_of(rows).get('deployed') is False, (w, err[-300:]))


@case
def t_g1_write_fail(fx):
    rc, rows, bad, err = ssh_run('g1', fx.payload('g1'), FAULT_WRITE)
    w = C.one(rows, 'write')
    p = Path(fx.deployed_path())
    check('g1 write failure: partial file stays, registered, no load_config', w.get('written') is False and w['stage'].get('bytes_written') == 100 and p.read_bytes() == fx.cfg_raw[:100] and C.one(rows, 'load_config') == {} and done_of(rows).get('deployed') is False, (w, err[-300:]))
    check('g1 write failure: mode is still the 0600 of the writing', stat.S_IMODE(p.stat().st_mode) == 0o600, oct(p.stat().st_mode))


def g1_after(fx, fault, label, field):
    rc, rows, bad, err = ssh_run('g1', fx.payload('g1'), fault)
    t = C.one(rows, 'after_write', 'target')
    check('g1 after-write catches ' + label, t.get(field) is False and t.get('all_ok') is False and done_of(rows).get('deployed') is False and C.one(rows, 'load_config') == {} and Path(fx.deployed_path()).exists(), (t, err[-300:]))


@case
def t_g1_after_mode(fx):
    g1_after(fx, FAULT_NO_CHMOD, 'mode', 'mode_is_0444')


@case
def t_g1_after_sha(fx):
    g1_after(fx, FAULT_FLIP, 'SHA', 'sha_equal')


@case
def t_g1_after_size(fx):
    g1_after(fx, FAULT_SHORT, 'size', 'size_equal')


@case
def t_g1_load_config_fail(fx):
    fx.cfg_doc['stub_fail_load'] = True
    fx.cfg_raw = json.dumps(fx.cfg_doc, sort_keys=True).encode()
    rc, rows, bad, err = ssh_run('g1', fx.payload('g1'))
    d = done_of(rows)
    l = C.one(rows, 'load_config', 'deployed_path')
    check('g1 load_config failure: deployed stays, rc and message recorded', d.get('deployed') is True and d.get('load_config_ok') is False and l.get('returncode') == 1 and 'stub load_config refusal' in l.get('stderr', ''), (d, l))


@case
def t_g1_real_load_config(fx):
    """The real driver file and rules, the real adopted config bytes, a venv-style interpreter with a numpy stand-in: the load_config path of the deployed file."""
    real_cfg = (T5 / C.ADOPTED_REL).read_bytes()
    venv = Path(fx.base, 'venv')
    site = venv / 'lib' / ('python%d.%d' % sys.version_info[:2]) / 'site-packages'
    site.mkdir(parents=True)
    (venv / 'pyvenv.cfg').write_text('home = /usr/bin\ninclude-system-site-packages = false\nversion = %d.%d\n' % sys.version_info[:2])
    (venv / 'bin').mkdir()
    (venv / 'bin' / 'python').symlink_to(PY)
    (site / 'numpy.py').write_text('')
    p0 = fx.payload('g1')
    for n in ('serial_driver.py', 'v4_rules.py'):
        src = T5 / ('cl83_driver_v4_1/serial_driver.py' if n == 'serial_driver.py' else 'cl76_supplement_6_7/deploy/task_CL76_supplement_v1/v4_rules.py')
        t = Path(fx.code, n)
        if t.exists():
            t.chmod(0o644)
            t.unlink()
        t.write_bytes(src.read_bytes())
        t.chmod(0o444)
        fx.code_files = [f for f in fx.code_files if f['rel'] != n] + [{'path': str(t), 'rel': n, 'sha256': sha(src.read_bytes()), 'group': 'code_dir'}]
    fx.cfg_raw = real_cfg
    p = fx.payload('g1')
    p['python'] = str(venv / 'bin' / 'python')
    rc, rows, bad, err = ssh_run('g1', p)
    d = done_of(rows)
    l = C.one(rows, 'load_config', 'deployed_path')
    out = json.loads(l['stdout']) if l.get('returncode') == 0 else {}
    check('g1 real load_config over the real adopted bytes returns 0 with both acceptance entries', d.get('deployed') is True and l.get('returncode') == 0 and out.get('acceptance_batch_ids') == ['train-s02-batch-0008', 'train-s02-batch-0001'], (d, l, err[-400:]))
    check('g1 real bytes: SHA and size are the adopted ones', sha(Path(fx.deployed_path()).read_bytes()) == C.ADOPTED_SHA and Path(fx.deployed_path()).stat().st_size == C.ADOPTED_BYTES)


# ---------------------------------------------------------------- G3a: the start check (approval note item 2)

def g3a_refused(fx, label, fault='', free=3 * 10 ** 9, failing=None, payload=None):
    rc, rows, bad, err = ssh_run('g3a', payload or fx.payload('g3a'), fault, free)
    d = done_of(rows)
    dec = C.one(rows, 'start_decision')
    tool = dec.get('tool_original') or {}
    nothing = not Path(fx.ctrl, 'acceptance', TOKEN).exists() or (Path(fx.ctrl, 'acceptance', TOKEN).exists() and not Path(fx.ldir()).exists())
    check('g3a no start when ' + label, d.get('launched') is False and nothing and C.one(rows, 'start_attempt') == {}, (d, tool, err[-400:]))
    if failing:
        check('g3a criterion named for ' + label, failing in tool.get('false', []) + tool.get('unknown', []), tool)
    return rows


def wal(fx):
    con = sqlite3.connect(fx.iso + '/a/waldb.sqlite3')
    con.execute('CREATE TABLE reservations (reserved_bytes INT, actual_written_bytes INT, state TEXT)')
    con.commit()
    con.close()
    Path(fx.iso, 'a', 'waldb.sqlite3-wal').write_bytes(b'x' * 100)


@case
def t_g3a_all_true_start(fx):
    """No side data: every gate computed and true, nothing to except; the ordinary path; a real start with the stub driver finishing at once."""
    fx.deploy()
    fx.stub.update(mode='pass')
    fx.write_stub()
    rc, rows, bad, err = ssh_run('g3a', fx.payload('g3a'))
    dec = C.one(rows, 'start_decision')
    check('g3a all gates computed: ALL_CRITERIA_TRUE and starts', dec.get('tool_original', {}).get('overall') == 'ALL_CRITERIA_TRUE' and dec.get('allowed_to_continue') is True and done_of(rows).get('launched') is True, (dec.get('tool_original'), err[-500:]))
    order = [r['section'] for r in rows]
    check('g3a order: nvidia first, decision before attempt, attempt before wrapper', order[0] == 'nvidia_smi' and order.index('start_decision') < order.index('start_attempt') < order.index('wrapper_started'), order)
    check('g3a: two scans before the decision', order.index('process_scan_final') < order.index('start_decision') and order.index('process_scan') < order.index('process_scan_final'))
    check('g3a: 0.h5 stat row says not opened', C.one(rows, 'h5_stat', '0.h5').get('opened') is False)


@case
def t_g3a_h5_not_opened(fx):
    fx.deploy()
    os.chmod(fx.out + '/0.h5', 0)
    os.chmod(fx.out + '/provenance.jsonl', 0)
    tree = CM._tree_state(Path(fx.out))
    p = fx.payload('g3a')
    p['batch']['expected_tree_state_sha256'] = tree['tree_state_sha256']
    fx.a1['expected_tree_state_sha256'] = tree['tree_state_sha256']
    p['candidate']['acceptance_1'] = fx.a1
    rc, rows, bad, err = ssh_run('g3a', p)
    check('g3a preflight opens neither 0.h5 nor provenance (mode 000 readable by stat only)', C.one(rows, 'h5_stat', '0.h5').get('size') == fx.h5_bytes and SENT not in json.dumps(rows).encode(), C.one(rows, 'h5_stat', '0.h5'))


@case
def t_g3a_external_exception_starts(fx):
    fx.deploy()
    wal(fx)
    fx.stub.update(mode='sleep_rc', sleep=0)
    fx.write_stub()
    rc, rows, bad, err = ssh_run('g3a', fx.payload('g3a'))
    dec = C.one(rows, 'start_decision')
    tool = dec.get('tool_original') or {}
    check('g3a external view gap: tool stays UNKNOWN_PRESENT, four named items only', tool.get('overall') == 'UNKNOWN_PRESENT' and sorted(tool.get('unknown', [])) == sorted(['isolation_read_view_confirmed', 'gate_realtime', 'gate_completion', 'four_gates_passed']) and not tool.get('false'), tool)
    check('g3a external view gap: allowed under the named exception, not rewritten', dec.get('allowed_to_continue') is True and done_of(rows).get('launched') is True and 'external' in json.dumps(dec.get('named_exception_evaluation')), dec.get('named_exception_evaluation'))
    check('g3a external view gap: partial margin recorded', dec.get('partial_margin_bytes') == 3 * 10 ** 9 * 4096 - 100, dec.get('partial_margin_bytes'))


@case
def t_g3a_partial_margin_low(fx):
    fx.deploy()
    wal(fx)
    g3a_refused(fx, 'the partial margin is under the floor', free=(FLOOR + 50) // 4096, failing='partial_margin_free_minus_ledger_inflight_at_least_floor')


@case
def t_g3a_stage_gate_false(fx):
    fx.deploy()
    wal(fx)
    fx.status['stages']['autobot_h5']['committed_bytes'] = 2 * 10 ** 12
    g3a_refused(fx, 'a stage gate is false', failing='gate_stage_next')


@case
def t_g3a_stage_gate_false_all_known(fx):
    fx.deploy()
    fx.status['stages']['autobot_h5']['committed_bytes'] = 2 * 10 ** 12
    g3a_refused(fx, 'a stage gate is false with every input known', failing='gate_stage_completion')


@case
def t_g3a_disk_gate_false_known(fx):
    fx.deploy()
    g3a_refused(fx, 'a disk gate is computed false', free=(FLOOR + 50) // 4096, failing='gate_realtime')


@case
def t_g3a_ledger_down(fx):
    fx.deploy()
    wal(fx)
    fx.stop_ledger()
    fx.start_ledger = None
    os.unlink(fx.sock)
    srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    srv.bind(fx.sock)
    srv.listen(1)
    fx.server = srv
    srv.close()
    fx.server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    fx.server.bind(str(Path(fx.base, 'other.sock')))
    fx.server.listen(1)
    g3a_refused(fx, 'the ledger cannot be read', failing='ledger_row')


@case
def t_g3a_status_inconsistent(fx):
    fx.deploy()
    wal(fx)
    fx.status['inflight_unwritten_bytes'] = 999
    rows = g3a_refused(fx, 'status summaries differ from the rows', failing='gate_stage_next')
    dec = C.one(rows, 'start_decision')
    check('g3a: a status inconsistency is not covered by the external exception', 'gate_stage_next' in dec['named_exception_evaluation']['unknown_not_covered'], dec.get('named_exception_evaluation'))


@case
def t_g3a_iso_unlistable(fx):
    fx.deploy()
    wal(fx)
    os.makedirs(fx.iso + '/b')
    os.chmod(fx.iso + '/b', 0)
    rows = g3a_refused(fx, 'isolation enumeration is incomplete', failing='isolation_ledgers_all_read')
    dec = C.one(rows, 'start_decision')
    check('g3a: enumeration failure not covered by the exception', not any(k in dec['named_exception_evaluation']['unknown_covered'] for k in ('gate_realtime', 'four_gates_passed')), dec.get('named_exception_evaluation'))


@case
def t_g3a_extra_none_outside(fx):
    fx.deploy()
    wal(fx)
    g3a_refused(fx, 'a free-bytes reading failed', fault="def _no(ctx):\n    raise PermissionError(13, 'fault')\ns_free_bytes = _no\n", failing='partial_margin_free_minus_ledger_inflight_at_least_floor')


def g3a_setup_refused(label, setup, failing):
    @case
    def body(fx):
        fx.deploy()
        setup(fx)
        g3a_refused(fx, label, failing=failing)
    body.__name__ = 't_g3a_' + failing
    return body


def _deployed_changed(fx):
    p = Path(fx.deployed_path())
    p.chmod(0o644)
    p.write_bytes(fx.cfg_raw + b' ')
    p.chmod(0o444)


def _deployed_mode(fx):
    Path(fx.deployed_path()).chmod(0o644)


def _tree_changed(fx):
    Path(fx.out, 'native.log').write_bytes(b'nn')


def _h5_size(fx):
    with open(fx.out + '/0.h5', 'ab') as fh:
        fh.write(b'z')


def _row_state(fx):
    fx.status['reservations'][0]['state'] = 'HELD'


def _row_actual(fx):
    fx.status['reservations'][0]['actual_written_bytes'] = 701


def _row_task(fx):
    fx.status['reservations'][0]['task_id'] = 'other'


def _receipt(fx):
    Path(fx.rdir, 'BATCH_RECEIPT.json').write_bytes(b'{}')


def t_g3a_refusals():
    for label, setup, failing in (('the deployed config changed', _deployed_changed, 'deployed_config_sha_equal'), ('the deployed mode is not 0444', _deployed_mode, 'deployed_config_0444_and_size'), ('the tree changed', _tree_changed, 'tree_before_complete_and_equal'),
                                  ('0.h5 has another size', _h5_size, 'h5_stat_regular_and_size'), ('the ledger row state differs', _row_state, 'ledger_row'), ('the ledger actual differs', _row_actual, 'ledger_row'), ('the ledger task differs', _row_task, 'ledger_row'),
                                  ('the receipt changed', _receipt, 'receipt_sha'), ('the token dir exists', _token_dir, 'acceptance_token_dir_absent'), ('the record exists', _record, 'acceptance_record_absent'), ('a code SHA changed', _code_sha, 'code_sha_equal'),
                                  ('a driver is running', _running_driver, 'process_scan_reviewed_rules'), ('a process has its cwd in the product', _cwd_in_out, 'process_scan_driver_rule')):
        g3a_setup_refused(label, setup, failing)()

    @case
    def t_no_config(fx):
        g3a_refused(fx, 'the config is not deployed', failing='deployed_config_sha_equal')
    t_no_config()

    @case
    def t_argv(fx):
        fx.deploy()
        p = fx.payload('g3a')
        p['driver_argv'] = p['driver_argv'] + ['--ruling', '/x']
        rc, rows, bad, err = ssh_run('g3a', p)
        check('g3a refuses a driver argv with --ruling', done_of(rows).get('launched') is False and done_of(rows).get('reason') == 'payload identity', rows[-1])
    t_argv()

    @case
    def t_late_appearing_ref(fx):
        """A process that appears after the first scan is caught by the final scan."""
        fx.deploy()
        fault = ("_orig_tree = tree_state\n_count = {'n': 0}\ndef tree_state(root, limit=TREE_ENTRY_LIMIT):\n    _count['n'] += 1\n    res = _orig_tree(root, limit)\n    if _count['n'] == 2:\n        subprocess.Popen(['/usr/bin/python3', '-c', 'import time\\ntime.sleep(30)'], cwd=OUT, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)\n    return res\n")
        rows = g3a_refused(fx, 'a reference appears after the first scan', fault=fault, failing='process_scan_final_driver_rule')
        for pid in [r.get('pid') for r in C.one(rows, 'process_scan_final', 'scan').get('driver_rule_references', [])]:
            fx.pids.append(pid)
    t_late_appearing_ref()

    @case
    def t_gap_e2e(fx):
        """The real decision path with a scan shaped as on the server, with this run's own chain: the sshd gap accepted is registered and the start goes on; one more gap and it stops."""
        fx.deploy()
        shaped = ("_orig_scan = scan_processes\ndef scan_processes(*a, **k):\n    res = _orig_scan(*a, **k)\n    rows = res['own_chain_rows']\n    top = rows[-1]\n    me_row = next(r for r in res['own_session'] if r['pid'] == top['pid'])\n"
                  "    cg = '/user.slice/user-1000.slice/session-9.scope'\n    me_row.update(unreadable={'cwd': 'denied', 'exe': 'denied', 'fd': 'denied', 'root': 'denied'}, comm='sshd', cmdline=['sshd: %s@notty' % PAYLOAD['account']], uids=[res['own_uid']] * 4)\n"
                  "    for r in res['own_session']:\n        r['cgroup'] = cg\n    res['chain_end_row'] = {'pid': me_row['ppid'], 'comm': 'sshd', 'start_ticks': 0, 'uids': [0, 0, 0, 0]}\n    res['coverage'] = {'gaps': {'unreadable_same_account': 0, 'status_unreadable': 0, 'exited_during_scan': 0, 'cgroup_unreadable': 0, 'own_session_unreadable': 1}, 'complete_in_scope': False, 'out_of_scope_other_accounts': 5}\n@@EXTRA@@    return res\n")
        fx.stub.update(mode='sleep_rc', sleep=0)
        fx.write_stub()
        rc, rows, bad, err = ssh_run('g3a', fx.payload('g3a'), shaped.replace('@@EXTRA@@', ''))
        dec = C.one(rows, 'start_decision')
        tool = dec.get('tool_original') or {}
        ok = dec.get('allowed_to_continue') is True and tool.get('overall') == 'UNKNOWN_PRESENT' and sorted(tool.get('unknown', [])) == ['process_scan_driver_rule', 'process_scan_final_driver_rule'] and len(dec.get('own_session_sshd_gap_accepted', [])) == 2 and done_of(rows).get('launched') is True
        check('g3a own sshd gap: stays unknown, registered per scan with its identity, start goes on', ok, (dec.get('tool_original'), dec.get('own_session_sshd_gaps'), err[-300:]))
        fx.reap()
        shutil.rmtree(fx.ctrl + '/acceptance/' + TOKEN)
        rc, rows, bad, err = ssh_run('g3a', fx.payload('g3a'), shaped.replace('@@EXTRA@@', "    res['coverage']['gaps']['exited_during_scan'] = 1\n"))
        dec = C.one(rows, 'start_decision')
        check('g3a own sshd gap plus another gap: no start', dec.get('allowed_to_continue') is False and done_of(rows).get('launched') is False, dec.get('tool_original'))
    t_gap_e2e()


# ---------------------------------------------------------------- G3a: the start, early exit, disconnect, record missing (approval note items 2, 3; the named key branches)

def start(fx, observe=1.5, mode=None, **stub):
    fx.deploy()
    if mode:
        fx.stub.update(mode=mode, **stub)
        fx.write_stub()
    return ssh_run('g3a', fx.payload('g3a', observe=observe))


@case
def t_start_stable_identity(fx):
    rc, rows, bad, err = start(fx, mode='sleep_rc', sleep=6, rc=0)
    rec = C.one(rows, 'start_receipt')
    d = rec.get('driver') or {}
    w = rec.get('wrapper') or {}
    check('start: receipt with a stable identity, not a pass', rc == 0 and rec.get('receipt_kind') == 'stable_identity_no_exit_record_yet' and done_of(rows).get('launched') is True and type(d.get('start_ticks')) is int and type(w.get('start_ticks')) is int, (rec, err[-400:]))
    check('start: the ssh side returned while the driver still runs', dir_alive(d.get('pid', 0)) and not Path(fx.ldir(), 'exit_record.json').exists())
    spec = json.loads(Path(fx.ldir(), 'launch_spec.json').read_bytes())
    check('start: launcher dir binds config, payload, wrapper, boot id, argv', spec['config_sha256'] == sha(fx.cfg_raw) and spec['driver_argv'][4] == 'accept-residual' and spec['boot_id'] and spec['wrapper_sha256'] == sha(C.WRAPPER_SCRIPT.read_bytes()) and spec['cwd'] == fx.ctrl and spec['payload_sha256'], spec)
    wstat = Path('/proc/%d/stat' % w['pid']).read_text()
    wf = wstat[wstat.rfind(')') + 2:].split()
    dstat = Path('/proc/%d/stat' % d['pid']).read_text()
    df = dstat[dstat.rfind(')') + 2:].split()
    check('start: wrapper and driver each lead their own session', int(wf[3]) == w['pid'] and int(df[3]) == d['pid'], (wf[:4], df[:4]))
    for who, pid in (('wrapper', w['pid']), ('driver', d['pid'])):
        fds = {n: os.readlink('/proc/%d/fd/%s' % (pid, n)) for n in os.listdir('/proc/%d/fd' % pid)}
        check('start: %s has stdin /dev/null and no pipe or socket of the session' % who, fds.get('0') == '/dev/null' and not any(t.startswith('pipe:') or t.startswith('socket:') for t in fds.values()), fds)
        check('start: %s cwd is the control dir' % who, os.readlink('/proc/%d/cwd' % pid) == fx.ctrl, os.readlink('/proc/%d/cwd' % pid))
    wcmd = Path('/proc/%d/cmdline' % w['pid']).read_bytes()
    wfds = [os.readlink('/proc/%d/fd/%s' % (w['pid'], n)) for n in os.listdir('/proc/%d/fd' % w['pid'])]
    check('start: wrapper argv and fds do not name the product', fx.out.encode() not in wcmd and not any(t.startswith(fx.out) for t in wfds), (wcmd, wfds))
    check('start: the wrapper does not trigger the real driver reference scan', wait_for(lambda: Path(fx.P, 'runtime', 'refs.json').exists()) and json.loads(Path(fx.P, 'runtime', 'refs.json').read_bytes())['refs'] == [], Path(fx.P, 'runtime', 'refs.json').read_text() if Path(fx.P, 'runtime', 'refs.json').exists() else None)
    check('start: driver argv is the template', json.loads(Path(fx.P, 'runtime', 'refs.json').read_bytes())['argv'][1:] == spec['driver_argv'][4:], None)
    for name, mode in (('launch_spec.json', 0o444), ('wait_wrapper.py', 0o444)):
        check('start: %s is 0444' % name, stat.S_IMODE(Path(fx.ldir(), name).stat().st_mode) == mode)
    check('start: wrapper file is the bound bytes', Path(fx.ldir(), 'wait_wrapper.py').read_bytes() == C.WRAPPER_SCRIPT.read_bytes())


@case
def t_start_exit_record_rc0(fx):
    rc, rows, bad, err = start(fx, observe=20, mode='sleep_rc', sleep=0.5, rc=0)
    rec = C.one(rows, 'start_receipt')
    ex = rec.get('exit_record') or {}
    check('start: the observation ends on the exit record', rec.get('receipt_kind') == 'exit_record_obtained' and ex.get('returncode') == 0 and ex.get('outcome') == 'driver_exited' and ex.get('driver', {}).get('pid') == rec.get('driver', {}).get('pid'), rec)


@case
def t_early_exit(fx):
    rc, rows, bad, err = start(fx, observe=20, mode='early_exit', message='stub refusal')
    rec = C.one(rows, 'start_receipt')
    ex = rec.get('exit_record') or {}
    heads = {h['name']: h for h in rec.get('log_heads', [])}
    check('early exit: real rc kept in the record', rc == 0 and rec.get('receipt_kind') == 'exit_record_obtained' and ex.get('returncode') == 1 and ex.get('term_signal') is None, rec)
    check('early exit: log head carries the message', 'stub refusal' in heads.get('driver.stderr.log', {}).get('head', ''), heads)
    check('early exit: the tool still only says receipt obtained', done_of(rows).get('launched') is True and 'says nothing about the acceptance' in done_of(rows).get('note', ''), done_of(rows))


@case
def t_killed_by_signal(fx):
    rc, rows, bad, err = start(fx, observe=20, mode='sig9')
    ex = C.one(rows, 'start_receipt').get('exit_record') or {}
    check('signal: the real signal is recorded, no rc invented', ex.get('outcome') == 'driver_killed_by_signal' and ex.get('term_signal') == 9 and ex.get('returncode') is None, ex)


@case
def t_disconnect_continues(fx):
    """The SSH goes away during the observation: the remote script's stdout breaks and the script itself is killed.  The wrapper and the driver go on and the record appears, with the same identities."""
    fx.deploy()
    fx.stub.update(mode='sleep_rc', sleep=4, rc=3)
    fx.write_stub()
    data = stdin_for('g3a', fx.payload('g3a', observe=30), prefix=BIG_FREE % (3 * 10 ** 9, 3 * 10 ** 9))
    proc = subprocess.Popen(['sh', '-c', 'exec ' + PY + ' -B -I -S -'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    proc.stdin.write(data)
    proc.stdin.close()
    check('disconnect: started.json appears', wait_for(lambda: Path(fx.ldir(), 'started.json').exists(), 30), None)
    started = json.loads(Path(fx.ldir(), 'started.json').read_bytes())
    proc.stdout.close()
    proc.stderr.close()
    os.kill(proc.pid, 9)
    proc.wait()
    check('disconnect: wrapper and driver alive after the remote script died', dir_alive(started['wrapper']['pid']) and dir_alive(started['driver']['pid']), started)
    check('disconnect: exit record appears', wait_for(lambda: Path(fx.ldir(), 'exit_record.json').exists(), 20), None)
    ex = json.loads(Path(fx.ldir(), 'exit_record.json').read_bytes())
    check('disconnect: record has the real rc and the same identities', ex['returncode'] == 3 and ex['driver']['start_ticks'] == started['driver']['start_ticks'] and ex['wrapper']['pid'] == started['wrapper']['pid'], ex)


@case
def t_broken_stdout_before_start(fx):
    """stdout gone before the decision: nothing starts."""
    fx.deploy()
    fault = "_orig_judge_flag = {'n': 0}\n_orig_emit = emit\ndef emit(section, row=None, **kw):\n    if section == 'start_decision':\n        raise BrokenPipeError(32, 'fault')\n    _orig_emit(section, row, **kw)\n"
    rc, rows, bad, err = ssh_run('g3a', fx.payload('g3a'), fault)
    check('broken stdout before the start: no launcher dir', rc != 0 and not Path(fx.ctrl, 'acceptance', TOKEN).exists(), (rc, rows[-1:]))


@case
def t_broken_stdout_after_start(fx):
    fx.deploy()
    fx.stub.update(mode='sleep_rc', sleep=1, rc=0)
    fx.write_stub()
    fault = "_orig_emit = emit\ndef emit(section, row=None, **kw):\n    if section in ('observe_sample', 'wrapper_started', 'start_receipt', 'done'):\n        raise BrokenPipeError(32, 'fault')\n    _orig_emit(section, row, **kw)\n"
    rc, rows, bad, err = ssh_run('g3a', fx.payload('g3a', observe=0.5), fault)
    check('broken stdout after the start: the run goes on, the record appears', wait_for(lambda: Path(fx.ldir(), 'exit_record.json').exists(), 15) and json.loads(Path(fx.ldir(), 'exit_record.json').read_bytes())['returncode'] == 0, (rc, err[-300:]))


@case
def t_start_failure_not_retried(fx):
    fx.deploy()
    fault = "def _fail(*a, **k):\n    raise OSError(28, 'fault in the launcher dir')\nwrite_new_file_orig = None\n"
    data = fault
    gate = GATE_FILE['g3a']().read_bytes().decode().replace("    write_new_file(LDIR + '/wait_wrapper.py', WRAPPER_BYTES, 0o444)\n", "    raise OSError(28, 'fault in the launcher dir')\n")
    stdin = (BIG_FREE % (3 * 10 ** 9, 3 * 10 ** 9)).encode() + C.stdin_bytes(fx.payload('g3a'), C.LIB_SCRIPT.read_bytes() + gate.encode())
    cp = subprocess.run(['sh', '-c', PY + ' -B -I -S -'], input=stdin, capture_output=True, timeout=120)
    rows, bad = C.jsonl_rows(cp.stdout)
    d = done_of(rows)
    check('start failure: reported, attempted, what was made stays, nothing tried again', C.one(rows, 'start_failed') != {} and d.get('launched') is False and d.get('attempted') is True and Path(fx.ldir(), 'launch_spec.json').exists() and not Path(fx.ldir(), 'started.json').exists(), rows[-2:])


@case
def t_second_run_refused(fx):
    fx.deploy()
    fx.stub.update(mode='sleep_rc', sleep=0, rc=0)
    fx.write_stub()
    ssh_run('g3a', fx.payload('g3a'))
    keep = sorted(os.listdir(fx.ldir()))
    wait_for(lambda: Path(fx.ldir(), 'exit_record.json').exists())
    keep = sorted(os.listdir(fx.ldir()))
    rc, rows, bad, err = ssh_run('g3a', fx.payload('g3a'))
    check('one shot: a second run does not start and changes nothing', done_of(rows).get('launched') is False and sorted(os.listdir(fx.ldir())) == keep, rows[-1])


@case
def t_receipt_kinds(fx):
    """receipt_of, pure: what the observation may call a stable identity."""
    ns = {'__name__': 'gate_under_test', 'PAYLOAD_B64': base64.b64encode(json.dumps(fx.payload('g3a')).encode()).decode()}
    exec(compile(C.LIB_SCRIPT.read_bytes() + GATE_FILE['g3a']().read_bytes(), 'g3a', 'exec'), ns)
    f = ns['receipt_of']
    started = {'driver': {'pid': 7, 'start_ticks': 70}, 'wrapper': {'pid': 6, 'start_ticks': 60}}
    alive = {'start_ticks': 70, 'state': 'S'}
    kind = lambda samples, st=started, ex=None, state='absent': f(samples, st, 'present', ex, state)['receipt_kind']
    check('receipt: two samples, same identity, alive: stable', kind([{'driver_stat': alive}, {'driver_stat': alive}]) == 'stable_identity_no_exit_record_yet')
    check('receipt: one sample is not stable', kind([{'driver_stat': alive}]) == 'identity_not_stable_or_missing')
    check('receipt: no started.json is not stable', kind([{}, {}], None) == 'identity_not_stable_or_missing')
    check('receipt: start ticks changed is not stable', kind([{'driver_stat': alive}, {'driver_stat': {'start_ticks': 71, 'state': 'S'}}]) == 'identity_not_stable_or_missing')
    check('receipt: a zombie is not stable', kind([{'driver_stat': alive}, {'driver_stat': {'start_ticks': 70, 'state': 'Z'}}]) == 'identity_not_stable_or_missing')
    check('receipt: gone is not stable', kind([{'driver_stat': alive}, {'driver_stat': None}]) == 'identity_not_stable_or_missing')
    check('receipt: an unparsable record is not a result', kind([{'driver_stat': alive}], ex=None, state='unparsable') == 'exit_record_unreadable')
    check('receipt: a record is a record', kind([], ex={'returncode': 1}, state='present') == 'exit_record_obtained')


def t_wrapper_spawn_failed():
    base = tempfile.mkdtemp(dir='/tmp')
    try:
        ldir = base + '/l'
        os.mkdir(ldir)
        spec = {'token': TOKEN, 'config_sha256': 'c', 'payload_sha256': 'p', 'wrapper_sha256': 'w', 'remote_script_sha256': 'r', 'boot_id': 'b', 'driver_argv': ['/no/such/python', 'x'], 'cwd': base}
        Path(ldir, 'launch_spec.json').write_text(json.dumps(spec))
        cp = subprocess.run([PY, '-B', '-I', '-S', str(C.WRAPPER_SCRIPT), ldir], capture_output=True, timeout=30)
        ex = json.loads(Path(ldir, 'exit_record.json').read_bytes())
        check('wrapper: driver spawn failure is a record, not a rc invented', cp.returncode == 3 and ex['outcome'] == 'spawn_failed' and ex['returncode'] is None and 'FileNotFoundError' in ex['error'], (cp, ex))
    finally:
        shutil.rmtree(base, ignore_errors=True)


def t_wrapper_exclusive():
    base = tempfile.mkdtemp(dir='/tmp')
    try:
        ldir = base + '/l'
        os.mkdir(ldir)
        spec = {'token': TOKEN, 'config_sha256': 'c', 'payload_sha256': 'p', 'wrapper_sha256': 'w', 'remote_script_sha256': 'r', 'boot_id': 'b', 'driver_argv': [PY, '-c', 'pass'], 'cwd': base}
        Path(ldir, 'launch_spec.json').write_text(json.dumps(spec))
        Path(ldir, 'driver.stdout.log').write_bytes(b'old')
        cp = subprocess.run([PY, '-B', '-I', '-S', str(C.WRAPPER_SCRIPT), ldir], capture_output=True, timeout=30)
        check('wrapper: an existing log stops it, nothing overwritten, no driver started', cp.returncode != 0 and Path(ldir, 'driver.stdout.log').read_bytes() == b'old' and not Path(ldir, 'started.json').exists() and not Path(ldir, 'exit_record.json').exists(), cp)
    finally:
        shutil.rmtree(base, ignore_errors=True)


# ---------------------------------------------------------------- G3b

def g3b(fx, fault=''):
    rc, rows, bad, err = ssh_run('g3b', fx.payload('g3b'), fault)
    return C.one(rows, 'state'), rows, rc, err


@case
def t_g3b_running(fx):
    start(fx, mode='sleep_rc', sleep=8, rc=0)
    st, rows, rc, err = g3b(fx)
    check('g3b running: RUNNING, identities from the named dir', st.get('state') == 'RUNNING' and st['facts'].get('driver_alive') is True and done_of(rows).get('state') == 'RUNNING', (st, err[-300:]))
    check('g3b running: neither run files, nor the record, nor the product root touched', C.one(rows, 'product_tree') == {} and not any(r.get('item') in ('ACCEPTANCE', 'ACCEPT_RESIDUAL_REPORT.json') for r in rows if r.get('section') == 'retrieved'), [r.get('item') for r in rows if r.get('section') == 'retrieved'])
    check('g3b running: the first row is nvidia_smi and nothing was started or ended', rows[0]['section'] == 'nvidia_smi' and dir_alive(st['facts']['driver_identity']['pid']))


@case
def t_g3b_pass_and_fields(fx):
    start(fx, observe=20, mode='pass', sleep=0)
    wait_for(lambda: Path(fx.ldir(), 'exit_record.json').exists())
    before = sorted(str(p) + str(p.stat().st_mtime_ns) for p in Path(fx.P).rglob('*') if p.is_file())
    st, rows, rc, err = g3b(fx)
    after = sorted(str(p) + str(p.stat().st_mtime_ns) for p in Path(fx.P).rglob('*') if p.is_file())
    check('g3b: exit recorded and the identity fits', st.get('state') == 'EXIT_RECORDED' and st.get('reason') == 'exit_record_identity_fits', (st, err[-400:]))
    check('g3b: writes nothing on the server side', before == after, None)
    check('g3b: product tree and code read only now', C.one(rows, 'product_tree', 'tree_state').get('tree_state_sha256') == fx.tree['tree_state_sha256'] and C.one(rows, 'code_files', 'code_dir_listing') != {}, C.one(rows, 'product_tree', 'tree_state'))
    work = Path(fx.base, 'a')
    work.mkdir()
    files, status = RG3B.assemble(rows, work)
    check('g3b: all files retrieved whole', all(n in files for n in ('ACCEPTANCE', 'ACCEPT_RESIDUAL_REPORT.json', 'expected_set.json', 'verification.json')), status)
    record, report = json.loads(files['ACCEPTANCE']), json.loads(files['ACCEPT_RESIDUAL_REPORT.json'])
    payload = fx.payload('g3b')
    fields = RG3B.field_rows(record, report, files, payload, fx.close)
    check('g3b section 4.3: every field fits on the good fixture', all(f['result'] == '相符' for f in fields), [f for f in fields if f['result'] != '相符'])
    for name, change in (('schema', 'x'), ('result', 'REFUSED'), ('token', 'x'), ('batch_id', 'x'), ('output_root', 'x'), ('task_id', 'x'), ('close_held', {}), ('artifact_id', 'x'), ('tree_state_sha256', 'x'), ('h5_sha256', 'x'), ('provenance_sha256', 'x'), ('expected_set_sha256', 'x'),
                         ('verification_report_sha256', 'x'), ('verification_version', 'v9'), ('report_sha256', 'x'), ('ruling_id', 'r'), ('rule_version', 'x'), ('approved_contract_sha256', 'x'), ('driver_version', 'x'), ('config_sha256', 'x'), ('ledger_row_at_acceptance', {})):
        bad = dict(record)
        bad[name] = change
        rows2 = RG3B.field_rows(bad, report, files, payload, fx.close)
        check('g3b section 4.3 catches %s' % name, any(f['result'] == '不符' for f in rows2), name)
    for key in ('S', 'membership_mismatch', 'numeric_out_of_rule', 'numeric_released_by_ruling'):
        bad = json.loads(json.dumps(record))
        bad['counts'][key] = 99
        check('g3b section 4.3 catches counts.%s' % key, any(f['result'] == '不符' for f in RG3B.field_rows(bad, report, files, payload, fx.close)), key)
    check('g3b section 4.3: a missing record is 未取得, never 相符', all(f['result'] == '未取得' or f['field'].startswith('report') for f in RG3B.field_rows(None, report, files, payload, fx.close)), None)
    check('g3b section 4.3: a missing verification file is 未取得', any(f['field'].startswith('verification_report_sha256') and f['result'] == '未取得' for f in RG3B.field_rows(record, report, {k: v for k, v in files.items() if k != 'verification.json'}, payload, fx.close)), None)
    bad_rep = json.loads(json.dumps(report))
    bad_rep['result'] = 'REFUSED'
    check('g3b section 4.3: a report not PASS is caught', any(f['result'] == '不符' for f in RG3B.field_rows(record, bad_rep, files, payload, fx.close)))


@case
def t_g3b_refused_run(fx):
    start(fx, observe=20, mode='refused', sleep=0)
    wait_for(lambda: Path(fx.ldir(), 'exit_record.json').exists())
    st, rows, rc, err = g3b(fx)
    ex = C.one(rows, 'launcher_records').get('exit_record') or {}
    names = {r.get('item'): r for r in rows if r.get('section') == 'retrieved'}
    check('g3b refused run: exit recorded rc 1, no record of the token', st.get('state') == 'EXIT_RECORDED' and ex.get('returncode') == 1 and names['ACCEPTANCE'].get('state') == 'confirmed_absent' and names['ACCEPT_RESIDUAL_REPORT.json'].get('complete') is True, (st, names.get('ACCEPTANCE')))


@case
def t_g3b_record_missing(fx):
    start(fx, observe=0.3, mode='sleep_rc', sleep=4, rc=0)
    wait_for(lambda: Path(fx.ldir(), 'started.json').exists())
    started = json.loads(Path(fx.ldir(), 'started.json').read_bytes())
    os.kill(started['wrapper']['pid'], 9)  # test only: the wrapper is taken away; the tools themselves have no such ability
    check('record missing: driver lives on without the wrapper', dir_alive(started['driver']['pid']), None)
    st, rows, rc, err = g3b(fx)
    check('record missing: while the driver lives, RUNNING', st.get('state') == 'RUNNING', st)
    wait_for(lambda: not dir_alive(started['driver']['pid']), 15)
    st, rows, rc, err = g3b(fx)
    check('record missing: both gone is UNKNOWN, not a result', st.get('state') == 'UNKNOWN' and st.get('reason') == 'exit_record_missing_both_gone' and done_of(rows).get('state') == 'UNKNOWN' and not Path(fx.ldir(), 'exit_record.json').exists(), st)
    check('record missing: the product root is not touched', C.one(rows, 'product_tree', 'tree_state').get('read') is False, C.one(rows, 'product_tree', 'tree_state'))
    check('record missing: no driver or wrapper was started by the read', not dir_alive(started['driver']['pid']) and not dir_alive(started['wrapper']['pid']), None)


@case
def t_g3b_contradictions(fx):
    start(fx, observe=20, mode='sleep_rc', sleep=0, rc=0)
    wait_for(lambda: Path(fx.ldir(), 'exit_record.json').exists())
    path = Path(fx.ldir(), 'exit_record.json')
    good = path.read_bytes()

    def rewrite(doc_change):
        doc = json.loads(good)
        doc_change(doc)
        path.write_bytes(json.dumps(doc).encode())
        return g3b(fx)[0]
    st = rewrite(lambda d: d['driver'].__setitem__('start_ticks', 1))
    check('g3b: a record with another driver identity is UNKNOWN', st.get('state') == 'UNKNOWN' and st.get('reason') == 'identity_contradiction', st)
    st = rewrite(lambda d: d.__setitem__('config_sha256', 'x'))
    check('g3b: a record with another config is UNKNOWN', st.get('state') == 'UNKNOWN' and st.get('reason') == 'identity_contradiction', st)
    st = rewrite(lambda d: d.update(outcome='driver_exited', returncode=None))
    check('g3b: a record whose fields do not fit its outcome is UNKNOWN', st.get('state') == 'UNKNOWN', st)
    path.write_bytes(good[:20])
    st, rows, rc, err = g3b(fx)
    check('g3b: a partial record is UNKNOWN', st.get('state') == 'UNKNOWN' and st.get('reason') == 'exit_record_unreadable', st)
    path.unlink()
    Path(fx.ldir(), 'launch_spec.json').chmod(0o644)
    spec = json.loads(Path(fx.ldir(), 'launch_spec.json').read_bytes())
    spec['boot_id'] = 'another-boot'
    good_started = Path(fx.ldir(), 'started.json').read_bytes()
    Path(fx.ldir(), 'launch_spec.json').write_text(json.dumps(spec))
    st = g3b(fx)[0]
    check('g3b: a spec and started of different boots is UNKNOWN', st.get('state') == 'UNKNOWN' and st.get('reason') == 'identity_contradiction', st)
    doc = json.loads(good_started)
    doc['boot_id'] = 'another-boot'
    Path(fx.ldir(), 'started.json').write_text(json.dumps(doc))
    st = g3b(fx)[0]
    check('g3b: another boot means the identities are gone; no record is UNKNOWN', st.get('state') == 'UNKNOWN' and st['facts']['driver_alive'] is False and st.get('reason') == 'exit_record_missing_both_gone', st)
    Path(fx.ldir(), 'launch_spec.json').unlink()
    st = g3b(fx)[0]
    check('g3b: no spec is UNKNOWN', st.get('state') == 'UNKNOWN' and st.get('reason') == 'launch_spec_missing_or_unreadable', st)


@case
def t_g3b_no_launcher(fx):
    fx.deploy()
    st, rows, rc, err = g3b(fx)
    check('g3b: nothing there is UNKNOWN; no other directory is looked for', st.get('state') == 'UNKNOWN' and C.one(rows, 'token_dir') == {}, st)


@case
def t_g3b_two_run_dirs(fx):
    start(fx, observe=20, mode='pass', sleep=0)
    wait_for(lambda: Path(fx.ldir(), 'exit_record.json').exists())
    os.mkdir(fx.ctrl + '/acceptance/' + TOKEN + '/run-999')
    st, rows, rc, err = g3b(fx)
    choice = C.one(rows, 'token_dir', 'run_dir_choice')
    check('g3b: two run dirs: no choice is made, no run file read', choice.get('read') is False and len(choice.get('run_dirs', [])) == 2 and not any(r.get('item') == 'expected_set.json' for r in rows if r.get('section') == 'retrieved'), choice)


@case
def t_g3b_caps(fx):
    start(fx, observe=20, mode='refused', sleep=0, big_report=C.RETRIEVAL_CAPS['report'] + 1)
    wait_for(lambda: Path(fx.ldir(), 'exit_record.json').exists())
    st, rows, rc, err = g3b(fx)
    meta = next(r for r in rows if r.get('section') == 'retrieved' and r.get('item') == 'ACCEPT_RESIDUAL_REPORT.json')
    check('g3b: over the cap: nothing retrieved, marked incomplete', meta.get('cap_hit') is True and meta.get('complete') is False and meta.get('retrieved_bytes') == 0 and not any(r.get('section') == 'retrieved_part' and r.get('item') == 'ACCEPT_RESIDUAL_REPORT.json' for r in rows), meta)
    check('g3b: the caps are those of the note', (C.RETRIEVAL_CAPS['expected_set'], C.RETRIEVAL_CAPS['verification'], C.RETRIEVAL_CAPS['report'], C.RETRIEVAL_CAPS['acceptance']) == (64 << 20, 64 << 20, 8 << 20, 2 << 20))


@case
def t_g3b_changed_during_read(fx):
    start(fx, observe=20, mode='pass', sleep=0)
    wait_for(lambda: Path(fx.ldir(), 'exit_record.json').exists())
    fault = "_orig_rc = read_capped\ndef read_capped(path, cap=TEXT_CAP, expect=None):\n    res = _orig_rc(path, cap, expect)\n    if path.endswith('verification.json'):\n        import os as _o2\n        _o2.utime(path, ns=(1, 1))\n    return res\n"
    st, rows, rc, err = g3b(fx, fault)
    meta = next(r for r in rows if r.get('section') == 'retrieved' and r.get('item') == 'verification.json')
    check('g3b: a file that changed during the read is incomplete, no content sent', meta.get('complete') is False and meta.get('incomplete_reason') == 'changed_during_read' and not any(r.get('section') == 'retrieved_part' and r.get('item') == 'verification.json' for r in rows), (meta, err[-300:]))


@case
def t_g3b_assemble_rejects(fx):
    rows = [{'section': 'retrieved', 'item': 'a', 'complete': True, 'parts': 2, 'sha256': sha(b'xy'), 'retrieved_bytes': 2}, {'section': 'retrieved_part', 'item': 'a', 'part': 0, 'b64': base64.b64encode(b'x').decode()}]
    files, status = RG3B.assemble(rows, Path(fx.base))
    check('g3b local: a missing part means no file', 'a' not in files and status['a']['complete'] is False, status)
    rows.append({'section': 'retrieved_part', 'item': 'a', 'part': 1, 'b64': base64.b64encode(b'z').decode()})
    files, status = RG3B.assemble(rows, Path(fx.base))
    check('g3b local: a SHA mismatch means no file', 'a' not in files and status['a']['local_problem'], status)


# ---------------------------------------------------------------- the delivered stdin bytes and scans

def t_scans():
    for gate_mod, label in ((RG1, 'g1'), (RG3A, 'g3a'), (RG3B, 'g3b')):
        src = (C.LIB_SCRIPT.read_bytes() + gate_mod.GATE.remote_script.read_bytes()).decode()
        res = C.token_scan(src, gate_mod.GATE.allowed_tokens, gate_mod.GATE.counts)
        check('scan clean: %s' % label, not res['problems'], res['problems'][:5])
        check('no identity in the script: %s' % label, not C.identity_scan(src), C.identity_scan(src))
    src = C.WRAPPER_SCRIPT.read_bytes().decode()
    res = C.token_scan(src, RG3A.WRAPPER_ALLOWED, RG3A.WRAPPER_COUNTS, sql_statements=0, socket_send=False)
    check('scan clean: wrapper', not res['problems'], res['problems'][:5])
    g3b_src = (C.LIB_SCRIPT.read_bytes() + RG3B.GATE.remote_script.read_bytes()).decode()
    check('g3b scan bites on a write', C.token_scan(g3b_src + "\nos.mkdir('/x')\n", RG3B.ALLOWED, RG3B.COUNTS)['problems'] != [], None)
    check('g3b scan bites on a mode', C.token_scan(g3b_src + "\nopen('/x', 'wb')\n", RG3B.ALLOWED, RG3B.COUNTS)['problems'] != [], None)
    check('wrapper scan bites on a kill', C.token_scan(src + '\nos.kill(1, 9)\n', RG3A.WRAPPER_ALLOWED, RG3A.WRAPPER_COUNTS, sql_statements=0, socket_send=False)['problems'] != [], None)


GROUPS = {'gap': [t_gap_pure], 'scan': [t_scans],
          'g1': [t_g1_ok, t_g1_refusals, t_g1_race, t_g1_write_fail, t_g1_after_mode, t_g1_after_sha, t_g1_after_size, t_g1_load_config_fail, t_g1_real_load_config],
          'g3a_check': [t_g3a_all_true_start, t_g3a_h5_not_opened, t_g3a_external_exception_starts, t_g3a_partial_margin_low, t_g3a_stage_gate_false, t_g3a_stage_gate_false_all_known, t_g3a_disk_gate_false_known, t_g3a_ledger_down, t_g3a_status_inconsistent, t_g3a_iso_unlistable, t_g3a_extra_none_outside, t_g3a_refusals],
          'start': [t_start_stable_identity, t_start_exit_record_rc0, t_early_exit, t_killed_by_signal, t_disconnect_continues, t_broken_stdout_before_start, t_broken_stdout_after_start, t_start_failure_not_retried, t_second_run_refused, t_receipt_kinds, t_wrapper_spawn_failed, t_wrapper_exclusive],
          'g3b': [t_g3b_running, t_g3b_pass_and_fields, t_g3b_refused_run, t_g3b_record_missing, t_g3b_contradictions, t_g3b_no_launcher, t_g3b_two_run_dirs, t_g3b_caps, t_g3b_changed_during_read, t_g3b_assemble_rejects]}


def main():
    out = sys.argv[1]
    groups = sys.argv[2:] or list(GROUPS)
    for g in groups:
        for fn in GROUPS[g]:
            try:
                fn()
            except Exception as exc:
                import traceback
                check(fn.__name__ + ' raised', False, traceback.format_exc()[-1200:] + repr(exc))
    failed = [c for c in CHECKS if not c['ok']]
    Path(out).write_text(json.dumps({'groups': groups, 'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'checks': CHECKS}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('%d checks, %d failed' % (len(CHECKS), len(failed)))
    for c in failed:
        print('FAIL', ascii(c['check']), ascii(c['detail'])[:700])
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
