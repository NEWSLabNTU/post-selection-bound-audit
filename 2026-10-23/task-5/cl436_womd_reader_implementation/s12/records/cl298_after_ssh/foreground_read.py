"""Capture one original w03 wrapper invocation with separate local receipts."""
import datetime
import json
import pathlib
import subprocess
import sys


def now():
    return datetime.datetime.now().astimezone().isoformat()


receipt = pathlib.Path(__file__).resolve().parent
s12 = receipt.parent.parent
root = s12.parents[1]
command = [
    sys.executable, 'cl131_post_seed2_tools/phase_b/ssh_log.py',
    '10.4.42.241', '--script',
    str(s12 / 'remote/r20_state_part3_oneshot.sh'), '--timeout', '100',
]
data = {'command': command, 'cwd': str(root), 'timeout_seconds': 200, 'start': now()}
with (receipt / 'foreground_request.json').open('x', encoding='utf-8') as file:
    json.dump(data, file, indent=2)
try:
    result = subprocess.run(command, cwd=root, capture_output=True, timeout=200)
    stdout, stderr = result.stdout, result.stderr
    data['process_returncode'] = result.returncode
except subprocess.TimeoutExpired as error:
    stdout, stderr = error.stdout or b'', error.stderr or b''
    data['process_returncode'] = 'local timeout'
data['end'] = now()
with (receipt / 'foreground_stdout.txt').open('xb') as file:
    file.write(stdout)
with (receipt / 'foreground_stderr.txt').open('xb') as file:
    file.write(stderr)
with (receipt / 'foreground_result.json').open('x', encoding='utf-8') as file:
    json.dump(data, file, indent=2)
print(json.dumps(data, indent=2))
