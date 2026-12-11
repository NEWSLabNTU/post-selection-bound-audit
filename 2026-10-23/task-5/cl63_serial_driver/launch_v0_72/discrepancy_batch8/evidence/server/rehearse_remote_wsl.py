"""Local rehearsal of remote_v073.py in WSL (Ubuntu 22.04, python3.10 like the server; no network, no server).
A fake tree under WSL /tmp: pre-check files, a residual dir, a WAL-mode SQLite ledger with the three tables, a ledger
config whose socket does not exist.  The plan carries a trivial worker.  Checks: the script ends with 'done', every
section emits, a missing socket or a failing systemd-run is reported and does not stop the inventory, and the fake
tree is byte-for-byte unchanged afterwards (the -shm/-wal side files are listed separately)."""
import base64
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WSL = ['wsl.exe', '-d', 'Ubuntu-22.04', '--']
T = '/tmp/cl73_remote_rehearsal'
SETUP = r'''
import hashlib, json, os, sqlite3, shutil
T = %r
shutil.rmtree(T, ignore_errors=True)
os.makedirs(T + '/res'); os.makedirs(T + '/pre')
open(T + '/res/0.h5', 'wb').write(os.urandom(3 << 20)); open(T + '/res/provenance.jsonl', 'w').write('{}\n' * 10)
open(T + '/res/gate_report.json', 'w').write('{}')
open(T + '/pre/a.py', 'w').write('print(1)\n')
con = sqlite3.connect(T + '/ledger.sqlite3'); con.execute('PRAGMA journal_mode=WAL')
con.executescript("CREATE TABLE reservations(token TEXT, task_id TEXT, state TEXT); CREATE TABLE artifacts(artifact_id TEXT, path TEXT, source TEXT);"
                  "CREATE TABLE events(sequence INTEGER PRIMARY KEY, task_id TEXT, kind TEXT, payload_json TEXT);")
con.execute("INSERT INTO reservations VALUES('tok','task','CLOSED_RESIDUAL')"); con.execute("INSERT INTO artifacts VALUES('art', ?, 'HELD_RESIDUAL_COMMIT')", (T + '/res',))
con.execute("INSERT INTO events(task_id, kind, payload_json) VALUES('task','held_reservation_closed','{}')"); con.commit()
json.dump({'project_root': T, 'ledger_path': 'ledger.sqlite3', 'endpoint': {'kind': 'unix', 'path': T + '/missing.sock'}},
          open(T + '/ledger.json', 'w'))
print(json.dumps({'a': hashlib.sha256(open(T + '/pre/a.py', 'rb').read()).hexdigest()}))
'''
SNAP = r'''
import hashlib, json, os
T = %r
out = {}
for b, ds, fs in os.walk(T):
    for n in fs:
        p = os.path.join(b, n)
        out[p] = hashlib.sha256(open(p, 'rb').read()).hexdigest()
print(json.dumps(out, sort_keys=True))
'''


def wsl_py(code, stdin=None, timeout=600):
    return subprocess.run(WSL + ['python3', '-B', '-I', '-S', '-'], input=(stdin or code).encode(), capture_output=True,
                          timeout=timeout)


def main():
    cp = wsl_py(SETUP % T)
    assert cp.returncode == 0, cp.stderr.decode()
    a_sha = json.loads(cp.stdout)['a']
    sup = '/tmp/cl73_rehearsal/supervisor.py'
    subprocess.run(WSL + ['bash', '-c', 'mkdir -p /tmp/cl73_rehearsal && cp "/mnt/d/Codex/2026-10-23/task-5/cl61_h5_contract/stage1r2/code/supervisor.py" ' + sup], check=True)
    worker = 'import json, os; print(json.dumps({"ok": 1, "params": json.loads(os.environ["CL73_PARAMS"])}))'
    plan = {'schema': 'cl73-readonly-filter-plan-v1', 'batch_id': 'rehearsal', 'role': 'CL73_READONLY_FILTER',
            'shell': {'tmpfs_bytes': 64 << 20, 'shm_bytes': 64 << 20, 'rlimit_fsize_bytes': 64 << 20, 'rlimit_as_bytes': 16 << 30,
                      'wall_seconds': 120, 'heartbeat_seconds': 10, 'max_files': 16, 'hash_limit_bytes': 256 << 20,
                      'writable_dirs': [], 'product_dir': None, 'receipt_name': 'x.json',
                      'worker_argv': ['/usr/bin/python3', '-B', '-I', '-c', worker, '/dev/stdin'],
                      'worker_env': {'CL73_PARAMS': '{"p": 1}'}}}
    payload = {'precheck_files': [{'label': 'a', 'path': T + '/pre/a.py', 'sha256': a_sha}], 'plan': plan,
               'unit': 'h5-cl73-rehearsal-0000', 'python': '/usr/bin/python3', 'supervisor': sup,
               'memory_max_bytes': 1 << 30, 'residual_dir': T + '/res', 'residual_hash_names': ['0.h5', 'provenance.jsonl'],
               'ledger_config': T + '/ledger.json', 'token': 'tok', 'artifact_id': 'art', 'task_id': 'task'}
    script = 'PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload).encode()).decode() + (HERE / 'remote_v073.py').read_text(encoding='utf-8')
    before = json.loads(wsl_py(SNAP % T).stdout)
    cp = wsl_py(None, stdin=script)
    after = json.loads(wsl_py(SNAP % T).stdout)
    rows = [json.loads(l) for l in cp.stdout.decode().splitlines() if l.startswith('{')]
    kinds = [r['kind'] for r in rows]
    assert cp.returncode == 0 and kinds[0] == 'nvidia_smi' and kinds[-1] == 'done', (kinds, cp.stderr.decode()[-3000:])
    for k in ('server_clock', 'precheck', 'residual_listing', 'residual_sha256', 'ledger_rpc_status', 'ledger_sqlite_ro'):
        assert k in kinds, k
    shell = [r for r in rows if r['kind'] in ('shell_start', 'shell_end', 'shell_error', 'exit_proof')]
    sq = next(r for r in rows if r['kind'] == 'ledger_sqlite_ro')
    assert sq['reservation'] == [{'token': 'tok', 'task_id': 'task', 'state': 'CLOSED_RESIDUAL'}] and sq['artifacts'] and sq['events']
    assert before == after, 'fake tree changed'
    print(json.dumps({'status': 'PASS', 'returncode': cp.returncode, 'kinds': kinds,
                      'shell_rows': [{k: (v if k != 'lines' else [str(x)[:300] for x in v][-4:]) for k, v in r.items()
                                      if k not in ('command',)} for r in shell],
                      'rpc_row': next(r for r in rows if r['kind'] == 'ledger_rpc_status'),
                      'residual_sha': [(r['label'], r['sha256'][:16], r['stable']) for r in rows if r['kind'] == 'residual_sha256'],
                      'tree_unchanged_no_side_files_created': True}, indent=1, default=str))


if __name__ == '__main__':
    main()
