import os, sys, json, time, socket, hashlib, tarfile
from pathlib import Path
N = Path('/root/autodl-tmp/autobot_train_v1')
assert socket.gethostname() == 'autodl-container-cf62499659-e84c6e05'
sys.path.insert(0, str(N / 'code_r3'))
from common import register, rows, utc, put, sha
register(os.getpid(), 'status_compact', sys.argv)
out = {'utc': utc(), 'runs': []}
for p in sorted((N / 'runs').glob('*')):
    if p.is_dir():
        e = rows(p / 'epochs.jsonl')
        o = rows(p / 'order.jsonl')
        out['runs'].append({'name': p.name, 'epochs_logged': len(e), 'orders_logged': len(o), 'completed': (p / 'B_COMPLETE.json').exists()})
for f in ['MASTER_PID.json', 'STOPPED.json', 'B_COMPLETE.json', 'C/COMPLETE.json']:
    if (N / f).exists(): out[f] = json.loads((N / f).read_text())
out['training_processes'] = [r for r in rows(N / 'logs/pids_r3.jsonl') if r['label'].startswith('formal_')]
out['tests_passed'] = (N / 'tests/ALL_PASS.json').exists()
put(N / 'STATUS_LATEST.json', out)
files = ['B_AUTHORIZATION.json', 'EXECUTOR_FREEZE.json', 'EXECUTOR_VERSIONS.json', 'B1_RESULT.json', 'MASTER_PID.json', 'PROGRESS.md', 'report.md', 'STATUS_LATEST.json', 'tests/ALL_PASS.json', 'tests/SMOKE_LEDGER.json', 'tests/e_STARTUP_COMMAND_EVIDENCE.json', 'logs/pids_r3.jsonl']
manifest = []
with tarfile.open(N / 'B_START_EVIDENCE.tgz', 'w:gz') as t:
    for f in files:
        p = N / f
        if p.exists():
            manifest.append({'path': f, 'sha256': sha(p), 'bytes': p.stat().st_size})
            t.add(p, arcname=f)
put(N / 'B_START_MANIFEST.json', manifest)
out['evidence_archive_sha256'] = sha(N / 'B_START_EVIDENCE.tgz')
print(json.dumps(out, ensure_ascii=False))
