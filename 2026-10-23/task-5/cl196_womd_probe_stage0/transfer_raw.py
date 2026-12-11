"""Transfer only the hash-verified manifest, through phase_b/ssh_log.py."""
import json
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
checks = json.loads((here / 'local_hash_verification.json').read_text())
assert len(checks) == 25 and all(x['match'] for x in checks)
for item in checks[4:]:
    path = pathlib.Path(item['file'])
    suffix = 'validation/' if path.name != 'causal_labels.tfrecord' else ''
    destination = '/mnt/evo/thsxw/womd_probe/raw/' + suffix + path.name
    print('START', path.name, flush=True)
    result = subprocess.run([sys.executable, '-B', str(here / 'phase_b/ssh_log.py'), '10.4.42.241', '--upload', str(path), '--destination', destination, '--timeout', '3600'], capture_output=True, text=True)
    print(result.stdout, flush=True)
    if result.stderr:
        print(result.stderr, file=sys.stderr, flush=True)
    if result.returncode or ('UPLOAD ' + destination + ' ' + str(item['bytes']) + ' ' + item['actual']) not in result.stdout:
        raise SystemExit('STOP: transfer or received SHA mismatch')
print('PASS: 21 received streams match local SHA-256; independent remote reread still required', flush=True)
