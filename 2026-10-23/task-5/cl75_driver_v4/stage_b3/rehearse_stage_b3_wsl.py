"""Local rehearsal of remote_stage_b3.py in WSL Ubuntu 22.04 (python3.10; no server, no network).  Fake P tree under
/var/tmp/cl75_b3/P (Windows files read through /mnt/d).

Real-driver tree: the 11 real code files and the 4 real inputs of the stage B manifest (so their SHAs are the
manifest's), mode 0444; the real cross_stage_ledger.py (81af7620...); the real v0.72 batch-8 close receipt
(85ae617f...); the bound config with the server prefix /mnt/disk1/thsxw/unitraj_av2_v1 replaced by the fake P (so its
SHA is the rehearsal's own); a small fake product dir; a fake ledger socket that answers `status` only and logs every
request.  The REAL serial_driver.py accept-residual runs there and must refuse (the fake product cannot have the
residual's tree_state; optionally the ledger row is HELD).
Stub tree: serial_driver.py replaced by a stub (payload SHAs = the stub tree's) for the PASS collection (incl. one
heartbeat and the local register, appended to a temporary register) and for an out-of-scope write.
Paths (prompt B-3: at least four): preflight pass -> acceptance entered; code dir one extra / missing / changed file
(also __pycache__, mode, a stray file) -> exit 3; control dir already has acceptance/ (also an extra file, a changed
config) -> exit 3; a failing acceptance layer -> no ACCEPTANCE, product dir unchanged."""
import base64
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
V4 = HERE.parent
T5 = V4.parent
sys.path[:0] = [str(HERE), str(V4)]
import run_stage_b3 as RB  # noqa: E402
import v4_rules as R4  # noqa: E402

WSL = ['wsl.exe', '-d', 'Ubuntu-22.04', '--']
T = '/var/tmp/cl75_b3'
P = T + '/P'
SERVER_P = '/mnt/disk1/thsxw/unitraj_av2_v1'
S0 = T5 / 'cl61_h5_contract/stage0/code'
R2 = T5 / 'cl61_h5_contract/stage1r2/code'
SOURCES = {'d_parent.py': S0, 'run_full_autobot_h5.py': S0, 'base_dataset_provenance.py': S0, 'shared_budget.py': S0,
           'ledger_client.py': S0, 'supervisor.py': R2, 'verify_full_h5.py': V4, 'serial_driver.py': V4,
           'dev_filter_confirm.py': V4, 'expected_set.py': V4, 'v4_rules.py': V4}
INPUTS = {'dev_scene_manifest.json': T5 / 'cl63_serial_driver/dev_inputs/dev_scene_manifest.json',
          'dev_targets_ego.csv.gz': T5 / 'cl63_serial_driver/dev_inputs/dev_targets_ego.csv.gz',
          'batch1_scene_manifest.json': T5 / 'cl63_serial_driver/batches_1_5/batch1_scene_manifest.json',
          'a_ego_exclusions.json': V4 / 'inputs/a_ego_exclusions.json'}
LEDGER_PY = Path(r'D:\Codex\2026-10-23\task-4\task_C_v1_10_1\code\cross_stage_ledger.py')
CLOSE_RX = T5 / 'cl63_serial_driver/launch_v0_72/evidence/final/files/runtime/task_CL72_h5_serial/train-s02-batch-0008/run-1793119436212479036/BATCH_RECEIPT.json'
MANIFEST = json.loads(RB.MANIFEST.read_bytes())

FAKE_LEDGER = r'''
import json, os, socket, sys
# parameters from a file: a product path on this process's command line would itself trip layer (b)'s check
c = json.load(open(sys.argv[1]))
path, state, task_id, out_root, token, actual, log = (c[k] for k in ('path', 'state', 'task_id', 'out_root', 'token', 'actual', 'log'))
if os.path.exists(path):
    os.unlink(path)
s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
s.bind(path)
s.listen(8)
while True:
    c, _ = s.accept()
    with c, c.makefile('rb') as r:
        req = json.loads(r.readline().decode())
        with open(log, 'a') as h:
            h.write(json.dumps(req, sort_keys=True) + '\n')
        row = {'token': token, 'state': state, 'task_id': task_id, 'output_root': out_root,
               'actual_written_bytes': int(actual), 'reserved_bytes': int(actual)}
        resp = ({'ok': True, 'result': {'reservations': [row]}} if req.get('op') == 'status'
                else {'ok': False, 'error': {'code': 'REHEARSAL_STATUS_ONLY', 'message': 'only status answered'}})
        c.sendall((json.dumps(resp) + '\n').encode())
'''

NUMPY_STANDIN = '''"""Rehearsal stand-in for numpy (WSL has none; nothing downloaded): the import succeeds, any use raises."""


def __getattr__(name):
    raise RuntimeError('numpy stand-in: numpy.%s used in the rehearsal' % name)
'''

STUB = r'''
import json, os, sys, time
argv = sys.argv
assert argv[1] == 'accept-residual'
ctl = os.path.dirname(argv[2]); token = argv[5]
time.sleep(SLEEP)
acc = os.path.join(ctl, 'acceptance', token, 'run-%d' % time.time_ns()); os.makedirs(acc)
open(os.path.join(acc, 'ACCEPT_RESIDUAL_REPORT.json'), 'x').write(json.dumps({'result': 'PASS', 'rehearsal': True}))
open(os.path.join(ctl, 'acceptance', 'ACCEPTANCE_%s.json' % token), 'x').write(json.dumps(RECORD, sort_keys=True))
STRAY
print(json.dumps({'event': 'acceptance_written', 'rehearsal': True}), flush=True)
'''


def sha(b): return hashlib.sha256(b).hexdigest()


def win2wsl(p):
    p = str(Path(p).resolve())
    return '/mnt/' + p[0].lower() + p[2:].replace('\\', '/')


def wsl(cmd, stdin=None, timeout=900):
    return subprocess.run(WSL + ['bash', '-c', cmd], input=stdin, capture_output=True, timeout=timeout)


def rehearsal_config():
    raw = (V4 / 'stage_b/SERIAL_CONFIG_v4_BOUND.json').read_bytes()
    assert sha(raw) == RB.CONFIG_SHA
    return raw.replace(SERVER_P.encode(), P.encode())


def setup(stub=None):
    """Fresh tree; returns the payload for it."""
    cfg_raw = rehearsal_config()
    cfg = json.loads(cfg_raw)
    code, control = cfg['code_dir'], cfg['control_dir']
    # the config's interpreter (unitraj_cu128/bin/python) as a venv-style layout around /usr/bin/python3: WSL has no
    # numpy (and nothing is downloaded); its site-packages holds a numpy stand-in that imports and raises on any use --
    # v4_rules imports numpy at module level and uses it only inside functions that layer (c) would call
    env = cfg['python'].rsplit('/bin/', 1)[0]
    cmds = ['rm -rf %s' % T, 'mkdir -p %s/inputs %s %s/data/h5 %s/runtime/cross_stage_scheduler_v1' % (code, control, P, P),
            'mkdir -p %s/bin %s/lib/python3.10/site-packages/numpy %s' % (env, env, cfg['c_dir']),
            'ln -s /usr/bin/python3 %s' % cfg['python'],
            'printf "home = /usr/bin\\ninclude-system-site-packages = false\\nversion = 3.10.12\\n" > %s/pyvenv.cfg' % env]
    for name, src in SOURCES.items():
        if not (stub and name == 'serial_driver.py'):
            cmds.append('cp %s %s/%s' % (win2wsl(src / name), code, name))
    for name, src in INPUTS.items():
        cmds.append('cp %s %s/inputs/%s' % (win2wsl(src), code, name))
    cmds.append('cp %s %s/cross_stage_ledger.py' % (win2wsl(LEDGER_PY), cfg['c_dir']))
    close = cfg['acceptance'][0]['close_receipt']['path']
    cmds += ['mkdir -p "$(dirname %s)"' % close, 'cp %s %s' % (win2wsl(CLOSE_RX), close)]
    out = cfg['acceptance'][0]['output_root']
    cmds += ['mkdir -p %s' % out] + ['printf "%s" > %s/%s' % (n, out, n) for n in ('0.h5', 'provenance.jsonl', 'gate_report.json')]
    assert wsl(' && '.join(cmds)).returncode == 0
    assert wsl('cat > %s/lib/python3.10/site-packages/numpy/__init__.py' % env, stdin=NUMPY_STANDIN.encode()).returncode == 0
    if stub is not None:
        assert wsl('cat > %s/serial_driver.py' % code, stdin=stub.encode()).returncode == 0
    assert wsl('cat > %s/serial_config_v4.json' % control, stdin=cfg_raw).returncode == 0
    assert wsl('chmod 0444 %s/*.py %s/inputs/* %s/serial_config_v4.json' % (code, code, control)).returncode == 0
    # SHAs of what was copied (the remote preflight re-reads every file inside WSL, so a bad copy fails there)
    code_files = {n: sha((src / n).read_bytes()) for n, src in SOURCES.items()}
    if stub is not None:
        code_files['serial_driver.py'] = sha(stub.encode())
    a = MANIFEST['accept']
    payload = {'code_dir': code, 'control_dir': control, 'python': cfg['python'], 'code_files': code_files,
               'inputs': {n: sha(Path(src).read_bytes()) for n, src in INPUTS.items()},
               'config': {'name': 'serial_config_v4.json', 'sha256': sha(cfg_raw)},
               'accept': {**a, 'output_root': a['output_root'].replace(SERVER_P, P)}, 'wait_seconds': 600}
    if stub is None:  # the real tree: code and input SHAs are exactly the stage B manifest's
        assert payload['code_files'] == MANIFEST['code_files'] and payload['inputs'] == MANIFEST['inputs']
    return payload, cfg


def tree_hash(root):
    # the fake ledger's socket dir (created by each run) is not part of the tree under test
    skip = '-path ./runtime/cross_stage_scheduler_v1 -prune -o'
    return wsl('cd %s && find . %s -printf "%%y %%p %%s %%m %%T@\\n" | sort | sha256sum; find . %s -type f -print0 | sort -z | '
               'xargs -0 sha256sum | sha256sum' % (root, skip, skip)).stdout.decode()


def run_remote(payload, cfg, ledger_state='CLOSED_RESIDUAL'):
    script = RB.script_for(payload)
    wsl('cat > %s/script.py' % T, stdin=script)
    wsl('cat > %s/fake_ledger.py' % T, stdin=FAKE_LEDGER.encode())
    rx = json.loads(CLOSE_RX.read_bytes())
    close = next(s for s in rx['steps'] if s['step'] == 'close_held')['result']
    entry = next(e for e in cfg['sequence'] if e['batch_id'] == payload['accept']['batch_id'])
    # one shell script file per run (shell variables do not survive the wsl.exe command line)
    params = {'path': cfg['endpoint']['path'], 'state': ledger_state, 'task_id': entry['task_id'],
              'out_root': payload['accept']['output_root'], 'token': payload['accept']['token'],
              'actual': close.get('committed_residual_bytes', 0), 'log': T + '/ledger_ops.jsonl'}
    wsl('cat > %s/fake_ledger.json' % T, stdin=json.dumps(params).encode())
    sh = ('#!/bin/bash\nrm -f %s/ledger_ops.jsonl\npython3 %s/fake_ledger.py %s/fake_ledger.json &\nL=$!\nsleep 1\n'
          'python3 -B -I -S - < %s/script.py\nrc=$?\nkill $L\nexit $rc\n' % (T, T, T, T))
    wsl('cat > %s/case.sh' % T, stdin=sh.encode())
    cp = wsl('bash %s/case.sh' % T, timeout=1200)
    rows = [json.loads(l) for l in cp.stdout.decode().splitlines() if l.startswith('{')]
    ops = [json.loads(l) for l in wsl('cat %s/ledger_ops.jsonl 2>/dev/null' % T).stdout.decode().splitlines() if l.strip()]
    return cp.returncode, rows, ops, cp.stderr.decode()[-1500:]


def kinds(rows): return [r['kind'] for r in rows if r['kind'] != 'heartbeat']


def row(rows, kind): return next(r for r in rows if r['kind'] == kind)


def stub_text(seconds, stray=False):
    record = {'schema': 'cl75-acceptance-v1', 'result': 'PASS', 'token': MANIFEST['accept']['token'], 'batch_id': MANIFEST['accept']['batch_id'],
              'task_id': 'rehearsal', 'output_root': 'rehearsal', 'artifact_id': 'rehearsal', 'close_held': {}, 'h5_sha256': 'h',
              'provenance_sha256': 'p', 'tree_state_sha256': MANIFEST['accept']['tree_state'], 'expected_set_sha256': 'e',
              'verification_report_sha256': 'v', 'counts': {}, 'decided_at': 'rehearsal', 'rule_version': R4.RULE_VERSION,
              'approved_contract_sha256': R4.APPROVED_CONTRACT_SHA256, 'rehearsal': True}
    return (STUB.replace('SLEEP', str(seconds)).replace('RECORD', repr(record))
            .replace('STRAY', "open(os.path.join(ctl, 'stray.log'), 'x').write('x')" if stray else ''))


def main():
    out = {}
    # 1 + 4: real driver, preflight passes, acceptance entered, layer (a) fails (and layer (b) with a HELD row)
    for name, state in (('real_driver_layer_a_fails', 'CLOSED_RESIDUAL'), ('real_driver_layers_a_b_fail_ledger_held', 'HELD')):
        payload, cfg = setup()
        prod = payload['accept']['output_root']
        p_before, c_before = tree_hash(prod), tree_hash(payload['code_dir'])
        rc, rows, ops, err = run_remote(payload, cfg, state)
        p_after, c_after = tree_hash(prod), tree_hash(payload['code_dir'])
        files = row(rows, 'control_files')['files']
        reports = [f for f in files if f['path'].endswith('ACCEPT_RESIDUAL_REPORT.json')]
        rep = json.loads(__import__('zlib').decompress(base64.b64decode(reports[0]['content']['zlib_b64']))) if reports else {}
        ws = row(rows, 'write_scope')
        tmp = Path(tempfile.mkdtemp(prefix='cl75_b3_'))
        try:
            unpacked = RB.unpack(rows, tmp / 'files', payload['control_dir'])
            reg = RB.register(tmp / 'files', payload['accept']['token'], tmp / 'ACCEPTANCE_LEDGER.jsonl')
            reg_exists = (tmp / 'ACCEPTANCE_LEDGER.jsonl').exists()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        checks = {'preflight_ok': row(rows, 'preflight')['ok'] is True, 'acceptance_entered': 'accept_started' in kinds(rows),
                  'own_session': row(rows, 'accept_started')['own_session'] is True,
                  'driver_returncode_1': row(rows, 'accept_exited')['returncode'] == 1, 'remote_exit_1': rc == 1,
                  'report_refused': rep.get('result') == 'REFUSED', 'no_acceptance_record': row(rows, 'done')['acceptance_record'] is False
                  and not any('ACCEPTANCE_' in f['path'] for f in files),
                  'tree_state_problem': any('tree_state' in p for p in rep.get('problems', [])),
                  'no_other_problem': all('tree_state' in p or 'ledger state HELD' in p for p in rep.get('problems', [])),
                  'ledger_problem_iff_held': any('ledger state HELD' in p for p in rep.get('problems', [])) == (state == 'HELD'),
                  'layer_c_not_run': 'c_rules' not in rep.get('layers', {}), 'write_scope_ok': ws['ok'] is True,
                  'product_unchanged': p_before == p_after and ws['product_listing_unchanged'] is True,
                  'code_dir_unchanged': c_before == c_after, 'ledger_ops_status_only': bool(ops) and all(o == {'op': 'status'} for o in ops),
                  'local_register_untouched': reg == 'no ACCEPTANCE record' and not reg_exists}
        out[name] = {'ok': all(checks.values()), 'checks': checks, 'returncode': rc, 'kinds': kinds(rows),
                     'report_problems': rep.get('problems'), 'new_control_entries': ws['new_control_entries'],
                     'ledger_ops': ops, 'unpacked': len(unpacked), 'stderr_tail': err if not all(checks.values()) else ''}

    # 2 + 3: preflight failures on the real tree -> exit 3, nothing launched, nothing changed
    def mutate(payload, cfg, how):
        code, control = payload['code_dir'], payload['control_dir']
        return {'code_extra_pycache': 'mkdir %s/__pycache__ && printf x > %s/__pycache__/serial_driver.cpython-310.pyc' % (code, code),
                'code_extra_file': 'printf x > %s/notes.txt && chmod 0444 %s/notes.txt' % (code, code),
                'code_missing_file': 'rm -f %s/inputs/dev_targets_ego.csv.gz' % code,
                'code_changed_file': 'chmod u+w %s/d_parent.py && printf "\\n" >> %s/d_parent.py && chmod 0444 %s/d_parent.py' % (code, code, code),
                'code_mode_0644': 'chmod 0644 %s/v4_rules.py' % code,
                'control_has_acceptance': 'mkdir %s/acceptance' % control,
                'control_extra_file': 'printf x > %s/driver-old.log' % control,
                'control_config_changed': 'chmod u+w %s/serial_config_v4.json && printf " " >> %s/serial_config_v4.json && chmod 0444 %s/serial_config_v4.json'
                                          % (control, control, control)}[how]
    for how in ('code_extra_pycache', 'code_extra_file', 'code_missing_file', 'code_changed_file', 'code_mode_0644',
                'control_has_acceptance', 'control_extra_file', 'control_config_changed'):
        payload, cfg = setup()
        assert wsl(mutate(payload, cfg, how)).returncode == 0
        before = tree_hash(P)
        rc, rows, ops, err = run_remote(payload, cfg)
        after = tree_hash(P)
        pf = row(rows, 'preflight')
        checks = {'exit_3': rc == 3, 'preflight_failed': pf['ok'] is False and bool(pf['problems']),
                  'not_launched': 'accept_started' not in kinds(rows) and row(rows, 'done')['acceptance'] == 'NOT_RUN',
                  'tree_unchanged': before == after, 'no_ledger_contact': ops == []}
        out['preflight_' + how] = {'ok': all(checks.values()), 'checks': checks, 'problems': pf['problems']}

    # stub tree: PASS collection with one heartbeat and the (temporary) local register; then an out-of-scope write
    payload, cfg = setup(stub=stub_text(65))
    rc, rows, ops, err = run_remote(payload, cfg)
    tmp = Path(tempfile.mkdtemp(prefix='cl75_b3_'))
    try:
        RB.unpack(rows, tmp / 'files', payload['control_dir'])
        reg = RB.register(tmp / 'files', payload['accept']['token'], tmp / 'ACCEPTANCE_LEDGER.jsonl')
        lines = (tmp / 'ACCEPTANCE_LEDGER.jsonl').read_text(encoding='utf-8').splitlines()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    ws = row(rows, 'write_scope')
    checks = {'exit_0': rc == 0, 'heartbeat_seen': any(r['kind'] == 'heartbeat' for r in rows), 'write_scope_ok': ws['ok'] is True,
              'record_collected': row(rows, 'done')['acceptance_record'] is True, 'register_appended_once': isinstance(reg, dict) and len(lines) == 1,
              'ledger_after_status_only': all(o == {'op': 'status'} for o in ops) and len(ops) == 1,
              'launcher_logs_in_scope': any('/run-launcher-' in e for e in ws['new_control_entries'])}
    out['stub_pass_collected'] = {'ok': all(checks.values()), 'checks': checks, 'kinds': kinds(rows),
                                  'new_control_entries': ws['new_control_entries'], 'register': reg}
    payload, cfg = setup(stub=stub_text(1, stray=True))
    rc, rows, ops, err = run_remote(payload, cfg)
    ws = row(rows, 'write_scope')
    checks = {'write_scope_flagged': ws['ok'] is False and ws['outside_scope'] == ['stray.log']}
    out['stub_out_of_scope_write_flagged'] = {'ok': all(checks.values()), 'checks': checks, 'outside_scope': ws['outside_scope']}

    wsl('rm -rf %s' % T)
    out['status'] = 'PASS' if all(v['ok'] for v in out.values()) else 'FAIL'
    out['remote_stage_b3_sha256'] = sha((HERE / 'remote_stage_b3.py').read_bytes())
    out['run_stage_b3_sha256'] = sha((HERE / 'run_stage_b3.py').read_bytes())
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
