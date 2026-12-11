"""Finite server-isolated C/D integration. Never contacts production RPC."""
from __future__ import annotations
import hashlib
import json
import os
import shlex
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
PROJECT = Path('/mnt/disk1/thsxw/unitraj_av2_v1')
PRODUCTION = PROJECT / 'runtime/cross_stage_scheduler_v1'
CONFIG = PROJECT / 'configs/task_C_cross_stage_ledger_v1_0/production.json'
ENTRY = PROJECT / 'code/task_C_cross_stage_ledger_v1_2/production_entry.py'
PID, TICKS = 893054, 629264735

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def write(path, value):
    with path.open('x', encoding='utf-8') as stream:
        json.dump(value, stream, sort_keys=True, indent=2)
        stream.write('\n')

def command(argv):
    done = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False)
    return {'argv': argv, 'returncode': done.returncode, 'stdout': done.stdout, 'stderr': done.stderr}

def production_boundary():
    if sha(CONFIG) != '1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3':
        raise RuntimeError('production config changed')
    if sha(ENTRY) != 'f5da443db96b39416d1387d872a4a529ebeb7db0a10cd0bdd5be2b2d592d1b67':
        raise RuntimeError('production entry changed')
    ps = command(['ps', '-u', str(os.geteuid()), '-o', 'pid=,args='])
    if ps['returncode']:
        raise RuntimeError('cannot enumerate own production scheduler')
    schedulers = []
    for line in ps['stdout'].splitlines():
        first, _, rest = line.strip().partition(' ')
        argv = shlex.split(rest)
        if str(ENTRY) in argv and str(CONFIG) in argv and 'serve' in argv:
            schedulers.append({'pid': int(first), 'argv': argv})
    if len(schedulers) != 1 or schedulers[0]['pid'] != PID:
        raise RuntimeError('production scheduler is not the expected unique process')
    stat = Path(f'/proc/{PID}/stat').read_text()
    ticks = int(stat[stat.rfind(')')+2:].split()[19])
    if ticks != TICKS:
        raise RuntimeError('production scheduler start identity changed')
    # A read-only transaction checks the production business records; the test
    # never invokes LedgerScheduler or any RPC against this database.
    database = PRODUCTION / 'cross_stage_ledger.sqlite3'
    conn = sqlite3.connect(database.as_uri() + '?mode=ro', uri=True)
    conn.row_factory = sqlite3.Row
    conn.execute('BEGIN')
    records = {table: sorted((dict(row) for row in conn.execute('SELECT * FROM ' + table)),
                            key=lambda row: json.dumps(row, sort_keys=True))
               for table in ('reservations', 'artifacts', 'events', 'budgets', 'metadata')}
    conn.close()
    canonical = json.dumps(records, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
    paths = [str(database), str(database)+'-wal', str(database)+'-shm', str(PRODUCTION/'scheduler.sock')]
    openers = []
    for path in paths:
        found = command(['fuser', path])
        pids = sorted(int(x) for x in found['stdout'].split())
        if found['returncode'] != 0 or pids != [PID]:
            raise RuntimeError('unexpected production object openers: ' + path + ' ' + repr(found))
        openers.append({'path': path, 'pids': pids})
    return {'scheduler': schedulers[0], 'start_ticks': ticks, 'openers': openers,
            'business_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
            'counts': {key: len(value) for key,value in records.items()},
            'config_sha256': sha(CONFIG), 'entry_sha256': sha(ENTRY),
            'production_rpc_called': False}

def main():
    if PACKAGE.parent.parent != PROJECT / 'isolation':
        raise RuntimeError('package is outside the dedicated isolation directory')
    run_root = PACKAGE.parent
    report = run_root / 'server_results'
    report.mkdir()
    gpu = command(['nvidia-smi'])
    write(report / 'nvidia_smi.json', gpu)
    if gpu['returncode']:
        raise RuntimeError('nvidia-smi failed')
    manifest = json.loads((PACKAGE/'PACKAGE_MANIFEST.json').read_text())
    for item in manifest['files']:
        if sha(PACKAGE/item['path']) != item['sha256']:
            raise RuntimeError('package hash mismatch: ' + item['path'])
    before = production_boundary()
    write(report/'production_boundary_before.json', before)
    binding_path = PACKAGE/'upstream/task_D_v0_18_autobot_close_and_continuation_rehearsal/server_capture/upstream/D_v0_12/HELD_EXCEPTION_BINDING.json'
    binding = json.loads(binding_path.read_text())
    evidence = []
    for item in binding['evidence_files']:
        actual = sha(Path(item['path']))
        if actual != item['sha256']:
            raise RuntimeError('original bound evidence changed: ' + item['path'])
        evidence.append({**item, 'actual_sha256': actual, 'match': True})
    write(report/'original_evidence_hashes.json', evidence)
    inputs = [PACKAGE/'upstream/task_D_v0_18_autobot_close_and_continuation_rehearsal/server_capture'/name/'ledger.sqlite3'
              for name in ('preclose_live_backup', 'postclose_live_backup')]
    source_hashes = {str(path): sha(path) for path in inputs}
    work = run_root/'work'
    work.mkdir()
    env = dict(os.environ)
    env.update({'CUDA_VISIBLE_DEVICES':'', 'OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
                'OPENBLAS_NUM_THREADS':'1','NUMEXPR_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'})
    argv = [sys.executable, '-B', str(PACKAGE/'tests/run_local_cases.py'), '--upstream',
            str(PACKAGE/'upstream'), '--output', str(run_root/'cases')]
    done = subprocess.run(argv, cwd=work, stdin=subprocess.DEVNULL, capture_output=True,
                          text=True, env=env, timeout=300, check=False)
    write(report/'harness_execution.json', {'argv':argv,'cwd':str(work),'exit_code':done.returncode,
                                          'stdout':done.stdout,'stderr':done.stderr})
    after = production_boundary()
    write(report/'production_boundary_after.json', after)
    unchanged = before['business_sha256'] == after['business_sha256'] and before['counts'] == after['counts']
    snapshots_unchanged = all(sha(Path(path)) == digest for path,digest in source_hashes.items())
    result = json.loads((run_root/'cases/RESULT.json').read_text())
    final = {'status':'PASS' if done.returncode == 0 and unchanged and snapshots_unchanged else 'FAIL_OR_BLOCKED',
             'harness_exit_code':done.returncode,'production_records_unchanged':unchanged,
             'source_snapshots_unchanged':snapshots_unchanged,'source_snapshot_hashes':source_hashes,
             'production_scheduler_unchanged':before['scheduler'] == after['scheduler'],
             'df_free_bytes':shutil.disk_usage(PROJECT).free,'case_result':result,
             'production':False,'continuation':False,'real_conversion':False,'h5_write':False,
             'wayformer':False,'training':False,'formal_samples_generated':False}
    write(report/'FINAL_RESULT.json', final)
    print(json.dumps({'status':final['status'],'exit_code':done.returncode,
                      'cases':[(row['case'],row['status'],row['dispatcher_calls']) for row in result['cases']]}))
    return 0 if final['status'] == 'PASS' else 2

if __name__ == '__main__':
    raise SystemExit(main())
