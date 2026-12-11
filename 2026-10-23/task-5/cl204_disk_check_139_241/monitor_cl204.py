"""Wait locally; perform short read-only SSH checks at >=20 minute intervals."""
import json
import pathlib
import subprocess
import sys
import time

BASE = pathlib.Path(__file__).resolve().parent
while True:
    records = [json.loads(p.read_text()) for p in (BASE / 'evidence').glob('*_139_*/record.json')]
    due = max(r['end_epoch'] for r in records) + 1201
    print(f'Waiting locally {max(0, due - time.time()):.0f} seconds before next 139 SSH.', flush=True)
    while time.time() < due:
        time.sleep(min(30, due - time.time()))
    subprocess.run([sys.executable, str(BASE / 'run_cl204.py'), 'status'], check=True)
    folder = sorted((BASE / 'evidence').glob('*_139_status'))[-1]
    record = json.loads((folder / 'record.json').read_text())
    if record['returncode'] != 0:
        print('STOP: status SSH failed; no retry.', flush=True)
        raise SystemExit(1)
    subprocess.run([sys.executable, str(BASE / 'build_report.py')], check=True)
    text = (folder / 'stdout.txt').read_text()
    final = text.split('=== result.json ===\n', 1)[1].split('=== worker.out ===', 1)[0].strip()
    if final != 'NOT_PRESENT':
        result = json.loads(final)
        print('FINAL_STATE:', result['state'], flush=True)
        raise SystemExit(0 if result['state'] == 'PASS' else 1)
    if 'FAILED' in text or 'No such file' in text:
        print('STOP: verification failure.', flush=True)
        raise SystemExit(1)
