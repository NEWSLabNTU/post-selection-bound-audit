"""Reconcile one CL1001 real F3 transaction on the PC (after seed 06's real_f3_06_01/reconcile.py).
Reads the COLLECT_JSON line from the collect read's ssh_log stdout, checks prefix and whole-log digests against the
PC base snapshot, writes the result copies into records/real_f3_sNN_01/ (open 'xb'), appends exactly the verified
remote suffix to T5/cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md only if the PC log still equals the base
(otherwise stops with both copies kept), writes RECONCILED.json, then reports the F3 decision fields.
usage: python -B reconcile_real_f3.py SEED COLLECT_SSH_LOG_N"""
import base64
import hashlib
import json
import os
import sys
from datetime import datetime
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
seed, n = int(sys.argv[1]), sys.argv[2]
nn = str(seed)[-2:]
d = TASK / f'records/real_f3_s{nn}_01'
src = T5 / f'cl131_post_seed2_tools/phase_b/ssh_log/{n}_10.4.42.241/stdout.txt'
line = [x for x in src.read_text(encoding='utf-8').splitlines() if x.startswith('COLLECT_JSON ')]
assert len(line) == 1, 'collect output missing or repeated'
data = json.loads(line[0][len('COLLECT_JSON '):])
sha = lambda b: hashlib.sha256(b).hexdigest()
base = (d / 'log.base.md').read_bytes()
suffix = base64.b64decode(data['suffix'], validate=True)
assert sha(base) == data['prefix_sha256'] and sha(base + suffix) == data['log_sha256'], 'log digests differ'
results = {}
for name, r in data['files'].items():
    if r is None:
        results[name] = None
        continue
    raw = base64.b64decode(r['bytes'], validate=True)
    assert sha(raw) == r['sha256'], name
    dst = d / name
    dst.parent.mkdir(exist_ok=True)
    with dst.open('xb') as f:
        f.write(raw)
    results[name] = r['sha256']
with (d / 'log.suffix').open('xb') as f:
    f.write(suffix)
events = [json.loads(i) for i in suffix.decode('utf-8').splitlines() if i.startswith('{')]
form = json.loads((d / 'release_fields.json').read_bytes())
assert events and all(e['purpose'] == form['purpose'] and e['formal_sha256'] == form['formal']['sha256'] and e['split'] == 'dev' for e in events), 'event fields differ'
assert len({e['number'] for e in events}) == 1 and events[0]['event'] == 'reserved_before_open', 'reservation differs'
log = T5 / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
with log.open('r+b') as f:
    current = f.read()
    if current != base:
        with (d / 'PC_LOG_AT_CONFLICT.md').open('xb') as g:
            g.write(current)
        raise SystemExit('STOP: PC log conflict, base and current copies retained, nothing appended')
    f.write(suffix)
    f.flush()
    os.fsync(f.fileno())
assert sha(log.read_bytes()) == data['log_sha256'], 'PC log digest after append differs'
out = dict(form, reservation=events[0], events=events, source_record=str(src.relative_to(T5)), results=results,
           pc_log=str(log.relative_to(T5)), reconciled_sha256=data['log_sha256'], reconciled_at=datetime.now().astimezone().isoformat())
with (d / 'RECONCILED.json').open('x', encoding='utf-8') as f:
    f.write(json.dumps(out, indent=2) + '\n')
print('EVENTS', json.dumps(events))
print('RECONCILED pc_log', data['log_sha256'])
print('F3_RC', (d / 'f3.rc').read_text().strip() if (d / 'f3.rc').is_file() else None)
needed = ('primary/F3.json', 'backup/F3.json', 'primary/ACCESS.json', 'primary/READ_COUNTS.json')
if all(results.get(k) for k in needed):
    req = json.loads((d / 'request.json').read_bytes())
    f3 = json.loads((d / 'primary/F3.json').read_bytes())
    access = json.loads((d / 'primary/ACCESS.json').read_bytes())
    count = json.loads((d / 'primary/READ_COUNTS.json').read_bytes())
    checks = [('primary_equals_backup', (d / 'primary/F3.json').read_bytes() == (d / 'backup/F3.json').read_bytes()),
              ('closed_after_reservation', events[-1]['event'] == 'closed' and len(events) == 2),
              ('access_number_opened_usable', access['number'] == events[0]['number'] and access['opened'] is True and access['usable'] is True),
              ('access_h5_digest', access['h5_sha256'] == req['h5_sha256'] == access['expected_sha256']),
              ('f3_bindings', f3['purpose'] == 'minimum_usability_gate' and f3['formal_sha256'] == req['formal']['sha256']
               and f3['identities_sha256'] == req['identities_sha256'] and f3['split'] == 'dev' and f3['constructed'] is False and f3['rehearsal_list'] is False),
              ('read_counts', f3['read_windows'] == count['count'] == len(set(count['windows'])))]
    for name, ok in checks:
        print('CHECK', name, 'PASS' if ok else 'FAIL')
    print('F3_READ_WINDOWS', f3['read_windows'])
    print('F3_PASSED', f3['passed'])
    print('F3_COMPARISONS', json.dumps(f3['comparisons'], sort_keys=True))
    print('RESULT reconcile', 'PASS' if all(c[1] for c in checks) else 'FAIL')
else:
    print('RESULT reconcile INCOMPLETE: result files missing', {k: results.get(k) for k in needed})
