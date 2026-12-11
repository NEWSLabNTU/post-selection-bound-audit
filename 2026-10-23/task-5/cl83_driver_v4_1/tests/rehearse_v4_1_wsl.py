"""CL v0.83: WSL dry run of the REAL v4.1 driver against the v4.1 C-2 config on a fixture ledger -- no server.

Fake P tree /var/tmp/cl83_v41/P (Windows files read through /mnt/d), WSL python3.10, removed afterwards:
  * code dir task_CL83_h5_serial_v4_1: the 10 unchanged v4 code files + the v4.1 serial_driver.py, ruling/ with the
    ruling record and the two user texts; c_dir: the real cross_stage_ledger.py 81af7620; unitraj_root: the local
    upstream common_utils.py normalised to LF (f26f3866); interpreter: venv-style layout with the numpy stand-in of
    the stage-B3 rehearsal (rehearse_stage_b3_wsl, reused unchanged);
  * fixture products / receipts for the prior batches (6, 7, 9..20 COMMITTED, 8 ACCEPTED), the dev-v1 residual, its
    failure / close_held receipt = the REAL receipt 49df3b1b with the residual values of the fixture residual put in;
  * a fake ledger socket that answers `status` only and logs every request (rehearse_stage_c_wsl.FAKE, unchanged).
Rehearsal config = the real v4.1 C-2 config with the server prefix replaced and ONLY these fixture values replaced:
every resume.prior_committed[*].receipt.sha256, and in the dev-v1 entry expected_tree_state_sha256,
committed_residual_bytes, failure_receipt.sha256, close_held_receipt.sha256, ruling_record.sha256 (asserted by key
diff).  Cases:
  1. pass: run 2 -> 1 passes load_config, check_code and start_props (no START_REFUSED), enters batch 2; the ledger
     sees `status` only; batch 2 stops before any reserve (the fixture has no commit-token source files);
  2. the real dev evidence (receipt 49df3b1b, tree c9257f7b, residual 22,548,795,392 B) against the fixture residual:
     START_REFUSED, exit 3, the measured and the recorded tree_state reported apart, ledger `status` only;
  3. v4 driver (cl75 567968a6) with the v4.1 config: refused in load_config ('unsupported config schema');
  4. v4.1 driver with the v4 bound config (0fb017ff, prefix replaced): refused in load_config."""
import copy
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
D41 = HERE.parent
T5 = D41.parent
V4 = T5 / 'cl75_driver_v4'
sys.path[:0] = [str(D41 / 'config'), str(V4 / 'stage_b3'), str(V4 / 'stage_c')]
import build_v4_1_config as BC  # noqa: E402
import rehearse_stage_b3_wsl as RB3  # noqa: E402
import rehearse_stage_c_wsl as RCW  # noqa: E402
sys.path.insert(0, str(T5 / 'cl81_c2_resume'))
from build_c2_config import key_diff  # noqa: E402

T = '/var/tmp/cl83_v41'
P = T + '/P'
SERVER_P = RB3.SERVER_P
CFG41 = (D41 / 'config/SERIAL_CONFIG_C2_v4_1_DRAFT.json')
V4CFG = (V4 / 'stage_b/SERIAL_CONFIG_v4_BOUND.json', '0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3')
VENDOR_CU = Path(r'D:\Codex\NewsLab RTX5090\数据集\writer_adapter_2026-10-22\vendor\UniTraj\unitraj\datasets\common_utils.py')
DEV = 'dev-v1'

GEN = r'''
import json, os, sys
spec = json.load(open(sys.argv[1]))
sys.path[:0] = [spec['code_dir'], spec['c_dir']]
import cross_stage_ledger as C
import d_parent as D
out = {'committed': {}, 'rows': []}
def product(root, names):
    os.makedirs(root)
    for n in names:
        with open(os.path.join(root, n), 'wb') as h:
            h.write(('fixture ' + n + ' ' + root).encode() * 7)
for p in spec['prior_committed']:
    product(p['output_root'], ['0.h5', 'provenance.jsonl', 'gate_report.json'])
    tree = C._tree_state(__import__('pathlib').Path(p['output_root']))
    man = D.sha256_manifest(__import__('pathlib').Path(p['output_root']))
    rx = {'status': 'COMMITTED', 'token': p['token'], 'batch_id': p['batch_id'], 'fixture': True, 'steps': [
        {'step': 'two_snapshots', 'first': tree, 'second': tree},
        {'step': 'commit', 'manifest_sha256': man, 'post_commit_tree_equal': True}]}
    os.makedirs(os.path.dirname(p['receipt']), exist_ok=True)
    raw = json.dumps(rx, sort_keys=True).encode()
    open(p['receipt'], 'xb').write(raw)
    out['committed'][p['batch_id']] = __import__('hashlib').sha256(raw).hexdigest()
    out['rows'].append({'token': p['token'], 'state': 'COMMITTED', 'stage': 'autobot_h5', 'reserved_bytes': 10 ** 9,
                        'actual_written_bytes': tree['actual_allocated_bytes'], 'task_id': p['task_id'],
                        'output_root': p['output_root'], 'component': 'c'})
a = spec['accepted']
product(a['output_root'], ['0.h5', 'provenance.jsonl', 'gate_report.json'])
import hashlib, pathlib
ap = pathlib.Path(a['output_root'])
tree = C._tree_state(ap)
rec = {'schema': 'cl75-acceptance-v1', 'result': 'PASS', 'token': a['token'], 'batch_id': a['batch_id'], 'output_root': a['output_root'],
       'rule_version': spec['rule_version'], 'approved_contract_sha256': spec['approved_contract_sha256'], 'task_id': a['task_id'],
       'tree_state_sha256': tree['tree_state_sha256'], 'h5_sha256': hashlib.sha256((ap / '0.h5').read_bytes()).hexdigest(),
       'provenance_sha256': hashlib.sha256((ap / 'provenance.jsonl').read_bytes()).hexdigest(),
       'close_held': {'committed_residual_bytes': tree['actual_allocated_bytes']}, 'fixture': True}
os.makedirs(os.path.dirname(a['acceptance_record']), exist_ok=True)
open(a['acceptance_record'], 'x').write(json.dumps(rec, sort_keys=True))
out['rows'].append({'token': a['token'], 'state': 'CLOSED_RESIDUAL', 'stage': 'autobot_h5', 'reserved_bytes': 29266132992,
                    'actual_written_bytes': tree['actual_allocated_bytes'], 'task_id': a['task_id'], 'output_root': a['output_root'],
                    'component': 'c'})
d = spec['dev']
product(d['output_root'], ['0.h5', 'provenance.jsonl', 'native.log', 'checker.stdout.json', 'gate_report.json', 'file_list.pkl'])
dtree = C._tree_state(pathlib.Path(d['output_root']))
out['dev_tree'] = dtree
rx = json.load(open(d['real_receipt']))
for s in rx['steps']:
    if s['step'] == 'close_held':
        s['result']['residual'] = dtree
        s['result']['committed_residual_bytes'] = dtree['actual_allocated_bytes']
    if s['step'] == 'hold':
        s['result']['actual_written_bytes'] = dtree['actual_allocated_bytes']
rx['ledger_actual_written_bytes'] = dtree['actual_allocated_bytes']
os.makedirs(os.path.dirname(d['receipt']), exist_ok=True)
raw = json.dumps(rx, sort_keys=True, indent=1).encode()
open(d['receipt'], 'xb').write(raw)
out['dev_receipt_sha256'] = hashlib.sha256(raw).hexdigest()
print(json.dumps(out))
'''


def sha(b): return hashlib.sha256(b).hexdigest()


def wsl_ok(cmd, stdin=None):
    cp = RB3.wsl(cmd, stdin=stdin)
    assert cp.returncode == 0, (cmd[:200], cp.stderr.decode()[-1500:])
    return cp


def setup():
    """Fake P with the v4.1 code dir; returns (config dict with the fake prefix, raw real-config bytes with the prefix)."""
    raw = CFG41.read_bytes().replace(SERVER_P.encode(), P.encode())
    cfg = json.loads(raw)
    code, control = cfg['code_dir'], cfg['control_dir']
    env = cfg['python'].rsplit('/bin/', 1)[0]
    cu_lf = VENDOR_CU.read_bytes().replace(b'\r\n', b'\n')
    assert sha(cu_lf) == cfg['code_sha256'][BC.COMMON_UTILS[0]]
    cu_dir = cfg['unitraj_root'] + '/unitraj/datasets'
    cmds = ['rm -rf %s' % T, 'mkdir -p %s/ruling %s %s/data/h5 %s/runtime/cross_stage_scheduler_v1 %s %s' % (code, control, P, P, cfg['c_dir'], cu_dir),
            'mkdir -p %s/bin %s/lib/python3.10/site-packages/numpy' % (env, env), 'ln -s /usr/bin/python3 %s' % cfg['python'],
            'printf "home = /usr/bin\\ninclude-system-site-packages = false\\nversion = 3.10.12\\n" > %s/pyvenv.cfg' % env]
    for name, src in RB3.SOURCES.items():
        src_path = D41 / 'serial_driver.py' if name == 'serial_driver.py' else src / name
        cmds.append('cp %s %s/%s' % (RB3.win2wsl(src_path), code, name))
    cmds.append('cp %s %s/cross_stage_ledger.py' % (RB3.win2wsl(RB3.LEDGER_PY), cfg['c_dir']))
    for n in (BC.NOTE[0].name, BC.PROMPT[0].name):
        cmds.append('cp %s %s/ruling/%s' % (RB3.win2wsl(D41 / n), code, n))
    wsl_ok(' && '.join(cmds))
    wsl_ok('cat > %s/lib/python3.10/site-packages/numpy/__init__.py' % env, stdin=RB3.NUMPY_STANDIN.encode())
    wsl_ok('cat > %s/common_utils.py' % cu_dir, stdin=cu_lf)
    got = {l.split()[1].rsplit('/', 1)[1]: l.split()[0] for l in wsl_ok('sha256sum %s/*.py' % code).stdout.decode().splitlines()}
    want = {n: s for n, s in cfg['code_sha256'].items() if '/' not in n}
    assert got == want, (got, want)
    return cfg, raw


def fixtures(cfg):
    """Products, receipts, ACCEPTANCE record, dev residual and dev receipt in WSL; returns the fixture values."""
    pc = [{'batch_id': p['batch_id'], 'token': p['token'], 'task_id': p['task_id'], 'output_root': p['output_root'],
           'receipt': p['receipt']['path']} for p in cfg['resume']['prior_committed']]
    acc = cfg['resume']['accepted'][0]
    seq = {e['batch_id']: e for e in cfg['sequence']}
    e = next(s for s in cfg['resume']['stopped_pending_ruling'] if s['batch_id'] == DEV)
    spec = {'code_dir': cfg['code_dir'], 'c_dir': cfg['c_dir'], 'prior_committed': pc,
            'accepted': {**acc, 'task_id': seq[acc['batch_id']]['task_id']}, 'rule_version': cfg['rule_version'],
            'approved_contract_sha256': cfg['approved_contract_sha256'],
            'dev': {'output_root': e['output_root'], 'receipt': e['failure_receipt']['path'], 'real_receipt': T + '/real_dev_receipt.json'}}
    wsl_ok('cat > %s/real_dev_receipt.json' % T, stdin=BC.bound(BC.RECEIPT))
    wsl_ok('cat > %s/gen.py' % T, stdin=GEN.encode())
    wsl_ok('cat > %s/spec.json' % T, stdin=json.dumps(spec).encode())
    cp = wsl_ok('python3 -B %s/gen.py %s/spec.json' % (T, T))
    return json.loads(cp.stdout.decode().strip().splitlines()[-1])


def rehearsal_config(cfg, fx):
    """The real config (fake prefix) with only the fixture values replaced; returns (cfg, record bytes, key diff)."""
    r = copy.deepcopy(cfg)
    for p in r['resume']['prior_committed']:
        p['receipt']['sha256'] = fx['committed'][p['batch_id']]
    e = r['resume']['stopped_pending_ruling'][0]
    e['expected_tree_state_sha256'] = fx['dev_tree']['tree_state_sha256']
    e['committed_residual_bytes'] = fx['dev_tree']['actual_allocated_bytes']
    e['failure_receipt']['sha256'] = e['close_held_receipt']['sha256'] = fx['dev_receipt_sha256']
    srcs = [(BC.NOTE[0].name, BC.NOTE[1], BC.MUST_CONTAIN[BC.NOTE[0].name]),
            (BC.PROMPT[0].name, BC.PROMPT[1], BC.MUST_CONTAIN[BC.PROMPT[0].name])]
    rec_raw = json.dumps(BC.make_ruling_record(e, r['execution_list'], srcs), sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    e['ruling_record']['sha256'] = sha(rec_raw)
    return r, rec_raw, key_diff(cfg, r)


def status_for(cfg, fx, dev_actual):
    e = cfg['resume']['stopped_pending_ruling'][0]
    st = RCW.status_fixture(cfg)
    st['reservations'] = [st['reservations'][0]]  # the old HELD 973eb53b row of the stage-C fixture; batch 8 comes from fx
    st['reservations'] += fx['rows'] + [{'token': e['token'], 'state': 'CLOSED_RESIDUAL', 'stage': 'autobot_h5',
                                         'reserved_bytes': 25968029696, 'actual_written_bytes': dev_actual,
                                         'task_id': e['task_id'], 'output_root': e['output_root'], 'component': 'cl63_full_autobot_h5'}]
    return st


def run_driver(cfg, cfg_raw, name, status, driver=None, start='train-s02-batch-0002', through='train-s02-batch-0001'):
    path = '%s/%s' % (cfg['control_dir'], name)
    wsl_ok('cat > %s' % path, stdin=cfg_raw)
    driver = driver or '%s/serial_driver.py' % cfg['code_dir']
    cmd = '%s -B -I %s run %s %s %s %s' % (cfg['python'], driver, path, sha(cfg_raw), start, through)
    wsl_ok('cat > %s/fake_ledger_c.py' % T, stdin=RCW.FAKE.encode())
    wsl_ok('cat > %s/fake_ledger_c.json' % T, stdin=json.dumps({'path': cfg['endpoint']['path'], 'log': T + '/ledger_ops.jsonl',
                                                               'status': status}).encode())
    sh = ('#!/bin/bash\nrm -f %s/ledger_ops.jsonl\npython3 %s/fake_ledger_c.py %s/fake_ledger_c.json &\nL=$!\nsleep 1\n'
          '%s\nrc=$?\nsleep 1\nkill $L\nexit $rc\n' % (T, T, T, cmd))
    wsl_ok('cat > %s/case.sh' % T, stdin=sh.encode())
    cp = RB3.wsl('bash %s/case.sh' % T, timeout=600)
    ops = [json.loads(l) for l in RB3.wsl('cat %s/ledger_ops.jsonl 2>/dev/null' % T).stdout.decode().splitlines() if l.strip()]
    rows = [json.loads(l) for l in cp.stdout.decode().splitlines() if l.startswith('{')]
    return cp.returncode, rows, cp.stderr.decode()[-2000:], ops


def hashes(cfg):
    dev = next(s for s in cfg['resume']['stopped_pending_ruling'] if s['batch_id'] == DEV)['output_root']
    return {'outside_control': RB3.wsl('cd %s && find . -path ./runtime -prune -o -printf "%%y %%p %%s %%T@\\n" | sort | sha256sum' % P).stdout.decode(),
            'dev_residual': RB3.tree_hash(dev),
            'code_dir': RB3.tree_hash(cfg['code_dir'])}


def control_listing(cfg):
    return sorted(RB3.wsl('cd %s && find . -type f | sort' % cfg['control_dir']).stdout.decode().split())


def main():
    out = {}
    cfg, real_raw = setup()
    fx = fixtures(cfg)
    rcfg, rec_raw, diff = rehearsal_config(cfg, fx)
    wsl_ok('cat > %s/ruling/%s' % (cfg['code_dir'], BC.RULING_NAME), stdin=rec_raw)
    allowed = {'resume.prior_committed', 'resume.stopped_pending_ruling'}
    out['rehearsal_config_diff'] = {'changed_keys': sorted({r['key'] for r in diff}), 'only_fixture_values': all(r['key'] in allowed for r in diff),
                                    'stopped_entry_fields_changed': sorted(k for k in rcfg['resume']['stopped_pending_ruling'][0]
                                                                           if rcfg['resume']['stopped_pending_ruling'][0][k] != cfg['resume']['stopped_pending_ruling'][0][k]),
                                    'prior_committed_changed': sorted({p['batch_id'] for p, q in zip(rcfg['resume']['prior_committed'], cfg['resume']['prior_committed']) if p != q})}
    # the dev entry differs only in its five fixture values (receipt bindings differ only in sha256)
    e_r, e_c = rcfg['resume']['stopped_pending_ruling'][0], cfg['resume']['stopped_pending_ruling'][0]
    out['rehearsal_config_diff']['dev_entry_paths_unchanged'] = all(e_r[k]['path'] == e_c[k]['path'] for k in ('failure_receipt', 'close_held_receipt', 'ruling_record'))
    rraw = json.dumps(rcfg, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')

    # 1. pass
    before = hashes(cfg)
    st = status_for(cfg, fx, fx['dev_tree']['actual_allocated_bytes'])
    rc, rows, err, ops = run_driver(rcfg, rraw, 'serial_config_c2_v4_1.json', st)
    after = hashes(cfg)
    ev = next((r for r in rows if r.get('event') == 'resume_exception_checked'), {}).get('evidence', {}).get(DEV, {})
    listing = control_listing(cfg)
    b2 = next((r for r in rows if r.get('event') == 'batch_end'), {})
    c1 = {'driver_start': any(r.get('event') == 'driver_start' and r.get('driver_version') == 'cl75-serial-v4.1' for r in rows),
          'load_config_and_check_code_passed': any(r.get('event') == 'driver_start' for r in rows),
          'start_problems_empty': not any(r.get('event') == 'start_refused' for r in rows) and not any('START_REFUSED' in f for f in listing),
          'entered_batch2_first': [r['batch_id'] for r in rows if r.get('event') == 'batch_start'] == ['train-s02-batch-0002'],
          'batch2_stopped_before_reserve': b2.get('status') == 'STOPPED_BEFORE_RESERVE',
          'ledger_status_only': bool(ops) and all(o == {'op': 'status'} for o in ops),
          'recorded_eq_measured_eq_bound': ev.get('recorded_tree_state_sha256') == ev.get('measured_tree_state_sha256') == fx['dev_tree']['tree_state_sha256'],
          'ledger_tree_not_in_status': str(ev.get('ledger_tree_state_sha256', '')).startswith('NOT_IN_RPC_STATUS'),
          'dev_residual_unchanged': before['dev_residual'] == after['dev_residual'],
          'nothing_written_outside_control_dir': before['outside_control'] == after['outside_control'],
          'code_dir_unchanged': before['code_dir'] == after['code_dir'],
          'no_product_dir_for_2_5_1': RB3.wsl('ls %s/data/h5 | grep -cE "batch-000[1-5]-autobot-full"' % P).stdout.decode().strip() == '0',
          'exit_1_after_batch2_stop': rc == 1}
    out['case1_pass_load_config_and_start_problems'] = {'ok': all(c1.values()), 'checks': c1, 'returncode': rc, 'ledger_ops': ops,
                                                         'batch2_failure': b2.get('failure'), 'evidence_dev': ev,
                                                         'new_control_files': [f for f in listing if 'train-s02-batch-0002' in f or 'START_REFUSED' in f or 'progress' in f],
                                                         'stderr_tail': err if not all(c1.values()) else ''}

    # 2. the real dev evidence against the fixture residual
    wsl_ok('rm -rf %s/train-s02-batch-0002 %s/progress.jsonl' % (cfg['control_dir'], cfg['control_dir']))
    real = json.loads(real_raw)
    for p, q in zip(real['resume']['prior_committed'], rcfg['resume']['prior_committed']):
        p['receipt']['sha256'] = q['receipt']['sha256']  # prior batches as in case 1; the dev entry is the real one
    e = real['resume']['stopped_pending_ruling'][0]
    wsl_ok('chmod u+w %s && cat > %s' % (e['failure_receipt']['path'], e['failure_receipt']['path']), stdin=BC.bound(BC.RECEIPT))
    # the real record carries the server output_root; re-sealed with the fake prefix, every other value real
    srcs = [(BC.NOTE[0].name, BC.NOTE[1], BC.MUST_CONTAIN[BC.NOTE[0].name]),
            (BC.PROMPT[0].name, BC.PROMPT[1], BC.MUST_CONTAIN[BC.PROMPT[0].name])]
    rec2 = json.dumps(BC.make_ruling_record(e, real['execution_list'], srcs), sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    real_rec = json.loads((D41 / 'ruling' / BC.RULING_NAME).read_bytes())
    assert json.loads(rec2) == dict(real_rec, output_root=e['output_root'])
    e['ruling_record']['sha256'] = sha(rec2)
    wsl_ok('cat > %s/ruling/%s' % (cfg['code_dir'], BC.RULING_NAME), stdin=rec2)
    raw2 = json.dumps(real, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    before = hashes(cfg)
    rc2, rows2, err2, ops2 = run_driver(real, raw2, 'serial_config_c2_v4_1_realdev.json', status_for(cfg, fx, e['committed_residual_bytes']))
    after = hashes(cfg)
    listing = control_listing(cfg)
    refused = [f for f in listing if 'START_REFUSED' in f]
    doc = json.loads(RB3.wsl('cat %s/%s' % (cfg['control_dir'], refused[0])).stdout.decode()) if refused else {}
    probs = doc.get('problems', [])
    ev2 = (doc.get('resume_exception') or {}).get(DEV, {})
    c2 = {'exit_3': rc2 == 3, 'start_refused_written': len(refused) == 1,
          'measured_tree_problem': any('measured residual tree_state' in p and e['expected_tree_state_sha256'] in p for p in probs),
          'measured_vs_recorded_problem': any('differs from the close_held record' in p for p in probs),
          'real_receipt_sha_ok': (ev2.get('failure_receipt') or {}).get('sha256_read') == BC.RECEIPT[1],
          'recorded_tree_is_c9257f7b': ev2.get('recorded_tree_state_sha256') == e['expected_tree_state_sha256'],
          'measured_tree_is_fixture': ev2.get('measured_tree_state_sha256') == fx['dev_tree']['tree_state_sha256'],
          'only_dev_problems': all(p.startswith('dev-v1: resume exception:') for p in probs),
          'ledger_status_only': bool(ops2) and all(o == {'op': 'status'} for o in ops2),
          'no_batch_entered': not any(r.get('event') == 'batch_start' for r in rows2),
          'dev_residual_unchanged': before['dev_residual'] == after['dev_residual'],
          'nothing_written_outside_control_dir': before['outside_control'] == after['outside_control']}
    out['case2_real_dev_evidence_vs_fixture_residual'] = {'ok': all(c2.values()), 'checks': c2, 'problems': probs, 'ledger_ops': ops2,
                                                          'stderr_tail': err2 if not all(c2.values()) else ''}

    # 3. v4 driver with the v4.1 config; 4. v4.1 driver with the v4 bound config
    rc3, rows3, err3, ops3 = run_driver(rcfg, rraw, 'serial_config_c2_v4_1_for_v4.json', st, driver=RB3.win2wsl(V4 / 'serial_driver.py'))
    out['case3_v4_driver_refuses_v4_1_config'] = {'ok': rc3 == 1 and 'unsupported config schema' in err3 and ops3 == [],
                                                  'returncode': rc3, 'stderr_tail': err3[-300:], 'ledger_ops': ops3}
    v4raw = BC.bound(V4CFG).replace(SERVER_P.encode(), P.encode())
    rc4, rows4, err4, ops4 = run_driver(cfg, v4raw, 'serial_config_v4_for_v4_1.json', st, start='train-s02-batch-0009')
    out['case4_v4_1_driver_refuses_v4_config'] = {'ok': rc4 == 1 and 'unsupported config schema' in err4 and ops4 == [],
                                                  'returncode': rc4, 'stderr_tail': err4[-300:], 'ledger_ops': ops4}
    RB3.wsl('rm -rf %s' % T)
    out['wsl_tree_removed'] = RB3.wsl('test -e %s && echo present || echo absent' % T).stdout.decode().strip()
    out['driver_v4_1_sha256'] = sha((D41 / 'serial_driver.py').read_bytes())
    out['config_v4_1_sha256'] = sha(CFG41.read_bytes())
    ok = all(v['ok'] for k, v in out.items() if k.startswith('case')) and out['rehearsal_config_diff']['only_fixture_values']
    out['status'] = 'PASS (快照演练 / 夹具测试通过: v4.1 passes load_config + start_problems on the fixture ledger, status only)' if ok else 'FAIL'
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
