"""CL471 start, step 1: the three success conditions of report 06 section 4.2, read from ssh142.py's own log of the one send.
usage: python checks/s07_start_evidence_v1.py records/<saved output of the send>
The approved SHA is read from the ruling's table."""
import hashlib
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
gate = (H.parent / 'cl508_cl471_s06_gate/GATE_CL471_S06_AND_RULINGS.md').read_bytes()
assert hashlib.sha256(gate).hexdigest() == 'b755f6cc1f728ae3c4c6f76652cce22c43d19f236541d2c15d8be22fef035958'
want = re.search(r'^\| `remote\\deploy_start_v3_1\.sh` \| `([0-9a-f]{64})`', gate.decode('utf-8'), re.M).group(1)
saved = (H / sys.argv[1]).read_text(encoding='utf-8', errors='replace')
m = re.search(r'\[ssh_log\] #(\d+) host=10\.2\.15\.142', saved)
if not m:
    print('START_STATE_UNKNOWN no ssh_log line in the saved output: inspect read-only, never resend')
    sys.exit(3)
d = H / 'remote/ssh142_log' / ('%04d_10.2.15.142' % int(m.group(1)))
meta = json.loads((d / 'meta.json').read_text(encoding='utf-8'))
out = (d / 'stdout.txt').read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n')
started = re.findall(r'^STARTED pid=\d+ .*$', out, re.M)
ok = (meta.get('rc') == 0, len(started) == 1, meta.get('request_sha256') == want)
print('log', d.relative_to(H).as_posix(), 'start', meta.get('start'), 'end', meta.get('end'))
print('1 remote rc       %s  rc=%r' % ('OK  ' if ok[0] else 'FAIL', meta.get('rc')))
print('2 STARTED line    %s  %s' % ('OK  ' if ok[1] else 'FAIL', started))
print('3 request_sha256  %s  %s (approved %s)' % ('OK  ' if ok[2] else 'FAIL', meta.get('request_sha256'), want))
print('START_SUCCESS' if all(ok) else 'START_NOT_CONFIRMED inspect read-only, never resend')
sys.exit(0 if all(ok) else 3)
