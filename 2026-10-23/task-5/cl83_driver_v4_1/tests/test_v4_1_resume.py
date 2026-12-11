"""CL v0.83: local tests of serial_driver v4.1 (the resume exception for dev-v1) -- no server, no socket.

Fixture: the ORIGINAL v4 flow-test machinery (cl75_driver_v4/tests/test_serial_driver_v4.py, imported read-only and
unchanged: real cross_stage_ledger 81af7620 as an in-process LedgerScheduler on a temp SQLite, real d_parent /
shared_budget, fake shells) with its code dir built from the v4.1 driver plus the unchanged v4 files.  Env41 turns
the v4 fixture into the C-2 state: batches 6, 7, 9..20 COMMITTED (product + receipt + ledger), batch 8 ACCEPTED,
dev-v1 a CLOSED_RESIDUAL residual closed by the real ledger close_held, its failure receipt (with the hold and
close_held steps), a ruling record built by config/build_v4_1_config.make_ruling_record and the REAL user texts
(approval note 6e37ea53, prompt de68bee7) as its sources; v4.1 config with execution_list 2 -> 3 -> 4 -> 5 -> 1.
Run with python -B (nothing is written into cl75_driver_v4 / cl81_c2_resume)."""
import ast
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import traceback
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
D41 = HERE.parent
T5 = D41.parent
V4 = T5 / 'cl75_driver_v4'
sys.path.insert(0, str(D41 / 'config'))
import build_v4_1_config as BC  # noqa: E402


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T = load('cl75_test_serial_driver_v4', V4 / 'tests/test_serial_driver_v4.py')
STAGE = Path(tempfile.mkdtemp(prefix='cl83_stage_'))
shutil.copy(D41 / 'serial_driver.py', STAGE / 'serial_driver.py')
for n in T.V4_FILES:
    if n != 'serial_driver.py':
        shutil.copy(V4 / n, STAGE / n)
T.V4 = STAGE  # Env copies its V4_FILES from here: the v4.1 driver + the unchanged v4 files

B = {n: 'train-s02-batch-%04d' % n for n in range(1, 21)}
DEV = 'dev-v1'
DEV_TASK = 'cl63-dev-v1-autobot-full'
DEV_TOKEN = '9e73a61cde494566b926dd8424c1418b'
ELIST = [B[2], B[3], B[4], B[5], B[1]]
SCHEMA41 = 'cl75-serial-config-v4.1'
CU = 'unitraj/datasets/common_utils.py'
sha, sha_path, binding = T.sha, T.sha_path, T.binding


def write_json(path, doc):
    Path(path).write_bytes(json.dumps(doc, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8'))


class Env41(T.Env):
    def __init__(self, name, behaviors=None, process_refs=None):
        super().__init__(name, behaviors, process_refs)
        self.v4_cfg = json.loads(json.dumps(self.cfg))
        cfg = self.cfg
        cfg['schema'] = SCHEMA41
        ur = self.tmp / 'unitraj'
        (ur / 'unitraj/datasets').mkdir(parents=True)
        (ur / CU).write_bytes(b'# fixture common_utils.py\n')
        cfg['unitraj_root'] = str(ur)
        cfg['code_sha256'][CU] = sha_path(ur / CU)
        cfg['resume']['start'] = B[2]
        cfg['execution_list'] = list(ELIST)
        for n in range(9, 21):
            self._committed(B[n])
        self._dev_residual()
        self.write_config()
        rc, rows = self.accept()
        assert rc == 0, rows[-3:]
        self.calls.clear()

    def _committed(self, bid):
        out = self._product(bid)
        tok = 'tok-' + bid[-4:] + 'c' * 24
        tree = self.C._tree_state(out)
        self.ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                               (tok, 'cl63-%s-autobot-full' % bid, 'autobot_h5', 'c', str(out.resolve()), 10 ** 9,
                                tree['actual_allocated_bytes'], 'COMMITTED', 1, 1))
        rx = {'status': 'COMMITTED', 'token': tok, 'steps': [
            {'step': 'two_snapshots', 'first': tree, 'second': tree},
            {'step': 'commit', 'manifest_sha256': self.D.sha256_manifest(out), 'post_commit_tree_equal': True}]}
        self.cfg['resume']['prior_committed'].append({'batch_id': bid, 'token': tok, 'task_id': 'cl63-%s-autobot-full' % bid,
                                                      'output_root': str(out),
                                                      'receipt': binding(self.inputs / (bid + '.receipt.json'), json.dumps(rx).encode())})

    def _dev_residual(self):
        out = self.root / 'data/h5/dev-v1-autobot-full'
        out.mkdir()
        for n, data in (('0.h5', b'd' * 7000), ('provenance.jsonl', b'{}\n'), ('native.log', b'x\n'),
                        ('checker.stdout.json', b'{}'), ('gate_report.json', b'{}')):
            (out / n).write_bytes(data)
        self.dev_out = out
        reserved = 25968029696
        self.ledger.db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)",
                               (DEV_TOKEN, DEV_TASK, 'autobot_h5', 'cl63_full_autobot_h5', str(out.resolve()), reserved, 0, 'HELD', 1, 1))
        close = self.ledger.close_held(token=DEV_TOKEN, expected_task_id=DEV_TASK, expected_output_root=str(out),
                                       worker_pid=999999, worker_start_ticks=1)
        hold = {'token': DEV_TOKEN, 'state': 'HELD', 'actual_written_bytes': close['committed_residual_bytes'], 'reserved_bytes': reserved}
        rx = {'schema': 'cl61-d-parent-receipt-v1', 'variant': 'cl63-dev', 'batch_id': DEV, 'token': DEV_TOKEN,
              'status': 'FAILED_HELD_CLOSED', 'status_label': 'DEV_JUDGEMENT_FAILED + CLOSED_RESIDUAL',
              'verification_status': 'DEV_JUDGEMENT_FAILED', 'ledger_state': 'CLOSED_RESIDUAL',
              'ledger_actual_written_bytes': close['committed_residual_bytes'], 'ledger_unsettled': False, 'ledger_errors': [],
              'failure': "Stop: dev judgement failed: ['2 missing ego not allowed']", 'driver_version': 'cl75-serial-v4',
              'steps': [{'step': 'reserve'}, {'step': 'dev_judgement', 'ok': False}, {'step': 'hold', 'result': hold},
                        {'step': 'close_held', 'result': close}]}
        rdir = self.control / DEV / 'run-1'
        rdir.mkdir(parents=True)
        write_json(rdir / 'BATCH_RECEIPT.json', rx)
        ruling = self.tmp / 'ruling'
        ruling.mkdir()
        for n in (BC.NOTE[0].name, BC.PROMPT[0].name):
            shutil.copy(D41 / n, ruling / n)
        e = {'batch_id': DEV, 'token': DEV_TOKEN, 'task_id': DEV_TASK, 'output_root': str(out), 'ledger_state': 'CLOSED_RESIDUAL',
             'outcome': 'DEV_JUDGEMENT_FAILED + CLOSED_RESIDUAL', 'expected_tree_state_sha256': close['residual']['tree_state_sha256'],
             'committed_residual_bytes': close['committed_residual_bytes'],
             'failure_receipt': {'path': str(rdir / 'BATCH_RECEIPT.json'), 'sha256': ''},
             'close_held_receipt': {'path': str(rdir / 'BATCH_RECEIPT.json'), 'sha256': ''},
             'ruling_record': {'path': str(ruling / BC.RULING_NAME), 'sha256': ''},
             'ruling_sources': [{'path': str(ruling / n), 'sha256': ''} for n in (BC.NOTE[0].name, BC.PROMPT[0].name)],
             'meaning': 'fixture'}
        self.cfg['resume']['stopped_pending_ruling'] = [e]
        reseal(self, write=False)


def entry(env):
    return env.cfg['resume']['stopped_pending_ruling'][0]


def reseal(env, record_edit=None, write=True):
    """Re-bind every dev evidence SHA (config and ruling record) to the files as they are now; optionally edit the
    record before sealing it -- so a test can leave exactly one inconsistency."""
    e = entry(env)
    for k in ('failure_receipt', 'close_held_receipt'):
        e[k]['sha256'] = sha_path(e[k]['path'])
    for b in e['ruling_sources']:
        b['sha256'] = sha_path(b['path'])
    srcs = [(Path(b['path']).name, b['sha256'], BC.MUST_CONTAIN[Path(b['path']).name]) for b in e['ruling_sources']]
    rec = BC.make_ruling_record(e, env.cfg['execution_list'], srcs)
    if record_edit:
        record_edit(rec)
    write_json(e['ruling_record']['path'], rec)
    e['ruling_record']['sha256'] = sha_path(e['ruling_record']['path'])
    if write:
        env.write_config()


def dev_snapshot(env):
    row = env.ledger.db.execute('SELECT * FROM reservations WHERE token=?', (DEV_TOKEN,)).fetchone()
    files = sorted(str(p.relative_to(env.control)) for p in (env.control / DEV).rglob('*'))
    tree = env.C._tree_state(env.dev_out) if env.dev_out.is_dir() else None
    return tuple(row) if row else None, files, tree


def refused_at_start(env, through=None, start=None):
    before = dev_snapshot(env)
    rc, rows = env.run(start=start or B[2], through=through)
    assert rc == 3, (rc, rows[-2:])
    files = sorted(env.control.glob('START_REFUSED_*.json'))
    assert len(files) == 1
    doc = json.loads(files[-1].read_text(encoding='utf-8'))
    st = env.states()
    assert not any(b in st for b in ELIST), st                               # no train batch reserved
    assert env.calls == [], env.calls                                         # ledger: status only
    assert dev_snapshot(env) == before                                        # dev untouched
    assert DEV not in [b for b, _, _ in getattr(env, 'shell_log', [])]
    return doc['problems'], doc


def refused_at_load(env, start=None, through=None):
    before = dev_snapshot(env)
    try:
        env.run(start=start or B[2], through=through)
    except SystemExit as exc:
        assert env.calls == [] and not list(env.control.glob('START_REFUSED_*.json')) and dev_snapshot(env) == before
        return str(exc)
    raise AssertionError('not refused before start')


def has(problems, *texts):
    return any(all(t in p for t in texts) for p in problems)


RESULTS, DETAILS = {}, {}


def case(fn):
    try:
        DETAILS[fn.__name__] = fn()
        RESULTS[fn.__name__] = 'PASS'
    except Exception as exc:
        RESULTS[fn.__name__] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-900:])


def with_env(name, fn, behaviors=None):
    env = Env41(name, behaviors)
    try:
        return fn(env)
    finally:
        env.close()


# ---------------- positive ----------------
def test_pos_enters_batch2_reservation_dev_untouched():
    def body(env):
        before = dev_snapshot(env)
        rc, rows = env.run(start=B[2], through=B[2])
        assert rc == 0, rows[-3:]
        assert env.calls == ['reserve', 'authorize_write', 'commit'], env.calls
        assert env.states()[B[2]] == 'COMMITTED' and B[3] not in env.states()
        assert [p['batch_id'] for p in env.progress()] == [B[2]]
        assert dev_snapshot(env) == before and DEV not in [b for b, _, _ in env.shell_log]
        ev = next(r for r in rows if r.get('event') == 'resume_exception_checked')['evidence'][DEV]
        e = entry(env)
        assert ev['recorded_tree_state_sha256'] == ev['measured_tree_state_sha256'] == e['expected_tree_state_sha256']
        assert ev['ledger_tree_state_sha256'].startswith('NOT_IN_RPC_STATUS')
        assert ev['failure_receipt']['sha256_read'] == e['failure_receipt']['sha256']
        assert ev['ruling_record']['sha256_read'] == e['ruling_record']['sha256'] and ev['acceptance_record_present'] is False
        rx = env.receipt(B[2])
        fut = [i['batch_id'] for i in rx['serial']['future_obligations']['items']]
        assert fut == [B[3], B[4], B[5], B[1]], fut                              # unchanged §3 formula over seq[idx+1:]
        assert rx['serial']['resume_exception'][DEV]['measured_tree_state_sha256'] == e['expected_tree_state_sha256']
        assert rx['driver_version'] == 'cl75-serial-v4.1'
        return {'calls': env.calls, 'future': fut, 'evidence_keys': sorted(ev)}
    return with_env('pos2', body)


def test_pos_full_execution_list_in_order():
    def body(env):
        before = dev_snapshot(env)
        rc, rows = env.run(start=B[2])
        assert rc == 0, rows[-3:]
        assert [p['batch_id'] for p in env.progress()] == ELIST
        assert all(env.states()[b] == 'COMMITTED' for b in ELIST)
        assert env.calls == ['reserve', 'authorize_write', 'commit'] * 5, env.calls
        assert dev_snapshot(env) == before and env.states()[DEV] == 'CLOSED_RESIDUAL'
        assert [b for b, ro, _ in env.shell_log if ro == 'WRITE'] == ELIST
        assert env.receipt(B[1])['section_1_1'] == 'NOT_APPLICABLE'
        return {'progress': [p['batch_id'] for p in env.progress()]}
    return with_env('posfull', body)


# ---------------- unchanged batch machinery under v4.1 ----------------
def test_failure_at_batch2_stops_serial_control():
    out = {}
    for behavior, status in (('order_violation', 'ORDER_VIOLATION'), ('class_II', 'D_BLOCKED'), ('numeric', 'PENDING_REVIEW')):
        def body(env):
            rc, _ = env.run(start=B[2])
            r = env.receipt(B[2])
            assert rc == 1 and r['verification_status'] == status and env.states()[B[2]] == 'CLOSED_RESIDUAL'
            assert B[3] not in env.states() and [p['batch_id'] for p in env.progress()] == [B[2]]
            assert env.states()[DEV] == 'CLOSED_RESIDUAL'
            return r['status_label']
        out[behavior] = with_env('f_' + behavior, body, {(B[2], 'EXPECT'): behavior})
    return out


def test_write_checker_only_failure_accepted():
    def body(env):
        rc, _ = env.run(start=B[2], through=B[3])
        assert rc == 0 and env.states()[B[2]] == 'COMMITTED'
        assert next(s for s in env.receipt(B[2])['steps'] if s['step'] == 'write_accept')['result']['ok']
    return with_env('wacc', body, {(B[2], 'WRITE'): 'write_checker_fail'})


# ---------------- refusals: ledger / binding (prompt §2) ----------------
def test_neg_wrong_token():
    def body(env):
        entry(env)['token'] = 'f' * 32
        reseal(env)
        p, _ = refused_at_start(env)
        assert has(p, 'no reservation for token ' + 'f' * 32), p
        assert has(p, 'failure receipt content differs') and has(p, 'close_held receipt differs'), p
        return p
    return with_env('tok', body)


def test_neg_wrong_output_root():
    out = {}

    def config_side(env):
        entry(env)['output_root'] = str(env.root / 'data/h5/dev-v1-autobot-full-other')
        reseal(env)
        return refused_at_load(env)
    out['config'] = with_env('outc', config_side)
    assert 'differs from its sequence entry' in out['config'], out

    def ledger_side(env):
        env.ledger.db.execute('UPDATE reservations SET output_root=? WHERE token=?', ('/elsewhere', DEV_TOKEN))
        p, _ = refused_at_start(env)
        assert has(p, 'ledger output_root'), p
        return p
    out['ledger'] = with_env('outl', ledger_side)
    return out


def test_neg_wrong_tree_state():
    out = {}

    def bound_value(env):
        entry(env)['expected_tree_state_sha256'] = '0' * 64
        reseal(env)
        p, _ = refused_at_start(env)
        assert has(p, 'measured residual tree_state', 'differs from the bound') and has(p, 'recorded residual tree_state = bound'), p
        return p
    out['bound_value_wrong'] = with_env('tree1', bound_value)

    def residual_changed(env):
        (env.dev_out / 'extra.txt').write_text('x')
        before_note = env.C._tree_state(env.dev_out)['tree_state_sha256']
        p, _ = refused_at_start(env)
        assert has(p, 'measured residual tree_state %s differs' % before_note), p
        assert has(p, 'differs from the close_held record'), p
        return p
    out['residual_changed'] = with_env('tree2', residual_changed)

    def residual_missing(env):
        shutil.rmtree(env.dev_out)
        p, _ = refused_at_start(env)
        assert has(p, 'residual dir missing'), p
        return p
    out['residual_missing'] = with_env('tree3', residual_missing)
    return out


def test_neg_ledger_state_changed():
    out = {}
    for state in ('HELD', 'COMMITTED', 'ACTIVE'):
        def body(env):
            env.ledger.db.execute('UPDATE reservations SET state=? WHERE token=?', (state, DEV_TOKEN))
            p, _ = refused_at_start(env)
            assert has(p, 'ledger state %s, bound CLOSED_RESIDUAL' % state), p
            return p
        out[state] = with_env('st_' + state, body)

    def gone(env):
        env.ledger.db.execute('DELETE FROM reservations WHERE token=?', (DEV_TOKEN,))
        p, _ = refused_at_start(env)
        assert has(p, 'listed, but the ledger has no reservation'), p
        return p
    out['row_missing'] = with_env('st_gone', gone)

    def accepted_later(env):  # dev "became ACCEPTED": an ACCEPTANCE record now exists for its token
        write_json(env.control / 'acceptance' / ('ACCEPTANCE_%s.json' % DEV_TOKEN),
                   {'schema': 'cl75-acceptance-v1', 'result': 'PASS', 'token': DEV_TOKEN, 'batch_id': DEV})
        p, _ = refused_at_start(env)
        assert has(p, 'an ACCEPTANCE record exists for this token'), p
        return p
    out['acceptance_record_appeared'] = with_env('st_acc', accepted_later)
    return out


def test_neg_dev_listed_and_accepted_never_passes_ordinary_branch():
    """Approval note point 1: a listed dev that also looks ACCEPTED is refused, never passed by the ACCEPTED branch."""
    out = {}

    def in_config(env):
        e = entry(env)
        env.cfg['resume']['accepted'].append({'batch_id': DEV, 'token': DEV_TOKEN, 'output_root': e['output_root'],
                                              'acceptance_record': str(env.control / 'acceptance' / ('ACCEPTANCE_%s.json' % DEV_TOKEN))})
        env.write_config()
        return refused_at_load(env)
    out['load_config'] = with_env('acc_cfg', in_config)
    assert 'also listed in resume.accepted' in out['load_config']

    def direct(env):  # start_problems called on such a config directly (as a preflight tool would)
        e = entry(env)
        rec = {'schema': 'cl75-acceptance-v1', 'result': 'PASS', 'token': DEV_TOKEN, 'batch_id': DEV, 'output_root': e['output_root'],
               'rule_version': env.R.RULE_VERSION, 'approved_contract_sha256': env.R.APPROVED_CONTRACT_SHA256,
               'tree_state_sha256': e['expected_tree_state_sha256'], 'task_id': DEV_TASK,
               'close_held': {'committed_residual_bytes': e['committed_residual_bytes']}}
        p_acc = env.control / 'acceptance' / ('ACCEPTANCE_%s.json' % DEV_TOKEN)
        write_json(p_acc, rec)
        cfg = json.loads(json.dumps(env.cfg))
        cfg['resume']['accepted'].append({'batch_id': DEV, 'token': DEV_TOKEN, 'output_root': e['output_root'], 'acceptance_record': str(p_acc)})
        S = env.S
        problems = S.start_problems(cfg, cfg['sequence'], S.ORDER.index(B[2]), env.control, env.ledger.status(), env.D, env.C)
        assert has(problems, 'dev-v1: listed as a resume exception; the ACCEPTED branch does not apply'), problems
        assert has(problems, 'an ACCEPTANCE record exists for this token'), problems
        assert not has(problems, 'ACCEPTANCE record missing')                  # the ordinary branch never ran for dev
        return problems
    out['start_problems_direct'] = with_env('acc_direct', direct)
    return out


def test_neg_exception_not_listed_but_ledger_closed_residual():
    def body(env):
        env.cfg['resume']['stopped_pending_ruling'] = []
        env.write_config()
        p, _ = refused_at_start(env)
        assert p == ['dev-v1: earlier batch neither COMMITTED-checked nor ACCEPTED in the config'], p
        return p
    return with_env('unlisted', body)


def test_neg_listed_but_a_binding_field_missing():
    out = {}
    for field in sys.modules['serial_driver_v41_ref'].EXCEPTION_FIELDS:
        def body(env):
            entry(env).pop(field)
            env.write_config()
            return refused_at_load(env)
        msg = with_env('miss_' + field, body)
        assert 'lacks binding fields' in msg and field in msg, (field, msg)
        out[field] = msg
    return out


# ---------------- refusals: evidence files (approval note point 3) ----------------
def evidence_cases(label, path_of, inconsistent):
    out = {}

    def missing(env):
        os.remove(path_of(env))
        p, _ = refused_at_start(env)
        assert has(p, label + ' unreadable'), p
        return p

    def changed(env):
        with open(path_of(env), 'ab') as h:
            h.write(b' ')
        p, _ = refused_at_start(env)
        assert has(p, label + ' SHA', 'differs from the bound'), p
        return p
    out['missing'] = with_env(label + '_miss', missing)
    out['content_changed'] = with_env(label + '_chg', changed)
    for name, (mutate, text) in inconsistent.items():
        def body(env):
            mutate(env)
            p, _ = refused_at_start(env)
            assert has(p, text), (name, p)
            assert not has(p, 'ledger ') and not has(p, 'unreadable'), (name, p)  # only the evidence itself differs
            return p
        out['inconsistent_' + name] = with_env(label + '_' + name, body)
    return out


def edit_receipt(fn):
    def mutate(env):
        path = entry(env)['failure_receipt']['path']
        rx = json.loads(Path(path).read_text(encoding='utf-8'))
        fn(rx)
        write_json(path, rx)
        reseal(env)
    return mutate


def close_step(rx):
    return next(s for s in rx['steps'] if s['step'] == 'close_held')['result']


def test_neg_failure_receipt():
    return evidence_cases('failure_receipt', lambda env: entry(env)['failure_receipt']['path'], {
        'status_committed': (edit_receipt(lambda rx: rx.update(status='COMMITTED')), 'failure receipt content differs'),
        'other_batch': (edit_receipt(lambda rx: rx.update(batch_id=B[13])), 'failure receipt content differs'),
        'commit_step': (edit_receipt(lambda rx: rx['steps'].insert(1, {'step': 'commit'})), 'records a commit / PASS')})


def test_neg_close_held_receipt():
    # a separate close_held file, so the failure receipt stays intact and only the close_held evidence differs
    def split(env):
        e = entry(env)
        p = Path(e['failure_receipt']['path']).with_name('CLOSE_HELD_EVIDENCE.json')
        shutil.copy(e['failure_receipt']['path'], p)
        e['close_held_receipt']['path'] = str(p)
        reseal(env)

    def edit_close(fn):
        def mutate(env):
            split(env)
            path = entry(env)['close_held_receipt']['path']
            rx = json.loads(Path(path).read_text(encoding='utf-8'))
            fn(rx)
            write_json(path, rx)
            reseal(env)
        return mutate

    def path_of(env):
        split(env)
        return entry(env)['close_held_receipt']['path']
    return evidence_cases('close_held_receipt', path_of, {
        'recorded_tree_differs': (edit_close(lambda rx: close_step(rx)['residual'].update(tree_state_sha256='1' * 64)),
                                  'recorded residual tree_state = bound'),
        'files_modified': (edit_close(lambda rx: close_step(rx).update(files_modified_or_deleted=True)), 'files_modified_or_deleted false'),
        'other_token': (edit_close(lambda rx: close_step(rx).update(token='e' * 32)), 'close_held token'),
        'state_held': (edit_close(lambda rx: close_step(rx).update(state='HELD')), 'close_held state CLOSED_RESIDUAL'),
        'no_close_step': (edit_close(lambda rx: rx.update(steps=[s for s in rx['steps'] if s['step'] != 'close_held'])),
                          'close_held receipt differs')})


def test_neg_ruling_record():
    def rec_edit(fn):
        return lambda env: reseal(env, record_edit=fn)
    return evidence_cases('ruling_record', lambda env: entry(env)['ruling_record']['path'], {
        'effect_acceptance': (rec_edit(lambda r: r.update(effect='ACCEPTANCE')), 'ruling record content differs'),
        'other_token': (rec_edit(lambda r: r.update(token='e' * 32)), 'ruling record content differs'),
        'other_execution_list': (rec_edit(lambda r: r.update(execution_list=ELIST[:-1])), 'ruling record content differs'),
        'failure_receipt_sha': (rec_edit(lambda r: r.update(failure_receipt_sha256='2' * 64)), 'ruling record content differs'),
        'user_source_sha': (rec_edit(lambda r: r['user_sources'][0].update(sha256='3' * 64)), 'user_sources differ'),
        'text_not_found': (rec_edit(lambda r: r['user_sources'][0]['must_contain'].append('不存在的原文')), 'does not contain')})


def test_neg_ruling_source():
    def edited_note(env):  # the approval note copy edited and everything re-sealed: its required text is gone
        p = Path(entry(env)['ruling_sources'][0]['path'])
        p.write_bytes(p.read_bytes().replace('批准 CL v0.83'.encode('utf-8'), '批准 CL v0.99'.encode('utf-8')))
        reseal(env)
    return evidence_cases('ruling_source_0', lambda env: entry(env)['ruling_sources'][0]['path'], {
        'approval_text_removed': (edited_note, 'does not contain')})


# ---------------- refusals: config shape ----------------
def test_neg_execution_list():
    out = {}
    variants = {
        'omits_one': ([B[2], B[3], B[5], B[1]], 'must be the registered order from resume.start'),
        'repeats_one': ([B[2], B[3], B[3], B[4], B[5], B[1]], 'repeats a batch'),
        'contains_dev': ([DEV] + ELIST, 'contains a stopped'),
        'unregistered': (ELIST + ['train-s02-batch-0021'], 'outside the registered order'),
        'reordered': ([B[2], B[4], B[3], B[5], B[1]], 'must be the registered order from resume.start'),
        'stops_early': ([B[2], B[3]], 'must be the registered order from resume.start'),
        'missing_key': (None, 'execution_list must be a non-empty list')}
    for name, (elist, text) in variants.items():
        def body(env):
            if elist is None:
                env.cfg.pop('execution_list')
            else:
                env.cfg['execution_list'] = elist
            env.write_config()
            return refused_at_load(env)
        msg = with_env('el_' + name, body)
        assert text in msg, (name, msg)
        out[name] = msg

    def dev_not_stopped(env):  # dev in the list while not listed as stopped: still refused (never enters dev)
        env.cfg['resume']['stopped_pending_ruling'] = []
        env.cfg['resume']['start'] = DEV
        env.cfg['execution_list'] = [DEV] + ELIST
        env.write_config()
        return refused_at_load(env, start=DEV)
    out['contains_dev_not_stopped'] = with_env('el_dev2', dev_not_stopped)
    assert 'contains a dev batch' in out['contains_dev_not_stopped']
    return out


def test_neg_start_through_out_of_range():
    out = {}

    def cfg_start(value, text):
        def body(env):
            env.cfg['resume']['start'] = value
            env.write_config()
            msg = refused_at_load(env)
            assert text in msg, msg
            return msg
        return body
    out['resume_start_unregistered'] = with_env('s1', cfg_start('train-s02-batch-0099', 'resume start must be a batch of the registered order'))
    out['resume_start_is_dev'] = with_env('s2', cfg_start(DEV, 'must precede resume.start'))
    for name, start, through in (('argv_start_not_first', B[3], None), ('argv_start_dev', DEV, None),
                                 ('argv_through_dev', B[2], DEV), ('argv_through_batch9', B[2], B[9]),
                                 ('argv_through_unregistered', B[2], 'train-s02-batch-0021')):
        def body(env):
            msg = refused_at_load(env, start=start, through=through)
            assert 'start must be the first batch of execution_list' in msg, msg
            return msg
        out[name] = with_env('a_' + name, body)

    def start_later(env):  # resume.start = batch 3, list 3..1: batch 2 then is an uncovered earlier batch
        env.cfg['resume']['start'] = B[3]
        env.cfg['execution_list'] = ELIST[1:]
        reseal(env)
        p, _ = refused_at_start(env, start=B[3])
        assert has(p, B[2] + ': earlier batch neither COMMITTED-checked nor ACCEPTED'), p
        return p
    out['resume_start_batch3'] = with_env('s3', start_later)
    return out


def test_neg_other_prior_batch_failed_state():
    """Another prior batch in a failure state (FAILED_HELD_CLOSED, not the exception) is still refused."""
    out = {}

    def body(env):
        p13 = next(p for p in env.cfg['resume']['prior_committed'] if p['batch_id'] == B[13])
        rx = json.loads(Path(p13['receipt']['path']).read_text())
        rx['status'] = 'FAILED_HELD_CLOSED'
        p13['receipt'] = binding(Path(p13['receipt']['path']), json.dumps(rx).encode())
        env.ledger.db.execute("UPDATE reservations SET state='CLOSED_RESIDUAL' WHERE token=?", (p13['token'],))
        env.write_config()
        p, _ = refused_at_start(env)
        assert has(p, B[13] + ': receipt is not the COMMITTED receipt') and has(p, B[13] + ': ledger state CLOSED_RESIDUAL'), p
        return p
    out['batch13_failed_held_closed'] = with_env('b13', body)

    def listed_as_exception(env):  # trying to use the exception for a train batch
        e = dict(entry(env), batch_id=B[13])
        env.cfg['resume']['stopped_pending_ruling'] = [entry(env), e]
        env.write_config()
        return refused_at_load(env)
    out['train_batch_as_exception'] = with_env('b13x', listed_as_exception)
    assert 'at most 1 entries' in out['train_batch_as_exception']

    def replaced(env):
        e = dict(entry(env), batch_id=B[13])
        env.cfg['resume']['stopped_pending_ruling'] = [e]
        env.write_config()
        return refused_at_load(env)
    out['exception_moved_to_batch13'] = with_env('b13y', replaced)
    assert 'covers only' in out['exception_moved_to_batch13']
    return out


def test_neg_schema_both_ways():
    out = {}

    def v41_refuses_v4(env):
        env.cfg = env.v4_cfg
        env.write_config()
        return refused_at_load(env, start=B[9])
    out['v4.1_refuses_v4_fixture_config'] = with_env('sch1', v41_refuses_v4)
    assert out['v4.1_refuses_v4_fixture_config'] == 'unsupported config schema'
    S41 = __import__('serial_driver_v41_ref')
    for name, path, digest in (('v4.1_refuses_real_v4_bound_config', V4 / 'stage_b/SERIAL_CONFIG_v4_BOUND.json',
                                '0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3'),
                               ('v4.1_refuses_real_c2_draft', T5 / 'cl81_c2_resume/SERIAL_CONFIG_C2_DRAFT.json',
                                '3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02')):
        try:
            S41.load_config(path, digest)
            raise AssertionError(name)
        except SystemExit as exc:
            assert str(exc) == 'unsupported config schema', exc
            out[name] = str(exc)
    S4 = load('serial_driver_v4_ref', V4 / 'serial_driver.py')

    def v4_refuses_v41(env):
        try:
            S4.load_config(env.cfg_path, env.cfg_sha)
        except SystemExit as exc:
            return str(exc)
        raise AssertionError('v4 accepted a v4.1 config')
    out['v4_refuses_v4.1_config'] = with_env('sch2', v4_refuses_v41)
    assert out['v4_refuses_v4.1_config'] == 'unsupported config schema'
    real = D41 / 'config/SERIAL_CONFIG_C2_v4_1_DRAFT.json'
    if real.is_file():
        for mod, label in ((S4, 'v4_refuses_real_v4.1_c2_config'), ):
            try:
                mod.load_config(real, sha_path(real))
                raise AssertionError(label)
            except SystemExit as exc:
                assert str(exc) == 'unsupported config schema'
                out[label] = str(exc)
    return out


def test_neg_sequence_changed():
    out = {}
    for name, mutate, text in (
            ('swap_two', lambda c: c['sequence'].__setitem__(slice(15, 17), [c['sequence'][16], c['sequence'][15]]), 'sequence must be exactly'),
            ('drop_dev', lambda c: c.__setitem__('sequence', [e for e in c['sequence'] if e['batch_id'] != DEV]), 'sequence must be exactly'),
            ('drop_batch1', lambda c: c['sequence'].pop(), 'sequence must be exactly'),
            ('dev_kind_train', lambda c: c['sequence'][14].__setitem__('kind', 'TRAIN'), 'differs from its sequence entry: dev-v1'),
            ('dev_output_root', lambda c: c['sequence'][14].__setitem__('output_root', c['sequence'][14]['output_root'] + '-x'),
             'differs from its sequence entry')):
        def body(env):
            mutate(env.cfg)
            env.write_config()
            return refused_at_load(env)
        msg = with_env('seq_' + name, body)
        assert text in msg, (name, msg)
        out[name] = msg
    return out


def test_neg_common_utils_binding():
    out = {}

    def changed(env):
        (Path(env.cfg['unitraj_root']) / CU).write_bytes(b'# changed\n')
        return refused_at_load(env)
    out['unitraj_root_file_changed'] = with_env('cu1', changed)
    assert out['unitraj_root_file_changed'] == 'code SHA mismatch: ' + CU

    def code_dir_copy_ignored(env):  # a matching copy in code_dir does not satisfy the binding
        src = Path(env.cfg['unitraj_root']) / CU
        (env.code / 'unitraj/datasets').mkdir(parents=True)
        shutil.copy(src, env.code / CU)
        src.write_bytes(b'# changed\n')
        return refused_at_load(env)
    out['code_dir_copy_does_not_count'] = with_env('cu2', code_dir_copy_ignored)
    assert out['code_dir_copy_does_not_count'] == 'code SHA mismatch: ' + CU

    def not_listed(env):
        env.cfg['code_sha256'].pop(CU)
        env.write_config()
        return refused_at_load(env)
    out['not_listed'] = with_env('cu3', not_listed)
    assert 'code_sha256 must list exactly' in out['not_listed']
    return out


def test_accept_residual_cannot_target_dev():
    def body(env):
        e = entry(env)
        env.cfg['acceptance'].append({'batch_id': DEV, 'token': DEV_TOKEN, 'output_root': e['output_root'],
                                      'expected_tree_state_sha256': e['expected_tree_state_sha256'],
                                      'close_receipt': dict(e['close_held_receipt'])})
        env.write_config()
        try:
            env.main(['serial_driver.py', 'accept-residual', str(env.cfg_path), env.cfg_sha, DEV, DEV_TOKEN, e['output_root'],
                      e['expected_tree_state_sha256'], env.by_id[DEV]['scene_manifest']['sha256']])
        except SystemExit as exc:
            assert 'acceptance target' in str(exc) and env.calls == []
            assert not (env.control / 'acceptance' / ('ACCEPTANCE_%s.json' % DEV_TOKEN)).exists()
            return str(exc)
        raise AssertionError('accept-residual ran for dev')
    return with_env('accdev', body)


def test_real_config_and_real_evidence():
    """The real v4.1 C-2 config passes v4.1 load_config; the real evidence (receipt 49df3b1b, ruling record, the two
    user texts) passes every content check of resume_exception_problems, read from their local copies.  Stand-ins,
    labelled: the ledger row = HANDOFF stop.ledger_row (not an RPC read); the residual cannot be measured here, so the
    only problems allowed are the two that need the server path."""
    real = D41 / 'config/SERIAL_CONFIG_C2_v4_1_DRAFT.json'
    S41 = sys.modules['serial_driver_v41_ref']
    sys.path.insert(0, str(V4))  # the unchanged v4_rules, for the contract-binding check in load_config
    try:
        cfg = S41.load_config(real, sha_path(real))
    finally:
        sys.path.remove(str(V4))
        sys.modules.pop('v4_rules', None)
    e = cfg['resume']['stopped_pending_ruling'][0]
    assert cfg['execution_list'] == ELIST and cfg['resume']['start'] == B[2] and e['token'] == DEV_TOKEN
    assert e['expected_tree_state_sha256'] == 'c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46'
    assert e['failure_receipt'] == e['close_held_receipt'] and e['failure_receipt']['sha256'] == BC.RECEIPT[1]
    local = json.loads(json.dumps(e))
    local['failure_receipt']['path'] = local['close_held_receipt']['path'] = str(BC.RECEIPT[0])
    local['ruling_record']['path'] = str(D41 / 'ruling' / BC.RULING_NAME)
    for b in local['ruling_sources']:
        b['path'] = str(D41 / Path(b['path']).name)
    handoff = json.loads(BC.bound(BC.HANDOFF))
    by_token = {DEV_TOKEN: handoff['stop']['ledger_row']}

    class NoMeasure:  # never reached: the server residual dir does not exist here
        @staticmethod
        def _tree_state(root):
            raise AssertionError('measured locally')
    tmp = Path(tempfile.mkdtemp(prefix='cl83_real_'))
    try:
        problems, ev = S41.resume_exception_problems(cfg, local, by_token, tmp, NoMeasure)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    assert len(problems) == 2 and problems[0].startswith('bound output_root is not the resolved path') \
        and problems[1].startswith('residual dir missing'), problems
    assert ev['failure_receipt']['sha256_read'] == BC.RECEIPT[1] and ev['recorded_tree_state_sha256'] == e['expected_tree_state_sha256']
    assert ev['ruling_record']['sha256_read'] == e['ruling_record']['sha256'] and ev['measured_tree_state_sha256'] is None
    assert [ev['ruling_source_%d' % i]['sha256_read'] for i in (0, 1)] == [BC.NOTE[1], BC.PROMPT[1]]
    return {'problems_location_only': problems, 'recorded_tree_state_sha256': ev['recorded_tree_state_sha256'],
            'ledger_row_stand_in': 'HANDOFF stop.ledger_row', 'ruling_id': ev['ruling_id']}


# ---------------- static ----------------
CHANGED ={'load_config', 'check_code', 'start_problems', 'run'}
ADDED = {'is_binding', 'check_resume_config', 'read_bound_evidence', 'bound_json', 'resume_exception_problems'}


def test_static_unchanged_functions_and_no_dev_write():
    src4 = (V4 / 'serial_driver.py').read_text(encoding='utf-8')
    src41 = (D41 / 'serial_driver.py').read_text(encoding='utf-8')
    f4 = {n.name: ast.get_source_segment(src4, n) for n in ast.parse(src4).body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
    f41 = {n.name: ast.get_source_segment(src41, n) for n in ast.parse(src41).body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
    assert set(f41) == set(f4) | ADDED, set(f41) ^ (set(f4) | ADDED)
    differ = sorted(n for n in f4 if f4[n] != f41[n])
    assert set(differ) == CHANGED, differ
    same = sorted(n for n in f4 if f4[n] == f41[n])
    for must in ('run_train_batch', 'run_dev_batch', 'ledger_settle', 'batch_cfg', 'future_obligations', 'make_launcher',
                 'make_proof', 'judge_expected', 'product_acceptance', 'write_accept', 'run_entry', 'accept_residual',
                 'StatusOnly', 'detach', 'launch', 'main', 'commit_tokens', 'shell_section', 'expect_plan', 'devfilter_plan'):
        assert must in same, must
    bad = {'remove', 'unlink', 'rmtree', 'rmdir', 'truncate', 'rename', 'replace', 'kill', 'killpg'}
    hits = sorted({n.attr for n in ast.walk(ast.parse(src41)) if isinstance(n, ast.Attribute) and n.attr in bad})
    assert not hits, hits
    exc_src = '\n'.join(f41[n] for n in ('resume_exception_problems', 'read_bound_evidence', 'bound_json'))
    for forbidden in ('client.', 'ledger.', 'write_new', 'mkdir', "open(", 'write_bytes', 'write_text', 'launcher', 'subprocess'):
        assert forbidden not in exc_src, forbidden                           # read-only toward dev and the ledger
    assert 'RESUME_START' not in src41.replace("# v4: RESUME_START", '')
    return {'changed': differ, 'added': sorted(ADDED), 'unchanged_count': len(same)}


def main():
    sys.modules['serial_driver_v41_ref'] = load('serial_driver_v41_ref', D41 / 'serial_driver.py')
    try:
        for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
            case(fn)
    finally:
        shutil.rmtree(STAGE, ignore_errors=True)
    out = {'cases': RESULTS, 'details': DETAILS, 'driver_sha256': sha_path(D41 / 'serial_driver.py'),
           'status': 'PASS (夹具测试通过)' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, sort_keys=True, default=str, ensure_ascii=False))
    return 0 if out['status'].startswith('PASS') else 1


if __name__ == '__main__':
    raise SystemExit(main())
