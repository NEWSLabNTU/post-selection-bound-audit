"""Local unit tests for d_parent.run_batch against the real ledger code (cross_stage_ledger.py 81af7620,
in-process LedgerScheduler on a temp SQLite; no socket, no production ledger).  The shell launcher and
exit proof are fakes here; the real ones are exercised by V0-V8 on the server."""
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
C_DIR = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\C')
sys.path[:0] = [str(CODE), str(C_DIR)]
import cross_stage_ledger as C  # noqa: E402
import d_parent as D  # noqa: E402
import shared_budget  # noqa: E402

GOOD_EVENTS = 'low 0\nhigh 0\nmax 0\noom 0\noom_kill 0\noom_group_kill 0'


def receipt(status='WORKER_EXIT_0', oom='0', swap=0):
    return {'status': status, 'sampled': {'memory.swap.current_max': swap},
            'cgroup_final': {'memory.events': GOOD_EVENTS.replace('oom_kill 0', 'oom_kill ' + oom),
                             'memory.swap.current': str(swap)}}


def make_env(tmp, free=10 ** 13):
    root = tmp / 'project'
    (root / 'data/h5').mkdir(parents=True)
    budgets = {n: C.Budget(n, cap, 4294967296) for n, cap in
               (('scenes', 900_000_000_000), ('wayformer_h5', 2_250_000_000_000), ('autobot_h5', 1_100_000_000_000))}
    cfg = C.LedgerConfig(root.resolve(), (root / 'ledger.sqlite3').resolve(), 4_000_000_000_000, budgets, (),
                         {'kind': 'tcp', 'port': 1}, 4096, 65536)
    ledger = C.LedgerScheduler(cfg, disk_free=lambda p: free, process_refs=lambda r, i: [], sleeper=lambda s: None)
    return root, ledger


def fake_launcher(output, write_files, verify_files, write_rc=0):
    def launcher(role):
        files = write_files if role == 'WRITE' else verify_files
        for name, data in files.items():
            (output / name).write_bytes(data if isinstance(data, bytes) else json.dumps(data).encode())
        return {'unit': 'h5-test', 'returncode': write_rc if role == 'WRITE' else 0, 'lines': [],
                'stderr': '', 'killed_by_parent': None, 'outer': {'pid': 999999, 'start_ticks': 12345}}
    return launcher


def good_files():
    write = {'0.h5': b'h' * 5000, 'provenance.jsonl': b'{}\n', 'gate_report.json': {'status': 'PASS'},
             'supervisor_receipt.json': receipt()}
    verify = {'verification.json': {'status': 'PASS'}, 'supervisor_receipt_verify.json': receipt()}
    return write, verify


def run(tmp, write, verify, *, free=10 ** 13, write_rc=0, proof_ok=True, future=0, mutate_on_sleep=False,
        pre_exist=False):
    root, ledger = make_env(tmp, free)
    output = root / 'data/h5/train-s02-batch-0006'
    if pre_exist:
        output.mkdir()
    cfg = {'batch_id': 'train-s02-batch-0006', 'output_root': str(output), 'targets': 10,
           'task_id': 'cl61-test-batch6', 'component': 'cl61_full_autobot_h5', 'future_by_stage': {'autobot_h5': future}}
    calls = []
    original_authorize = ledger.authorize_write
    ledger.authorize_write = lambda **kw: calls.append(kw) or original_authorize(**kw)
    sleep = (lambda s: (output / '0.h5').write_bytes(b'x' * 7000)) if mutate_on_sleep else (lambda s: None)
    result = D.run_batch(cfg, ledger, ledger.status, lambda: free,
                         fake_launcher(output, write, verify, write_rc),
                         lambda r: {'ok': proof_ok}, C._tree_state, sleep=sleep)
    rows = [dict(r) for r in ledger.db.execute('SELECT state, reserved_bytes, actual_written_bytes FROM reservations')]
    arts = [dict(r) for r in ledger.db.execute('SELECT actual_allocated_bytes, source, sha256 FROM artifacts')]
    return result, rows, arts, calls, output


def main():
    out = {}
    base = Path(tempfile.mkdtemp(prefix='cl61_dparent_'))
    try:
        assert D.batch_reservation(859) == ((((859 * 684254 * 5 + 3) // 4) + 4095) // 4096) * 4096 + 512 * 1024 * 1024
        out['reservation_859_targets'] = D.batch_reservation(859)

        w, v = good_files()
        r, rows, arts, calls, output = run(base / 'ok', w, v)
        assert r['status'] == 'COMMITTED', r
        assert rows[0]['state'] == 'COMMITTED' and len(arts) == 1 and arts[0]['source'] == 'PRODUCTION_COMMIT'
        assert arts[0]['actual_allocated_bytes'] == C._tree_state(output)['actual_allocated_bytes']
        assert arts[0]['sha256'] == D.sha256_manifest(output)
        assert calls == [{'token': r['token'], 'actual_written_bytes': 0, 'next_write_bytes': r['reservation_bytes']}]
        assert [s['step'] for s in r['steps']] == ['budget_four_gates', 'reserve', 'authorize_write', 'mkdir',
                                                    'shell_WRITE', 'exit_proof_WRITE', 'shell_VERIFY', 'exit_proof_VERIFY',
                                                    'product_checks', 'two_snapshots', 'commit']
        assert r['steps'][-1]['post_commit_tree_equal'] is True
        out['success'] = 'COMMITTED, one authorize_write(actual=0,next=reserved), post-commit tree equal'

        def failing(name, expect_files, **kw):
            w2, v2 = good_files()
            r, rows, arts, calls, output = run(base / name, w2, v2, **kw)
            assert r['status'] == 'FAILED_HELD_CLOSED', (name, r.get('status'), r.get('failure'), r.get('hold_error'))
            assert rows[0]['state'] == 'CLOSED_RESIDUAL' and arts[0]['source'] == 'HELD_RESIDUAL_COMMIT'
            assert sorted(p.name for p in output.iterdir()) == sorted(expect_files), name  # nothing deleted
            close = next(s for s in r['steps'] if s['step'] == 'close_held')['result']
            assert close['worker_exit_proof']['mode'] == 'PID_START_IDENTITY_EXITED'
            return r['failure']

        out['writer_exit_1'] = failing('w1', list(w), write_rc=1)
        out['exit_proof_failed'] = failing('proof', list(w), proof_ok=False)

        w3, v3 = good_files()
        for i in range(11):  # 6 regular files + 11 = 17 > 16
            w3['extra_%02d.bin' % i] = b'e'
        r, rows, *_ = run(base / 'many', w3, v3)
        assert r['status'] == 'FAILED_HELD_CLOSED' and 'product checks' in r['failure']
        assert next(s for s in r['steps'] if s['step'] == 'product_checks')['result']['file_count'] == 17
        out['17_files'] = r['failure']

        w4, v4 = good_files()
        w4['supervisor_receipt.json'] = receipt(oom='1')
        r, *_ = run(base / 'oom', w4, v4)
        assert r['status'] == 'FAILED_HELD_CLOSED'
        out['oom_kill_recorded'] = r['failure']

        w5, v5 = good_files()
        v5['supervisor_receipt_verify.json'] = receipt(swap=4096)
        r, *_ = run(base / 'swap', w5, v5)
        assert r['status'] == 'FAILED_HELD_CLOSED'
        out['swap_nonzero'] = r['failure']

        w6, v6 = good_files()
        r, *_ = run(base / 'mutate', w6, v6, mutate_on_sleep=True)
        assert r['status'] == 'FAILED_HELD_CLOSED' and 'changed between snapshots' in r['failure']
        out['tree_changed_between_snapshots'] = r['failure']

        w7, v7 = good_files()
        try:
            run(base / 'budget', w7, v7, free=4_000_000_000_000 + 100)
            raise AssertionError('budget gate should reject')
        except shared_budget.BudgetRejected:
            pass
        root = base / 'budget' / 'project'
        assert not (root / 'data/h5/train-s02-batch-0006').exists()
        out['budget_rejected_before_reserve'] = 'BudgetRejected; product dir not created'

        w8, v8 = good_files()
        try:
            run(base / 'exists', w8, v8, pre_exist=True)
            raise AssertionError('existing product dir should stop')
        except D.Stop as exc:
            out['existing_product_dir'] = str(exc)

        w9, v9 = good_files()
        try:
            run(base / 'future', w9, v9, future=1_100_000_000_000)
            raise AssertionError('future obligations over the stage cap should reject')
        except shared_budget.BudgetRejected:
            out['future_over_cap_rejected'] = 'BudgetRejected'
        out['status'] = 'PASS'
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print(json.dumps(out, sort_keys=True))


if __name__ == '__main__':
    main()
