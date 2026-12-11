"""Read retained local evidence; no remote execution or executor-output mutation."""
import base64
import hashlib
import json
import re
import zlib
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
EX = T5 / 'cl829_mtr_formal_training_entry/exec'
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def emit(label, value):
    print(label, json.dumps(value, ensure_ascii=False, sort_keys=True))

report = EX / 'STOP_CL829_R2_STEP2_118_WRITE_SCOPE.md'
expected = '0ff49720d9654743fdf8fbd3846b1236625797ae463ece4f77614f6c7bf10392'
assert sha(report.read_bytes()) == expected
receipt = (EX / 'CLAIMS_STOP_CL829_R2_STEP2_118_WRITE_SCOPE.txt').read_text(encoding='utf-8')
assert receipt.rstrip().endswith('RESULT: PASS') and expected in receipt
emit('REPORT_RECEIPT', {'sha256': expected, 'result': 'PASS'})
index = json.loads((EX / 'records/stop_scope_evidence_index.json').read_bytes())
rows = []
for row in index['premises']:
    path = T5 / row['path']
    raw = path.read_bytes()
    observed = sha(raw)
    assert observed == row['sha256'], row['path']
    assert len(raw) == row['bytes'], row['path']
    rows.append(dict(row, observed_sha256=observed))
emit('PREMISE_BINDINGS', {'count': len(rows), 'mismatches': 0})
with (OUT / 'verified_inventory.json').open('x', encoding='utf-8') as f:
    json.dump(rows, f, ensure_ascii=False, indent=2)

for artifact in map(json.loads, (EX / 'records/pre_supp05_access/wire.jsonl').read_text().splitlines()):
    compressed = base64.b64decode(artifact['zlib_base64'], validate=True)
    raw = zlib.decompress(compressed)
    assert sha(compressed) == artifact['zlib_sha256']
    assert sha(raw) == artifact['sha256'] and len(raw) == artifact['bytes']
    assert raw == (EX / 'records/pre_supp05_access/decoded_scope_retry' / artifact['file']).read_bytes()
    lines = raw.decode().splitlines()
    calls = [{'line': i, 'call': line} for i, line in enumerate(lines, 1) if '/home/thsxw/.nv' in line]
    successes = [x for x in calls if re.search(r'\bmkdir\("/home/thsxw/\.nv(?:/ComputeCache)?", 0700\)\s*= 0$', x['call'])]
    if artifact['file'] == 'trace_a_r2.txt':
        assert len(successes) == 2
    else:
        assert len(successes) == 0
    emit('TRACE_RECOMPUTED', {'file': artifact['file'], 'sha256': sha(raw), 'bytes': len(raw), 'lines': len(lines), 'nv_calls': calls, 'successful_nv_mkdir': len(successes)})

req = (EX / 'records/cpu_timeout_retry_durable_241/request_source.sh').read_text()
encoded = re.search(r"source = base64.b64decode\('([^']+)'", req)[1]
source = base64.b64decode(encoded, validate=True)
bound = T5 / 'cl722_mtr_trial_dispatch/supp06_womd_train_extra_keys_241.py'
assert source == bound.read_bytes()
emit('CPU241_SOURCE', {'sha256': sha(source), 'equals_bound_source': True})

for rel in ['records/cpu_durable_241_fifth/ssh_log/0001_10.4.42.241/stdout.txt', 'records/cpu_durable_243_fourth/ssh_log/0001_10.4.42.243/stdout.txt']:
    snapshots = [json.loads(line) for line in (EX / rel).read_text().splitlines() if line.startswith('{')]
    emit('RETAINED_CPU_SNAPSHOT', snapshots)

scan = json.loads((EX / 'records/scope_request_scan_cl829.json').read_bytes())
emit('REQUEST_SCAN_KEYS', list(scan))
with (OUT / 'request_scan_readback.txt').open('x', encoding='utf-8') as f:
    f.write(json.dumps(scan, ensure_ascii=False, indent=2))
emit('LIMITS', 'Retained local bytes verified; no fresh server query. Trace scan establishes the two successful mkdir calls, not a universal no-other-write claim. Existing CPU snapshots lack final exit receipts.')
