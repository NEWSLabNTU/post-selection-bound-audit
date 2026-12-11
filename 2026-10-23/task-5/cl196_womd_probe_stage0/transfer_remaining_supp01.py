"""Resume only missing, manifest-bound inputs under supplement 01."""
import hashlib
import json
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((here / 'PROMPT_CL196_SUPPLEMENT_01.md').read_bytes()).hexdigest() == '3dd521560240243c7182c0072e2f923032193182ba9f827f16124650e47d58f4'
checks = json.loads((here / 'local_hash_verification.json').read_text())
remote = json.loads((here / 'remote_raw_hash_verification.json').read_text())
assert len(checks) == 25 and all(x['match'] for x in checks)
assert len(remote) == 21
for item, previous in zip(checks[4:], remote):
    path = pathlib.Path(item['file'])
    assert item['actual'] == previous['expected']
    if previous['exists']:
        assert previous['match']
        print('ALREADY_VERIFIED', path.name, flush=True)
        continue
    print('START', path.name, flush=True)
    result = subprocess.run([sys.executable, '-B', str(here / 'phase_b/ssh_log.py'), '10.4.42.241', '--upload', str(path), '--destination', previous['path'], '--resume-supplement-01', '--timeout', '3600'], capture_output=True, text=True)
    receipt = 'UPLOAD ' + previous['path'] + ' ' + str(item['bytes']) + ' ' + item['actual']
    if result.returncode or receipt not in result.stdout:
        print(result.stdout, result.stderr, flush=True)
        raise SystemExit('STOP: incomplete upload or explicit stop marker; inspect wrapper log')
    print(receipt, flush=True)
print('PASS: remaining 16 streams received; independent remote reread required', flush=True)
