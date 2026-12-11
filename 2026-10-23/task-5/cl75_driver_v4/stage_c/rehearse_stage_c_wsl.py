"""WSL rehearsal of remote_stage_c.py (Ubuntu 22.04, python3.10; no server).  Tree: the B-3 rehearsal tree (real 11
code files and 4 inputs, real cross_stage_ledger.py, real batch-8 close receipt, the bound config with the server prefix
replaced, venv-style interpreter with the numpy stand-in) plus two isolation SQLite ledgers and a fake ledger socket
that answers `status` with the full status structure and logs every request.
  1. launch disabled: the whole observe phase runs under the config's interpreter (python -B -I -), the verdict fails
     (the fake tree has no batch 6/7 products, no dev scenes, ...) -> exit 3; no launch; P tree, isolation files (no
     -wal/-shm created) unchanged; ledger requests status only.
  2. launch path: decide() replaced by an all-pass stub (only here), PAYLOAD launch true: the real driver's `launch`
     starts `run` detached; it refuses at its own start_problems (START_REFUSED_<run>.json, exit 3); the remote records
     driver_started with own session and the log files in the control dir."""
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V4 = HERE.parent
sys.path[:0] = [str(HERE), str(V4 / 'stage_b3')]
import rehearse_stage_b3_wsl as RB3  # noqa: E402
import run_stage_c as RC  # noqa: E402

T, P = RB3.T, RB3.P
FAKE = r'''
import json, os, socket, sys
c = json.load(open(sys.argv[1]))
if os.path.exists(c['path']):
    os.unlink(c['path'])
s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
s.bind(c['path'])
s.listen(8)
while True:
    k, _ = s.accept()
    with k, k.makefile('rb') as r:
        req = json.loads(r.readline().decode())
        with open(c['log'], 'a') as h:
            h.write(json.dumps(req, sort_keys=True) + '\n')
        resp = ({'ok': True, 'result': c['status']} if req.get('op') == 'status'
                else {'ok': False, 'error': {'code': 'REHEARSAL_STATUS_ONLY', 'message': 'only status'}})
        k.sendall((json.dumps(resp) + '\n').encode())
'''
ISO = r'''
import sqlite3, sys
for path, with_table in ((sys.argv[1] + '/a/test.sqlite3', True), (sys.argv[1] + '/b/other.sqlite3', False)):
    con = sqlite3.connect(path)
    if with_table:
        con.execute('CREATE TABLE reservations (token TEXT, state TEXT, reserved_bytes INTEGER, actual_written_bytes INTEGER)')
        con.execute("INSERT INTO reservations VALUES ('t1', 'ACTIVE', 1000, 10), ('t2', 'COMMITTED', 5, 5)")
    else:
        con.execute('CREATE TABLE other (x INTEGER)')
    con.commit()
    con.close()
'''
WRAP = r'''
ns = {'PAYLOAD_B64': PB64, '__name__': 'remote_stage_c'}
exec(compile(open(SRC).read(), 'remote_stage_c.py', 'exec'), ns)
ns['decide'] = lambda obs, cfg, S, D, sb, payload: {'all_pass': True, 'stop_reasons': [], 'checks': {}, 'four_gate_dry_run': None,
                                                    'rehearsal_stub': True}
ns['main']()
'''


def payload_for(cfg, b3payload, launch):
    pay = RC.build_payload(launch=launch)
    pay.update(code_dir=cfg['code_dir'], control_dir=cfg['control_dir'], config_sha256=b3payload['config']['sha256'],
               isolation_root=P + '/isolation', code_files=b3payload['code_files'], inputs=b3payload['inputs'])
    return pay


def status_fixture(cfg):
    st = {'schema': 'cross-stage-ledger-status-v1', 'current_free_bytes': 1, 'inflight_unwritten_bytes': 1073741824,
          'reserve_free_bytes': 4000000000000,
          'stages': {'autobot_h5': {'cap_bytes': 1100000000000, 'committed_bytes': 119190880256, 'fixed_overhead_bytes': 4294967296,
                                    'reserved_bytes': 1073741824}},
          'reservations': [{'token': RC.OLD_HELD, 'state': 'HELD', 'stage': 'autobot_h5', 'reserved_bytes': 1073741824,
                            'actual_written_bytes': 0, 'task_id': 'old', 'output_root': 'old', 'component': 'c'},
                           {'token': cfg['acceptance'][0]['token'], 'state': 'CLOSED_RESIDUAL', 'stage': 'autobot_h5',
                            'reserved_bytes': 29266132992, 'actual_written_bytes': 23024943104,
                            'task_id': 'cl63-train-s02-batch-0008-autobot-full', 'output_root': cfg['acceptance'][0]['output_root'],
                            'component': 'c'}]}
    return st


def run_case(script_text, cfg, launch_wrapper=False, payload=None):
    RB3.wsl('cat > %s/fake_ledger_c.py' % T, stdin=FAKE.encode())
    RB3.wsl('cat > %s/fake_ledger_c.json' % T, stdin=json.dumps({'path': cfg['endpoint']['path'], 'log': T + '/ledger_ops.jsonl',
                                                                 'status': status_fixture(cfg)}).encode())
    if launch_wrapper:
        pb64 = base64.b64encode(json.dumps(payload, sort_keys=True).encode()).decode()
        RB3.wsl('cat > %s/remote_stage_c.py' % T, stdin=(HERE / 'remote_stage_c.py').read_bytes())
        RB3.wsl('cat > %s/script.py' % T, stdin=WRAP.replace('PB64', repr(pb64)).replace('SRC', repr(T + '/remote_stage_c.py')).encode())
    else:
        RB3.wsl('cat > %s/script.py' % T, stdin=script_text)
    sh = ('#!/bin/bash\nrm -f %s/ledger_ops.jsonl\npython3 %s/fake_ledger_c.py %s/fake_ledger_c.json &\nL=$!\nsleep 1\n'
          '%s -B -I - < %s/script.py\nrc=$?\nsleep 3\nkill $L\nexit $rc\n' % (T, T, T, cfg['python'], T))
    RB3.wsl('cat > %s/case.sh' % T, stdin=sh.encode())
    cp = RB3.wsl('bash %s/case.sh' % T, timeout=1800)
    rows = [json.loads(l) for l in cp.stdout.decode().splitlines() if l.startswith('{')]
    ops = [json.loads(l) for l in RB3.wsl('cat %s/ledger_ops.jsonl 2>/dev/null' % T).stdout.decode().splitlines() if l.strip()]
    return cp.returncode, rows, ops, cp.stderr.decode()[-3000:]


def main():
    out = {}
    b3payload, cfg = RB3.setup()
    RB3.wsl('mkdir -p %s/isolation/a %s/isolation/b' % (P, P))
    RB3.wsl('cat > %s/iso.py' % T, stdin=ISO.encode())
    RB3.wsl('python3 %s/iso.py %s/isolation' % (T, P))
    pay = payload_for(cfg, b3payload, launch=False)
    before, iso_before = RB3.tree_hash(P), RB3.wsl('ls -la --time-style=+%%s.%%N %s/isolation/a %s/isolation/b' % (P, P)).stdout.decode()
    rc, rows, ops, err = run_case(RC.script_for(pay), cfg)
    after, iso_after = RB3.tree_hash(P), RB3.wsl('ls -la --time-style=+%%s.%%N %s/isolation/a %s/isolation/b' % (P, P)).stdout.decode()
    kinds = [r['kind'] for r in rows]
    v = next((r for r in rows if r['kind'] == 'preflight_verdict'), {})
    iso = next((r for r in rows if r['kind'] == 'isolation_ledgers'), {})
    checks = {'exit_3': rc == 3, 'no_exception': 'Traceback' not in err,
              'all_observations': kinds[:4] == ['nvidia_smi', 'identity', 'server_clock', 'loginctl_before'] and 'commit_tokens' in kinds
              and kinds[-2:] == ['preflight_verdict', 'done'], 'not_launched': 'launch_command' not in kinds,
              'tree_unchanged': before == after, 'isolation_unchanged_no_wal': iso_before == iso_after and '-wal' not in iso_after,
              'isolation_sum_read': [l.get('active_held_reserved_sum') for l in iso.get('ledgers', [])] == [1000, None],
              'ledger_ops_status_only': bool(ops) and all(o == {'op': 'status'} for o in ops),
              'gates_computed': bool(v.get('four_gate_dry_run')) and 'A_driver' in v['four_gate_dry_run']}
    out['launch_disabled_preflight_fails'] = {'ok': all(checks.values()), 'checks': checks, 'returncode': rc, 'kinds': kinds,
                                              'stop_reasons': v.get('stop_reasons'), 'stderr_tail': err if not all(checks.values()) else ''}

    b3payload, cfg = RB3.setup()
    pay = payload_for(cfg, b3payload, launch=True)
    rc, rows, ops, err = run_case(None, cfg, launch_wrapper=True, payload=pay)
    kinds = [r['kind'] for r in rows]
    started = next((r for r in rows if r['kind'] == 'driver_started'), {})
    listing = RB3.wsl('ls %s' % cfg['control_dir']).stdout.decode().split()
    refused = [n for n in listing if n.startswith('START_REFUSED_')]
    rtext = RB3.wsl('cat %s/%s' % (cfg['control_dir'], refused[0])).stdout.decode() if refused else ''
    checks = {'launched_through_driver': 'launch_command' in kinds and 'driver_started' in kinds and kinds[-1] == 'done',
              'own_session': started.get('own_session') is True or (started.get('first_stat') or {}).get('sid') == started.get('pid'),
              'logs_in_control_dir': any(n.startswith('driver-run-train-s02-batch-0009-') and n.endswith('.stdout.log') for n in listing),
              'driver_refused_at_start_problems': bool(refused) and '"start_refused"' in rtext,
              'ledger_ops_status_only': all(o == {'op': 'status'} for o in ops)}
    out['launch_path_driver_refuses'] = {'ok': all(checks.values()), 'checks': checks, 'returncode': rc, 'kinds': kinds,
                                         'driver_started': {k: started.get(k) for k in ('pid', 'first_stat', 'stat', 'ppid_is_1', 'own_session', 'logs')},
                                         'control_listing': listing, 'refusal_problems_head': (json.loads(rtext)['problems'][:3] if rtext else None),
                                         'stderr_tail': err if not all(checks.values()) else ''}
    RB3.wsl('rm -rf %s' % T)
    out['status'] = 'PASS' if all(v['ok'] for v in out.values()) else 'FAIL'
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
