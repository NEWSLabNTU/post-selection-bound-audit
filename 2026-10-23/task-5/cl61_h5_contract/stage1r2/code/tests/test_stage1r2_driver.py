"""CL65 r2: local test of stage1_driver.main (v2) with the real ledger code (in-process LedgerScheduler on a temp SQLite
behind a fake socket client), the real stage-0 d_parent/shared_budget, and fake shell runs that write the
receipts a real supervisor would.  Only launch_shell / exit_proof (Linux /proc, systemd) are faked."""
import hashlib
import json
import shutil
import sys
import tempfile
import types
import os
from pathlib import Path

if not hasattr(os, 'getsid'):  # Windows test host only
    os.getsid = lambda pid: None

HERE = Path(__file__).resolve().parent
S1_CODE = HERE.parent  # stage1r2/code: supervisor v2, verify_full_h5 v2, stage1_driver v2
S0_CODE = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code')
C_DIR = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\C')
FILES = ['supervisor.py', 'd_parent.py', 'run_full_autobot_h5.py', 'verify_full_h5.py', 'base_dataset_provenance.py',
         'shared_budget.py', 'ledger_client.py']
EVENTS = 'low 0\nhigh 0\nmax 0\noom 0\noom_kill 0\noom_group_kill 0'


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def setup(tmp, scenario):
    code = tmp / 'code'
    code.mkdir()
    for name in FILES:
        src = S1_CODE / name if (S1_CODE / name).exists() else S0_CODE / name
        shutil.copy(src, code / name)
    shutil.copy(S1_CODE / 'stage1_driver.py', code / 'stage1_driver.py')
    root = (tmp / 'project').resolve()
    (root / 'data/h5').mkdir(parents=True)
    control = root / 'runtime/task_CL62'
    control.mkdir(parents=True)
    rec = {'recordings': [{'token': 'rec%02d' % i} for i in range(24)], 'index_reservations': [{'token': 'idx0'}]}
    (tmp / 'recovered_index.result.json').write_text(json.dumps(rec))
    cfg = {'batch_id': 'train-s02-batch-0006', 'targets': 41600, 'task_id': 'cl62-test', 'component': 'cl62_full_autobot_h5',
           'output_root': str(root / 'data/h5/train-s02-batch-0006-autobot-full'), 'control_dir': str(control),
           'code_dir': str(code), 'c_dir': str(C_DIR), 'cross_stage_ledger_sha256': sha(C_DIR / 'cross_stage_ledger.py'),
           'endpoint': {'kind': 'tcp', 'port': 1}, 'project_root': str(root), 'python': '/py',
           'code_sha256': {n: sha(code / n) for n in FILES + ['stage1_driver.py']},
           'recovered_index': {'path': str(tmp / 'recovered_index.result.json'), 'sha256': sha(tmp / 'recovered_index.result.json')},
           'tmpfs_bytes': 2 << 30, 'rlimit_as_bytes': 16 << 30, 'wall_seconds': 21600, 'memory_max_bytes': 12 << 30,
           'future_autobot_h5_bytes': 465553285660, 'e_dir': '/e', 'unitraj_root': '/u', 'e_sha256': {'run_dynamic_autobot_sample.py': 'x'},
           'unitraj_source_sha256': {}, 'provenance_base_dataset': {}, 'read_config': {}, 'a_targets': {}, 'scene_manifest': {},
           'conversion_binding': {}, 'dataset_mapping': {}, 'scenario_root': '/s', 'expected_scene_count': 3532,
           'checker_timeout_seconds': 7200, 'sample': {},
           'retained': {'h5': {'path': '/retained/0.h5', 'sha256': 'a' * 64}, 'provenance': {'path': '/retained/p', 'sha256': 'b' * 64}}}
    raw = json.dumps(cfg).encode()
    (control / 'stage1_config.json').write_bytes(raw)
    return cfg, control, hashlib.sha256(raw).hexdigest(), code


def run_case(name, free=8_108_787_752_960, missing_token=False, bad_verify_sha=False, swap_peak='0'):
    tmp = Path(tempfile.mkdtemp(prefix='cl62_%s_' % name))
    try:
        cfg, control, cfg_sha, code = setup(tmp, name)
        sys.path[:0] = [str(code), str(C_DIR)]
        for mod in ('d_parent', 'cross_stage_ledger', 'shared_budget', 'ledger_client'):
            sys.modules.pop(mod, None)
        import cross_stage_ledger as C
        import d_parent as D
        budgets = {n: C.Budget(n, cap, 4294967296) for n, cap in
                   (('scenes', 900_000_000_000), ('wayformer_h5', 2_250_000_000_000), ('autobot_h5', 1_100_000_000_000))}
        root = Path(cfg['project_root'])
        lcfg = C.LedgerConfig(root, root / 'ledger.sqlite3', 4_000_000_000_000, budgets, (), {'kind': 'tcp', 'port': 1}, 4096, 65536)
        ledger = C.LedgerScheduler(lcfg, disk_free=lambda p: free, process_refs=lambda r, i: [], sleeper=lambda s: None)
        now = 1
        for i, tok in enumerate(['rec%02d' % i for i in range(24)] + ['idx0']):
            if missing_token and i == 3:
                continue
            ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                              (tok, 'task-' + tok, 'scenes', 'c', str(root / ('r' + tok)), 4096, 4096, 'COMMITTED', now, now))
        ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                          ('973eb53b534e4845af2ae608751484f2', 'old-held', 'autobot_h5', 'c', str(root / 'old'), 1073741824, 0, 'HELD', now, now))
        os.statvfs = lambda path: types.SimpleNamespace(f_bavail=free, f_frsize=1)  # Windows test host only
        fake = types.ModuleType('ledger_client')
        fake.LedgerClient = lambda endpoint: ledger
        sys.modules['ledger_client'] = fake

        def fake_launch(unit, command, wall, stderr_path, on_line=None, kill_after=None):
            plan_path = Path(command[-1])
            plan = json.loads(plan_path.read_text())
            out = Path(plan['shell']['product_dir'])
            if plan['role'] == 'VERIFY':
                assert plan['verify']['retained'] == cfg['retained']
            rx = {'status': 'WORKER_EXIT_0', 'plan_sha256': sha(plan_path), 'sampled': {'memory.swap.current_max': 0},
                  'schema': 'cl61-supervisor-receipt-v2', 'worker_start_unix_ns': 10 ** 9, 'worker_end_unix_ns': 3 * 10 ** 9,
                  'worker_rusage': {'ru_maxrss_kib': 2048 if plan['role'] == 'WRITE' else 1024},
                  'cgroup_final': {'memory.events': EVENTS, 'memory.swap.current': '0', 'memory.swap.peak': swap_peak}}
            if plan['role'] == 'WRITE':
                (out / '0.h5').write_bytes(b'h' * 10000)
                (out / 'gate_report.json').write_text(json.dumps({'status': 'PASS'}))
            else:
                (out / 'verification.json').write_text(json.dumps({'status': 'PASS'}))
                if bad_verify_sha:
                    rx['plan_sha256'] = '0' * 64
            (out / plan['shell']['receipt_name']).write_text(json.dumps(rx))
            if on_line:
                on_line({'kind': 'heartbeat'})
            return {'unit': unit, 'command': command, 'returncode': 0, 'outer': {'pid': 999999, 'start_ticks': 1},
                    'lines': [], 'stderr': '', 'killed_by_parent': None, 'started_unix_ns': 0, 'ended_unix_ns': 5 * 10 ** 9}
        D.launch_shell = fake_launch
        D.exit_proof = lambda unit, outer, output_root, refs: {'ok': True}
        import stage1_driver
        code_rc = stage1_driver.main(['x', str(control / 'stage1_config.json'), cfg_sha])
        receipt = json.loads((control / 'D_PARENT_RECEIPT.json').read_text())
        rows = [dict(r) for r in ledger.db.execute("SELECT state FROM reservations WHERE task_id='cl62-test'")]
        gates = next((s['result'] for s in receipt.get('steps', []) if s['step'] == 'budget_four_gates'), None)
        return {'rc': code_rc, 'status': receipt['status'], 'run_metrics': receipt.get('run_metrics'), 'failure': receipt.get('failure'), 'ledger': rows,
                'inflight_used': gates and gates['all_unique_unwritten'], 'future': gates and gates['future'],
                'next': gates and gates['next'], 'plans': sorted(p.name for p in control.iterdir())}
    finally:
        for mod in ('stage1_driver', 'd_parent', 'cross_stage_ledger', 'shared_budget', 'ledger_client'):
            sys.modules.pop(mod, None)
        sys.path[:] = [p for p in sys.path if not p.startswith(str(tmp))]
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    out = {'success': run_case('ok'), 'missing_token': run_case('tok', missing_token=True),
           'budget_rejected': run_case('budget', free=4_000_000_000_000 + 10 ** 9),
           'verify_plan_sha_mismatch': run_case('sha', bad_verify_sha=True),
           'swap_peak_nonzero': run_case('swap', swap_peak='4096')}
    assert out['success']['status'] == 'COMMITTED' and out['success']['ledger'] == [{'state': 'COMMITTED'}]
    assert out['success']['inflight_used'] == 1073741824 + 42_422_243_329
    assert out['success']['future'] == 465553285660 and out['success']['next'] == 36118081536
    m = out['success']['run_metrics']
    assert m['WRITE']['worker_rusage']['ru_maxrss_kib'] == 2048 and m['VERIFY']['worker_rusage']['ru_maxrss_kib'] == 1024
    assert m['VERIFY']['shell_seconds'] == 5.0 and m['VERIFY']['worker_seconds'] == 2.0
    assert out['missing_token']['status'] == 'STOPPED_BEFORE_RESERVE' and out['missing_token']['ledger'] == []
    assert out['budget_rejected']['status'] == 'STOPPED_BEFORE_RESERVE' and out['budget_rejected']['ledger'] == []
    for k in ('verify_plan_sha_mismatch', 'swap_peak_nonzero'):
        assert out[k]['status'] == 'FAILED_HELD_CLOSED' and out[k]['ledger'] == [{'state': 'CLOSED_RESIDUAL'}], out[k]
    out['status'] = 'PASS'
    print(json.dumps(out, sort_keys=True))


if __name__ == '__main__':
    main()
