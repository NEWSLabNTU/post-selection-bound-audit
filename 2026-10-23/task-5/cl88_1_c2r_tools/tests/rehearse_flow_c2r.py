"""CL v0.88.1: the five rehearsals of the v0.88 approval note item 5, to commit and not only to line 16.
REAL: driver v4.1 (run, start_problems, run_train_batch, ledger_settle, unchanged), cross_stage_ledger 81af7620 as an in-process
LedgerScheduler on a temp SQLite, d_parent, shared_budget.  SIMULATED: the shells (WRITE / EXPECT / VERIFY are the fake shells of
cl75_driver_v4/tests/test_serial_driver_v4.py), small fixture products, statvfs, the process references.  So this is
「真实驱动 + 模拟账本后端数据 / 外壳」, NOT a real H5 full-flow verification.
Fixture = Env41 of cl83_driver_v4_1/tests/test_v4_1_resume.py (imported read only, its Env41 state: batches 6, 7, 9-20 COMMITTED, 8
ACCEPTED, dev-v1 CLOSED_RESIDUAL) moved to the C-2R state: 0002 COMMITTED, the old 0003 FAILED_HELD_CLOSED with its residual and
receipt, a 15-line progress.jsonl, batch 0003 under the new identity, the candidate record's fields with fixture values, the real
three user texts.  Run: python -B rehearse_flow_c2r.py -> JSON on stdout (the driver's own log rows are captured)."""
import contextlib
import copy
import hashlib
import importlib.util
import io
import json
import shutil
import sys
import traceback
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
D41 = T5 / 'cl83_driver_v4_1'
sys.path.insert(0, str(TOOLS))
import poll_c2r as P  # noqa: E402

spec = importlib.util.spec_from_file_location('test_v4_1_resume_ro', str(D41 / 'tests/test_v4_1_resume.py'))
T41 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T41)
B = T41.B
B3, B4, B5, B1 = B[3], B[4], B[5], B[1]
PLAN = [B3, B4, B5, B1]
OLD_TOKEN = '611e9a08aea748da82d08b5ffd6a941d'
OLD_TASK = 'cl63-train-s02-batch-0003-autobot-full'
NEW_TASK = 'cl88-train-s02-batch-0003-autobot-full-r2'
NOTE = TOOLS / 'APPROVAL_NOTE_CL_v0_88_1.md'
RECORD = TOOLS / 'record/RESUME_EXCEPTION_RULING_dev-v1_c2r.json'
RESULTS, DETAILS = {}, {}


def sha(b): return hashlib.sha256(b).hexdigest()


def write_json(path, doc):
    Path(path).write_bytes(json.dumps(doc, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8'))


class EnvC2R(T41.Env41):
    def __init__(self, name, behaviors=None):
        super().__init__(name, behaviors)
        cfg = self.cfg
        self._committed(B[2])  # 0002 COMMITTED (product + receipt + ledger), appended to prior_committed
        cfg['resume']['start'] = B3
        cfg['execution_list'] = list(PLAN)
        e3 = self.by_id[B3]
        self.old_out = Path(e3['output_root'])
        self.old_out.mkdir()
        for n, data in (('0.h5', b'o' * 6000), ('provenance.jsonl', b'{}\n'), ('native.log', b'x\n'), ('full_sample.json', b'{}'), ('identities.json', b'[]'),
                        ('file_list.pkl', b'p'), ('writer_identity.json', b'{}')):
            (self.old_out / n).write_bytes(data)
        self.ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                               (OLD_TOKEN, OLD_TASK, 'autobot_h5', 'cl63_full_autobot_h5', str(self.old_out.resolve()), 32348696576, 0, 'HELD', 1, 1))
        close = self.ledger.close_held(token=OLD_TOKEN, expected_task_id=OLD_TASK, expected_output_root=str(self.old_out), worker_pid=999999, worker_start_ticks=1)
        self.old_close = close
        rdir = self.control / B3 / 'run-old'
        rdir.mkdir(parents=True)
        self.old_receipt = rdir / 'BATCH_RECEIPT.json'
        write_json(self.old_receipt, {'schema': 'cl61-d-parent-receipt-v1', 'variant': 'cl75-train-v4', 'batch_id': B3, 'token': OLD_TOKEN, 'status': 'FAILED_HELD_CLOSED',
                                      'failure': 'Stop: exit proof failed after WRITE', 'ledger_state': 'CLOSED_RESIDUAL', 'steps': [{'step': 'close_held', 'result': close}]})
        self.progress_path = self.control / 'progress.jsonl'
        old_lines = [json.dumps({'kind': 'batch_end', 'batch_id': B3 if i == 14 else B[2], 'run_tag': 'run-old', 'n': i}, sort_keys=True) + '\n' for i in range(15)]
        self.progress_path.write_bytes(''.join(old_lines).encode('utf-8'))
        self.progress_base = self.progress_path.read_bytes()
        e3['task_id'] = NEW_TASK
        e3['output_root'] = str(self.root / 'data/h5/train-s02-batch-0003-autobot-full-r2')
        self.new_root = Path(e3['output_root'])
        self.calls.clear()
        self._bind_record()
        self.write_config()

    def _bind_record(self, edit=None):
        """The candidate record with the fixture values in the keys the driver compares; user_sources as they are (real texts)."""
        e = T41.entry(self)
        ruling = Path(e['ruling_record']['path']).parent
        if not any(Path(b['path']).name == NOTE.name for b in e['ruling_sources']):
            shutil.copy(NOTE, ruling / NOTE.name)
            e['ruling_sources'].append({'path': str(ruling / NOTE.name), 'sha256': sha(NOTE.read_bytes())})
        rec = json.loads(RECORD.read_bytes())
        for k, v in (('token', e['token']), ('task_id', e['task_id']), ('output_root', e['output_root']), ('expected_tree_state_sha256', e['expected_tree_state_sha256']),
                     ('committed_residual_bytes', e['committed_residual_bytes']), ('failure_receipt_sha256', e['failure_receipt']['sha256']),
                     ('close_held_receipt_sha256', e['close_held_receipt']['sha256'])):
            rec[k] = v
        assert rec['execution_list'] == PLAN
        if edit:
            edit(rec)
        write_json(e['ruling_record']['path'], rec)
        e['ruling_record']['sha256'] = T41.sha_path(e['ruling_record']['path'])

    def rows(self):
        return {r['token']: dict(r) for r in self.ledger.db.execute('SELECT * FROM reservations WHERE stage=?', ('autobot_h5',))}

    def new_row(self):
        return next((dict(r) for r in self.ledger.db.execute('SELECT * FROM reservations WHERE task_id=?', (NEW_TASK,))), None)

    def old_state(self):
        row = dict(self.ledger.db.execute('SELECT * FROM reservations WHERE token=?', (OLD_TOKEN,)).fetchone())
        return {'row': row, 'tree': self.C._tree_state(self.old_out), 'receipt': sha(self.old_receipt.read_bytes()),
                'files': {p.name: sha(p.read_bytes()) for p in self.old_out.iterdir()}, 'run_dir': sorted(p.name for p in self.old_receipt.parent.iterdir())}


def poll_reading(env, driver_alive=True):
    """What the poll script would read, from the real files of this rehearsal, run through the real poll_c2r.judge."""
    data = env.progress_path.read_bytes()
    lines = data.split(b'\n')
    prefix = b''.join(l + b'\n' for l in lines[:15])
    new = [l.decode('utf-8') for l in lines[15:] if l]
    receipts = {}
    for i, text in enumerate(new):
        p = json.loads(text)
        raw = Path(p['receipt_path']).read_bytes()
        rx = json.loads(raw)
        steps = {s['step']: s for s in rx.get('steps', [])}
        receipts[str(i)] = {'sha256': sha(raw), 'batch_id': rx.get('batch_id'), 'token': rx.get('token'), 'run_tag': (rx.get('serial') or {}).get('run_tag'), 'status': rx.get('status'),
                            'reserve_task_id': ((steps.get('reserve') or {}).get('result') or {}).get('task_id'), 'mkdir_path': (steps.get('mkdir') or {}).get('path')}
    tag = json.loads(new[0])['run_tag'] if new else None
    return {'prefix': {'sha256': sha(prefix), 'bytes': len(prefix), 'lines': 15}, 'progress_ends_with_newline': data.endswith(b'\n'), 'new_lines': new, 'receipts': receipts,
            'run_tag': tag, 'driver': {'alive': driver_alive}, 'progress_line_count': data.count(b'\n')}


def poll_judge(env):
    saved = P.BASE_SHA, P.BASE_SIZE, P.NEW_0003
    res = poll_reading(env)
    P.BASE_SHA, P.BASE_SIZE = sha(env.progress_base), len(env.progress_base)
    P.NEW_0003 = {'task_id': NEW_TASK, 'output_root': str(env.new_root)}
    try:
        return P.judge(res, 15), res
    finally:
        P.BASE_SHA, P.BASE_SIZE, P.NEW_0003 = saved


def refused_at_start(env, start):
    rc, rows = env.run(start=start, through=B1)
    assert rc == 3, (rc, rows[-2:])
    files = sorted(env.control.glob('START_REFUSED_*.json'))
    assert len(files) == 1 and env.calls == [] and env.new_row() is None
    doc = json.loads(files[-1].read_text(encoding='utf-8'))
    return doc['problems'], doc


def case(name, fn):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            DETAILS[name] = fn()
        RESULTS[name] = 'PASS'
    except Exception as exc:
        RESULTS[name] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-1200:])


def with_env(name, fn, behaviors=None):
    env = EnvC2R(name, behaviors)
    try:
        return fn(env)
    finally:
        env.close()


def r1_four_batches_in_order():
    def body(env):
        before, b_usage = env.old_state(), env.ledger._budget_usage('autobot_h5')
        rc, rows = env.run(start=B3, through=B1)
        assert rc == 0, rows[-3:]
        assert [r['batch_id'] for r in rows if r.get('event') == 'batch_start'] == PLAN
        assert [r['status'] for r in rows if r.get('event') == 'batch_end'] == ['COMMITTED'] * 4
        data = env.progress_path.read_bytes()
        assert data.startswith(env.progress_base) and data.count(b'\n') == 19
        new = [json.loads(l) for l in data[len(env.progress_base):].decode('utf-8').splitlines()]
        assert [x['batch_id'] for x in new] == PLAN and len({x['run_tag'] for x in new}) == 1 and new[0]['run_tag'] != 'run-old'
        row = env.new_row()
        assert row['state'] == 'COMMITTED' and row['output_root'] == str(env.new_root.resolve()) and row['token'] == new[0]['token'] != OLD_TOKEN
        assert env.old_state() == before, 'old residual, receipt, run dir or ledger row changed'
        rdir = Path(new[0]['receipt_path']).parent
        assert rdir.parent.name == B3 and rdir.name == new[0]['run_tag'] and (env.control / B3 / 'run-old').is_dir()
        assert sorted(p.name for p in (env.control / B3).iterdir()) == sorted(['run-old', new[0]['run_tag']])
        plan = json.loads((rdir / 'plan_write.json').read_text(encoding='utf-8'))
        assert plan['shell']['product_dir'] == str(env.new_root) and plan['writer']['output_root'] == str(env.new_root)
        assert env.calls.count('reserve') == 4 and env.calls.count('commit') == 4 and 'close_held' not in env.calls
        j, _ = poll_judge(env)
        assert j['problems'] == [] and not j['not_committed'], j
        usage = env.ledger._budget_usage('autobot_h5')
        added = sum(x['committed_bytes'] for x in new)
        assert usage['committed_bytes'] == b_usage['committed_bytes'] + added
        ev = next(r for r in rows if r.get('event') == 'resume_exception_checked')['evidence']['dev-v1']
        assert ev['ruling_id'] == 'CL88-1-C2R-RESUME-EXCEPTION-dev-v1' and ev['ruling_source_2']['sha256_read'] == sha(NOTE.read_bytes())
        return {'order': [x['batch_id'] for x in new], 'run_tag_differs_from_old': True, 'old_residual_receipt_ledger_unchanged': True, 'progress_prefix_kept': True,
                'poll_judge_problems': j['problems'], 'ledger_calls': {k: env.calls.count(k) for k in ('reserve', 'authorize_write', 'commit', 'hold', 'close_held')}}
    return with_env('r1', body)


def r2_0003_fail_stops():
    def body(env):
        before, b_usage = env.old_state(), env.ledger._budget_usage('autobot_h5')
        rc, rows = env.run(start=B3, through=B1)
        assert rc == 1, rows[-2:]
        assert [r['batch_id'] for r in rows if r.get('event') == 'batch_start'] == [B3], 'entered a later batch'
        assert not any(r.get('event') == 'batch_start' and r['batch_id'] == B4 for r in rows)
        new = env.new_row()
        assert new['state'] == 'CLOSED_RESIDUAL' and new['token'] != OLD_TOKEN and new['output_root'] == str(env.new_root.resolve())
        assert env.old_state() == before
        usage = env.ledger._budget_usage('autobot_h5')
        assert usage['committed_bytes'] == b_usage['committed_bytes'] + new['actual_written_bytes'], 'second residual not billed'
        assert not any(env.by_id[b]['output_root'] and Path(env.by_id[b]['output_root']).exists() for b in (B4, B5, B1))
        j, _ = poll_judge(env)
        assert j['not_committed'] and j['not_committed'][0]['batch_id'] == B3 and not j['problems'], j
        return {'driver_rc': rc, 'new_state': new['state'], 'both_residuals_billed': True, 'old_unchanged': True, 'not_entered': [B4, B5, B1], 'poll_stop': j['not_committed']}
    return with_env('r2', body, {(B3, 'WRITE'): 'write_other_fail'})


def r3_mixed_identities():
    out = {}

    def old_task_new_root(env):
        env.by_id[B3]['task_id'] = OLD_TASK
        env.write_config()
        before = env.old_state()
        rc, rows = env.run(start=B3, through=B1)
        end = next(r for r in rows if r.get('event') == 'batch_end')
        assert rc == 1 and end['status'] == 'STOPPED_BEFORE_RESERVE' and 'UNIQUE' in end['failure'], end
        assert env.old_state() == before and not env.new_root.exists() and 'authorize_write' not in env.calls
        return {'refused_by': 'real ledger (task_id UNIQUE) inside the frozen driver path', 'failure': end['failure'][:200]}
    out['old_task_id_new_root'] = with_env('r3a', old_task_new_root)

    def new_task_old_root(env):
        env.by_id[B3]['output_root'] = str(env.old_out)
        env.write_config()
        before = env.old_state()
        problems, _ = refused_at_start(env, start=B3)
        assert any('product dir already exists' in p for p in problems), problems
        assert env.old_state() == before
        return {'refused_by': 'frozen driver start_problems', 'problems': problems}
    out['new_task_id_old_root'] = with_env('r3b', new_task_old_root)

    def prior_with_old_token(env):
        p = next(x for x in env.cfg['resume']['prior_committed'] if x['batch_id'] == B[2])
        p['token'] = OLD_TOKEN
        env.write_config()
        problems, _ = refused_at_start(env, start=B3)
        assert any(B[2] in x for x in problems), problems
        return {'refused_by': 'frozen driver start_problems', 'problems': problems}
    out['prior_0002_with_old_0003_token'] = with_env('r3c', prior_with_old_token)

    def prior_with_old_receipt(env):
        p = next(x for x in env.cfg['resume']['prior_committed'] if x['batch_id'] == B[2])
        p['receipt'] = {'path': str(env.old_receipt), 'sha256': T41.sha_path(env.old_receipt)}
        env.write_config()
        problems, _ = refused_at_start(env, start=B3)
        assert any('not the COMMITTED receipt' in x for x in problems), problems
        return {'refused_by': 'frozen driver start_problems', 'problems': problems}
    out['prior_0002_with_old_0003_receipt'] = with_env('r3d', prior_with_old_receipt)

    def poll_old_receipt_line(env):  # the poll crossing: a 0003 line whose receipt is the old one
        rc, _ = env.run(start=B3, through=B3)
        assert rc == 0
        lines = env.progress_path.read_bytes()[len(env.progress_base):].decode('utf-8').splitlines()
        row = json.loads(lines[0])
        row['receipt_path'], row['receipt_sha256'] = str(env.old_receipt), T41.sha_path(env.old_receipt)
        env.progress_path.write_bytes(env.progress_base + (json.dumps(row) + '\n').encode('utf-8'))
        j, _ = poll_judge(env)
        assert j['problems'], j
        return {'refused_by': 'local tool (poll judge)', 'problems': j['problems']}
    out['progress_line_with_old_receipt'] = with_env('r3e', poll_old_receipt_line)
    return out


def r4_new_root_exists():
    def body(env):
        env.new_root.mkdir()
        before = env.old_state()
        problems, _ = refused_at_start(env, start=B3)
        assert any('train-s02-batch-0003: product dir already exists' in p for p in problems), problems
        assert env.old_state() == before and list(env.new_root.iterdir()) == []
        return {'refused_by': 'frozen driver start_problems', 'problems': problems}
    return with_env('r4', body)


def r5_old_residual_billing():
    def body(env):
        residual = env.old_close['committed_residual_bytes']
        usage0 = env.ledger._budget_usage('autobot_h5')
        rc, rows = env.run(start=B3, through=B3)
        assert rc == 0, rows[-2:]
        rx = json.loads(Path(json.loads(env.progress_path.read_bytes()[len(env.progress_base):].decode('utf-8').splitlines()[0])['receipt_path']).read_bytes())
        gates = next(s for s in rx['steps'] if s['step'] == 'budget_four_gates')['result']
        st = gates['stages']['autobot_h5']
        assert st['committed'] == usage0['committed_bytes'], (st, usage0)
        art = env.ledger.db.execute('SELECT actual_allocated_bytes, sha256 FROM artifacts WHERE task_id=?', (OLD_TASK,)).fetchone()
        assert art['actual_allocated_bytes'] == residual
        art_old = env.ledger.db.execute('SELECT COUNT(*) n FROM artifacts WHERE task_id=?', (OLD_TASK,)).fetchone()['n']
        assert art_old == 1
        assert rx['serial']['future_obligations']['total'] == sum(e['bytes'] for e in rx['serial']['future_obligations']['items'])
        assert [i['batch_id'] for i in rx['serial']['future_obligations']['items']] == [B4, B5, B1]
        return {'old_residual_bytes_fixture': residual, 'in_stage_committed_at_gate_time': st['committed'], 'artifact_rows_of_old_task': art_old,
                'future_items': [B4, B5, B1], 'current_batch_not_in_future': True, 'formula': 'driver shared_budget.evaluate, unchanged'}
    return with_env('r5', body)


def main():
    for name, fn in (('R1_four_batches_in_order', r1_four_batches_in_order), ('R2_0003_r2_fail_not_entering_0004', r2_0003_fail_stops), ('R3_mixed_old_new_identity_refused', r3_mixed_identities),
                     ('R4_new_root_exists_refused', r4_new_root_exists), ('R5_old_residual_billing_not_lost', r5_old_residual_billing)):
        case(name, fn)
    out = {'label': '真实驱动 + 真实账本代码（进程内临时 SQLite）+ 模拟外壳与小夹具；不是真实 H5 全流程验证', 'results': RESULTS, 'details': DETAILS,
           'driver_sha256': sha((D41 / 'serial_driver.py').read_bytes()), 'summary': {'cases': len(RESULTS), 'passed': sum(v == 'PASS' for v in RESULTS.values())}}
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if all(v == 'PASS' for v in RESULTS.values()) else 1


if __name__ == '__main__':
    sys.exit(main())
