"""CL v0.88.1 WSL rehearsal -- no server.  Ubuntu-22.04, python3.10, real /proc, tree /var/tmp/cl881_c2r/P (removed afterwards).
REAL: driver v4.1 and the other 10 code files, cross_stage_ledger 81af7620 (its _tree_state), remote_c2r_v4_1.py, the three user texts.
SIMULATED: products (small fixtures), the ledger daemon (answers `status` from a fixture, refuses anything else, logs every request),
nvidia-smi / loginctl / systemctl stand-ins, numpy stand-in, the ssh parent (sshd-like chain).  The fixture base is the setup of the
v0.83.4 rehearsal (imported read only); record and config are the candidates with only the fixture values replaced (key diff recorded).
A. start_problems of the real driver on the new config -> problems == [], the five items of the v0.88 report filled by valid fixtures and
   listed one by one; then each of the five broken alone -> exactly its problem back;
B. counter-examples, each naming the refuser: frozen driver (resume_exception_problems / start_problems / load_config), local tool
   (the annex-only must_contain: the frozen driver accepts it, the runner's check refuses);
C. deploy: target exists (each of the three) -> exit 3, nothing written; failure after the 1st / 2nd write -> exit 4, what is on disk
   reported with SHAs, nothing removed or completed, the runner's gate refuses a retry; all three -> exit 0, 0444, SHAs, code dir unchanged;
D. preflight after deploy: all criteria except the fixture-inherent ones (bound files absent in the fixture, itemized; the two
   statvfs gates) hold; memory rows present, not in the verdict; no ledger write;
E. launch (waiving only those) on the real driver: detached, new run_tag dir, progress line 16, old dir / residual / prefix byte-equal,
   stops at the gates of this small disk before any reserve; the real poll judge on the real line;
F. the real driver with the new root present: refused at start, exit 3.
Run: python -B rehearse_c2r_wsl.py -> JSON on stdout."""
import base64
import contextlib
import copy
import hashlib
import importlib.util
import io
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
OLD_T = T5 / 'cl83_4_c2_tools/tests'
sys.path[:0] = [str(TOOLS)]
import run_c2r_v4_1 as R  # noqa: E402
import poll_c2r as PL  # noqa: E402

_s = importlib.util.spec_from_file_location('rehearse_v0834_ro', str(OLD_T / 'rehearse_c2_tools_wsl.py'))
RC = importlib.util.module_from_spec(_s)
_s.loader.exec_module(RC)
RB3 = RC.RB3
T = '/var/tmp/cl881_c2r'
P = T + '/P'
RC.T, RC.P, RC.KILL = T, P, '[/]var/tmp/cl881_c2r/'
SERVER_P = RC.SERVER_P
B3 = 'train-s02-batch-0003'
RUN_OLD = 'run-1793324090858532204'
REMOTE = TOOLS / 'remote_c2r_v4_1.py'
RC.WAIVE = RC.WAIVE.replace("'remote_c2_v4_1'", "'remote_c2r_v4_1'").replace('decide_c2_v4_1', 'decide_c2r').replace("c['provenance'].get('item')", "len(c['provenance'].get('items') or ()) == 2")
OUT = {}


def sha(b): return hashlib.sha256(b).hexdigest()


def prefix(obj):
    return json.loads(json.dumps(obj, ensure_ascii=False).replace(SERVER_P, P))


GEN2 = r'''
import hashlib, json, os, pathlib, shutil, sys
spec = json.load(open(sys.argv[1]))
sys.path[:0] = [spec['code_dir'], spec['c_dir']]
import cross_stage_ledger as C
out = {}
old = spec['old_root']
os.makedirs(old)
for n in ('0.h5', 'file_list.pkl', 'full_sample.json', 'identities.json', 'native.log', 'provenance.jsonl', 'writer_identity.json'):
    open(os.path.join(old, n), 'wb').write(('old 0003 fixture ' + n).encode() * 11)
tree = C._tree_state(pathlib.Path(old))
out['tree'] = tree
out['names'] = sorted([e.name, e.stat(follow_symlinks=False).st_size] for e in os.scandir(old))
rx = json.load(open(spec['real_receipt']))
for s in rx['steps']:
    if s['step'] == 'close_held':
        s['result']['residual'] = tree
        s['result']['committed_residual_bytes'] = tree['actual_allocated_bytes']
rdir = os.path.dirname(spec['receipt'])
os.makedirs(rdir)
raw = json.dumps(rx, sort_keys=True, indent=1).encode()
open(spec['receipt'], 'xb').write(raw)
out['receipt_sha256'] = hashlib.sha256(raw).hexdigest()
for n in ('plan_write.json', 'shell_write.stderr'):
    open(os.path.join(rdir, n), 'w').write('fixture\n')
print(json.dumps(out))
'''
LIST = r'''
import base64, json, sys
ns = {'PAYLOAD_B64': base64.b64encode(b'{}').decode(), '__name__': 'x'}
exec(compile(open(sys.argv[1]).read(), 'r.py', 'exec'), ns)
print(json.dumps(ns['listing'](sys.argv[2])))
'''
PUT_FAIL = r'''
ns = {'PAYLOAD_B64': PB64, '__name__': 'remote_c2r_v4_1'}
exec(compile(open(SRCF).read(), 'remote_c2r_v4_1.py', 'exec'), ns)
real, count = ns['put'], [0]
def failing(path, item):
    count[0] += 1
    if count[0] == FAIL_AT:
        raise OSError(28, 'No space left on device (rehearsal injection)')
    return real(path, item)
ns['put'] = failing
import sys
sys.exit(ns['main']())
'''
CHECKS = r'''
import copy, hashlib, json, os, pathlib, shutil, sys
spec = json.load(open(sys.argv[1]))
sys.path[:0] = [spec['code_dir'], spec['c_dir']]
import serial_driver as S, d_parent as D, cross_stage_ledger as C
sha = lambda b: hashlib.sha256(b).hexdigest()
cfg0 = json.load(open(spec['config']))
status0 = json.load(open(spec['status']))
control = pathlib.Path(cfg0['control_dir'])
seq_idx = S.ORDER.index(cfg0['resume']['start'])
TMP = spec['tmp']
os.makedirs(TMP, exist_ok=True)
def sp(cfg, status):
    ev = {}
    probs = S.start_problems(cfg, cfg['sequence'], seq_idx, control, status, D, C, evidence=ev)
    return probs, ev
def variant_record(cfg, edit):
    e = cfg['resume']['stopped_pending_ruling'][0]
    rec = json.load(open(e['ruling_record']['path']))
    edit(rec)
    p = os.path.join(TMP, 'rec_%d.json' % len(os.listdir(TMP)))
    raw = json.dumps(rec, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    open(p, 'wb').write(raw)
    e['ruling_record'] = {'path': p, 'sha256': sha(raw)}
out = {}
probs, ev = sp(copy.deepcopy(cfg0), status0)
dev = ev['dev-v1']
out['A_success'] = {'problems': probs, 'ledger_row_state': (dev.get('ledger_row') or {}).get('state'), 'output_root': dev.get('output_root'),
                    'output_root_resolved': str(pathlib.Path(dev['output_root']).resolve()),
                    'failure_receipt': dev.get('failure_receipt'), 'close_held_receipt': dev.get('close_held_receipt'),
                    'measured_tree_state': dev.get('measured_tree_state_sha256'), 'recorded_tree_state': dev.get('recorded_tree_state_sha256'),
                    'bound_tree_state': dev.get('bound_tree_state_sha256'), 'ruling_id': dev.get('ruling_id'),
                    'sources_read': {k: dev[k]['sha256_read'] for k in dev if k.startswith('ruling_source_')}}
# the five items of the v0.88 report, each broken alone
five = {}
s = copy.deepcopy(status0); e = cfg0['resume']['stopped_pending_ruling'][0]
s['reservations'] = [r for r in s['reservations'] if r['token'] != e['token']]
five['1_ledger_row'] = sp(copy.deepcopy(cfg0), s)[0]
c = copy.deepcopy(cfg0); ee = c['resume']['stopped_pending_ruling'][0]
link = os.path.join(TMP, 'dev_link'); os.symlink(ee['output_root'], link)
ee['output_root'] = link
five['2_path_resolution'] = sp(c, status0)[0]
os.unlink(link)
c = copy.deepcopy(cfg0); c['resume']['stopped_pending_ruling'][0]['failure_receipt']['path'] = os.path.join(TMP, 'absent_failure.json')
five['3_failure_receipt_readable'] = sp(c, status0)[0]
c = copy.deepcopy(cfg0); c['resume']['stopped_pending_ruling'][0]['close_held_receipt']['path'] = os.path.join(TMP, 'absent_close.json')
five['4_close_held_receipt_readable'] = sp(c, status0)[0]
root = e['output_root']; moved = root + '.moved'; os.rename(root, moved)
five['5a_residual_dir_exists'] = sp(copy.deepcopy(cfg0), status0)[0]
os.rename(moved, root)
st0 = os.stat(root)
probe = os.path.join(root, 'extra_probe'); open(probe, 'w').write('x')
five['5b_residual_tree_state'] = sp(copy.deepcopy(cfg0), status0)[0]
os.unlink(probe)
os.utime(root, ns=(st0.st_atime_ns, st0.st_mtime_ns))
out['A_five_broken_alone'] = five
out['A_after_restoring'] = sp(copy.deepcopy(cfg0), status0)[0]
# B: frozen-driver refusals
bad = {}
c = copy.deepcopy(cfg0); e0 = c['resume']['stopped_pending_ruling'][0]
e0['ruling_record'] = spec['old_record_binding']
bad['config_still_old_record'] = sp(c, status0)[0]
c = copy.deepcopy(cfg0); variant_record(c, lambda r: r.update(execution_list=['train-s02-batch-0002'] + r['execution_list']))
bad['record_execution_list_differs'] = sp(c, status0)[0]
c = copy.deepcopy(cfg0); c['resume']['stopped_pending_ruling'][0]['ruling_sources'][2]['sha256'] = '0' * 64
bad['third_source_sha_differs'] = sp(c, status0)[0]
c = copy.deepcopy(cfg0); c['resume']['stopped_pending_ruling'][0]['ruling_sources'].pop()
bad['third_source_missing_in_config'] = sp(c, status0)[0]
c = copy.deepcopy(cfg0); c['resume']['stopped_pending_ruling'][0]['ruling_sources'][2]['path'] += '.absent'
bad['third_source_file_absent'] = sp(c, status0)[0]
c = copy.deepcopy(cfg0); variant_record(c, lambda r: r['user_sources'][2]['must_contain'].append('这句话不在来源文本里'))
bad['must_contain_not_in_text'] = sp(c, status0)[0]
c = copy.deepcopy(cfg0); c['resume']['stopped_pending_ruling'][0]['ruling_sources'].reverse()
bad['config_sources_order'] = sp(c, status0)[0]
c = copy.deepcopy(cfg0); variant_record(c, lambda r: r['user_sources'].reverse())
bad['record_sources_order'] = sp(c, status0)[0]
c = copy.deepcopy(cfg0); variant_record(c, lambda r: r['user_sources'][2].update(name='OTHER.md'))
bad['record_source_name'] = sp(c, status0)[0]
out['B_frozen_driver'] = bad
c = copy.deepcopy(cfg0); variant_record(c, lambda r: r['user_sources'][2]['must_contain'].append(spec['annex_only']))
out['B_annex_only_frozen_driver_accepts'] = sp(c, status0)[0]
# the exact load_config refusals of the driver (execution_list / start)
lc = {}
for name, edit in (('old_execution_list_shape', lambda x: x.update(execution_list=['train-s02-batch-0002'] + x['execution_list'])),
                   ('start_not_first', lambda x: x['resume'].update(start='train-s02-batch-0004'))):
    x = copy.deepcopy(cfg0); edit(x)
    raw = json.dumps(x).encode()
    p = os.path.join(TMP, 'cfg_%s.json' % name); open(p, 'wb').write(raw)
    try:
        S.load_config(p, sha(raw)); lc[name] = 'accepted'
    except SystemExit as exc:
        lc[name] = str(exc)
out['B_load_config'] = lc
shutil.rmtree(TMP)
print(json.dumps(out, default=str))
'''


def wsl_ok(cmd, stdin=None, timeout=900):
    return RC.wsl_ok(cmd, stdin=stdin, timeout=timeout)


def build():
    cfg = prefix(json.loads(R.bound('config')))
    # setup() builds from the v0.83.4 runner's old config: the same tree of directories and helper files
    base = RC.setup()
    assert base['code_dir'] == cfg['code_dir'] and base['control_dir'] == cfg['control_dir']
    code = cfg['code_dir']
    cmds = ['mkdir -p %s/ruling' % code]
    for name, src in RB3.SOURCES.items():
        cmds.append('cp %s %s/%s' % (RB3.win2wsl(R.V41 / 'serial_driver.py' if name == 'serial_driver.py' else src / name), code, name))
    for rel, src in (('ruling/RESUME_EXCEPTION_RULING_dev-v1.json', R.V41 / 'ruling/RESUME_EXCEPTION_RULING_dev-v1.json'),
                     ('ruling/APPROVAL_NOTE_CL_v0_83.md', R.V41 / 'APPROVAL_NOTE_CL_v0_83.md'),
                     ('ruling/PROMPT_CL_v0_83_driver_v4_1_local.md', R.V41 / 'PROMPT_CL_v0_83_driver_v4_1_local.md')):
        cmds.append('cp %s %s/%s' % (RB3.win2wsl(src), code, rel))
    cmds.append('chmod 0444 %s/*.py %s/ruling/*' % (code, code))
    wsl_ok(' && '.join(cmds))
    wsl_ok('cat > %s/remote_c2_v4_1.py' % T, stdin=REMOTE.read_bytes())  # the WAIVE wrapper reads this path
    fx = RC.fixtures(cfg)
    wsl_ok('cat > %s/gen2.py' % T, stdin=GEN2.encode())
    sup = cfg['c2r']['superseded_0003']
    wsl_ok('cat > %s/real_old_receipt.json' % T, stdin=(T5 / 'cl87_c2_0003_readonly_check/evidence/decoded_from_attempt_01/BATCH_RECEIPT.json').read_bytes())
    wsl_ok('cat > %s/spec2.json' % T, stdin=json.dumps({'code_dir': code, 'c_dir': cfg['c_dir'], 'old_root': sup['output_root'], 'receipt': sup['receipt']['path'],
                                                        'real_receipt': T + '/real_old_receipt.json'}).encode())
    fx2 = json.loads(wsl_ok('python3 -B %s/gen2.py %s/spec2.json' % (T, T)).stdout.decode().strip().splitlines()[-1])
    return cfg, fx, fx2


def fixture_config(cfg, fx, fx2):
    """(fixture config, its bytes, fixture record bytes): the candidates with only the fixture values replaced."""
    r = copy.deepcopy(cfg)
    for p in r['resume']['prior_committed']:
        p['receipt']['sha256'] = fx['committed'][p['batch_id']]
    for e in r['sequence']:
        if e['batch_id'] in fx['dispatch']:
            e['commit_tokens']['source']['sha256'] = fx['dispatch'][e['batch_id']]
    e = r['resume']['stopped_pending_ruling'][0]
    e['expected_tree_state_sha256'] = fx['dev_tree']['tree_state_sha256']
    e['committed_residual_bytes'] = fx['dev_tree']['actual_allocated_bytes']
    e['failure_receipt']['sha256'] = e['close_held_receipt']['sha256'] = fx['dev_receipt_sha256']
    sup = r['c2r']['superseded_0003']
    sup['receipt']['sha256'] = fx2['receipt_sha256']
    sup['close_held'].update(committed_residual_bytes=fx2['tree']['actual_allocated_bytes'], residual=fx2['tree'])
    rec = prefix(json.loads(R.bound('record')))
    rec_real = json.loads(json.dumps(rec))
    rec.update(expected_tree_state_sha256=e['expected_tree_state_sha256'], committed_residual_bytes=e['committed_residual_bytes'],
               failure_receipt_sha256=e['failure_receipt']['sha256'], close_held_receipt_sha256=e['close_held_receipt']['sha256'])
    rec['still_billed'] = dict(rec['still_billed'], dev_v1_residual_bytes=e['committed_residual_bytes'])
    # the user sources are the real texts: their paths in the config carry the fixture prefix; names, SHAs and must_contain real
    rec['user_sources'] = json.loads(R.bound('record'))['user_sources']
    rec_raw = json.dumps(rec, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    e['ruling_record']['sha256'] = sha(rec_raw)
    r['c2r']['dev_exception_rebind']['new_record']['sha256'] = sha(rec_raw)
    rec_diff = sorted(k for k in rec if rec[k] != rec_real[k])
    raw = json.dumps(r, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    return r, raw, rec_raw, rec_diff


def fixture_status(r, fx, fx2):
    st = RC.status_for(r, fx)
    sup = r['c2r']['superseded_0003']
    st['reservations'].append({'token': sup['token'], 'state': 'CLOSED_RESIDUAL', 'stage': 'autobot_h5', 'reserved_bytes': 32348696576, 'actual_written_bytes': fx2['tree']['actual_allocated_bytes'],
                               'task_id': sup['task_id'], 'output_root': sup['output_root'], 'component': 'cl63_full_autobot_h5'})
    return st


def seed_control(r):
    """progress.jsonl = the real 15-line baseline bytes; the two driver logs and old v4 entries are fixture names; the old config file."""
    rows = R.jsonl(R.bound('cl87_stdout'))
    prog = next(x for x in rows if x.get('item') == 'progress.jsonl')
    base = (T5 / 'cl75_driver_v4/stage_c/evidence/receipt_reads/progress.jsonl.server').read_bytes() + (prog['line_14'] + '\n').encode() + (prog['line_15'] + '\n').encode()
    assert sha(base) == R.PROGRESS['sha256']
    control = r['control_dir']
    wsl_ok('chmod u+w %s/progress.jsonl; cat > %s/progress.jsonl' % (control, control), stdin=base)
    wsl_ok('printf old > %s/serial_config_c2_v4_1.json && chmod 0444 %s/serial_config_c2_v4_1.json' % (control, control))
    wsl_ok('printf "" > %s/driver-run-train-s02-batch-0002-1.stderr.log; printf x > %s/driver-run-train-s02-batch-0002-1.stdout.log; printf "" > %s/plan_extra_probe; rm %s/plan_extra_probe'
           % (control, control, control, control))
    return base


def listing(path):
    wsl_ok('cat > %s/listing.py' % T, stdin=LIST.encode())
    return json.loads(wsl_ok('python3 -B %s/listing.py %s %s' % (T, REMOTE_WSL, path)).stdout.decode())


REMOTE_WSL = T + '/remote_c2_v4_1.py'


def fixture_payload(mode, r, rraw, rec_raw, fx, fx2, control_expected, top):
    real = prefix(R.build_payload(mode, with_files=mode == 'deploy'))
    p = copy.deepcopy(real)
    note = R.bound('note')
    files = [('APPROVAL_NOTE_CL_v0_88_1.md', note), ('RESUME_EXCEPTION_RULING_dev-v1_c2r.json', rec_raw), ('serial_config_c2r_v4_1.json', rraw)]
    p['new_files'] = [{'name': n, 'sha256': sha(b), 'size': len(b)} for n, b in files]
    if mode == 'deploy':
        p['file_items'] = {n: R.item(b) for n, b in files}
    p['config_sha256'] = sha(rraw)
    p['control_expected'], p['control_top_names'] = control_expected, top
    e = r['resume']['stopped_pending_ruling'][0]
    p['rebind'] = {'ruling_record': e['ruling_record'], 'ruling_sources': e['ruling_sources']}
    p['dev'].update(failure_receipt_sha256=e['failure_receipt']['sha256'], expected_tree_state_sha256=e['expected_tree_state_sha256'], committed_residual_bytes=e['committed_residual_bytes'])
    p['committed_billed'] = {x['batch_id']: [x['token'], next(y for y in fx['rows'] if y['token'] == x['token'])['actual_written_bytes']] for x in r['resume']['prior_committed']}
    p['acceptance_sha256'] = fx['acceptance_sha256']
    p['bound_count'] = len(RC.NS['bindings'](r)) - 2
    p['old_0003'].update(receipt_sha256=fx2['receipt_sha256'], committed_residual_bytes=fx2['tree']['actual_allocated_bytes'], expected_tree_state_sha256=fx2['tree']['tree_state_sha256'],
                         names_and_sizes=fx2['names'])
    p['b0002_receipt_rel'] = 'train-s02-batch-0002/' + Path(r['resume']['prior_committed'][-1]['receipt']['path']).parent.name + '/BATCH_RECEIPT.json'
    p['b0002_receipt_sha256'] = r['resume']['prior_committed'][-1]['receipt']['sha256']
    p['autobot_committed_baseline'] = 439482978304  # the fixture status value (RC.status_for)
    p['control_record_only'] = 'train-s02-batch-0002/' + RUN_OLD + '/'
    changed = sorted(k for k in set(p) | set(real) if p.get(k) != real.get(k))
    return p, changed


def row(rows, kind):
    return next((x for x in rows if x['kind'] == kind), {})


def put_fail_case(cfg, payload, fail_at):
    body = {k: v for k, v in payload.items()}
    pb64 = base64.b64encode(json.dumps(body, sort_keys=True).encode('utf-8')).decode('ascii')
    script = PUT_FAIL.replace('PB64', repr(pb64)).replace('SRCF', repr(REMOTE_WSL)).replace('FAIL_AT', str(fail_at))
    wrapped = T + '/put_fail_remote.py'
    wsl_ok('cat > %s' % wrapped, stdin=script.encode('utf-8'))
    return RC.run_case(cfg, payload, remote=PutFailRemote(script))


class PutFailRemote:
    """remote= of RC.run_case prepends PAYLOAD_B64 and reads this text."""

    def __init__(self, text):
        self.text = text

    def read_text(self, encoding='utf-8'):
        return self.text


def remove_targets(control):
    wsl_ok('rm -f %s/APPROVAL_NOTE_CL_v0_88_1.md %s/RESUME_EXCEPTION_RULING_dev-v1_c2r.json %s/serial_config_c2r_v4_1.json' % (control, control, control))


def main():
    cfg, fx, fx2 = build()
    r, rraw, rec_raw, rec_diff = fixture_config(cfg, fx, fx2)
    status = fixture_status(r, fx, fx2)
    RC.write_daemon_config(r, status)
    base_prog = seed_control(r)
    control = r['control_dir']
    note = R.bound('note')
    OUT['fixture_record_keys_changed'] = rec_diff
    # the two evidence files are written for A and B only (not deployed yet), then removed for C
    wsl_ok('cat > %s/APPROVAL_NOTE_CL_v0_88_1.md' % control, stdin=note)
    wsl_ok('cat > %s/RESUME_EXCEPTION_RULING_dev-v1_c2r.json' % control, stdin=rec_raw)
    wsl_ok('cat > %s/status.json' % T, stdin=json.dumps(status).encode())
    wsl_ok('cat > %s/cfg.json' % T, stdin=rraw)
    wsl_ok('cat > %s/checks.py' % T, stdin=CHECKS.encode())
    annex = '用户原文段已含提示 §3.1 要求的四类内容'
    assert annex in note.decode('utf-8') and annex not in R.user_section(note.decode('utf-8'))[0]
    wsl_ok('cat > %s/spec3.json' % T, stdin=json.dumps({'code_dir': r['code_dir'], 'c_dir': r['c_dir'], 'config': T + '/cfg.json', 'status': T + '/status.json', 'tmp': T + '/checks_tmp',
                                                        'old_record_binding': {'path': r['code_dir'] + '/ruling/RESUME_EXCEPTION_RULING_dev-v1.json', 'sha256': R.B['old_record'][1]},
                                                        'annex_only': annex}, ensure_ascii=False).encode('utf-8'))
    cp = wsl_ok('%s -B -I %s/checks.py %s/spec3.json' % (r['python'], T, T))
    chk = json.loads(cp.stdout.decode().strip().splitlines()[-1])
    A = chk['A_success']
    five = chk['A_five_broken_alone']
    a_ok = {'problems_empty': A['problems'] == [], 'ledger_row_found': A['ledger_row_state'] == 'CLOSED_RESIDUAL', 'linux_path_resolves': A['output_root'] == A['output_root_resolved'],
            'failure_receipt_read': (A['failure_receipt'] or {}).get('sha256_read') == (A['failure_receipt'] or {}).get('sha256_bound') is not None,
            'close_held_receipt_read': (A['close_held_receipt'] or {}).get('sha256_read') == (A['close_held_receipt'] or {}).get('sha256_bound') is not None,
            'residual_tree_state_equal': A['measured_tree_state'] == A['recorded_tree_state'] == A['bound_tree_state'] is not None,
            'three_sources_read': len(A['sources_read']) == 3 and A['sources_read']['ruling_source_2'] == sha(note),
            'five_each_broken_alone_refused': all(five.values()), 'restored_empty': chk['A_after_restoring'] == []}
    assert all(a_ok.values()), (a_ok, A['problems'])
    OUT['A_start_problems_real_driver'] = {'checks': a_ok, 'success': A, 'each_broken_alone': five, 'runner': 'real driver start_problems in WSL, fixture status passed as argument'}
    bad = chk['B_frozen_driver']
    assert all(bad.values()), {k: v for k, v in bad.items() if not v}
    assert chk['B_annex_only_frozen_driver_accepts'] == []
    OUT['B_counter_examples'] = {'refused_by_frozen_driver': bad, 'load_config': chk['B_load_config'],
                                 'annex_only_must_contain': {'frozen_driver_problems': chk['B_annex_only_frozen_driver_accepts'], 'refused_by': 'local tool (run_c2r registration_problems), see test_c2r_tools; the driver matches the whole file'}}
    assert all(v != 'accepted' for v in chk['B_load_config'].values())
    remove_targets(control)
    # state before deploy
    wsl_ok('mkdir -p %s/train-s02-batch-0002/%s' % (control, RUN_OLD) + ' && printf x > %s/train-s02-batch-0002/%s/plan_write.json' % (control, RUN_OLD))
    found = listing(control)
    exp = {k: {x: v[x] for x in ('kind', 'size', 'mode', 'mtime_ns', 'sha256') if x in v} for k, v in found.items() if not k.startswith('train-s02-batch-0002/%s/plan' % RUN_OLD)}
    top = sorted({k.split('/')[0] for k in found})
    pay = lambda mode: fixture_payload(mode, r, rraw, rec_raw, fx, fx2, exp, top)  # noqa: E731
    pd, changed = pay('deploy')
    OUT['fixture_payload_changed_keys_deploy'] = changed
    code_before = RC.tree(r['code_dir'])
    old_before = {'residual': RC.tree(r['c2r']['superseded_0003']['output_root']), 'old_run_dir': RC.tree(control + '/' + B3)}

    # C. deploy
    C = {}
    for name in pd['write_order']:
        wsl_ok('printf pre > %s/%s' % (control, name))
        rc, rows, err, ops = RC.run_case(r, pd, remote=REMOTE)
        v = row(rows, 'pre_deploy_verdict')
        others = [n for n in pd['write_order'] if n != name]
        assert rc == 3 and v.get('all_pass') is False and 'three_targets_absent_before_deploy' in v.get('stop_reasons', []), (rc, v.get('stop_reasons'), err)
        assert not any(row(rows, k) for k in ('config_written', 'deploy_failed', 'deploy_verified')), name
        there = RB3.wsl('cd %s && ls %s 2>/dev/null' % (control, ' '.join(others))).stdout.decode().split()
        assert there == [], there
        C['target_exists_' + name] = {'exit': rc, 'stop': v['stop_reasons'], 'nothing_written': True, 'ledger_ops': ops, 'refused_by': 'local tool (remote pre-deploy)'}
        remove_targets(control)
    for fail_at, want in ((2, ['APPROVAL_NOTE_CL_v0_88_1.md']), (3, ['APPROVAL_NOTE_CL_v0_88_1.md', 'RESUME_EXCEPTION_RULING_dev-v1_c2r.json'])):
        rc, rows, err, ops = put_fail_case(r, pd, fail_at)
        f, done = row(rows, 'deploy_failed'), row(rows, 'done')
        assert rc == 4 and f and done.get('deployed') is False, (rc, err[-800:])
        assert [w['path'].rsplit('/', 1)[1] for w in f['written']] == want
        disk = f['on_disk']
        assert all(disk[n].get('sha256') == next(x['sha256'] for x in pd['new_files'] if x['name'] == n) for n in want)
        rest = [n for n in pd['write_order'] if n not in want]
        assert all(disk[n].get('exists') is False for n in rest)
        now = RB3.wsl('cd %s && ls %s 2>/dev/null' % (control, ' '.join(pd['write_order']))).stdout.decode().split()
        assert sorted(now) == sorted(want), now
        # the runner's gate on this very attempt: refused, whatever the line
        C['partial_after_%d_writes' % (fail_at - 1)] = {'exit': rc, 'written_reported': want, 'sha_reported': {n: disk[n]['sha256'] for n in want}, 'not_deleted_not_completed': True,
                                                        'error': f['error'], 'code_dir_unchanged': RC.tree(r['code_dir']) == code_before}
        raw = RB3.wsl('cat %s/out.jsonl' % T).stdout
        with_tmp = TOOLS / 'evidence' / 'wsl_tmp_attempt'
        with_tmp.mkdir(parents=True, exist_ok=True)
        (with_tmp / 'stdout.jsonl').write_bytes(raw)
        (with_tmp / 'attempt.json').write_text(json.dumps({'exit_code': rc, 'note': None}), encoding='utf-8')
        (with_tmp / 'stdin.sha256').write_text('x\n', encoding='utf-8')
        (with_tmp / 'PAYLOAD.json').write_text('{}', encoding='utf-8')
        C['partial_after_%d_writes' % (fail_at - 1)]['runner_retry_gate_problems'] = R.deploy_attempt_problems(with_tmp, 'x')
        assert C['partial_after_%d_writes' % (fail_at - 1)]['runner_retry_gate_problems']
        for f2 in with_tmp.iterdir():
            f2.unlink()
        with_tmp.rmdir()
        remove_targets(control)
    rc, rows, err, ops = RC.run_case(r, pd, remote=REMOTE)
    v, ver, done = row(rows, 'pre_deploy_verdict'), row(rows, 'deploy_verified'), row(rows, 'done')
    assert rc == 0 and v.get('all_pass') is True and ver.get('ok') is True and done.get('deployed') is True, (rc, v.get('stop_reasons'), err[-500:])
    assert [x['path'].rsplit('/', 1)[1] for x in rows if x['kind'] == 'config_written'] == pd['write_order']
    assert not any(x['kind'] in ('start_problems', 'preflight_verdict', 'launch_command') for x in rows) and ops == []
    modes = RB3.wsl('cd %s && stat -c "%%a %%n" %s' % (control, ' '.join(pd['write_order']))).stdout.decode().split('\n')
    assert all(m.startswith('444 ') for m in modes if m)
    assert RC.tree(r['code_dir']) == code_before
    C['all_three'] = {'exit': rc, 'order': pd['write_order'], 'modes': [m for m in modes if m], 'sha': {n: ver['on_disk'][n]['sha256'] for n in pd['write_order']},
                      'code_dir_writes': 0, 'ledger_ops': ops, 'kinds': [x['kind'] for x in rows]}
    rc2, rows2, _, _ = RC.run_case(r, pd, remote=REMOTE)
    assert rc2 == 3 and not row(rows2, 'config_written')
    C['second_deploy_after_success'] = {'exit': rc2, 'stop': row(rows2, 'pre_deploy_verdict')['stop_reasons'], 'refused_by': 'local tool (remote pre-deploy)'}
    OUT['C_deploy'] = C

    # D. preflight, real criteria
    pf, _ = pay('preflight')
    rc, rows, err, ops = RC.run_case(r, pf, remote=REMOTE)
    v = row(rows, 'preflight_verdict')
    inherent = RC.FIXTURE_INHERENT
    items = RC.itemize(rows)
    assert rc == 3 and set(v['stop_reasons']) == inherent, (rc, v.get('stop_reasons'), {k: v['checks'][k] for k in v.get('stop_reasons', []) if k not in inherent}, err[-500:])
    assert items['classes'] == ['absent_in_fixture'] and items['non_absolute'] == []
    mem = [x for x in rows if x['kind'] == 'memory_snapshot']
    assert len(mem) == 2 and all('server_time' in m for m in mem) and 'memory' not in json.dumps(sorted(v['checks']))
    clock = row(rows, 'server_clock')
    assert ops and all(o == {'op': 'status'} for o in ops) and 'timezone' in clock
    assert row(rows, 'done').get('launched') is False and not row(rows, 'launch_command')
    gates = v['four_gate_dry_run']
    assert gates['next_batch'] == B3 and gates['future_items_ids'] == ['train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001']
    OUT['D_preflight'] = {'exit': rc, 'stop_reasons_only_fixture_inherent': sorted(v['stop_reasons']), 'criteria_total': len(v['checks']), 'held': len(v['checks']) - len(v['stop_reasons']),
                          'bad_classes': items['classes'], 'bad_count': items['bad_count'], 'bound_count': items['count'], 'memory_rows': mem, 'server_clock': {k: clock.get(k) for k in ('date', 'timezone')},
                          'ledger_ops_status_only': True, 'future_items': gates['future_items_ids'], 'record_only_listed': sorted(v['checks']['control_record_only_entries_listed']['entries'])}
    allowed = sorted(i['path'] for i in items['items'])

    # E. launch with only the fixture-inherent waiver; the real driver runs
    pl, _ = pay('launch')
    prog_before = RB3.wsl('sha256sum %s/progress.jsonl' % control).stdout.decode().split()[0]
    assert prog_before == R.PROGRESS['sha256']
    rc, rows, err, ops = RC.run_case(r, pl, waive=True, wait_driver=True, allowed_bad=allowed)
    started, done, v = row(rows, 'driver_started'), row(rows, 'done'), row(rows, 'preflight_verdict')
    assert rc == 0 and started and done.get('launched') is True, (rc, v.get('stop_reasons'), err[-800:])
    assert ' run ' in (started.get('cmdline') or ' run ') and B3 in json.dumps(started.get('launch_info'))
    raw = RB3.wsl('cat %s/progress.jsonl' % control).stdout
    assert raw.startswith(base_prog) and raw.count(b'\n') == 16, raw.count(b'\n')
    line16 = json.loads(raw.decode('utf-8').splitlines()[15])
    assert line16['batch_id'] == B3 and line16['run_tag'] != RUN_OLD and line16['status'] == 'STOPPED_BEFORE_RESERVE'
    assert RC.tree(r['c2r']['superseded_0003']['output_root']) == old_before['residual']
    dirs = RB3.wsl('ls %s/%s' % (control, B3)).stdout.decode().split()
    assert sorted(dirs) == sorted([RUN_OLD, line16['run_tag']])
    old_dir = RB3.wsl('cd %s/%s/%s && find . -type f -printf "%%p %%s %%T@\\n" | sort | sha256sum' % (control, B3, RUN_OLD)).stdout.decode().strip()
    assert RB3.wsl('test -e %s && echo y || echo n' % r['sequence'][16]['output_root']).stdout.decode().strip() == 'n'
    assert not [o for o in ops if o != {'op': 'status'}], ops
    # the real poll script, run as it would be (python -B -I -S -), only the project prefix and the launch identity filled in
    pscript = PL.POLL.replace(SERVER_P, P).replace('DRIVER_PID', str(started['pid'])).replace('START_TICKS', str((started.get('stat') or {}).get('start_ticks') or 0))
    wsl_ok('cat > %s/poll_script.py' % T, stdin=pscript.encode('utf-8'))
    wsl_ok('cat > %s/poll.sh' % T, stdin=('#!/bin/bash\nexport PATH=%s/bin:$PATH\n%s -B -I -S - < %s/poll_script.py\n' % (T, r['python'], T)).encode())
    pcp = RB3.wsl('bash %s/poll.sh' % T, timeout=120)
    assert pcp.returncode == 0, pcp.stderr.decode()[-800:]
    res = json.loads(pcp.stdout)
    assert (res['prefix']['sha256'], res['prefix']['bytes']) == (R.PROGRESS['sha256'], R.PROGRESS['size'])
    stop, report = PL.decide({'poll': 1, 'result': res}, 15)
    assert stop and report['stop'] == 'a line is not COMMITTED' and report['problems'] == [] and report['run_tag'] == line16['run_tag'], report
    assert res['memory'].get('host_memory_pressure') is not None and 'oomctl' in res['memory']
    j = {'not_committed': report['not_committed'], 'problems': report['problems'], 'memory_background': res['memory']}
    log_rows = [json.loads(l) for name in RB3.wsl('ls %s | grep driver-run-train-s02-batch-0003 | grep stdout' % control).stdout.decode().split()
                for l in RB3.wsl('cat %s/%s' % (control, name)).stdout.decode().splitlines() if l.startswith('{')]
    ev = next(x for x in log_rows if x.get('event') == 'resume_exception_checked')['evidence']['dev-v1']
    assert ev['ruling_source_2']['sha256_read'] == sha(note) and ev['ruling_id'] == 'CL88-1-C2R-RESUME-EXCEPTION-dev-v1'
    OUT['E_launch_real_driver_fixture'] = {'exit': rc, 'waived_only': sorted(RC.FIXTURE_INHERENT), 'line_16': {k: line16.get(k) for k in ('batch_id', 'run_tag', 'status', 'failure', 'future_autobot_h5_bytes')},
                                           'prefix_kept': True, 'old_residual_unchanged': True, 'old_run_dir_listing_hash': old_dir, 'run_dirs': dirs, 'new_root_created': False,
                                           'ledger_ops_status_only': True, 'poll_judge': {'not_committed': j['not_committed'], 'problems': j['problems']}, 'driver_read': ev['ruling_id']}

    # F. the new root exists: real driver, real run, refused at start
    root = r['sequence'][16]['output_root']
    wsl_ok('mkdir %s' % root)
    wsl_ok('cat > %s/f.sh' % T, stdin=('#!/bin/bash\nexport PATH=%s/bin:$PATH\n/usr/bin/python3 -B %s/production_entry.py --config %s/configs/task_C_cross_stage_ledger_v1_0/production.json serve &\nL=$!\nsleep 1.5\n'
                                       '%s -B -I %s/serial_driver.py run %s/serial_config_c2r_v4_1.json %s train-s02-batch-0003 train-s02-batch-0001\nrc=$?\nkill $L\nexit $rc\n'
                                       % (T, r['c_dir'], P, r['python'], r['code_dir'], control, sha(rraw))).encode())
    cp = RB3.wsl('bash %s/f.sh' % T, timeout=600)
    refused = RB3.wsl('ls %s | grep START_REFUSED' % control).stdout.decode().split()
    doc = json.loads(RB3.wsl('cat %s/%s' % (control, refused[0])).stdout.decode()) if refused else {}
    assert cp.returncode == 3 and any('train-s02-batch-0003: product dir already exists' in p for p in doc.get('problems', [])), (cp.returncode, doc.get('problems'))
    OUT['F_new_root_exists_real_driver'] = {'exit': cp.returncode, 'problems': doc['problems'], 'refused_by': 'frozen driver start_problems'}
    RB3.wsl('pkill -u $(id -u) -f "%s" ; rm -rf %s' % (RC.KILL, T))
    OUT['wsl_tree_removed'] = RB3.wsl('test -e %s && echo present || echo absent' % T).stdout.decode().strip()
    OUT['label'] = '真实驱动 + 真实远端脚本 + 模拟账本守护 / 外壳与小夹具；不是真实 H5 全流程验证'
    OUT['status'] = 'PASS'
    OUT['tool_sha256'] = {n: sha((TOOLS / n).read_bytes()) for n in ('remote_c2r_v4_1.py', 'run_c2r_v4_1.py', 'poll_c2r.py')}
    print(json.dumps(OUT, indent=1, ensure_ascii=False, default=str))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception:
        import traceback
        print(json.dumps({'status': 'FAIL', 'done_so_far': OUT, 'traceback': traceback.format_exc()[-3000:]}, indent=1, ensure_ascii=False, default=str))
        sys.exit(1)
